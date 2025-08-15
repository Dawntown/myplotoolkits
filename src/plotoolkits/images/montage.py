import numpy as np
from svgutils.compose import Figure, SVG

def combine_plots(plot_files, output_file, ncols=1, nrows=1, comb_scale=1):
    """
    Combine multiple plots into a single figure.
    """
    figures = [SVG(plot_file) for plot_file in plot_files]
    grid = np.zeros((nrows, ncols, 2))
    for i, figure in enumerate(figures):
        row = i // ncols
        col = i % ncols
        grid[row, col] = np.array([figure.width, figure.height]) * comb_scale
    width_grid = grid[:, :, 0].max(axis=0)
    height_grid = grid[:, :, 1].max(axis=1)
    combined_figure = Figure(width_grid.sum(), height_grid.sum(), *figures).tile(ncols, nrows)
    combined_figure.save(output_file)
    return combined_figure

