"""Behaviour that mutation testing showed no test was holding."""

from click.testing import CliRunner

from pyproject2sphinx.__main__ import main
from pyproject2sphinx.pyproject2sphinx import _poetry_entry, setup


def test_a_dependency_without_a_version_is_just_its_name() -> None:
    assert _poetry_entry("demo", {"git": "https://example.org/demo.git"}) == "demo"


def test_extension_declares_itself_parallel_safe() -> None:
    class App:
        def add_directive(self, name: str, directive: type) -> None:
            pass

    metadata = setup(App())  # type: ignore[arg-type]

    assert metadata["parallel_read_safe"] is True
    assert metadata["parallel_write_safe"] is True


def test_command_reports_its_version() -> None:
    result = CliRunner().invoke(main, ["--version"])

    assert result.exit_code == 0
    assert "version" in result.output
