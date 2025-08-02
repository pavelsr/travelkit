"""
Test loading a Query object from a file with mocked data.

This test verifies that a Query object can be properly initialized from a YAML file
with mocked data for origins, destinations, dates, and transport types.
It mocks various components including file operations and Point object creation.

Args:
    mocker: pytest-mock fixture for mocking dependencies.

The test checks that:
- Origins are correctly loaded and converted to Point objects
- Destinations are correctly loaded and converted to Point objects
- Dates are properly parsed and stored
- Transport types are correctly loaded

The test uses extensive mocking to avoid actual file I/O and external dependencies.
"""

from pathlib import Path
from typing import Optional, Union

import pytest

from travelkit.io.query.registry import io_registry
from travelkit.point import Point
from travelkit.query import Query


def test_query_init_with_sets():
    origins = {Point(settlement="Moscow")}
    destinations = {Point(settlement="St. Petersburg")}
    dates = {"2023-05-01", "2023-05-02"}
    transport_types = {"train", "bus"}
    query = Query(origins, destinations, dates, transport_types=transport_types)

    assert query.origins == origins
    assert query.destinations == destinations
    assert query.dates == dates
    assert query.transport_types == transport_types


def test_query_init_with_lists():
    origins = [Point(settlement="Moscow")]
    destinations = [Point(settlement="St. Petersburg")]
    dates = ["2023-05-01", "2023-05-02"]
    transport_types = ["train", "bus"]
    query = Query(origins, destinations, dates, transport_types=transport_types)

    assert query.origins == set(origins)
    assert query.destinations == set(destinations)
    assert query.dates == set(dates)
    assert query.transport_types == set(transport_types)


def test_query_load_from_file(mocker):
    mock_data = {
        "origins": [{"settlement": "Moscow"}],
        "destinations": [{"settlement": "St. Petersburg"}],
        "dates": ["2023-05-01", "2023-05-02"],
        "transport_types": ["train", "bus"],
    }

    # Мокаем io_registry.load
    mocker.patch("travelkit.io.query.registry.io_registry.load", return_value=mock_data)

    # Мокаем Path.exists
    mocker.patch("pathlib.Path.exists", return_value=True)

    # Мокаем Point при создании из словаря
    def mock_point_constructor(*args, **kwargs):
        if kwargs:
            return Point(**kwargs)
        else:
            return Point(settlement=args[0])

    mocker.patch("travelkit.point.Point", side_effect=mock_point_constructor)

    query = Query("test.yaml")

    expected_origins = {Point(settlement="Moscow")}
    expected_destinations = {Point(settlement="St. Petersburg")}
    expected_dates = {"2023-05-01", "2023-05-02"}
    expected_transport_types = {"train", "bus"}

    assert query.origins == expected_origins
    assert query.destinations == expected_destinations
    assert query.dates == expected_dates
    assert query.transport_types == expected_transport_types
