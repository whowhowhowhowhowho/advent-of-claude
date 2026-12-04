#!/usr/bin/env python3
"""Tiny puzzle runner.

Layout per puzzle:
    YYYY/dayNN/
        description1.txt  puzzle description for part 1
        description2.txt  puzzle description for part 2 (add once part 2 is unlocked)
        tests1.txt        input/answer pairs for part 1 (format below)
        tests2.txt        input/answer pairs for part 2 (add once part 2 is unlocked)
        input.txt         real puzzle input
        solution.py       your own solution: part1(text) and part2(text), each returning a number
        claude.py         Claude's solution, same interface (run it with --claude)

    Older days may instead have example.txt (or example1.txt / example2.txt) with
    expected1.txt / expected2.txt; that pair still runs as the first test case.

testsN.txt holds any number of cases. Each starts with a line "=== <answer>",
followed by the input lines (blank lines inside are kept, trailing ones dropped):

    === 16
    first example input
    ...
    === 3
    second example input

Usage:
    python3 aoc.py new 2026 3        scaffold 2026/day03/ with empty puzzle files to fill in
    python3 aoc.py add 2026 3 1 42   append a part 1 test expecting 42; paste the input on
                                     stdin (finish with Ctrl-D) or redirect it from a file
    python3 aoc.py 2026 3            run both parts' tests, then solve input if they all pass
    python3 aoc.py 2026 3 2          same, but only part 2
    python3 aoc.py 2026 3 --claude   run Claude's claude.py instead of solution.py
"""
import importlib.util
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

GREEN, RED, YELLOW, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[0m"


def day_dir(year: str, day: str) -> Path:
    return ROOT / year / f"day{int(day):02d}"


def clean(text: str) -> str | None:
    # drop trailing blank (or whitespace-only) lines, but keep trailing spaces on the
    # last real line - some puzzles are column-aligned; empty text counts as missing
    lines = text.splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines) or None


def read(path: Path) -> str | None:
    return clean(path.read_text()) if path.exists() else None


TEST_MARK = "=== "


def read_tests(path: Path) -> list[tuple[str, str]]:
    """Parse a testsN.txt file into (input, expected) pairs."""
    if not path.exists():
        return []
    cases, expected, lines = [], None, []
    for line in path.read_text().splitlines() + [TEST_MARK]:
        if line.startswith(TEST_MARK):
            if expected is not None:
                cases.append((clean("\n".join(lines)) or "", expected))
            expected, lines = line[len(TEST_MARK):].strip(), []
        else:
            lines.append(line)
    return [(text, exp) for text, exp in cases if exp]


def load_tests(folder: Path, part: int) -> list[tuple[str, str]]:
    cases = []
    expected = read(folder / f"expected{part}.txt")
    example = read(folder / f"example{part}.txt") or read(folder / "example.txt")
    if expected is not None and example is not None:
        cases.append((example, expected.strip()))
    return cases + read_tests(folder / f"tests{part}.txt")


def load_solution(folder: Path, filename: str):
    spec = importlib.util.spec_from_file_location(f"{folder.name}_{Path(filename).stem}", folder / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def timed(fn, text):
    start = time.perf_counter()
    result = fn(text)
    return result, time.perf_counter() - start


def run_part(folder: Path, module, part: int) -> bool:
    fn = getattr(module, f"part{part}", None)
    tests = load_tests(folder, part)

    if fn is None or not tests:
        print(f"{YELLOW}part {part}: skipped (missing part{part} or tests{part}.txt){RESET}")
        return False

    failed = False
    for i, (example, expected) in enumerate(tests, 1):
        label = f"example {i}/{len(tests)}"
        try:
            got, dt = timed(fn, example)
        except NotImplementedError:
            print(f"{YELLOW}part {part}: not implemented{RESET}")
            return False
        if str(got) != expected:
            print(f"{RED}part {part}: {label} FAIL  expected {expected}, got {got}{RESET}")
            failed = True
        else:
            print(f"{GREEN}part {part}: {label} ok    {got}  ({dt * 1000:.1f} ms){RESET}")
    if failed:
        return False

    puzzle = read(folder / "input.txt")
    if puzzle is None:
        print(f"{YELLOW}part {part}: no input.txt{RESET}")
        return False
    answer, dt = timed(fn, puzzle)
    print(f"part {part}: ANSWER        {answer}  ({dt * 1000:.1f} ms)")
    return True


def new(year: str, day: str) -> None:
    folder = day_dir(year, day)
    folder.mkdir(parents=True, exist_ok=True)
    files = ["description1.txt", "tests1.txt", "input.txt"]
    for name in files:
        (folder / name).touch()
    print(f"created {folder.relative_to(ROOT)}/ with {', '.join(files)}")
    print(f"add tests with: python3 aoc.py add {year} {day} 1 <answer>  (input on stdin)")


def add(year: str, day: str, part: str, expected: str) -> int:
    folder = day_dir(year, day)
    if not folder.exists():
        print(f"{folder.relative_to(ROOT)}/ not found - create it with: python3 aoc.py new {year} {day}")
        return 1
    if sys.stdin.isatty():
        print("paste the test input, then press Ctrl-D on an empty line:", file=sys.stderr)
    text = clean(sys.stdin.read())
    if text is None:
        print(f"{RED}no input given, nothing added{RESET}")
        return 1
    if any(line.startswith(TEST_MARK) for line in text.splitlines()):
        print(f"{RED}input contains a line starting with {TEST_MARK!r}, which would split the test{RESET}")
        return 1
    path = folder / f"tests{part}.txt"
    existing = path.read_text() if path.exists() else ""
    if existing and not existing.endswith("\n"):
        existing += "\n"
    path.write_text(f"{existing}{TEST_MARK}{expected}\n{text}\n")
    count = len(read_tests(path))
    print(f"added test {count} to {path.relative_to(ROOT)} (expects {expected})")
    return 0


def main(argv: list[str]) -> int:
    use_claude = "--claude" in argv
    argv = [a for a in argv if a != "--claude"]
    if len(argv) == 3 and argv[0] == "new" and argv[1].isdigit() and argv[2].isdigit():
        new(argv[1], argv[2])
        return 0
    if len(argv) == 5 and argv[0] == "add" and all(a.isdigit() for a in argv[1:3]) and argv[3] in ("1", "2"):
        return add(argv[1], argv[2], argv[3], argv[4])
    if len(argv) not in (2, 3) or not all(a.isdigit() for a in argv):
        print(__doc__)
        return 1

    year, day = argv[:2]
    folder = day_dir(year, day)
    filename = "claude.py" if use_claude else "solution.py"
    if not (folder / filename).exists():
        hint = f"solve it with: /solve {year} {day}" if use_claude else "write it yourself, or run Claude's with --claude"
        print(f"{folder.relative_to(ROOT)}/{filename} not found - {hint}")
        return 1
    module = load_solution(folder, filename)
    parts = [int(argv[2])] if len(argv) > 2 else [1, 2]
    ok = [run_part(folder, module, p) for p in parts]
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
