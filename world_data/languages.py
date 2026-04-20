from .utils import random_item, search_items, starts_with

languages = [
    "Arabic", "Bengali", "Chinese", "Dutch", "English", "French", "German", "Greek", "Gujarati",
    "Hausa", "Hebrew", "Hindi", "Igbo", "Indonesian", "Italian", "Japanese", "Korean", "Malay",
    "Mandarin", "Persian", "Polish", "Portuguese", "Punjabi", "Romanian", "Russian", "Somali",
    "Spanish", "Swahili", "Swedish", "Tamil", "Thai", "Turkish", "Ukrainian", "Urdu", "Vietnamese", "Yoruba", "Zulu"
]


def get_languages() -> list[str]:
    return languages.copy()


def random_language() -> str:
    return random_item(languages)


def search_languages(keyword: str) -> list[str]:
    return search_items(languages, keyword)


def languages_starting_with(letter: str) -> list[str]:
    return starts_with(languages, letter)