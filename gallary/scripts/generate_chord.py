"""Generate example data for chord.ipynb."""
from pathlib import Path
import runpy

FILES = ['brain_connectivity.csv', 'cell_cycle_angles.csv', 'cell_cycle_distribution.csv', 'sankey_paired_labels.csv', 'task_metrics.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
