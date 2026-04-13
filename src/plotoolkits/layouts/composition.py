"""Figure layout and composition helpers."""

from __future__ import annotations

import math
import re
from string import ascii_uppercase
from typing import Iterable, Optional, Sequence

import matplotlib.pyplot as plt
import numpy as np

from plotoolkits.styles import figure_size


def _flatten_axes(axes) -> list:
    if isinstance(axes, np.ndarray):
        return [ax for ax in axes.ravel() if ax is not None]
    if isinstance(axes, (list, tuple)):
        flat = []
        for item in axes:
            flat.extend(_flatten_axes(item))
        return flat
    return [axes]


def create_figure_grid(
    nrows: int = 1,
    ncols: int = 1,
    *,
    width: str | float = "single",
    aspect: float = 0.7,
    sharex: bool = False,
    sharey: bool = False,
    squeeze: bool = False,
    constrained_layout: bool = True,
    width_ratios: Optional[Sequence[float]] = None,
    height_ratios: Optional[Sequence[float]] = None,
    subplot_kw: Optional[dict] = None,
):
    """Create a figure/axes grid sized for scientific layouts."""

    fig_width, fig_height = figure_size(width=width, nrows=nrows, ncols=ncols, aspect=aspect)
    gridspec_kw = {}
    if width_ratios is not None:
        gridspec_kw["width_ratios"] = width_ratios
    if height_ratios is not None:
        gridspec_kw["height_ratios"] = height_ratios
    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(fig_width, fig_height),
        sharex=sharex,
        sharey=sharey,
        squeeze=squeeze,
        constrained_layout=constrained_layout,
        gridspec_kw=gridspec_kw or None,
        subplot_kw=subplot_kw,
    )
    return fig, axes


def add_panel_labels(
    axes,
    labels: Optional[Sequence[str]] = None,
    *,
    x: float = -0.08,
    y: float = 1.02,
    fontsize: Optional[float] = None,
    fontweight: str = "bold",
    ha: str = "left",
    va: str = "bottom",
):
    """Annotate axes with panel labels such as A, B, C."""

    axes_list = _flatten_axes(axes)
    if labels is None:
        labels = ascii_uppercase[: len(axes_list)]
    for ax, label in zip(axes_list, labels):
        ax.text(
            x,
            y,
            label,
            transform=ax.transAxes,
            fontsize=fontsize,
            fontweight=fontweight,
            ha=ha,
            va=va,
        )
    return axes


def add_shared_legend(
    fig,
    axes,
    *,
    loc: str = "upper center",
    bbox_to_anchor: Optional[tuple[float, float]] = None,
    ncol: Optional[int] = None,
    frameon: bool = False,
    **kwargs,
):
    """Collect handles across axes and add a single shared legend."""

    handles = []
    labels = []
    seen = set()
    for ax in _flatten_axes(axes):
        axis_handles, axis_labels = ax.get_legend_handles_labels()
        for handle, label in zip(axis_handles, axis_labels):
            if not label or label.startswith("_") or label in seen:
                continue
            seen.add(label)
            handles.append(handle)
            labels.append(label)
    if not handles:
        return None
    if ncol is None:
        ncol = min(len(labels), 4)
    return fig.legend(
        handles,
        labels,
        loc=loc,
        bbox_to_anchor=bbox_to_anchor,
        ncol=ncol,
        frameon=frameon,
        **kwargs,
    )


def add_shared_colorbar(
    fig,
    mappable,
    axes,
    *,
    location: str = "right",
    fraction: float = 0.05,
    pad: float = 0.02,
    label: Optional[str] = None,
    **kwargs,
):
    """Add a shared colorbar spanning a collection of axes."""

    cbar = fig.colorbar(
        mappable,
        ax=_flatten_axes(axes),
        location=location,
        fraction=fraction,
        pad=pad,
        **kwargs,
    )
    if label:
        cbar.set_label(label)
    return cbar


