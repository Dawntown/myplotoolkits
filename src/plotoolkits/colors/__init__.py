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
from .families import (
    FAMILY_REGISTRY,
    SCIENCE_PALETTES,
    JOURNAL_PALETTES,
    CHINA_PALETTES,
    STANDARDS_REGISTRY,
    list_families,
    list_standards,
    get_family,
    get_standard_metadata,
    get_palette_from_family,
    all_palettes_flat,
)

__all__ = [
    # Existing API (backward compat)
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
    # New family API
    "FAMILY_REGISTRY",
    "SCIENCE_PALETTES",
    "JOURNAL_PALETTES",
    "CHINA_PALETTES",
    "STANDARDS_REGISTRY",
    "list_families",
    "list_standards",
    "get_family",
    "get_standard_metadata",
    "get_palette_from_family",
    "all_palettes_flat",
]
