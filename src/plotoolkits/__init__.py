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
    set_mpl_cycle,
)
from .layouts import (
    add_panel_labels,
    add_shared_colorbar,
    add_shared_legend,
    annotate_grid,
    compose_svg_files,
    create_figure_grid,
)
from .images import DEFAULT_PREVIEW_MAX_PIXELS, resize_raster_preview
from .fonts import (
    apply_font_to_axis,
    font_chain,
    installed_font_names,
    preferred_font,
    register_fonts,
    sync_plotnine_fonts,
)
from .palettes import list_palettes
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
    use_style,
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
    "apply_font_to_axis",
    "annotate_grid",
    "available_styles",
    "compose_svg_files",
    "context",
    "create_figure_grid",
    "DEFAULT_PREVIEW_MAX_PIXELS",
    "figure_size",
    "font_chain",
    "find_closest_color",
    "get_palette",
    "get_style",
    "interpolate_colors",
    "installed_font_names",
    "list_available_palettes",
    "list_palettes",
    "list_builtin_palettes",
    "palette_to_cmap",
    "palette_to_cycler",
    "preview_palette",
    "preferred_font",
    "register_fonts",
    "resize_raster_preview",
    "set",
    "set_mpl_cycle",
    "use",
    "use_style",
    "sync_plotnine_fonts",
]
