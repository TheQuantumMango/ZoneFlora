from typing import List

from PySide6.QtCore import Qt, QTimer, Signal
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

from app.images import load_plant_pixmap, game_photo_index, loading_placeholder_pixmap
from app.models import Plant

TILE_IMAGE_SIZE = (320, 240)
TILE_WIDTH = TILE_IMAGE_SIZE[0] + 8
COLUMNS = 4
# These are the biggest photos in the app (a full decode+scale each), so the
# actual pixmaps stream in a few tiles at a time rather than all 148 in one
# blocking pass. The tile widgets themselves (see IdentifyTile) are built for
# every plant immediately, with a placeholder image - that's what keeps the
# grid's total size, and so the scrollbar, stable throughout the load; only
# the pixmap content of an already-placed tile changes as photos come in, so
# nothing reflows out from under the user while they're scrolling.
IMAGE_CHUNK_SIZE = COLUMNS * 4


class IdentifyTile(QFrame):
    """One larger tile in the visual ID gallery - always shows the game texture."""

    clicked = Signal(str)

    def __init__(self, plant: Plant, parent=None):
        super().__init__(parent)
        self.plant = plant
        self.setObjectName("identifyTile")
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedWidth(TILE_WIDTH)

        layout = QVBoxLayout(self)
        layout.setSpacing(2)
        layout.setContentsMargins(4, 4, 4, 4)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setFixedSize(*TILE_IMAGE_SIZE)
        self.image_label.setPixmap(loading_placeholder_pixmap(TILE_IMAGE_SIZE))
        layout.addWidget(self.image_label)

        name = plant.common_name or plant.scientific_name
        name_label = QLabel(name)
        name_label.setObjectName("identifyTileName")
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setWordWrap(True)
        layout.addWidget(name_label)

        scientific_label = QLabel(f"<i>{plant.scientific_name}</i>")
        scientific_label.setObjectName("identifyTileScientific")
        scientific_label.setAlignment(Qt.AlignCenter)
        scientific_label.setWordWrap(True)
        layout.addWidget(scientific_label)

    def load_image(self):
        """Decode and display the real photo - called later, progressively.

        Only touches this tile's own label pixmap, never the grid layout, so
        it can't trigger a reflow.
        """
        pixmap = load_plant_pixmap(self.plant, index=game_photo_index(self.plant), size=TILE_IMAGE_SIZE)
        self.image_label.setPixmap(pixmap)

    def mousePressEvent(self, event):
        self.clicked.emit(self.plant.id)
        super().mousePressEvent(event)


class IdentifyView(QScrollArea):
    """A scrollable wall of bigger reference images for quick visual matching -

    every species shown at once, regardless of seen status, since the whole
    point is spotting an unfamiliar plant in the field and finding its match.
    """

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

        self.count_label = QLabel()
        self.count_label.setObjectName("collectionProgress")
        self.count_label.setAlignment(Qt.AlignCenter)
        header.addWidget(self.count_label, stretch=1)

        outer_layout.addLayout(header)

        self._grid_container = QWidget()
        self._grid = QGridLayout(self._grid_container)
        self._grid.setSpacing(6)
        outer_layout.addWidget(self._grid_container)
        outer_layout.addStretch()

        self.setWidget(outer)
        self._build_generation = 0
        # See CollectionView for why this doesn't rebuild() eagerly - this
        # grid has the biggest tiles in the app, so building all of them at
        # startup (before the view is even shown) is the single most
        # expensive thing MainWindow could do while the window is opening.

    def rebuild(self, plants: List[Plant]):
        self._clear_grid()
        self._build_generation += 1
        generation = self._build_generation

        self.count_label.setText(f"{len(plants)} species - click any image to open its full entry")

        # Widget/grid construction happens for every tile in one synchronous
        # pass - it's cheap (no image decoding here, just placeholders) and
        # doing it all at once means the grid's final size is locked in
        # immediately, before any scrolling can happen.
        ordered = sorted(plants, key=lambda p: p.sort_key)
        tiles = []
        for idx, plant in enumerate(ordered):
            tile = IdentifyTile(plant)
            tile.clicked.connect(self.plant_selected)
            self._grid.addWidget(tile, idx // COLUMNS, idx % COLUMNS)
            tiles.append(tile)

        self._load_images_chunk(tiles, 0, generation)

    def _load_images_chunk(self, tiles: List["IdentifyTile"], start: int, generation: int):
        if generation != self._build_generation:
            # A newer rebuild() call (a different filter, or the same one
            # re-triggered) has superseded this one - stop loading for it.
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
