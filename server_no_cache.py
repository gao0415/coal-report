# -*- coding: utf-8 -*-
"""煤炭工作台 HTTP 服务（禁用缓存 + 坚果云自动备份 API）"""
import http.server
import os
import socketserver
import sys
import json
import glob
import time
import datetime
import subprocess
import threading

PORT = 8643
# 以脚本所在目录为服务根目录（随包迁移自动适配，不再硬编码路径）
DIR = os.path.dirname(os.path.abspath(__file__))

# === 坚果云自动备份配置 ===
NUTSTORE_DIR = r'C:\Users\st\Nutstore\1\我的坚果云\工作台自动备份'
NUTSTORE_EXE_GLOB = r'C:\Program Files\Nutstore\bin-*\NutstoreClient.exe'
KEEP_RECENT = 10        # 保留最近 N 份时间戳快照
KEEP_DAILY_DAYS = 30    # 每日快照保留天数
CREATE_NO_WINDOW = 0x08000000
DETACHED_PROCESS = 0x00000008
_rotate_lock = threading.Lock()


def _nutstore_running():
    """检测坚果云客户端主进程是否运行"""
    try:
        out = subprocess.check_output(
            ['tasklist', '/FI', 'IMAGENAME eq NutstoreClient.exe'],
            creationflags=CREATE_NO_WINDOW, timeout=6
        )
        return b'NutstoreClient.exe' in out
    except Exception:
        return False


def _find_nutstore_exe():
    """动态定位坚果云主程序（兼容版本目录升级）"""
    exes = glob.glob(NUTSTORE_EXE_GLOB)
    if not exes:
        return None
    return max(exes, key=os.path.getmtime)


def _sync_status():
    exe = _find_nutstore_exe()
    return {
        'ok': True,
        'running': _nutstore_running(),
        'exe': exe,
        'backupDir': NUTSTORE_DIR,
        'backupDirReady': os.path.isdir(NUTSTORE_DIR) or os.path.isdir(os.path.dirname(NUTSTORE_DIR)),
    }


def _sync_start(wait_seconds=25):
    """启动坚果云客户端并等待就绪（最多 wait_seconds 秒）"""
    if _nutstore_running():
        return {'ok': True, 'running': True, 'msg': 'already running'}
    exe = _find_nutstore_exe()
    if not exe:
        return {'ok': False, 'running': False, 'msg': '未找到坚果云客户端程序，请检查安装'}
    try:
        subprocess.Popen([exe], creationflags=DETACHED_PROCESS | CREATE_NO_WINDOW, close_fds=True)
    except Exception as e:
        return {'ok': False, 'running': False, 'msg': '启动失败：%s' % e}
    for _ in range(wait_seconds):
        time.sleep(1)
        if _nutstore_running():
            return {'ok': True, 'running': True, 'msg': 'started'}
    return {'ok': False, 'running': False, 'msg': '已发出启动指令，但客户端未在 %d 秒内就绪，请手动启动并登录' % wait_seconds}


def _rotate_snapshots():
    """滚动清理：时间戳快照保留最近 KEEP_RECENT 份，每日快照保留 KEEP_DAILY_DAYS 天"""
    try:
        files = glob.glob(os.path.join(NUTSTORE_DIR, '工作台自动备份_????????_??????.json'))
        files.sort(key=os.path.getmtime, reverse=True)
        for old in files[KEEP_RECENT:]:
            try:
                os.remove(old)
            except Exception:
                pass
        cutoff = datetime.date.today() - datetime.timedelta(days=KEEP_DAILY_DAYS)
        daily = glob.glob(os.path.join(NUTSTORE_DIR, '工作台自动备份_每日_????????.json'))
        for f in daily:
            try:
                ds = os.path.basename(f)[-12:-5]
                if datetime.datetime.strptime(ds, '%Y%m%d').date() < cutoff:
                    os.remove(f)
            except Exception:
                pass
    except Exception:
        pass


def _autosave(body):
    """接收前端推送的瘦身报告 JSON，原子写入坚果云同步目录"""
    try:
        payload = json.loads(body.decode('utf-8'))
    except Exception as e:
        return {'ok': False, 'msg': '无效 JSON：%s' % e}
    try:
        os.makedirs(NUTSTORE_DIR, exist_ok=True)
        now = datetime.datetime.now()
        text = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))

        # 1) 固定"最新"文件（原子写，便于快速恢复）
        tmp = os.path.join(NUTSTORE_DIR, '_autosave_tmp.json')
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        latest = os.path.join(NUTSTORE_DIR, '工作台自动备份_最新.json')
        os.replace(tmp, latest)

        # 2) 时间戳快照（防误覆盖）
        snapshot = os.path.join(NUTSTORE_DIR, '工作台自动备份_%s.json' % now.strftime('%Y%m%d_%H%M%S'))
        with open(snapshot, 'w', encoding='utf-8') as f:
            f.write(text)

        # 3) 当日快照（每天一份，长期保留）
        daily = os.path.join(NUTSTORE_DIR, '工作台自动备份_每日_%s.json' % now.strftime('%Y%m%d'))
        if not os.path.exists(daily):
            with open(daily, 'w', encoding='utf-8') as f:
                f.write(text)

        with _rotate_lock:
            _rotate_snapshots()

        return {
            'ok': True,
            'file': os.path.basename(latest),
            'time': now.strftime('%H:%M:%S'),
            'size': len(text.encode('utf-8')),
        }
    except Exception as e:
        return {'ok': False, 'msg': '写入失败：%s' % e}


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)

    def end_headers(self):
        # 所有资源禁用缓存，避免浏览器滞留旧页面
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def _send_json(self, obj, status=200):
        body = json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith('/api/sync/status'):
            self._send_json(_sync_status())
            return
        super().do_GET()

    def do_POST(self):
        if self.path.startswith('/api/sync/status'):
            self._send_json(_sync_status())
        elif self.path.startswith('/api/sync/start'):
            self._send_json(_sync_start())
        elif self.path.startswith('/api/autosave'):
            try:
                n = int(self.headers.get('Content-Length', '0'))
            except Exception:
                n = 0
            if n <= 0 or n > 60 * 1024 * 1024:
                self._send_json({'ok': False, 'msg': '请求体为空或过大'}, 400)
                return
            self._send_json(_autosave(self.rfile.read(n)))
        else:
            self.send_error(404)

    def log_message(self, fmt, *args):
        # 静默静态资源日志，API 调用保留
        if '/api/' in (self.path or ''):
            super().log_message(fmt, *args)


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


with Server(('127.0.0.1', PORT), NoCacheHandler) as httpd:
    print('NO_CACHE_SERVER on %d | 坚果云自动备份目录: %s' % (PORT, NUTSTORE_DIR), file=sys.stderr)
    httpd.serve_forever()
