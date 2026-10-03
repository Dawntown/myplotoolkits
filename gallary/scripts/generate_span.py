"""In-memory example inputs for span.ipynb."""
import pandas as pd

def generate():
    delivery = pd.DataFrame({
        "方式": ["同城快递", "标准快递", "经济配送"],
        "下界": [1, 2, 4],
        "中位数": [2, 4, 7],
        "上界": [3, 6, 11],
    })
    return {'delivery': delivery}

if __name__ == "__main__":
    print(generate())
