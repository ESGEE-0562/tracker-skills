from pathlib import Path
import argparse
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
NAMES = [
    "sports-tracker-product-discovery",
    "sports-tracker-competitive-analysis",
    "sports-tracker-product-requirements",
    "sports-tracker-risk-review",
    "sports-tracker-growth-validation",
]

def build(library):
    sources = {}
    for name in NAMES:
        path = library / name / "SKILL.md"
        sources[name] = path.read_bytes()
    target = ROOT / "plugins" / "sports-tracker-skills" / "skills"
    existing = {p.name for p in target.iterdir()} if target.exists() else set()
    unexpected = existing - set(NAMES)
    if unexpected:
        raise SystemExit(f"Unexpected package contents, inspect before rebuilding: {unexpected}")
    provenance = {}
    for name, data in sources.items():
        folder = target / name
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / "SKILL.md"
        path.write_bytes(data)
        provenance[name] = {"source": f"{name}/SKILL.md", "sha256": hashlib.sha256(data).hexdigest()}
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "source-provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(f"Built {len(sources)} skills from canonical library sources")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--library", type=Path, default=ROOT.parent)
    args = parser.parse_args()
    build(args.library.resolve())
