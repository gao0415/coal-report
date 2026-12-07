# -*- coding: utf-8 -*-
"""精确定位 PDF 中块标题（规模以上工业增加值/宏观经济环境/房地产开发投资完成情况等）"""
import pymupdf

pdf_path = r'F:\煤炭行业月度研究报告\8月行业研究报告排版\煤炭行业月度研究报告（2026年8月）.pdf'
doc = pymupdf.open(pdf_path)
targets = ['规模以上工业增加值', '宏观经济环境', '房地产开发投资完成情况', '新建商品房销售和待售情况', '制造业采购经理指数（PMI）', '工业生产者出厂价格', '居民消费价格指数']
found = set()
for pno in range(doc.page_count):
    page = doc[pno]
    d = page.get_text('dict')
    for block in d.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                t = span['text'].strip()
                for tg in targets:
                    if tg in t and tg not in found and len(t) < 30:
                        found.add(tg)
                        print('p' + str(pno+1), '|', t, '| font=' + span['font'], '| size=' + str(round(span['size'], 1)), '| color=#%06x' % span['color'], '| x0=' + str(round(span['bbox'][0], 1)), '| y0=' + str(round(span['bbox'][1], 1)))
