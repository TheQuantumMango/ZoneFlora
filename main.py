import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from app import storage
from app.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    if storage.LOGO_PATH.exists():
        app.setWindowIcon(QIcon(str(storage.LOGO_PATH)))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
