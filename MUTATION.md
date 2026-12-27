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

Counts at `35d2590` (Python 3.13.15) and `139016f` (Python 3.14.7); later commits to `ab7f2da` change only `MUTATION.md` / `ROADMAP.md`. `src` is unchanged from `35d2590` to the head. The tests added between `35d2590` and `139016f` (+1 test, 27 in all) ran in the 3.14.7 rerun; the 26-test 3.13.15 run was at `35d2590`.

## Features branch (cosmic-ray 8.9.0, Python 3.14.7, baseline 42 passed)

Full run on `src/pyproject2sphinx` at `0776d60`: **57 listed, 55 killed, 2 survived, 0 timeouts.**

| Class | Count | Mutants | Reason |
|---|---|---|---|
| equivalent | 1 | `is optional` to `== optional` (`pyproject2sphinx.py` line 41) | Both sides are `bool`; same result (reasoned, not proven) |
| real gap, then tested | 1 | `if table is poetry` to `==` (`pyproject2sphinx.py` line 97) | A `[project]` table equal to `[tool.poetry]` would be read as Poetry. Test `test_a_project_table_equal_to_the_poetry_table_is_still_the_project_table` added after the run, red by hand on that break; **the run was not repeated**, so the totals above are for `0776d60` |

Counts at `0776d60`; later commit `c1883c0` adds one test (`tests/test_features.py`, 9 insertions) and this file. Line 97 is closed by a test seen red by hand on that break, **not re-mutated**; `is optional` is reasoned equivalent, not proven. The earlier counts in this file (53 listed at `35d2590`) are for the floor branch.

## Rerun at the pushed head `feb1028` (2026-12-25)

cosmic-ray 8.9.0 on `src/pyproject2sphinx`, Python 3.14.7, baseline 43 passed first: **57 listed, 56 killed, 1 survived, 0 timeouts.** The one survivor is `is optional` to `== optional` (`pyproject2sphinx.py` line 41), reasoned equivalent, not proven. The line 97 mutant (`table is poetry` to `==`), which survived at `0776d60`, is now killed: closed by re-mutation, no longer only by hand.

## Rebase note (2026-12-26)

The SHAs above are from before this branch was rebased onto main (\`c40889f\`, the merged floor-313); they no longer exist on the branch. The counts at \`feb1028\` (3.14.7: 57 listed, 56 killed, 1 survived, 0 timeouts) cover \`src/pyproject2sphinx\` **except one line**: the rebase brought in the floor's change to \`_is_optional\` (\`return bool(spec) and all(...)\`; \`git diff 1f6ef20 06be5d0 -- src\` is that one line). It was seen red by hand on the floor (\`bool(spec) and\` removed) and at `97f7191` the line was mutated six ways by hand (`bool(spec) and` removed, `or`, `not bool(spec) and`, `any` for `all`, `True and`, `and not all`): all six red, by `test_a_mixed_or_empty_list_of_poetry_constraints_is_required`, `test_poetry_entries_with_tables_lists_and_stars` and `test_poetry_list_of_optional_constraints_is_optional`; tree clean afterwards. This is a hand run on that line, not a cosmic-ray session. Later commits: the floor's tests (88 lines in \`tests/\`), \`CLAIMS.md\` and docs.

## Mutants listed per module (read 2026-12-27 from `cosmic-ray init` on `src/pyproject2sphinx` at the `features` tree, before this commit; session database, not the earlier runs' reports, which were not kept)

Total 58. A file with 0 has no mutation site (only imports, docstrings, `pass`, or calls), so it is listed and has nothing to mutate; it is not skipped.

| file | mutants listed |
| --- | --- |
| `src/pyproject2sphinx/__init__.py` | 0 |
| `src/pyproject2sphinx/pyproject2sphinx.py` | 58 |

### The files with 0 mutants, with a control in the same command (2026-12-27 06:57Z)

`cosmic-ray init` on `src/pyproject2sphinx` (timeout 60, `pytest -x -q`), then the count of `mutation_specs` rows per module path; the control module lists more than 0 in the same query. The earlier runs' own result databases were not kept, so this reads the listing, not those runs' reports.

```
(src/pyproject2sphinx/__init__.py, 0)
control: (src/pyproject2sphinx/pyproject2sphinx.py, 58)
```

## Re-run at 4c6e30b (2026-12-27)

The `src unchanged` note in the first paragraph is out of date: this branch changed `src/pyproject2sphinx/pyproject2sphinx.py` (+23 lines). cosmic-ray 8.9.0 on `src/pyproject2sphinx` (clean copy of the head), Python 3.14, 60 s per mutant, baseline `pytest` 28.4 s through `uv run` (passed first): **60 listed, 59 killed, 1 survived, 0 timeouts** (results database: KILLED 59, SURVIVED 1, every worker outcome NORMAL). The survivor is `is` to `==` in `_poetry_dependencies` (`pyproject2sphinx.py` line 41, `_is_optional(spec) is optional`): equivalent, reasoned not proven, because `_is_optional` is annotated `-> bool` and every return path is a bool (lines 32 and 33) and `optional` is a bool argument, so `is` and `==` agree. Real gaps: 0.
