from travelkit.query import Query


def test_query_methods_exist():
    q = Query(origins=["Moscow"], destinations=["Belgrad"], dates=["2025-07-31"])
    assert hasattr(q, "load_from_file")
    assert hasattr(q, "to_dict")
    assert hasattr(q, "save")
