"""Style presets for publication, presentation, and poster workflows."""

from __future__ import annotations

from contextlib import contextmanager
from copy import deepcopy
from typing import Optional

import matplotlib as mpl

from plotoolkits.colors import palette_to_cycler
from plotoolkits.fonts import font_chain, sync_plotnine_fonts

CM = 1 / 2.54
MM = CM / 10

_WIDTHS_CM = {
    "single": 8.6,
    "double": 17.8,
    "journal": 17.8,
    "conference": 8.6,
    "presentation": 24.0,
    "poster": 32.0,
}

_BASE_STYLE = {
    "figure.dpi": 120,
    "savefig.dpi": 300,
    "figure.constrained_layout.use": True,
    "figure.constrained_layout.h_pad": 2 / 72,
    "figure.constrained_layout.w_pad": 2 / 72,
    "figure.constrained_layout.hspace": 0.02,
    "figure.constrained_layout.wspace": 0.02,
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.weight": "normal",
    "axes.labelweight": "normal",
    "axes.titleweight": "normal",
    "axes.unicode_minus": False,
    "lines.solid_capstyle": "round",
    "lines.linewidth": 1.0,
    "lines.markersize": 4,
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.minor.width": 0.6,
    "ytick.minor.width": 0.6,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "xtick.minor.size": 1.8,
    "ytick.minor.size": 1.8,
    "grid.alpha": 0.18,
    "grid.linewidth": 0.6,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "pdf.use14corefonts": False,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
    "svg.fonttype": "none",
    "text.usetex": False,
    "image.composite_image": False,
}

paper_style = {
    **_BASE_STYLE,
    "figure.figsize": (18 * CM, 12 * CM),
    "font.size": 8,
    "axes.titlesize": 8,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "figure.titlesize": 9,
    "lines.linewidth": 0.8,
    "lines.markersize": 3,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.minor.width": 0.5,
    "ytick.minor.width": 0.5,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.minor.size": 1.5,
    "ytick.minor.size": 1.5,
}

STYLE_PRESETS = {
    "conference": {
        **paper_style,
        "figure.figsize": (8.6 * CM, 6.0 * CM),
        "font.size": 10,
        "axes.titlesize": 10,
        "axes.labelsize": 10,
        "figure.titlesize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        "lines.linewidth": 1.1,
        "lines.markersize": 4,
        "axes.linewidth": 0.7,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "xtick.minor.width": 0.7,
        "ytick.minor.width": 0.7,
        "axes.grid": False,
        "savefig.dpi": 450,
    },
    "journal": {
        **paper_style,
        "axes.grid": False,
        "figure.figsize": (8.6 * CM, 6.0 * CM),
        "savefig.dpi": 450,
    },
    "report": {
        **paper_style,
        "axes.grid": True,
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        "figure.titlesize": 12,
        "figure.figsize": (18 * CM, 12 * CM),
    },
    "notebook": {
        **_BASE_STYLE,
        "figure.figsize": (6.2, 4.2),
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        "figure.titlesize": 12,
        "axes.grid": True,
    },
    "presentation": {
        **_BASE_STYLE,
        "figure.figsize": (10.5, 6.3),
        "font.size": 18,
        "axes.titlesize": 20,
        "axes.labelsize": 18,
        "xtick.labelsize": 16,
        "ytick.labelsize": 16,
        "legend.fontsize": 15,
        "figure.titlesize": 20,
        "lines.linewidth": 2.0,
        "lines.markersize": 7,
        "axes.linewidth": 1.2,
        "xtick.major.width": 1.1,
        "ytick.major.width": 1.1,
        "xtick.major.size": 5,
        "ytick.major.size": 5,
        "axes.grid": True,
        "savefig.dpi": 300,
    },
    "poster": {
        **_BASE_STYLE,
        "figure.figsize": (14.0, 8.5),
        "font.size": 24,
        "axes.titlesize": 28,
        "axes.labelsize": 24,
        "xtick.labelsize": 20,
        "ytick.labelsize": 20,
        "legend.fontsize": 20,
        "figure.titlesize": 30,
        "lines.linewidth": 2.8,
        "lines.markersize": 10,
        "axes.linewidth": 1.4,
        "xtick.major.width": 1.4,
        "ytick.major.width": 1.4,
        "xtick.major.size": 6,
        "ytick.major.size": 6,
        "axes.grid": True,
    },
}

