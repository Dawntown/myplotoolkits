"""Color palette families: science, journal, china.

Palette data is stored externally in:
  src/plotoolkits/data/family_science.json
  src/plotoolkits/data/family_journal.json
  src/plotoolkits/data/family_china.json

To add a new palette, edit the relevant JSON file — no code changes needed.
"""

from __future__ import annotations
import json
from pathlib import Path

_DATA_DIR = Path(__file__).parent.parent / "data"


def _load_family(filename: str) -> dict:
    path = _DATA_DIR / filename
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["palettes"]


SCIENCE_PALETTES = _load_family("family_science.json")
JOURNAL_PALETTES = _load_family("family_journal.json")
CHINA_PALETTES = _load_family("family_china.json")

# ============================================================================
# Visual standards registry (OKLab-generated, contrast-verified)
# Each standard lives in data/{name}.json + data/{name}_sheet.svg
# ============================================================================

STANDARDS_REGISTRY = {
    "good_start": {
        "display_name": "Good Start",
        "description": "Research figure palette with ordered categorical series and semantic roles.",
        "emotion": "clear, balanced",
        "use_cases": ["scientific figures", "categorical comparisons"],
        "data_path": "good_start.json",
        "svg_path": "good_start_sheet.svg",
    },
    "frosted_lilac": {
        "display_name": "Frosted Lilac",
        "description": "Muted academic palette: soft gray-purple neutrals, periwinkle accent. Optimized for journal figures.",
        "emotion": "calm, scholarly, restrained",
        "use_cases": ["journal papers", "conference posters", "technical reports"],
        "data_path": "frosted_lilac.json",
        "svg_path": "frosted_lilac_sheet.svg",
    },
    "porcelain_jade": {
        "display_name": "Porcelain Jade",
        "description": "Chinese traditional aesthetic: celadon greens, warm earth tones, jade accent.",
        "emotion": "serene, cultured, timeless",
        "use_cases": ["cultural visualization", "design with Chinese elements", "nature-inspired themes"],
        "data_path": "porcelain_jade.json",
        "svg_path": "porcelain_jade_sheet.svg",
    },
    "neon_horizon": {
        "display_name": "Neon Horizon",
        "description": "Tech-forward vibrant palette: deep indigo neutrals, electric violet accent.",
        "emotion": "dynamic, modern, energetic",
        "use_cases": ["presentations", "dashboards", "tech demos", "dark-mode UIs"],
        "data_path": "neon_horizon.json",
        "svg_path": "neon_horizon_sheet.svg",
    },
    "china_heritage": {
        "display_name": "China Heritage",
        "description": "Traditional Chinese aesthetic: soft celadon neutrals, jade-teal accent. Merges china_main + china_light.",
        "emotion": "elegant, cultural, harmonious",
        "use_cases": ["cultural reports", "Chinese elements", "heritage visualization"],
        "data_path": "china_heritage.json",
        "svg_path": "china_heritage_sheet.svg",
    },
    "china_selected_30": {
        "display_name": "China Selected 30",
        "description": "30 curated Chinese traditional colors spanning red-orange, yellow, teal, blue-purple families. For qualitative multi-category visualization.",
        "emotion": "diverse, vibrant, cultural",
        "use_cases": ["multi-category plots", "Chinese cultural themes", "qualitative data with many classes"],
        "data_path": "china_selected_30.json",
        "svg_path": "china_selected_30_sheet.svg",
    },
    "nature_warm": {
        "display_name": "Nature Warm",
        "description": "Nature Portfolio warm palette: terracotta neutrals, coral-orange accent. Merges nature_red + nature_orange.",
        "emotion": "energetic, approachable, warm",
        "use_cases": ["life sciences", "health visualization", "warm-toned figures"],
        "data_path": "nature_warm.json",
        "svg_path": "nature_warm_sheet.svg",
    },
    "nature_cool": {
        "display_name": "Nature Cool",
        "description": "Nature Portfolio cool palette: slate-blue neutrals, ocean accent. Merges nature_blue + nature_teal.",
        "emotion": "professional, trustworthy, calm",
        "use_cases": ["physical sciences", "data visualization", "cool-toned figures"],
        "data_path": "nature_cool.json",
        "svg_path": "nature_cool_sheet.svg",
    },
}

FAMILY_REGISTRY = {
    "science": SCIENCE_PALETTES,
    "journal": JOURNAL_PALETTES,
    "china": CHINA_PALETTES,
}


def list_families() -> list[str]:
    return list(FAMILY_REGISTRY.keys())


def list_standards() -> list[str]:
    return list(STANDARDS_REGISTRY.keys())


def get_standard_metadata(name: str) -> dict:
    if name not in STANDARDS_REGISTRY:
        raise ValueError(f"Unknown standard '{name}'. Available: {list(STANDARDS_REGISTRY.keys())}")
    return STANDARDS_REGISTRY[name]


def get_family(name: str) -> dict:
    if name not in FAMILY_REGISTRY:
        raise ValueError(f"Unknown family '{name}'. Available: {list(FAMILY_REGISTRY.keys())}")
    return FAMILY_REGISTRY[name]


def get_palette_from_family(family: str, palette_key: str) -> dict:
    fam = get_family(family)
    if palette_key not in fam:
        raise ValueError(f"Palette '{palette_key}' not found in family '{family}'. Available: {list(fam.keys())}")
    return fam[palette_key]


def all_palettes_flat() -> dict:
    flat = {}
    for family_dict in FAMILY_REGISTRY.values():
        flat.update(family_dict)
    with (_DATA_DIR / "good_start.json").open(encoding="utf-8") as handle:
        roles = json.load(handle)["figure_roles"]["categorical_series"]
    series = sorted((key for key in roles if key.startswith("series_")), key=lambda key: int(key.split("_")[-1]))
    flat["good_start"] = {
        "display_name": "Good Start",
        "type": "qualitative",
        "hex": [roles[key]["hex"] for key in series],
        "description": "Ordered categorical series from good_start.json.",
    }
    return flat
