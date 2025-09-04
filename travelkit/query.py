from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Union, overload

from travelkit.io.query.registry import io_registry
from travelkit.point import Point
from travelkit.utils import (
    detect_format_by_ext,
    expand_date_ranges,
    expand_transport_types,
)

"""
Represents a search request for one or more travel segments.

This class provides functionality to create, load, save, and compare travel queries.
It supports initialization from parameters or from a file (YAML/JSON).
The query includes origins, destinations, dates, and optional transport types.

Attributes:
    origins (Set[Point]): Set of origin points for the query.
    destinations (Set[Point]): Set of destination points for the query.
    dates (Set[str]): Set of date strings or date ranges in ISO 8601 format.
    transport_types (Set[str]): Set of transport types (expanded from input).
    name (Optional[str]): Optional name for the query.
    comment (Optional[str]): Optional comment for the query.

Raises:
    ValueError: If required fields (origins, destinations, dates) are missing or invalid.
    FileNotFoundError: If loading from a non-existent file.
"""


class Query:
    """
    Query represents a search request for one or more travel segments.

    :param origins: Set or List of Point objects (at least one required).
    :param destinations: Set or List of Point objects (at least one required).
    :param dates: Set or List of date strings or date ranges/months in ISO 8601 formats.
    :param transport_types: Optional list of transport type strings.
    :param name: Optional query name.
    :param comment: Optional query comment.
    """

    @overload
    def __init__(
        self,
        origins: Set[Point] | List[Point],
        destinations: Set[Point] | List[Point],
        dates: Set[str] | List[str],
        transport_types: Optional[Set[str] | List[str]] = None,
        name: Optional[str] = None,
        comment: Optional[str] = None,
    ) -> None: ...

    @overload
    def __init__(self, file_path: str) -> None: ...

    def __init__(self, *args, **kwargs):
        if len(args) == 1 and isinstance(args[0], str) and Path(args[0]).exists():
            self.load_from_file(args[0])
        elif args and isinstance(args[0], dict):
            self._init_from_dict(args[0])
        else:
            origins = kwargs.get("origins")
            destinations = kwargs.get("destinations")
            dates = kwargs.get("dates")
            transport_types = kwargs.get("transport_types")
            name = kwargs.get("name")
            comment = kwargs.get("comment")

            if not all([origins, destinations, dates]):
                raise ValueError(
                    "Query requires at least origins, destinations, and dates"
                )

            if not origins:
                raise ValueError("origins must be a non-empty set or list")
            origins = set(origins)
            origins = {
                Point(settlement=x) if not isinstance(x, Point) else x for x in origins
            }

            if not destinations:
                raise ValueError("destinations must be a non-empty set or list")
            destinations = set(destinations)
            destinations = {
                Point(settlement=x) if not isinstance(x, Point) else x
                for x in destinations
            }

            dates = set(dates) if isinstance(dates, (set, list)) else {dates}
            if not dates or not all(isinstance(d, str) for d in dates):
                raise ValueError("dates must be a non-empty set or list of strings")

            self._raw_dates = dates

            # Назначение атрибутов
            self.origins = origins
            self.destinations = destinations
            # self.dates = dates
            self.transport_types = expand_transport_types(transport_types)
            self.name = name
            self.comment = comment

    @property
    def dates(self):
        if not hasattr(self, "_dates_cached") or self._dates_cached is None:
            self._dates_cached = set()
            for date_str in self._raw_dates:
                self._dates_cached.update(expand_date_ranges(date_str))
        return self._dates_cached

    def load_from_file(self, file_path: str, format: str = "yaml") -> None:
        if not Path(file_path).exists():
            raise FileNotFoundError(f"File {file_path} does not exist")
        with Path(file_path).open("r", encoding="utf-8") as f:
            data = f.read()
        query_data = io_registry.load(data, format)
        self._init_from_dict(query_data)

    def _init_from_dict(self, data: Dict[str, Any]) -> None:
        # Инициализация origins
        origins = [
            Point(settlement=x) if not isinstance(x, Point) else x
            for x in data.get("origins", [])
        ]
        origins = set(origins)

        # Инициализация destinations
        destinations = [
            Point(settlement=x) if not isinstance(x, Point) else x
            for x in data.get("destinations", [])
        ]
        destinations = set(destinations)

        # Инициализация dates
        self._raw_dates = set(data.get("dates", []))
        if not self._raw_dates or not all(isinstance(d, str) for d in self._raw_dates):
            raise ValueError("dates must be a non-empty set or list of strings")

        # Дополнительные поля
        transport_types = data.get("transport_types")
        name = data.get("name")
        comment = data.get("comment")

        # Проверки
        if not origins or not all(isinstance(p, Point) for p in origins):
            raise ValueError("origins must be a non-empty set or list of Point objects")
        if not destinations or not all(isinstance(p, Point) for p in destinations):
            raise ValueError(
                "destinations must be a non-empty set or list of Point objects"
            )

        # Назначение атрибутов
        self.origins = origins
        self.destinations = destinations
        self.transport_types = expand_transport_types(transport_types)
        self.name = name
        self.comment = comment

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert Query object to a dictionary for export.
        """
        return {
            "origins": [point.to_dict() for point in self.origins],
            "destinations": [point.to_dict() for point in self.destinations],
            "dates": list(self.dates),
            "transport_types": list(self.transport_types),
            "name": self.name,
            "comment": self.comment,
        }

    def save(self, file_path: str, format: Optional[str] = None) -> None:
        """
        Save Query to a file in the specified format.

        :param file_path: Path to the output file.
        :param format: Format to export (default is detected by file extension).
        """
        format = format or detect_format_by_ext(file_path)
        content = io_registry.save(self.to_dict(), format)
        with Path(file_path).open("w", encoding="utf-8") as f:
            f.write(content)

    """
    Converts the query into an iterable of Segment objects.

    This method generates Segment objects by combining all possible combinations of:
    - origins
    - destinations
    - dates
    - transport_types (or None if transport_types is empty)

    Yields:
        Segment: A segment object for each combination of origin, destination, date and transport type.

    Returns:
        iter: An empty iterator if any of dates, origins or destinations is empty.
    """

    def as_segments(self):
        if not self.dates or not self.origins or not self.destinations:
            return iter([])

        from travelkit.segment import Segment
        for origin in self.origins:
            for destination in self.destinations:
                for date in self.dates:
                    for transport_type in self.transport_types or [None]:
                        yield Segment(
                            origin=origin,
                            destination=destination,
                            date=date,
                            transport_type=transport_type,
                        )

    def as_segments_list(self) -> list:
        return list(self.as_segments())

    def __repr__(self) -> str:
        return (
            f"Query(origins={self.origins!r}, "
            f"destinations={self.destinations!r}, "
            f"dates={self.dates!r}, "
            f"transport_types={self.transport_types!r}, "
            f"name={self.name!r}, "
            f"comment={self.comment!r})"
        )

    def __str__(self) -> str:
        return (
            f"Query(origins={self.origins}, "
            f"destinations={self.destinations}, "
            f"dates={self.dates}, "
            f"transport_types={self.transport_types}, "
            f"name={self.name}, "
            f"comment={self.comment})"
        )

    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Query):
            return False
        return (
            self.origins == other.origins
            and self.destinations == other.destinations
            and self.dates == other.dates
            and self.transport_types == other.transport_types
        )
