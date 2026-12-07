# -*- coding: utf-8 -*-
"""查 9 月版转换数据：base64 图片尺寸分布 + 最长 textHtml"""
import json
import io
import re

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_workbench.json'
d = json.load(io.open(p, encoding='utf-8'))
sizes = []
longest = 0
longest_id = ''
for c in d['chapters']:
    for s in c['sections']:
        for b in s['blocks']:
            h = b.get('textHtml') or ''
            if len(h) > longest:
                longest = len(h)
                longest_id = b.get('id', '')
            for m in re.finditer(r'data:image/png;base64,([A-Za-z0-9+/=]+)', h):
                sizes.append(len(m.group(1)))
print('imgs:', len(sizes))
if sizes:
    sizes.sort(reverse=True)
    print('max base64 len:', sizes[0], '=', round(sizes[0]*0.75/1024), 'KB')
    print('top5:', [round(x*0.75/1024, 1) for x in sizes[:5]], 'KB')
    print('>500KB:', sum(1 for x in sizes if x*0.75 > 500*1024))
    print('>1MB:', sum(1 for x in sizes if x*0.75 > 1024*1024))
    print('total decoded MB:', round(sum(sizes)*0.75/1024/1024, 1))
print('longest html:', longest, 'bytes, id=', longest_id)
