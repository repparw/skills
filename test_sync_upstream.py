import json
import shutil
import tempfile
import unittest
from pathlib import Path

from sync_upstream import ROOT, git, propose, summary


class UpstreamReview(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("skills", "LICENSES"):
            shutil.copytree(ROOT / name, self.root / name)
        shutil.copy(ROOT / "check.py", self.root)
        self.out = self.root / "report"
        self.upstream = self.root / "remote"
        self.upstream.mkdir()
        git(self.upstream, "init", "-q")
        git(self.upstream, "config", "user.name", "Fixture")
        git(self.upstream, "config", "user.email", "fixture@example.org")
        self.source = "chhoumann/t3-pstack"
        self.sources = json.loads((ROOT / "upstream.json").read_text())
        self.base = self.upstream / self.sources[self.source]["base"]
        self.local = self.root / "skills/unslop/SKILL.md"
        self.doc = self.base / "unslop/SKILL.md"
        self.doc.parent.mkdir(parents=True)
        body = self.local.read_text() + "\n" + "context\n" * 6
        self.doc.write_text(body + "original line\n" + "context\n" * 6)
        self.local.write_text(body + "local line\n" + "context\n" * 6)
        self.extra = self.base / "arena/SKILL.md"
        self.extra.parent.mkdir()
        self.extra.write_text("original\n")
        self.old = self.commit()
        self.manifest = self.root / "upstream.json"
        for source in self.sources.values():
            source["revision"] = self.old
        self.manifest.write_text(json.dumps(self.sources, indent=2) + "\n")

    def commit(self):
        git(self.upstream, "add", ".")
        git(self.upstream, "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
        return git(self.upstream, "rev-parse", "HEAD").decode().strip()

    def propose(self):
        return propose(self.root, self.out, dict.fromkeys(self.sources, self.upstream.as_uri()))

    def test_unselected_additions_do_not_move_pins(self):
        # Only t3-pstack gains a skill. Keep other sources at their original HEAD.
        unchanged = self.root / "unchanged.git"
        git(self.root, "clone", "--bare", "-q", self.upstream, unchanged)
        remotes = dict.fromkeys(self.sources, unchanged.as_uri())
        remotes[self.source] = self.upstream.as_uri()

        other = self.base / "another/SKILL.md"
        other.parent.mkdir()
        other.write_text("new\n")
        self.commit()
        report = propose(self.root, self.out, remotes)
        self.assertFalse(report["sources"])
        expected = f"{self.source} / 'plugins/pstack/skills/another/SKILL.md'"
        self.assertEqual(report["new"], [expected])
        self.assertEqual(json.loads(self.manifest.read_text()), self.sources)

    def test_preserve_local_edits_and_skip_second_run(self):
        self.doc.write_text(self.doc.read_text() + "\nUpstream addition.\n")
        new = self.commit()
        report = self.propose()
        self.assertIn("Upstream addition.", self.local.read_text())
        self.assertIn("local line", self.local.read_text())
        self.assertFalse(report["manual"])
        self.assertTrue(report["validated"])
        self.assertIn("Catalog validation passed on the proposed tree.", summary(report, "url"))
        self.assertEqual(len(report["sources"]), 1)
        self.assertEqual(json.loads(self.manifest.read_text())[self.source]["revision"], new)
        self.assertFalse(self.propose()["sources"])

    def test_ketchup_updates_directly_but_recall_needs_review(self):
        local = self.root / "skills/ketchup"
        entry = local / "SKILL.md"
        playbook = local / "references/recall.md"
        original = playbook.read_bytes()
        ketchup = self.base / "ketchup/SKILL.md"
        recall = self.base / "recall/SKILL.md"
        for doc in (ketchup, recall):
            doc.parent.mkdir()
        shutil.copy(entry, ketchup)
        shutil.copy(playbook, recall)
        self.sources[self.source]["revision"] = self.commit()
        self.manifest.write_text(json.dumps(self.sources))
        for doc in (ketchup, recall):
            doc.write_text(doc.read_text() + f"\nUpdate for {doc.parent.name}.\n")
        self.commit()
        report = self.propose()
        self.assertEqual(entry.read_bytes(), ketchup.read_bytes())
        self.assertEqual(playbook.read_bytes(), original)
        self.assertEqual(len(report["manual"]), 1)
        self.assertIn("ketchup ← 'plugins/pstack/skills/recall/SKILL.md'", report["manual"][0])

    def test_conflicts_folded_sources_and_new_files_need_review(self):
        original = self.local.read_bytes()
        self.doc.write_text(self.doc.read_text().replace("original line", "upstream line"))
        self.extra.unlink()
        script = self.doc.with_name("new.sh")
        script.write_text("never run this\n")
        self.commit()
        report = self.propose()
        self.assertEqual(len(report["manual"]), 3)
        self.assertIn("Resolve before merging", summary(report, "url"))
        self.assertEqual(original, self.local.read_bytes())
        self.assertFalse(self.local.with_name("new.sh").exists())
        self.assertIn("never run this", (self.out / "chhoumann-t3-pstack.patch").read_text())

    def test_folded_playbooks_and_workflow_reference_stay_manual(self):
        files = {
            "plugins/pstack/skills/deslop/SKILL.md": "review",
            "plugins/pstack/skills/technical-writing/SKILL.md": "unslop",
            "skills/better-microcopy/SKILL.md": "unslop",
            "skills/t3-workflows/SKILL.md": "t3-workflows",
        }
        for upstream, name in files.items():
            doc = self.upstream / upstream
            doc.parent.mkdir(parents=True)
            doc.write_bytes((self.root / "skills" / name / "SKILL.md").read_bytes())
        baseline = self.commit()
        for source in self.sources.values():
            source["revision"] = baseline
        self.manifest.write_text(json.dumps(self.sources))
        for upstream in files:
            doc = self.upstream / upstream
            doc.write_text(doc.read_text() + "\nClean upstream addition.\n")
        self.commit()
        report = self.propose()
        self.assertFalse(report["applied"])
        self.assertEqual(len(report["manual"]), len(files))
        for upstream, name in files.items():
            self.assertTrue(any(item.startswith(f"{name} ← '{upstream}'")
                                for item in report["manual"]))
            self.assertNotIn("Clean upstream addition.",
                             (self.root / "skills" / name / "SKILL.md").read_text())

    def test_broken_reference_keeps_valid_catalog(self):
        original = self.local.read_bytes()
        self.doc.write_text(self.doc.read_text() + "\n[missing](missing.md)\n")
        self.commit()
        report = self.propose()
        self.assertFalse(report["validated"])
        self.assertTrue(report["manual"])
        self.assertFalse(report["applied"])
        self.assertEqual(original, self.local.read_bytes())
        self.assertIn("missing.md", (self.out / "validation.log").read_text())
        body = summary(report, "url")
        self.assertIn("Catalog validation failed on the proposed tree", body)
        self.assertNotIn("Catalog validation passed", body)
