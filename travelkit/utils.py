from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Optional, Set

from dateutil import parser
from dateutil.rrule import DAILY, rrule

from .constants import TRANSPORT_ALIASES

"""
Detects the file format based on the file extension.

Args:
    path (str): The file path from which to extract the extension.

Returns:
    str: The lowercase file extension without the leading dot.
"""


def detect_format_by_ext(path: str) -> str:
    ext = Path(path).suffix.lower().strip(".")
    return ext


"""
Expands transport type aliases into their corresponding detailed types.

This function takes a list of transport types (or defaults to ["air"] if None is provided)
and expands any aliases found in the TRANSPORT_ALIASES mapping. The result is a deduplicated
list of all expanded transport types.

Args:
    transport_types: Optional list of transport type aliases to expand. Defaults to ["air"].

Returns:
    List[str]: A deduplicated list of expanded transport types.

Example:
    >>> expand_transport_types(["air", "rail"])
    ["plane", "helicopter", "train", "suburban"]
"""


def expand_transport_types(
    transport_types: Optional[List[str]] = None,
) -> List[str]:
    """
    Expand transport type aliases.

    :param transport_types: Optional list of transport types.
    :return: List of expanded transport types without duplicates.
    """

    if transport_types is None:
        transport_types = {"plane"}
    expanded_types = []
    for t in transport_types:
        if t in TRANSPORT_ALIASES:
            expanded_types.extend(TRANSPORT_ALIASES[t])
        else:
            expanded_types.append(t)
    return set(expanded_types)  # Убираем дубликаты


def expand_date_ranges(date_str: str) -> Set[str]:
    """
    Expand a date or date range string into a set of ISO 8601 dates.

    Supports:
    - Single date: "2025-08-01"
    - Month: "2025-08"
    - Date range: "2025-10-31/2025-11-04", "2025-12-22/31"

    Returns:
        Set[str]: Set of ISO 8601 date strings.
    """
    dates = set()

    if "-" in date_str and len(date_str) == 7:  # e.g., "2025-08"
        year, month = map(int, date_str.split("-"))
        for day in range(1, 32):  # Простой способ, можно улучшить
            try:
                dt = datetime(year, month, day)
                dates.add(dt.strftime("%Y-%m-%d"))
            except ValueError:
                break
        return dates

    if "/" in date_str:
        start_str, end_str = date_str.split("/")
        if (
            len(end_str) < 4
        ):  # Если конечная дата указана как "31", добавляем месяц и год
            year_month = start_str[:7]
            end_str = f"{year_month}-{end_str}"
        start = parser.parse(start_str)
        end = parser.parse(end_str)
        for dt in rrule(DAILY, dtstart=start, until=end):
            dates.add(dt.strftime("%Y-%m-%d"))
        return dates

    # Если это конкретная дата
    dt = parser.parse(date_str)
    dates.add(dt.strftime("%Y-%m-%d"))
    return dates
