# -*- coding: utf-8 -*-
"""查看 JSON blocks 顺序（前 40 个）"""
import json
import io

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_backup.json'
d = json.load(io.open(p, encoding='utf-8'))
blocks = d['blocks']
for i, b in enumerate(blocks[:40]):
    t = b.get('type')
    if t == 'heading':
        print(i, 'heading L' + str(b.get('level')), '|', (b.get('text') or '')[:40])
    elif t == 'content':
        link = b.get('linkTitle') or b.get('title') or ''
        mod = 'MOD' if b.get('isModified') else '   '
        print(i, 'content', mod, '|', link[:30], '| linkId=', b.get('linkId'))
    elif t == 'news':
        print(i, 'news |', (b.get('newsTitle') or '')[:40], '| linkId=', b.get('linkId'), '| cat=', b.get('category'))
