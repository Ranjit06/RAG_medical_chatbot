"""
Setup Script for RAG Medical Bot
--------------------------------

This script is used to define and configure the packaging and distribution of the RAG Medical Bot project.
It uses setuptools to handle dependency installation, versioning, and package metadata.

Features:
- Reads dependencies from `requirements.txt`.
- Packages all modules and submodules using `find_packages()`.
- Defines metadata like project name, version, and author.

Usage:
    > pip install -e .
    OR
    > python setup.py install

Future Scope:
-------------
- Add support for `entry_points` to define CLI tools or scripts.
- Include project description, license, and long_description from README.md.
- Support extras_require for optional features (e.g., GPU support, dev tools).
- Integrate versioning tools like `setuptools_scm`.
- Add classifiers for PyPI compatibility and discoverability.

This script helps in managing dependencies and simplifies deployment and distribution.
"""

from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="RAG Medcal Bot",
    version="0.1",
    author="Ranjit Basantia",
    packages=find_packages(),
    install_requires = requirements,
)