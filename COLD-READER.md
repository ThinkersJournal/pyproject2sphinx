# Cold-reader trial (README only), 2026-12-24

Reader: fresh Sonnet subagent, README pasted, no tools. (An earlier Haiku reading of the same text is **not** a cold trial; its guesses were a subset.) 28 guesses, 5 tensions.

Fixed in README, each pinned by a test in `tests/test_readme_claims_more.py` (guesses 3,4,5,6,7,12,14,19,20,22):
- output is one bullet per package, file order, as written (markers, case kept); Poetry entries `name constraint`, `python` skipped, `optional = true` only in OptionalDependencies; ExtraDependencies one bullet per extra, from `[project.optional-dependencies]` else `[tool.poetry.extras]`.
- directive names ignore case, take no arguments (1,2); editing the file triggers a rebuild (12, `note_dependency`).
- no file: error logged, nothing rendered (22); invalid TOML: `TOMLDecodeError` stops the build.

Left, with reasons: Poetry dict-style git/path dependencies show name plus `version` only (8, shown as the code does; not worth a sentence); MyST (24) and non-HTML builders (25) untested here; `parallel_read_safe` (27) is declared True in `setup`; pinning a commit (28) is the reader's own advice.
Not run: a second README trial on the text edited after this one (untrialled).

## Narrow check on the edited text (Haiku, edited sentences only; not a README trial)
Found and fixed: eepy: list-of-mapping containment wording (now: mappings by containment, list items by equality; test), "give an end or a duration" vs "end wins" (comment amended), remove_from_iterable bullet (rewritten), naive datetimes (now stated; test). Left: "interval" unit (seconds, stated in the usage block). p2s: Poetry `optional = true` vs project tables (now scoped to files without `[project.optional-dependencies]`), "present" (now: the key is there, even empty; test), repeats (exact text, first keeps place; test), "markers" (now environment markers).
The sentences edited after this check are untrialled.

## Round 2 (fresh Sonnet, README only, 2026-12-24)
Reader guesses were checked against the code; the answerable ones are now README sentences, each with a test that fails when the behaviour is changed by hand. Left: guesses the README already answers, and behaviour not worth a sentence (thread-safety of `Publisher`, builders other than text/HTML). A round 3 is needed to confirm no answerable guess remains; the text edited after round 2 is untrialled.

## Round 3 (fresh Sonnet, README-only file, 2026-12-24; the reader opened a README-only copy with Read, not pasted text)
Again ~22-25 guesses each (the reader fills its cap). Fixed: contradictions the reader named (pypilib `summary()` wording; eepythontools exception bullet and TimeOut `TypeError` points; p2s "stops at that file" and `dynamic`); eeclouds passed-file name, order, empty file, safe YAML, Windows without `LOCALAPPDATA`; rush redirects. Left: guesses the README already answers, vendor-side questions (rush), and unimplemented commands (eeclouds). Not converged to "none": the cap of 25 means a reader never reports none while any marginal guess exists. The text edited after round 3 is untrialled.

## Stop rule and round counts (agreed with pm-ants 2026-12-24)
Stop when a round yields 0 new hard contradictions and every remaining guess is README-answered, vendor-side or unimplemented. Guesses per round (cap 25 per reader, round 1 reader capped differently): round 1 = 28, round 2 = 28, round 3 = 25. Text edited after round 3 gets a narrow Haiku check (labelled narrow), not a round 4.

## Narrow check after round 3 (Haiku, edited sentences only; not a README round)
Found and fixed in the README: ambiguous wording only (rush "your key" and how `retries` counts tries; eeclouds a null-only file (now stated, test added, RED on a hand break) and "any other system"; eepythontools naive-input failure points and the nesting-depth wording; pypilib which methods are excluded; p2s "that file" and Poetry's table named). The sentences changed by these fixes are untrialled.

## Round 4 (fresh Sonnet, README-only copy, 2026-12-27, at the `features` README)
Guesses 25 (the reader's cap), each checked against the code by a second Sonnet pass (read-only) and my own reading of the fixes. Kinds: A = README already answers, B = README silent and the code has a definite answer, C = implementation detail or vendor-side, D = README contradicts itself or the code. **A=19 B=3 C=2 D=1.** B left: where `[project]` URLs come from and their labels, a Poetry table with markers but no version, whether a missing file also fails a `-W` build. D fixed: the README said Poetry's `python` entry is skipped, but `GroupDependencies` lists it (README now says every entry is listed; test red by hand). Removed the redundant parenthetical in the search sentence.
Stop rule not met: B gaps remain, so this is "stopped at round 4, not converged" for the B gaps; no round 5 run. The two passes shared a method (both Sonnet), so agreement between them is not independent evidence.

### After round 4 (2026-12-27)
B gaps 9, 20, 24 each now have a README sentence and a test red by hand (24: a missing file raises the same docutils error as an argument and fails `-W`; the test pins "fails -W with that message", it was green under a reporter-warning variant). Round 5 not yet run.

### Round 5 (fresh Sonnet readers, README-only copy, then a second Sonnet code check; not independent), 2026-12-27
Round 5 (A/B/C/D 19/1/4/1). D: the README said a file with neither table renders nothing, but `GroupDependencies` still reads `[dependency-groups]` - fixed with a test. B fixed: Poetry URL labels and same-label overwrite. Round 6 not run.
Not converged: each round still finds new B gaps and, in two repos, a wrong README sentence (D); stopped at round 5 by this lane, not by the stop rule.

### Round 6 (fresh Sonnet readers, README-only copy, then a Sonnet code check; not independent), 2026-12-27
Round 6 (25 guesses; A/B/C/D 20/4/1/0). A = README already answers it or not a real doubt; B = README silent on behaviour a user needs; C = taste or not checkable; D = README sentence wrong against the code. B fixed: search starts at the source directory and walks to the filesystem root, URL values of any type are listed, file order for extras/groups/URLs, only the file read is tracked, no configuration values. Each B/D has a test, red by hand. Round 7 not yet run.

### Round 7 (fresh Sonnet readers on the round-6 README, then a Sonnet code check; not independent), 2026-12-27
Round 7 (25 guesses; A/B/C/D 12/9/4/0). Its B items were triaged afterwards: NEED (an error at the API boundary, a default, a unit, a return shape, a side effect) got a README sentence and a test red by hand; TRIVIA (a docstring or the README already answers it) were reclassified C with the reason. The two passes shared a method (both Sonnet).

### Round 8 (fresh Sonnet readers on the post-round-7 README, then a Sonnet code check; not independent), 2026-12-27
Round 8 (25 guesses by table row; A/B/C/D 11/6/7/1). The D ("Extras, groups and URLs are listed in file order" is false for Poetry URLs: the `[tool.poetry.urls]` table comes first, then homepage, repository, documentation) is fixed with a test red by hand. Stopped at round 8, not converged; last edits not re-read. Round-8 B items are not fixed.
