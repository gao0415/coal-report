# -*- coding: utf-8 -*-
"""提取原版 PDF 文字样式（字体/字号/颜色/位置/对齐）"""
import pymupdf, json, collections

pdf_path = r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf'
doc = pymupdf.open(pdf_path)
print('PAGES:', doc.page_count)
p0 = doc[0]
print('PAGE_SIZE:', p0.rect.width, 'x', p0.rect.height)

# 收集文字 spans
rows = []
for pno in range(min(doc.page_count, 12)):
    page = doc[pno]
    d = page.get_text('dict')
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                t = span['text'].strip()
                if not t:
                    continue
                rows.append({
                    'page': pno + 1,
                    'text': t[:40],
                    'font': span['font'],
                    'size': round(span['size'], 1),
                    'color': '#%06x' % span['color'],
                    'x0': round(span['bbox'][0], 1),
                    'y0': round(span['bbox'][1], 1),
                    'x1': round(span['bbox'][2], 1),
                    'y1': round(span['bbox'][3], 1),
                    'w': round(span['bbox'][2] - span['bbox'][0], 1),
                })

# 识别标题层级：第X章 / X.Y / X.Y.Z / 短文本（<40字符）
def is_heading(t):
    if t.startswith('第') and '章' in t[:6] and len(t) < 40:
        return 'H1'
    import re
    if re.match(r'^\d+\.\d+\.\d+', t) and len(t) < 40:
        return 'H3'
    if re.match(r'^\d+\.\d+(?![.\d])', t) and len(t) < 30:
        return 'H2'
    return None

print('--- 标题样式汇总 ---')
seen = set()
for r in rows:
    h = is_heading(r['text'])
    if h and r['text'] not in seen:
        seen.add(r['text'])
        print(h, '|', r['text'], '| font=' + r['font'], '| size=' + str(r['size']), '| color=' + r['color'], '| x0=' + str(r['x0']), '| w=' + str(r['w']))
    if len(seen) > 25:
        break

# 正文样式（长段落）
print('--- 正文样式（长段落前几行） ---')
cnt = 0
for r in rows:
    if len(r['text']) > 60 and r['font'].find('Bold') < 0:
        print('|', r['text'][:18], '| font=' + r['font'], '| size=' + str(r['size']), '| color=' + r['color'], '| x0=' + str(r['x0']), '| y0=' + str(r['y0']))
        cnt += 1
        if cnt >= 8:
            break
