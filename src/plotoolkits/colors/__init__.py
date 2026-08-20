"""Color and palette utilities."""

from .api import (
    adjust_color,
    adjust_palette,
    find_closest_color,
    get_palette,
    interpolate_colors,
    list_available_palettes,
    list_builtin_palettes,
    palette_to_cmap,
    palette_to_cycler,
    preview_palette,
    set_mpl_cycle,
)
from .builtin import BUILTIN_PALETTES

__all__ = [
    "BUILTIN_PALETTES",
    "adjust_color",
    "adjust_palette",
    "find_closest_color",
    "get_palette",
    "interpolate_colors",
    "list_available_palettes",
    "list_builtin_palettes",
    "palette_to_cmap",
    "palette_to_cycler",
    "preview_palette",
    "set_mpl_cycle",
]
