# -*- coding: utf-8 -*-
"""解析 9 月报告 JSON 顶层结构"""
import json
import io

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_backup.json'
d = json.load(io.open(p, encoding='utf-8'))
print('top type:', type(d).__name__)
if isinstance(d, dict):
    for k, v in d.items():
        if isinstance(v, dict):
            print(k, '-> dict keys:', list(v.keys())[:20])
        elif isinstance(v, list):
            print(k, '-> list len:', len(v))
            if v:
                first = v[0]
                if isinstance(first, dict):
                    print('   first keys:', list(first.keys())[:20])
                    print('   first sample:', json.dumps(first, ensure_ascii=False)[:300])
                else:
                    print('   first:', str(first)[:200])
        else:
            print(k, '->', str(v)[:150])
