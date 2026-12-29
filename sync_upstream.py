"""Prepare an upstream review in a clean checkout. Never execute upstream files."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def git(directory, *args):
    return subprocess.check_output(["git", "-C", directory, *args])


def tree(directory, revision):
    files = {}
    for record in git(directory, "ls-tree", "-rz", revision).split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            mode, _, oid = meta.decode().split()
            files[path.decode()] = (mode, oid)
    return files


def merge(directory, local, before, after):
    if not before or not after:
        return "added or removed upstream"
    if before[0] != "100644" or after[0] != "100644" or local.suffix != ".md":
        return "review code, metadata or file mode"
    if not local.is_file() or local.is_symlink():
        return "no matching local document"
    base, incoming = directory / "base", directory / "incoming"
    base.write_bytes(git(directory, "cat-file", "blob", before[1]))
    incoming.write_bytes(git(directory, "cat-file", "blob", after[1]))
    result = subprocess.run(
        ["git", "merge-file", "-p", local, base, incoming], stdout=subprocess.PIPE
    )
    if result.returncode:
        return "overlapping edits or non-text content"
    if result.stdout == local.read_bytes():
        return "already present"
    local.write_bytes(result.stdout)
    return "merged"


def update(root, name, source, remote, report):
    old = source["revision"]
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        git(directory, "init", "--bare", "-q")
        git(directory, "fetch", "-q", "--no-tags", "--depth=1", remote,
            old, "HEAD:refs/heads/current")
        new = git(directory, "rev-parse", "refs/heads/current").decode().strip()
        if old == new:
            return
        before, after = tree(directory, old), tree(directory, new)
        changes = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
        base = source.get("base", "")
        paths = {}
        for skill, path in source["paths"].items():
            paths[str(Path(base) / path) + "/"] = (skill, True)
        for skill, extras in source.get("additional", {}).items():
            for extra in extras:
                paths[str(Path(base) / extra) + "/"] = (skill, False)

        roots = {
            (prefix.partition("skills/")[0] + "skills/") if "skills/" in prefix
            else (f"{Path(base)}/" if base else "")
            for prefix in paths
        }
        for path in changes:
            if (path not in before and path.endswith("/SKILL.md")
                    and any(path.startswith(prefix) for prefix in roots)):
                report["new"].append(f"{name} / {path!r}")

        selected = [path for path in changes if path.startswith(tuple(paths))]
        if not selected:
            return
        report["sources"].append(f"[{name} {old[:7]} → {new[:7]}]"
                                 f"(https://github.com/{name}/compare/{old}...{new})")
        patch = report["output"] / (name.replace("/", "-") + ".patch")
        patch.write_bytes(git(directory, "diff", "--binary", "--no-renames",
                              old, new, "--", *paths))
        for path in selected:
            prefix = next(p for p in paths if path.startswith(p))
            skill, direct = paths[prefix]
            local = root / "skills" / skill / path.removeprefix(prefix)
            if not direct:
                result = "folded into a local adaptation"
            elif skill in source.get("reviewOnly", []):
                result = "review upstream reference separately"
            elif not local.resolve().is_relative_to((root / "skills" / skill).resolve()):
                result = "outside skill directory"
            else:
                result = merge(directory, local, before.get(path), after.get(path))
            bucket = "applied" if result in ("merged", "already present") else "manual"
            report[bucket].append(f"{skill} ← {path!r} ({result})")
        source["revision"] = new


def prepare(root, output, remotes=None):
    output.mkdir(parents=True, exist_ok=True)
    manifest = root / "upstream.json"
    sources = json.loads(manifest.read_text())
    report = dict(output=output, sources=[], applied=[], manual=[], new=[], validated=True)
    for name, source in sources.items():
        remote = remotes[name] if remotes is not None else f"https://github.com/{name}.git"
        update(root, name, source, remote, report)
    if report["sources"]:
        manifest.write_text(json.dumps(sources, indent=2) + "\n")
    return report


def propose(root, output, remotes=None):
    # Validate a disposable copy so a bad import can still produce a reviewable draft.
    with tempfile.TemporaryDirectory() as tmp:
        candidate = Path(tmp)
        shutil.copytree(root / "skills", candidate / "skills")
        shutil.copy(root / "upstream.json", candidate)
        report = prepare(candidate, output, remotes)
        if report["sources"]:
            check = subprocess.run([sys.executable, root / "check.py", candidate / "skills"],
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if check.returncode:
                report["validated"] = False
                (output / "validation.log").write_bytes(check.stdout)
                report["manual"].append("Validation failed. All local files kept. See validation.log")
                report["manual"].extend(item.split(" (")[0] for item in report["applied"])
                report["applied"].clear()
            else:
                for doc in (candidate / "skills").rglob("*.md"):
                    dest = root / doc.relative_to(candidate)
                    if dest.read_bytes() != doc.read_bytes():
                        shutil.copyfile(doc, dest)
            shutil.copyfile(candidate / "upstream.json", root / "upstream.json")
        return report


def summary(report, run_url):
    lines = ["## Summary", ""]
    lines.extend(report["sources"] or ["No tracked skill or reference changed."])
    if report["sources"]:
        status = ("Catalog validation passed on the proposed tree."
                  if report.get("validated", True)
                  else "Catalog validation failed on the proposed tree; all local files were kept. See `validation.log`.")
        lines += ["", "## Evidence", "",
                  f"{status} [Review the original patches]({run_url})."]
    for key, heading in [("manual", "Resolve before merging"), ("applied", "Clean merges"),
                         ("new", "New upstream skills for information only")]:
        if report[key]:
            lines += ["", f"## {heading}", ""]
            for item in report[key]:
                safe = re.sub(r"[^a-zA-Z0-9_./ ():'←-]", "?", item)
                lines.append(f"- `{safe}`")
    if report["sources"]:
        lines += ["", "## Merge Danger", "",
                  "Merging accepts the listed revisions as the next comparison baseline. "
                  "Resolve or deliberately skip each manual item first. "
                  "Revert the update commit to restore the prior catalog and pins."]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    output = Path(sys.argv[1])
    report = propose(ROOT, output)
    subprocess.run([sys.executable, ROOT / "check.py"], check=True)
    body = summary(report, sys.argv[2])
    (output / "review.md").write_text(body)
    if report["manual"]:
        (output / "draft").touch()
    print(body)
