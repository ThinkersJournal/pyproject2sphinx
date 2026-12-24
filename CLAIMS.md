# README claims and the tests that hold them

Checked 2026-12-24 against this branch. Test names are in `tests/`.

| README claim | Test |
| --- | --- |
| `extensions = ["pyproject2sphinx"]` loads it | `test_directive` (every build uses it) |
| The three directives list always-installed, optional, and per-extra dependencies | `test_directive` |
| `[project]` and `[tool.poetry]` are both read | `test_directive` |
| The first `pyproject.toml` in the source directory or above | `test_the_nearest_pyproject_wins` (nearer wins; the farther one is above the source directory) |
| The search stops at that file, whatever it holds | `test_the_search_stops_at_the_nearest_file_whatever_it_holds` |
| `OptionalDependencies` is the flat list of every extra's packages, without repeats; `ExtraDependencies` groups them | `test_directive`, `test_optional_dependencies_list_a_package_once` |
| In Poetry, optional means `optional = true` | `test_directive`, `test_poetry_list_of_optional_constraints_is_optional` |
| `project.*` wins over Poetry when present | `test_project_tables_win_over_poetry_when_present` |
| Dependency groups are not read | `test_dependency_groups_are_not_read` |
| A directive with nothing to list renders nothing | `test_a_directive_with_nothing_to_list_renders_nothing` |
| The `pyproject2sphinx` command does nothing yet | `test_main_succeeds` |
| Python 3.13+ and Sphinx 9.2.0+ | `test_the_readme_floor_matches_the_declared_requirements` (reads the README sentence and the Development line against `requires-python` and the `sphinx` pin; fails when either README number is changed, checked by hand) |
| Install with `pip install .`; dev commands | not tested (commands, not behaviour) |

Untested: 0. Not tested: 1 (the install and development commands).
