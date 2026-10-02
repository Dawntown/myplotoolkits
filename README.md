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
- journal, conference, report, presentation, poster, and notebook style presets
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

with ptk.context("journal"):
    x = np.linspace(0, 2 * np.pi, 300)
    fig, axes = ptk.create_figure_grid(nrows=1, ncols=2, width="double")
    axes = np.asarray(axes).ravel()

    axes[0].plot(x, np.sin(x), label="sin(x)")
    axes[0].plot(x, np.cos(x), label="cos(x)")
    axes[0].legend()

    image = axes[1].imshow(
        np.outer(np.sin(x[:60]), np.cos(x[:60])),
        cmap="RdBu_r",
        aspect="auto",
    )

    ptk.add_panel_labels(axes, labels=["A", "B"])
    ptk.add_shared_colorbar(fig, image, axes[1], label="Intensity")
    plt.show()
```

## Conference paper figures

`conference` is a toolkit preset for paper figures, separate from the `presentation`
slide preset. It uses 10 pt labels/titles, 9 pt ticks/legends, 1.1 pt data lines,
and no grid. It inherits the toolkit font configuration and accepts the project's
chosen palette; it is not a universal venue specification.

```python
# width is in inches; obtain it from the target paper template.
with ptk.context("conference", width=5.5, aspect=0.45):
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [0.2, 0.6, 0.9], marker="o")
    ax.set(xlabel="Iteration", ylabel="Score")
    fig.savefig("conference.pdf", bbox_inches=None)
```

The values above are illustrative. Render at the intended physical width and
height; resizing in LaTeX also resizes text and strokes. Use `bbox_inches=None`
when the canvas must keep its exact dimensions. Prefer vector PDF for data plots;
the 450 dpi export setting applies to raster output/layers. Panel counts belong
to the project layout brief, not the style preset. For R, use
`use_plotoolkits_style("conference", showtext = FALSE)` with `cairo_pdf` when
embedded, searchable font text is required; set `ggsave` dimensions explicitly.

## References

- [ICML 2026 author instructions](https://icml.cc/Conferences/2026/AuthorInstructions)
- [CVPR 2026 author guidelines](https://cvpr.thecvf.com/Conferences/2026/AuthorGuidelines)
- [ACL formatting guidance](https://acl-org.github.io/ACLPUB/formatting.html)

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
- `get_plotly_template(...)` and `plotly_context(...)` for Plotly
- `register_fonts(...)` and `apply_font_to_axis(...)`

When Plotly is installed, `context(...)`, `use(...)`, and `use_style(...)` also
apply the matching Plotly template. Use `plotly_overrides` for Plotly layout
properties; `overrides` remains for Matplotlib rcParams.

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
