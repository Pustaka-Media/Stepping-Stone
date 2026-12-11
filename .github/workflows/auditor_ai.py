import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

MODEL_ID = "gemini-4-hydrogen"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_ID}:generateContent"


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, text=True, capture_output=True)
    out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    return proc.returncode, out.strip()


def collect_api_keys() -> list[tuple[str, str]]:
    keys: list[tuple[str, str]] = []
    for i in range(1, 16):
        name = f"GEMINI_API_KEY_{i:02d}"
        val = os.environ.get(name, "").strip()
        if val:
            keys.append((name, val))
    fallback = os.environ.get("GEMINI_API_KEY", "").strip()
    if fallback:
        keys.append(("GEMINI_API_KEY", fallback))
    if not keys:
        return []
    start = int(os.environ.get("GITHUB_RUN_NUMBER", "0") or 0) % len(keys)
    return keys[start:] + keys[:start]


def find_target_files() -> list[str]:
    manual = os.environ.get("INPUT_FILE_PATH", "").strip()
    if manual:
        return [manual]
    base_ref = os.environ.get("GITHUB_BASE_REF", "").strip()
    if base_ref:
        rc, out = run_cmd(["git", "diff", "--name-only", f"origin/{base_ref}...HEAD"])
        if rc == 0 and out:
            return [
                f.strip()
                for f in out.splitlines()
                if f.strip().startswith("BLUEPRINT_PRODUKSI_EBOOK/")
                and f.strip().endswith(".md")
                and Path(f.strip()).exists()
            ]
    rc, out = run_cmd(["git", "diff", "--name-only", "HEAD~1", "HEAD"])
    if rc == 0 and out:
        return [
            f.strip()
            for f in out.splitlines()
            if f.strip().startswith("BLUEPRINT_PRODUKSI_EBOOK/")
            and f.strip().endswith(".md")
            and Path(f.strip()).exists()
        ]
    return []


def call_gemini(prompt: str, keys: list[tuple[str, str]]) -> tuple[str, str]:
    last_err = ""
    for key_name, api_key in keys:
        for use_thinking in (True, False):
            gen_cfg: dict = {"temperature": 0.2}
            if use_thinking:
                gen_cfg["thinkingConfig"] = {"thinkingLevel": "high"}
            payload = {
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": gen_cfg,
            }
            req = urllib.request.Request(
                f"{API_URL}?key={api_key}",
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=180) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                candidates = body.get("candidates") or []
                if not candidates:
                    last_err = f"{key_name}: respons kosong ({body})"
                    break
                parts = candidates[0].get("content", {}).get("parts", [])
                text = "\n".join(p.get("text", "") for p in parts if p.get("text"))
                return text.strip(), key_name
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")
                last_err = f"{key_name} HTTP {exc.code}: {err_body[:300]}"
                if exc.code == 400 and use_thinking and "thinking" in err_body.lower():
                    continue
                if exc.code in (429, 403, 503):
                    break
                break
            except Exception as exc:
                last_err = f"{key_name}: {exc}"
                break
    raise RuntimeError(f"Semua API key gagal memanggil {MODEL_ID}. Terakhir: {last_err}")


