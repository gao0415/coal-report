# -*- coding: utf-8 -*-
import json, base64
data = {
    "id": "ch_news_test",
    "title": "第3章 8月煤炭行业发展动向",
    "style": {},
    "sections": [
        {
            "id": "sec_31", "title": "3.1政策动向", "style": {},
            "blocks": [
                {"id": "n1h", "type": "h3", "text": "3.1.1 《工业绿色低碳发展“十五五”规划》发布", "textHtml": None, "style": {}},
                {"id": "n1p", "type": "p", "text": "工业和信息化部7月31日对外发布《工业绿色低碳发展“十五五”规划》。", "textHtml": None, "style": {}}
            ]
        },
        {
            "id": "sec_32", "title": "3.2行业资讯", "style": {},
            "blocks": [
                {"id": "n2h", "type": "h3", "text": "3.2.1 26家上市煤企集中发布半年报", "textHtml": None, "style": {}},
                {"id": "n2p", "type": "p", "text": "今年上半年，中国神华、兖矿能源等企业盈利空间扩大。", "textHtml": None, "style": {}}
            ]
        },
        {"id": "sec_33", "title": "3.3新锐观点", "style": {}, "blocks": []}
    ]
}
s = json.dumps(data, ensure_ascii=False)
print(base64.b64encode(s.encode("utf-8")).decode("ascii"))
