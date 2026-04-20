from .utils import random_item, search_items

currencies = {
    "Nigeria": "Naira",
    "Ghana": "Cedi",
    "Kenya": "Kenyan Shilling",
    "South Africa": "Rand",
    "United Kingdom": "Pound Sterling",
    "United States": "US Dollar",
    "Canada": "Canadian Dollar",
    "Australia": "Australian Dollar",
    "New Zealand": "New Zealand Dollar",
    "India": "Indian Rupee",
    "China": "Yuan",
    "Japan": "Yen",
    "Brazil": "Brazilian Real",
    "Argentina": "Argentine Peso",
    "Germany": "Euro",
    "France": "Euro",
    "Italy": "Euro",
    "Spain": "Euro",
    "Egypt": "Egyptian Pound",
    "Morocco": "Moroccan Dirham"
}


def get_currencies() -> dict[str, str]:
    return currencies.copy()


def get_currency(country: str) -> str:
    return currencies.get(country, "Not found")


def random_currency() -> str:
    return random_item(list(currencies.values()))


def search_currency(keyword: str) -> list[str]:
    return search_items(currencies.values(), keyword)