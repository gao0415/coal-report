# -*- coding: utf-8 -*-
# 生成「富文本多段回显」bu 测试数据（source 块 textHtml 含多段），输出 base64
import json, base64

data = {
    "chapters": [
        {
            "id": "ch_rt_test",
            "title": "第X章 回显测试",
            "style": {},
            "sections": [
                {
                    "id": "sec_rt",
                    "title": "1.1 回显小节",
                    "style": {},
                    "blocks": [
                        {"id": "src_rt", "type": "source", "linkId": "lk_rt", "title": "回显测试来源", "source": "测试", "link": "https://rt.test/", "text": "第一段内容甲第二段内容乙第三段内容丙", "textHtml": "<p>第一段内容甲</p><p>第二段内容乙</p><p>第三段内容丙</p>", "showSource": False, "style": {}, "blocks": []}
                    ]
                }
            ]
        }
    ],
    "links": [
        {"id": "lk_rt", "keyword": "回显测试来源", "category": "测试", "sourceType": "网页", "source": "测试", "url": "https://rt.test/", "dataMonth": "2026-10", "updateTime": "2026-10-10", "status": "done", "note": "", "comment": "", "prevUrl": "", "prevTime": ""}
    ]
}

b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
print(b64)
