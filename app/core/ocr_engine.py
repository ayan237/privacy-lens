from __future__ import annotations

from typing import List

import numpy as np
import pytesseract
from pytesseract import Output

# Configure tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

from app.models.detection import TextDetection


class OCREngine:
    """OCR wrapper using Tesseract via pytesseract (no torch dependency)."""

    def __init__(self, languages: List[str] | None = None) -> None:
        # pytesseract uses Tesseract's language codes, e.g. "eng"
        self.languages = languages or ["eng"]

    def extract_text(self, image_bgr: np.ndarray, min_confidence: float = 60.0) -> List[TextDetection]:
        """Run OCR and return TextDetection objects (with bounding boxes)."""
        # Convert BGR to RGB for Tesseract
        rgb = image_bgr[..., ::-1]
        lang = "+".join(self.languages)
        data = pytesseract.image_to_data(rgb, lang=lang, output_type=Output.DICT)

        detections: List[TextDetection] = []
        n_boxes = len(data["text"])
        for i in range(n_boxes):
            text = data["text"][i].strip()
            conf = float(data["conf"][i]) if data["conf"][i] != "-1" else 0.0
            if not text or conf < min_confidence:
                continue
            x, y, w, h = data["left"][i], data["top"][i], data["width"][i], data["height"][i]
            x1, y1, x2, y2 = int(x), int(y), int(x + w), int(y + h)
            det = TextDetection(
                bbox=(x1, y1, x2, y2),
                text=text,
                confidence=conf / 100.0,
                language=self.languages[0],
            )
            detections.append(det)
        return detections

