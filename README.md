# plotoolkits

`plotoolkits` is a Python toolkit for scientific visualization built around `matplotlib` and compatible with common `seaborn` workflows.

It is also a cross-project exchange medium for reusable plotting contracts.
Generic requirements discovered in one project should be generalized here so
other projects can reuse the same API, palette catalog, export policy, and
Agent guidance. Project-specific analysis code and fixed output paths remain
in the owning project.

Version 1 focuses on:

- curated color palettes for scientific plots
- palette interpolation and color adjustment
- multi-panel figure layout helpers
- journal, presentation, poster, and notebook style presets
- SVG montage composition for final figure assembly

## Installation

### Package only

```bash
pip install plotoolkits
```

### Local development

```bash
git clone https://github.com/Dawntown/myplotoolkits.git
cd myplotoolkits
pip install -e ".[viz,test,docs]"
```

### Conda or micromamba environment

```bash
micromamba create -n pl -f environment.yml
micromamba activate pl
pip install -e ".[viz,test,docs]"
```

## Quick start

```python
import numpy as np
import matplotlib.pyplot as plt
import plotoolkits as ptk

with ptk.context("journal", palette="okabe_ito"):
    x = np.linspace(0, 2 * np.pi, 300)
    fig, axes = ptk.create_figure_grid(nrows=1, ncols=2, width="double")
    axes = np.asarray(axes).ravel()

    axes[0].plot(x, np.sin(x), label="sin(x)")
    axes[0].plot(x, np.cos(x), label="cos(x)")
    axes[0].legend()

    image = axes[1].imshow(
        np.outer(np.sin(x[:60]), np.cos(x[:60])),
        cmap=ptk.palette_to_cmap("blue_orange"),
        aspect="auto",
    )

    ptk.add_panel_labels(axes, labels=["A", "B"])
    ptk.add_shared_colorbar(fig, image, axes[1], label="Intensity")
    plt.show()
```

## Main API

### Colors

- `get_palette(...)`
- `list_available_palettes(...)`
- `adjust_color(...)`
- `adjust_palette(...)`
- `interpolate_colors(...)`
- `palette_to_cmap(...)`
- `palette_to_cycler(...)`
- `preview_palette(...)`

### Layouts

- `create_figure_grid(...)`
- `add_panel_labels(...)`
- `annotate_grid(...)`
- `add_shared_legend(...)`
- `add_shared_colorbar(...)`
- `compose_svg_files(...)`

### Styles

- `available_styles()`
- `get_style(...)`
- `use(...)`
- `context(...)`
- `set(...)` for backward compatibility
- `register_fonts(...)` and `apply_font_to_axis(...)`

Notebook preview and retained figure policy:

- `figure.dpi` defaults to `120` for compact inline previews.
- `savefig.dpi` is higher, normally `300` or `450`, for retained figures.
- Save report-ready figures explicitly under the current task's relative
  `figures/` directory.
- Prefer PDF/SVG for line art and editable text, and high-resolution PNG for
  dense raster plots.

The optional R/ggplot2/Quarto companion is `r/plotoolkits_style.R`.

## Examples

The repository ships runnable scripts in `examples/`:

- `examples/palettes_demo.py`
- `examples/styles_demo.py`
- `examples/layouts_demo.py`
- `examples/best_practices_demo.py`

## Documentation

Quarto source files live in `docs/`.

- `docs/index.qmd`: homepage-ready overview
- `docs/api.qmd`: API guide
- `docs/best-practices.qmd`: visualization recommendations
- `docs/manual.qmd`: detailed manual that can be rendered to PDF

Render the site locally with:

```bash
quarto render docs
```

Render the PDF manual with:

```bash
quarto render docs/manual.qmd --to pdf
```
