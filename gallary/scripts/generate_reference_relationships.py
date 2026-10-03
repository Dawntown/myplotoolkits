"""Generate example data for reference_relationships.ipynb."""
from pathlib import Path
import runpy

FILES = ['reference_categories.csv', 'reference_samples.csv', 'reference_surface.csv', 'reference_time.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
