from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import Dict, List, Literal, Optional, Tuple

BBox = Tuple[int, int, int, int]


@dataclass
class Detection:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    type: Literal["face", "text", "manual"] = "text"
    bbox: BBox = (0, 0, 0, 0)
    confidence: float = 1.0
    enabled: bool = True
    redaction_style: Literal["blur", "blackout", "pixelate", "none"] = "blur"
    metadata: Dict[str, object] = field(default_factory=dict)


@dataclass
class FaceDetection(Detection):
    type: Literal["face"] = "face"

    def __post_init__(self) -> None:
        self.metadata.setdefault("landmarks", [])
        self.metadata.setdefault("face_size", 0)
        self.metadata.setdefault("blur_sigma", 31)


@dataclass
class TextDetection(Detection):
    type: Literal["text"] = "text"
    text: str = ""
    language: str = "en"

    def __post_init__(self) -> None:
        self.metadata.setdefault("ocr_confidence", self.confidence)
        self.metadata.setdefault("pii_type", None)
        self.metadata.setdefault("masked_preview", "")


@dataclass
class ManualDetection(Detection):
    type: Literal["manual"] = "manual"
    shape: Literal["rectangle", "ellipse", "polygon"] = "rectangle"

    def __post_init__(self) -> None:
        self.metadata.setdefault("user_note", "")
        self.metadata.setdefault("created_at", None)


Detections = List[Detection]

