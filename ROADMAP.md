# Roadmap

1. Done (branch `features`): a `ProjectMetadata` directive lists name, version, description, authors (names only) and URLs. Additive.
2. Done (branch `features`): a `GroupDependencies` directive lists `[dependency-groups]` or else Poetry's groups; the other three directives still ignore groups. Additive.
3. Done (branch `features`): the do-nothing `pyproject2sphinx` command, its `click` dependency and its docs page are removed. Breaking.
4. A fresh reader given only the README uses the extension with no guesses; fix what they guess.
5. Keep dependencies at their latest versions and the newest Python in CI.
6. Sweep open issues and PRs weekly until each has a disposition.
7. Mutation test the package and record the tool and baseline. Baseline 2026-12-24: cosmic-ray 8.9.0 on `src/pyproject2sphinx`, 45 of 53 mutants killed (equivalent mutants not removed). Round 1 (e3221f0): 49 of 53 killed, 4 survived, all equivalent (reasoned, not proven): `_is_optional` returns a bool, so `is` and `==` agree (line 40 of `pyproject2sphinx.py`); the three changed `__name__ == "__main__"` comparisons agree for the names Python gives this module. **Full run at 35d2590 (Python 3.13.15): 53 listed, 49 killed, 4 survived, 0 timeouts; rerun at 139016f on 3.14.7 gave the same counts; supersedes the rounds above; classes in MUTATION.md.**
8. Publish to PyPI.

Note (read 2026-12-24): the name `pyproject2sphinx` exists on TestPyPI (https://test.pypi.org/pypi/pyproject2sphinx/json, HTTP 200) and not on PyPI (https://pypi.org/pypi/pyproject2sphinx/json, HTTP 404). They are separate indexes.
