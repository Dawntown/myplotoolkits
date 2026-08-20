#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN=${PYTHON_BIN:-python}

if [[ "${PLOTOOLKITS_SKIP_INSTALL:-0}" != "1" ]]; then
  "$PYTHON_BIN" -m pip install --no-build-isolation -e ".[viz,test,docs]"
else
  echo "[smoke] skipping editable install (PLOTOOLKITS_SKIP_INSTALL=1)" >&2
fi
"$PYTHON_BIN" -m pytest -q
"$PYTHON_BIN" examples/palettes_demo.py
"$PYTHON_BIN" examples/styles_demo.py
"$PYTHON_BIN" examples/layouts_demo.py
"$PYTHON_BIN" examples/best_practices_demo.py

if [[ "${PLOTOOLKITS_SKIP_DOCS:-0}" == "1" ]]; then
  echo "[smoke] skipping Quarto documentation rendering (PLOTOOLKITS_SKIP_DOCS=1)" >&2
elif command -v quarto >/dev/null 2>&1; then
  quarto render docs
  quarto render docs/manual.qmd --to pdf
else
  echo "[smoke] quarto not found; skipping documentation rendering" >&2
fi
