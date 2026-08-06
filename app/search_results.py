from typing import List

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QScrollArea

from app.models import Plant


class SearchResultRow(QFrame):
    """One clickable row in the search results list."""

    clicked = Signal(str)

    def __init__(self, plant: Plant, parent=None):
        super().__init__(parent)
        self.plant = plant
        self.setObjectName("searchResultRow")
        self.setCursor(Qt.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setSpacing(2)

        name = plant.common_name or plant.scientific_name
        seen_mark = " ✓" if plant.seen else ""
        title = QLabel(f"{name}{seen_mark}")
        title.setObjectName("searchResultTitle")
        layout.addWidget(title)

        subtitle = QLabel(f"{plant.scientific_name} · {plant.family} → {plant.genus}")
        subtitle.setObjectName("searchResultSubtitle")
        layout.addWidget(subtitle)

    def mousePressEvent(self, event):
        self.clicked.emit(self.plant.id)
        super().mousePressEvent(event)


class SearchResultsWidget(QScrollArea):
    plant_selected = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self._content = QWidget()
        self._layout = QVBoxLayout(self._content)
        self._layout.setAlignment(Qt.AlignTop)
        self.setWidget(self._content)

    def show_results(self, label: str, plants: List[Plant]):
        self._clear()

        if not plants:
            empty = QLabel(f"No matches for {label}.")
            empty.setObjectName("searchHeader")
            self._layout.addWidget(empty)
            return

        header = QLabel(f"{len(plants)} result(s) for {label}")
        header.setObjectName("searchHeader")
        self._layout.addWidget(header)

        last_family = None
        for plant in plants:
            if plant.family != last_family:
                family_label = QLabel(plant.family)
                family_label.setObjectName("searchFamilyHeader")
                self._layout.addWidget(family_label)
                last_family = plant.family

            row = SearchResultRow(plant)
            row.clicked.connect(self.plant_selected)
            self._layout.addWidget(row)

    def _clear(self):
        while self._layout.count():
            item = self._layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.deleteLater()
