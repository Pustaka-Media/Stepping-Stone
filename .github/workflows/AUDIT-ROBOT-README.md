# Robot Penjaga Gerbang Blueprint

**Dua workflow (`Gerbang Blueprint` & `Auditor AI`), enam berkas, satu folder.** Tugasnya satu: menolak commit yang menyentuh
`BLUEPRINT_PRODUKSI_EBOOK` bila berkasnya tidak sesuai
`PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md` (Aturan 1–6 dan Larangan tumpang tindih /
duplikat / generik).

Robot ini **hanya memeriksa**. Tidak pernah menulis atau mengubah blueprint.

---

## 1. Dua lapis, dan alasannya

| Lapis | Job | Memeriksa | Bila melanggar |
|---|---|---|---|
| Gerbang | `gerbang` | **hanya berkas Blueprint yang berubah** pada PR/push, mode tegas | **job gagal → merge terkunci** |
| Laporan | `laporan` | seluruh 3.663 berkas, mode lapor | tidak memblokir, hanya artefak + ringkasan |
| Panduan | `panduan` | bentuk `PANDUAN_PEMBAGUNAN_BLUEPRINT/README.md` | **job gagal** |

Kenapa dipisah: 3.630 dari 3.663 berkas warisan masih belum patuh. Kalau lapis laporan
ikut memblokir, tidak ada satu pun commit yang bisa masuk — aturan yang menolak
semuanya sama saja dengan tidak ada aturan. Yang dijaga ketat adalah **pekerjaan baru**;
utang lama dilunasi bertahap.

---

## 2. Isi paket (semua di `.github/workflows/`)

| Berkas | Fungsi |
|---|---|
| `audit_blueprint.py` | Mesin pemeriksa berkas Blueprint (Python murni, tanpa library luar) |
| `audit_rules.json` | Semua angka, daftar label, ambang kemiripan, daftar frasa terlarang |
| `validasi_panduan.py` | Memeriksa bentuk panduan: HTML, 1 H1, 3 H2 (Tujuan/Aturan/Larangan) |
| `audit-blueprint.yml` | Rangkaian GitHub Actions: `panduan` → `gerbang` → `laporan` |
| `auditor-ai.yml` | Workflow Auditor AI (`gemini-4-hydrogen`) pada `push` ke `main` |
| `auditor_ai.py` | Skrip pemanggil Gemini API & pembuat komentar commit |
| `AUDIT-ROBOT-README.md` | Dokumen ini |

---

## 3. Cara memasang penolakan yang benar-benar mengunci

```text
1. Push berkas ini ke main.

2. Settings → Branches → Add branch protection rule
   - Branch name pattern : main
   - Centang "Require status checks to pass before merging"
   - Pilih DUA status check:
       • "Bentuk panduan (HTML, 1 H1, 3 H2)"
       • "Gerbang commit (berkas Blueprint yang berubah)"
   - Centang "Require branches to be up to date before merging"

3. Selesai. PR yang menyentuh BLUEPRINT_PRODUKSI_EBOOK diperiksa otomatis;
   ada ERROR = tombol merge mati.
```

Jujur soal batasnya: **push langsung ke `main` tidak bisa dibatalkan** oleh GitHub Actions
— status merah muncul setelah commit-nya masuk. Yang benar-benar mengunci adalah
branch protection di atas, sehingga semua perubahan wajib lewat PR.

---

## 4. Cara pakai manual (dari akar repo)

```bash
# gerbang: berkas berubah, mode tegas (yang dipakai CI)
python3 .github/workflows/audit_blueprint.py --changed-only --gerbang \
  --config .github/workflows/audit_rules.json

# laporan: seluruh berkas, mode lapor
python3 .github/workflows/audit_blueprint.py --config .github/workflows/audit_rules.json

# satu berkas, mode tegas
python3 .github/workflows/audit_blueprint.py \
  "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/01. Aljabar Elementer/Blueprint Buku 01.md" \
  --gerbang --config .github/workflows/audit_rules.json

# hasil untuk alat lain
python3 .github/workflows/audit_blueprint.py --format json --out hasil.json \
  --config .github/workflows/audit_rules.json

# periksa bentuk panduan
python3 .github/workflows/validasi_panduan.py
```

Kode keluar: **0 = lulus**, **1 = ditolak**, **2 = salah konfigurasi**.

Perbedaan dua mode:

| | Mode lapor (tanpa `--gerbang`) | Mode tegas (`--gerbang`) |
|---|---|---|
| Bentuk HTML (Aturan 5–6) | WARN `B1-01` / `P7-05` | **ERROR** |
| Brief tanpa sumber | WARN `G7-01` | **ERROR** |
| Frasa generik | WARN `G8-01` | **ERROR** |
| Brief mirip / berkas mirip | WARN `G9-01` / `G9-02` | **ERROR** |
| Himpunan sumber mirip | WARN `G5-01` | **ERROR** |

Daftar kode yang dinaikkan ada di `audit_rules.json` → `promosi_gerbang_tegas`.

---

## 5. Daftar kode pelanggaran

### Bentuk dan susunan (Aturan 1–4, 6)

| Kode | Arti |
|---|---|
| `B1-01` | Bentuk bukan markup HTML sesuai Aturan 5–6 (`<h1>`, `<h2>Daftar Bab Buku NN</h2>`, `<summary><h2>Bab`, `<summary><h3>Subbab`, `<h4>Label`) |
| `P7-05` | Bab/subbab masih memakai bentuk lama `<summary><strong>` |
| `P3A-02` | Tidak ada judul buku H1 di baris pertama |
| `P3A-05` | Tidak ada `Daftar Bab Buku NN` |
| `P3A-07` | Nomor pada H2 tidak sama dengan nomor nama berkas |
| `P11-01` | Toggle `<details>` tidak seimbang |

