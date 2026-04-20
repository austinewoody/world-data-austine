from .utils import random_item, search_items, starts_with

countries = [
    "Argentina", "Australia", "Brazil", "Canada", "China", "Egypt", "France", "Germany", "Ghana",
    "India", "Italy", "Japan", "Kenya", "Mexico", "Morocco", "New Zealand", "Nigeria", "Norway",
    "Pakistan", "Poland", "Russia", "Saudi Arabia", "South Africa", "South Korea", "Spain", "Sweden",
    "Switzerland", "Turkey", "Ukraine", "United Kingdom", "United States"
]


def get_countries() -> list[str]:
    return countries.copy()


def random_country() -> str:
    return random_item(countries)


def search_countries(keyword: str) -> list[str]:
    return search_items(countries, keyword)


def countries_starting_with(letter: str) -> list[str]:
    return starts_with(countries, letter)