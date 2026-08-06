import random
from datetime import datetime
from itertools import groupby

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QTreeWidget,
    QTreeWidgetItem,
    QStackedWidget,
    QPushButton,
    QLabel,
    QLineEdit,
    QCheckBox,
    QSplitter,
    QDialog,
    QFileDialog,
    QMessageBox,
)

from app import storage
from app.pagination import paginate
from app.page_widget import PageWidget
from app.search_results import SearchResultsWidget
from app.collection_view import CollectionView
from app.identify_view import IdentifyView
from app.family_common_names import family_display_name
from app.stats import build_field_journal_text

SEARCHABLE_FIELDS = ("common_name", "family", "genus", "species", "description", "note")
SEARCH_DEBOUNCE_MS = 200
# Page turns and seen/note changes each ask to persist progress.json, but a
# fast page-flipping session or a quick run of seen-box toggles would
# otherwise mean one full-catalog disk write per event. Collapsing rapid
# bursts into a single write keeps navigation snappy without losing data -
# closeEvent() still forces an immediate, non-debounced save on quit.
PERSIST_DEBOUNCE_MS = 400

WELCOME_TEXT = """<p><b>Welcome, Stalker.</b></p>
<p>This is your Field Guide to the Flora of the Zone - a running catalog of
every plant species logged during your expeditions, mutated or otherwise.</p>
<ul>
<li>Search, browse by family, or filter to foodstuffs and anomalous
specimens from the sidebar.</li>
<li>The <b>Visual ID Gallery</b> you're looking at now is built for fast
identification - scroll the reference photos until you spot a match, then
click through to the full entry.</li>
<li><b>Collection View</b> tracks what you've actually logged in the field,
Pokedex-style.</li>
<li>Check "I've seen this plant in the Zone" and jot field notes on any
entry - your progress saves automatically.</li>
</ul>
<p>Stay safe out there.</p>"""

