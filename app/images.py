from functools import lru_cache

from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QImageReader, QPixmap, QPainter, QFont, QColor

from app.models import Plant
from app.storage import photo_paths

PLACEHOLDER_SIZE = (360, 260)
ZOOM_SIZE = (900, 700)
# Curated game textures are ~1024px and cheap to decode. Player-supplied game
# screenshots can be much bigger (and any aspect ratio, not just square), so
# the cache needs enough headroom for a bigger catalog with more photos per
# entry, each potentially requested at several distinct display sizes (card,
# thumbnail, gallery tile, zoom) as the player pages/zooms through them.
PIXMAP_CACHE_SIZE = 2048


def photo_count(plant: Plant) -> int:
    return len(plant.photo_filenames)


def web_photo_index(plant: Plant) -> int:
    """Index of the real-world reference photo (filename ending "_web.<ext>"),

    if this plant has one, else 0 (the first available photo, usually the
    in-game texture).
    """
    for i, filename in enumerate(plant.photo_filenames):
        if filename.rsplit(".", 1)[0].endswith("_web"):
            return i
    return 0


def game_photo_index(plant: Plant) -> int:
    """Index of the first in-game texture photo (filename NOT ending in

    "_web.<ext>"), if this plant has one, else 0 (whatever's available,
    e.g. a web-only reference photo for entries with no captured texture).
    """
    for i, filename in enumerate(plant.photo_filenames):
        if not filename.rsplit(".", 1)[0].endswith("_web"):
            return i
    return 0


@lru_cache(maxsize=PIXMAP_CACHE_SIZE)
def _load_scaled_pixmap(path_str: str, width: int, height: int) -> QPixmap:
    """Decode + scale a photo from disk once per (path, size) and cache the

    result - this is what makes re-filtering the gallery views and revisiting
    already-seen pages fast, since it's normally the same handful of sizes
    (card, thumbnail, gallery tile, zoom) requested over and over.

    Uses QImageReader.setScaledSize rather than "decode full-size, then
    QPixmap.scaled()" - for formats with native scaled decoding (JPEG in
    particular) this decodes directly at the smaller size instead of paying
    full decode cost first. That matters once entries start using raw game
    screenshots instead of the curated ~1024px composite textures: screenshots
    can be arbitrarily large, and this keeps a big source photo from being any
    slower to load than a small one. KeepAspectRatio math is done manually up
    front since QImageReader's scaled-size is an exact target, not a bounding
    box.
    """
    reader = QImageReader(path_str)
    reader.setAutoTransform(True)
    source_size = reader.size()
    if source_size.isEmpty():
        # Reader couldn't sniff dimensions (corrupt/unreadable file) - let
        # QPixmap have a go so the caller still gets a clean null on failure.
        pixmap = QPixmap(path_str)
        if pixmap.isNull():
            return pixmap
        return pixmap.scaled(width, height, Qt.KeepAspectRatio, Qt.SmoothTransformation)

    target = source_size.scaled(QSize(width, height), Qt.KeepAspectRatio)
    reader.setScaledSize(target)
    image = reader.read()
    if image.isNull():
        return QPixmap()
    return QPixmap.fromImage(image)


_LOADING_PLACEHOLDER_CACHE = {}


def loading_placeholder_pixmap(size) -> QPixmap:
    """A blank, same-size stand-in with zero disk I/O, used to reserve a

    tile's exact final geometry before its real photo has streamed in.
    Distinct from _placeholder_pixmap (the permanent "no photo assigned"
    state with text) - this one is only ever shown for a moment. Grids that
    place this immediately for every tile, then swap in real photos later
    via setPixmap() on the same label, never change size/position while
    photos are loading - which is what keeps scrolling smooth during a
    gallery's first build instead of the content jumping under the user.
    """
    cached = _LOADING_PLACEHOLDER_CACHE.get(size)
    if cached is None:
        w, h = size
        cached = QPixmap(w, h)
        cached.fill(QColor("#22261f"))
        _LOADING_PLACEHOLDER_CACHE[size] = cached
    return cached


def load_plant_pixmap(plant: Plant, index: int = 0, size=PLACEHOLDER_SIZE) -> QPixmap:
    paths = photo_paths(plant)
    if paths and 0 <= index < len(paths):
        path = paths[index]
        if path.exists():
            pixmap = _load_scaled_pixmap(str(path), size[0], size[1])
            if not pixmap.isNull():
                return pixmap
    return _placeholder_pixmap(plant, size)


def _placeholder_pixmap(plant: Plant, size=PLACEHOLDER_SIZE) -> QPixmap:
    w, h = size
    pixmap = QPixmap(w, h)
    pixmap.fill(QColor("#2b2f2b"))

    painter = QPainter(pixmap)
    painter.setPen(QColor("#6f8f6f"))
    painter.drawRect(0, 0, w - 1, h - 1)

    painter.setPen(QColor("#9fb89f"))
    painter.setFont(QFont("Consolas", 11))
    painter.drawText(
        pixmap.rect().adjusted(10, 0, -10, 0),
        Qt.AlignCenter | Qt.TextWordWrap,
        f"No photo yet\n{plant.scientific_name}\n(unassigned)",
    )
    painter.end()
    return pixmap
