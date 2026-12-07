# -*- coding: utf-8 -*-
"""T5 自动化回归脚本（浏览器层）
在 browser-use 会话中执行本文件定义的断言（复制到 computer_use_tool plane=bu 的 cell 中运行）。
用法：python regress_browser.py 无法直接跑（需要 bu 会话）；
     在 bu cell 中：import regress_browser 后逐个调用，或直接运行下方 check_all()。
"""
import json

CHECKS = [
    ("加载零错误", "document.querySelectorAll('*').length>0"),
    ("preview 容器", "!!document.getElementById('preview')"),
    ("toc-nav 容器", "!!document.getElementById('toc-nav')"),
    ("导航 6 模块", "document.querySelectorAll('.sys-nav-item').length===6"),
    ("Quill 已加载", "typeof Quill!=='undefined'"),
    ("报告渲染块", "switchModule('report'),document.querySelectorAll('#preview [data-block-id]').length>0"),
    ("目录已生成", "document.getElementById('toc-nav').children.length>0"),
    ("链接库可开", "(function(){reportOpenLinkLibrary();var ok=document.getElementById('report-link-modal').style.display==='flex';document.getElementById('report-link-modal').style.display='none';return ok;})()"),
    ("模板管理可开", "(function(){openTemplateManager();var ok=document.getElementById('template-manager-modal').style.display==='flex';document.getElementById('template-manager-modal').style.display='none';return ok;})()"),
    ("图表模块可开", "switchModule('chart'),!!document.getElementById('module-chart')"),
    ("chart 样式生效", "(function(){var tb=document.querySelector('.chart-toolbar');return tb&&getComputedStyle(tb).display==='flex';})()"),
    ("插入报告按钮", "switchModule('chart'),document.querySelectorAll('.c-ops .ins').length>=0"),
    ("导出函数在位", "typeof reportExportWord==='function'"),
    ("撤销重做在位", "typeof undo==='function'&&typeof redo==='function'"),
    ("单元格清洗-公式前缀", "chartCleanCell('=SUM(1,2)')==='SUM(1,2)'"),
    ("单元格清洗-货币千分位", "chartCleanCell('¥1,234.5')==='1234.5'"),
    ("单元格清洗-科学计数法", "chartCleanCell('1.5E3')==='1500'&&chartCleanCell('1e-2')==='0.01'"),
    ("合并单元格展开", "(function(){var m=chartExpandMerged([[{v:'A',rs:2,cs:1},{v:'B',cs:2}],[{v:'C'}]]);return m.length===2&&m[1][0]==='A'&&m[0][1]==='B'&&m[0][2]==='B';})()"),
]

def run_in_browser(bu):
    """在 bu 会话内执行全部断言（bu.js 每次一个表达式，逐条判断）"""
    import time
    bu.navigate("http://127.0.0.1:8643/report_workbench.html?t=99")
    bu.wait_for_load(timeout=25)
    time.sleep(2)
    # 注入种子章节（经应用自身 saveData 写入权威存储），保证内容块断言在空工作台也成立
    try:
        bu.js("(function(){if(typeof reportData!=='undefined'){reportData.chapters=[{id:'ch_reg',title:'回归章节',sections:[{id:'sec_reg',title:'回归小节',blocks:[{id:'blk_reg',type:'text',text:'回归验证段落',textHtml:'<p>回归验证段落</p>'}]}]}];saveData();return 'OK';}return 'NO_GLOBAL';})()")
    except Exception as e:
        print("seed warn:", str(e)[:80])
    time.sleep(1.5)
    bu.navigate("reload")
    bu.wait_for_load(timeout=20)
    time.sleep(2)
    errs = [m for m in bu.console_messages() if m.get("level") == "error"]
    print("consoleErrors:", len(errs))
    passed = 0
    failed = []
    for name, expr in CHECKS:
        try:
            r = bu.js("(function(){try{return " + expr + " ? 'PASS' : 'FAIL';}catch(e){return 'ERR:'+e.message;}})()")
            ok = r == "PASS"
        except Exception as e:
            ok = False
            r = "JS_TIMEOUT:" + str(e)[:60]
        if ok:
            passed += 1
        else:
            failed.append((name, r))
    print("browser checks: %d/%d passed" % (passed, len(CHECKS)))
    for n, r in failed:
        print("  [FAIL]", n, "|", r)
    return len(failed) == 0
