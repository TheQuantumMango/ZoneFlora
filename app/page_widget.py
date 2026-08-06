from typing import List

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QHBoxLayout, QScrollArea

from app.models import Plant
from app.plant_card import PlantCard


class PageWidget(QScrollArea):
    """A single guidebook page holding 1-2 plant cards."""

    changed = Signal()
    link_clicked = Signal(str)

    def __init__(self, plants: List[Plant], all_plants: List[Plant] = None, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.plants = plants
        self.cards: List[PlantCard] = []

        content = QWidget()
        layout = QHBoxLayout(content)
        layout.setSpacing(16)

        for plant in plants:
            card = PlantCard(plant, all_plants=all_plants)
            card.changed.connect(self.changed)
            card.link_clicked.connect(self.link_clicked)
            layout.addWidget(card)
            self.cards.append(card)

        self.setWidget(content)

    def flush_pending_notes(self):
        for card in self.cards:
            card.flush_pending_note()
