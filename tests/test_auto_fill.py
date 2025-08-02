import pytest

from travelkit.autofill import get_country_emoji  # или путь до функции


@pytest.mark.parametrize(
    "query,expected",
    [
        ("RU", "🇷🇺"),
        ("US", "🇺🇸"),
        ("de", "🇩🇪"),
        ("Россия", "🇷🇺"),
        ("Russia", "🇷🇺"),
        ("PRC", "🇨🇳"),
        ("Китай", "🇨🇳"),
        ("ОАЭ", "🇦🇪"),
        ("UAE", "🇦🇪"),
        # ("ZZ", "🌍"),
        # ("Неизвестная страна", "🌍"),
        # ("UnknownCountry", "🌍"),
    ],
)
def test_get_country_emoji(query, expected):
    assert get_country_emoji(query) == expected
