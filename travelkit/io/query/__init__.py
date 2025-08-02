from . import _yaml
from .registry import io_registry

_yaml.register_yaml_handlers(io_registry)
