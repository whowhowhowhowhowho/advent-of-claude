---
name: solve
description: Solve one part of a puzzle in YYYY/dayNN/ by writing Claude's own claude.py (never reading the user's solution.py), verified with the aoc.py runner. Use when asked to solve a puzzle day, e.g. "/solve 2026 3".
argument-hint: <year> <day>
---

# Solve a puzzle

Arguments: `$ARGUMENTS` (year, then day). The puzzle folder is `<year>/dayNN/` (day padded to two digits), relative to the repo root that holds `aoc.py`.

## The rules

- **`claude.py` is the only file you create or edit.** Never touch descriptions, test files, examples, expected values, inputs, `aoc.py`, `requirements.txt` or other days. If one of them looks wrong or is missing, stop and tell the user.
- **Never look at `solution.py`.** It is the user's own solution. Don't open, read, grep, cat, import, run or diff it, in this day or any other, and don't run `aoc.py` without `--claude` (that runs the user's file and shows its answers). Your solution must be your own work.
- **The runner is the only judge.** Check every change with `.venv/bin/python aoc.py <year> <day> [part] --claude`, run from the repo root. The `--claude` flag is required: without it the runner uses the user's `solution.py`. Don't compute answers another way, and don't call a part solved unless the runner printed `ok` for every example of that part and then `ANSWER`.
- Use the standard library plus whatever is in `requirements.txt`. Don't install anything.

## Folder contents

| File | Meaning |
|---|---|
| `description1.txt`, `description2.txt` | puzzle text for part 1 and part 2 |
| `tests1.txt`, `tests2.txt` | example input/answer pairs for each part. Every case starts with a line `=== <answer>`, followed by its input lines up to the next `=== ` line |
| `example.txt` / `example1.txt`, `example2.txt` + `expected1.txt`, `expected2.txt` | older layout: one example per part (`exampleN.txt` takes precedence over `example.txt`); if present, the runner treats it as the first test case alongside `testsN.txt` |
| `input.txt` | real input; read it only to learn its format or size |
| `solution.py` | the user's own solution; **off limits**, never read or run it |
| `claude.py` | yours; it doesn't exist before part 1 |

## Steps

1. **Pick the part.** Do part 2 if `description2.txt` is non-empty, part 2 has at least one test case (in `tests2.txt` or `expected2.txt`), and `claude.py` already passes part 1 (check with the runner and `--claude`). Otherwise do part 1. If the files that part needs are empty or missing, stop and say which ones.
2. **Read** that part's description and all of its test cases (inputs and expected answers). For part 2, also read your existing `claude.py`.
3. **Write `claude.py`.** It must define the function `part1(text: str)` for part 1, or `part2(text: str)` for part 2, returning a number. `text` is the whole input file with `\n` line endings and with blank lines at the end removed, so the last line always has content. Do your own parsing, but don't `.strip()` the whole text or every line by reflex: leading and trailing spaces inside lines are kept on purpose, because some puzzles depend on column alignment. Blank lines in the middle (e.g. separating sections) are kept too. Rules for the file:
   - Nothing runs at import time: no file reads, no prints, no calls at module level.
   - For part 1, only define `part1`; the runner reports part 2 as skipped, and that's expected.
   - For part 2, add `part2` and keep `part1` working. Reuse part 1's code by refactoring it into shared helpers when that fits.
4. **Run** `.venv/bin/python aoc.py <year> <day> <part> --claude`. If an example fails, work out why from the description, fix the code and run again; the input is only solved once every example passes. If the examples pass but the real input is too slow, find a better algorithm; don't just add special cases for the examples.
5. **Finish with a full run:** `.venv/bin/python aoc.py <year> <day> --claude` with no part number. After part 2, every example of both parts must show `ok`.
6. **Report** the answer from the runner output and a short sentence on the approach.