### Angka (Aturan 1–3)

| Kode | Arti |
|---|---|
| `P6-01` | Tidak ada bab terdeteksi |
| `P6-02` | Nomor bab tidak berurutan |
| `P6-03` | Jumlah bab di luar 18–24 |
| `P7-01` | Bab tanpa subbab |
| `P7-02` | Jumlah subbab di luar 5–7 |
| `P7-03` | Huruf subbab tidak berurutan A, B, C… |
| `P7-04` | Semua bab berjumlah subbab sama (wajib variasi) |
| `P8-01` / `P8-02` | Subbab tanpa Brief / lebih dari satu Brief |
| `P8-03` | Label wajib ada yang hilang |
| `P8-06` | Urutan label tidak sesuai |
| `P8-07` | "Kesalahan umum" (opsional) tidak di urutan terakhir |
| `P8-08` | Tujuan / Poin bahasan / Batas Cakupan masih `—` |
| `P8-10` | Masih memakai 10 komponen Brief lama |
| `STUB` | Berkas < 1.000 byte |

### Larangan (bagian Larangan pada panduan)

| Kode | Arti | Ambang |
|---|---|---|
| `G9-01` | Tumpang tindih: dua Brief dalam satu buku mirip | > 0,20 (`ambang_kemiripan_brief_dalam_buku`) |
| `G9-02` | Tumpang tindih: berkas mirip dengan buku serumpun | > 0,15 (`ambang_kemiripan_antar_buku`) |
| `G5-01` | Tumpang tindih sumber: himpunan sumber mirip buku serumpun | > 0,30 (`ambang_tumpang_tindih_sumber`) |
| `G7-01` | Generik: Brief tanpa penanda sumber | — |
| `G8-01` | Generik: frasa pengisi wacana terlarang | 15 frasa |
| `REPO-01` | Duplikat: judul buku dipakai berkas lain | — |
| `REPO-02` | Duplikat: nomor buku dobel dalam satu folder | — |
| `OP-001/002/900` | Aturan tambahan dari `audit_rules.json` | — |

Kemiripan diukur dengan **Jaccard** atas **shingle 5 kata**: teks dipotong menjadi
potongan berurutan lima kata, lalu dua teks dibandingkan perbandingan potongan yang
sama dibagi gabungannya, 0 = tidak mirip, 1 = sama persis.

---

## 6. Angka dasar (diukur 2026-11-30, bukan perkiraan)

| Ukuran | Nilai |
|---|---|
| Berkas diperiksa (laporan penuh) | 3.663 |
| Lulus | 33 |
| Gagal | 3.630 |
| ERROR total | 15.519 |
| WARN total | 351 (`G9-01` 108, `P7-05` 78, `B1-01` 78, `G7-01` 42, `P3A-03` 40, `OP-900` 5) |
| Kemiripan tertinggi antar-buku serumpun (Aljabar) | 0,023 — jauh di bawah ambang 0,15 |
| Kemiripan tertinggi antar-Brief dalam satu buku | 0,46 (Buku 02, label "Batas & asumsi" berulang) |
| Waktu laporan penuh | ± 9 detik |

Ambang 0,15 dan 0,20 sengaja dipilih setelah diukur, bukan dikira-kira: ambang yang
terlalu ketat akan menolak tulisan yang wajar, dan gerbang yang menolak semuanya tidak
akan dipakai siapa pun.

---

## 7. Cara menambah aturan tanpa menyentuh kode

Semua aturan tambahan ditulis di `audit_rules.json`, bagian `aturan_tambahan`.

| Tipe | Arti | Parameter |
|---|---|---|
| `larang_regex` | Pola ini tidak boleh muncul | `pola` |
| `wajib_regex` | Pola ini wajib muncul | `pola` |
| `larang_kata` | Kata ini tidak boleh muncul | `kata` |
| `wajib_kata` | Kata ini wajib muncul | `kata` |
| `min_kata` | Panjang minimum berkas | `nilai` |

```json
{
  "id": "010",
  "nama": "Setiap buku wajib menyebut prasyarat",
  "tipe": "wajib_regex",
  "pola": "<h4>Keterkaitan</h4>",
  "pesan": "Blueprint tidak menyebut keterkaitan dengan buku sebelumnya.",
  "tingkat": "ERROR"
}
```

`tingkat`: `ERROR` = menolak, `WARN` = hanya dilaporkan.

---

## 8. Batas kejujuran robot ini

- Yang diperiksa **struktur dan larangan yang bisa diukur**, bukan **kebenaran isi**.
  Salah hitung di dalam Brief tetap lolos; itu tugas penelaah manusia.
- `G7-01` hanya memeriksa **ada-tidaknya penanda sumber**, bukan mutu sumbernya.
- `G5-01` baru bekerja bila buku punya pasangan `Blueprint Buku NN.bahan.json` di
  `SUMBER_MATERI/BAHAN_PEMBANGUNAN_BLUEPRINT/`. Hari ini baru 1 buku punya, jadi
  praktis belum ada yang diperiksa.
- Melonggarkan validator dilarang; karena itu skrip menolak opsi `--lenient-empty`.
- Bila bentuk wajib berubah lagi, **ubah pola di skrip dan angka di JSON** — jangan
  melonggarkan pemeriksaan.
