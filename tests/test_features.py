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
