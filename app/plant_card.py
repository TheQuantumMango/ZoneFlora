from typing import List

from PySide6.QtCore import Qt, Signal, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QCheckBox,
    QPlainTextEdit,
    QFrame,
    QDialog,
    QPushButton,
)

from app.cross_reference import linkify_description
from app.images import load_plant_pixmap, photo_count, PLACEHOLDER_SIZE, ZOOM_SIZE
from app.models import Plant

NOTE_SAVE_DELAY_MS = 600
SAVE_INDICATOR_DURATION_MS = 1800


class ClickableImageLabel(QLabel):
    clicked = Signal()

    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)


class PlantCard(QFrame):
    """One plant's entry within a guidebook page."""

    changed = Signal()
    link_clicked = Signal(str)

    def __init__(self, plant: Plant, all_plants: List[Plant] = None, parent=None):
        super().__init__(parent)
        self.plant = plant
        self.all_plants = all_plants or [plant]
        if plant.anomalous:
            card_style = "plantCardAnomalous"
        elif plant.ornamental:
            card_style = "plantCardOrnamental"
        else:
            card_style = "plantCard"
        self.setObjectName(card_style)
        self.setFrameShape(QFrame.StyledPanel)

        self._photo_index = 0
        self._photo_count = photo_count(plant)
        self._zoom_label = None
        self._zoom_counter_label = None

        self._save_timer = QTimer(self)
        self._save_timer.setSingleShot(True)
        self._save_timer.setInterval(NOTE_SAVE_DELAY_MS)
        self._save_timer.timeout.connect(self._commit_note)

        self._save_indicator_timer = QTimer(self)
        self._save_indicator_timer.setSingleShot(True)
        self._save_indicator_timer.setInterval(SAVE_INDICATOR_DURATION_MS)
        self._save_indicator_timer.timeout.connect(lambda: self.save_indicator.setText(""))

        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(8)

        self.photo_label = ClickableImageLabel()
        self.photo_label.setAlignment(Qt.AlignCenter)
        # Fixed size, not just a scaling cap: entries can mix curated square
        # game textures with cropped/widescreen game screenshots across their
        # photo carousel. Without a fixed label size the card would resize
        # itself every time "Photo >" landed on a differently-shaped image -
        # same reflow problem the gallery grids solve with a fixed tile size.
        self.photo_label.setFixedSize(*PLACEHOLDER_SIZE)
        self.photo_label.setCursor(Qt.PointingHandCursor)
        self.photo_label.setToolTip("Click to enlarge")
        self.photo_label.clicked.connect(self._show_zoomed_photo)
        layout.addWidget(self.photo_label)

        nav = QHBoxLayout()
        self.photo_prev_button = QPushButton("< Photo")
        self.photo_prev_button.clicked.connect(self._prev_photo)
        self.photo_counter_label = QLabel()
        self.photo_counter_label.setAlignment(Qt.AlignCenter)
        self.photo_counter_label.setObjectName("breadcrumb")
        self.photo_next_button = QPushButton("Photo >")
        self.photo_next_button.clicked.connect(self._next_photo)
        nav.addWidget(self.photo_prev_button)
        nav.addWidget(self.photo_counter_label, stretch=1)
        nav.addWidget(self.photo_next_button)
        layout.addLayout(nav)

        self._update_photo()

        if self.plant.anomalous:
            badge = QLabel("⚠ ANOMALOUS SPECIMEN")
            badge.setObjectName("anomalousBadge")
            layout.addWidget(badge)
        elif self.plant.ornamental:
            badge = QLabel("🌿 ORNAMENTAL — LANDSCAPING, NOT WILD ZONE FLORA")
            badge.setObjectName("ornamentalBadge")
            layout.addWidget(badge)

        breadcrumb = QLabel(f"{self.plant.family} → {self.plant.genus}")
        breadcrumb.setObjectName("breadcrumb")
        layout.addWidget(breadcrumb)

        name = self.plant.common_name or self.plant.scientific_name
        title = QLabel(name)
        title.setObjectName("plantTitle")
        title.setWordWrap(True)
        layout.addWidget(title)

        scientific = QLabel(f"<i>{self.plant.scientific_name}</i>")
        scientific.setObjectName("scientificName")
        layout.addWidget(scientific)

        description = QLabel(
            linkify_description(self.plant.description, self.all_plants, self.plant.id)
            or "No description yet."
        )
        description.setWordWrap(True)
        description.setObjectName("description")
        description.setTextFormat(Qt.RichText)
        description.setTextInteractionFlags(Qt.TextBrowserInteraction)
        description.setOpenExternalLinks(False)
        description.linkActivated.connect(self.link_clicked)
        layout.addWidget(description)

        seen_row = QHBoxLayout()
        self.seen_box = QCheckBox("I've seen this plant in the Zone")
        self.seen_box.setChecked(self.plant.seen)
        self.seen_box.toggled.connect(self._on_seen_toggled)
        seen_row.addWidget(self.seen_box)

        self.save_indicator = QLabel("")
        self.save_indicator.setObjectName("saveIndicator")
        seen_row.addWidget(self.save_indicator)
        seen_row.addStretch()
        layout.addLayout(seen_row)

        note_label = QLabel("Field notes:")
        layout.addWidget(note_label)

        self.note_edit = QPlainTextEdit()
        self.note_edit.setPlainText(self.plant.note)
        self.note_edit.setPlaceholderText("Where did you find it? Any details worth remembering...")
        self.note_edit.setFixedHeight(80)
        self.note_edit.textChanged.connect(self._on_note_edited)
        layout.addWidget(self.note_edit)

        layout.addStretch()

    def _update_photo(self):
        self.photo_label.setPixmap(load_plant_pixmap(self.plant, index=self._photo_index))
        if self._photo_count > 1:
            self.photo_counter_label.setText(f"{self._photo_index + 1} / {self._photo_count}")
        elif self._photo_count == 1:
            self.photo_counter_label.setText("1 / 1")
        else:
            self.photo_counter_label.setText("No photo yet")
        has_multiple = self._photo_count > 1
        self.photo_prev_button.setEnabled(has_multiple)
        self.photo_next_button.setEnabled(has_multiple)
        self.photo_prev_button.setVisible(has_multiple)
        self.photo_next_button.setVisible(has_multiple)

    def _prev_photo(self):
        if self._photo_count <= 1:
            return
        self._photo_index = (self._photo_index - 1) % self._photo_count
        self._update_photo()
        if self._zoom_label is not None:
            self._zoom_label.setPixmap(load_plant_pixmap(self.plant, index=self._photo_index, size=ZOOM_SIZE))
            self._update_zoom_counter()

    def _next_photo(self):
        if self._photo_count <= 1:
            return
        self._photo_index = (self._photo_index + 1) % self._photo_count
        self._update_photo()
        if self._zoom_label is not None:
            self._zoom_label.setPixmap(load_plant_pixmap(self.plant, index=self._photo_index, size=ZOOM_SIZE))
            self._update_zoom_counter()

    def _update_zoom_counter(self):
        if self._zoom_counter_label is None:
            return
        if self._photo_count > 1:
            self._zoom_counter_label.setText(f"{self._photo_index + 1} / {self._photo_count}")
        elif self._photo_count == 1:
            self._zoom_counter_label.setText("1 / 1")
        else:
            self._zoom_counter_label.setText("No photo yet")

    def _show_zoomed_photo(self):
        self._zoom_label = None
        self._zoom_counter_label = None

        dialog = QDialog(self)
        dialog.setWindowTitle(self.plant.scientific_name)
        layout = QVBoxLayout(dialog)

        self._zoom_label = QLabel()
        self._zoom_label.setAlignment(Qt.AlignCenter)
        self._zoom_label.setPixmap(load_plant_pixmap(self.plant, index=self._photo_index, size=ZOOM_SIZE))
        layout.addWidget(self._zoom_label)

        nav = QHBoxLayout()
        prev_button = QPushButton("< Photo")
        prev_button.clicked.connect(self._prev_photo)
        self._zoom_counter_label = QLabel()
        self._zoom_counter_label.setAlignment(Qt.AlignCenter)
        next_button = QPushButton("Photo >")
        next_button.clicked.connect(self._next_photo)
        nav.addWidget(prev_button)
        nav.addWidget(self._zoom_counter_label, stretch=1)
        nav.addWidget(next_button)

        has_multiple = self._photo_count > 1
        prev_button.setEnabled(has_multiple)
        next_button.setEnabled(has_multiple)
        prev_button.setVisible(has_multiple)
        next_button.setVisible(has_multiple)
        self._update_zoom_counter()

        layout.addLayout(nav)
        dialog.exec()
        self._zoom_label = None
        self._zoom_counter_label = None

    def _on_seen_toggled(self, checked: bool):
        self.plant.seen = checked
        self.changed.emit()
        self._flash_saved()

    def _flash_saved(self):
        self.save_indicator.setText("✓ saved")
        self._save_indicator_timer.start()

    def _on_note_edited(self):
        self._save_timer.start()

    def _commit_note(self):
        self.plant.note = self.note_edit.toPlainText()
        self.changed.emit()
        self._flash_saved()

    def flush_pending_note(self):
        """Force-commit a note edit that hasn't hit the debounce timeout yet."""
        if self._save_timer.isActive():
            self._save_timer.stop()
            self._commit_note()
