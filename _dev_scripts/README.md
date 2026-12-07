# 开发工具脚本归档（2026-12-07）

根目录原有 32 个一次性开发/诊断脚本，已按功能分类归档至此，根目录仅保留运行时必须的 `server_no_cache.py`。

## 分类说明

| 目录 | 数量 | 内容 |
|---|---|---|
| `01_测试与回归/` | 9 | `_mk_*_test.py`（测试数据构造）、`regress_browser.py` / `regress_static.py`（回归）、`_jscheck.py`（JS 语法检查） |
| `02_PDF解析提取/` | 6 | `extract_p4.py`、`extract_pdf_{body,more,styles,titles,toc}.py`（PDF 结构/正文/样式提取） |
| `03_数据检查分析/` | 11 | `_analyze_months.py`、`_diffcheck_159.py`、`_inspect_ch3.py`、`analyze_*`、`check_*`、`parse_json_top.py`、`see_block_order.py` |
| `04_修复与转换/` | 6 | `_fix_stat_*`、`_mk_hdata.py`、`bump_version.py`、`convert_json_to_workbench.py`、`fix_newsrc.py` |

## 回溯说明

- 这些脚本均为**开发期一次性工具**，非运行时依赖。已核查：
  - 启动链路（`启动工作台.bat` / `.vbs` / `server_no_cache.py`）仅引用 `server_no_cache.py`
  - 脚本之间无互相 import / 调用
  - HTML/MD 文档中的提及均为历史报告叙述文字，非运行时引用
- 如需使用归档脚本：`python _dev_scripts/<分类>/<脚本名>.py`，注意部分脚本内可能含旧版硬编码路径（历史文档中已记录此问题），使用前需按当前路径调整。
- 归档前的完整文件清单见 `.workbuddy/memory/2026-12-07.md`。

## 注意

- 历史报告（`煤炭工作台_诊断与优化建议_20261008.html` 等）中提到的 `regress_static.py` 等脚本路径，现应指向本目录对应子目录。
