"""Scaffold a new LeetCode solution file.

Usage:
    python scripts/new_problem.py <number> <slug> <topic>

Example:
    python scripts/new_problem.py 1 two-sum arrays-hashing
    -> problems/arrays-hashing/0001-two-sum.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
TEMPLATE = PROBLEMS / "_TEMPLATE.py"


def usage() -> None:
    print(__doc__.strip())
    topics = sorted(p.name for p in PROBLEMS.iterdir() if p.is_dir())
    print("\nAvailable topics:")
    for topic in topics:
        print(f"  {topic}")


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        usage()
        return 2

    raw_number, raw_slug, topic = argv
    try:
        number = int(raw_number)
    except ValueError:
        print(f"error: number must be an integer, got {raw_number!r}")
        return 2

    slug = raw_slug.strip().lower().replace(" ", "-").replace("_", "-")
    topic_dir = PROBLEMS / topic

    if not topic_dir.is_dir():
        print(f"error: unknown topic {topic!r}")
        usage()
        return 2
    if not TEMPLATE.is_file():
        print(f"error: template missing at {TEMPLATE}")
        return 1

    target = topic_dir / f"{number:04d}-{slug}.py"
    if target.exists():
        print(f"error: {target.relative_to(ROOT)} already exists")
        return 1

    title = " ".join(word.capitalize() for word in slug.split("-"))
    content = TEMPLATE.read_text(encoding="utf-8")
    content = (
        content.replace("<number>", str(number))
        .replace("<Title>", title)
        .replace("<slug>", slug)
        .replace("<topic>", topic)
    )

    target.write_text(content, encoding="utf-8")
    print(f"created {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
