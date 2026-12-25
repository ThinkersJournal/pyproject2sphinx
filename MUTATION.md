# Mutation survivors

Tool: cosmic-ray 8.9.0 on `src/pyproject2sphinx`, **full run** at `35d2590` (`src` unchanged at the final head; later commits are README, tests, docs), Python 3.13.15, per-mutant limit 60 s, baseline `pytest` passed first (26 tests): **53 listed, 49 killed, 4 survived, 0 timeouts, 0 without a test run**; all four equivalent (reasoned, not proven). The scratch rerun on Python 3.14.7 at `139016f` (27 tests) gave the same 53 / 49 / 4, 0 timeouts; its survivors, by file and line: `__main__.py` 11 (`==` to `is`, `<=`, `<`) and `pyproject2sphinx.py` 40 (`is` to `==`).

| Class | Count | Mutants | Reason |
|---|---|---|---|
| equivalent | 1 | `_is_optional` `is` to `==` (line 40 of `pyproject2sphinx.py`) | It returns a bool, so both agree |
| equivalent | 3 | `__name__ == "__main__"` comparisons | Agree for the names Python gives this module |
| logging-only | 0 | | |
| unreachable | 0 | | |
| needs-a-slow-test | 0 | | |
| needs-network | 0 | | |

Counts at `35d2590` (the `src` line `return bool(spec) and all(` in `_is_optional` was added after this run, in the review-fix commit, and is not re-mutated; its new test was red by hand) (Python 3.13.15) and `139016f` (Python 3.14.7); later commits to `ab7f2da` change only `MUTATION.md` / `ROADMAP.md`. `src` is unchanged from `35d2590` to the head. The tests added between `35d2590` and `139016f` (+1 test, 27 in all) ran in the 3.14.7 rerun; the 26-test 3.13.15 run was at `35d2590`.
