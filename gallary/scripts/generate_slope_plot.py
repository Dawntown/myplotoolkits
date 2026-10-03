"""In-memory example inputs for slope_plot.ipynb."""
import pandas as pd

def generate():
    regions = ["东部", "西部", "南部", "北部", "中部"]
    before = [78, 72, 69, 83, 74]
    after = [84, 76, 79, 80, 71]
    return {'regions': regions, 'before': before, 'after': after}

if __name__ == "__main__":
    print(generate())
