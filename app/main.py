"""
Application entry point for PrivacyLens.

Launches the PyQt6 GUI and wires up the detection engine.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from app.gui.main_window import MainWindow


def main() -> None:
    """Start the PrivacyLens desktop application."""
    app = QApplication(sys.argv)
    app.setApplicationName("PrivacyLens")

    base_path = Path(__file__).resolve().parent.parent
    window = MainWindow(base_path=base_path)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

