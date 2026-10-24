#!/usr/bin/env python3
"""Alat Kendali Resmi Arena Agent AI <-> Termux Lokal n8n via GitHub Private Refs.

Arsitektur Komunikasi (Zero-Drive, Zero-Repo-Pollution, Zero-Secret-In-Git):
  Arena Agent AI  --(gh api git/refs/meta/termux-cmd)-->  GitHub Private Repo
  Arena Agent AI  <-(gh api git/refs/meta/termux-res)--   Daemon `konek-arena` (Termux)
                                                                 |
                                                                 v
                                                   Server Lokal n8n (127.0.0.1:5678)
                                                   + Database SQLite Lokal Termux

PENTING:
  1. Pastikan Operator telah menyalakan `konek-arena` di Termux sebelum menjalankan perintah.
  2. DILARANG KERAS menulis ekspor workflow mentah ke direktori teracak Git. Simpan selalu di `/tmp/`.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Dict

REPO_SLUG = "pusakamediaid-dotcom/Stepping-Stone"
CMD_REF = "meta/termux-cmd"
RES_REF = "meta/termux-res"
DEFAULT_WORKFLOW_ID = "kcu1SebtD8IyoOr6"


def _gh_api(args: list[str], stdin_text: str | None = None) -> str:
    proc = subprocess.run(
        ["gh", "api", *args],
        input=stdin_text,
        text=True,
        capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Perintah gh api gagal ({proc.returncode}): {proc.stderr.strip()}")
    return proc.stdout


def _create_blob(text_content: str) -> str:
    payload = json.dumps({"content": text_content, "encoding": "utf-8"})
    return _gh_api([f"repos/{REPO_SLUG}/git/blobs", "-X", "POST", "--input", "-", "--jq", ".sha"], payload).strip()


def _set_ref(ref_short: str, blob_sha: str) -> None:
    try:
        _gh_api([f"repos/{REPO_SLUG}/git/refs/{ref_short}", "-X", "PATCH", "-f", f"sha={blob_sha}", "-F", "force=true"])
    except RuntimeError:
        _gh_api([f"repos/{REPO_SLUG}/git/refs", "-X", "POST", "-f", f"ref=refs/{ref_short}", "-f", f"sha={blob_sha}"])


def _read_ref_json(ref_short: str) -> Dict[str, Any]:
    sha = _gh_api(["-H", "Cache-Control: no-cache", f"repos/{REPO_SLUG}/git/ref/{ref_short}", "--jq", ".object.sha"]).strip()
    raw = _gh_api([f"repos/{REPO_SLUG}/git/blobs/{sha}", "-H", "Accept: application/vnd.github.raw"])
    return json.loads(raw)


def send_command(mode: str, payload: Dict[str, Any], wait_seconds: int = 30) -> Dict[str, Any]:
    req_id = f"arena_{uuid.uuid4().hex[:10]}"
    cmd_body: Dict[str, Any] = {"req_id": req_id, "mode": mode, **payload}
    cmd_sha = _create_blob(json.dumps(cmd_body, ensure_ascii=False, indent=2))
    _set_ref(CMD_REF, cmd_sha)

    deadline = time.time() + wait_seconds
    try:
        while time.time() < deadline:
            time.sleep(1.5)
            res = _read_ref_json(RES_REF)
            if res.get("req_id") == req_id:
                return res
    finally:
        # Selalu kembalikan antrean ke IDLE agar CPU & baterai Termux tetap 0%.
        idle_sha = _create_blob('{"req_id": "IDLE"}')
        _set_ref(CMD_REF, idle_sha)

    raise TimeoutError(
        f"Termux belum merespons dalam {wait_seconds} detik. "
        "Pastikan Operator sudah mengetik `konek-arena` di Termux HP!"
    )


REMOTE_HELPER_PRELUDE = r'''
import json, os, sqlite3, subprocess, urllib.request, urllib.error

DB_candidates = [
    '/data/data/com.termux/files/usr/var/lib/proot-distro/containers/ubuntu/rootfs/root/.n8n/database.sqlite',
    os.path.expanduser('~/.n8n/database.sqlite'),
]
DB_PATH = next((p for p in DB_candidates if os.path.isfile(p)), DB_candidates[0])

def get_api_key():
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute("SELECT apiKey FROM user_api_keys WHERE audience='public-api' LIMIT 1").fetchone()
    conn.close()
    if not row:
        raise RuntimeError('API Key lokal n8n belum ditemukan di user_api_keys.')
    return row[0]

def n8n_req(method, path, body=None, timeout=60):
    api_key = get_api_key()
    data = json.dumps(body, ensure_ascii=False).encode('utf-8') if body is not None else None
    req = urllib.request.Request(
        f'http://127.0.0.1:5678/api/v1{path}',
        data=data,
        headers={'X-N8N-API-KEY': api_key, 'Content-Type': 'application/json'},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        txt = r.read().decode('utf-8', errors='replace')
        return r.status, (json.loads(txt) if txt else {})
'''


def cmd_status(args: argparse.Namespace) -> None:
    code = REMOTE_HELPER_PRELUDE + r'''
health_ok = False
try:
    with urllib.request.urlopen('http://127.0.0.1:5678/healthz', timeout=5) as r:
        health_ok = (r.status == 200)
except Exception:
    health_ok = False

wfs = []
if health_ok:
    _, data = n8n_req('GET', '/workflows?limit=25')
    wfs = [{'id': w['id'], 'name': w['name'], 'active': w['active'], 'updatedAt': w.get('updatedAt')} for w in data.get('data', [])]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
execs = [dict(r) for r in conn.execute(
    'SELECT id, workflowId, mode, status, finished, startedAt, stoppedAt FROM execution_entity ORDER BY id DESC LIMIT 8'
).fetchall()]
conn.close()

repo_dir = os.environ.get('STEPPING_STONE_DIR', os.path.expanduser('~/Stepping-Stone'))
branch = subprocess.run(['git', '-C', repo_dir, 'rev-parse', '--abbrev-ref', 'HEAD'], text=True, capture_output=True).stdout.strip()
head = subprocess.run(['git', '-C', repo_dir, 'rev-parse', '--short', 'HEAD'], text=True, capture_output=True).stdout.strip()

print(json.dumps({
    'termux_bridge': 'CONNECTED_VIA_GITHUB',
    'n8n_server_up': health_ok,
    'form_url': 'http://localhost:5678/form/pabrik-buku',
    'webhook_url': 'http://localhost:5678/webhook/produksi-buku',
    'local_repo': {'path': repo_dir, 'branch': branch, 'head': head},
    'workflows': wfs,
    'recent_executions': execs,
}, ensure_ascii=False, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 30}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    print(res["stdout"].strip())


def cmd_logs(args: argparse.Namespace) -> None:
    code = REMOTE_HELPER_PRELUDE + f'''
conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
if {args.exec_id!r} is not None:
    rows = [dict(r) for r in conn.execute(
        'SELECT e.id, e.workflowId, e.mode, e.status, e.finished, e.startedAt, e.stoppedAt, d.data '
        'FROM execution_entity e LEFT JOIN execution_data d ON e.id = d.executionId WHERE e.id = ?',
        ({args.exec_id!r},)
    ).fetchall()]
else:
    rows = [dict(r) for r in conn.execute(
        'SELECT e.id, e.workflowId, e.mode, e.status, e.finished, e.startedAt, e.stoppedAt, substr(d.data, -3000) AS tail_data '
        'FROM execution_entity e LEFT JOIN execution_data d ON e.id = d.executionId ORDER BY e.id DESC LIMIT ?',
        ({args.limit},)
    ).fetchall()]
conn.close()
print(json.dumps(rows, ensure_ascii=False, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 30}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    print(res["stdout"].strip())


def cmd_get_workflow(args: argparse.Namespace) -> None:
    out_path = os.path.abspath(args.out)
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if out_path.startswith(repo_root + os.sep) and not out_path.startswith(os.path.dirname(os.path.abspath(__file__))):
        raise SystemExit("KEAMANAN: Simpan ekspor workflow ke `/tmp/...` agar tidak pernah ter-commit ke Git!")
    code = REMOTE_HELPER_PRELUDE + f'''
_, wf = n8n_req('GET', '/workflows/{args.id}')
print(json.dumps(wf, ensure_ascii=False, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 30}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(res["stdout"])
    print(f"Workflow {args.id} berhasil diunduh ke {out_path} ({len(res['stdout'])} byte).")


def cmd_push_workflow(args: argparse.Namespace) -> None:
    wf_raw = json.loads(open(args.file, "r", encoding="utf-8").read())
    body = {
        "name": wf_raw["name"],
        "nodes": wf_raw["nodes"],
        "connections": wf_raw["connections"],
        "settings": wf_raw.get("settings") or {"executionOrder": "v1"},
    }
    code = REMOTE_HELPER_PRELUDE + f'''
body = json.loads({json.dumps(json.dumps(body, ensure_ascii=True))})
try:
    n8n_req('POST', '/workflows/{args.id}/deactivate', {{}})
except Exception:
    pass
put_st, updated = n8n_req('PUT', '/workflows/{args.id}', body)
act_st, act_res = n8n_req('POST', '/workflows/{args.id}/activate', {{}})
with open('Workflow_Mesin_Buku_Otonom_V1.json', 'w', encoding='utf-8') as f:
    json.dump(updated, f, ensure_ascii=False, indent=2)
print(json.dumps({{'put_status': put_st, 'activate_status': act_st, 'active': act_res.get('active'), 'name': updated.get('name')}}, ensure_ascii=False, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 45}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    print(res["stdout"].strip())


def cmd_sync_repo(args: argparse.Namespace) -> None:
    code = r'''
import json, os, subprocess
repo = os.environ.get('STEPPING_STONE_DIR', os.path.expanduser('~/Stepping-Stone'))
subprocess.run(['git', '-C', repo, 'fetch', '--all', '--prune'], check=True)
if ''' + repr(args.branch) + r''':
    subprocess.run(['git', '-C', repo, 'checkout', ''' + repr(args.branch) + r'''], check=True)
    subprocess.run(['git', '-C', repo, 'reset', '--hard', 'origin/' + ''' + repr(args.branch) + r'''], check=True)
else:
    subprocess.run(['git', '-C', repo, 'pull', '--ff-only'], check=False)
head = subprocess.run(['git', '-C', repo, 'log', '-n', '1', '--oneline'], text=True, capture_output=True).stdout.strip()
print(json.dumps({'repo': repo, 'latest_commit': head}, ensure_ascii=False, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 60}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    print(res["stdout"].strip())


def cmd_test_bab(args: argparse.Namespace) -> None:
    code = f'''
import json, subprocess, time
payload = json.dumps({{
    'blueprint_path': {args.blueprint!r},
    'mulai_bab': {args.mulai},
    'sampai_bab': {args.sampai},
}})
subprocess.Popen(
    [
        'python3', '-c',
        "import urllib.request, sys\\n"
        "req = urllib.request.Request(sys.argv[1], data=sys.argv[2].encode(), headers={{'Content-Type':'application/json'}}, method='POST')\\n"
        "urllib.request.urlopen(req, timeout=3600).read()\\n",
        'http://127.0.0.1:5678/webhook/produksi-buku', payload
    ],
    stdin=subprocess.DEVNULL,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    close_fds=True,
    start_new_session=True,
)
time.sleep(3)
print(json.dumps({{'triggered': True, 'blueprint': {args.blueprint!r}, 'mulai_bab': {args.mulai}, 'sampai_bab': {args.sampai}}}, indent=2))
'''
    res = send_command("python", {"code": code, "timeout": 20}, wait_seconds=args.wait)
    if not res.get("ok"):
        sys.stderr.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
        sys.exit(1)
    print(res["stdout"].strip())


def cmd_exec_python(args: argparse.Namespace) -> None:
    res = send_command("python", {"code": args.code, "timeout": args.timeout}, wait_seconds=max(args.wait, args.timeout + 10))
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res.get("ok"):
        sys.exit(1)


AUTOSTART_DIR = Path(__file__).resolve().parent / "autostart"

AUTOSTART_PAYLOAD = r'''
import base64, json, os, subprocess, time, urllib.request

B64 = __B64__
CEK = __CEK__

HOME = os.path.expanduser('~')
ENG = HOME + '/.n8n-pusaka-sync'
os.makedirs(ENG, exist_ok=True)
os.makedirs(HOME + '/.termux/boot', exist_ok=True)

target = {
    'start_n8n': '/data/data/com.termux/files/usr/bin/start-n8n',
    'watchdog': ENG + '/watchdog_n8n.sh',
    'boot': HOME + '/.termux/boot/start-n8n',
    'cek': '/data/data/com.termux/files/usr/bin/cek-n8n',
}
for k, p in target.items():
    open(p, 'wb').write(base64.b64decode(B64[k]))
    os.chmod(p, 0o755)

br = HOME + '/.bashrc'
isi = open(br, encoding='utf-8', errors='replace').read() if os.path.exists(br) else ''
hook = (
    "\n# === PUSAKA: otomatis hidupkan n8n & mesin lokal saat Termux dibuka ===\n"
    "if [ -x /data/data/com.termux/files/usr/bin/start-n8n ]; then\n"
    "  ( /data/data/com.termux/files/usr/bin/start-n8n >/dev/null 2>&1 & ) >/dev/null 2>&1\n"
    "fi\n"
    "# === akhir blok PUSAKA ===\n"
)
if 'blok PUSAKA' not in isi:
    with open(br, 'a', encoding='utf-8') as f:
        f.write(hook)

out = {
    'berkas_autostart': {k: os.path.getsize(p) for k, p in target.items()},
    'hook_bashrc': 'blok PUSAKA' in (isi + hook),
    'aplikasi_termux_boot': os.path.isdir('/data/data/com.termux.boot'),
}

if not CEK:
    r = subprocess.run(['sh', target['start_n8n']], capture_output=True, text=True, timeout=180)
    out['start_n8n_returncode'] = r.returncode
    out['start_n8n_keluaran'] = (r.stdout or '').strip()[-200:]
    out['start_n8n_galat'] = (r.stderr or '').strip()[-300:]
    time.sleep(6)


def health(url):
    try:
        with urllib.request.urlopen(url, timeout=6) as resp:
            return resp.status
    except Exception:
        return 'MATI'


out['n8n_5678'] = health('http://127.0.0.1:5678/healthz')
out['engine_5688'] = health('http://127.0.0.1:5688/health')
ps = subprocess.run(['ps', '-eo', 'pid,ppid,args'], capture_output=True, text=True, timeout=30).stdout
out['proses'] = [
    ' '.join(l.strip().split(None, 2)[:2])
    for l in ps.splitlines()
    if ('watchdog_n8n.sh' in l or 'exec n8n start' in l or 'pusaka_local_engine.py' in l)
    and 'python3 -c' not in l
][:10]
print(json.dumps(out, ensure_ascii=False, indent=2))
'''


def cmd_autostart(args: argparse.Namespace) -> None:
    """Pasang & hidupkan sistem autostart n8n 24/7 di HP (start-n8n + watchdog + Termux:Boot)."""
    import base64

    peta = {
        "start_n8n": AUTOSTART_DIR / "start-n8n.sh",
        "watchdog": AUTOSTART_DIR / "watchdog_n8n.sh",
        "boot": AUTOSTART_DIR / "boot-start-n8n.sh",
        "cek": AUTOSTART_DIR / "cek-n8n.sh",
    }
    hilang = [str(p) for p in peta.values() if not p.is_file()]
    if hilang:
        print("Berkas template autostart tidak ditemukan: " + ", ".join(hilang))
        sys.exit(1)

    b64 = {k: base64.b64encode(p.read_bytes()).decode() for k, p in peta.items()}
    kode = AUTOSTART_PAYLOAD.replace("__B64__", json.dumps(b64)).replace(
        "__CEK__", "True" if args.cek else "False"
    )
    res = send_command("python", {"code": kode, "timeout": 240}, wait_seconds=max(args.wait, 250))
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res.get("ok"):
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI Kendali Arena Agent AI <-> Termux Lokal n8n via GitHub")
    parser.add_argument("--wait", type=int, default=25, help="Batas tunggu respons Termux dalam detik (default: 25)")
    sub = parser.add_subparsers(dest="subcmd", required=True)

    p_st = sub.add_parser("status", help="Periksa koneksi Termux, kesehatan server n8n, daftar workflow, & 8 eksekusi terakhir")
    p_st.set_defaults(func=cmd_status)

    p_lg = sub.add_parser("logs", help="Periksa log eksekusi / error detail dari SQLite n8n")
    p_lg.add_argument("--limit", type=int, default=5, help="Jumlah eksekusi terakhir (default: 5)")
    p_lg.add_argument("--exec-id", type=int, default=None, help="ID eksekusi spesifik untuk inspeksi penuh")
    p_lg.set_defaults(func=cmd_logs)

    p_get = sub.add_parser("get-workflow", help="Unduh JSON workflow aktif dari n8n Termux ke /tmp")
    p_get.add_argument("--id", default=DEFAULT_WORKFLOW_ID, help=f"ID workflow (default: {DEFAULT_WORKFLOW_ID})")
    p_get.add_argument("--out", default="/tmp/n8n_workflow_current.json", help="Path output sementara di /tmp")
    p_get.set_defaults(func=cmd_get_workflow)

    p_push = sub.add_parser("push-workflow", help="Unggah, simpan, & aktifkan pembaruan JSON workflow ke n8n Termux")
    p_push.add_argument("--id", default=DEFAULT_WORKFLOW_ID, help=f"ID workflow (default: {DEFAULT_WORKFLOW_ID})")
    p_push.add_argument("--file", required=True, help="Path berkas JSON workflow yang telah diperbarui")
    p_push.set_defaults(func=cmd_push_workflow)

    p_sync = sub.add_parser("sync-repo", help="Sinkronkan clone ~/Stepping-Stone di Termux HP Operator")
    p_sync.add_argument("--branch", default="", help="Opsional: pindah & reset ke branch tertentu")
    p_sync.set_defaults(func=cmd_sync_repo)

    p_test = sub.add_parser("test-bab", help="Picu produksi bab ebook secara asinkron di n8n Termux")
    p_test.add_argument("--blueprint", required=True, help="Contoh: 'Aljabar Elementer/Blueprint Buku 01.md'")
    p_test.add_argument("--mulai", type=int, default=1, help="Nomor bab awal")
    p_test.add_argument("--sampai", type=int, default=1, help="Nomor bab akhir")
    p_test.set_defaults(func=cmd_test_bab)

    p_as = sub.add_parser("autostart", help="Pasang & hidupkan autostart n8n 24/7 (start-n8n + watchdog + Termux:Boot)")
    p_as.add_argument("--cek", action="store_true", help="Hanya periksa status autostart tanpa mengubah/menyalakan apa pun")
    p_as.set_defaults(func=cmd_autostart)

    p_py = sub.add_parser("exec-python", help="Jalankan skrip inspeksi/otomasi Python kustom langsung di Termux")
    p_py.add_argument("--code", required=True, help="Kode Python yang dieksekusi di Termux")
    p_py.add_argument("--timeout", type=int, default=60, help="Batas waktu eksekusi skrip di Termux")
    p_py.set_defaults(func=cmd_exec_python)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
