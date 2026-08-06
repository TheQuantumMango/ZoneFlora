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
    QFileDialog,
    QMessageBox,
)

from app.images import load_plant_pixmap, web_photo_index, loading_placeholder_pixmap
from app.models import Plant
from app.stats import compute_stats, format_stats_text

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
        # The full catalog, independent of whatever filtered subset rebuild()
        # is later called with - the stats header always reflects true total
        # progress, not just what's visible under an active search/filter.
        self._all_plants = plants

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

        stats_row = QHBoxLayout()
        self._stats_frame = QFrame()
        self._stats_frame.setObjectName("statsHeader")
        stats_frame_layout = QVBoxLayout(self._stats_frame)
        self.stats_label = QLabel()
        self.stats_label.setObjectName("statsText")
        stats_frame_layout.addWidget(self.stats_label)
        stats_row.addWidget(self._stats_frame, stretch=1)

        download_stats_button = QPushButton("📥 Download Stats")
        download_stats_button.setToolTip("Save this stats breakdown as a .png or .txt file")
        download_stats_button.clicked.connect(self._download_stats)
        stats_row.addWidget(download_stats_button, alignment=Qt.AlignTop)
        outer_layout.addLayout(stats_row)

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
        # Stats always reflect the full catalog, not whatever filtered
        # subset was just passed in - see _all_plants in __init__.
        self.stats_label.setText(format_stats_text(compute_stats(self._all_plants)))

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

    def _download_stats(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Download Stats",
            "field_guide_stats.png",
            "PNG Image (*.png);;Text File (*.txt)",
        )
        if not path:
            return

        if path.lower().endswith(".txt"):
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.stats_label.text() + "\n")
        else:
            if not path.lower().endswith(".png"):
                path += ".png"
            self._stats_frame.grab().save(path, "PNG")

        QMessageBox.information(self, "Download complete", f"Stats saved to:\n{path}")
