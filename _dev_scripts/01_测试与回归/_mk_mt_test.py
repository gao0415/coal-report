# -*- coding: utf-8 -*-
# 生成「新建月份配置弹框+标题月份替换」bu 测试数据
import json, base64

data = {
    "chapters": [
        {
            "id": "ch_mt_test",
            "title": "第1章8月国内宏观环境分析",
            "style": {},
            "sections": [
                {
                    "id": "sec_mt",
                    "title": "5.3 重点煤炭企业1～8月产量分析",
                    "style": {},
                    "blocks": [
                        {"id": "h3m", "type": "h3", "text": "8月煤炭产量创新高", "textHtml": None, "style": {}},
                        {"id": "pm", "type": "p", "text": "8月份，规模以上工业增加值同比实际增长5.2%，增速比上月加快0.1个百分点。", "textHtml": "<p>8月份，规模以上工业增加值同比实际增长5.2%，增速比上月加快0.1个百分点。</p>", "style": {}},
                        {"id": "pm2", "type": "p", "text": "2026年8月全国煤炭产量数据发布。", "textHtml": "<p>2026年8月全国煤炭产量数据发布。</p>", "style": {}}
                    ]
                }
            ]
        }
    ],
    "links": [],
    "cover": {"issue": "14", "year": "2026", "month": "9", "period": "2026年9月"}
}

b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode("utf-8")).decode("ascii")
print(b64)
