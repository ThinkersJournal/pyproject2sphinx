"""Build small Sphinx projects that use the directives."""

from io import StringIO
from pathlib import Path

import pytest
from sphinx.application import Sphinx
from sphinx.util.docutils import docutils_namespace

PEP621 = """
[project]
dependencies = ["click>=8"]
[project.optional-dependencies]
cli = ["rich"]
all = ["rich", "httpx"]
"""

POETRY = """
[tool.poetry.dependencies]
python = "^3.12"
click = "^8"
rich = {version = "^13", optional = true}
[tool.poetry.extras]
cli = ["rich"]
"""


def build(root: Path, pyproject: str, directive: str) -> str:
    """Build a one-page project and return its text output."""
    docs = root / "docs"
    docs.mkdir(exist_ok=True)
    (root / "pyproject.toml").write_text(pyproject, encoding="utf-8")
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text(f"Page\n====\n\n.. {directive}::\n", encoding="utf-8")
    warnings = StringIO()
    out = root / "out"
    with docutils_namespace():
        app = Sphinx(docs, docs, out, root / "doctrees", "text", status=None, warning=warnings)
        app.build()
    assert warnings.getvalue() == ""
    return (out / "index.txt").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    ("pyproject", "directive", "present", "absent"),
    [
        (PEP621, "Dependencies", ["click>=8"], ["rich"]),
        (PEP621, "OptionalDependencies", ["rich", "httpx"], ["click"]),
        (PEP621, "ExtraDependencies", ["cli: rich", "all: rich, httpx"], ["click"]),
        (POETRY, "Dependencies", ["click ^8"], ["rich", "python"]),
        (POETRY, "OptionalDependencies", ["rich ^13"], ["click"]),
        (POETRY, "ExtraDependencies", ["cli: rich"], ["click"]),
    ],
)
def test_directive(
    tmp_path: Path, pyproject: str, directive: str, present: list[str], absent: list[str]
) -> None:
    """Each directive lists its own dependencies and no others."""
    text = build(tmp_path, pyproject, directive)
    for item in present:
        assert item in text
    for item in absent:
        assert item not in text


def test_the_nearest_pyproject_wins(tmp_path: Path) -> None:
    """A file in the source directory is read before one above it."""
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "pyproject.toml").write_text(
        '[project]\ndependencies = ["near"]\n', encoding="utf-8"
    )
    text = build(tmp_path, '[project]\ndependencies = ["far"]\n', "Dependencies")
    assert "near" in text
    assert "far" not in text


@pytest.mark.parametrize(
    ("directive", "present", "absent"),
    [
        ("Dependencies", "click", "numpy"),
        ("OptionalDependencies", "numpy", "click"),
    ],
)
def test_poetry_list_of_optional_constraints_is_optional(
    tmp_path: Path, directive: str, present: str, absent: str
) -> None:
    """Poetry allows one constraint per Python version, each of them optional."""
    pyproject = """
[tool.poetry.dependencies]
click = "^8"
numpy = [
    {version = "^1", python = "<3.13", optional = true},
    {version = "^2", python = ">=3.13", optional = true},
]
"""
    text = build(tmp_path, pyproject, directive)
    assert present in text
    assert absent not in text
