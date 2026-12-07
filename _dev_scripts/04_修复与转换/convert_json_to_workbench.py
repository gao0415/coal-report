# -*- coding: utf-8 -*-
"""9 月版 JSON（报告更新模块格式）→ 工作台 reportData 转换器
输出：report_2026-09_workbench.json（可直接写入工作台 IndexedDB）
"""
import json
import io
import re
import time

SRC = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_backup.json'
STYLE = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\style_v223.json'
OUT = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_2026-09_workbench.json'

d = json.load(io.open(SRC, encoding='utf-8'))
blocks = d['blocks']
links = d['links']
link_map = {l['id']: l for l in links}


def strip_html(h):
    t = re.sub(r'<style[^>]*>.*?</style>', '', h or '', flags=re.S)
    t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')
    return t.strip()


def build_link_detail(l):
    if not l:
        return {}
    out = {k: l[k] for k in ('id', 'title', 'keyword', 'url', 'source', 'category', 'updateTime', 'updateTimes', 'updateStatus', 'note', 'order') if k in l}
    if 'dataMonth' in l: out['dataMonth'] = l['dataMonth']
    if 'sourceType' in l: out['sourceType'] = l['sourceType']
    return out


# --- 遍历 blocks 建树 ---
chapters = []
cur_ch = None
cur_sec = None
sec_counter = 0
ch_counter = 0

for b in blocks:
    t = b.get('type')
    if t == 'heading' and b.get('level') == 1:
        ch_counter += 1
        cur_ch = {'id': 'ch_%02d' % ch_counter, 'title': b.get('text', ''), 'sections': []}
        chapters.append(cur_ch)
        cur_sec = None
    elif t == 'heading' and b.get('level') in (2, 3):
        if cur_ch is None:
            continue
        sec_counter += 1
        cur_sec = {'id': 'sec_%02d_%02d' % (ch_counter, sec_counter), 'title': b.get('text', ''), 'blocks': []}
        cur_ch['sections'].append(cur_sec)
    elif t == 'content':
        if cur_sec is None:
            # 章节级直挂正文（无小节标题，如第8章综合观察）：自动建节，节标题取链接标题
            if cur_ch is None:
                continue
            l0 = link_map.get(b.get('linkId')) or {}
            sec_counter += 1
            cur_sec = {'id': 'sec_%02d_%02d' % (ch_counter, sec_counter), 'title': b.get('linkTitle') or l0.get('title') or l0.get('keyword') or '', 'blocks': []}
            cur_ch['sections'].append(cur_sec)
        l = link_map.get(b.get('linkId')) or {}
        title = b.get('linkTitle') or l.get('title') or l.get('keyword') or ''
        src_txt = strip_html(b.get('content'))
        cur_sec['blocks'].append({
            'id': b.get('id') or ('blk_' + str(len(cur_sec['blocks']) + 1)),
            'type': 'source',
            'linkId': b.get('linkId'),
            'title': title,
            'source': l.get('source') or b.get('source') or '',
            'link': b.get('linkUrl') or l.get('url') or '',
            'text': src_txt,
            'textHtml': b.get('content') or '',
            'showSource': False,
            'style': {},
            'blocks': [],
            'isModified': bool(b.get('isModified')),
            'linkDetail': build_link_detail(l)
        })
    elif t == 'news':
        if cur_ch is None:
            continue
        sec_counter += 1
        nt = b.get('newsTitle') or b.get('title') or ''
        # source 标题：去编号前缀（如 "3.1.1 "）
        src_title = re.sub(r'^\d+(\.\d+)*[\s\u00a0]*', '', nt).strip()
        news_sec = {'id': 'sec_%02d_%02d' % (ch_counter, sec_counter), 'title': nt, 'blocks': [{
            'id': b.get('id') or ('news_blk_' + str(sec_counter)),
            'type': 'source',
            'linkId': b.get('linkId') or None,
            'title': src_title,
            'source': '',
            'link': b.get('linkUrl') or '',
            'text': strip_html(b.get('content')),
            'textHtml': b.get('content') or '',
            'showSource': False,
            'style': {},
            'blocks': [],
            'isModified': bool(b.get('isModified')),
            'linkDetail': {}
        }]}
        cur_ch['sections'].append(news_sec)

# --- links 转换（工作台格式）---
now = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
wl_links = []
for l in links:
    rec = {k: l[k] for k in ('id', 'title', 'keyword', 'url', 'source', 'category', 'updateTime', 'updateTimes', 'updateStatus', 'note', 'order') if k in l}
    rec['dataMonth'] = '2026-08'
    rec['sourceType'] = l.get('sourceType') or '网页'
    rec['status'] = 'done'
    rec['comment'] = ''
    rec['updatedAt'] = now
    wl_links.append(rec)

# --- cover / toc / style ---
cover = {'title': '煤炭行业月度研究报告', 'period': '2026年9月', 'year': '2026', 'month': '9', 'issue': '14', 'image': ''}
toc = [{'id': c['id'], 'title': c['title'], 'text': '', 'page': '', 'level': 1} for c in chapters]
try:
    style = json.load(io.open(STYLE, encoding='utf-8'))
except Exception:
    style = {}

report = {
    'title': '煤炭行业月度研究报告 2026-09',
    'period': '2026年9月',
    'cover': cover,
    'chapters': chapters,
    'links': wl_links,
    'newsItems': [],
    'chartStore': {},
    'toc': toc,
    'savedAt': time.strftime('%Y-%m-%d %H:%M:%S'),
    'version': 'v2.24',
    'style': style,
    '_linkMigration': {}
}

io.open(OUT, 'w', encoding='utf-8').write(json.dumps(report, ensure_ascii=False))
print('OUT:', OUT)
print('chapters:', len(chapters))
total_sec = sum(len(c['sections']) for c in chapters)
print('sections:', total_sec)
total_blk = sum(len(s['blocks']) for c in chapters for s in c['sections'])
print('source blocks:', total_blk)
print('links:', len(wl_links))
for c in chapters:
    print(c['id'], c['title'][:30], 'secs=', len(c['sections']))
