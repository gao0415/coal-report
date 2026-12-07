# -*- coding: utf-8 -*-
# 精简全量回归基线（5章 + 链接 + cover），分段输出便于分步注入
import json, base64

IMG = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI2MDAiIGhlaWdodD0iNDAwIj48cmVjdCB3aWR0aD0iMTAwJSIgaGVpZ2h0PSIxMDAlIiBmaWxsPSIjMzM2Njg4Ii8+PHRleHQgeD0iMjAwIiB5PSIyMDAiIGZvbnQtc2l6ZT0iNDAiIGZpbGw9IiNmZmYiPumVv+i0neWbvueJhzwvdGV4dD48L3N2Zz4="

def sec(sid, title, blocks):
    return {"id": sid, "title": title, "style": {}, "blocks": blocks}
def p(pid, text):
    return {"id": pid, "type": "p", "text": text, "textHtml": "<p>" + text + "</p>", "style": {}}
def h3(hid, text, news=None):
    b = {"id": hid, "type": "h3", "text": text, "textHtml": None, "style": {}}
    if news: b["news"] = news
    return b

chapters = [
    {"id": "ch1", "title": "第1章8月国内宏观环境分析", "style": {}, "sections": [
        sec("s11", "1.1 宏观经济环境", [h3("s11h", "8月宏观经济运行情况"), p("s11p", "8月份，规模以上工业增加值同比实际增长5.2%，增速比上月加快0.1个百分点。")]),
        sec("s12", "1.2 物价水平", [p("s12p", "8月份，全国居民消费价格环比上涨0.4%。")])
    ]},
    {"id": "ch2", "title": "第2章8月煤炭发展情况分析", "style": {}, "sections": [
        sec("s21", "2.1 原煤产量", [p("s21p", "8月份，全国原煤产量3.8亿吨，同比增长2.9%。"), {"id": "s21img", "type": "img", "text": "8月原煤产量走势图", "textHtml": None, "src": IMG, "width": "80%", "style": {}, "caption": "图1 原煤产量走势"}])
    ]},
    {"id": "ch3", "title": "第3章8月煤炭行业发展动向", "style": {}, "sections": [
        sec("s31", "3.1 政策动向", [
            h3("n31a", "3.1.1 煤矿安全监管新规出台", {"source": "国家矿山安全监察局", "type": "政策动向", "date": "2026-09-05"}),
            p("n31ap", "近日，国家矿山安全监察局印发通知，对煤矿安全生产提出新要求。"),
            h3("n31b", "3.1.2 煤炭清洁利用政策发布", {"source": "国家发展改革委", "type": "政策动向", "date": "2026-09-12"}),
            p("n31bp", "国家发展改革委发布关于煤炭清洁高效利用的指导意见。")
        ]),
        sec("s32", "3.2 行业资讯", [
            h3("n32a", "3.2.1 大型煤企整合加速", {"source": "中国煤炭工业协会", "type": "行业资讯", "date": "2026-09-08"}),
            p("n32ap", "多家大型煤炭企业启动整合重组，行业集中度进一步提升。")
        ]),
        sec("s33", "3.3 新锐观点", [
            h3("n33a", "3.3.1 专家：煤价或将企稳回升", {"source": "行业专家", "type": "新锐观点", "date": "2026-09-10"}),
            p("n33ap", "有专家分析认为，随着下游需求恢复，煤炭价格有望企稳。")
        ])
    ]},
    {"id": "ch4", "title": "第4章8月煤炭行业下游产业链运行态势分析", "style": {}, "sections": [
        sec("s41", "4.1 电力行业", [p("s41p", "8月份，全国火力发电量同比增长3.1%。"), {"id": "s41tbl", "type": "table", "text": "8月主要下游行业运行数据", "textHtml": None, "style": {}, "tableData": [["行业", "指标", "增速"], ["电力", "火电发电量", "3.1%"], ["钢铁", "粗钢产量", "-1.2%"]]}])
    ]},
    {"id": "ch5", "title": "第5章8月重点煤炭企业发展动向", "style": {}, "sections": [
        sec("s51", "5.1 重点企业动态", [h3("s51h", "8月重点煤企产量一览"), p("s51p", "8月份，重点煤炭企业合计产量1.2亿吨。")])
    ]}
]
links = [
    {"id": "lk1", "name": "国家统计局官网", "type": "网页", "url": "https://www.stats.gov.cn", "status": "done", "remark": ""},
    {"id": "lk2", "name": "8月行业月度研究报告", "type": "报告", "url": "", "status": "pending", "remark": "待更新"},
    {"id": "lk3", "name": "煤炭运销协会动态", "type": "网页", "url": "https://www.example.com", "status": "none", "remark": "不跟踪"}
]
data = {"chapters": chapters, "links": links, "cover": {"issue": "14", "year": "2026", "month": "9", "period": "2026年9月"}}
b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
half = len(b64) // 2
print("B64_LEN", len(b64))
print("PART1")
print(b64[:half])
print("PART2")
print(b64[half:])
