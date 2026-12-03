"""Backward-compatibility shim for ``quantum_debugger`` -> ``qscope``.

``quantum-debugger`` has been renamed to ``qscope`` (QScope). Importing
``quantum_debugger`` or any of its submodules transparently forwards to
``qscope`` so existing code continues to work.
"""

import importlib
import importlib.abc
import importlib.util
import sys
import warnings

warnings.warn(
    "The 'quantum_debugger' package has been renamed to 'qscope'. "
    "Please update imports to 'import qscope' (pip install qscope).",
    DeprecationWarning,
    stacklevel=2,
)


class _QScopeAliasFinder(importlib.abc.MetaPathFinder):
    """Redirect ``quantum_debugger.*`` imports to ``qscope.*``."""

    _PREFIX = "quantum_debugger."

    def find_spec(self, fullname, path=None, target=None):
        if not fullname.startswith(self._PREFIX):
            return None
        target_name = "qscope." + fullname[len(self._PREFIX) :]
        spec = importlib.util.find_spec(target_name)
        if spec is None:
            return None
        return importlib.util.spec_from_loader(
            fullname,
            _QScopeAliasLoader(target_name),
            is_package=spec.submodule_search_locations is not None,
        )


class _QScopeAliasLoader(importlib.abc.Loader):
    def __init__(self, target_name: str) -> None:
        self._target_name = target_name

    def create_module(self, spec):
        module = importlib.import_module(self._target_name)
        sys.modules[spec.name] = module
        return module

    def exec_module(self, module):
        pass


if not any(isinstance(f, _QScopeAliasFinder) for f in sys.meta_path):
    sys.meta_path.insert(0, _QScopeAliasFinder())

_qscope = importlib.import_module("qscope")
__all__ = getattr(_qscope, "__all__", [])
__version__ = _qscope.__version__


def __getattr__(name: str):
    return getattr(_qscope, name)


def __dir__():
    return dir(_qscope)
