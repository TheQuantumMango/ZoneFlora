from datetime import datetime
from typing import List

from app.models import Plant


def compute_stats(plants: List[Plant]) -> dict:
    """Aggregate discovery counts - overall, by category flag, and by family.

    Shared by the Collection View stats header and the field journal export,
    so both always agree on what "discovered" means.
    """
    total = len(plants)
    seen = sum(1 for p in plants if p.seen)

    foodstuffs = [p for p in plants if p.edible]
    anomalous = [p for p in plants if p.anomalous]
    ornamental = [p for p in plants if p.ornamental]

    families = {}
    for p in plants:
        families.setdefault(p.family, []).append(p)
    families_complete = sum(1 for group in families.values() if all(p.seen for p in group))

    return {
        "total": total,
        "seen": seen,
        "foodstuffs_total": len(foodstuffs),
        "foodstuffs_seen": sum(1 for p in foodstuffs if p.seen),
        "anomalous_total": len(anomalous),
        "anomalous_seen": sum(1 for p in anomalous if p.seen),
        "ornamental_total": len(ornamental),
        "ornamental_seen": sum(1 for p in ornamental if p.seen),
        "families_total": len(families),
        "families_complete": families_complete,
    }


def _pct(part: int, whole: int) -> str:
    return f"{100 * part / whole:.0f}%" if whole else "0%"


def format_stats_text(stats: dict) -> str:
    lines = [
        "Field Guide to the Flora of the Zone - Discovery Stats",
        f"Overall: {stats['seen']} / {stats['total']} species discovered "
        f"({_pct(stats['seen'], stats['total'])})",
        f"Foodstuffs: {stats['foodstuffs_seen']} / {stats['foodstuffs_total']}",
        f"Anomalous specimens: {stats['anomalous_seen']} / {stats['anomalous_total']}",
        f"Ornamental/landscaping: {stats['ornamental_seen']} / {stats['ornamental_total']}",
        f"Families fully catalogued: {stats['families_complete']} / {stats['families_total']}",
    ]
    return "\n".join(lines)


def build_field_journal_text(plants: List[Plant]) -> str:
    """Full field-journal export: stats header, then every seen species
    grouped by family, with any field notes indented underneath.
    """
    lines = [
        "Field Guide to the Flora of the Zone - Field Journal Export",
        datetime.now().strftime("Generated: %Y-%m-%d %H:%M"),
        "",
        format_stats_text(compute_stats(plants)),
        "",
    ]

    seen = [p for p in plants if p.seen]
    if not seen:
        lines.append("(No species logged yet.)")
        return "\n".join(lines) + "\n"

    last_family = None
    for plant in sorted(seen, key=lambda p: p.sort_key):
        if plant.family != last_family:
            lines.append(f"=== {plant.family} ===")
            last_family = plant.family
        name = plant.common_name or plant.scientific_name
        lines.append(f"- {name} ({plant.scientific_name})")
        note = plant.note.strip()
        if note:
            for note_line in note.splitlines():
                lines.append(f"    {note_line}")

    return "\n".join(lines) + "\n"
