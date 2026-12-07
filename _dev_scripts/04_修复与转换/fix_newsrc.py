import io

path = r"F:\煤炭工作台_开发包_20260923_0958\煤炭工作台_开发包_20260923_0958\report_workbench.html"
with io.open(path, encoding='utf-8') as f:
    lines = f.readlines()

# 11212 行（1-based）= lines[11211]，属于 fillNewsInfo（src 未定义）
target = lines[11211]
assert 'const showSrc = src ? (src.showSource !== false) : true;' in target, 'line mismatch: ' + repr(target[:120])
lines[11211] = '  const showSrc = nw.showSource !== false;\n'

with io.open(path, 'w', encoding='utf-8', newline='') as f:
    f.writelines(lines)

print('DONE ->', lines[11211].strip())
