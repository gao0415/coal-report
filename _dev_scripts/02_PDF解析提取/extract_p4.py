# -*- coding: utf-8 -*-
"""p4 完整行坐标：标题间距 / 正文缩进"""
import pymupdf

pdf_path = r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf'
doc = pymupdf.open(pdf_path)
page = doc[3]  # p4
d = page.get_text('dict')
lines = []
for block in d.get('blocks', []):
    if block.get('type') != 0:
        continue
    for line in block.get('lines', []):
        txt = ''.join(s['text'] for s in line.get('spans', [])).strip()
        if not txt:
            continue
        sp = line['spans'][0]
        lines.append((round(sp['bbox'][1], 1), round(sp['bbox'][0], 1), txt[:26], sp['font'], round(sp['size'], 1), '#%06x' % sp['color']))
lines.sort(key=lambda x: x[0])
print('--- p4 行序列 ---')
for y, x0, t, f, s, c in lines[:40]:
    print('y=' + str(y), 'x0=' + str(x0), '|', t, '|', f, s, c)