def post_pr_comment(pr_number: str, body: str) -> None:
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GITHUB_TOKEN", "")
    if not (repo and pr_number and token):
        return
    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"
    req = urllib.request.Request(
        url,
        data=json.dumps({"body": body}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        resp.read()


def main() -> int:
    keys = collect_api_keys()
    if not keys:
        print("ERROR: Tidak ada GEMINI_API_KEY_01..15 yang terpasang di Secrets.", file=sys.stderr)
        return 1
    targets = find_target_files()
    if not targets:
        print("Tidak ada berkas BLUEPRINT_PRODUKSI_EBOOK/*.md yang berubah untuk diaudit.")
        return 0
    panduan = Path("PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md").read_text(encoding="utf-8", errors="replace")
    base_ref = os.environ.get("GITHUB_BASE_REF", "").strip()
    reports: list[str] = []
    for target in targets[:3]:
        rc_py, audit_py_out = run_cmd(
            ["python3", ".github/workflows/audit_blueprint.py", target]
        )
        diff_cmd = (
            ["git", "diff", f"origin/{base_ref}...HEAD", "--", target]
            if base_ref
            else ["git", "diff", "HEAD~1", "HEAD", "--", target]
        )
        _, diff_out = run_cmd(diff_cmd)
        full_text = Path(target).read_text(encoding="utf-8", errors="replace")
        prompt = f"""Anda adalah **Auditor Independen Blueprint Produksi Ebook** (model `{MODEL_ID}`) untuk repositori `Pustaka-Media/Stepping-Stone`.
Gunakan **Bahasa Indonesia penuh** dan audit berkas target berikut secara objektif dan ketat.

### Berkas Target
`{target}`

### 1. Panduan Pembangunan Blueprint (`PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md`)
{panduan}

### 2. Hasil Skrip Audit Mesin (`.github/workflows/audit_blueprint.py`, exit code={rc_py})
```text
{audit_py_out[-4000:]}
```

### 3. Perubahan Terbaru (`git diff`)
```diff
{diff_out[:45000]}
```

### 4. Isi Lengkap Berkas Target
```markdown
{full_text[:220000]}
```

### Tugas Audit Wajib (Tiga Lensa + Kepatuhan Panduan)
Periksa seluruh berkas target berdasarkan:
1. **Lensa 1 — Kebenaran Materi & Contoh Terhitung:** Definisi, notasi, rumus, prosedur, syarat domain/penyebut/radikan, serta verifikasi perhitungan numerik pada `Contoh & latihan`. Laporkan secara spesifik subbab mana yang keliru atau belum memiliki contoh terhitung berjawaban eksplisit.
2. **Lensa 2 — Pengulangan, Tumpang Tindih, & Duplikat:** Pengulangan ide/contoh antar-subbab di dalam berkas maupun rembesan materi ke buku lain dalam rumpun yang sama.
3. **Lensa 3 — Pembahasan Generik & Rujukan Sumber:** Kalimat abstrak tanpa angka nyata/langkah kerja, tanda `—`, atau rujukan sumber yang tidak spesifik/salah subbab.
4. **Kepatuhan Panduan:** 18–24 bab, 5–7 subbab/bab, 8 label Brief berurutan (`Kesalahan umum` opsional di urutan terakhir), serta markup HTML `<details>/<summary>`.

### Format Output Wajib
Awali jawaban persis dengan salah satu baris berikut:
- `PUTUSAN AUDIT: LULUS (SIAP PRODUKSI)`
- `PUTUSAN AUDIT: PERLU REVISI`

Lalu sajikan:
1. Ringkasan skor & status tiga lensa.
2. Daftar temuan spesifik per subbab (jika ada, sertakan kode subbab + cacat + saran perbaikan konkret).
3. Catatan verifikasi sumber utama."""
        review, used_key = call_gemini(prompt, keys)
        section = (
            f"## Audit AI (`{MODEL_ID}` · `{used_key}`) — `{target}`\n\n"
            f"<details><summary>Hasil audit_blueprint.py (exit {rc_py})</summary>\n\n"
            f"```text\n{audit_py_out[-3500:]}\n```\n\n</details>\n\n"
            f"{review}\n"
        )
        reports.append(section)
    final_comment = "\n\n".join(reports)
    pr_number = os.environ.get("PR_NUMBER", "").strip() or os.environ.get("INPUT_PR_NUMBER", "").strip()
    if pr_number:
        post_pr_comment(pr_number, final_comment)
        print(f"Komentar audit berhasil diposting ke PR #{pr_number}.")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write(final_comment + "\n")
    print(final_comment)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
