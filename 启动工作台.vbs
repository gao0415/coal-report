' Coal Workbench launcher (v2)
' ASCII-only content: works regardless of code page.
Option Explicit
Dim ws, fso, base, exec, line, portOpen, i, exec2, open2
Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
base = fso.GetParentFolderName(WScript.ScriptFullName)
ws.CurrentDirectory = base

Function IsPortOpen()
    Dim e, l, o
    o = False
    Set e = ws.Exec("cmd /c netstat -ano | findstr :8643 | findstr LISTENING")
    Do While Not e.StdOut.AtEndOfStream
        l = e.StdOut.ReadLine()
        If InStr(l, "LISTENING") > 0 Then o = True
    Loop
    IsPortOpen = o
End Function

If IsPortOpen() Then
    ' Server already running: just open the browser
    ws.Run "explorer http://127.0.0.1:8643/report_workbench.html", 1, False
Else
    ' Start server in a hidden console (no window flash)
    ' Fix 2026-12-07: py launcher missing after OS reinstall, use python directly
    ws.Run "cmd /c python server_no_cache.py", 0, False
    ' Wait up to 20s for the port
    For i = 1 To 20
        WScript.Sleep 1000
        If IsPortOpen() Then Exit For
    Next
    ws.Run "explorer http://127.0.0.1:8643/report_workbench.html", 1, False
End If
