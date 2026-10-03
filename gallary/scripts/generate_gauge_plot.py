"""In-memory example inputs for gauge_plot.ipynb."""
import pandas as pd

def generate():
    actual = 83
    target = 90
    return {'actual': actual, 'target': target}

if __name__ == "__main__":
    print(generate())
