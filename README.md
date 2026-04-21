# world-data-austine

![PyPI](https://img.shields.io/pypi/v/world-data-austine)
![Python](https://img.shields.io/pypi/pyversions/world-data-austine)
![License](https://img.shields.io/github/license/austinewoody/world-data-austine)
![Downloads](https://img.shields.io/pypi/dm/world-data-austine)
![Stars](https://img.shields.io/github/stars/austinewoody/world-data-austine)
![Last Commit](https://img.shields.io/github/last-commit/austinewoody/world-data-austine)

A Python package for accessing and working with world data (countries, regions, etc).

A curated global reference data package for Python.

## Included datasets

- animals
- fruits
- countries
- capitals
- cities
- colors
- languages
- currencies
- continents

## Installation

```bash
pip install world-data-austine


Usage 

from world_data import random_animal, get_capital, search_cities, random_color
from world_data import countries, fruits, languages

print(random_animal())
print(get_capital("Nigeria"))
print(search_cities("on"))
print(random_color())
print(countries)
print(fruits)
print(languages)


Examples
Get countries starting with a letter

from world_data import countries_starting_with
print(countries_starting_with("N"))


Search fruits

from world_data import get_currency
print(get_currency("United Kingdom"))


Notes

This package is a curated reference dataset, not an exhaustive list of every possible city, animal, or color in the world.



---

## `LICENSE`
```text
MIT License

Copyright (c) 2026 Austine Onwubiko

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

