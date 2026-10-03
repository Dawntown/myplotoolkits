"""Generate example data for reference_networks.ipynb."""
from pathlib import Path
import runpy

FILES = ['reference_arc_edges.csv', 'reference_arc_nodes.csv', 'reference_chernoff.csv', 'reference_circle_packing.csv', 'reference_hierarchy.csv', 'reference_hive_edges.csv', 'reference_hive_nodes.csv', 'reference_isotype.csv', 'reference_network_edges.csv', 'reference_network_nodes.csv', 'reference_venn_membership.csv', 'reference_voronoi_points.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