def annotate_grid(
    axes,
    *,
    row_labels: Optional[Sequence[str]] = None,
    col_labels: Optional[Sequence[str]] = None,
    row_pad: float = 0.02,
    col_pad: float = 0.02,
    fontsize: Optional[float] = None,
    fontweight: str = "bold",
):
    """Add row and column annotations to a 2D axes grid."""

    array = np.asarray(axes, dtype=object)
    if array.ndim != 2:
        raise ValueError("annotate_grid expects a 2D axes array")
    if col_labels is not None:
        for ax, label in zip(array[0], col_labels):
            ax.set_title(label, pad=12 + col_pad * 72, fontsize=fontsize, fontweight=fontweight)
    if row_labels is not None:
        for ax, label in zip(array[:, 0], row_labels):
            ax.text(
                -0.18 - row_pad,
                0.5,
                label,
                transform=ax.transAxes,
                fontsize=fontsize,
                fontweight=fontweight,
                ha="center",
                va="center",
                rotation=90,
            )
    return axes


def _import_svgutils():
    try:
        from svgutils.compose import Figure, SVG, Text
    except ImportError as exc:
        raise ImportError("compose_svg_files requires svgutils. Install plotoolkits[viz].") from exc
    return Figure, SVG, Text


def _svg_dimension(value) -> float:
    match = re.search(r"[-+]?\d*\.?\d+", str(value))
    if match is None:
        raise ValueError(f"unable to parse SVG dimension: {value}")
    return float(match.group())


def compose_svg_files(
    plot_files: Sequence[str],
    output_file: str,
    *,
    ncols: Optional[int] = None,
    nrows: Optional[int] = None,
    scale: float = 1.0,
    padding: float = 12.0,
    labels: Optional[Sequence[str]] = None,
    label_size: float = 16.0,
    label_offset: tuple[float, float] = (8.0, 18.0),
):
    """Compose exported SVG figures into a single annotated panel."""

    if not plot_files:
        raise ValueError("plot_files must not be empty")
    Figure, SVG, Text = _import_svgutils()
    if ncols is None and nrows is None:
        ncols = math.ceil(math.sqrt(len(plot_files)))
        nrows = math.ceil(len(plot_files) / ncols)
    elif ncols is None:
        ncols = math.ceil(len(plot_files) / nrows)
    elif nrows is None:
        nrows = math.ceil(len(plot_files) / ncols)

    svgs = [SVG(path) for path in plot_files]
    widths = [_svg_dimension(svg.width) * scale for svg in svgs]
    heights = [_svg_dimension(svg.height) * scale for svg in svgs]

    grid = np.empty((nrows, ncols), dtype=object)
    grid[:] = None
    for idx, svg in enumerate(svgs):
        row = idx // ncols
        col = idx % ncols
        grid[row, col] = svg

    col_widths = np.zeros(ncols)
    row_heights = np.zeros(nrows)
    for idx, width in enumerate(widths):
        row = idx // ncols
        col = idx % ncols
        col_widths[col] = max(col_widths[col], width)
        row_heights[row] = max(row_heights[row], heights[idx])

    x_offsets = np.concatenate(([0.0], np.cumsum(col_widths[:-1] + padding)))
    y_offsets = np.concatenate(([0.0], np.cumsum(row_heights[:-1] + padding)))
    elements = []
    panel_labels = labels or list(ascii_uppercase[: len(plot_files)])
    for idx, svg in enumerate(svgs):
        row = idx // ncols
        col = idx % ncols
        x = x_offsets[col]
        y = y_offsets[row]
        elements.append(svg.move(x, y).scale(scale))
        if idx < len(panel_labels):
            elements.append(
                Text(
                    panel_labels[idx],
                    x + label_offset[0],
                    y + label_offset[1],
                    size=label_size,
                    weight="bold",
                )
            )

    total_width = float(col_widths.sum() + padding * max(ncols - 1, 0))
    total_height = float(row_heights.sum() + padding * max(nrows - 1, 0))
    figure = Figure(f"{total_width}pt", f"{total_height}pt", *elements)
    figure.save(output_file)
    return figure
