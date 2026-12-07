# -*- coding: utf-8 -*-
"""煤炭工作台 HTTP 服务（禁用缓存，确保浏览器每次刷新都拿到最新页面）"""
import http.server
import os
import socketserver
import sys

PORT = 8643
# 以脚本所在目录为服务根目录（随包迁移自动适配，不再硬编码路径）
DIR = os.path.dirname(os.path.abspath(__file__))

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)
    def end_headers(self):
        # 所有资源禁用缓存，避免浏览器滞留旧页面
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True

with Server(('127.0.0.1', PORT), NoCacheHandler) as httpd:
    print('NO_CACHE_SERVER on', PORT, file=sys.stderr)
    httpd.serve_forever()
