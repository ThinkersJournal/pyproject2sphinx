pyproject2sphinx
================

A Sphinx extension that lists the dependencies in ``pyproject.toml``. Work in progress: it
is not published to PyPI and its interface can change.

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

``Dependencies`` lists what is always installed, ``OptionalDependencies`` what is installed
only on request, and ``ExtraDependencies`` each extra with its packages. The ``[project]``
table and Poetry's ``[tool.poetry]`` table are both read, from the first ``pyproject.toml``
in the Sphinx source directory or above it.

The ``pyproject2sphinx`` command does nothing yet.

.. github-only

Development
-----------

Python 3.12 or newer and `uv <https://docs.astral.sh/uv/>`_:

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
