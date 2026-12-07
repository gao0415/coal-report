# -*- coding: utf-8 -*-
# 过程脚本：收紧统计字段口径——basic 合计/均值/极值仅视角数据可用；环比/同比均值保留2位小数
import io, sys

p = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html"
with io.open(p, "r", encoding="utf-8") as f:
    s = f.read()

pairs = [
    ("key: 'sum', label: '合计', group: 'basic', fn: function (ctx) { const rows = chartStatRows(ctx);",
     "key: 'sum', label: '合计', group: 'basic', fn: function (ctx) { if (!ctx.d) return { ok: false, text: '—' }; const rows = chartStatRows(ctx);"),
    ("key: 'avg', label: '均值', group: 'basic', fn: function (ctx) { const rows = chartStatRows(ctx);",
     "key: 'avg', label: '均值', group: 'basic', fn: function (ctx) { if (!ctx.d) return { ok: false, text: '—' }; const rows = chartStatRows(ctx);"),
    ("key: 'max', label: '最高项', group: 'basic', fn: function (ctx) { const rows = chartStatRows(ctx); const r = chartArgMax(rows, function (x) { return x.val; });",
     "key: 'max', label: '最高项', group: 'basic', fn: function (ctx) { if (!ctx.d) return { ok: false, text: '—' }; const rows = chartStatRows(ctx); const r = chartArgMax(rows, function (x) { return x.val; });"),
    ("key: 'min', label: '最低项', group: 'basic', fn: function (ctx) { const rows = chartStatRows(ctx); const r = chartArgMin(rows, function (x) { return x.val; });",
     "key: 'min', label: '最低项', group: 'basic', fn: function (ctx) { if (!ctx.d) return { ok: false, text: '—' }; const rows = chartStatRows(ctx); const r = chartArgMin(rows, function (x) { return x.val; });"),
    ("const a = chartNumAvg(rows.map(function (r) { return r.mom; })); return { ok: a != null, text: a != null ? chartPctTxt(a) : '—' };",
     "const a = chartNumAvg(rows.map(function (r) { return r.mom; })); return { ok: a != null, text: a != null ? chartPctTxt(Math.round(a * 100) / 100) : '—' };"),
    ("const a = chartNumAvg(rows.map(function (r) { return r.yoy; })); return { ok: a != null, text: a != null ? chartPctTxt(a) : '—' };",
     "const a = chartNumAvg(rows.map(function (r) { return r.yoy; })); return { ok: a != null, text: a != null ? chartPctTxt(Math.round(a * 100) / 100) : '—' };"),
]

for i, (old, new) in enumerate(pairs, 1):
    c = s.count(old)
    if c != 1:
        print("PAIR %d count=%d (expected 1) -> ABORT" % (i, c))
        sys.exit(1)
    s = s.replace(old, new)

with io.open(p, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK replaced", len(pairs), "pairs")
