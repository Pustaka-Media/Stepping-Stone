# Status Sesi Aktif Executor — Branch `arena/6cbb81ed-stepping-stone`

## 1. Identitas Sesi, Pemulihan Cabang, dan Sinkronisasi Penutupan Aljabar (PR #21)

- **Repository:** `pusakamediaid-dotcom/Stepping-Stone`
- **Branch sesi aktif:** `arena/6cbb81ed-stepping-stone`
- **Catatan pemulihan Pasal 39 D.6:** Penunjuk HEAD lokal yang sempat mundur ke `108d994` akibat pembangunan ulang sandbox telah diverifikasi per blob (`1313/1313` blob identik dengan `15c1851`), dipulihkan ke `origin/arena/6cbb81ed-stepping-stone` (`15c1851`), lalu disinkronkan dengan `origin/main` (`3d5391b`, merge commit PR `#21`).
- **Status Cabang Aljabar:** **RESMI DITUTUP OLEH OPERATOR MELALUI PR `#21`** (`3d5391b`). Seluruh berkas produksi `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/` tidak diubah lagi.

## 2. Aturan Wajib Operator 2026-10-23 (Mengikat — Prioritas Pasal 3 Angka 1)

1. **DILARANG membangun (menulis) Blueprint dengan Python (`*.py`).**
   - Setiap berkas `Blueprint Buku NN.md` wajib ditulis dan disunting langsung oleh Agent (tanpa generator Python / template string mekanis), agar substansi Bab, Subbab, Catatan, dan Brief benar-benar natural, tajam, dan siap dikembangkan menjadi naskah buku komersial untuk dijual.
   - Instruksi eksplisit Operator ini menggantikan ketentuan lama penulisan berkas target melalui generator `blueprint_tools run`.
2. **Python HANYA digunakan untuk pemeriksaan / validasi.**
   - Skrip Python di `WORKSPACE_EXECUTOR/` hanya dipakai untuk memeriksa kepatuhan struktur (H1, H2 `Daftar Bab Buku NN`, keseimbangan toggle `<details>`, rentang dan variasi 18–24 Bab per buku serta 5–7 Subbab per bab, urutan 7+1 label Brief Pasal 8, larangan tabel/placeholder) serta memverifikasi kebenaran perhitungan numerik/simbolik pada contoh soal.

## 3. Target Kerja Baru: Cabang Matematika `Calculus`

- **Path target:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/` (`40` buku dalam `6` rumpun).
- **Kondisi awal hasil pemeriksaan aktual (sebelum perubahan apa pun):**
  - `Buku 01–04`: berisi Bab, Subbab, dan Brief format 10-komponen lama (`24, 22, 17, 17` Bab; `120, 110, 85, 85` Brief) hasil asumsi agent terdahulu.
  - `Buku 05–40`: berisi daftar Bab dan Catatan Bab (`16–24` Bab per buku; `0` Brief) hasil asumsi agent terdahulu.
  - Data riset awal berada di `Data Hasil Riset/RISET_CABANG_CALCULUS/` (`catatan_riset_calculus.md` dan `data_brief_calculus.json`).
- **Prinsip pengerjaan:**
  - Membangun ulang berlandaskan **riset materi nyata** (GitHub API / sumber tepercaya), **bukan menghapus semuanya** secara membabi buta — identitas buku, batas cakupan, dan kerangka materi yang masih tepat dievaluasi serta dipertahankan seperlunya sesuai Pasal 28.
- **Gerbang status saat ini:**
  - **MENUNGGU INSTRUKSI LANJUTAN OPERATOR** untuk memulai pencarian/riset materi yang akan dikembangkan ke naskah komersial.
  - `0` berkas di `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/` diubah pada tahap ini.

## 4. Perintah Reproduksi Verifikasi

Jalankan dari root repository:

```bash
python3 -c '
import glob, re
files = sorted(glob.glob("BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/**/*.md", recursive=True))
with_brief = sum("**Brief:**" in open(f, encoding="utf-8").read() for f in files)
print({"total_calculus_md": len(files), "with_legacy_brief": with_brief, "chapter_outline_only": len(files) - with_brief})
'
```
