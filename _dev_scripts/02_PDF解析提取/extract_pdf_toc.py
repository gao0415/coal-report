# -*- coding: utf-8 -*-
"""提取原版 PDF 目录页（p3）标题样式"""
import pymupdf

pdf = pymupdf.open(r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf')
page = pdf[2]  # p3 目录页
d = page.get_text('dict')
for block in d['blocks']:
    if block.get('type') != 0:
        continue
    for line in block['lines']:
        for span in line['spans']:
            t = span['text'].strip()
            if not t:
                continue
            print(f"{span['font']} | {span['size']:.1f} | {span['color']:#08x} | x={span['origin'][0]:.1f} y={span['origin'][1]:.1f} | {t[:24]}")
