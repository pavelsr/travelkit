from typing import Any


class IORegistry:
    """
    Central registry for importers and exporters by format.

    This class maintains mappings of available importers and exporters for different data formats.
    It provides methods to register and retrieve these handlers, as well as convenience methods
    for directly dumping objects to strings and loading objects from strings in specified formats.

    Attributes:
        importers (dict): Mapping of format strings to importer instances.
        exporters (dict): Mapping of format strings to exporter instances.
    """

    """
    Initializes the registry with empty dictionaries for importers and exporters.

    Attributes:
        importers (dict): A dictionary to store importers.
        exporters (dict): A dictionary to store exporters.
    """

    def __init__(self):
        self.importers = {}
        self.exporters = {}

    """
    Registers an importer for a specific format.

    Args:
        fmt (str): The format identifier for which the importer is being registered.
        importer: The importer object or function to be registered for the specified format.
    """

    def register_importer(self, fmt: str, importer):
        self.importers[fmt] = importer

    """
    Registers an exporter for a specific format.

    Args:
        fmt (str): The format identifier for which the exporter is being registered.
        exporter: The exporter instance to be registered for the specified format.
    """

    def register_exporter(self, fmt: str, exporter):
        self.exporters[fmt] = exporter

    """
    Retrieves the importer associated with the specified format.

    Args:
        fmt (str): The format for which to retrieve the importer.

    Returns:
        The importer associated with the specified format.

    Raises:
        ValueError: If no importer is registered for the specified format.
    """

    def get_importer(self, fmt: str):
        if fmt not in self.importers:
            raise ValueError(f"No importer registered for format '{fmt}'")
        return self.importers[fmt]

    """
    Retrieves the exporter for the specified format.

    Args:
        fmt (str): The format for which to retrieve the exporter.

    Returns:
        The exporter associated with the specified format.

    Raises:
        ValueError: If no exporter is registered for the given format.
    """

    def get_exporter(self, fmt: str):
        if fmt not in self.exporters:
            raise ValueError(f"No exporter registered for format '{fmt}'")
        return self.exporters[fmt]

    """
    Saves the given object in the specified format using the appropriate exporter.

    Args:
        obj (Any): The object to be saved.
        fmt (str): The format in which the object should be saved.

    Returns:
        str: The result of the save operation performed by the exporter.
    """

    def save(self, obj: Any, fmt: str) -> str:
        exporter = self.get_exporter(fmt)
        return exporter.save(obj)

    """
    Loads data from a string in the specified format into a dictionary.

    Args:
        data (str): The input data string to be loaded.
        fmt (str): The format of the input data.

    Returns:
        dict: The loaded data as a dictionary.

    Notes:
        This method uses an importer retrieved by `get_importer` based on the specified format.
    """

    def load(self, data: str, fmt: str) -> dict:
        importer = self.get_importer(fmt)
        return importer.load(data)


# Create singleton instance
io_registry = IORegistry()
