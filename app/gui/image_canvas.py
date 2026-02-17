from __future__ import annotations

from typing import List, Optional

import numpy as np
from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QImage, QPainter, QPen, QPixmap
from PyQt6.QtWidgets import QLabel

from app.models.detection import Detection


class ImageCanvas(QLabel):
    """Simple image canvas that can draw detection bounding boxes."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("""
            QLabel {
                background-color: #1a1a1a;
                border: 2px dashed #404040;
                border-radius: 8px;
                color: #888888;
                font-size: 16px;
            }
        """)
        self.setText("📁 Drop an image here or use File → Open Image")
        self._pixmap: Optional[QPixmap] = None
        self._detections: List[Detection] = []
        self._selected_id: Optional[str] = None

    def set_image(self, qpixmap: QPixmap) -> None:
        self._pixmap = qpixmap
        self.setPixmap(qpixmap)
        # Remove placeholder styling when image is loaded
        self.setStyleSheet("""
            QLabel {
                background-color: #1a1a1a;
                border: 1px solid #404040;
                border-radius: 8px;
            }
        """)
        self.update()

    def set_detections(self, detections: List[Detection]) -> None:
        self._detections = detections
        self.update()

    def set_selected_detection(self, det_id: Optional[str]) -> None:
        self._selected_id = det_id
        self.update()

    def paintEvent(self, event) -> None:  # type: ignore[override]
        super().paintEvent(event)
        if self._pixmap is None or not self._detections:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Compute scale from pixmap size inside label
        pix = self._pixmap
        if pix is None:
            return
        pix_w = pix.width()
        pix_h = pix.height()
        if pix_w == 0 or pix_h == 0:
            return

        label_w = self.width()
        label_h = self.height()
        scale = min(label_w / pix_w, label_h / pix_h)
        drawn_w = pix_w * scale
        drawn_h = pix_h * scale
        offset_x = (label_w - drawn_w) / 2
        offset_y = (label_h - drawn_h) / 2

        # Draw detection boxes with modern styling
        for det in self._detections:
            x1, y1, x2, y2 = det.bbox
            rx1 = offset_x + x1 * scale
            ry1 = offset_y + y1 * scale
            rx2 = offset_x + x2 * scale
            ry2 = offset_y + y2 * scale
            rect = QRectF(rx1, ry1, rx2 - rx1, ry2 - ry1)

            # Color coding with modern palette
            if det.type == "face":
                color = QColor("#14a085") if det.enabled else QColor("#404040")
                icon = "👤"
            elif det.metadata.get("pii_type"):
                color = QColor("#e74c3c") if det.enabled else QColor("#404040")
                icon = "⚠️"
            else:
                color = QColor("#f39c12") if det.enabled else QColor("#404040")
                icon = "📝"

            # Highlight selected detection
            width = 3.0 if det.id == self._selected_id else 2.0
            if det.id == self._selected_id:
                color = QColor("#ff6b6b")

            # Draw main rectangle
            pen = QPen(color, width)
            painter.setPen(pen)
            painter.drawRect(rect)

            # Draw semi-transparent fill for disabled items
            if not det.enabled:
                fill_color = QColor(color)
                fill_color.setAlpha(30)
                painter.fillRect(rect, fill_color)

            # Draw label with icon
            if rect.width() > 40 and rect.height() > 20:
                label_text = f"{icon}"
                if det.type == "text" and hasattr(det, 'text'):
                    preview = det.text[:10] + "..." if len(det.text) > 10 else det.text
                    label_text += f" {preview}"
                elif det.type == "face":
                    label_text += " Face"
                
                # Label background
                font = QFont()
                font.setPointSize(9)
                font.setBold(True)
                painter.setFont(font)
                
                text_rect = painter.fontMetrics().boundingRect(label_text)
                label_bg = QRectF(
                    rx1, 
                    ry1 - text_rect.height() - 6,
                    text_rect.width() + 12,
                    text_rect.height() + 6
                )
                
                # Draw label background
                painter.fillRect(label_bg, color)
                
                # Draw label text
                painter.setPen(QPen(QColor("white"), 1))
                painter.drawText(
                    int(rx1 + 6), 
                    int(ry1 - 6), 
                    label_text
                )

        painter.end()

