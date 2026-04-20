from .utils import random_item, search_items, starts_with

cities = [
    "Accra", "Abuja", "Ankara", "Athens", "Bangkok", "Barcelona", "Beijing", "Berlin", "Birmingham",
    "Brasilia", "Brussels", "Buenos Aires", "Cairo", "Calgary", "Canberra", "Cape Town", "Chicago",
    "Delhi", "Dubai", "Dublin", "Edinburgh", "Frankfurt", "Geneva", "Glasgow", "Hamburg", "Hong Kong",
    "Istanbul", "Jakarta", "Johannesburg", "Kano", "Kyiv", "Lagos", "Leeds", "Lisbon", "London",
    "Los Angeles", "Madrid", "Manchester", "Melbourne", "Mexico City", "Milan", "Montreal", "Moscow",
    "Mumbai", "Nairobi", "New Delhi", "New York", "Osaka", "Oslo", "Ottawa", "Paris", "Port Harcourt",
    "Prague", "Pretoria", "Rabat", "Rome", "Riyadh", "Seoul", "Shanghai", "Singapore", "Stockholm",
    "Sydney", "Tokyo", "Toronto", "Vancouver", "Vienna", "Warsaw", "Washington", "Wellington", "Zurich"
]


def get_cities() -> list[str]:
    return cities.copy()


def random_city() -> str:
    return random_item(cities)


def search_cities(keyword: str) -> list[str]:
    return search_items(cities, keyword)


def cities_starting_with(letter: str) -> list[str]:
    return starts_with(cities, letter)