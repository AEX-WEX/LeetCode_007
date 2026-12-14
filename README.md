# LeetCode_007

This repo contains the LeetCode problem solutions as well as well-maintained notes for better understanding.

## Structure

```
.
├── notes/                  # Concept notes, patterns, cheatsheets
│   ├── README.md           # Notes index
│   └── topics/             # One markdown file per DSA topic
├── problems/               # Solutions, grouped by pattern
│   ├── arrays-hashing/
│   ├── two-pointers/
│   ├── sliding-window/
│   ├── stack/
│   ├── binary-search/
│   ├── linked-list/
│   ├── trees/
│   ├── tries/
│   ├── heap-priority-queue/
│   ├── backtracking/
│   ├── graphs/
│   ├── advanced-graphs/
│   ├── dynamic-programming/
│   ├── greedy/
│   ├── intervals/
│   ├── math-geometry/
│   └── bit-manipulation/
└── scripts/
    └── new_problem.py      # Scaffolds a new solution file
```

## Naming convention

Solutions live in `problems/<topic>/` and are named:

```
<4-digit problem number>-<kebab-case-slug>.py
```

Example: `problems/arrays-hashing/0001-two-sum.py`

Every solution file starts with a short header (problem link, approach, time/space
complexity) followed by the `Solution` class, so it can be pasted straight into
LeetCode.

## Adding a new problem

Use the scaffold script instead of creating files by hand:

```bash
python scripts/new_problem.py 1 two-sum arrays-hashing
```

That creates `problems/arrays-hashing/0001-two-sum.py` from the template.

## Progress

| Topic | Solved |
| --- | --- |
| arrays-hashing | 0 |
| two-pointers | 0 |
| sliding-window | 0 |
| stack | 0 |
| binary-search | 0 |
| linked-list | 0 |
| trees | 0 |
| tries | 0 |
| heap-priority-queue | 0 |
| backtracking | 0 |
| graphs | 0 |
| advanced-graphs | 0 |
| dynamic-programming | 0 |
| greedy | 0 |
| intervals | 0 |
| math-geometry | 1 |
| bit-manipulation | 0 |

## Running a solution

Each file is standalone and runs its own test cases:

```bash
python problems/arrays-hashing/0001-two-sum.py
```
