from datetime import date as date_type
from typing import Any, Dict, Optional, Union

from travelkit.point import Point


class Segment:
    """
    The Segment class represents a travel segment between two points.

    :param origin: Point object or string — the starting point.
    :param destination: Point object or string — the destination point.
    :param date: Date of the segment in ISO 8601 format (YYYY-MM-DD).
    :param transport_type: Optional transport type (string).
    """

    def __init__(self, *args: Union[Point, str], **kwargs: Any) -> None:
        if len(args) == 1 and isinstance(args[0], dict):
            data = args[0]
            origin = data.get("origin")
            destination = data.get("destination")
            date = data.get("date")
            transport_type = data.get("transport_type", "plane")

            if not all([origin, destination, date]):
                raise ValueError("Segment requires origin, destination and date")

            self.origin = self._convert_to_point(origin)
            self.destination = self._convert_to_point(destination)
            self.date = self._validate_iso8601(date)
            self.transport_type = transport_type
        else:
            if len(args) < 3:
                raise ValueError(
                    "Segment requires origin, destination and date as positional arguments"
                )
            origin = args[0]
            destination = args[1]
            date = args[2]
            transport_type = kwargs.get("transport_type", "plane")  # исправлено

            self.origin = self._convert_to_point(origin)
            self.destination = self._convert_to_point(destination)
            self.date = self._validate_iso8601(date)
            self.transport_type = transport_type

    def _convert_to_point(self, value: Union[Point, str]) -> Point:
        """
        Converts a value to a Point object if it is not already one.
        """
        if isinstance(value, Point):
            return value
        return Point(settlement=value)

    @staticmethod
    def _validate_iso8601(date_str: str) -> str:
        """
        Checks that the date matches ISO 8601 format (YYYY-MM-DD).

        :param date_str: Date as a string.
        :return: The validated date string.
        :raises ValueError: If the format is invalid.
        """
        try:
            date_type.fromisoformat(date_str)
        except ValueError:
            raise ValueError("Date must be in ISO 8601 format: YYYY-MM-DD")
        return date_str

    def __repr__(self) -> str:
        return (
            f"Segment(origin={self.origin!r}, "
            f"destination={self.destination!r}, "
            f"date={self.date!r}, "
            f"transport_type={self.transport_type!r})"
        )
