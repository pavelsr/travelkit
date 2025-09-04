import pytest

from travelkit.point import Point
from travelkit.segment import Segment


def test_segment_init_with_positional_args_default_transport():
    origin = "Moscow"
    destination = "Belgrad"
    date = "2025-07-31"

    segment = Segment(origin, destination, date)

    assert segment.origin.settlement == origin
    assert segment.destination.settlement == destination
    assert segment.date == date
    assert segment.transport_type == "plane"  # Проверка значения по умолчанию


def test_segment_init_with_positional_args_custom_transport():
    origin = "Moscow"
    destination = "Belgrad"
    date = "2025-07-31"
    transport_type = "train"

    segment = Segment(origin, destination, date, transport_type=transport_type)

    assert segment.transport_type == transport_type


def test_segment_init_with_kwargs():
    segment = Segment(origin="Moscow", destination="Belgrad", date="2025-07-31")
    print("SEG: ", segment)


def test_segment_init_with_dict_default_transport():
    data = {"origin": "Moscow", "destination": "Belgrad", "date": "2025-07-31"}

    segment = Segment(data)

    assert segment.transport_type == "plane"  # Проверка значения по умолчанию


def test_segment_init_with_dict_custom_transport():
    data = {
        "origin": "Moscow",
        "destination": "Belgrad",
        "date": "2025-07-31",
        "transport_type": "bus",
    }

    segment = Segment(data)

    assert segment.transport_type == data["transport_type"]


def test_segment_repr():
    origin = Point(settlement="Moscow")
    destination = Point(settlement="Belgrad")
    segment = Segment(origin, destination, "2025-07-31")

    # Текущий __repr__ возвращает формат "Segment(Moscow->Belgrad 31.07.2025)"
    expected_repr = "Segment(Moscow->Belgrad 31.07.2025)"
    assert repr(segment) == expected_repr
