"""Curated palettes that are broadly useful in scientific figures."""

from .integrated import INTEGRATED_PALETTES

BUILTIN_PALETTES = {
    "okabe_ito": {
        "display_name": "Okabe-Ito",
        "type": "qualitative",
        "hex": [
            "#E69F00",
            "#56B4E9",
            "#009E73",
            "#F0E442",
            "#0072B2",
            "#D55E00",
            "#CC79A7",
            "#000000",
        ],
        "description": "Colorblind-friendly qualitative palette for lines and categories.",
    },
    "tol_bright": {
        "display_name": "Tol Bright",
        "type": "qualitative",
        "hex": [
            "#4477AA",
            "#EE6677",
            "#228833",
            "#CCBB44",
            "#66CCEE",
            "#AA3377",
            "#BBBBBB",
        ],
        "description": "Balanced bright palette for categorical comparisons.",
    },
    "tol_muted": {
        "display_name": "Tol Muted",
        "type": "qualitative",
        "hex": [
            "#332288",
            "#88CCEE",
            "#44AA99",
            "#117733",
            "#999933",
            "#DDCC77",
            "#CC6677",
            "#882255",
            "#AA4499",
        ],
        "description": "Muted qualitative palette for dense scientific figures.",
    },
    "tableau10": {
        "display_name": "Tableau 10",
        "type": "qualitative",
        "hex": [
            "#4E79A7",
            "#F28E2B",
            "#E15759",
            "#76B7B2",
            "#59A14F",
            "#EDC948",
            "#B07AA1",
            "#FF9DA7",
            "#9C755F",
            "#BAB0AC",
        ],
        "description": "Versatile categorical palette with strong contrast.",
    },
    "viridis5": {
        "display_name": "Viridis 5",
        "type": "sequential",
        "hex": ["#440154", "#3B528B", "#21918C", "#5CC863", "#FDE725"],
        "description": "Perceptually uniform sequential palette.",
    },
    "magma5": {
        "display_name": "Magma 5",
        "type": "sequential",
        "hex": ["#000004", "#51127C", "#B73779", "#FB8861", "#FCFDBF"],
        "description": "Dark-to-light sequential palette for heatmaps.",
    },
    "blue_orange": {
        "display_name": "Blue-Orange",
        "type": "diverging",
        "hex": ["#3B4CC0", "#8DB0FE", "#F7F7F7", "#F49A7B", "#B40426"],
        "description": "Diverging palette centered on a light neutral midpoint.",
    },
    "purple_green": {
        "display_name": "Purple-Green",
        "type": "diverging",
        "hex": ["#762A83", "#C2A5CF", "#F7F7F7", "#A6DBA0", "#1B7837"],
        "description": "Diverging palette suitable for signed effect sizes.",
    },
    "grays5": {
        "display_name": "Grays 5",
        "type": "sequential",
        "hex": ["#111111", "#444444", "#777777", "#AAAAAA", "#DDDDDD"],
        "description": "Neutral palette for controls and structure.",
    },
}

BUILTIN_PALETTES.update(INTEGRATED_PALETTES)
