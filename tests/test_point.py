import pytest

from travelkit.autofill import get_country_emoji

# Импортировать Point и get_country_emoji из travelkit, если структура такая:
from travelkit.point import Point


@pytest.mark.parametrize(
    "kwargs,expected_str",
    [
        (
            {"settlement": "Moscow", "country": "RU", "iata": "SVO"},
            'Moscow 🇷🇺 (iata="SVO")',
        ),
        ({"settlement": "Berlin", "country": "DE"}, "Berlin 🇩🇪"),
        ({"settlement": None, "country": None}, "Unknown"),
        (
            {"settlement": "London", "country": None, "yandex": "123"},
            'London (yandex="123")',
        ),
    ],
)
def test_point_str(kwargs, expected_str):
    p = Point(**kwargs)
    assert str(p) == expected_str


def test_point_eq_yandex():
    p1 = Point(yandex="1")
    p2 = Point(yandex="1")
    p3 = Point(yandex="2")
    assert p1 == p2
    assert p1 != p3


def test_point_eq_iata():
    p1 = Point(iata="SVO")
    p2 = Point(iata="SVO")
    p3 = Point(iata="DME")
    assert p1 == p2
    assert p1 != p3


def test_point_eq_express():
    p1 = Point(express="EXP123")
    p2 = Point(express="EXP123")
    p3 = Point(express="EXP124")
    assert p1 == p2
    assert p1 != p3


def test_point_eq_lat_lon():
    p1 = Point(lat=10.0, lon=20.0)
    p2 = Point(lat=10.0, lon=20.0)
    p3 = Point(lat=10.1, lon=20.0)
    assert p1 == p2
    assert p1 != p3


def test_point_eq_not_point():
    p = Point(iata="SVO")
    # Point.__eq__ возвращает NotImplemented для сравнения с не-Point объектами
    # Python автоматически вызывает __ne__, который возвращает True
    assert p != "SVO"


def test_point_autofill(monkeypatch):
    called = {}

    def mock_fill_point_data(point):
        called["called"] = True
        point.country = "RU"
        point.settlement = "Moscow"

    monkeypatch.setattr("travelkit.autofill.fill_point_data", mock_fill_point_data)
    p = Point(auto_fill=True)
    assert called["called"]
    assert p.country == "RU"
    assert p.settlement == "Moscow"


def test_point_repr():
    p = Point(settlement="Paris", country="FR", iata="CDG")
    assert repr(p) == str(p)
