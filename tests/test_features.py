"""ROADMAP row 1: ProjectMetadata. Rows 2 and 3 follow in this file."""

from pathlib import Path

from .test_directives import build

PROJECT = """
[project]
name = "demo"
version = "1.2.3"
description = "A demo."
authors = [
  {name = "Ada Lovelace", email = "ada@example.com"},
  {email = "only@example.com"},
  {name = "Bo"},
]
[project.urls]
Homepage = "https://example.com"
Source = "https://example.com/src"
"""

POETRY = """
[tool.poetry]
name = "pdemo"
version = "0.4.0"
description = "Poetry demo."
authors = ["Cy Young <cy@example.com>", "Di"]
homepage = "https://p.example.com"
repository = "https://p.example.com/repo"
documentation = "https://p.example.com/docs"
[tool.poetry.urls]
Tracker = "https://p.example.com/issues"
"""


def _lines(text: str) -> list[str]:
    return [
        line.strip().removeprefix("* ").strip()
        for line in text.splitlines()[2:]
        if line.strip()
    ]


def test_project_metadata_lists_name_version_description_authors_and_urls(
    tmp_path: Path,
) -> None:
    text = build(tmp_path, PROJECT, "ProjectMetadata")

    assert _lines(text) == [
        "name: demo",
        "version: 1.2.3",
        "description: A demo.",
        "authors: Ada Lovelace, Bo",
        "Homepage: https://example.com",
        "Source: https://example.com/src",
    ]


def test_project_metadata_reads_poetry_without_the_email_addresses(tmp_path: Path) -> None:
    text = build(tmp_path, POETRY, "ProjectMetadata")

    assert _lines(text) == [
        "name: pdemo",
        "version: 0.4.0",
        "description: Poetry demo.",
        "authors: Cy Young, Di",
        "Tracker: https://p.example.com/issues",
        "homepage: https://p.example.com",
        "repository: https://p.example.com/repo",
        "documentation: https://p.example.com/docs",
    ]
    assert "example.com>" not in text and "cy@" not in text


def test_project_metadata_skips_what_the_file_does_not_give(tmp_path: Path) -> None:
    pyproject = '[project]\nname = "bare"\ndynamic = ["version"]\n'

    assert _lines(build(tmp_path, pyproject, "ProjectMetadata")) == ["name: bare"]


def test_project_table_wins_over_poetry_as_a_whole(tmp_path: Path) -> None:
    pyproject = '[project]\nname = "p"\n[tool.poetry]\nname = "q"\nversion = "9"\n'

    assert _lines(build(tmp_path, pyproject, "ProjectMetadata")) == ["name: p"]


def test_project_metadata_with_neither_table_renders_nothing(tmp_path: Path) -> None:
    assert build(tmp_path, "[tool.other]\nx = 1\n", "ProjectMetadata").split() == [
        "Page",
        "****",
    ]


GROUPS = """
[project]
name = "g"
dependencies = ["real"]
[tool.poetry.group.dev.dependencies]
pytest = "^9"
rich = {version = "^13", optional = true}
[tool.poetry.group.docs.dependencies]
sphinx = {version = "^9"}
[tool.poetry.group.empty.dependencies]
"""


def test_group_dependencies_list_each_poetry_group(tmp_path: Path) -> None:
    text = build(tmp_path, GROUPS, "GroupDependencies")

    assert _lines(text) == ["dev: pytest ^9, rich ^13", "docs: sphinx ^9", "empty:"]


def test_group_dependencies_read_pep_735_groups_when_poetry_has_none(tmp_path: Path) -> None:
    pyproject = '[dependency-groups]\ntest = ["pytest>=9", "coverage"]\nlint = []\n'

    assert _lines(build(tmp_path, pyproject, "GroupDependencies")) == [
        "test: pytest>=9, coverage",
        "lint:",
    ]


def test_group_dependencies_prefer_dependency_groups_when_both_exist(tmp_path: Path) -> None:
    pyproject = '[dependency-groups]\na = ["x"]\n[tool.poetry.group.b.dependencies]\ny = "1"\n'

    assert _lines(build(tmp_path, pyproject, "GroupDependencies")) == ["a: x"]


def test_group_dependencies_skip_include_group_tables(tmp_path: Path) -> None:
    pyproject = (
        '[dependency-groups]\nall = [{include-group = "test"}, "extra"]\ntest = ["t"]\n'
    )

    assert _lines(build(tmp_path, pyproject, "GroupDependencies")) == ["all: extra", "test: t"]


def test_group_dependencies_with_no_groups_render_nothing(tmp_path: Path) -> None:
    assert build(tmp_path, '[project]\nname = "x"\n', "GroupDependencies").split() == [
        "Page",
        "****",
    ]


def test_the_other_directives_still_ignore_groups(tmp_path: Path) -> None:
    for directive in ("Dependencies", "OptionalDependencies", "ExtraDependencies"):
        (tmp_path / directive).mkdir()
        assert "pytest" not in build(tmp_path / directive, GROUPS, directive)


def test_a_project_table_equal_to_the_poetry_table_is_still_the_project_table(
    tmp_path: Path,
) -> None:
    both = 'name = "same"\nhomepage = "https://h.example.com"\n'
    pyproject = f"[project]\n{both}[tool.poetry]\n{both}"

    assert _lines(build(tmp_path, pyproject, "ProjectMetadata")) == ["name: same"]


def test_group_dependencies_list_every_poetry_entry_including_python(tmp_path: Path) -> None:
    pyproject = (
        '[tool.poetry.group.dev.dependencies]\n'
        'python = "^3.13"\n'
        'rich = {version = "^13", optional = true}\n'
    )
    text = build(tmp_path, pyproject, "GroupDependencies")

    assert _lines(text) == ["dev: python ^3.13, rich ^13"]


def test_a_file_with_only_dependency_groups_renders_groups_and_nothing_else(
    tmp_path: Path,
) -> None:
    pyproject = '[dependency-groups]\ntest = ["pytest"]\n'
    others = ("Dependencies", "OptionalDependencies", "ExtraDependencies", "ProjectMetadata")

    (tmp_path / "g").mkdir()
    assert _lines(build(tmp_path / "g", pyproject, "GroupDependencies")) == ["test: pytest"]
    for directive in others:
        (tmp_path / directive).mkdir()
        assert _lines(build(tmp_path / directive, pyproject, directive)) == []


def test_a_bare_email_address_is_not_shown_as_an_author_name(tmp_path: Path) -> None:
    pyproject = (
        "[project]\n"
        'name = "demo"\n'
        "authors = [\n"
        '  "a@b.com",\n'
        '  "Ann <ann@b.com>",\n'
        '  {name = "c@d.org"},\n'
        '  {name = "Eve", email = "e@f.org"},\n'
        '  "Bo @ home",\n'
        "]\n"
    )
    text = build(tmp_path, pyproject, "ProjectMetadata")

    assert "authors: Ann, Eve, Bo @ home" in _lines(text)
    assert "@b.com" not in text and "@d.org" not in text and "@f.org" not in text


def test_setup_registers_five_directives_and_reports_the_installed_version() -> None:
    from importlib.metadata import version
    from unittest.mock import MagicMock

    from pyproject2sphinx.pyproject2sphinx import setup

    app = MagicMock()
    meta = setup(app)

    assert [call.args[0] for call in app.add_directive.call_args_list] == [
        "dependencies",
        "optionaldependencies",
        "extradependencies",
        "projectmetadata",
        "groupdependencies",
    ]
    assert meta["version"] == version("pyproject2sphinx")
    assert meta["parallel_read_safe"] is True and meta["parallel_write_safe"] is True
