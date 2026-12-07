# -*- coding: utf-8 -*-
"""检查 Word 导出标题样式（v2.23 对齐验证）"""
import zipfile
import xml.etree.ElementTree as ET
import sys

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

path = sys.argv[1] if len(sys.argv) > 1 else r'C:\Users\st\Downloads\煤炭行业月度研究报告_20261009(5).docx'
z = zipfile.ZipFile(path)
xml = z.read('word/document.xml').decode('utf-8')
root = ET.fromstring(xml)
paras = root.findall('.//w:body/w:p', NS)

counts = {}
seen = set()
for p in paras:
    pstyle = p.find('w:pPr/w:pStyle', NS)
    if pstyle is None:
        continue
    sid = pstyle.get(W + 'val')
    if sid not in ('Heading1', 'Heading2', 'Heading3'):
        continue
    runs = p.findall('w:r', NS)
    if not runs:
        continue
    r_ = runs[0]
    rPr = r_.find('w:rPr', NS)
    b = rPr is not None and rPr.find('w:b', NS) is not None
    sz = rPr.find('w:sz', NS) if rPr is not None else None
    col = rPr.find('w:color', NS) if rPr is not None else None
    t = ''.join(x.text or '' for x in r_.findall('w:t', NS))[:14]
    key = (sid, t)
    if key in seen:
        continue
    seen.add(key)
    counts[sid] = counts.get(sid, 0) + 1
    print(sid, '|', t, '| bold=', b,
          '| sz=', sz.get(W + 'val') if sz is not None else None,
          '| color=', col.get(W + 'val') if col is not None else None)
print('counts:', counts)