_STYLE_ALIASES = {
    "paper": "journal",
}


def available_styles() -> list[str]:
    """Return available style preset names."""

    return sorted(STYLE_PRESETS)


def figure_size(
    width: str | float = "single",
    *,
    nrows: int = 1,
    ncols: int = 1,
    aspect: float = 0.7,
    panel_height: Optional[float] = None,
) -> tuple[float, float]:
    """Compute a figure size in inches from named scientific-layout presets."""

    if isinstance(width, str):
        width_cm = _WIDTHS_CM.get(width, _WIDTHS_CM["single"])
        fig_width = width_cm * CM
    else:
        fig_width = float(width)
    if panel_height is None:
        fig_height = fig_width * aspect * max(nrows, 1) / max(ncols, 1)
    else:
        fig_height = panel_height * max(nrows, 1)
    return fig_width, fig_height


def _normalize_style_name(style: str) -> str:
    name = _STYLE_ALIASES.get(style, style)
    if name not in STYLE_PRESETS:
        raise ValueError(f"unknown style preset: {style}")
    return name


def _maybe_use_seaborn(style: str):
    seaborn_style = {
        "conference": "ticks",
        "journal": "ticks",
        "report": "whitegrid",
        "notebook": "whitegrid",
        "presentation": "whitegrid",
        "poster": "whitegrid",
    }[style]
    try:
        import seaborn as sns
    except ImportError:
        return
    sns.set_theme(style=seaborn_style)


def get_style(
    style: str = "journal",
    *,
    width: Optional[str | float] = None,
    nrows: int = 1,
    ncols: int = 1,
    aspect: Optional[float] = None,
    palette: str = "okabe_ito",
    use_seaborn: bool = False,
    overrides: Optional[dict] = None,
) -> dict:
    """Build an rcParams dictionary for a named plotting style."""

    style_name = _normalize_style_name(style)
    rc = deepcopy(STYLE_PRESETS[style_name])
    if width is not None or aspect is not None:
        fig_width, fig_height = figure_size(
            width=width or ("double" if style_name == "journal" else style_name),
            nrows=nrows,
            ncols=ncols,
            aspect=aspect or 0.7,
        )
        rc["figure.figsize"] = (fig_width, fig_height)
    rc["font.family"] = ["sans-serif"]
    rc["font.sans-serif"] = font_chain()
    rc["axes.prop_cycle"] = palette_to_cycler(palette)
    if overrides:
        rc.update(overrides)
    return rc


def use(style: str = "journal", **kwargs) -> dict:
    """Apply a style preset globally."""

    use_seaborn = kwargs.pop("use_seaborn", False)
    rc = get_style(style=style, **kwargs)
    if use_seaborn:
        _maybe_use_seaborn(_normalize_style_name(style))
    mpl.rcParams.update(rc)
    sync_plotnine_fonts(rc["font.sans-serif"])
    return rc


@contextmanager
def context(style: str = "journal", **kwargs):
    """Temporarily apply a style preset within a context manager."""

    kwargs.pop("use_seaborn", None)
    rc = get_style(style=style, **kwargs)
    with mpl.rc_context(rc=rc):
        yield rc


def set(style: str = "report", **kwargs) -> dict:
    """Backward-compatible alias for :func:`use`."""

    return use(style=style, use_seaborn=True, **kwargs)


def use_style(style: str = "presentation", **kwargs) -> dict:
    """Compatibility alias for project helpers that used ``use_style``."""

    return use(style=style, **kwargs)


__all__ = [
    "CM",
    "MM",
    "STYLE_PRESETS",
    "available_styles",
    "context",
    "figure_size",
    "get_style",
    "paper_style",
    "set",
    "use",
    "use_style",
]
