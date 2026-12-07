# -*- coding: utf-8 -*-
"""分析 content/news 块内容：图片、表格、文本量"""
import json
import io
import re

p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_backup.json'
d = json.load(io.open(p, encoding='utf-8'))
blocks = d['blocks']

img_in_content = 0
tbl_in_content = 0
html_chars = 0
text_chars = 0
content_with_img = []
for b in blocks:
    if b.get('type') != 'content':
        continue
    c = b.get('content') or ''
    html_chars += len(c)
    text_chars += len(re.sub(r'<[^>]+>', '', c))
    if '<img' in c:
        img_in_content += 1
        content_with_img.append((b.get('id'), re.findall(r'<img[^>]+>', c)[:2]))
    if '<table' in c or '<tr' in c:
        tbl_in_content += 1
# news 图片
news_img = 0
for b in blocks:
    if b.get('type') == 'news':
        c = b.get('content') or ''
        if '<img' in c:
            news_img += 1
print('content blocks:', sum(1 for b in blocks if b.get('type') == 'content'))
print('content with <img>:', img_in_content)
print('content with table:', tbl_in_content)
print('news with <img>:', news_img)
print('content html chars:', html_chars, ' text chars:', text_chars)
print('samples img:', content_with_img[:5])
# 链接数与章节 heading 对应
links = d['links']
print('links:', len(links))
cats = {}
for l in links:
    cats[l.get('category')] = cats.get(l.get('category'), 0) + 1
print('link categories:', cats)
# heading level1 列表
print('--- level1 headings ---')
for b in blocks:
    if b.get('type') == 'heading' and b.get('level') == 1:
        print(b.get('text'))
