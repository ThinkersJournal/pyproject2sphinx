pyproject2sphinx
================

A Sphinx extension that lists the dependencies in ``pyproject.toml``. Work in progress: it
is not published to PyPI and its interface can change.

Install
-------

Python 3.13 or newer and Sphinx 9.2.0 or newer. From a clone of
https://github.com/ThinkersJournal/pyproject2sphinx, into the environment that builds your docs:

.. code:: console

   $ pip install .

Usage
-----

In ``conf.py``:

.. code:: python

   extensions = ["pyproject2sphinx"]

In a page:

.. code:: rst

   .. Dependencies::

   .. OptionalDependencies::

   .. ExtraDependencies::

   .. ProjectMetadata::

   .. GroupDependencies::

``Dependencies`` lists what is always installed, ``OptionalDependencies`` what is installed
only on request, and ``ExtraDependencies`` each extra with its packages. The ``[project]``
table and Poetry's ``[tool.poetry]`` table are both read, from the first ``pyproject.toml``
in the Sphinx source directory (not the directory holding ``conf.py``) or above it, up to the filesystem root (it does not stop at a git root). The search stops at that file, whatever it holds: if it has neither table, ``Dependencies``, ``OptionalDependencies``, ``ExtraDependencies`` and ``ProjectMetadata`` render nothing (``GroupDependencies`` still reads a ``[dependency-groups]`` table) and no farther file is tried.

``ProjectMetadata`` lists, one bullet each and in this order, ``name: ``, ``version: ``, ``description: ``, ``authors: `` (names only, comma separated, never the email addresses: a trailing ``<...>`` is dropped, and a name that is just an address such as ``a@b.com`` is left out) and then one ``label: url`` bullet per URL. A field the file does not give is left out. The ``[project]`` table is used if the file has one, whole (an empty ``[project]`` table counts, so Poetry's name and the rest are not read), and Poetry's ``[tool.poetry]`` only otherwise; for ``[project]`` the URLs are the entries of ``[project.urls]``, each labelled with its key as written, and for Poetry they are ``[tool.poetry.urls]`` followed by ``homepage``, ``repository`` and ``documentation``, those three labels being the literal lowercase key names; a ``[tool.poetry.urls]`` entry with the same label (matched exactly, so ``Homepage`` is a different label) is not repeated but takes the value of the ``[tool.poetry]`` key, staying in its own position, and a ``homepage``, ``repository`` or ``documentation`` key whose value is not a string is ignored. A ``[project.urls]`` or ``[tool.poetry.urls]`` entry is listed whatever its value type (a value that is not a string shows as its Python text). Extras, groups and ``[project.urls]`` entries are listed in the order they appear in the file; Poetry URLs follow the order given above.

``GroupDependencies`` is one bullet per group, ``name: package, package``, from ``[dependency-groups]`` (entries that are ``{include-group = ...}`` tables are skipped) or, if the file has no ``[dependency-groups]``, from Poetry's ``[tool.poetry.group.<name>.dependencies]`` (written ``name constraint``; every entry is listed, optional ones and a ``python`` entry included). A group with no packages shows as ``name:``.

Extras are the only optional dependencies in ``[project]``, so ``OptionalDependencies`` is the
flat list of every package in any extra, without repeats (the same text twice; the first keeps its place), and ``ExtraDependencies`` groups the
same packages by extra. In a file with no ``[project.optional-dependencies]``, ``OptionalDependencies`` lists Poetry's
entries marked ``optional = true``, whether or not an extra names them (Poetry's ``ExtraDependencies`` come from ``[tool.poetry.extras]`` alone, so an optional entry in no extra is not in any extra). Where a file has both tables, ``project.dependencies`` and
``project.optional-dependencies`` each win over their Poetry counterpart when the key is there, even if it is empty.
A ``[project]`` that gives its dependencies as ``dynamic`` has no ``dependencies`` key, so Poetry's ``[tool.poetry.dependencies]`` are used, or nothing renders. ``Dependencies``, ``OptionalDependencies`` and ``ExtraDependencies`` do not read dependency groups; ``GroupDependencies`` does (below). A directive with
nothing to list renders nothing.

Each package is one bullet, in file order, written as it appears in the file (environment markers and
case kept). Poetry entries read ``name constraint``; Poetry's ``python`` entry is skipped, and
an entry marked ``optional = true`` is left out of ``Dependencies``. A list of alternative
constraints is optional only when every one is marked, so a mixed list stays in ``Dependencies``.
``ExtraDependencies`` is one bullet per extra, ``name: package, package``, from
``[project.optional-dependencies]`` or else Poetry's ``[tool.poetry.extras]``. The directive
names ignore case, and take no arguments. If no ``pyproject.toml`` is found the directive raises the same docutils error as an argument does (it fails a ``-W`` build too) and renders nothing; a file that is not valid TOML stops the build with
``tomllib.TOMLDecodeError``. Editing the file triggers a rebuild of the pages that use it; only the file actually read is tracked, so adding a closer ``pyproject.toml`` later does not. The extension has no configuration values.

In Poetry, a table with a ``version`` shows as ``name version`` (its ``extras`` and markers are
dropped), ``"*"`` as ``name *``, and a git or path table or a list of alternative constraints
as the name alone, and so does a table with markers but no ``version``. Poetry's extras list package names, shown as written. An extra with no
packages shows as ``name:``. Giving a directive an argument or content is a docutils error
(it fails a ``-W`` build) and renders nothing.

.. github-only

Development
-----------

Python 3.13 or newer and `uv <https://docs.astral.sh/uv/>`_:

.. code:: console

   $ uv sync
   $ uv run ruff check
   $ uv run mypy
   $ uv run pytest

See the `Contributor Guide <CONTRIBUTING.rst>`_.

License
-------

MIT, see `LICENSE.rst <LICENSE.rst>`_.

Credits
-------

This project was generated from
`@cjolowicz <https://github.com/cjolowicz>`_'s
`Hypermodern Python Cookiecutter <https://github.com/cjolowicz/cookiecutter-hypermodern-python>`_
template.
