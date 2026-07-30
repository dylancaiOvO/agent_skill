#!/usr/bin/env python3
"""Resolve the project expert-cache paths without string concatenation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", default=".")
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    cache_dir = project_root / ".agent-expert"
    payload = {
        "project_root": str(project_root),
        "cache_dir": str(cache_dir),
        "profile_path": str(cache_dir / "expert-profile.md"),
        "evidence_path": str(cache_dir / "evidence-map.md"),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
