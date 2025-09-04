from typing import Optional, Union

class Point:
    """
    Класс, представляющий географическую или транспортную точку.
    """

    def __init__(
        self,
        *args: Union[str, float, None],
        lat: Optional[float] = None,
        lon: Optional[float] = None,
        iata: Optional[str] = None,
        yandex: Optional[str] = None,
        express: Optional[str] = None,
        country: Optional[str] = None,
        region: Optional[str] = None,
        settlement: Optional[str] = None,
        auto_fill: bool = False,
    ) -> None:
        if args and len(args) == 1 and isinstance(args[0], str):
            settlement = args[0]

        self.lat = lat
        self.lon = lon
        self.iata = iata
        self.yandex = yandex
        self.express = express
        self.country = country
        self.region = region
        self.settlement = settlement

        if auto_fill:
            from .autofill import fill_point_data

            fill_point_data(self)

    def __str__(self) -> str:
        country_emoji = ""
        try:
            from .autofill import get_country_emoji
            country_emoji = f" {get_country_emoji(self.country)}" if self.country else ""
        except ImportError:
            pass  # модуль autofill не установлен

        details = []

        if self.iata:
            details.append(f'iata="{self.iata}"')
        if self.yandex:
            details.append(f'yandex="{self.yandex}"')
        if self.express:
            details.append(f'express="{self.express}"')

        details_str = f' ({", ".join(details)})' if details else ""
        return f"{self.settlement or 'Unknown'}{country_emoji}{details_str}"

    def __repr__(self) -> str:
        return self.__str__()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented

        if self.yandex and other.yandex:
            return self.yandex == other.yandex
        if self.iata and other.iata:
            return self.iata == other.iata
        if self.express and other.express:
            return self.express == other.express
        if (
            self.lat is not None
            and self.lon is not None
            and other.lat is not None
            and other.lon is not None
        ):
            return self.lat == other.lat and self.lon == other.lon

        return self.settlement == other.settlement and (self.country or "") == (
            other.country or ""
        )

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        
        # Сравниваем по алфавиту свойства settlement
        self_settlement = self.settlement or ""
        other_settlement = other.settlement or ""
        return self_settlement < other_settlement

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        
        # Сравниваем по алфавиту свойства settlement
        self_settlement = self.settlement or ""
        other_settlement = other.settlement or ""
        return self_settlement <= other_settlement

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        
        # Сравниваем по алфавиту свойства settlement
        self_settlement = self.settlement or ""
        other_settlement = other.settlement or ""
        return self_settlement > other_settlement

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        
        # Сравниваем по алфавиту свойства settlement
        self_settlement = self.settlement or ""
        other_settlement = other.settlement or ""
        return self_settlement >= other_settlement

    def __ne__(self, other: object) -> bool:
        eq_result = self.__eq__(other)
        if eq_result is NotImplemented:
            return NotImplemented
        return not eq_result

    def __hash__(self) -> int:
        # Хэшируем на основе атрибутов, которые могут быть уникальными идентификаторами
        if self.yandex:
            return hash(self.yandex)
        if self.iata:
            return hash(self.iata)
        if self.express:
            return hash(self.express)
        if self.lat is not None and self.lon is not None:
            return hash((self.lat, self.lon))

        # Если нет идентификаторов, используем хэш settlement + country
        return hash((self.settlement or "", self.country or ""))
