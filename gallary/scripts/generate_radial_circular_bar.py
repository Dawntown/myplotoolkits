"""In-memory example inputs for radial_circular_bar.ipynb."""
import pandas as pd

def generate():
    channels = ["网站", "门店", "合作方", "社交媒体", "邮件", "活动"]
    completion = [86, 64, 78, 92, 55, 71]
    hours = ["00–04", "04–08", "08–12", "12–16", "16–20", "20–24"]
    orders = [18, 31, 74, 63, 88, 47]
    angles = [0, 60, 120, 180, 240, 300]
    return {'channels': channels, 'completion': completion, 'hours': hours, 'orders': orders, 'angles': angles}

if __name__ == "__main__":
    print(generate())
