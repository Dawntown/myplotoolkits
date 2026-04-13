"""Palette dataset access and backward-compatible helpers."""

from .datasets import get_palette_dict, list_colors, list_palettes
from .palette import ctc_palette, find_closest_color, mpl_cmap, sns_palette

__all__ = [
    "ctc_palette",
    "find_closest_color",
    "get_palette_dict",
    "list_colors",
    "list_palettes",
    "mpl_cmap",
    "sns_palette",
]
