# -*- coding: utf-8 -*-
# 分析 9 月版报告结构：cover + 章节/节标题中的月份规律
import json, re

p = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\backups\sep2026_reportData_restored.json"
with open(p, "r", encoding="utf-8") as f:
    data = json.load(f)

rd = data.get("data", {}).get("reportData", data) if "data" in data else data
if "reportData" in rd:
    rd = rd["reportData"]

cov = rd.get("cover", {})
print("=== cover ===")
print("year:", cov.get("year"), "month:", cov.get("month"), "issue:", cov.get("issue"), "period:", cov.get("period"))

print("\n=== 含月份字样的标题（章节/节） ===")
for ch in rd.get("chapters", []):
    t = ch.get("title", "")
    if re.search(r"\d+月|月", t):
        print("CH:", t)
    for s in ch.get("sections", []):
        st = s.get("title", "")
        if re.search(r"\d+月", st):
            print("  SEC:", st)

print("\n=== 块标题（h3/h4/text）含月份 ===")
cnt = 0
for ch in rd.get("chapters", []):
    for s in ch.get("sections", []):
        for b in s.get("blocks", []):
            txt = b.get("text", "") or b.get("title", "") or ""
            if re.search(r"\d+月", txt):
                cnt += 1
                if cnt <= 8:
                    print("  BLK:", b.get("type"), "|", txt[:50])
print("块标题含月份总数:", cnt)

print("\n=== 新闻标题（h3+news）含月份 ===")
nc = 0
for ch in rd.get("chapters", []):
    for s in ch.get("sections", []):
        for b in s.get("blocks", []):
            if b.get("type") == "h3" and b.get("news"):
                t = b.get("text", "")
                if re.search(r"\d+月", t):
                    nc += 1
                    if nc <= 8:
                        print("  NEWS:", t[:50])
print("新闻标题含月份总数:", nc)
