# -*- coding: utf-8 -*-
"""T5 自动化回归脚本（静态层）
用法：python regress_static.py
检查：script/style 边界、语法块、关键锚点、tpl 残留、chart CSS、关键函数/样式。
任一 FAIL 以退出码 1 结束。"""
import io, re, subprocess, sys, os, tempfile

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report_workbench.html')
s = io.open(P, encoding='utf-8').read()
lines = s.split('\n')
fails = []
passes = []

def check(name, ok, detail=''):
    if ok:
        passes.append(name)
    else:
        fails.append((name, detail))

def count_tag(pat):
    return len(re.findall(pat, s))

# 1. style/script 边界配对（script 排除 JS 字符串字面量内的 '<script> 等）
check('style 标签配对', count_tag(r'<style>') == count_tag(r'</style>'),
      'open=%d close=%d' % (count_tag(r'<style>'), count_tag(r'</style>')))
script_open = len(re.findall(r"(?<!['\"])<script\b", s))
script_close = len(re.findall(r"(?<!['\"])</script>", s))
check('script 标签配对', script_open == script_close, 'open=%d close=%d' % (script_open, script_close))

# 2. 关键 HTML 锚点
for anchor in ['id="preview"', 'id="toc-nav"', 'id="preview-panel"', 'id="editor-panel"',
               'id="sidebar-left"', 'id="module-report"', 'id="module-chart"',
               'id="chart-showcase-grid"', 'id="chart-insert-modal"', 'id="report-link-modal"']:
    check('anchor ' + anchor, s.count(anchor) == 1, 'count=%d' % s.count(anchor))

# 2b. 已清理死组件/死函数必须不存在（v2.51 起）
for dead in ['id="template-manager-modal"', 'id="find-replace-modal"', 'function openTemplateManager(',
             'function closeTemplateManager(', 'function openFindReplace(', 'function closeFindReplace(']:
    check('dead-removed ' + dead, s.count(dead) == 0, 'count=%d' % s.count(dead))

# 3. tpl 死代码残留（先剔除内嵌 data: URI 的 base64 串，避免随机字符误命中）
_s_no_data = re.sub(r'data:[^"\'\s)]+', '', s)
tpl_hits = re.findall(r'\btpl[A-Za-z0-9_]*\b', _s_no_data)
check('tpl 零残留', len(tpl_hits) == 0, '残留=%s' % sorted(set(tpl_hits))[:10])

# 4. 关键函数存在
for fn in ['renderPreview', 'buildPaginatedBody', 'renderEditor', 'renderTocNav', 'reportExportWord',
           'reportOpenLinkLibrary', 'reportAuditNumbers', 'reportCleanEmptyBlocks', 'reportJumpToReportBlock',
           'undo', 'redo', 'pushHistory', 'exportTrackingExcel', 'switchModule',
           'chartRenderShowcase', 'chartBuildOption', 'chartCellEdit', 'chartCopyChartPng',
           'chartInsertToReport', 'chartDoInsertReport', 'chartSaveDebounced', 'chartCleanCell',
           'chartExpandMerged', 'chartPeriodKey']:
    check('func ' + fn, re.search(r'function\s+' + fn + r'\b', s) is not None or re.search(r'\b' + fn + r'\s*=\s*function', s) is not None)

# 5. chart CSS 关键规则文本（防止整块样式缺失）
for css_rule in ['.chart-toolbar{display:flex', '.chart-list-layout{display:flex', '.chart-editor-bottom{display:flex',
                 '.chart-showcase-grid{display:grid', '.chart-cell-invalid', '.chart-insert-modal{position:fixed']:
    check('css ' + css_rule[:40], css_rule in s)

# 6. 关键库引用
for lib in ['echarts.min.js', 'quill.min.js', 'quill.snow.min.css', 'docx.umd.js', 'html2canvas.min.js']:
    check('lib ' + lib, lib in s)

# 7. 语法检查（script 块 node --check，含 src 块空体跳过）
scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
ok_blocks = 0
for i, body in enumerate(scripts):
    # 跳过库/短 script（含 src 的块无内联体）
    body = body.strip()
    if not body or len(body) < 8:
        ok_blocks += 1
        continue
    if 'window.__CDN_FAILED' in body[:60] or body.startswith('window.__'):
        ok_blocks += 1
        continue
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(body)
        tmp = f.name
    try:
        r = subprocess.run(['node', '--check', tmp], capture_output=True, text=True, timeout=30)
        if r.returncode == 0:
            ok_blocks += 1
        else:
            check('script 块 #%d' % i, False, (r.stderr or r.stdout)[:200])
    except Exception as e:
        check('script 块 #%d' % i, False, str(e)[:200])
    finally:
        os.unlink(tmp)
check('script 语法块全过', ok_blocks >= 8, 'ok=%d total=%d' % (ok_blocks, len(scripts)))

# 8. 期号与图表数据 key
check('图表存储 key', 'ReportWorkbench_Chart_v1' in s)
check('报告存储 key', 'STORAGE_KEY' in s)

# 9. v2.58.10.155 数据界面手动单位字段 + 排名话术锚点
check('单位输入框 chart-unit', 'id="chart-unit"' in s)
check('单位失焦保存 chartSaveUnit', 'function chartSaveUnit(' in s)
check('it.unit 优先来源', 'it.unit != null' in s)
check('排名引导语 chartRankLead', 'function chartRankLead(' in s)
check('话术「排名第一的是」', '排名第一的是' in s)
check('话术「当期值」', '当期值' in s)

print('===== 回归静态检查 =====')
print('PASS: %d  FAIL: %d' % (len(passes), len(fails)))
for n in passes:
    print('  [PASS]', n)
for n, d in fails:
    print('  [FAIL]', n, '|', d)
sys.exit(1 if fails else 0)
