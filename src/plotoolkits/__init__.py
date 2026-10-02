"""Top-level public API for plotoolkits."""

from .colors import (
    BUILTIN_PALETTES,
    FAMILY_REGISTRY,
    SCIENCE_PALETTES,
    JOURNAL_PALETTES,
    CHINA_PALETTES,
    STANDARDS_REGISTRY,
    adjust_color,
    adjust_palette,
    find_closest_color,
    get_palette,
    interpolate_colors,
    list_available_palettes,
    list_builtin_palettes,
    list_families,
    list_standards,
    get_family,
    get_standard_metadata,
    get_palette_from_family,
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
    get_plotly_template,
    plotly_context,
    set,
    use,
    use_style,
)

__version__ = "0.1.0"

__all__ = [
    # Color families and standards (new)
    "BUILTIN_PALETTES",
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
    # Colors (existing)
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
    # Layouts
    "add_panel_labels",
    "add_shared_colorbar",
    "add_shared_legend",
    "annotate_grid",
    "compose_svg_files",
    "create_figure_grid",
    # Images
    "DEFAULT_PREVIEW_MAX_PIXELS",
    "resize_raster_preview",
    # Fonts
    "apply_font_to_axis",
    "font_chain",
    "installed_font_names",
    "preferred_font",
    "register_fonts",
    "sync_plotnine_fonts",
    # Palettes
    "list_palettes",
    # Styles
    "CM",
    "MM",
    "STYLE_PRESETS",
    "available_styles",
    "context",
    "figure_size",
    "get_style",
    "get_plotly_template",
    "plotly_context",
    "set",
    "use",
    "use_style",
    # Version
    "__version__",
]
