"""Sphinx directives that list the dependencies in ``pyproject.toml``.

Both the ``[project]`` table and Poetry's ``[tool.poetry]`` table are read. The file is the
first ``pyproject.toml`` found in the Sphinx source directory or above it.
"""

import re
import tomllib
from importlib.metadata import version
from pathlib import Path
from typing import Any

from docutils import nodes
from sphinx.application import Sphinx
from sphinx.util.docutils import SphinxDirective


def _bullet_list(items: list[str]) -> nodes.bullet_list:
    result = nodes.bullet_list()
    for item in items:
        result += nodes.list_item("", nodes.paragraph(text=item))
    return result


def _poetry_entry(name: str, spec: Any) -> str:
    constraint = spec.get("version", "") if isinstance(spec, dict) else spec
    return f"{name} {constraint}" if isinstance(constraint, str) and constraint else name


def _is_optional(spec: Any) -> bool:
    if isinstance(spec, list):
        return bool(spec) and all(_is_optional(constraint) for constraint in spec)
    return isinstance(spec, dict) and bool(spec.get("optional"))


def _poetry_dependencies(data: dict[str, Any], optional: bool) -> list[str]:
    table = data.get("tool", {}).get("poetry", {}).get("dependencies", {})
    return [
        _poetry_entry(name, spec)
        for name, spec in table.items()
        if name != "python" and _is_optional(spec) is optional
    ]


def required_dependencies(data: dict[str, Any]) -> list[str]:
    """Return the dependencies that are always installed."""
    project = data.get("project", {})
    if "dependencies" in project:
        return list(project["dependencies"])
    return _poetry_dependencies(data, optional=False)


def extras(data: dict[str, Any]) -> dict[str, list[str]]:
    """Return the dependencies of each extra."""
    project = data.get("project", {})
    if "optional-dependencies" in project:
        return {name: list(deps) for name, deps in project["optional-dependencies"].items()}
    table = data.get("tool", {}).get("poetry", {}).get("extras", {})
    return {name: list(deps) for name, deps in table.items()}


def optional_dependencies(data: dict[str, Any]) -> list[str]:
    """Return the dependencies that are only installed on request."""
    from_extras = [dep for deps in extras(data).values() for dep in deps]
    if "optional-dependencies" in data.get("project", {}):
        return list(dict.fromkeys(from_extras))
    return _poetry_dependencies(data, optional=True)


def _author_name(author: Any) -> str:
    """Return the name of a ``[project]`` author table or a Poetry ``Name <email>`` string."""
    if isinstance(author, dict):
        name = author.get("name", "")
    else:
        name = re.sub(r"\s*<[^>]*>\s*$", "", str(author))
    return name if isinstance(name, str) else ""


def project_metadata(data: dict[str, Any]) -> list[str]:
    """Return the name, version, description, authors and URLs.

    The ``[project]`` table is used if the file has one, otherwise ``[tool.poetry]``.
    Fields the file does not give are left out, and no email address is shown.
    """
    project = data.get("project")
    poetry = data.get("tool", {}).get("poetry", {})
    table = project if isinstance(project, dict) else poetry
    items = [
        f"{key}: {table[key]}"
        for key in ("name", "version", "description")
        if isinstance(table.get(key), str) and table[key]
    ]
    names = [name for name in map(_author_name, table.get("authors", [])) if name]
    if names:
        items.append(f"authors: {', '.join(names)}")
    urls = dict(table.get("urls", {}))
    if table is poetry:
        urls.update(
            (key, table[key])
            for key in ("homepage", "repository", "documentation")
            if isinstance(table.get(key), str)
        )
    items.extend(f"{label}: {url}" for label, url in urls.items() if isinstance(url, str))
    return items


def dependency_groups(data: dict[str, Any]) -> dict[str, list[str]]:
    """Return the dependencies of each group.

    ``[dependency-groups]`` is used if the file has it (``include-group`` entries are skipped),
    otherwise Poetry's ``[tool.poetry.group.<name>.dependencies]`` tables.
    """
    if "dependency-groups" in data:
        return {
            name: [dep for dep in deps if isinstance(dep, str)]
            for name, deps in data["dependency-groups"].items()
        }
    groups = data.get("tool", {}).get("poetry", {}).get("group", {})
    return {
        name: [_poetry_entry(dep, spec) for dep, spec in group.get("dependencies", {}).items()]
        for name, group in groups.items()
    }


class _PyprojectDirective(SphinxDirective):
    """Base class: read ``pyproject.toml`` and render a list from it."""

    def items(self, data: dict[str, Any]) -> list[str]:
        raise NotImplementedError

    def run(self) -> list[nodes.Node]:
        source = Path(self.env.srcdir).resolve()
        for directory in (source, *source.parents):
            path = directory / "pyproject.toml"
            if path.is_file():
                break
        else:
            raise self.error(f"no pyproject.toml in {source} or above it")
        self.env.note_dependency(str(path))
        items = self.items(tomllib.loads(path.read_text(encoding="utf-8")))
        return [_bullet_list(items)] if items else []


class Dependencies(_PyprojectDirective):
    """List the required dependencies."""

    def items(self, data: dict[str, Any]) -> list[str]:
        return required_dependencies(data)


class OptionalDependencies(_PyprojectDirective):
    """List the optional dependencies."""

    def items(self, data: dict[str, Any]) -> list[str]:
        return optional_dependencies(data)


class ExtraDependencies(_PyprojectDirective):
    """List each extra with its dependencies."""

    def items(self, data: dict[str, Any]) -> list[str]:
        return [f"{name}: {', '.join(deps)}" for name, deps in extras(data).items()]


class ProjectMetadata(_PyprojectDirective):
    """List the name, version, description, authors and URLs."""

    def items(self, data: dict[str, Any]) -> list[str]:
        return project_metadata(data)


class GroupDependencies(_PyprojectDirective):
    """List each dependency group with its dependencies."""

    def items(self, data: dict[str, Any]) -> list[str]:
        return [
            f"{name}: {', '.join(deps)}"
            for name, deps in dependency_groups(data).items()
        ]


def setup(app: Sphinx) -> dict[str, Any]:
    """Register the directives with Sphinx."""
    # docutils lowercases the name in the source before looking it up.
    app.add_directive("dependencies", Dependencies)
    app.add_directive("optionaldependencies", OptionalDependencies)
    app.add_directive("extradependencies", ExtraDependencies)
    app.add_directive("projectmetadata", ProjectMetadata)
    app.add_directive("groupdependencies", GroupDependencies)
    return {
        "version": version("pyproject2sphinx"),
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
