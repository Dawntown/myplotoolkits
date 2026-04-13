"""Top-level public API for plotoolkits."""

from .colors import (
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
)
from .layouts import (
    add_panel_labels,
    add_shared_colorbar,
    add_shared_legend,
    annotate_grid,
    compose_svg_files,
    create_figure_grid,
)
from .styles import (
    CM,
    MM,
    STYLE_PRESETS,
    available_styles,
    context,
    figure_size,
    get_style,
    set,
    use,
)

__version__ = "0.1.0"

__all__ = [
    "CM",
    "MM",
    "STYLE_PRESETS",
    "__version__",
    "add_panel_labels",
    "add_shared_colorbar",
    "add_shared_legend",
    "adjust_color",
    "adjust_palette",
    "annotate_grid",
    "available_styles",
    "compose_svg_files",
    "context",
    "create_figure_grid",
    "figure_size",
    "find_closest_color",
    "get_palette",
    "get_style",
    "interpolate_colors",
    "list_available_palettes",
    "list_builtin_palettes",
    "palette_to_cmap",
    "palette_to_cycler",
    "preview_palette",
    "set",
    "use",
]
