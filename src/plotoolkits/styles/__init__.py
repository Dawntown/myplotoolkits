import matplotlib.pyplot as plt
import seaborn as sns

def set(style='report'):
    if style == 'report':
        sns.set_theme(style='whitegrid')
        # set editable font
        plt.rcParams['font.family'] = 'Arial'
        plt.rcParams['font.size'] = 10
        # 改善SVG在PowerPoint中的兼容性
        plt.rcParams['svg.fonttype'] = 'none'  # 将文本转换为路径，避免字体问题
        plt.rcParams['text.usetex'] = False    # 禁用LaTeX渲染
        plt.rcParams['font.sans-serif'] = ['Arial']
        plt.rcParams['axes.unicode_minus'] = False  # 正确处理负号
        plt.rcParams['pdf.fonttype'] = 42
        plt.rcParams['ps.fonttype'] = 42
        
    else:
        pass
