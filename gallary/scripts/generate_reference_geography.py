"""Generate example data for reference_geography.ipynb."""
from pathlib import Path
import runpy

FILES = ['fictional_flow_routes.csv', 'fictional_regions.csv', 'fictional_regions.geojson', 'fictional_spatial_points.csv', 'fictional_vector_field.csv']

def generate(output_dir=None):
    return runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["generate"](FILES, output_dir)

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("_datasets.py")))["main"](FILES)
