# Color System Guide

**Updated:** 2026-09-20  
**Purpose:** Organizes plotoolkits palettes by source and use case, adds three complete OKLab-based visual standards.

---

## Architecture

### Three families, organized by source

| Family | Count | Contents |
|--------|-------|----------|
| **science** | 9 | Colorblind-safe, community-vetted palettes (Okabe-Ito, Tol, Tableau, Viridis, Magma) |
| **journal** | 12 | Nature Portfolio brand colors + 11 user-collected Nature-branded palettes (neutral, red, orange, green, teal, blue, purple, slate, gold, yellow-green, earth) |
| **china** | 3 | Traditional Chinese colors from solar-term catalog (main, light, selected_30) |

### Three visual standards, OKLab-generated with full metadata

| Standard | Emotion | Use Cases | Accent Hue |
|----------|---------|-----------|------------|
| **Frosted Lilac** | calm, scholarly, restrained | journal papers, conference posters, technical reports | 250° (periwinkle) |
| **Porcelain Jade** | serene, cultured, timeless | cultural visualization, Chinese elements, nature themes | 160° (celadon jade) |
| **Neon Horizon** | dynamic, modern, energetic | presentations, dashboards, tech demos, dark-mode UIs | 280° (electric violet) |

Each standard includes:
- **11-step neutral ramp** (50-950) + **accent ramp** + 3 status ramps (success/warning/danger)
- **Semantic tokens** mapping common roles (page_bg, text, link, solid, border…) to specific steps
- **Sequential palette** (6 steps from accent ramp)
- **Diverging palette** (symmetric, monotonic, CVD-safe)
- **Contrast verification** for WCAG 2.1 compliance
- **JSON spec** + **SVG reference sheet** in `src/plotoolkits/data/`

---

## Usage

### Old API (backward compatible)

```python
import plotoolkits as ptk

# Get a palette by name (searches all families)
colors = ptk.get_palette("okabe_ito")  # science family
colors = ptk.get_palette("nature_blue", n=8)  # journal family, interpolated to 8
colors = ptk.get_palette("china_main")  # china family

# Access flat dict (24 palettes: 9 science + 12 journal + 3 china)
ptk.BUILTIN_PALETTES["tableau10"]["hex"]
```

### New API (families)

```python
import plotoolkits as ptk

# List families
ptk.list_families()  # ['science', 'journal', 'china']

# Get all palettes in a family
science_palettes = ptk.get_family("science")  # dict of 9 palettes
journal_palettes = ptk.get_family("journal")  # dict of 12 palettes

# Get one palette from a family
palette = ptk.get_palette_from_family("journal", "nature_teal")
print(palette["display_name"])  # "Nature Teal"
print(palette["hex"])  # ["#113143", "#275B6C", ...]
```

### Visual standards

```python
import plotoolkits as ptk
import json

# List available standards
ptk.list_standards()  # ['frosted_lilac', 'porcelain_jade', 'neon_horizon']

# Get metadata for a standard
meta = ptk.get_standard_metadata("frosted_lilac")
print(meta["display_name"])  # "Frosted Lilac"
print(meta["emotion"])  # "calm, scholarly, restrained"
print(meta["use_cases"])  # ["journal papers", "conference posters", ...]

# Load full JSON spec
with open("src/plotoolkits/data/frosted_lilac.json") as f:
    standard = json.load(f)

# Access ramps
neutral = standard["ramps"]["neutral"]["steps"]
accent = standard["ramps"]["accent"]["steps"]
print(neutral["500"]["hex"])  # neutral mid-tone
print(accent["600"]["hex"])  # solid accent color

# Use semantic tokens
tokens = standard["semantic_tokens"]
page_bg = tokens["page_bg"]
text = tokens["text"]
link = tokens["link"]

# Use figure palettes
seq = standard["sequential"]["hex"]  # 6-step sequential
div = standard["diverging"]["steps"]  # 9-step diverging (symmetric)

# Check contrast
verif = standard["verification"]["contrast_ratios"]
print(f"Text on page: {verif['text_on_page']}:1")  # should be ≥4.5 for AAA
```

### Use with matplotlib

```python
import plotoolkits as ptk
import matplotlib.pyplot as plt

# Apply a palette to a figure
with ptk.context("journal", palette="okabe_ito"):
    fig, ax = plt.subplots()
    for i in range(3):
        ax.plot([0, 1, 2], [i, i+0.5, i+1], label=f"Series {i}")
    ax.legend()
    plt.show()

# Use a colormap
cmap = ptk.palette_to_cmap("nature_blue")
plt.imshow(data, cmap=cmap)
```

---

## File structure

