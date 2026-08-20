"""Font discovery and axis-level font helpers."""

from __future__ import annotations

import os
import warnings
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
from matplotlib import font_manager

DEFAULT_FONT_NAMES = (
    "Arial",
    "Noto Sans SC",
    "Noto Sans CJK SC",
    "Source Han Sans SC",
    "Microsoft YaHei",
    "SimHei",
    "DejaVu Sans",
    "Liberation Sans",
)


def register_fonts(paths: Iterable[str | os.PathLike[str]] | None = None) -> list[str]:
    """Register explicit font files and return the files that were loaded."""

    if isinstance(paths, (str, os.PathLike)):
        candidates = [paths]
    else:
        candidates = list(paths or ())
    env_paths = os.environ.get("PLOTOOLKITS_FONT_PATHS")
    if env_paths and paths is None:
        candidates.extend(Path(item) for item in env_paths.split(os.pathsep) if item)

    loaded: list[str] = []
    for candidate in candidates:
        path = Path(candidate)
        if path.is_file() and path.suffix.lower() in {".ttf", ".otf", ".ttc"}:
            font_manager.fontManager.addfont(str(path))
            loaded.append(str(path))
    return loaded


def installed_font_names() -> set[str]:
    """Return font family names visible to Matplotlib."""

    return {font.name for font in font_manager.fontManager.ttflist}


def font_chain(preferred: Iterable[str] = DEFAULT_FONT_NAMES) -> list[str]:
    """Resolve preferred families to an installed fallback chain."""

    available = installed_font_names()
    chain = [name for name in preferred if name in available]
    if not chain:
        warnings.warn(
            "No preferred plotting font is installed; using Matplotlib sans-serif fallback.",
            stacklevel=2,
        )
        return ["sans-serif"]
    return chain


def preferred_font(preferred: Iterable[str] = DEFAULT_FONT_NAMES) -> str:
    """Return the first installed family in the preferred chain."""

    return font_chain(preferred)[0]


def apply_font_to_axis(ax=None, family: str | None = None):
    """Apply a resolved family to axis labels, ticks, annotations, and legend."""

    ax = ax or plt.gca()
    family = family or preferred_font()
    artists = [
        ax.title,
        ax.xaxis.label,
        ax.yaxis.label,
        *ax.get_xticklabels(),
        *ax.get_yticklabels(),
        *ax.texts,
    ]
    legend = ax.get_legend()
    if legend is not None:
        artists.extend([legend.get_title(), *legend.get_texts()])
    for artist in artists:
        artist.set_fontfamily(family)
    return ax


def sync_plotnine_fonts(families: Iterable[str] | None = None) -> None:
    """Align optional plotnine defaults with the resolved Matplotlib fonts."""

    try:
        import importlib
        from plotnine import options

        theme = importlib.import_module("plotnine.themes.theme")
    except Exception:
        return

    chain = list(families or font_chain())
    cjk = next((name for name in chain if "CJK" in name or name.endswith(" SC")), None)
    base_family = cjk or chain[0]
    options.base_family = base_family
    if hasattr(theme, "DEFAULT_RCPARAMS"):
        theme.DEFAULT_RCPARAMS["font.family"] = [base_family]
        theme.DEFAULT_RCPARAMS["font.sans-serif"] = chain


__all__ = [
    "DEFAULT_FONT_NAMES",
    "apply_font_to_axis",
    "font_chain",
    "installed_font_names",
    "preferred_font",
    "register_fonts",
    "sync_plotnine_fonts",
]
