import json
import os
import sys
from pathlib import Path
from typing import List

from app.models import Plant


def _bundle_root() -> Path:
    """Where read-only shipped content (plants.json, photos) lives.

    In a PyInstaller onefile build this is the temp extraction folder
    (sys._MEIPASS), which is recreated fresh on every launch - fine for
    read-only content, but never safe to write user data into.
    """
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    return Path(__file__).resolve().parent.parent


def _user_data_root() -> Path:
    """Where writable player progress lives - must survive between launches."""
    if getattr(sys, "frozen", False):
        base = Path(os.environ.get("APPDATA", Path.home()))
        root = base / "STALKER2FieldGuide"
    else:
        root = Path(__file__).resolve().parent.parent / "data"
    root.mkdir(parents=True, exist_ok=True)
    return root


DATA_DIR = _bundle_root() / "data"
PLANTS_PATH = DATA_DIR / "plants.json"
PHOTOS_DIR = DATA_DIR / "photos"
LOGO_PATH = DATA_DIR / "logo" / "GuidebookLogo.png"
PROGRESS_PATH = _user_data_root() / "progress.json"


def load_plants() -> List[Plant]:
    with open(PLANTS_PATH, "r", encoding="utf-8") as f:
        raw = json.load(f)

    progress = _load_progress()

    plants = []
    for entry in raw:
        photo_filenames = entry.get("photo_filenames")
        if photo_filenames is None:
            # backward compat with the old single-photo format
            single = entry.get("photo_filename", "")
            photo_filenames = [single] if single else []
        plant = Plant(
            family=entry["family"],
            genus=entry["genus"],
            species=entry["species"],
            common_name=entry.get("common_name", ""),
            description=entry.get("description", ""),
            photo_filenames=list(photo_filenames),
            anomalous=entry.get("anomalous", False),
            edible=entry.get("edible", False),
            ornamental=entry.get("ornamental", False),
        )
        state = progress.get(plant.id, {})
        plant.seen = state.get("seen", False)
        plant.note = state.get("note", "")
        plants.append(plant)

    plants.sort(key=lambda p: p.sort_key)
    return plants


def _load_progress() -> dict:
    if not PROGRESS_PATH.exists():
        return {}
    with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_last_page() -> int:
    return _load_progress().get("_meta", {}).get("last_page", 0)


def load_welcome_dismissed() -> bool:
    return _load_progress().get("_meta", {}).get("welcome_dismissed", False)


def save_welcome_dismissed() -> None:
    progress = _load_progress()
    meta = progress.setdefault("_meta", {})
    meta["welcome_dismissed"] = True
    _write_progress(progress)


def save_progress(plants: List[Plant], current_page: int = 0) -> None:
    # Merge into the existing _meta rather than replacing it outright - other
    # keys (e.g. welcome_dismissed) are written independently of this
    # per-plant save and would otherwise get silently wiped on the next
    # seen/note change.
    existing = _load_progress()
    meta = existing.get("_meta", {})
    meta["last_page"] = current_page

    progress = {p.id: {"seen": p.seen, "note": p.note} for p in plants}
    progress["_meta"] = meta
    _write_progress(progress)


def _write_progress(progress: dict) -> None:
    PROGRESS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(PROGRESS_PATH, "w", encoding="utf-8") as f:
        json.dump(progress, f, indent=2, ensure_ascii=False)


def photo_paths(plant: Plant) -> List[Path]:
    return [PHOTOS_DIR / filename for filename in plant.photo_filenames]
