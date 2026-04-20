from .utils import random_item, search_items, starts_with

fruits = [
    "Apple", "Apricot", "Avocado", "Banana", "Blackberry", "Blueberry", "Breadfruit", "Cantaloupe",
    "Cherry", "Clementine", "Coconut", "Cranberry", "Date", "Dragon Fruit", "Durian", "Fig",
    "Gooseberry", "Grape", "Grapefruit", "Guava", "Jackfruit", "Kiwi", "Lemon", "Lime", "Lychee",
    "Mango", "Mangosteen", "Melon", "Mulberry", "Nectarine", "Olive", "Orange", "Papaya",
    "Passion Fruit", "Peach", "Pear", "Persimmon", "Pineapple", "Plantain", "Plum", "Pomegranate",
    "Pomelo", "Quince", "Raspberry", "Soursop", "Star Fruit", "Strawberry", "Tangerine", "Watermelon"
]


def get_fruits() -> list[str]:
    return fruits.copy()


def random_fruit() -> str:
    return random_item(fruits)


def search_fruits(keyword: str) -> list[str]:
    return search_items(fruits, keyword)


def fruits_starting_with(letter: str) -> list[str]:
    return starts_with(fruits, letter)