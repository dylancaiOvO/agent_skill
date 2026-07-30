#!/usr/bin/env python3
"""Print a dependency-free shortlist of files useful for Agent discovery."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

IGNORE = {
    ".git", ".agent-expert", "node_modules", "__pycache__", ".venv", "venv",
    ".conda_envs", ".uv-cache", ".ruff_cache", ".pytest_cache", ".mypy_cache",
    ".tox", ".nox", "marvis.egg-info", "dist", "build",
}
NAMES = {"readme", "agents.md", "pyproject.toml", "package.json", "go.mod", "pom.xml", "cargo.toml", "docker-compose.yml"}
TOKENS = ("agent", "prompt", "tool", "workflow", "orchestrat", "memory", "rag", "planner", "model", "api", "route", "state")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--max-files", type=int, default=80)
    args = parser.parse_args()
    root = Path(args.root).resolve()
    candidates = []
    for path in root.rglob("*"):
        if not path.is_file() or any(part in IGNORE for part in path.parts):
            continue
        rel = path.relative_to(root).as_posix()
        lower = rel.lower()
        name = path.name.lower()
        score = 0
        if name == "agents.md" or name.startswith("readme"):
            score += 10
        if name in NAMES or "/docs/" in f"/{lower}/":
            score += 6
        if any(token in lower for token in TOKENS):
            score += 3
        if path.suffix.lower() in {".py", ".ts", ".tsx", ".js", ".jsx", ".java", ".go", ".rs", ".yaml", ".yml", ".json", ".toml", ".md"}:
            score += 1
        if score:
            candidates.append((score, rel))
    candidates.sort(key=lambda item: (-item[0], item[1]))
    result = {"root": str(root), "candidate_files": [{"score": score, "path": rel} for score, rel in candidates[:args.max_files]]}
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
