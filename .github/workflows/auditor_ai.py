import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ALLOWED_DOMAIN_DIRS = {
    "01. MATEMATIKA",
    "02. TEKNIK MESIN",
    "03. FISIKA",
    "04. KELISTRIKAN",
    "05. KEDOKTERAN DAN ILMU KESEHATAN",
    "06. BIOLOGI",
    "07. KIMIA",
    "08. ILMU KOMPUTER",
    "09. ILMU LINGKUNGAN",
    "10. TEKNIK SIPIL",
    "11. PENDIDIKAN",
    "12. PSIKOLOGI",
}

MODEL_PRIORITY = [
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash-lite",
]

NO_TEMPERATURE_MODELS = {
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite",
}

NO_THINKING_LEVEL_MODELS = {
    "gemini-2.5-flash-lite",
}


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, text=True, capture_output=True)
    out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    return proc.returncode, out.strip()


def collect_api_keys() -> list[tuple[str, str]]:
    keys: list[tuple[str, str]] = []
    for i in range(1, 55):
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


def resolve_models() -> list[str]:
    choice = (os.environ.get("INPUT_MODEL", "") or "auto").strip().lower()
    if choice in MODEL_PRIORITY:
        return [choice]
    return list(MODEL_PRIORITY)


def get_diff_range() -> tuple[str, str]:
    before = os.environ.get("GITHUB_BEFORE", "").strip()
    sha = os.environ.get("GITHUB_SHA", "").strip() or "HEAD"
    if before and set(before) != {"0"}:
        return before, sha
    return "HEAD~1", "HEAD"


def is_allowed_target(raw_path: str) -> bool:
    """Hanya menerima blueprint Markdown pada salah satu dari dua belas folder Bidang 01–12 yang terdaftar."""
    candidate = Path(raw_path)
    if candidate.is_absolute() or candidate.suffix.lower() != ".md":
        return False
    try:
        resolved = candidate.resolve(strict=True)
        relative = resolved.relative_to(Path.cwd().resolve())
    except (OSError, ValueError):
        return False
    parts = relative.parts
    return (
        len(parts) >= 3
        and parts[0] == "BLUEPRINT_PRODUKSI_EBOOK"
        and parts[1] in ALLOWED_DOMAIN_DIRS
        and resolved.is_file()
    )


def find_target_files() -> list[str]:
    manual = os.environ.get("INPUT_FILE_PATH", "").strip()
    if manual:
        if not is_allowed_target(manual):
            raise ValueError(
                "Target manual ditolak. Auditor hanya menerima berkas .md "
                "di salah satu folder Bidang 01–12 dalam BLUEPRINT_PRODUKSI_EBOOK/."
            )
        return [Path(manual).as_posix()]
    if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        raise ValueError("workflow_dispatch wajib menyertakan input file_path yang valid.")

    base_ref, head_ref = get_diff_range()
    rc, out = run_cmd(["git", "diff", "--name-only", base_ref, head_ref])
    if rc != 0:
        raise RuntimeError(f"Gagal menentukan berkas berubah ({base_ref}..{head_ref}): {out}")
    targets = []
    for line in out.splitlines():
        candidate = line.strip()
        if candidate and is_allowed_target(candidate):
            targets.append(Path(candidate).as_posix())
    return sorted(set(targets))


def build_generation_config(model_id: str, use_thinking: bool) -> dict:
    cfg: dict = {}
    if model_id not in NO_TEMPERATURE_MODELS:
        cfg["temperature"] = 0.2
    if use_thinking and model_id not in NO_THINKING_LEVEL_MODELS:
        cfg["thinkingConfig"] = {"thinkingLevel": "high"}
    return cfg


