# -*- coding: utf-8 -*-
"""补充提取：source块标题 / H4 / 页码 / 行距"""
import pymupdf, re

pdf_path = r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf'
doc = pymupdf.open(pdf_path)

# 1) 正文小标题（"宏观经济环境"/"规模以上工业增加值"等 <12字 短文本）
print('--- 短标题文本（正文中小标题） ---')
seen = set()
for pno in range(2, 10):
    page = doc[pno]
    d = page.get_text('dict')
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                t = span['text'].strip()
                if not t or len(t) > 14 or len(t) < 4:
                    continue
                # 排除编号型标题/目录/页码
                if re.match(r'^\d', t) or t.isdigit():
                    continue
                if t in ('第1章', '第2章'):
                    continue
                key = (t, pno)
                if key in seen:
                    continue
                seen.add(key)
                print('p' + str(pno+1), '|', t, '| font=' + span['font'], '| size=' + str(round(span['size'], 1)), '| color=#%06x' % span['color'], '| x0=' + str(round(span['bbox'][0], 1)))
                if len(seen) > 15:
                    break
        if len(seen) > 15:
            break
    if len(seen) > 15:
        break

# 2) 行距估算（正文相邻行 y 差）
print('--- 正文行距（p3 相邻行 y 差值） ---')
page = doc[2]
d = page.get_text('dict')
ys = []
for block in d.get('blocks', []):
    if block.get('type') != 0:
        continue
    for line in block.get('lines', []):
        for span in line.get('spans', []):
            if span['text'].strip() and span['size'] == 11.0 and span['bbox'][1] > 250:
                ys.append(round(span['bbox'][1], 1))
ys = sorted(set(ys))
diffs = [round(ys[i+1] - ys[i], 1) for i in range(len(ys) - 1) if 10 < ys[i+1] - ys[i] < 40]
from collections import Counter
print('行距分布:', Counter(diffs).most_common(4))

# 3) 页码
print('--- 页码样本（页脚） ---')
for pno in [1, 3, 5]:
    page = doc[pno]
    d = page.get_text('dict')
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                t = span['text'].strip()
                if t.isdigit() and span['bbox'][1] > 730:
                    print('p' + str(pno+1), 'num=' + t, 'font=' + span['font'], 'size=' + str(round(span['size'], 1)), 'x0=' + str(round(span['bbox'][0], 1)))
