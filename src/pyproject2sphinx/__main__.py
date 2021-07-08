"""Command-line interface."""
import click


@click.command()
@click.version_option()
def main() -> None:
    """Pyproject2Sphinx."""


if __name__ == "__main__":
    main(prog_name="pyproject2sphinx")  # pragma: no cover
