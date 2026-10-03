"""In-memory example inputs for marimekko_treemap.ipynb."""
import pandas as pd

def generate():
    df = pd.DataFrame({
        "地区": ["东部", "东部", "东部", "西部", "西部", "西部", "南部", "南部", "南部"],
        "品牌": ["A", "B", "C"] * 3,
        "销量": [40, 20, 10, 15, 25, 10, 12, 8, 10],
    })
    return {'df': df}

if __name__ == "__main__":
    print(generate())
