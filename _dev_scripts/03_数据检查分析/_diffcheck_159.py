# -*- coding: utf-8 -*-
import difflib, re, sys

base = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\_backup\report_workbench_v2.58.10.148_改前备份_编辑仍旧数据_20261104.html"
cur  = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html"

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().splitlines()

a, b = read(base), read(cur)
diff = list(difflib.unified_diff(a, b, lineterm="", n=0))
plus = [ln[1:] for ln in diff if ln.startswith("+") and not ln.startswith("+++")]
minus = [ln[1:] for ln in diff if ln.startswith("-") and not ln.startswith("---")]

print("=== CHANGED LINES: plus=%d minus=%d ===" % (len(plus), len(minus)))
for ln in minus:
    print("-", ln.strip()[:160])
for ln in plus:
    print("+", ln.strip()[:160])

# 锁定非回归：图例配色 / 取色函数在两版必须逐字相同
def block(text, anchor, end_marker):
    i = text.find(anchor)
    j = text.find(end_marker, i)
    return text[i:j] if i >= 0 and j >= 0 else None

ta, tb = read(base), read(cur)
sa, sb = "\n".join(a), "\n".join(b)

checks = {
    "biz_10_palette": "biz: ['#5B8DEF', '#F0994F', '#E6C23E', '#74C078', '#4CC3C0', '#9B8EC4', '#D4718A', '#B0895B', '#86A84B', '#6E7FA8']",
    "palette_extra":  "const CHART_PALETTE_EXTRA = ['#D4718A', '#B0895B', '#86A84B', '#6E7FA8', '#C95F5F', '#9AA7B0'];",
    "fixed_mom_color": "mkSeries('环比',",
    "fixed_yoy_color": "mkSeries('同比',",
}
print("\n=== LOCKED LEGEND/COLOR NON-REGRESSION (identical in backup vs current) ===")
for name, frag in checks.items():
    print("%-16s backup=%s current=%s same=%s" % (
        name, frag in sa, frag in sb, (frag in sa) == (frag in sb) and (frag in sa)))

# chartPalette / chartSeriesColor 函数体逐字一致
for fn in ["function chartPalette(", "function chartSeriesColor("]:
    ba = block(sa, fn, "\n}")
    bb = block(sb, fn, "\n}")
    print("%-28s identical=%s" % (fn, ba == bb and ba is not None))

# 版本号出现次数（仅两处显示版本应从148->149；历史注释 147/148 不动）
print("\n148 visible-version leftovers in current:",
      len(re.findall(r"sys-version\">v2\.58\.10\.148|WORKBENCH · v2\.58\.10\.148", sb)))
print("149 visible-version in current:",
      len(re.findall(r"sys-version\">v2\.58\.10\.149|WORKBENCH · v2\.58\.10\.149", sb)))
