# plotoolkits AI Quick Reference

This file is intended for LLM or agent use in other Python projects.

## Install

```bash
pip install plotoolkits
```

Full feature set:

```bash
pip install "plotoolkits[viz]"
```

This package is a cross-project plotting standards medium. Reusable plotting
requirements discovered in one project should be generalized here so other
projects can reuse the same API, palette catalog, export policy, and Agent
guidance.

## Import

```python
import plotoolkits as ptk
```

## Recommended presets

```yaml
styles:
  journal:
    use_for: "paper figures, manuscripts, compact multi-panel plots"
    default_size_in: [3.39, 2.36]
    font_size_pt: 8
    grid: false
  conference:
    use_for: "conference paper figures; use actual venue width in inches"
    font_size_pt: 10
    tick_and_legend_size_pt: 9
    grid: false
  report:
    use_for: "internal reports, notebooks exported to PDF"
    default_size_in: [7.09, 4.72]
    font_size_pt: 10
    grid: true
  presentation:
    use_for: "slides and talks"
    default_size_in: [10.5, 6.3]
    font_size_pt: 18
    grid: true
  poster:
    use_for: "large-format poster panels"
    default_size_in: [14.0, 8.5]
    font_size_pt: 24
    grid: true
  notebook:
    use_for: "interactive exploration"
    default_size_in: [6.2, 4.2]
    font_size_pt: 10
    grid: true
```

## Common calls

### 1. Use a style locally

```python
with ptk.context("journal", palette="okabe_ito"):
    ...
```

### 2. Apply a style globally

```python
ptk.use("presentation", palette="tableau10")
```

For Chinese labels, register available font files when needed and apply the
resolved family to an axis:

```python
ptk.register_fonts(["path/to/NotoSansSC-Regular.ttf"])
ptk.apply_font_to_axis(ax)
```

### 3. Get a palette

```python
colors = ptk.get_palette("okabe_ito", n=6)
colors = ptk.get_palette("seq08", source="ctc", n=7)
colors = ptk.get_palette(["#003f5c", "#bc5090", "#ffa600"], n=5)
```

### 4. Adjust a palette

```python
lighter = ptk.adjust_palette("okabe_ito", n=6, lightness=0.06)
muted = ptk.adjust_palette("okabe_ito", n=6, saturation=-0.10)
```

### 5. Build a colormap

```python
cmap = ptk.palette_to_cmap("blue_orange")
```

### 6. Build a figure grid

```python
fig, axes = ptk.create_figure_grid(
    nrows=2,
    ncols=2,
    width="double",
    sharex=False,
    sharey=False,
)
```

### 7. Add panel labels and shared guides

```python
ptk.add_panel_labels(axes, labels=["A", "B", "C", "D"])
ptk.add_shared_legend(fig, axes, bbox_to_anchor=(0.5, 1.02))
ptk.add_shared_colorbar(fig, mappable, axes, label="Intensity")
```

### 8. Add row and column annotations

```python
ptk.annotate_grid(
    axes,
    row_labels=["Control", "Treatment"],
    col_labels=["RNA", "Protein"],
)
```

### 9. Compose exported SVG panels

```python
ptk.compose_svg_files(
    ["panel_a.svg", "panel_b.svg", "panel_c.svg", "panel_d.svg"],
    "figure_final.svg",
    ncols=2,
    labels=["A", "B", "C", "D"],
)
```

## Palette source rules

```yaml
palette_resolution:
  source: auto
  behavior:
    - "if palette name matches built-in palette, use built-in"
    - "otherwise try CTC palette dataset"
  valid_source_values: ["auto", "builtin", "ctc"]
```

## Built-in palette recommendations

```yaml
palettes:
  okabe_ito:
    type: qualitative
    best_for: "categories, line plots, grouped bars"
  tol_bright:
    type: qualitative
    best_for: "small category sets with high contrast"
  tol_muted:
    type: qualitative
    best_for: "dense multi-series scientific plots"
  tableau10:
    type: qualitative
    best_for: "general business/scientific categories"
  viridis5:
    type: sequential
    best_for: "ordered magnitude"
  magma5:
    type: sequential
    best_for: "dark-background heatmaps or intensity maps"
  blue_orange:
    type: diverging
    best_for: "signed effects around zero"
  purple_green:
    type: diverging
    best_for: "two-sided comparisons with neutral midpoint"
```

Project-integrated palettes include `integrated_journal_6`,
`integrated_journal_8`, `integrated_presentation_10`, Nature-derived families,
`nature_all_66`, and `script_china_selected_30`.

## Suggested agent policy

```yaml
agent_defaults:
  single_panel_manuscript_plot:
    style: journal
    palette: okabe_ito
    width: single
  multi_panel_manuscript_plot:
    style: journal
    palette: okabe_ito
    width: double
    add_panel_labels: true
  talk_figure:
    style: presentation
    palette: tableau10
  poster_figure:
    style: poster
    palette: tableau10
  exploratory_notebook_plot:
    style: notebook
    palette: okabe_ito
```

## Notes

- Prefer `context(...)` over `use(...)` unless the whole script should share one style.
- For manuscript heatmaps or signed effects, prefer a diverging palette only when zero or a neutral midpoint is meaningful.
- For categorical plots, prefer qualitative palettes and avoid interpolating them unless category count exceeds the base palette length.
- `compose_svg_files(...)` requires `svgutils`.
- Shared presets use `figure.dpi=120` for compact notebook previews and a
  higher `savefig.dpi` for retained files. `fig.savefig(path)` inherits the
  saved DPI unless explicitly overridden.
- Keep inline plots for inspection. Save retained or report-ready figures to
  the current task's relative `figures/` directory.
- Prefer PDF/SVG for line art and text; use high-resolution PNG for dense
  raster plots such as heatmaps and large scatter plots.
- The R companion is `r/plotoolkits_style.R`; it provides the same preview and
  export policy for ggplot2, knitr, and Quarto without requiring an R package.
