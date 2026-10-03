"""Generate example data for reference_existing_pairs.ipynb."""
from pathlib import Path
import runpy

FILES = ['reference_delivery_span.csv', 'reference_kpi.csv', 'reference_marimekko.csv', 'reference_process_comparison.csv', 'reference_radial.csv', 'reference_sales.csv', 'reference_slope.csv', 'reference_waterfall.csv', 'sankey_flow.csv', 'sankey_paired_labels.csv', 'task_metrics.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
