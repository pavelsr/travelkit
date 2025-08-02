from collections import OrderedDict
from typing import Any, Dict

import yaml

from ._base import ExporterBase, ImporterBase
from .registry import io_registry

"""
A YAML importer that converts YAML formatted data into a Python dictionary.

This class extends ImporterBase and provides functionality to parse YAML strings into
a dictionary representation.

Methods:
    load(data: str) -> Dict[str, Any]:
        Parses the input YAML string and returns its dictionary representation.

Args:
    data: A string containing YAML formatted data.

Returns:
    A dictionary representing the parsed YAML structure.

Example:
    >>> importer = YamlImporter()
    >>> importer.load("key: value")
    {'key': 'value'}
"""


class YamlImporter(ImporterBase):
    def load(self, data: str) -> Dict[str, Any]:
        return yaml.safe_load(data)


class YamlExporter(ExporterBase):
    def save(self, obj: Dict[str, Any]) -> str:
        # Convert OrderedDict to a standard dict but preserve key order
        def dict_representer(dumper, data):
            return dumper.represent_dict(data.items())

        # Register the custom representer
        yaml.add_representer(OrderedDict, dict_representer)
        return yaml.dump(obj, default_flow_style=False, allow_unicode=True)


# Register YAML format in the registry
def register_yaml_handlers(io_registry):
    io_registry.register_importer("yaml", YamlImporter())
    io_registry.register_exporter("yaml", YamlExporter())
