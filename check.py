import json
import re
import sys
from pathlib import Path

import yaml

repo = Path(__file__).resolve().parent
root = Path(sys.argv[1]) if len(sys.argv) > 1 else repo / "skills"
sources = json.loads((repo / "upstream.json").read_text())
expected = set()
for source in sources.values():
    assert re.fullmatch("[0-9a-f]{40}", source["revision"]), source
    assert not expected.intersection(source["paths"]), source
    expected.update(source["paths"])
    assert set(source.get("reviewOnly", [])) <= source["paths"].keys(), source
    for license_path in [source["license"], *source.get("licenseOverrides", {}).values()]:
        assert (repo / license_path).is_file(), license_path

for source in sources.values():
    assert set(source.get("additional", {})) <= expected, source

explicit = {"bro", "retro", "show-me-your-work", "tdd"}
actual = {p.name for p in root.iterdir() if p.is_dir()}
assert actual == expected, actual ^ expected
assert explicit <= actual, explicit - actual
assert len(actual) <= 17, "Fold related tasks into existing skills before adding an entry point"

for name in sorted(actual):
    folder = (root / name).resolve()
    entry = folder / "SKILL.md"
    assert list(folder.rglob("SKILL.md")) == [entry], folder
    start, header, body = entry.read_text().split("---\n", 2)
    assert header.isascii(), entry
    meta = yaml.safe_load(header)
    assert not start and body.strip() and meta["name"] == name, entry
    assert isinstance(meta["description"], str) and meta["description"].strip(), entry
    assert meta.get("disable-model-invocation", False) is (name in explicit), entry
    config = folder / "agents/openai.yaml"
    settings = yaml.safe_load(config.read_text()) if config.exists() else {}
    policy = settings.get("policy", {})
    assert policy.get("allow_implicit_invocation", True) is (name not in explicit), config

    linked = set()
    for doc in folder.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
            if link.startswith(("https://", "#")):
                continue
            path = (doc.parent / link.split("#")[0]).resolve()
            assert path.is_relative_to(folder) and path.is_file(), (doc, link)
            if doc == entry:
                linked.add(path)
    refs = set((folder / "references").rglob("*.md"))
    assert refs <= linked, (name, refs - linked)

print(f"{len(actual)} skills, {len(explicit)} explicit")
