from __future__ import annotations

from dataclasses import dataclass
from typing import List

import numpy as np

from app.core.face_detector import FaceDetector
from app.core.ocr_engine import OCREngine
from app.core.pii_detector import PIIDetector
from app.models.detection import Detection


@dataclass
class DetectionResult:
    faces: List[Detection]
    texts: List[Detection]


class DetectionEngine:
    """High-level coordinator for running all detections on an image."""

    def __init__(self) -> None:
        self.face_detector = FaceDetector()
        self.ocr_engine = OCREngine()
        self.pii_detector = PIIDetector()

    def run_all(self, image_bgr: np.ndarray) -> DetectionResult:
        faces = self.face_detector.detect_faces(image_bgr)
        texts = self.ocr_engine.extract_text(image_bgr)
        # Annotate text detections with PII metadata
        self.pii_detector.annotate_detections(texts)
        return DetectionResult(faces=faces, texts=texts)

