from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np
from PIL import Image, ImageOps


def load_image(path: Path) -> Image.Image:
    """Load an image from disk using Pillow."""
    img = Image.open(path)
    img.load()
    return img


def pil_to_numpy(img: Image.Image) -> np.ndarray:
    """Convert a Pillow image to an OpenCV-compatible NumPy array (BGR)."""
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")
    arr = np.array(img)
    # Pillow gives RGB, OpenCV uses BGR
    return arr[..., ::-1].copy()


def numpy_to_pil(arr: np.ndarray) -> Image.Image:
    """Convert an OpenCV BGR NumPy array to a Pillow image."""
    if arr.ndim == 3 and arr.shape[2] == 3:
        arr = arr[..., ::-1]  # BGR -> RGB
    return Image.fromarray(arr)


def get_image_info(path: Path) -> Tuple[int, int, int, str]:
    """Return (width, height, file_size_bytes, format)."""
    img = load_image(path)
    width, height = img.size
    stat = path.stat()
    return width, height, stat.st_size, (img.format or "").upper()


