# Changelog

## Unreleased (the number is allocated at gate time)

- `ProjectMetadata` leaves out an author name that is only an email address (`a@b.com`); `Name <email>` and table forms were already handled.
- Docstrings for the directives and `setup`.

## 0.3.0 - 2026-12-27 (allocated by pm-assist; Breaking: pre-1.0 minor bump)

- **Breaking:** the `pyproject2sphinx` command (it did nothing) and the `click` dependency are removed.
- New `GroupDependencies` directive: each dependency group with its packages.
- New `ProjectMetadata` directive: name, version, description, authors (names only) and URLs.
- The README says what `GroupDependencies` lists (every Poetry entry, `python` included), where `ProjectMetadata` takes its URLs, and that a file with only `[dependency-groups]` still renders groups.

## 0.2.0 - 2026-12-26 (allocated by pm-assist; Breaking: pre-1.0 minor bump)

- **Breaking:** the minimum Python is now 3.13; 3.12 users stay on the previous release.
- **Breaking:** the minimum Sphinx is now 9.2.0 (was 9.1.1), and `docutils>=0.23.1` is a direct dependency (the fixed TeX-injection releases).
- A Poetry dependency written as a list of alternative constraints is optional only if every constraint in it is `optional = true`; an empty list is required.
