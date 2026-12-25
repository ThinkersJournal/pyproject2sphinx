"""README claims that no other test held."""

import re
import tomllib
from pathlib import Path

import pytest

from .test_directives import build


def test_the_search_stops_at_the_nearest_file_whatever_it_holds(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "pyproject.toml").write_text("[tool.other]\nx = 1\n", encoding="utf-8")

    text = build(tmp_path, '[project]\ndependencies = ["far"]\n', "Dependencies")

    assert "far" not in text


def test_optional_dependencies_list_a_package_once(tmp_path: Path) -> None:
    pyproject = """
[project.optional-dependencies]
a = ["rich", "httpx"]
b = ["rich"]
"""
    text = build(tmp_path, pyproject, "OptionalDependencies")

    assert text.count("rich") == 1
    assert text.count("httpx") == 1


def test_project_tables_win_over_poetry_when_present(tmp_path: Path) -> None:
    pyproject = """
[project]
dependencies = ["from-project"]
[project.optional-dependencies]
extra = ["opt-project"]
[tool.poetry.dependencies]
from-poetry = "^1"
opt-poetry = {version = "^1", optional = true}
"""
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    deps = build(tmp_path / "a", pyproject, "Dependencies")
    optional = build(tmp_path / "b", pyproject, "OptionalDependencies")

    assert "from-project" in deps and "from-poetry" not in deps
    assert "opt-project" in optional and "opt-poetry" not in optional


def test_dependency_groups_are_not_read(tmp_path: Path) -> None:
    pyproject = """
[project]
dependencies = ["real"]
[dependency-groups]
dev = ["group-pkg"]
[tool.poetry.group.dev.dependencies]
poetry-group-pkg = "^1"
"""
    for directive in ("Dependencies", "OptionalDependencies", "ExtraDependencies"):
        (tmp_path / directive).mkdir()
        text = build(tmp_path / directive, pyproject, directive)
        assert "group-pkg" not in text


@pytest.mark.parametrize(
    "directive", ["Dependencies", "OptionalDependencies", "ExtraDependencies"]
)
def test_a_directive_with_nothing_to_list_renders_nothing(
    tmp_path: Path, directive: str
) -> None:
    text = build(tmp_path, "[project]\nname = 'x'\n", directive)

    assert text.split() == ["Page", "****"]


ROOT = Path(__file__).resolve().parent.parent


def test_the_readme_floor_matches_the_declared_requirements() -> None:
    """The README says which Python and Sphinx it needs; pyproject.toml must agree."""
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    readme = (ROOT / "README.rst").read_text(encoding="utf-8")

    claimed = re.search(
        r"Python (\d+\.\d+) or newer and Sphinx (\d+(?:\.\d+)*) or newer", readme
    )
    assert claimed, "the README no longer states the floor in that sentence"
    assert project["requires-python"] == f">={claimed[1]}"
    assert f"sphinx>={claimed[2]}" in project["dependencies"]
    assert f"Python {claimed[1]} or newer and `uv" in readme  # the Development section


def test_entries_are_bullets_in_file_order_written_as_in_the_file(tmp_path: Path) -> None:
    pyproject = """
[project]
dependencies = ["zeta>=1; python_version<'3.9'", "Foo_Bar", "alpha"]
"""
    text = build(tmp_path, pyproject, "dependencies")

    lines = [line for line in text.splitlines() if line.startswith("* ")]
    assert lines == ["* zeta>=1; python_version<'3.9'", "* Foo_Bar", "* alpha"]


def test_poetry_optional_entries_are_only_in_optional_and_extras_come_from_poetry(
    tmp_path: Path,
) -> None:
    from .test_directives import POETRY

    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    deps = build(tmp_path / "a", POETRY, "Dependencies")
    extras = build(tmp_path / "b", POETRY, "ExtraDependencies")

    assert "* click ^8" in deps and "rich" not in deps and "python" not in deps
    assert "* cli: rich" in extras


def test_a_missing_file_logs_an_error_and_renders_nothing(tmp_path: Path) -> None:
    from io import StringIO

    from sphinx.application import Sphinx
    from sphinx.util.docutils import docutils_namespace

    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text("Page\n====\n\n.. Dependencies::\n", encoding="utf-8")
    warnings = StringIO()
    with docutils_namespace():
        Sphinx(
            docs,
            docs,
            tmp_path / "out",
            tmp_path / "dt",
            "text",
            status=None,
            warning=warnings,
        ).build()

    assert "no pyproject.toml" in warnings.getvalue()
    assert (tmp_path / "out" / "index.txt").read_text(encoding="utf-8").split() == [
        "Page",
        "****",
    ]


def test_a_file_that_is_not_toml_stops_the_build(tmp_path: Path) -> None:
    with pytest.raises(tomllib.TOMLDecodeError):
        build(tmp_path, "[project\n", "Dependencies")


def test_an_empty_project_table_still_wins_and_repeats_are_exact_text(tmp_path: Path) -> None:
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    empty = """
[project.optional-dependencies]
[tool.poetry.extras]
cli = ["rich"]
"""
    extras = build(tmp_path / "a", empty, "ExtraDependencies")
    assert "rich" not in extras

    repeats = """
[project.optional-dependencies]
a = ["Rich", "rich", "rich"]
b = ["Rich"]
"""
    lines = build(tmp_path / "b", repeats, "OptionalDependencies").splitlines()
    assert [line for line in lines if line.startswith("* ")] == ["* Rich", "* rich"]


