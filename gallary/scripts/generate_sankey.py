"""Generate example data for sankey.ipynb."""
from pathlib import Path
import runpy

FILES = ['sankey_flow.csv', 'sankey_paired_labels.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
