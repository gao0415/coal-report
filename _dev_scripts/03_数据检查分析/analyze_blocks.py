# -*- coding: utf-8 -*-
"""分析 9 月 JSON blocks 类型分布与结构"""
import json
import io
from collections import Counter

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_backup.json'
d = json.load(io.open(p, encoding='utf-8'))
blocks = d['blocks']
print('blocks total:', len(blocks))
types = Counter(b.get('type') for b in blocks)
print('type dist:', dict(types))
levels = Counter(b.get('level') for b in blocks)
print('level dist:', dict(levels))
# 每个 block 的 keys
allkeys = set()
for b in blocks:
    allkeys.update(b.keys())
print('all keys:', sorted(allkeys))
# 抽样各类
seen_types = set()
for b in blocks:
    t = b.get('type')
    if t in seen_types:
        continue
    seen_types.add(t)
    print('---', t, '---')
    print(json.dumps(b, ensure_ascii=False)[:500])
    if len(seen_types) > 8:
        break
