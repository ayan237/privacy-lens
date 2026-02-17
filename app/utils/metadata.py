from __future__ import annotations

from pathlib import Path

from PIL import Image
import piexif


def remove_exif_metadata(input_path: Path, output_path: Path) -> None:
    """Strip EXIF metadata by rewriting the file without EXIF blocks."""
    with Image.open(input_path) as img:
        data = img.getdata()
        new_image = Image.new(img.mode, img.size)
        new_image.putdata(list(data))
        # Save without EXIF. For JPEG we ensure piexif strips tags.
        if output_path.suffix.lower() in {".jpg", ".jpeg"}:
            new_image.save(output_path, format="JPEG", quality=95)
            try:
                piexif.remove(str(output_path))
            except Exception:
                # Best-effort removal; ignore if piexif cannot process.
                pass
        else:
            new_image.save(output_path, format=img.format or "PNG")