STYLE_SHEET = """
QMainWindow, QWidget {
    background-color: #1c1f1c;
    color: #d9e2d9;
    font-family: Consolas, monospace;
}
QTreeWidget {
    background-color: #22261f;
    border: 1px solid #3a4a3a;
}
QTreeWidget::item {
    padding: 3px;
}
QTreeWidget::item:selected {
    background-color: #4a6a3a;
}
#plantCard {
    background-color: #24281f;
    border: 1px solid #3a4a3a;
    border-radius: 4px;
    padding: 10px;
}
#plantCardAnomalous {
    background-color: #2a241c;
    border: 2px solid #c9822a;
    border-radius: 4px;
    padding: 10px;
}
#anomalousBadge {
    color: #e8a33d;
    font-weight: bold;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 2px 0px 4px 0px;
}
#plantCardOrnamental {
    background-color: #1c262a;
    border: 2px solid #3f8ea3;
    border-radius: 4px;
    padding: 10px;
}
#ornamentalBadge {
    color: #6fc2d9;
    font-weight: bold;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 2px 0px 4px 0px;
}
#plantTitle {
    font-size: 16px;
    font-weight: bold;
    color: #c9d9a9;
}
#scientificName {
    color: #8fae7f;
}
#breadcrumb {
    color: #6f8f6f;
    font-size: 11px;
}
#progressLabel {
    color: #c9d9a9;
    font-size: 12px;
    padding: 6px 4px;
}
#saveIndicator {
    color: #8fae7f;
    font-size: 11px;
    padding-left: 8px;
}
QLineEdit {
    background-color: #22261f;
    border: 1px solid #3a4a3a;
    padding: 5px;
    color: #d9e2d9;
}
#searchHeader {
    color: #c9d9a9;
    font-weight: bold;
    padding: 4px 2px;
}
#searchFamilyHeader {
    color: #8fae7f;
    font-weight: bold;
    padding: 8px 2px 2px 2px;
    border-top: 1px solid #3a4a3a;
}
#searchResultRow {
    padding: 4px;
    border-radius: 3px;
}
#searchResultRow:hover {
    background-color: #2c3a26;
}
#searchResultTitle {
    color: #d9e2d9;
    font-weight: bold;
}
#searchResultSubtitle {
    color: #6f8f6f;
    font-size: 11px;
}
QPushButton {
    background-color: #3a4a3a;
    border: 1px solid #5a7a4a;
    padding: 6px 14px;
}
QPushButton:disabled {
    color: #6a6a6a;
}
QPushButton:hover:!disabled {
    background-color: #4a6a3a;
}
QCheckBox {
    padding: 4px 2px;
}
#collectionProgress {
    color: #c9d9a9;
    font-size: 12px;
    padding: 6px 4px;
}
#statsHeader {
    background-color: #22261f;
    border: 1px solid #3a4a3a;
    border-radius: 4px;
    padding: 8px 12px;
}
#statsText {
    color: #c9d9a9;
    font-size: 12px;
}
#collectionTile {
    background-color: #22261f;
    border: 1px solid #3a4a3a;
    border-radius: 4px;
    padding: 6px;
}
#collectionTile:hover {
    border: 1px solid #5a7a4a;
    background-color: #2c3a26;
}
#collectionTileLabel {
    color: #d9e2d9;
    font-size: 11px;
}
#collectionTileLabelUnseen {
    color: #6a6a6a;
    font-size: 11px;
}
#identifyTile {
    background-color: #22261f;
    border: 1px solid #3a4a3a;
    border-radius: 4px;
    padding: 0px;
}
#identifyTile:hover {
    border: 1px solid #5a7a4a;
    background-color: #2c3a26;
}
#identifyTileName {
    color: #c9d9a9;
    font-weight: bold;
    font-size: 12px;
}
#identifyTileScientific {
    color: #8fae7f;
    font-size: 11px;
}
"""


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Field Guide to the Flora of the Zone")
        self.resize(1100, 750)
        self.setStyleSheet(STYLE_SHEET)
        if storage.LOGO_PATH.exists():
            self.setWindowIcon(QIcon(str(storage.LOGO_PATH)))

        self.plants = storage.load_plants()
        self.pages = paginate(self.plants)
        self.plant_to_page = {
            plant.id: idx for idx, page in enumerate(self.pages) for plant in page
        }

        self._species_items = {}
        self._family_items = {}  # family -> (item, [plants])
        self._page_widgets = {}  # page index -> built PageWidget (lazy)
        self._current_page_index = 0

        self._search_debounce = QTimer(self)
        self._search_debounce.setSingleShot(True)
        self._search_debounce.setInterval(SEARCH_DEBOUNCE_MS)
        self._search_debounce.timeout.connect(self._apply_filters)

        self._persist_debounce = QTimer(self)
        self._persist_debounce.setSingleShot(True)
        self._persist_debounce.setInterval(PERSIST_DEBOUNCE_MS)
        self._persist_debounce.timeout.connect(self._persist_state_now)

        self._build_ui()
        self._populate_tree()
        self._refresh_tree_checkmarks()
        self._update_progress_label()
        self._update_random_button_state()

        # _go_to_page still runs first so the book resumes at the right spot
        # underneath - the gallery is just what's on top at launch, and
        # "< Back to Guide" needs a real page already selected to return to.
        last_page = storage.load_last_page()
        self._go_to_page(last_page)
        self._show_identify()

        if not storage.load_welcome_dismissed():
            QTimer.singleShot(0, self._show_welcome_dialog)

    def _show_welcome_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Field Guide to the Flora of the Zone")
        dialog.setMinimumWidth(420)
        layout = QVBoxLayout(dialog)

        text = QLabel(WELCOME_TEXT)
        text.setWordWrap(True)
        text.setTextFormat(Qt.RichText)
        layout.addWidget(text)

        dont_show_checkbox = QCheckBox("Don't show this again")
        layout.addWidget(dont_show_checkbox)

        close_button = QPushButton("Enter the Zone")
        close_button.clicked.connect(dialog.accept)
        layout.addWidget(close_button)

        dialog.exec()

        if dont_show_checkbox.isChecked():
            storage.save_welcome_dismissed()

    def _build_ui(self):
        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.setContentsMargins(0, 0, 0, 0)

        self.progress_label = QLabel()
        self.progress_label.setObjectName("progressLabel")
        central_layout.addWidget(self.progress_label)

        splitter = QSplitter()

        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(0, 0, 0, 0)

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search the guide...")
        self.search_box.setClearButtonEnabled(True)
        self.search_box.textChanged.connect(self._on_search_text_changed)
        left_layout.addWidget(self.search_box)

        self.edible_checkbox = QCheckBox("Show only foodstuffs")
        self.edible_checkbox.toggled.connect(self._on_edible_toggled)
        left_layout.addWidget(self.edible_checkbox)

        self.anomalous_checkbox = QCheckBox("Show only anomalous")
        self.anomalous_checkbox.toggled.connect(self._on_anomalous_toggled)
        left_layout.addWidget(self.anomalous_checkbox)

        self.ornamental_checkbox = QCheckBox("Show only ornamental")
        self.ornamental_checkbox.toggled.connect(self._on_ornamental_toggled)
        left_layout.addWidget(self.ornamental_checkbox)

        self.collection_button = QPushButton("📖 Collection View")
        self.collection_button.clicked.connect(self._show_collection)
        left_layout.addWidget(self.collection_button)

        self.identify_button = QPushButton("🔍 Visual ID Gallery")
        self.identify_button.clicked.connect(self._show_identify)
        left_layout.addWidget(self.identify_button)

        self.random_button = QPushButton("🎲 Random Unseen")
        self.random_button.setToolTip("Jump to a random species you haven't logged yet")
        self.random_button.clicked.connect(self._go_random_unseen)
        left_layout.addWidget(self.random_button)

        self.export_button = QPushButton("📤 Export Field Journal")
        self.export_button.setToolTip("Save your logged species and field notes to a text file")
        self.export_button.clicked.connect(self._export_field_journal)
        left_layout.addWidget(self.export_button)

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.itemClicked.connect(self._on_tree_item_clicked)
        left_layout.addWidget(self.tree)

        splitter.addWidget(left)

        book_panel = QWidget()
        book_layout = QVBoxLayout(book_panel)
        book_layout.setContentsMargins(0, 0, 0, 0)

        # Pages are built lazily (see _ensure_page_built) rather than all 148
        # up front - each one decodes and scales at least one image, and
        # only ever one page is visible at a time, so building the other 147
        # before the window even shows would be pure wasted startup time.
        self.stack = QStackedWidget()
        book_layout.addWidget(self.stack)

        nav = QHBoxLayout()
        self.prev_button = QPushButton("< Prev")
        self.prev_button.clicked.connect(self._go_prev)
        self.page_label = QLabel()
        self.page_label.setAlignment(Qt.AlignCenter)
        self.next_button = QPushButton("Next >")
        self.next_button.clicked.connect(self._go_next)
        nav.addWidget(self.prev_button)
        nav.addWidget(self.page_label, stretch=1)
        nav.addWidget(self.next_button)
        book_layout.addLayout(nav)

        self.search_results = SearchResultsWidget()
        self.search_results.plant_selected.connect(self._on_search_result_selected)

        self.collection_view = CollectionView(self.plants)
        self.collection_view.plant_selected.connect(self._on_search_result_selected)
        self.collection_view.back_requested.connect(lambda: self._go_to_page(self._current_page_index))

        self.identify_view = IdentifyView(self.plants)
        self.identify_view.plant_selected.connect(self._on_search_result_selected)
        self.identify_view.back_requested.connect(lambda: self._go_to_page(self._current_page_index))

        self.right_stack = QStackedWidget()
        self.right_stack.addWidget(book_panel)
        self.right_stack.addWidget(self.search_results)
        self.right_stack.addWidget(self.collection_view)
        self.right_stack.addWidget(self.identify_view)

        splitter.addWidget(self.right_stack)
        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)
        splitter.setSizes([260, 840])

        central_layout.addWidget(splitter, stretch=1)
        self.setCentralWidget(central)

    def _populate_tree(self):
        for family, family_group in groupby(self.plants, key=lambda p: p.family):
            family_plants = sorted(family_group, key=lambda p: p.scientific_name.lower())
            family_item = QTreeWidgetItem([family_display_name(family)])
            self.tree.addTopLevelItem(family_item)
            self._family_items[family] = (family_item, family_plants)

            for plant in family_plants:
                leaf = QTreeWidgetItem([plant.scientific_name])
                leaf.setData(0, Qt.UserRole, plant.id)
                family_item.addChild(leaf)
                self._species_items[plant.id] = leaf
        self.tree.collapseAll()

    def _refresh_tree_checkmarks(self):
        for plant in self.plants:
            mark = " ✓" if plant.seen else ""
            self._species_items[plant.id].setText(0, plant.scientific_name + mark)
        for family, (item, plants) in self._family_items.items():
            mark = " ✓" if all(p.seen for p in plants) else ""
            item.setText(0, family_display_name(family) + mark)

    def _update_progress_label(self):
        seen = sum(1 for p in self.plants if p.seen)
        total = len(self.plants)
        self.progress_label.setText(f"Field Journal Progress: {seen} / {total} species logged")

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Right:
            self._go_next()
        elif event.key() == Qt.Key_Left:
            self._go_prev()
        else:
            super().keyPressEvent(event)

    def _on_tree_item_clicked(self, item: QTreeWidgetItem, _column: int):
        plant_id = item.data(0, Qt.UserRole)
        if plant_id is None:
            # Family-level node - toggle it open/closed instead of navigating.
            item.setExpanded(not item.isExpanded())
            return
        self._go_to_page(self.plant_to_page[plant_id])

    def _on_search_text_changed(self, _text: str):
        self._search_debounce.start()

    def _on_edible_toggled(self, _checked: bool):
        self._apply_filters()

    def _on_anomalous_toggled(self, _checked: bool):
        self._apply_filters()

    def _on_ornamental_toggled(self, _checked: bool):
        self._apply_filters()

    def _matching_plants(self, query: str, edible_only: bool, anomalous_only: bool, ornamental_only: bool):
        query_lower = query.lower()
        matches = [
            p
            for p in self.plants
            if (not query or self._matches_query(p, query_lower))
            and (not edible_only or p.edible)
            and (not anomalous_only or p.anomalous)
            and (not ornamental_only or p.ornamental)
        ]
        matches.sort(key=lambda p: p.sort_key)
        return matches

    def _filter_label(self, query: str, edible_only: bool, anomalous_only: bool, ornamental_only: bool) -> str:
        parts = []
        if query:
            parts.append(f'"{query}"')
        if edible_only:
            parts.append("foodstuffs")
        if anomalous_only:
            parts.append("anomalous specimens")
        if ornamental_only:
            parts.append("ornamental specimens")
        return " + ".join(parts) if parts else "everything"

    def _apply_filters(self):
        self._search_debounce.stop()
        query = self.search_box.text().strip()
        edible_only = self.edible_checkbox.isChecked()
        anomalous_only = self.anomalous_checkbox.isChecked()
        ornamental_only = self.ornamental_checkbox.isChecked()
        matches = self._matching_plants(query, edible_only, anomalous_only, ornamental_only)

        current = self.right_stack.currentIndex()
        if current == 2:
            self.collection_view.rebuild(matches)
            return
        if current == 3:
            self.identify_view.rebuild(matches)
            return

        if not query and not edible_only and not anomalous_only and not ornamental_only:
            self.right_stack.setCurrentIndex(0)
            return

        label = self._filter_label(query, edible_only, anomalous_only, ornamental_only)
        self.search_results.show_results(label, matches)
        self.right_stack.setCurrentIndex(1)

    def _show_collection(self):
        self.right_stack.setCurrentIndex(2)
        self._apply_filters()

    def _show_identify(self):
        self.right_stack.setCurrentIndex(3)
        self._apply_filters()

    def _go_random_unseen(self):
        unseen = [p for p in self.plants if not p.seen]
        if not unseen:
            return
        plant = random.choice(unseen)
        self._on_search_result_selected(plant.id)

    def _update_random_button_state(self):
        has_unseen = any(not p.seen for p in self.plants)
        self.random_button.setEnabled(has_unseen)
        self.random_button.setToolTip(
            "Jump to a random species you haven't logged yet"
            if has_unseen
            else "Every species has been logged!"
        )

    def _export_field_journal(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Export Field Journal", "field_journal.txt", "Text File (*.txt)"
        )
        if not path:
            return
        if not path.lower().endswith(".txt"):
            path += ".txt"

        with open(path, "w", encoding="utf-8") as f:
            f.write(build_field_journal_text(self.plants))

        QMessageBox.information(self, "Export complete", f"Field journal saved to:\n{path}")

    def _matches_query(self, plant, query_lower: str) -> bool:
        if query_lower in plant.scientific_name.lower():
            return True
        return any(query_lower in getattr(plant, field, "").lower() for field in SEARCHABLE_FIELDS)

    def _on_search_result_selected(self, plant_id: str):
        self._select_tree_item(plant_id)
        self._go_to_page(self.plant_to_page[plant_id])

    def _select_tree_item(self, plant_id: str):
        item = self._species_items.get(plant_id)
        if item is None:
            return
        ancestor = item.parent()
        while ancestor is not None:
            ancestor.setExpanded(True)
            ancestor = ancestor.parent()
        self.tree.setCurrentItem(item)
        self.tree.scrollToItem(item)

    def _ensure_page_built(self, index: int) -> PageWidget:
        """Build the PageWidget for this page on first visit and cache it -

        pages are never built twice, but also never built before they're
        actually needed.
        """
        page = self._page_widgets.get(index)
        if page is None:
            page = PageWidget(self.pages[index], all_plants=self.plants)
            page.changed.connect(self._on_progress_changed)
            page.link_clicked.connect(self._on_search_result_selected)
            self.stack.addWidget(page)
            self._page_widgets[index] = page
        return page

    def _go_to_page(self, index: int):
        self.right_stack.setCurrentIndex(0)
        self._flush_current_page()
        index = max(0, min(index, len(self.pages) - 1))
        page = self._ensure_page_built(index)
        self.stack.setCurrentWidget(page)
        self._current_page_index = index
        self.page_label.setText(f"Page {index + 1} of {len(self.pages)}")
        self.prev_button.setEnabled(index > 0)
        self.next_button.setEnabled(index < len(self.pages) - 1)
        self._persist_state()

    def _go_prev(self):
        self._go_to_page(self._current_page_index - 1)

    def _go_next(self):
        self._go_to_page(self._current_page_index + 1)

    def _flush_current_page(self):
        current = self.stack.currentWidget()
        if current is not None:
            current.flush_pending_notes()

    def _on_progress_changed(self):
        self._refresh_tree_checkmarks()
        self._update_progress_label()
        self._update_random_button_state()
        self._persist_state()

    def _persist_state(self):
        """Schedule a save - multiple rapid changes (fast page-turning, a run

        of seen-box toggles) collapse into a single disk write instead of one
        per event. See _persist_state_now for the immediate, synchronous
        version used when the app can't wait for the debounce to fire.
        """
        self._persist_debounce.start()

    def _persist_state_now(self):
        self._persist_debounce.stop()
        storage.save_progress(self.plants, current_page=self._current_page_index)

    def closeEvent(self, event):
        self._flush_current_page()
        self._persist_state_now()
        super().closeEvent(event)
