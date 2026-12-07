# -*- coding: utf-8 -*-
"""抽查转换后 9 月版工作台数据"""
import json
import io
import os

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_workbench.json'
print('size:', os.path.getsize(p))
d = json.load(io.open(p, encoding='utf-8'))
print('cover:', d['cover'])
print('toc:', len(d['toc']))

ch1 = d['chapters'][0]
print('\n--- ch1:', ch1['title'])
for s in ch1['sections'][:3]:
    print(' sec:', s['id'], '|', s['title'][:30], '| blocks:', len(s['blocks']))
    for b in s['blocks'][:1]:
        print('   blk:', b['id'], '|', b['type'], '|', b['title'][:20], '| text:', str(b['text'])[:50], '| html len:', len(b['textHtml']), '| link:', b['link'][:40])

ch3 = d['chapters'][2]
print('\n--- ch3:', ch3['title'])
for s in ch3['sections'][:4]:
    print(' sec:', s['id'], '|', s['title'][:36], '| blocks:', len(s['blocks']))
    if s['blocks']:
        b = s['blocks'][0]
        print('   blk:', b['title'][:30], '| text:', str(b['text'])[:40], '| html len:', len(b['textHtml']))

ch8 = d['chapters'][7]
print('\n--- ch8:', ch8['title'])
for s in ch8['sections']:
    print(' sec:', s['id'], '|', s['title'][:30], '| blocks:', len(s['blocks']))
    if s['blocks']:
        b = s['blocks'][0]
        print('   blk:', b['title'][:30], '| text:', str(b['text'])[:40])

# 图片统计
imgs = 0
for c in d['chapters']:
    for s in c['sections']:
        for b in s['blocks']:
            if '<img' in (b.get('textHtml') or ''):
                imgs += 1
print('\nblocks with img:', imgs)
# 三级编号小节数（h3 降级）
import re
lv3 = sum(1 for c in d['chapters'] for s in c['sections'] if re.match(r'^\d+\.\d+\.\d+', s['title']))
print('lv3 sections:', lv3)