def test_poetry_entries_with_tables_lists_and_stars(tmp_path: Path) -> None:
    pyproject = """
[tool.poetry.dependencies]
python = "^3.12"
a = {git = "https://example.test/a"}
b = "*"
c = [{version = "^1", python = "<3.9"}, {version = "^2"}]
d = {version = "^3", extras = ["e"]}
[tool.poetry.extras]
empty = []
z = ["a"]
"""
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    deps = build(tmp_path / "a", pyproject, "Dependencies")
    extras = build(tmp_path / "b", pyproject, "ExtraDependencies")

    assert [x for x in deps.splitlines() if x.startswith("* ")] == [
        "* a",
        "* b *",
        "* c",
        "* d ^3",
    ]
    assert [x for x in extras.splitlines() if x.startswith("* ")] == ["* empty:", "* z: a"]


def test_an_argument_or_content_is_an_error_and_renders_nothing(tmp_path: Path) -> None:
    from io import StringIO

    from sphinx.application import Sphinx
    from sphinx.util.docutils import docutils_namespace

    docs = tmp_path / "docs"
    docs.mkdir()
    (tmp_path / "pyproject.toml").write_text(
        '[project]\ndependencies = ["x"]\n', encoding="utf-8"
    )
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text("Page\n====\n\n.. Dependencies:: arg\n", encoding="utf-8")
    warnings = StringIO()
    with docutils_namespace():
        Sphinx(
            docs,
            docs,
            tmp_path / "out",
            tmp_path / "dt",
            "text",
            status=None,
            warning=warnings,
        ).build()

    assert "no content permitted" in warnings.getvalue()
    assert "x" not in (tmp_path / "out" / "index.txt").read_text(encoding="utf-8")


def test_dynamic_dependencies_fall_back_to_poetry_or_render_nothing(tmp_path: Path) -> None:
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    dynamic = '[project]\ndynamic = ["dependencies"]\n'
    nothing = build(tmp_path / "a", dynamic, "Dependencies")
    poetry = build(
        tmp_path / "b", dynamic + '[tool.poetry.dependencies]\nrich = "^13"\n', "Dependencies"
    )

    assert nothing.split() == ["Page", "****"]
    assert "* rich ^13" in poetry


def test_a_mixed_or_empty_list_of_poetry_constraints_is_required(tmp_path: Path) -> None:
    pyproject = """
[tool.poetry.dependencies]
both = [{version = "^1", optional = true}, {version = "^2", optional = true}]
mixed = [{version = "^1", optional = true}, {version = "^2"}]
empty = []
"""
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    deps = build(tmp_path / "a", pyproject, "Dependencies")
    optional = build(tmp_path / "b", pyproject, "OptionalDependencies")

    assert "both" not in deps and "both" in optional
    assert "mixed" in deps and "mixed" not in optional
    assert "empty" in deps and "empty" not in optional


def test_the_package_asks_for_the_fixed_docutils() -> None:
    project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]

    assert "docutils>=0.23.1" in [dep.replace(" ", "") for dep in project["dependencies"]]


def test_editing_the_file_rebuilds_the_pages_that_use_it(tmp_path: Path) -> None:
    import os
    from io import StringIO

    from sphinx.application import Sphinx
    from sphinx.util.docutils import docutils_namespace

    docs = tmp_path / "docs"
    docs.mkdir()
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text('[project]\ndependencies = ["first"]\n', encoding="utf-8")
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text("Page\n====\n\n.. Dependencies::\n", encoding="utf-8")

    def run() -> str:
        with docutils_namespace():
            Sphinx(
                docs,
                docs,
                tmp_path / "out",
                tmp_path / "dt",
                "text",
                status=None,
                warning=StringIO(),
            ).build()
        return (tmp_path / "out" / "index.txt").read_text(encoding="utf-8")

    assert "first" in run()
    pyproject.write_text('[project]\ndependencies = ["second"]\n', encoding="utf-8")
    os.utime(pyproject, (pyproject.stat().st_atime + 10, pyproject.stat().st_mtime + 10))
    again = run()
    assert "second" in again and "first" not in again


def test_content_given_to_a_directive_is_an_error_and_renders_nothing(tmp_path: Path) -> None:
    from io import StringIO

    from sphinx.application import Sphinx
    from sphinx.util.docutils import docutils_namespace

    docs = tmp_path / "docs"
    docs.mkdir()
    (tmp_path / "pyproject.toml").write_text(
        '[project]\ndependencies = ["x"]\n', encoding="utf-8"
    )
    (docs / "conf.py").write_text('extensions = ["pyproject2sphinx"]\n', encoding="utf-8")
    (docs / "index.rst").write_text(
        "Page\n====\n\n.. Dependencies::\n\n   some content\n", encoding="utf-8"
    )
    warnings = StringIO()
    with docutils_namespace():
        Sphinx(
            docs,
            docs,
            tmp_path / "out",
            tmp_path / "dt",
            "text",
            status=None,
            warning=warnings,
        ).build()

    assert "no content permitted" in warnings.getvalue()
    assert "x" not in (tmp_path / "out" / "index.txt").read_text(encoding="utf-8")
