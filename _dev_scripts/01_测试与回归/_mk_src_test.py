# -*- coding: utf-8 -*-
# 生成「新增链接内容」bu 测试数据（含 source 块 + links），输出 base64
import json, base64

data = {
    "id": "ch_src_test",
    "title": "第X章 测试章节",
    "style": {},
    "sections": [
        {
            "id": "sec_a",
            "title": "1.1 测试小节",
            "style": {},
            "blocks": [
                {"id": "src_a", "type": "source", "linkId": "lk_a", "title": "测试来源", "source": "测试机构", "link": "https://x.test/", "text": "原链接内容", "textHtml": "<p>原链接内容</p>", "showSource": False, "style": {}, "blocks": []}
            ]
        }
    ]
}

links = [
    {"id": "lk_a", "keyword": "测试来源", "category": "测试分类", "sourceType": "网页", "source": "测试机构", "url": "https://x.test/", "dataMonth": "2026-09", "updateTime": "2026-09-15", "status": "done", "note": "", "comment": "", "prevUrl": "", "prevTime": ""}
]

payload = {"chapters": [data], "links": links}
b64 = base64.b64encode(json.dumps(payload, ensure_ascii=False).encode("utf-8")).decode("ascii")
print(b64)
