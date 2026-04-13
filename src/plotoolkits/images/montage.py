"""Backward-compatible wrappers for file-based figure montages."""

from plotoolkits.layouts import compose_svg_files


def combine_plots(
    plot_files,
    output_file,
    ncols=1,
    nrows=1,
    comb_scale=1,
    labels=None,
    padding=12.0,
):
    """Combine multiple exported SVG plots into a single figure."""

    return compose_svg_files(
        plot_files,
        output_file,
        ncols=ncols,
        nrows=nrows,
        scale=comb_scale,
        labels=labels,
        padding=padding,
    )

