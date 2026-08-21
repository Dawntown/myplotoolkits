"""Raster helpers for compact notebook previews."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


RASTER_EXTENSIONS = {"image/png": "png", "image/jpeg": "jpg"}
DEFAULT_PREVIEW_MAX_PIXELS = 1600


def _identify(path: Path) -> tuple[int, int]:
    result = subprocess.run(
        ["identify", "-format", "%w %h", str(path)],
        check=True,
        capture_output=True,
        text=True,
    )
    width, height = result.stdout.strip().split()
    return int(width), int(height)


def resize_raster_preview(
    image_bytes: bytes,
    mime: str,
    *,
    max_pixels: int = DEFAULT_PREVIEW_MAX_PIXELS,
    jpeg_quality: int = 85,
) -> tuple[bytes, tuple[int, int], tuple[int, int]]:
    """Return compact raster bytes, original size, and preview size.

    ImageMagick is intentionally used as the optional raster backend so the
    core plotting package does not require Pillow. The caller keeps the
    original bytes separately for retained high-resolution figures.
    """

    if mime not in RASTER_EXTENSIONS:
        raise ValueError(f"unsupported raster MIME type: {mime}")
    extension = RASTER_EXTENSIONS[mime]
    with tempfile.TemporaryDirectory(prefix="plotoolkits-preview-") as temp_dir:
        source = Path(temp_dir) / f"source.{extension}"
        target = Path(temp_dir) / f"preview.{extension}"
        source.write_bytes(image_bytes)
        original_size = _identify(source)
        options = [
            "-quality",
            str(jpeg_quality),
        ] if mime == "image/jpeg" else ["-define", "png:compression-level=9"]
        subprocess.run(
            [
                "convert",
                str(source),
                "-auto-orient",
                "-resize",
                f"{max_pixels}x{max_pixels}>",
                "-strip",
                *options,
                str(target),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        return target.read_bytes(), original_size, _identify(target)
