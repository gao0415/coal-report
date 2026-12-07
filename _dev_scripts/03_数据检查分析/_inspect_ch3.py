import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
with open(r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\backups\sep2026_reportData_restored.json', encoding='utf-8') as f:
    d = json.load(f)['data']['reportData']
# 第三章第一个新闻对
ch = d['chapters'][2]
sec = ch['sections'][0]
b = sec['blocks'][0]
print('=== 第三章3.1 第一个h3块完整字段 ===')
print(json.dumps(b, ensure_ascii=False, indent=1)[:800])
print('\n=== 第二个p块完整字段 ===')
print(json.dumps(sec['blocks'][1], ensure_ascii=False, indent=1)[:600])
# 链接结构
print('\n=== reportData.links 结构 ===')
links = d.get('links', [])
print('links数量:', len(links))
if links:
    print('首链接键:', list(links[0].keys()))
    print('首链接样例:', json.dumps(links[0], ensure_ascii=False)[:400])
# 其他章节块是否有 source 字段对比
ch0 = d['chapters'][0]
b0 = ch0['sections'][0]['blocks'][0]
print('\n=== 第一章首个块字段（对比） ===')
print(json.dumps(b0, ensure_ascii=False, indent=1)[:500])
