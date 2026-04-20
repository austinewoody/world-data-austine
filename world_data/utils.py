from __future__ import annotations

import random
from typing import Iterable, List, Sequence


def random_item(items: Sequence[str]) -> str:
    if not items:
        raise ValueError("items cannot be empty")
    return random.choice(items)


def search_items(items: Iterable[str], keyword: str) -> List[str]:
    keyword = keyword.strip().lower()
    if not keyword:
        return list(items)
    return [item for item in items if keyword in item.lower()]


def starts_with(items: Iterable[str], prefix: str) -> List[str]:
    prefix = prefix.strip().lower()
    if not prefix:
        return list(items)
    return [item for item in items if item.lower().startswith(prefix)]