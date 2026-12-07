# -*- coding: utf-8 -*-
"""提取原版 PDF 正文/图注/图片样式"""
import pymupdf, collections

pdf_path = r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf'
doc = pymupdf.open(pdf_path)

# 1) 正文样式分布（非标题 span 的 font/size 统计）
freq = collections.Counter()
color_freq = collections.Counter()
body_samples = []
for pno in range(1, 8):  # 第2-8页（正文页）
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
                # 跳过标题（size>12 或 SimHei 短文本）
                if span['size'] > 12.5 and len(t) < 40:
                    continue
                freq[(span['font'], round(span['size'], 1))] += 1
                color_freq['#%06x' % span['color']] += 1
                if len(body_samples) < 10 and len(t) > 40:
                    body_samples.append((t[:22], span['font'], round(span['size'], 1), '#%06x' % span['color'], round(span['bbox'][0], 1), round(span['bbox'][1], 1)))

print('--- 正文 font/size 频次 Top8 ---')
for k, v in freq.most_common(8):
    print(k, v)
print('--- 正文颜色频次 Top5 ---')
for k, v in color_freq.most_common(5):
    print(k, v)
print('--- 正文样本 ---')
for s in body_samples:
    print('|', s)

# 2) 图注（"图X-1"或"（单位：%"）
print('--- 图注样本 ---')
cnt = 0
for pno in range(doc.page_count):
    page = doc[pno]
    d = page.get_text('dict')
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                t = span['text'].strip()
                if ('单位：' in t or t.startswith('图') or t.startswith('表')) and '数据来源' in t:
                    print('p' + str(pno+1), '|', t[:40], '| font=' + span['font'], '| size=' + str(round(span['size'], 1)), '| color=#%06x' % span['color'], '| x0=' + str(round(span['bbox'][0], 1)))
                    cnt += 1
                    if cnt >= 4:
                        break
        if cnt >= 4:
            break
    if cnt >= 4:
        break

# 3) 图片尺寸（第一张图片）
print('--- 图片信息（第1-3页） ---')
imgcnt = 0
for pno in range(3):
    page = doc[pno]
    for img in page.get_images(full=True):
        xref = img[0]
        rects = page.get_image_rects(xref)
        for r in rects[:1]:
            print('p' + str(pno+1), 'img w=' + str(round(r.width, 1)), 'h=' + str(round(r.height, 1)), 'x0=' + str(round(r.x0, 1)), 'center=' + str(round((r.x0 + r.x1) / 2, 1)))
            imgcnt += 1
    if imgcnt >= 5:
        break

# 4) 页面边距（正文最左 x 与最右 x）
print('--- 页面边距 ---')
for pno in [1, 2, 3]:
    page = doc[pno]
    d = page.get_text('dict')
    xs = []
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                if span['text'].strip() and span['size'] < 12.5:
                    xs.append((span['bbox'][0], span['bbox'][2]))
    if xs:
        print('p' + str(pno+1), 'minX=' + str(round(min(x[0] for x in xs), 1)), 'maxX=' + str(round(max(x[1] for x in xs), 1)))
