# -*- coding: utf-8 -*-
# 过程脚本：数值型统计字段仅宽表(同量纲多主体 wide)可用；长表(多异量纲指标 long)禁止合计/均值/极值/涨跌幅混算
import io, sys

p = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html"
with io.open(p, "r", encoding="utf-8") as f:
    s = f.read()

g = "if (!ctx.d) return { ok: false, text: '—' };"
period = ("key: 'period', label: '基准期', group: 'basic', fn: function (ctx) { " + g +
          " const n = ctx.d.base && ctx.d.base.name;")
if s.count(period) != 1:
    print("period anchor count=%d -> ABORT" % s.count(period)); sys.exit(1)
s = s.replace(period, "key: 'period', label: '基准期', group: 'basic', fn: function (ctx) { __PGUARD__ const n = ctx.d.base && ctx.d.base.name;")

rest = s.count(g)
if rest != 18:
    print("numeric guard count=%d expected 18 -> ABORT" % rest); sys.exit(1)
s = s.replace(g, "if (!ctx.d || ctx.d.layout !== 'wide') return { ok: false, text: '—' };")
s = s.replace("__PGUARD__", g)

with io.open(p, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK: numeric-wide guards=18, period kept as d-guard")
