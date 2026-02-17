from __future__ import annotations

from typing import List, Tuple

import cv2
import numpy as np

from app.models.detection import Detection

BBox = Tuple[int, int, int, int]


class Redactor:
    """Apply blur/blackout/pixelation redactions to images."""

    def __init__(self) -> None:
        pass

    def apply_all(self, image_bgr: np.ndarray, detections: List[Detection]) -> np.ndarray:
        """Return a redacted copy of the image according to enabled detections."""
        redacted = image_bgr.copy()
        for det in detections:
            if not det.enabled:
                continue
            x1, y1, x2, y2 = self._clamp_bbox(det.bbox, redacted.shape)
            if x2 <= x1 or y2 <= y1:
                continue

            if det.redaction_style == "blackout":
                self._apply_blackout(redacted, (x1, y1, x2, y2))
            elif det.redaction_style == "pixelate":
                self._apply_pixelation(redacted, (x1, y1, x2, y2))
            elif det.redaction_style == "blur":
                sigma = int(det.metadata.get("blur_sigma", 31))
                self._apply_blur(redacted, (x1, y1, x2, y2), sigma=sigma)
        return redacted

    @staticmethod
    def _clamp_bbox(bbox: BBox, shape: tuple[int, int, int]) -> BBox:
        h, w = shape[:2]
        x1, y1, x2, y2 = bbox
        x1 = max(0, min(w, x1))
        x2 = max(0, min(w, x2))
        y1 = max(0, min(h, y1))
        y2 = max(0, min(h, y2))
        return x1, y1, x2, y2

    @staticmethod
    def _apply_blackout(image: np.ndarray, bbox: BBox, color=(0, 0, 0)) -> None:
        x1, y1, x2, y2 = bbox
        image[y1:y2, x1:x2] = color

    @staticmethod
    def _apply_blur(image: np.ndarray, bbox: BBox, sigma: int = 31) -> None:
        x1, y1, x2, y2 = bbox
        region = image[y1:y2, x1:x2]
        ksize = max(3, sigma // 2 * 2 + 1)
        blurred = cv2.GaussianBlur(region, (ksize, ksize), sigmaX=sigma)
        image[y1:y2, x1:x2] = blurred

    @staticmethod
    def _apply_pixelation(image: np.ndarray, bbox: BBox, block_size: int = 10) -> None:
        x1, y1, x2, y2 = bbox
        region = image[y1:y2, x1:x2]
        h, w = region.shape[:2]
        if h == 0 or w == 0:
            return
        temp = cv2.resize(
            region,
            (max(1, w // block_size), max(1, h // block_size)),
            interpolation=cv2.INTER_LINEAR,
        )
        pixelated = cv2.resize(temp, (w, h), interpolation=cv2.INTER_NEAREST)
        image[y1:y2, x1:x2] = pixelated

