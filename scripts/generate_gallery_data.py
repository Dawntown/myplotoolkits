"""Compatibility entrypoint; generators now live in gallary/scripts/."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "gallary/scripts/generate_all.py"), run_name="__main__")
