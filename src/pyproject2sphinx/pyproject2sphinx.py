"""
PyProject2Sphinx pulls information from poetry's pyproject.toml into generated Sphinx docs.

See `our pyproject2sphinx docs <https://pyproject2sphinx.readthedocs.io/>`_ for further information.
"""
from importlib.metadata import version
from pathlib import Path

from docutils import nodes
from docutils.parsers.rst import Directive

from tomlkit import parse
from memoization import cached
import requests
from pydantic import BaseModel


class PyPiPackage(BaseModel):
    
    


def getPackageInfoFromPyPi(packageName: str) -> ****:
    PackageInfo = requests.get(packageName, timeout=3)
    ****
    

class Dependencies(Directive):
    """
    Dependencies class handles the Dependencies Sphinx directive.

    The list of dependencies are pulled from the pyproject.toml and added
    to the generated Sphinx doc as a bulleted list.
    """

    def run(self):
        """
        run is called by Sphinx when it finds the Dependencies directive in
        an input file.  The run function uses tomlkit to parse the
        pyproject.toml file and return the dependencies listed there as a
        bulleted list.

        :return: Returns the node containing the bulleted list
        :rtype: nodes.bullet_list
        """
        finished_list = nodes.bullet_list()

        pyproject_string = Path('pyproject.toml').read_text()
        pyproject = parse(pyproject_string)
        for key, value in pyproject['tool']['poetry']['dependencies']:
            ****
            finished_list.append(****)

        paragraph_node = nodes.paragraph(text='Hello World!')
        return [paragraph_node]


class OptionalDependencies(Directive):

    def run(self):
        paragraph_node = nodes.paragraph(text='Hello World!')
        return [paragraph_node]


class ExtraDependencies(Directive):

    def run(self):
        paragraph_node = nodes.paragraph(text='Hello World!')
        return [paragraph_node]


def setup(app):
    app.add_directive("Dependencies", Dependencies)
    app.add_directive("OptionalDependencies", OptionalDependencies)
    app.add_directive("ExtraDependencies", ExtraDependencies)

    return {
        'version': version('pyproject2sphinx'),
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
