from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "sports-tracker-skills"

def validate():
    catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    assert catalog["name"] == "sports-tracker"
    assert len(catalog["plugins"]) == 1
    entry = catalog["plugins"][0]
    assert entry["name"] == PLUGIN.name
    assert entry["source"] == {"source": "local", "path": "./plugins/sports-tracker-skills"}
    manifest = json.loads((PLUGIN / "plugin.json").read_text())
    assert manifest["name"] == PLUGIN.name
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", manifest["version"])
    interface = manifest["extensions"]["com.openai"]["interface"]
    assert 0 < len(interface["shortDescription"]) <= 30
    assert not {"skills", "mcpServers", "apps", "interface"}.intersection(manifest)
    hashes = json.loads((ROOT / "docs/source-provenance.json").read_text())
    skills = list((PLUGIN / "skills").glob("*/SKILL.md"))
    assert len(skills) == 5 and {p.parent.name for p in skills} == set(hashes)
    for skill in skills:
        name = skill.parent.name
        text = skill.read_text()
        assert text.startswith("---\n")
        frontmatter = text.split("---", 2)[1]
        assert f"name: {name}\n" in frontmatter
        assert re.search(r"^description: \S.+$", frontmatter, re.M)
        assert len(name) <= 64 and re.fullmatch(r"[a-z0-9-]+", name)
        assert hashlib.sha256(skill.read_bytes()).hexdigest() == hashes[name]["sha256"]
        assert not re.search(
            r"private-project-context|(?:docs|drive)\.google\.com/|\bINSTRUCTIONS\b", text
        ), f"Private project reference in {skill}"
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        assert not path.is_symlink(), f"Package symlink: {path}"
    print(f"Validated {manifest['name']} {manifest['version']}: 5 skills, manifest paths, descriptions and source hashes")

if __name__ == "__main__":
    validate()
