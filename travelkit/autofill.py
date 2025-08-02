import warnings
from typing import TYPE_CHECKING

import countrynames
import flagz

if TYPE_CHECKING:
    from .point import Point


def fill_point_data(point: "Point") -> None:
    """
    Fill missing fields in a Point object based on available data.

    Args:
        point: The Point instance to enrich.
    """
    warnings.warn("Auto-fill logic is not implemented yet.")


def get_country_emoji(query: str, lang: str = "ru") -> str:
    """
    Return the emoji flag for a country by its name or ISO Alpha2 code.

    If the input is a two-letter string, the function searches by ISO Alpha2 code.
    Otherwise, it searches by the country name in the specified language.

    Args:
        query (str): Country name or ISO Alpha2 code.
        lang (str): Language code for country names (default: 'ru').

    Returns:
        str: Emoji flag for the country, or 🌍 if not found.

    Examples:
        get_country_emoji("Russia") -> 🇷🇺
        get_country_emoji("Россия") -> 🇷🇺
        get_country_emoji("RU") -> 🇷🇺
        get_country_emoji("DE", lang="en") -> 🇩🇪
        get_country_emoji("Germany", lang="en") -> 🇩🇪
        get_country_emoji("Unknown") -> 🌍
    """
    query = query.strip().lower()
    if len(query) == 2 and query.isalpha():
        code = query
    else:
        code = countrynames.to_code(query)
    return flagz.by_code(code) if code else "🌍"
