"""Data models for detections, documents, and settings."""

from .detection import Detection, FaceDetection, TextDetection, ManualDetection
from .image_document import ImageDocument
from .settings import AppSettings

__all__ = [
    "Detection",
    "FaceDetection",
    "TextDetection",
    "ManualDetection",
    "ImageDocument",
    "AppSettings",
]

