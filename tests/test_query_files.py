import pytest

from travelkit.point import Point
from travelkit.query import Query


def test_query_from_yaml_files():
    # Тест: загрузка из query_MOW_BEG.yaml
    q = Query("tests/fixtures/query_MOW_BEG.yaml")
    print("QQQ:", q)
    assert q.origins == {Point(settlement="Moscow")}
    assert q.destinations == {Point(settlement="Belgrad")}
    assert q.dates == {"2025-07-31"}
    assert q.transport_types == {"plane"}

    # Тест: загрузка из query_multi_routes.yaml
    q = Query("tests/fixtures/query_multi_routes.yaml")
    assert q.origins == {
        Point(settlement="Moscow"),
        Point(settlement="Saint Petersburg"),
    }
    assert q.destinations == {
        Point(settlement="Belgrad"),
        Point(settlement="Istanbul"),
    }
    assert q.dates == {"2025-07-31"}
    assert q.transport_types == {"plane"}

    # Тест: загрузка из query_multi_dates.yaml
    q = Query("tests/fixtures/query_multi_dates.yaml")
    assert q.origins == {Point(settlement="Moscow")}
    assert q.destinations == {Point(settlement="Belgrad")}
    assert q.dates == {"2025-07-31", "2025-08-01", "2025-08-02"}
    assert q.transport_types == {"plane"}

    # Тест: загрузка из query_multi_all.yaml
    q = Query("tests/fixtures/query_multi_all.yaml")
    print("QQQ: ", q)
    assert q.origins == {
        Point(settlement="Moscow"),
        Point(settlement="Saint Petersburg"),
    }
    assert q.destinations == {
        Point(settlement="Belgrad"),
        Point(settlement="Istanbul"),
    }
    assert q.dates == {
        "2025-07-31",
        "2025-10-31",
        "2025-11-01",
        "2025-11-02",
        "2025-11-03",
        "2025-11-04",
        "2025-12-29",
        "2025-12-30",
        "2025-12-31",
    }
    assert q.transport_types == {"plane"}
