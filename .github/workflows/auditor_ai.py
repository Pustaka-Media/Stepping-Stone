import json
import os
import re
import subprocess
import sys
import time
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
    "gemini-2.5-pro",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
]

NO_TEMPERATURE_MODELS = {
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite",
}

NO_THINKING_LEVEL_MODELS = {
    "gemini-2.5-pro",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
}

EXCLUDED_MODEL_SUBSTRINGS = (
    "embedding",
    "imagen",
    "veo",
    "lyria",
    "aqa",
    "tts",
    "audio",
    "transcribe",
    "omni",
    "nano-banana",
    "robotics",
    "computer-use",
    "deep-research",
    "gemma",
    "-image",
    "-live",
    "customtools",
)


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, text=True, capture_output=True)
    out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    return proc.returncode, out.strip()


def load_secrets_map() -> dict[str, str]:
    merged: dict[str, str] = {}
    raw_json = os.environ.get("SECRETS_JSON", "").strip()
    if raw_json:
        try:
            parsed = json.loads(raw_json)
            if isinstance(parsed, dict):
                for k, v in parsed.items():
                    if isinstance(v, str) and v.strip():
                        merged[k.strip()] = v.strip()
        except json.JSONDecodeError:
            pass
    for k, v in os.environ.items():
        if v and v.strip():
            merged[k.strip()] = v.strip()
    return merged


def collect_api_keys() -> list[tuple[str, str]]:
    """Kumpulkan GEMINI_API_KEY_01..74 (atau varian angka) dan rotasi otomatis setiap sesi."""
    secrets_map = load_secrets_map()
    numbered: dict[int, tuple[str, str]] = {}

    for i in range(1, 75):
        for candidate_name in (f"GEMINI_API_KEY_{i:02d}", f"GEMINI_API_KEY_{i}"):
            val = secrets_map.get(candidate_name, "").strip()
            if val:
                numbered[i] = (f"GEMINI_API_KEY_{i:02d}", val)
                break

    for k, val in sorted(secrets_map.items()):
        m = re.fullmatch(r"GEMINI_API_KEY_0*([1-9][0-9]*)", k, flags=re.IGNORECASE)
        if m:
            idx = int(m.group(1))
            if 1 <= idx <= 74 and idx not in numbered:
                numbered[idx] = (f"GEMINI_API_KEY_{idx:02d}", val)

    keys: list[tuple[str, str]] = []
    seen_values: set[str] = set()
    dup_count = 0
    for idx in sorted(numbered):
        name, val = numbered[idx]
        if val in seen_values:
            dup_count += 1
            continue
        seen_values.add(val)
        keys.append((name, val))

    fallback = secrets_map.get("GEMINI_API_KEY", "").strip()
    if fallback:
        if fallback in seen_values:
            dup_count += 1
        else:
            seen_values.add(fallback)
            keys.append(("GEMINI_API_KEY", fallback))

    if dup_count:
        print(f"[INFO] Deduplikasi key: {dup_count} secret bernilai duplikat dilewati.", file=sys.stderr)

    if not keys:
        return []

    run_num = int(os.environ.get("GITHUB_RUN_NUMBER", "1") or 1)
    run_attempt = int(os.environ.get("GITHUB_RUN_ATTEMPT", "1") or 1)
    # Rotasi deterministik round-robin berbasis GITHUB_RUN_NUMBER agar sesi paralel
    # mulai dari slot key berbeda tanpa saling tabrakan; retry juga bergeser maju.
    start_idx = (run_num - 1 + (run_attempt - 1) * 7) % len(keys)
    rotated = keys[start_idx:] + keys[:start_idx]
    print(
        f"[INFO] Slot round-robin: run #{run_num} (attempt {run_attempt}) -> "
        f"indeks {start_idx + 1}/{len(keys)} ({rotated[0][0]})"
    )
    return rotated


def model_capability_score(model_id: str) -> tuple[int, int, int, int]:
    """Skor kapabilitas model untuk mengurutkan model terbaik yang tersedia dari API."""
    low = model_id.lower()
    m = re.search(r"gemini-(\d+)(?:\.(\d+))?", low)
    major = int(m.group(1)) if m else 0
    minor = int(m.group(2)) if (m and m.group(2)) else 0

    if "ultra" in low or "hydrogen" in low:
        tier = 50
    elif "pro" in low:
        tier = 40
    elif "flash-lite" in low:
        tier = 20
    elif "flash" in low:
        tier = 30
    else:
        tier = 10

    stability = 0 if ("exp" in low or "preview" in low or "latest" in low) else 1
    priority_bonus = (len(MODEL_PRIORITY) - MODEL_PRIORITY.index(low)) if low in MODEL_PRIORITY else 0
    return (major * 100 + minor * 10, tier, stability, priority_bonus)


