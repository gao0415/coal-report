# -*- coding: utf-8 -*-
import io, re
p = r'F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html'
s = io.open(p, encoding='utf-8').read()
s = s.replace('<div class="sys-version">v2.23</div>', '<div class="sys-version">v2.24</div>')
s = s.replace('COAL INDUSTRY REPORT WORKBENCH · v2.23', 'COAL INDUSTRY REPORT WORKBENCH · v2.24')
s = s.replace('煤炭行业标杆中心 · 报告工作台 v2.23', '煤炭行业标杆中心 · 报告工作台 v2.24')
s = s.replace('最后更新：2026年10月9日 · v2.23', '最后更新：2026年10月9日 · v2.24')
s = s.replace('煤炭行业月度报告工作台 v2.23 是面向煤炭研究团队', '煤炭行业月度报告工作台 v2.24 是面向煤炭研究团队')
io.open(p, 'w', encoding='utf-8').write(s)
print('version updated')
print('remaining v2.23 literal:', len(re.findall(r'v2\.23', s)))
