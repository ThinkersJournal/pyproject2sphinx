# README claims and the tests that hold them

Checked 2026-12-24 against this branch; rows for the feature head added 2026-12-26 (not rebased onto `floor-313` yet; hand breaks in `.lane-state/pytools-breaks/hb-p2s*.py`). Test names are in `tests/`.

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
| There is no `pyproject2sphinx` command (removed; the README no longer mentions one) | `test_there_is_no_command_module`, `test_the_package_declares_no_console_script_and_no_click_dependency`, `test_the_readme_no_longer_mentions_a_command` |
| `ProjectMetadata` lists name, version, description, authors (names only), then one `label: url` bullet per URL, in that order; absent fields are left out | `test_project_metadata_lists_name_version_description_authors_and_urls`, `test_project_metadata_reads_poetry_without_the_email_addresses`, `test_project_metadata_skips_what_the_file_does_not_give` |
| `[project]` is used whole if present, Poetry only otherwise | `test_project_table_wins_over_poetry_as_a_whole`, `test_a_project_table_equal_to_the_poetry_table_is_still_the_project_table` |
| `ProjectMetadata` with neither table renders nothing | `test_project_metadata_with_neither_table_renders_nothing` |
| `GroupDependencies` is one bullet per group, from `[dependency-groups]` (include tables skipped) or else Poetry groups; `[dependency-groups]` wins when both exist | `test_group_dependencies_list_each_poetry_group`, `test_group_dependencies_read_pep_735_groups_when_poetry_has_none`, `test_group_dependencies_prefer_dependency_groups_when_both_exist`, `test_group_dependencies_skip_include_group_tables` |
| `GroupDependencies` with no groups renders nothing; the other directives ignore groups | `test_group_dependencies_with_no_groups_render_nothing`, `test_the_other_directives_still_ignore_groups` |
| Python 3.13+ and Sphinx 9.2.0+ | `test_the_readme_floor_matches_the_declared_requirements` (reads the README sentence and the Development line against `requires-python` and the `sphinx` pin; fails when either README number is changed, checked by hand) |
| Install with `pip install .`; dev commands | not tested (commands, not behaviour) |

| Editing the file triggers a rebuild of the pages that use it | `test_editing_the_file_rebuilds_the_pages_that_use_it` |
| An argument or content is a docutils error and renders nothing | `test_an_argument_or_content_is_an_error_and_renders_nothing` (argument), `test_content_given_to_a_directive_is_an_error_and_renders_nothing` (content) |
| A list of alternative Poetry constraints is optional only when every one is | `test_poetry_list_of_optional_constraints_is_optional`, `test_a_mixed_or_empty_list_of_poetry_constraints_is_required` |
| `docutils>=0.23.1` is a direct dependency | `test_the_package_asks_for_the_fixed_docutils` |
| Poetry rendering (`name version`, `*`, git or path as the name alone), missing file and invalid TOML, dynamic fallback | `test_poetry_entries_with_tables_lists_and_stars`, `test_a_missing_file_logs_an_error_and_renders_nothing`, `test_a_file_that_is_not_toml_stops_the_build`, `test_dynamic_dependencies_fall_back_to_poetry_or_render_nothing` |

Untested: 0. Not tested: 1 (the install and development commands).
