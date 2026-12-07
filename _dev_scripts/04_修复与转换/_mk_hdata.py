# -*- coding: utf-8 -*-
import json, base64, sys
io = sys.stdout
data = {
    "id": "ch_hdata",
    "title": "第3章 7月煤炭行业发展动向",
    "style": {},
    "sections": [
        {
            "id": "s1_",
            "title": "3.1政策动向",
            "style": {},
            "blocks": [
                {"id": "b1h", "type": "h3", "text": "3.1.1 电力行业动态", "textHtml": None, "style": {}},
                {"id": "b1p", "type": "p", "text": "这是测试正文内容。", "textHtml": None, "style": {}}
            ]
        },
        {
            "id": "s2_",
            "title": "3.2.1 国务院印发《美丽中国建设“十五五”规划》",
            "style": {},
            "blocks": [
                {"id": "n1p", "type": "p", "text": "正文内容：美丽中国建设。", "textHtml": None, "style": {}}
            ]
        }
    ]
}
s = json.dumps(data, ensure_ascii=False)
print("JSON len:", len(s))
b = base64.b64encode(s.encode("utf-8")).decode("ascii")
print("B64:")
print(b)
