from __future__ import annotations

from typing import List, Tuple

import cv2
import numpy as np

from app.models.detection import FaceDetection

BBox = Tuple[int, int, int, int]


class FaceDetector:
    """Face detection based on OpenCV's Haar cascades (no torch dependency)."""

    def __init__(self, scale_factor: float = 1.05, min_neighbors: int = 3) -> None:
        self.scale_factor = scale_factor
        self.min_neighbors = min_neighbors
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.cascade = cv2.CascadeClassifier(cascade_path)

    def detect_faces(self, image_bgr: np.ndarray) -> List[FaceDetection]:
        """Detect faces in a BGR OpenCV image and return FaceDetection objects."""
        gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
        faces = self.cascade.detectMultiScale(
            gray,
            scaleFactor=self.scale_factor,
            minNeighbors=self.min_neighbors,
            flags=cv2.CASCADE_SCALE_IMAGE,
            minSize=(15, 15),
        )

        detections: List[FaceDetection] = []
        for (x, y, w, h) in faces:
            x1, y1, x2, y2 = int(x), int(y), int(x + w), int(y + h)
            bbox: BBox = (x1, y1, x2, y2)
            face_size = w * h
            detections.append(
                FaceDetection(
                    bbox=bbox,
                    confidence=1.0,
                    metadata={"face_size": face_size, "blur_sigma": 31, "landmarks": []},
                )
            )
        return detections

