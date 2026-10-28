# Laporan Audit Nyata — `Stepping-Stone`

Dijalankan 28 Oktober 2026 lewat Composio (akun `pusakamediaid-dotcom`), tanpa proxy.
**Seluruh 500 berkas blueprint diunduh dan diperiksa satu per satu**, bukan sampel.

---

## 1. Hasil putusan

| Ukuran | Nilai |
|---|---|
| Berkas diperiksa | **500** |
| **LULUS** | **33** |
| **DITOLAK** | **467** |
| di antaranya masih stub (< 1.000 byte) | **422** |
| Punya bab (bukan stub) | 78 |
| ERROR total | **2.934** |
| WARN total | 45 |

Kalau GitHub branch protection dipasang hari ini, **467 berkas tidak akan bisa masuk lewat PR** — dan itu memang tujuannya.

## 2. Isi blueprint yang benar-benar jadi

| Ukuran | Nilai |
|---|---|
| Bab di 33 berkas yang lulus | **644 bab** |
| Subbab di berkas yang lulus | **3.367 subbab** |
| Bab di seluruh 78 berkas berisi | 1.539 bab |
| Subbab di seluruh 78 berkas berisi | 4.262 subbab |

Angka 1.539 bab dan 4.262 subbab **cocok persis** dengan isi Supabase kamu
(`repo_bab` = 1.539, `repo_subbab` = 4.262). Artinya katalog database dan file
sudah sinkron — yang kurang bukan sinkronisasi, tapi **isi**.

## 3. Pelanggaran terbanyak

| Kode | Jumlah | Arti |
|---|---|---|
`P7-01` | 721 | Bab tanpa satu pun subbab (format lama: bab langsung isi) |
`P3A-05` | 462 | Tidak ada `## Daftar Bab Buku NN` |
`P3A-02` | 427 | Judul buku masih dibungkus `<details><summary><h1>` |
`STUB` | 422 | Berkas < 1.000 byte, masih tulang kosong |
`P6-01` | 422 | Tidak ada bab sama sekali |
`P8-10` | 400 | Brief masih memakai **10 komponen lama** yang sudah dihapus Pasal 8 |
`P7-04` | 40 | Semua bab berjumlah subbab sama (Pasal 7 wajib variasi) |
`OP-002` | 36 | Tidak punya satu pun blok `**Brief:**` |
`P6-03` | 4 | Jumlah bab di luar 18–24 (ada yang 16 dan 17 bab) |

## 4. Contoh penolakan (bukan tuduhan palsu)

**Stub 400 byte** — `01. MATEMATIKA/Aritmatika/01. Fondasi Bilangan & Operasi Dasar/Blueprint Buku 01.md`

```text
ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama)
ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'
ERROR STUB    Berkas hanya 400 byte (< 1000). Ini stub, bukan blueprint.
ERROR P6-01   Tidak ada bab terdeteksi
```

**Bab tanpa subbab** — `01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 05.md`
20 bab, 0 subbab, 0 Brief. Ini format sebelum Pasal 7/8 berlaku.

**Brief 10 komponen lama** — `Aljabar/07. Terapan & Komputasi/Blueprint Buku 34.md`
Label yang dipakai: Tujuan, Cakupan, Kedalaman, Istilah dan definisi, Notasi,
Persamaan atau metode, Asumsi dan batas, Contoh penerapan, Kesalahan umum, Keterkaitan.
Daftar ini **sudah diganti** Pasal 8 (2026-10-18) dengan 7 label inti + 1 opsional.

**Jumlah bab di luar rentang** — `Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md`
17 bab (Pasal 6: 18–24).

## 5. Dua tuduhan palsu yang sempat muncul, dan sudah dibetulkan

1. **`&amp;`** — label ditulis `**Definisi &amp; notasi:**` (escape HTML). Robot
   awalnya menganggap label hilang. Sekarang seluruh berkas di-*unescape* dulu.
   Efeknya: error turun dari 4.708 → 2.934, berkas lulus naik 28 → 33.
2. **Nomor buku dobel** — tiap kategori memang memulai dari `Blueprint Buku 01`,
   jadi peringatan "nomor dobel" sempat muncul 40×. Sekarang nomor hanya
   dibandingkan di dalam folder yang sama.

Sisanya guwa periksa manual satu per satu per kode: **semua temuan yang tersisa benar.**

## 6. Yang paling mendesak

1. **422 stub** → tidak ada robot yang bisa menulis isi blueprint. Ini pekerjaan Eksekutor.
2. **P8-10 (400 subbab)** → Brief versi lama harus dimigrasi ke 7 label inti. Bisa dikerjakan
   bertahap per buku, dan robot akan menjaga agar tidak ada yang terlewat.
3. **P7-01 (721 bab)** → bab yang belum dipecah jadi subbab. Ini yang paling banyak.
4. **4 buku dengan 16–17 bab** → perlu tambah bab substantif, bukan kosmetik.

---

## 7. Cara pasang

Lihat `README-AUDIT.md`. Ringkasnya: salin `audit_blueprint.py`, `audit_rules.json`,
dan `.github/workflows/audit-blueprint.yml` ke akar repo, lalu jadikan
"Periksa kepatuhan blueprint" sebagai required status check di branch protection `main`.
