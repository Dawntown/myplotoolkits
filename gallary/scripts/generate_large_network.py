"""Generate example data for large_network.ipynb."""
from pathlib import Path
import runpy

FILES = ['large_network_edges.csv.gz', 'large_network_layout.csv', 'large_network_layout.json', 'large_network_nodes.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
