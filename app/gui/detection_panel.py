from __future__ import annotations

from typing import Callable, List, Optional

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.models.detection import Detection


class DetectionPanel(QWidget):
    """Side panel listing detections and allowing basic toggling."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._detections: List[Detection] = []
        self._on_selection_changed: Optional[Callable[[Optional[str]], None]] = None
        self._on_enabled_changed: Optional[Callable[[Detection], None]] = None

        # Apply modern styling
        self.setStyleSheet(self._get_panel_stylesheet())
        self.setMinimumWidth(350)
        self.setMaximumWidth(450)

        # Header
        header = QLabel("🔍 Detection Results")
        header.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #14a085;
                padding: 15px;
                background-color: rgba(20, 160, 133, 0.1);
                border-radius: 8px;
                margin-bottom: 10px;
            }
        """)

        # Summary section
        self.summary_frame = QFrame()
        self.summary_frame.setStyleSheet("""
            QFrame {
                background-color: #2b2b2b;
                border: 1px solid #404040;
                border-radius: 8px;
                padding: 10px;
                margin: 5px 0px;
            }
        """)
        
        summary_layout = QVBoxLayout(self.summary_frame)
        self.summary_label = QLabel("No detections yet")
        self.summary_label.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #cccccc;
                font-weight: bold;
            }
        """)
        summary_layout.addWidget(self.summary_label)

        # Filter section
        filter_frame = QFrame()
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: #2b2b2b;
                border: 1px solid #404040;
                border-radius: 8px;
                padding: 10px;
                margin: 5px 0px;
            }
        """)
        
        filter_layout = QVBoxLayout(filter_frame)
        filter_label = QLabel("🔽 Filter Results:")
        filter_label.setStyleSheet("font-weight: bold; color: #ffffff; margin-bottom: 5px;")
        
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All Detections", "👤 Faces Only", "📝 Text Only", "⚠️ PII Only"])
        self.filter_combo.setStyleSheet("""
            QComboBox {
                background-color: #404040;
                color: #ffffff;
                border: 1px solid #606060;
                border-radius: 4px;
                padding: 8px;
                font-size: 13px;
            }
            QComboBox:hover {
                border-color: #14a085;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #ffffff;
                margin-right: 10px;
            }
        """)
        
        filter_layout.addWidget(filter_label)
        filter_layout.addWidget(self.filter_combo)

        # Detection list
        list_label = QLabel("📋 Detected Items:")
        list_label.setStyleSheet("font-weight: bold; color: #ffffff; margin: 10px 0px 5px 0px;")
        
        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet("""
            QListWidget {
                background-color: #1e1e1e;
                border: 1px solid #404040;
                border-radius: 8px;
                padding: 5px;
            }
            QListWidget::item {
                border-bottom: 1px solid #333333;
                padding: 5px;
                margin: 2px;
                border-radius: 4px;
            }
            QListWidget::item:selected {
                background-color: #14a085;
                color: white;
            }
            QListWidget::item:hover {
                background-color: #404040;
            }
        """)
        
        self.list_widget.currentItemChanged.connect(self._handle_item_changed)
        self.filter_combo.currentIndexChanged.connect(self._refresh_list)

        # Action buttons
        button_frame = QFrame()
        button_frame.setStyleSheet("""
            QFrame {
                background-color: #2b2b2b;
                border: 1px solid #404040;
                border-radius: 8px;
                padding: 10px;
                margin: 5px 0px;
            }
        """)
        
        button_layout = QVBoxLayout(button_frame)
        
        self.enable_all_btn = QPushButton("✅ Enable All")
        self.disable_all_btn = QPushButton("❌ Disable All")
        
        for btn in [self.enable_all_btn, self.disable_all_btn]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #404040;
                    color: white;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 4px;
                    font-size: 12px;
                    margin: 2px;
                }
                QPushButton:hover {
                    background-color: #505050;
                }
            """)
        
        self.enable_all_btn.clicked.connect(self._enable_all)
        self.disable_all_btn.clicked.connect(self._disable_all)
        
        button_layout.addWidget(self.enable_all_btn)
        button_layout.addWidget(self.disable_all_btn)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.addWidget(header)
        main_layout.addWidget(self.summary_frame)
        main_layout.addWidget(filter_frame)
        main_layout.addWidget(list_label)
        main_layout.addWidget(self.list_widget, stretch=1)
        main_layout.addWidget(button_frame)

        self.setLayout(main_layout)

    def _get_panel_stylesheet(self) -> str:
        """Return stylesheet for the detection panel."""
        return """
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        """

    def _enable_all(self) -> None:
        """Enable all detections."""
        for det in self._detections:
            det.enabled = True
            if self._on_enabled_changed:
                self._on_enabled_changed(det)
        self._refresh_list()

    def _disable_all(self) -> None:
        """Disable all detections."""
        for det in self._detections:
            det.enabled = False
            if self._on_enabled_changed:
                self._on_enabled_changed(det)
        self._refresh_list()

    def set_callbacks(
        self,
        on_selection_changed: Optional[Callable[[Optional[str]], None]] = None,
        on_enabled_changed: Optional[Callable[[Detection], None]] = None,
    ) -> None:
        self._on_selection_changed = on_selection_changed
        self._on_enabled_changed = on_enabled_changed

    def set_detections(self, detections: List[Detection]) -> None:
        self._detections = detections
        self._update_summary()
        self._refresh_list()

    def _update_summary(self) -> None:
        faces = sum(1 for d in self._detections if d.type == "face")
        texts = sum(1 for d in self._detections if d.type == "text")
        pii = sum(1 for d in self._detections if d.metadata.get("pii_type"))
        
        if not self._detections:
            self.summary_label.setText("No detections yet\nLoad an image and run detection")
        else:
            enabled_count = sum(1 for d in self._detections if d.enabled)
            self.summary_label.setText(
                f"👤 Faces: {faces}  📝 Text: {texts}  ⚠️ PII: {pii}\n"
                f"✅ Enabled: {enabled_count}/{len(self._detections)}"
            )

    def _refresh_list(self) -> None:
        self.list_widget.clear()
        current_filter = self.filter_combo.currentText()
        
        for det in self._detections:
            if current_filter == "👤 Faces Only" and det.type != "face":
                continue
            if current_filter == "📝 Text Only" and det.type != "text":
                continue
            if current_filter == "⚠️ PII Only" and not det.metadata.get("pii_type"):
                continue

            item = QListWidgetItem()
            item.setData(Qt.ItemDataRole.UserRole, det.id)
            widget = self._create_item_widget(det)
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, widget)
            
            # Set item height
            item.setSizeHint(widget.sizeHint())

    def _create_item_widget(self, det: Detection) -> QWidget:
        container = QWidget()
        container.setStyleSheet("""
            QWidget {
                background-color: transparent;
                padding: 5px;
            }
        """)
        
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 8, 10, 8)
        
        # Checkbox
        cb = QCheckBox()
        cb.setChecked(det.enabled)
        cb.setStyleSheet("""
            QCheckBox {
                font-size: 14px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 3px;
                border: 2px solid #606060;
            }
            QCheckBox::indicator:checked {
                background-color: #14a085;
                border-color: #14a085;
            }
            QCheckBox::indicator:checked:hover {
                background-color: #17c4a3;
            }
        """)
        cb.stateChanged.connect(lambda _state, d=det: self._toggle_enabled(d))
        
        # Icon and label
        if det.type == "face":
            icon = "👤"
            label_text = f"Face Detection"
            confidence = det.confidence
        else:
            pii_type = det.metadata.get("pii_type")
            if pii_type:
                icon = "⚠️"
                label_text = f"PII: {pii_type.upper()}"
            else:
                icon = "📝"
                label_text = "Text"
            
            # Add text preview
            text_preview = getattr(det, "text", "")[:30]
            if text_preview:
                label_text += f"\n'{text_preview}...'" if len(getattr(det, "text", "")) > 30 else f"\n'{text_preview}'"
            
            confidence = det.confidence

        main_label = QLabel(f"{icon} {label_text}")
        main_label.setStyleSheet("""
            QLabel {
                color: #ffffff;
                font-size: 13px;
                font-weight: bold;
            }
        """)
        
        # Confidence badge
        conf_label = QLabel(f"{confidence:.0%}")
        conf_color = "#14a085" if confidence > 0.8 else "#f39c12" if confidence > 0.6 else "#e74c3c"
        conf_label.setStyleSheet(f"""
            QLabel {{
                background-color: {conf_color};
                color: white;
                padding: 2px 6px;
                border-radius: 10px;
                font-size: 10px;
                font-weight: bold;
                max-width: 40px;
            }}
        """)
        
        layout.addWidget(cb)
        layout.addWidget(main_label, stretch=1)
        layout.addWidget(conf_label)
        
        return container

    def _handle_item_changed(self, current: QListWidgetItem, _prev: QListWidgetItem) -> None:  # type: ignore[override]
        if current is None:
            if self._on_selection_changed:
                self._on_selection_changed(None)
            return
        det_id = current.data(Qt.ItemDataRole.UserRole)
        if self._on_selection_changed:
            self._on_selection_changed(det_id)

    def _toggle_enabled(self, det: Detection) -> None:
        det.enabled = not det.enabled
        if self._on_enabled_changed:
            self._on_enabled_changed(det)