def call_gemini(prompt: str, keys: list[tuple[str, str]], models: list[str]) -> tuple[str, str, str]:
    last_err = ""
    for model_id in models:
        api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent"
        thinking_modes = (False,) if model_id in NO_THINKING_LEVEL_MODELS else (True, False)
        for key_name, api_key in keys:
            for use_thinking in thinking_modes:
                gen_cfg = build_generation_config(model_id, use_thinking)
                payload: dict = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
                if gen_cfg:
                    payload["generationConfig"] = gen_cfg
                req = urllib.request.Request(
                    f"{api_url}?key={api_key}",
                    data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                try:
                    with urllib.request.urlopen(req, timeout=180) as resp:
                        body = json.loads(resp.read().decode("utf-8"))
                    candidates = body.get("candidates") or []
                    if not candidates:
                        last_err = f"{model_id}/{key_name}: respons kosong ({body})"
                        break
                    parts = candidates[0].get("content", {}).get("parts", [])
                    text = "\n".join(p.get("text", "") for p in parts if p.get("text"))
                    return text.strip(), key_name, model_id
                except urllib.error.HTTPError as exc:
                    err_body = exc.read().decode("utf-8", errors="replace")
                    last_err = f"{model_id}/{key_name} HTTP {exc.code}: {err_body[:300]}"
                    if exc.code == 400 and use_thinking and "thinking" in err_body.lower():
                        continue
                    if exc.code in (429, 403, 503):
                        break
                    break
                except Exception as exc:
                    last_err = f"{model_id}/{key_name}: {exc}"
                    break
        print(f"[PERINGATAN] Semua API key gagal untuk model {model_id}. Terakhir: {last_err}", file=sys.stderr)
    raise RuntimeError(f"Semua model ({', '.join(models)}) dan semua API key gagal. Terakhir: {last_err}")


def post_commit_comment(sha: str, body: str) -> None:
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GITHUB_TOKEN", "")
    if not (repo and sha and token):
        return
    url = f"https://api.github.com/repos/{repo}/commits/{sha}/comments"
    req = urllib.request.Request(
        url,
        data=json.dumps({"body": body[:65000]}).encode("utf-8"),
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
        print("ERROR: Tidak ada GEMINI_API_KEY_01..54 yang terpasang di Secrets.", file=sys.stderr)
        return 1
    models = resolve_models()
    print(f"Urutan rotasi key ({len(keys)} key, mulai dari {keys[0][0]}), prioritas model: {models}")
    try:
        targets = find_target_files()
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"ERROR validasi target Auditor: {exc}", file=sys.stderr)
        return 1
    if not targets:
        print(
            "ERROR: Tidak ada target Bidang 01–12 yang valid untuk diaudit. "
            "Eksekusi ditolak agar kondisi kosong tidak dianggap LULUS.",
            file=sys.stderr,
        )
        return 1
    panduan_path = Path("PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md")
    if not panduan_path.is_file():
        print(f"ERROR: Panduan audit tidak ditemukan: {panduan_path}", file=sys.stderr)
        return 1
    panduan = panduan_path.read_text(encoding="utf-8", errors="replace")
    reports: list[str] = []
    audit_failed = False
    for idx, target in enumerate(targets):
        file_keys = keys[idx % len(keys):] + keys[:idx % len(keys)]
        rc_py, audit_py_out = run_cmd([
            "python3", ".github/workflows/audit_blueprint.py", target,
            "--gerbang", "--config", ".github/workflows/audit_rules.json",
        ])
        base_ref, head_ref = get_diff_range()
        diff_rc, diff_out = run_cmd(["git", "diff", base_ref, head_ref, "--", target])
        if diff_rc != 0:
            raise RuntimeError(f"Gagal membaca diff untuk {target}: {diff_out}")
        if rc_py != 0:
            audit_failed = True
            print(f"[GAGAL] Audit mesin menolak {target} (exit {rc_py}).", file=sys.stderr)
        if not audit_py_out.strip():
            audit_failed = True
            audit_py_out = "ERROR: audit_blueprint.py tidak menghasilkan laporan."
        full_text = Path(target).read_text(encoding="utf-8", errors="replace")
        trunc_note = f"\n[PERINGATAN: Berkas berukuran {len(full_text)} karakter, melebihi batas 400.000 karakter dan terpotong.]" if len(full_text) > 400000 else ""
        prompt = f"""Anda adalah **Auditor Independen Blueprint Produksi Ebook** untuk repositori `Pustaka-Media/Stepping-Stone`.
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
{diff_out[:100000]}
```

### 4. Isi Lengkap Berkas Target
```markdown
{full_text[:400000]}
```{trunc_note}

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
        review, used_key, used_model = call_gemini(prompt, file_keys, models)
        first_line = review.splitlines()[0].strip() if review.splitlines() else ""
        valid_pass = "PUTUSAN AUDIT: LULUS (SIAP PRODUKSI)"
        valid_revise = "PUTUSAN AUDIT: PERLU REVISI"
        if first_line not in {valid_pass, valid_revise}:
            audit_failed = True
            review = (
                "PUTUSAN AUDIT: PERLU REVISI\n\n"
                "ERROR VALIDASI OUTPUT: Auditor AI tidak mengawali laporan dengan "
                "putusan yang diwajibkan. Respons asli disertakan untuk pemeriksaan.\n\n"
                + (review or "[Respons AI kosong]")
            )
            print(f"[GAGAL] Format putusan AI tidak valid untuk {target}.", file=sys.stderr)
        elif first_line == valid_revise:
            audit_failed = True
        section = (
            f"## Audit AI (`{used_model}` · `{used_key}`) — `{target}`\n\n"
            f"<details><summary>Hasil audit_blueprint.py (exit {rc_py})</summary>\n\n"
            f"```text\n{audit_py_out[-3500:]}\n```\n\n</details>\n\n"
            f"{review}\n"
        )
        reports.append(section)
    final_report = "\n\n".join(reports)
    sha = os.environ.get("GITHUB_SHA", "").strip()
    if sha:
        post_commit_comment(sha, final_report)
        print(f"Komentar audit berhasil diposting ke commit {sha[:7]}.")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write(final_report + "\n")
    print(final_report)
    if audit_failed:
        print(
            "AUDIT GAGAL: setidaknya satu target ditolak oleh audit mesin/AI "
            "atau menghasilkan keluaran yang tidak valid.",
            file=sys.stderr,
        )
        return 1
    print(f"AUDIT LULUS: {len(targets)} berkas Blueprint dari Bidang 01–12 telah diaudit dan seluruh putusan AI LULUS.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