```
src/plotoolkits/
├── colors/
│   ├── families.py       # NEW: 3 family dicts (science/journal/china), STANDARDS_REGISTRY
│   ├── builtin.py        # UPDATED: now forwards to families.all_palettes_flat()
│   ├── integrated.py     # DEPRECATED: moved to integrated.py.bak (no longer imported)
│   ├── api.py            # UPDATED: imports from families
│   └── __init__.py       # UPDATED: exports families + standards API
├── data/
│   ├── chinacolor.json           # 75+ traditional Chinese colors (solar term catalog)
│   ├── palette_list.json         # 60 design palettes (seq/div/qual) for reference
│   ├── frosted_lilac.json        # NEW: complete standard spec
│   ├── frosted_lilac_sheet.svg   # NEW: visual reference
│   ├── porcelain_jade.json       # NEW
│   ├── porcelain_jade_sheet.svg  # NEW
│   ├── neon_horizon.json         # NEW
│   └── neon_horizon_sheet.svg    # NEW
└── __init__.py           # UPDATED: exports FAMILY_REGISTRY, STANDARDS_REGISTRY
tools/
├── colorsci.py           # OKLab/OKLCH conversion, WCAG contrast, dE_ok
└── build_standards.py    # Generator script for visual standards
```

---

## Migration notes

### Breaking changes (only if using integrated.py directly)

- **`colors/integrated.py` no longer imported**. It was a flat dict mixing legacy IDs (`script_theme_original_10`, `integrated_journal_6`) with Nature palettes. All meaningful palettes have been moved to `families.py` under `science`, `journal`, or `china`.
- **Removed palette IDs:** `script_*`, `integrated_*`, `nature_all_66` (66-color grab bag). If your code references these, switch to the corresponding family palette:
  - `script_china_main_6` → `china_main`
  - `script_china_light_6` → `china_light`
  - `nature_neutral_6` → `nature_neutral` (now in `journal` family)
  - All 11 `nature_*` palettes now live in `journal` family with clearer names.

### Non-breaking changes

- `get_palette("okabe_ito")` still works (searches all families)
- `ptk.BUILTIN_PALETTES["tableau10"]` still works (flat dict now generated by `families.all_palettes_flat()`)
- All existing tests pass (verified manually)

---

## Principles

This reorganization follows the **better-colors** doctrine:

1. **Ramps, not colors** — each step has a role (page background, border, solid, text)
2. **Constant hue** across a ramp (no hue shift from light to dark)
3. **Vividness peaks mid-ramp** and falls to both ends
4. **Perceptually even lightness steps** (OKLab, not HSL)
5. **Measure contrast, don't guess** — every semantic pair is verified
6. **Diverging scales must be symmetric and monotonic** (survives CVD as a lightness ramp)

---

## Verification

Each visual standard includes contrast ratios for key pairs:

| Pair | WCAG Requirement | Frosted Lilac | Porcelain Jade | Neon Horizon |
|------|------------------|---------------|----------------|--------------|
| text on page | ≥4.5:1 (body text) | 10.92 ✓ | 10.94 ✓ | 10.92 ✓ |
| text on component | ≥4.5:1 (body text) | 8.54 ✓ | 8.55 ✓ | 8.54 ✓ |
| solid on page | ≥3:1 (UI/graphics) | 4.52 ✓ | 4.47 ✓ | 4.72 ✓ |
| link on page | ≥3:1 (UI/graphics) | 4.52 ✓ | 4.47 ✓ | 4.72 ✓ |

All three standards meet **WCAG 2.1 Level AA** for body text (4.5:1) and UI elements (3:1).

---

## Next steps

1. **Integrate into styles presets** — make `ptk.context("journal", palette="frosted_lilac_neutral")` automatically load the neutral ramp
2. **CVD simulation** — add protanopia/deuteranopia/tritanopia previews to SVG sheets
3. **Chinese color ramps** — organize `chinacolor.json` (75+ colors) into thematic ramps (四季/节气/器物色) using OKLab ordering
4. **Dark mode variants** — invert lightness for each standard (900↔50, 800↔100, …)

---

## References

- **OKLab color space:** Björn Ottosson (2020), [A perceptual color space for image processing](https://bottosson.github.io/posts/oklab/)
- **WCAG 2.1 contrast:** [Web Content Accessibility Guidelines](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)
- **Nature Portfolio brand:** [Springer Nature style guide](https://www.nature.com/nature/for-authors/formatting-guide)
- **better-colors doctrine:** jakubkrehel/skills/better-colors (internal skill)
- **Traditional Chinese colors:** [中国色](http://zhongguose.com/) (solar term catalog)
