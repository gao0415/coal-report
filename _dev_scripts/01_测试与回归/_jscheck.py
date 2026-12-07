import re, subprocess, sys, tempfile, os

p = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html"
html = open(p, encoding="utf-8").read()

# 抽取无 src 的内联 <script> 块
blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, flags=re.S | re.I)
print("inline script blocks:", len(blocks))
js = "\n;\n".join(blocks)

tmp = os.path.join(tempfile.gettempdir(), "_wb_check.js")
open(tmp, "w", encoding="utf-8").write(js)

r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("EXIT:", r.returncode)
if r.stderr:
    print("STDERR:")
    print(r.stderr[:4000])
if r.stdout:
    print("STDOUT:", r.stdout[:1000])
