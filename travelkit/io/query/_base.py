from abc import ABC, abstractmethod
from typing import Any, Dict

"""
Abstract base class for data importers.

This class provides the basic interface for importing data from different sources.
It includes methods for loading data directly from a string or from a file.

Methods:
    load: Abstract method to parse external string data into a dictionary.
    load_from_file: Method to load and parse data from a file.
"""


class ImporterBase(ABC):
    @abstractmethod
    def load(self, data: str) -> Dict[str, Any]:
        """
        Parse external string data into a dict.
        """
        pass

    # def load_from_file(self, file_path: str) -> Dict[str, Any]:
    #     if not os.path.exists(file_path):
    #         raise FileNotFoundError(f"File {file_path} does not exist")
    #     with open(file_path, 'r', encoding='utf-8') as f:
    #         return self.load(f.read())


class ExporterBase(ABC):
    @abstractmethod
    def save(self, obj: Dict[str, Any]) -> str:
        """
        Serialize dict to external string data.
        """
        pass

    # def save_to_file(self, obj: Dict[str, Any], file_path: str):
    #     with open(file_path, 'w', encoding='utf-8') as f:
    #         f.write(self.dump(obj))


class ImporterExporterBase(ImporterBase, ExporterBase):
    pass
