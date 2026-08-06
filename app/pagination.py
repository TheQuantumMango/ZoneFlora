from itertools import groupby
from typing import List

from app.models import Plant

MAX_PER_PAGE = 1


def paginate(plants: List[Plant]) -> List[List[Plant]]:
    """Group plants into pages of MAX_PER_PAGE, never mixing families on one page."""
    pages: List[List[Plant]] = []
    for _, family_group in groupby(plants, key=lambda p: p.family.lower()):
        family_plants = list(family_group)
        for i in range(0, len(family_plants), MAX_PER_PAGE):
            pages.append(family_plants[i : i + MAX_PER_PAGE])
    return pages
