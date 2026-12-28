"""README facts that were once left unsaid."""

from io import StringIO
from pathlib import Path

from sphinx.application import Sphinx
from sphinx.util.docutils import docutils_namespace

from .test_directives import build


def test_project_urls_are_labelled_with_their_keys_as_written(tmp_path: Path) -> None:
    pyproject = """
[project]
name = "x"
[project.urls]
Home-Page = "https://example.org/home"
Source = "https://example.org/src"
"""
    text = build(tmp_path, pyproject, "ProjectMetadata")

    assert "Home-Page: https://example.org/home" in text
    assert "Source: https://example.org/src" in text
    assert text.index("Home-Page") < text.index("Source")


def test_a_poetry_table_with_markers_only_shows_the_name_alone(tmp_path: Path) -> None:
    pyproject = """
[tool.poetry.dependencies]
python = "^3.13"
colorama = {markers = "sys_platform == 'win32'"}
click = {version = "^8", markers = "sys_platform == 'win32'"}
"""
    text = build(tmp_path, pyproject, "Dependencies")

    assert "colorama" in text
    assert "colorama {" not in text
    assert "colorama sys_platform" not in text
    assert "click ^8" in text


def test_a_missing_file_fails_a_warnings_as_errors_build(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text("Page\n====\n\n.. Dependencies::\n", encoding="utf-8")
    warnings = StringIO()
    with docutils_namespace():
        app = Sphinx(
            docs,
            docs,
            tmp_path / "out",
            tmp_path / "doctrees",
            "text",
            status=None,
            warning=warnings,
            warningiserror=True,
        )
        app.build()

    assert "no pyproject.toml in" in warnings.getvalue()
    assert app.statuscode != 0


def test_poetry_url_keys_overwrite_a_same_named_url_in_place(tmp_path: Path) -> None:
    pyproject = """
[tool.poetry]
name = "x"
homepage = "https://example.org/key"
repository = 5

[tool.poetry.urls]
homepage = "https://example.org/table"
Homepage = "https://example.org/upper"
repository = "https://example.org/repo-table"
Other = "https://example.org/other"
"""
    text = build(tmp_path, pyproject, "ProjectMetadata")

    assert text.count("homepage:") == 1
    assert "homepage: https://example.org/key" in text
    assert "https://example.org/table" not in text
    assert "Homepage: https://example.org/upper" in text
    assert "repository: https://example.org/repo-table" in text
    assert text.index("homepage:") < text.index("Homepage:") < text.index("Other:")


def test_project_urls_ignore_nonstring_values(tmp_path: Path) -> None:
    pyproject = """
[project]
name = "x"
[project.urls]
Homepage = "https://example.org/home"
BadNumber = 5
BadBoolean = true
BadArray = ["https://example.org/ignored"]
BadTable = {url = "https://example.org/ignored"}
Source = "https://example.org/src"
"""
    text = build(tmp_path, pyproject, "ProjectMetadata")

    assert "Homepage: https://example.org/home" in text
    assert "Source: https://example.org/src" in text
    assert all(
        label not in text for label in ("BadNumber", "BadBoolean", "BadArray", "BadTable")
    )
    assert text.index("Homepage:") < text.index("Source:")


def test_poetry_urls_ignore_nonstring_values_and_keep_valid_overrides(tmp_path: Path) -> None:
    pyproject = """
[tool.poetry]
name = "x"
homepage = "https://example.org/key"
repository = 5

[tool.poetry.urls]
homepage = 42
BadNumber = 5
Homepage = "https://example.org/upper"
BadArray = ["https://example.org/ignored"]
repository = "https://example.org/repo-table"
"""
    text = build(tmp_path, pyproject, "ProjectMetadata")

    assert "homepage: https://example.org/key" in text
    assert "Homepage: https://example.org/upper" in text
    assert "repository: https://example.org/repo-table" in text
    assert "BadNumber" not in text and "BadArray" not in text
    assert text.index("homepage:") < text.index("Homepage:") < text.index("repository:")
