"""In-memory example inputs for plotly_basics.ipynb."""
import pandas as pd

def generate():
    df = pd.DataFrame({
        "月份": ["一月", "二月", "三月", "四月", "五月", "六月"],
        "销量": [42, 55, 49, 63, 71, 68],
        "季度": ["一季度", "一季度", "一季度", "二季度", "二季度", "二季度"]
    })
    df2 = pd.DataFrame({
        "月份": ["一月", "二月", "三月", "四月", "五月", "六月"],
        "订单数": [420, 510, 470, 620, 710, 680],
        "转化率": [3.2, 3.5, 3.4, 4.0, 4.4, 4.1],
        "季度": ["一季度", "一季度", "一季度", "二季度", "二季度", "二季度"],
    })
    return {'df': df, 'df2': df2}

if __name__ == "__main__":
    print(generate())
