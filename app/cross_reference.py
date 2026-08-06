import html
import re
from typing import List

from app.models import Plant

MIN_NAME_LENGTH = 4


def linkify_description(description: str, all_plants: List[Plant], self_id: str) -> str:
    """Turn any other catalog entry's scientific or common name found inside

    this description into a clickable rich-text link (href = that plant's id).
    Longer names are matched first so e.g. "Anthriscus cerefolium" wins over
    a shorter overlapping candidate. Plain text is HTML-escaped; newlines
    become <br> since this is rendered as Qt rich text, which otherwise
    collapses them.
    """
    if not description:
        return ""

    candidates = []
    seen_names = set()
    for plant in all_plants:
        if plant.id == self_id:
            continue
        for name in (plant.scientific_name, plant.common_name):
            if not name or len(name) < MIN_NAME_LENGTH:
                continue
            key = name.lower()
            if key in seen_names:
                continue
            seen_names.add(key)
            candidates.append((name, plant.id))

    if not candidates:
        return html.escape(description).replace("\n", "<br>")

    # Longest names first so a full binomial is matched before any shorter
    # candidate that happens to be a substring of it.
    candidates.sort(key=lambda c: -len(c[0]))
    name_to_id = {name.lower(): plant_id for name, plant_id in candidates}
    pattern = re.compile(
        "|".join(re.escape(name) for name, _ in candidates),
        re.IGNORECASE,
    )

    pieces = []
    last_end = 0
    for match in pattern.finditer(description):
        pieces.append(html.escape(description[last_end:match.start()]))
        matched_text = match.group(0)
        plant_id = name_to_id.get(matched_text.lower())
        pieces.append(
            f'<a href="{plant_id}" style="color:#c9d9a9;">{html.escape(matched_text)}</a>'
        )
        last_end = match.end()
    pieces.append(html.escape(description[last_end:]))

    return "".join(pieces).replace("\n", "<br>")
