from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class AppSettings:
    default_redaction_style: str = "blur"
    face_detection_confidence: float = 0.9
    ocr_languages: List[str] = field(default_factory=lambda: ["en"])
    pii_types_enabled: List[str] = field(
        default_factory=lambda: ["ssn", "credit_card", "email", "phone", "ip"]
    )
    auto_remove_metadata: bool = True
    export_format: str = "PNG"
    export_quality: int = 95
    ui_theme: str = "light"

