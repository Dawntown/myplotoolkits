#!/bin/bash
# Quick preview of China color harmony analysis results

echo "=== 中国色和谐度分析结果预览 ==="
echo
echo "📊 SVG 可视化:"
echo "   src/plotoolkits/data/china_harmony_ranking.svg (980×3040, 75KB)"
echo "   → 60 套色板按和谐度排序，含色块和评分"
echo
echo "📄 详细数据:"
echo "   visual_standards/china_harmony_ranking.json (39KB)"
echo "   → 完整评分、子指标、OKLab 数据"
echo
echo "📖 分析报告:"
echo "   中国色和谐度分析.md (11KB)"
echo "   → 算法解释、Top/Bottom 10、设计启示"
echo
echo "🏆 Top 5 最和谐色板:"
python3 << 'PYEOF'
import json
with open("visual_standards/china_harmony_ranking.json") as f:
    ranking = json.load(f)
for i, r in enumerate(ranking[:5], 1):
    print(f"   {i}. {r['name']:12s} ({r['id']:6s}) | {r['harmony_score']:.3f}")
PYEOF
echo
echo "💡 使用示例 (Python):"
echo "   from plotoolkits.palettes import ctc_palette"
echo "   colors = ctc_palette(type='built_in', palette_name='seq15')  # 晴岚碧水"
echo
echo "🌐 在浏览器中打开 SVG:"
echo "   xdg-open src/plotoolkits/data/china_harmony_ranking.svg"
