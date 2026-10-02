"""Public color and palette helpers."""

from __future__ import annotations

from colorsys import hls_to_rgb, rgb_to_hls
from typing import Iterable, Optional, Sequence, Union

import pandas as pd
from cycler import cycler
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb

from plotoolkits.palettes.datasets import list_palettes
from plotoolkits.palettes.palette import ctc_palette, find_closest_color

from .builtin import BUILTIN_PALETTES

PaletteInput = Union[str, int, Sequence[str]]


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def _normalize_colors(colors: Iterable[str], keep_alpha: bool = False) -> list[str]:
    return [to_hex(color, keep_alpha=keep_alpha).upper() for color in colors]


def _lookup_builtin_name(name: str) -> Optional[str]:
    target = name.strip().lower()
    for key, record in BUILTIN_PALETTES.items():
        if key.lower() == target or record["display_name"].lower() == target:
            return key
    return None


def _palette_from_builtin(name: str, n: Optional[int] = None, reverse: bool = False) -> list[str]:
    record = BUILTIN_PALETTES[name]
    colors = list(record["hex"])
    palette_type = record["type"]
    if n is None or n == len(colors):
        result = colors
    elif n <= len(colors):
        result = colors[:n]
    elif palette_type == "qualitative":
        repeats = (n + len(colors) - 1) // len(colors)
        result = (colors * repeats)[:n]
    else:
        result = interpolate_colors(colors, n=n)
    if reverse:
        result = list(reversed(result))
    return _normalize_colors(result)


def list_builtin_palettes() -> pd.DataFrame:
    """Return metadata for curated built-in palettes."""

    rows = []
    for name, record in BUILTIN_PALETTES.items():
        rows.append(
            {
                "source": "builtin",
                "name": name,
                "display_name": record["display_name"],
                "type": record["type"],
                "color_count": len(record["hex"]),
                "description": record.get("description", ""),
            }
        )
    return pd.DataFrame(rows)


def list_available_palettes(include_ctc: bool = True, include_builtin: bool = True) -> pd.DataFrame:
    """List all palettes that can be resolved by :func:`get_palette`."""

    frames: list[pd.DataFrame] = []
    if include_builtin:
        frames.append(list_builtin_palettes())
    if include_ctc:
        ctc_df = list_palettes().copy()
        ctc_df["source"] = "ctc"
        ctc_df["name"] = ctc_df.index
        ctc_df["display_name"] = ctc_df.get("palette_name", ctc_df["name"])
        frames.append(
            ctc_df[
                [
                    "source",
                    "name",
                    "display_name",
                    "palette_name_e",
                    "type",
                    "color_count",
                    "description_cn",
                    "description_en",
                ]
            ]
        )
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True, sort=False)


def get_palette(
    palette: PaletteInput,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
) -> list[str]:
    """Resolve a palette from a built-in name, CTC palette name, or color list."""

    if isinstance(palette, (list, tuple)):
        colors = _normalize_colors(palette)
        if n is None or n == len(colors):
            result = colors
        else:
            result = interpolate_colors(colors, n=n) if n > len(colors) else colors[:n]
        return list(reversed(result)) if reverse else result

    if source not in {"auto", "builtin", "ctc"}:
        raise ValueError("source must be one of: auto, builtin, ctc")

    if source in {"auto", "builtin"} and isinstance(palette, str):
        builtin_name = _lookup_builtin_name(palette)
        if builtin_name is not None:
            return _palette_from_builtin(builtin_name, n=n, reverse=reverse)

    if source == "builtin":
        raise ValueError(f"unknown builtin palette: {palette}")

    direction = -1 if reverse else 1
    return _normalize_colors(ctc_palette(type="built_in", palette_name=palette, n=n, direction=direction))


def interpolate_colors(colors: Sequence[str], n: int) -> list[str]:
    """Linearly interpolate a list of colors to ``n`` samples."""

    if n <= 0:
        raise ValueError("n must be positive")
    if len(colors) == 0:
        raise ValueError("colors must not be empty")
    if len(colors) == 1:
        return [to_hex(colors[0]).upper()] * n
    cmap = LinearSegmentedColormap.from_list("plotoolkits_interp", list(colors), N=max(n, 256))
    return [to_hex(cmap(idx / max(n - 1, 1))).upper() for idx in range(n)]


def adjust_color(
    color: str,
    lightness: float = 0.0,
    saturation: float = 0.0,
    alpha: Optional[float] = None,
) -> str:
    """Adjust color lightness and saturation in HLS space."""

    red, green, blue = to_rgb(color)
    hue, lum, sat = rgb_to_hls(red, green, blue)
    lum = _clamp(lum + lightness)
    sat = _clamp(sat + saturation)
    adjusted = hls_to_rgb(hue, lum, sat)
    if alpha is None:
        return to_hex(adjusted).upper()
    return to_hex((*adjusted, _clamp(alpha))).upper()


def adjust_palette(
    palette: PaletteInput,
    lightness: float = 0.0,
    saturation: float = 0.0,
    alpha: Optional[float] = None,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
) -> list[str]:
    """Resolve and adjust an entire palette."""

    colors = get_palette(palette, n=n, reverse=reverse, source=source)
    return [adjust_color(color, lightness=lightness, saturation=saturation, alpha=alpha) for color in colors]


def palette_to_cmap(
    palette: PaletteInput,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
    name: str = "plotoolkits",
) -> LinearSegmentedColormap:
    """Create a Matplotlib colormap from a palette."""

    colors = get_palette(palette, n=n, reverse=reverse, source=source)
    return LinearSegmentedColormap.from_list(name, colors)


def palette_to_cycler(
    palette: PaletteInput,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
):
    """Create a Matplotlib property cycler from a palette."""

    return cycler(color=get_palette(palette, n=n, reverse=reverse, source=source))


def set_mpl_cycle(
    palette: PaletteInput,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
) -> None:
    """Set Matplotlib's default color cycle from a resolved palette."""

    plt.rcParams["axes.prop_cycle"] = palette_to_cycler(
        palette, n=n, reverse=reverse, source=source
    )


def preview_palette(
    palette: PaletteInput,
    n: Optional[int] = None,
    reverse: bool = False,
    source: str = "auto",
    title: Optional[str] = None,
    ax=None,
):
    """Preview a palette as color swatches."""

    colors = get_palette(palette, n=n, reverse=reverse, source=source)
    if ax is None:
        _, ax = plt.subplots(figsize=(max(4, 0.45 * len(colors)), 1.2))
    for idx, color in enumerate(colors):
        ax.barh(0, width=1, left=idx, color=color, edgecolor="none")
    ax.set_xlim(0, len(colors))
    ax.set_yticks([])
    ax.set_xticks(range(len(colors)))
    ax.set_xticklabels([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    if title:
        ax.set_title(title)
    return ax
