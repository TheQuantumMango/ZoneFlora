from typing import List

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QScrollArea,
    QGridLayout,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QPushButton,
)

from app.images import load_plant_pixmap, web_photo_index, loading_placeholder_pixmap
from app.models import Plant

THUMB_SIZE = (140, 100)
COLUMNS = 5
# Smaller thumbnails than IdentifyView, so a bigger chunk of real photos can
# stream in per pass - see IdentifyView for why this is chunked/staged at
# all (short version: keeping tile geometry stable is what keeps scrolling
# smooth, not the chunking itself).
IMAGE_CHUNK_SIZE = COLUMNS * 10


def _to_silhouette(pixmap: QPixmap) -> QPixmap:
    """Desaturate and darken a pixmap so unseen entries read as 'not yet caught'."""
    image = pixmap.toImage().convertToFormat(QImage.Format_Grayscale8)
    grayscale = QPixmap.fromImage(image)

    result = QPixmap(grayscale.size())
    result.fill(Qt.transparent)
    painter = QPainter(result)
    painter.drawPixmap(0, 0, grayscale)
    painter.fillRect(result.rect(), QColor(0, 0, 0, 150))
    painter.end()
    return result


class CollectionTile(QFrame):
    """One thumbnail cell in the collection grid."""

    clicked = Signal(str)

    def __init__(self, plant: Plant, parent=None):
        super().__init__(parent)
        self.plant = plant
        self.setObjectName("collectionTile")
        self.setCursor(Qt.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setSpacing(4)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setFixedSize(*THUMB_SIZE)
        self.image_label.setPixmap(loading_placeholder_pixmap(THUMB_SIZE))
        layout.addWidget(self.image_label)

        if plant.seen:
            name = plant.common_name or plant.scientific_name
            name_label = QLabel(name)
            name_label.setObjectName("collectionTileLabel")
        else:
            name_label = QLabel("???")
            name_label.setObjectName("collectionTileLabelUnseen")
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setWordWrap(True)
        layout.addWidget(name_label)

    def load_image(self):
        """Decode and display the real thumbnail - called later, progressively.

        Only touches this tile's own label pixmap, never the grid layout, so
        it can't trigger a reflow.
        """
        pixmap = load_plant_pixmap(self.plant, index=web_photo_index(self.plant), size=THUMB_SIZE)
        if not self.plant.seen:
            pixmap = _to_silhouette(pixmap)
        self.image_label.setPixmap(pixmap)

    def mousePressEvent(self, event):
        self.clicked.emit(self.plant.id)
        super().mousePressEvent(event)


class CollectionView(QScrollArea):
    """A Pokedex-style grid of every species, revealed as they're logged as seen."""

    plant_selected = Signal(str)
    back_requested = Signal()

    def __init__(self, plants: List[Plant], parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)

        outer = QWidget()
        outer_layout = QVBoxLayout(outer)
        outer_layout.setSpacing(8)

        header = QHBoxLayout()
        back_button = QPushButton("< Back to Guide")
        back_button.clicked.connect(self.back_requested)
        header.addWidget(back_button)

        self.progress_label = QLabel()
        self.progress_label.setObjectName("collectionProgress")
        self.progress_label.setAlignment(Qt.AlignCenter)
        header.addWidget(self.progress_label, stretch=1)

        outer_layout.addLayout(header)

        self._grid_container = QWidget()
        self._grid = QGridLayout(self._grid_container)
        self._grid.setSpacing(10)
        outer_layout.addWidget(self._grid_container)
        outer_layout.addStretch()

        self.setWidget(outer)
        self._build_generation = 0
        # Deliberately not calling rebuild() here: this view isn't visible
        # until the user opens it, and building all tiles (with an image
        # load each) up front would slow down app startup for no benefit.
        # MainWindow triggers the first rebuild() when the view is shown.

    def rebuild(self, plants: List[Plant]):
        self._clear_grid()
        self._build_generation += 1
        generation = self._build_generation

        seen_count = sum(1 for p in plants if p.seen)
        self.progress_label.setText(f"{seen_count} / {len(plants)} species discovered")

        # Widget/grid construction happens for every tile in one synchronous
        # pass - it's cheap (no image decoding here, just placeholders) and
        # doing it all at once means the grid's final size is locked in
        # immediately, before any scrolling can happen.
        ordered = sorted(plants, key=lambda p: p.sort_key)
        tiles = []
        for idx, plant in enumerate(ordered):
            tile = CollectionTile(plant)
            tile.clicked.connect(self.plant_selected)
            self._grid.addWidget(tile, idx // COLUMNS, idx % COLUMNS)
            tiles.append(tile)

        self._load_images_chunk(tiles, 0, generation)

    def _load_images_chunk(self, tiles: List["CollectionTile"], start: int, generation: int):
        if generation != self._build_generation:
            return

        end = min(start + IMAGE_CHUNK_SIZE, len(tiles))
        for tile in tiles[start:end]:
            tile.load_image()

        if end < len(tiles):
            QTimer.singleShot(0, lambda: self._load_images_chunk(tiles, end, generation))

    def _clear_grid(self):
        while self._grid.count():
            item = self._grid.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.deleteLater()
