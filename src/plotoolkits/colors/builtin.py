"""Curated palettes that are broadly useful in scientific figures.

DEPRECATED: This module now forwards to families.py, which organizes palettes by
source (science / journal / china). Kept for backward compatibility only.
"""

from .families import all_palettes_flat

BUILTIN_PALETTES = all_palettes_flat()

# Old content moved to families.py. This forwarding shim allows existing code that
# imports BUILTIN_PALETTES to continue working without modification.
