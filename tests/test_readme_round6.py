"""Round 6 reader gaps: facts the README now states, pinned to the code."""

from pyproject2sphinx.pyproject2sphinx import dependency_groups, extras, project_metadata


def test_project_urls_are_listed_whatever_their_value_type() -> None:
    data = {"project": {"urls": {"N": 5, "L": ["x"], "S": "https://e.org"}}}
    assert project_metadata(data) == ["N: 5", "L: ['x']", "S: https://e.org"]


def test_poetry_urls_table_keeps_non_string_values_too() -> None:
    data = {"tool": {"poetry": {"urls": {"N": 5}}}}
    assert project_metadata(data) == ["N: 5"]


def test_extras_groups_and_urls_keep_file_order() -> None:
    data = {
        "project": {
            "optional-dependencies": {"z": ["a"], "b": ["c"]},
            "urls": {"Z": "1", "A": "2"},
        },
        "dependency-groups": {"y": ["p"], "c": ["q"]},
    }
    assert list(extras(data)) == ["z", "b"]
    assert list(dependency_groups(data)) == ["y", "c"]
    assert project_metadata(data) == ["Z: 1", "A: 2"]
