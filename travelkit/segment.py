from datetime import datetime, date as date_type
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
        # Проверка на dict как единственный позиционный аргумент
        if len(args) == 1 and isinstance(args[0], dict):
            data = args[0]
            origin = data.get("origin")
            destination = data.get("destination")
            date = data.get("date")
            transport_type = data.get("transport_type", "plane")
            prices = data.get("prices", {})

            if not all([origin, destination, date]):
                raise ValueError("Segment requires origin, destination and date")

        elif len(args) == 3:
            origin = args[0]
            destination = args[1]
            date = args[2]
            transport_type = kwargs.get("transport_type", "plane")
            prices = kwargs.get("prices", {})

        else:
            origin = kwargs.get("origin")
            destination = kwargs.get("destination")
            date = kwargs.get("date")
            transport_type = kwargs.get("transport_type", "plane")
            prices = kwargs.get("prices", {})

            if not all([origin, destination, date]):
                raise ValueError(
                    "Segment requires origin, destination and date as keyword arguments"
                )

        self.origin = self._convert_to_point(origin)
        self.destination = self._convert_to_point(destination)
        self.date = self._validate_iso8601(date)
        self.transport_type = transport_type
        self.prices = prices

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
        # return (
        #     f"Segment(origin={self.origin!r}, "
        #     f"destination={self.destination!r}, "
        #     f"date={self.date!r}, "
        #     f"transport_type={self.transport_type!r})"
        # )
        if isinstance(self.date, str):
            date_obj = datetime.fromisoformat(self.date)
        else:
            date_obj = self.date
        formatted_date = date_obj.strftime("%d.%m.%Y")
        price_str = f' {self.prices["low"]}' if "low" in self.prices else ""
        return (
            f"Segment({self.origin.settlement}->{self.destination.settlement} "
            f"{formatted_date}{price_str})"
        )
