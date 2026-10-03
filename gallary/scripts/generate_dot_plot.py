"""In-memory example inputs for dot_plot.ipynb."""
import pandas as pd

def generate():
    steps = ["受理", "审核", "处理", "复核", "反馈"]
    before = [18, 31, 42, 26, 20]
    after = [14, 24, 29, 22, 12]
    return {'steps': steps, 'before': before, 'after': after}

if __name__ == "__main__":
    print(generate())
