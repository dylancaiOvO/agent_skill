"""Read selected Smart Mode routes and their bundled instructions."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def routes():
    entries = {}
    for line in (ROOT / "references/routes.md").read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("|") or line.startswith(("|代号", "|---")):
            continue
        name, condition, skills, instructions = line.strip("|").split("|")
        if name in entries:
            raise ValueError(f"Duplicate route: {name}")
        entries[name] = (condition, [] if skills == "-" else skills.split(), instructions)
    return entries


def bundled_path(name):
    if name.startswith("p/"):
        name = "principle-" + name[2:]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"Invalid bundled skill name: {name}")
    return ROOT / "references" / "pstack" / name / "SKILL.source.md"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    table = routes()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("routes", nargs="+", choices=table)
    parser.add_argument("--paths", action="store_true", help="Show steps and skill paths")
    args = parser.parse_args()

    skills = dict.fromkeys(
        skill for name in dict.fromkeys(args.routes) for skill in table[name][1]
    )
    missing = [skill for skill in skills if not skill.startswith("@") and not bundled_path(skill).is_file()]
    if missing:
        parser.exit(1, "Missing bundled skill: " + ", ".join(missing) + "\n")

    for name in dict.fromkeys(args.routes):
        condition, _, instructions = table[name]
        print(f"## {name} · {condition}\n{instructions}")
    for skill in skills:
        if skill.startswith("@"):
            print(f"\n### {skill[1:]}\n由宿主按名称提供的可选技能。缺项时沿用选择表步骤。")
            continue
        path = bundled_path(skill)
        print(f"\n### {path.relative_to(ROOT).as_posix()}")
        if not args.paths:
            print(path.read_text(encoding="utf-8-sig"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
