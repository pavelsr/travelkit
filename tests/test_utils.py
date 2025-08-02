from travelkit.utils import expand_transport_types


def test_transport_aliases():
    assert set(expand_transport_types(["air"])) == {"plane", "helicopter"}
    assert set(expand_transport_types(["rail"])) == {"train", "suburban"}
    assert set(expand_transport_types(["vehicle"])) == {
        "bus",
        "train",
        "suburban",
    }
    assert set(expand_transport_types(["land"])) == {
        "bus",
        "train",
        "suburban",
    }
    assert set(expand_transport_types(["ground"])) == {
        "bus",
        "train",
        "suburban",
    }
    assert set(expand_transport_types(["vessel"])) == {"water"}


def test_no_duplicates():
    assert set(expand_transport_types(["air", "air"])) == {
        "plane",
        "helicopter",
    }
