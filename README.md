# travelkit

**travelkit** is a minimal Python library with core data structures for TravelTech projects.  
It includes `Point`, `Segment` and `Task` classes for representing locations and travel-related tasks.

## Installation

Using pip:

```bash
pip install travelkit
# or with optional autofill and emoji support:
pip install travelkit[autofill]
```

Using Poetry:

```bash
poetry add travelkit
# or with optional features:
poetry add travelkit --extras "autofill"
```

## Example


```python
from travelkit import Point
moscow = Point(settlement="Moscow", country="Russia", iata="SVO")
print(moscow)  # Moscow 🇷🇺 (iata="SVO")
```

## Features

Flexible location representation (IATA, coordinates, Yandex code, etc.)

Smart object comparison (__eq__)

Optional data autofill module

Country flag emoji based on country name or code

## License

MIT
