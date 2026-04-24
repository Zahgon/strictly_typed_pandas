import sys
from typing import List

from ._vendor.typeguard.importhook import install_import_hook

try:
    import typeguard

    del typeguard
    TYPEGUARD_INSTALLED = True
except ImportError:
    TYPEGUARD_INSTALLED = False


def pytest_addoption(parser):
    pass


def _parse_packages(val: str) -> List[str]:
    pass


def pytest_configure(config):
    pass
