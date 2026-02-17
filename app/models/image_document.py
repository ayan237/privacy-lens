from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from .detection import Detection


@dataclass
class ImageDocument:
    id: str
    filepath: Path
    filename: str
    format: str
    width: int
    height: int
    file_size: int
    detections: List[Detection] = field(default_factory=list)
    has_metadata: bool = False
    processing_status: str = "pending"  # pending|processing|complete|error
    error_message: Optional[str] = None

