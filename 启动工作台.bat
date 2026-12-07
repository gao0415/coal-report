@echo off
chcp 65001 >nul
title 煤炭行业报告工作台

:: 切换到脚本所在目录（关键：双击时工作目录可能不对）
cd /d "%~dp0"

echo ========================================
echo   煤炭行业报告工作台 正在启动...
echo   工作目录: %cd%
echo ========================================
echo.

:: 检查 Python（优先用 py 启动器，其次 python）
where py >nul 2>&1
if not errorlevel 1 (
    set "PYCMD=py -3"
) else (
    where python >nul 2>&1
    if not errorlevel 1 (
        set "PYCMD=python"
    ) else (
        echo [错误] 未检测到 Python，请先安装 Python 3
        echo 下载地址: https://www.python.org/downloads/
        echo.
        ping -n 3600 127.0.0.1 >nul
        exit /b 1
    )
)

:: 验证 Python 实际可用
%PYCMD% --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python 命令异常，请确认已正确安装并加入 PATH
    ping -n 3600 127.0.0.1 >nul
    exit /b 1
)

echo [OK] Python 已就绪
echo.

:: 检查端口是否被占用（仅匹配 LISTENING，避免 TIME_WAIT 误判）
netstat -ano | findstr ":8643" | findstr "LISTENING" >nul 2>&1
if not errorlevel 1 (
    echo [提示] 端口 8643 已被占用，工作台可能已在运行
    echo 正在直接打开浏览器...
    echo.
    explorer "http://127.0.0.1:8643/report_workbench.html"
    ping -n 3600 127.0.0.1 >nul
    exit /b 0
)

echo 启动服务器...
echo 关闭此窗口即可停止服务（若服务已在后台，此窗口关闭不影响）
echo.

:: v2.58.10.1：先后台启动服务器，再等待端口就绪后打开浏览器
:: （此前先开浏览器再启服务器，浏览器打开时服务未就绪，导致显示“无法访问此网站”）
if exist server_no_cache.py (
    start "" /b %PYCMD% server_no_cache.py
) else (
    start "" /b %PYCMD% -m http.server 8643 --bind 127.0.0.1
)

echo 等待服务就绪...
set /a WAITCNT=0
:waitloop
ping -n 2 127.0.0.1 >nul
netstat -ano | findstr ":8643" | findstr "LISTENING" >nul 2>&1
if not errorlevel 1 goto ready
set /a WAITCNT+=1
if %WAITCNT% GEQ 20 (
    echo [错误] 服务启动超时，请检查 Python 环境与 server_no_cache.py
    echo 可尝试手动运行：python server_no_cache.py
    ping -n 3600 127.0.0.1 >nul
    exit /b 1
)
goto waitloop
:ready

echo [OK] 服务已就绪，正在打开浏览器...
explorer "http://127.0.0.1:8643/report_workbench.html"

:: 保持窗口显示状态（关闭窗口不影响已在后台运行的服务器）
ping -n 3600 127.0.0.1 >nul
