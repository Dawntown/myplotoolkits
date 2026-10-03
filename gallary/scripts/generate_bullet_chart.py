"""In-memory example inputs for bullet_chart.ipynb."""
import pandas as pd

def generate():
    metrics = [
        ("准时交付率", 83, 90),
        ("一次通过率", 97, 95),
        ("客户留存率", 79, 85),
    ]
    return {'metrics': metrics}

if __name__ == "__main__":
    print(generate())
