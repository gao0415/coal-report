# -*- coding: utf-8 -*-
# 生成「新建月份清空新闻」bu 测试数据（新闻节+非新闻节+cover），输出 base64
import json, base64

data = {
    "chapters": [
        {
            "id": "ch_ni_test",
            "title": "第1章 测试",
            "style": {},
            "sections": [
                {
                    "id": "ns1",
                    "title": "3.1政策动向",
                    "style": {},
                    "blocks": [
                        {"id": "n1h", "type": "h3", "text": "3.1.1 测试新闻", "textHtml": None, "style": {}, "news": {"source": "测试", "type": "政策动向"}},
                        {"id": "n1p", "type": "p", "text": "新闻正文", "textHtml": "<p>新闻正文</p>", "style": {}}
                    ]
                },
                {
                    "id": "ns2",
                    "title": "3.2行业资讯",
                    "style": {},
                    "blocks": [
                        {"id": "n2h", "type": "h3", "text": "3.2.1 资讯新闻", "textHtml": None, "style": {}, "news": {"source": "测试", "type": "行业资讯"}},
                        {"id": "n2p", "type": "p", "text": "资讯正文", "textHtml": "<p>资讯正文</p>", "style": {}}
                    ]
                },
                {
                    "id": "plain",
                    "title": "2.1 宏观经济环境",
                    "style": {},
                    "blocks": [
                        {"id": "p1", "type": "p", "text": "普通正文保留", "textHtml": "<p>普通正文保留</p>", "style": {}}
                    ]
                }
            ]
        }
    ],
    "links": [],
    "cover": {"issue": "5", "year": "2026", "month": "9", "period": "2026年9月"}
}

b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
print(b64)
