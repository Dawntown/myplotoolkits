"""In-memory example inputs for waterfall.ipynb."""
import pandas as pd

def generate():
    labels = ["期初利润", "新客户收入", "渠道成本", "运营成本", "退款", "期末利润"]
    changes = [1200, 260, -380, -140, -90, 0]
    return {'labels': labels, 'changes': changes}

if __name__ == "__main__":
    print(generate())
