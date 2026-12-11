from setuptools import setup
from setuptools_scm import ScmVersion

def my_version_scheme(version: ScmVersion) -> str:
    from setuptools_scm.version import guess_next_version
    return version.format_next_version(guess_next_version, "{guessed}b{distance}")

setup(use_scm_version={"version_scheme": my_version_scheme})

