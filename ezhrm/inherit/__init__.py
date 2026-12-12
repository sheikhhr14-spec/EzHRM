"""
ezhrm/inherit/

Extension infrastructure for EzHRM — model field injection and CBV replacement.

Key public symbols re-exported here for convenience:

    from ezhrm.inherit import EzViewInheritMixin   # view extension
    from ezhrm.inherit import EzModelBase           # model metaclass
    from ezhrm.inherit import INJECTION_MAP              # migration routing
    from ezhrm.inherit import VIEW_REGISTRY              # registered views
"""

from ezhrm.inherit.extension_registry import INJECTION_MAP
from ezhrm.inherit.model_inherit import EXTENSION_REGISTRY, EzModelBase
from ezhrm.inherit.view_inherit import EzViewInheritMixin
from ezhrm.inherit.view_registry import VIEW_REGISTRY

__all__ = [
    "EzViewInheritMixin",
    "EzModelBase",
    "INJECTION_MAP",
    "EXTENSION_REGISTRY",
    "VIEW_REGISTRY",
]
