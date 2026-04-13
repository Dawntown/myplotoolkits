#!/usr/bin/env bash
set -euo pipefail

micromamba run -n pl python -m pip install -e ".[viz,test,docs]"
micromamba run -n pl pytest -q
micromamba run -n pl python examples/palettes_demo.py
micromamba run -n pl python examples/styles_demo.py
micromamba run -n pl python examples/layouts_demo.py
micromamba run -n pl python examples/best_practices_demo.py
micromamba run -n pl quarto render docs
micromamba run -n pl quarto render docs/manual.qmd --to pdf
