"""In-memory example inputs for multiple_bar_chart.ipynb."""
import pandas as pd

def generate():
    regions = ["东部", "西部", "南部"]
    sales = {
        "2023": [82, 64, 51],
        "2024": [91, 71, 59],
        "2025": [105, 76, 68],
    }
    return {'regions': regions, 'sales': sales}

if __name__ == "__main__":
    print(generate())
