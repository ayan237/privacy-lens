from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import cv2
import numpy as np
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QAction, QFont, QIcon, QImage, QKeySequence, QPixmap
from PyQt6.QtWidgets import (
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QStatusBar,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from app.core.detection_engine import DetectionEngine
from app.core.redactor import Redactor
from app.gui.detection_panel import DetectionPanel
from app.gui.image_canvas import ImageCanvas
from app.models.detection import Detection
from app.utils.image_utils import get_image_info, load_image, pil_to_numpy, numpy_to_pil
from app.utils.metadata import remove_exif_metadata


class MainWindow(QMainWindow):
    """Main application window with image canvas and detection panel."""

    def __init__(self, base_path: Path, parent=None) -> None:
        super().__init__(parent)
        self.base_path = base_path
        self.setWindowTitle("PrivacyLens - AI-Powered Document Sanitizer")
        self.resize(1600, 1000)
        
        # Apply modern styling
        self.setStyleSheet(self._get_modern_stylesheet())
        
        # Create welcome screen
        self.welcome_widget = self._create_welcome_screen()
        
        self.canvas = ImageCanvas(self)
        self.panel = DetectionPanel(self)

        self.panel.set_callbacks(
            on_selection_changed=self._on_detection_selected,
            on_enabled_changed=self._on_detection_toggled,
        )

        # Create main splitter
        splitter = QSplitter(Qt.Orientation.Horizontal, self)
        splitter.addWidget(self.canvas)
        splitter.addWidget(self.panel)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 1)
        splitter.setHandleWidth(2)

        # Stack welcome screen and main interface
        self.main_stack = QWidget()
        stack_layout = QVBoxLayout(self.main_stack)
        stack_layout.setContentsMargins(0, 0, 0, 0)
        stack_layout.addWidget(self.welcome_widget)
        stack_layout.addWidget(splitter)
        
        # Initially hide the main interface
        splitter.hide()

        self.setCentralWidget(self.main_stack)

        # Modern status bar
        self.status_bar = QStatusBar(self)
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background: #2b2b2b;
                color: #ffffff;
                border-top: 1px solid #404040;
                font-size: 12px;
            }
        """)
        self.setStatusBar(self.status_bar)

        self._current_image_path: Optional[Path] = None
        self._current_image_bgr: Optional[np.ndarray] = None
        self._current_detections: List[Detection] = []

        self.detection_engine = DetectionEngine()
        self.redactor = Redactor()

        self._build_modern_menu()
        self._build_toolbar()
        
        # Status message timer
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(lambda: self.status_bar.clearMessage())

    # Menu & actions

    def _get_modern_stylesheet(self) -> str:
        """Return modern dark theme stylesheet."""
        return """
        QMainWindow {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        
        QSplitter::handle {
            background-color: #404040;
        }
        
        QSplitter::handle:hover {
            background-color: #505050;
        }
        
        QMenuBar {
            background-color: #2b2b2b;
            color: #ffffff;
            border-bottom: 1px solid #404040;
            padding: 4px;
        }
        
        QMenuBar::item {
            background-color: transparent;
            padding: 8px 12px;
            border-radius: 4px;
        }
        
        QMenuBar::item:selected {
            background-color: #404040;
        }
        
        QMenu {
            background-color: #2b2b2b;
            color: #ffffff;
            border: 1px solid #404040;
            border-radius: 6px;
            padding: 4px;
        }
        
        QMenu::item {
            padding: 8px 20px;
            border-radius: 4px;
        }
        
        QMenu::item:selected {
            background-color: #404040;
        }
        
        QToolBar {
            background-color: #2b2b2b;
            border: none;
            spacing: 8px;
            padding: 8px;
        }
        
        QPushButton {
            background-color: #0d7377;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 13px;
        }
        
        QPushButton:hover {
            background-color: #14a085;
        }
        
        QPushButton:pressed {
            background-color: #0a5d61;
        }
        
        QPushButton:disabled {
            background-color: #404040;
            color: #808080;
        }
        
        QLabel {
            color: #ffffff;
        }
        """

    def _create_welcome_screen(self) -> QWidget:
        """Create an attractive welcome screen."""
        welcome = QWidget()
        welcome.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1e1e1e, stop:1 #2b2b2b);
            }
        """)
        
        layout = QVBoxLayout(welcome)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(30)
        
        # Logo/Title
        title = QLabel("🔒 PrivacyLens")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                font-size: 48px;
                font-weight: bold;
                color: #14a085;
                margin: 20px;
            }
        """)
        
        # Subtitle
        subtitle = QLabel("AI-Powered Document & Screenshot Sanitizer")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            QLabel {
                font-size: 18px;
                color: #cccccc;
                margin-bottom: 40px;
            }
        """)
        
        # Features list
        features_frame = QFrame()
        features_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(20, 160, 133, 0.1);
                border: 2px solid #14a085;
                border-radius: 12px;
                padding: 20px;
                max-width: 600px;
            }
        """)
        
        features_layout = QVBoxLayout(features_frame)
        features = [
            "🎯 Automatic face detection and blurring",
            "📝 OCR text extraction and PII detection", 
            "🔍 Detects SSN, credit cards, emails, phone numbers",
            "🖼️ Interactive preview with selective redaction",
            "🗑️ Automatic EXIF metadata removal"
        ]
        
        for feature in features:
            label = QLabel(feature)
            label.setStyleSheet("""
                QLabel {
                    font-size: 14px;
                    color: #ffffff;
                    padding: 8px;
                }
            """)
            features_layout.addWidget(label)
        
        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)
        
        open_btn = QPushButton("📁 Open Image")
        open_btn.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                padding: 15px 30px;
                background-color: #14a085;
            }
            QPushButton:hover {
                background-color: #17c4a3;
            }
        """)
        open_btn.clicked.connect(self.open_image)
        
        demo_btn = QPushButton("🎮 Try Demo")
        demo_btn.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                padding: 15px 30px;
                background-color: #404040;
            }
            QPushButton:hover {
                background-color: #505050;
            }
        """)
        
        button_layout.addWidget(open_btn)
        button_layout.addWidget(demo_btn)
        
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(features_frame, 0, Qt.AlignmentFlag.AlignCenter)
        layout.addLayout(button_layout)
        layout.addStretch()
        
        return welcome

    def _build_toolbar(self) -> None:
        """Create modern toolbar."""
        toolbar = QToolBar("Main Toolbar", self)
        toolbar.setMovable(False)
        toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        
        # Open button
        open_btn = QPushButton("📁 Open Image")
        open_btn.clicked.connect(self.open_image)
        toolbar.addWidget(open_btn)
        
        toolbar.addSeparator()
        
        # Detect button  
        detect_btn = QPushButton("🔍 Run All Detections")
        detect_btn.clicked.connect(self.run_all_detections)
        toolbar.addWidget(detect_btn)
        
        toolbar.addSeparator()
        
        # Export button
        export_btn = QPushButton("💾 Export Clean Image")
        export_btn.clicked.connect(self.export_image)
        toolbar.addWidget(export_btn)
        
        self.addToolBar(toolbar)

    def _build_modern_menu(self) -> None:
        file_menu = self.menuBar().addMenu("&File")

        open_action = QAction("📁 &Open Image...", self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.triggered.connect(self.open_image)
        file_menu.addAction(open_action)

        export_action = QAction("💾 &Export Clean Image...", self)
        export_action.setShortcut(QKeySequence("Ctrl+E"))
        export_action.triggered.connect(self.export_image)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QAction("🚪 E&xit", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        detect_menu = self.menuBar().addMenu("&Detections")

        detect_all_action = QAction("🔍 Run &All Detections", self)
        detect_all_action.setShortcut(QKeySequence("F8"))
        detect_all_action.triggered.connect(self.run_all_detections)
        detect_menu.addAction(detect_all_action)
        
        view_menu = self.menuBar().addMenu("&View")
        
        home_action = QAction("🏠 Show &Welcome Screen", self)
        home_action.setShortcut(QKeySequence("Ctrl+H"))
        home_action.triggered.connect(self._show_welcome)
        view_menu.addAction(home_action)

    # File operations
    
    def _show_welcome(self) -> None:
        """Show welcome screen."""
        self.welcome_widget.show()
        # Hide main interface
        for i in range(self.main_stack.layout().count()):
            widget = self.main_stack.layout().itemAt(i).widget()
            if widget != self.welcome_widget:
                widget.hide()

    def open_image(self) -> None:
        path_str, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            str(self.base_path),
            "Images (*.png *.jpg *.jpeg *.bmp *.tif *.tiff);;All Files (*)",
        )
        if not path_str:
            return
        path = Path(path_str)
        try:
            pil_img = load_image(path)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, "Error", f"Failed to load image:\n{exc}")
            return

        # Hide welcome screen and show main interface
        self.welcome_widget.hide()
        for i in range(self.main_stack.layout().count()):
            widget = self.main_stack.layout().itemAt(i).widget()
            if widget != self.welcome_widget:
                widget.show()

        self._current_image_path = path
        self._current_image_bgr = pil_to_numpy(pil_img)

        qimage = self._numpy_to_qimage(self._current_image_bgr)
        pix = QPixmap.fromImage(qimage)
        self.canvas.set_image(pix)

        self._current_detections = []
        self.canvas.set_detections([])
        self.panel.set_detections([])

        w, h, size, fmt = get_image_info(path)
        self._show_status(f"✅ Loaded {path.name} - {w}x{h} {fmt} ({size:,} bytes)", 5000)

    def export_image(self) -> None:
        if self._current_image_bgr is None or not self._current_detections:
            QMessageBox.information(
                self, 
                "Export", 
                "No image loaded or no detections found.\n\nPlease load an image and run detections first."
            )
            return

        redacted = self.redactor.apply_all(self._current_image_bgr, self._current_detections)
        default_name = (
            (self._current_image_path.stem + "_clean" + self._current_image_path.suffix)
            if self._current_image_path
            else "redacted.png"
        )
        out_path_str, _ = QFileDialog.getSaveFileName(
            self, 
            "Export Clean Image", 
            str(self.base_path / default_name), 
            "PNG Images (*.png);;JPEG Images (*.jpg);;All Images (*.png *.jpg *.jpeg)"
        )
        if not out_path_str:
            return

        out_path = Path(out_path_str)
        # Save via Pillow, then strip metadata
        pil_img = numpy_to_pil(redacted)
        pil_img.save(out_path)
        try:
            remove_exif_metadata(out_path, out_path)
        except Exception:
            # Best-effort; ignore metadata removal failures.
            pass

        self._show_status(f"💾 Exported redacted image to {out_path.name}", 5000)

    # Detection operations

    def run_all_detections(self) -> None:
        if self._current_image_bgr is None:
            QMessageBox.information(
                self, 
                "Detections", 
                "No image loaded.\n\nPlease open an image first using File → Open Image."
            )
            return

        self._show_status("🔍 Running AI detections...", 0)
        result = self.detection_engine.run_all(self._current_image_bgr)
        self._current_detections = list(result.faces) + list(result.texts)
        self.canvas.set_detections(self._current_detections)
        self.panel.set_detections(self._current_detections)
        
        faces_count = len(result.faces)
        texts_count = len(result.texts)
        pii_count = sum(1 for d in result.texts if d.metadata.get("pii_type"))
        
        self._show_status(
            f"✅ Detection complete: {faces_count} faces, {texts_count} text regions, {pii_count} PII items", 
            5000
        )

    # Callbacks from panel

    def _on_detection_selected(self, det_id: Optional[str]) -> None:
        self.canvas.set_selected_detection(det_id)

    def _on_detection_toggled(self, _det: Detection) -> None:
        # Just redraw overlays; the redactor will read the updated enabled flags.
        self.canvas.set_detections(self._current_detections)

    # Helpers
    
    def _show_status(self, message: str, timeout: int = 0) -> None:
        """Show status message with optional timeout."""
        self.status_bar.showMessage(message)
        if timeout > 0:
            self.status_timer.stop()
            self.status_timer.start(timeout)

    @staticmethod
    def _numpy_to_qimage(arr: np.ndarray) -> QImage:
        """Convert BGR NumPy image to QImage."""
        if arr.ndim == 2:
            h, w = arr.shape
            bytes_per_line = w
            return QImage(arr.data, w, h, bytes_per_line, QImage.Format.Format_Grayscale8).copy()
        if arr.ndim == 3 and arr.shape[2] == 3:
            rgb = cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            bytes_per_line = ch * w
            return QImage(rgb.data, w, h, bytes_per_line, QImage.Format.Format_RGB888).copy()
        raise ValueError("Unsupported image array shape for conversion to QImage.")

