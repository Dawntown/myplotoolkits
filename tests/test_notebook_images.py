from __future__ import annotations

import subprocess

from plotoolkits.images import resize_raster_preview


def test_resize_raster_preview_reduces_dimensions() -> None:
    source = "/tmp/plotoolkits-notebook-source.png"
    subprocess.run(["convert", "-size", "2400x1200", "xc:steelblue", source], check=True)
    original = open(source, "rb").read()

    preview, original_size, preview_size = resize_raster_preview(original, "image/png")

    assert original_size == (2400, 1200)
    assert preview_size == (1600, 800)
    assert preview.startswith(b"\x89PNG\r\n\x1a\n")
    assert len(preview) < len(original)