def discover_available_models(keys: list[tuple[str, str]]) -> list[str]:
    """Cek endpoint /v1beta/models dengan key aktif untuk memilih model terbaik yang tersedia."""
    for key_name, api_key in keys[:5]:
        url = f"https://generativelanguage.googleapis.com/v1beta/models?pageSize=200&key={api_key}"
        req = urllib.request.Request(url, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            raw_models = payload.get("models") or []
            supported: list[str] = []
            for item in raw_models:
                methods = item.get("supportedGenerationMethods") or []
                if "generateContent" not in methods:
                    continue
                full_name = item.get("name", "")
                mid = full_name.split("/")[-1].strip()
                low = mid.lower()
                if not low.startswith("gemini-"):
                    continue
                if any(bad in low for bad in EXCLUDED_MODEL_SUBSTRINGS):
                    continue
                supported.append(mid)

            if supported:
                ordered = sorted(set(supported), key=model_capability_score, reverse=True)
                for m in MODEL_PRIORITY:
                    if m not in ordered:
                        ordered.append(m)
                print(f"Auto-discovery via {key_name} menemukan {len(ordered)} model aktif: {ordered[:8]}")
                return ordered
        except Exception as exc:
            print(f"[INFO] Gagal cek daftar model via {key_name}: {exc}", file=sys.stderr)
            continue
    return list(MODEL_PRIORITY)


def resolve_models(keys: list[tuple[str, str]]) -> list[str]:
    choice = (os.environ.get("INPUT_MODEL", "") or "auto").strip().lower()
    if choice and choice != "auto":
        return [choice]
    return discover_available_models(keys)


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
        cfg["thinkingConfig"] = {"thinkingLevel": "medium"}
    return cfg


def call_gemini(prompt: str, keys: list[tuple[str, str]], models: list[str]) -> tuple[str, str, str]:
    """
    Coba model terbaik terlebih dahulu; jika key aktif terkena limit/403/404/503,
    otomatis rotasi ke key berikutnya (01..74) dengan jeda cooldown TPM/RPM
    sebelum turun ke model cadangan.
    """
    last_err = ""
    key_cooldown_until: dict[str, float] = {}
    # Blacklist kuota harian (RPD / PerDay) per-(model_id, key_name):
    # tidak di-reset pada pass ke-2, namun key tetap boleh dipakai di model lain.
    daily_exhausted: set[tuple[str, str]] = set()
    skip_models: set[str] = set()

    for pass_idx, pass_models in enumerate((models, MODEL_PRIORITY)):
        if pass_idx == 1:
            print(
                f"[INFO] Menunggu 10 detik agar kuota TPM/RPM per-menit pulih sebelum pass ke-2 "
                f"({len(daily_exhausted)} pasangan model/key tetap di-blacklist RPD)...",
                file=sys.stderr,
            )
            time.sleep(10.0)
            key_cooldown_until.clear()

        for model_id in pass_models:
            if model_id in skip_models:
                continue
            api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent"
            thinking_modes = (False,) if model_id in NO_THINKING_LEVEL_MODELS else (True, False)
            model_not_found_count = 0
            model_zero_quota_count = 0

            for key_name, api_key in keys:
                if (model_id, key_name) in daily_exhausted:
                    continue
                now = time.time()
                if now < key_cooldown_until.get(key_name, 0.0):
                    continue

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
                        with urllib.request.urlopen(req, timeout=110) as resp:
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
                        if exc.code == 404:
                            model_not_found_count += 1
                        elif exc.code == 429:
                            if "limit: 0" in err_body or '"quotaValue": "0"' in err_body:
                                model_zero_quota_count += 1
                            else:
                                low_err = err_body.lower()
                                if "perday" in low_err or "requestsperday" in low_err:
                                    daily_exhausted.add((model_id, key_name))
                                else:
                                    m_delay = re.search(r'"retryDelay"\s*:\s*"(\d+)s"', err_body)
                                    delay_sec = min(float(m_delay.group(1)) if m_delay else 15.0, 25.0)
                                    key_cooldown_until[key_name] = time.time() + delay_sec
                            time.sleep(0.15)
                        elif exc.code == 503:
                            time.sleep(0.3)
                        break
                    except Exception as exc:
                        last_err = f"{model_id}/{key_name}: {exc}"
                        break

                if model_not_found_count >= 3:
                    print(
                        f"[INFO] Model {model_id} tidak tersedia (404 pada 3 key), beralih ke model berikutnya.",
                        file=sys.stderr,
                    )
                    skip_models.add(model_id)
                    break

                if model_zero_quota_count >= 3:
                    print(
                        f"[INFO] Model {model_id} memiliki kuota 0 (limit: 0 pada 3 key), beralih ke model berikutnya.",
                        file=sys.stderr,
                    )
                    skip_models.add(model_id)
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
        print("ERROR: Tidak ada GEMINI_API_KEY_01..74 yang terpasang di Secrets.", file=sys.stderr)
        return 1
    models = resolve_models(keys)
    print(f"Sesi rotasi key aktif: {len(keys)} key terdeteksi, mulai dari {keys[0][0]}. Prioritas model: {models[:6]}")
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
        diff_note = f"\n[Catatan: diff dipangkas ke 8.000 karakter dari {len(diff_out)} karakter untuk menghemat kuota TPM; isi lengkap tersedia di Bagian 4.]" if len(diff_out) > 8000 else ""
        trunc_note = f"\n[PERINGATAN: Berkas berukuran {len(full_text)} karakter, melebihi batas 280.000 karakter dan terpotong.]" if len(full_text) > 280000 else ""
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
{diff_out[:8000]}
```{diff_note}

### 4. Isi Lengkap Berkas Target
```markdown
{full_text[:280000]}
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
