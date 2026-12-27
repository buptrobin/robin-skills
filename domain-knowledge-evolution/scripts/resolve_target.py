"""Resolve the archive destination without writing to it."""
import json
from pathlib import Path


def resolve_target(config, project):
    try:
        source = config.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        if config.is_symlink():
            raise
        return {"mode": "project", "root": str(project.resolve(strict=True))}
    settings = json.loads(source)
    root = Path(settings["root"])
    entry = Path(settings["map"])
    if not root.is_absolute() or entry.anchor:
        raise ValueError("Expected an absolute root and a relative map")
    root = root.resolve(strict=True)
    target = (root / entry).resolve(strict=True)
    if root not in target.parents or not target.is_file() or target.suffix.lower() != ".md":
        raise ValueError("Expected a Markdown map inside the configured root")
    return {"mode": "personal", "root": str(root), "map": str(target)}


if __name__ == "__main__":
    config = Path(__file__).resolve().parents[3] / "domain-knowledge-evolution.json"
    print(json.dumps(resolve_target(config, Path.cwd()), ensure_ascii=False))