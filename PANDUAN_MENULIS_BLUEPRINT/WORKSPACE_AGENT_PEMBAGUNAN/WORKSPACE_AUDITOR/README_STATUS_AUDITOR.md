# WORKSPACE AUDITOR — status folder dan cara memakai

Folder ini dibuat atas Pasal 39 huruf D.3 (Perintah Operator 2026-10-15): berkas kerja Auditor
tidak lagi hidup di scratch atau di chat semata, karena keduanya terbukti dapat hilang atau
terpotong. Auditor hanya menulis di folder ini; berkas target dan folder Agent lain tidak disentuh.

## Isi

| Berkas | Kegunaan |
| --- | --- |
| `INDEKS_B03_PENETAPAN_ULANG_2.md` | Indeks Buku 03 (10 label META + 17 judul bab + 51 baris fokus/capaian/batas + 85 judul subbab), ditetapkan ulang sesudah indeks lama hilang bersama `calc_b3.json`. Blok di antara penanda `=== MULAI INDEKS ===` dan `=== AKHIR INDEKS ===` adalah bagian yang disuntik ke spec |
| `JUMLAH_BAB_36_BUKU.md` | Penetapan jumlah bab 36 buku Cabang Calculus beserta turunan subbab dan field, diterbitkan ulang karena angka 223 bab yang beredar di surat Eksekutor terbukti tidak mungkin (lihat bagian Ralat berkas itu) |
| `periksa_indeks_b03.py` | Pemeriksa mekanik blok indeks itu; menyalin ambang `cek_sendiri.py` dan `validate.py` milik Eksekutor (commit `58e3a8e`) sehingga baris indeks tidak menambah temuan |
| `LAPORAN_AUDIT_6_LENSA_R12.md` | Laporan audit enam lensa atas Buku 01/02/03 pada commit Eksekutor `e218354`: temuan per lensa, adjudikasi tuduhan §10, koreksi amar Auditor, amar A-6 sampai A-17, lima perkara untuk Operator, dan Lampiran C berisi perintah reproduksi seluruh angka |
| `RALAT_DAN_KAIDAH_AUDITOR_R12.md` | Ralat atas berkas dan amar Auditor sendiri, kaidah K-1 sampai K-6 yang berlaku untuk seluruh Kluster 1, serta pernyataan bahwa salinan di ringkasan konteks tidak otoritatif (Pasal 40) |
| `README_STATUS_AUDITOR.md` | berkas ini |

## Cara menjalankan

    cd PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_AUDITOR
    python3 periksa_indeks_b03.py --brief ../WORKSPACE_EXECUTOR --b1 ../WORKSPACE_EXECUTOR/calc_b1.json

Bila `../WORKSPACE_EXECUTOR` tidak tersedia (misalnya pada salin repo yang belum memuat cabang
Eksekutor), pemeriksaan nomor 6 hanya memakai teks Auditor sendiri dan hasil tetap tercetak;
itu **bukan** bukti lolos keunikan lintas buku, dan skrip mencetaknya sebagai `TIDAK ADA`.

## Hasil pemeriksaan terakhir

Pengukuran terakhir: 2026-10-17, arsip cabang Eksekutor `arena/b937de1c-...` pada commit
`e218354` (dibuat dengan `git archive`, dijalankan di luar repo).

- `periksa_indeks_b03.py --brief . --b1 ./calc_b1.json` → BERSIH; blok kanonik 181 baris /
  24.198 karakter / sha256 `3dcef0473586e8fd...`; kuota R1 per bab (indeks|field|total)
  tertinggi 2 dari 3; butir keunikan memakai korpus 17 bab Buku 03 dan 2.323 kalimat Buku 01.
- `cek_field_b03.py` → 85 subbab / 850 field / 1.331 klausul diuji terhadap 2.249 klausul
  Buku 01: **1 temuan** `Q8i jumlah rujukan != 2` pada `B5/D` (internal=2, keluar=1) —
  diputus di `LAPORAN_AUDIT_6_LENSA_R12.md` T2-1 dengan kaidah K-1.
- `cek_sendiri.py calc_b3.json 3` → 0 temuan, 0 memblokir; `... calc_b1.json 1` → 403 temuan,
  48 memblokir; `... calc_b2.json 2` → 950 temuan, semuanya label kosong.
- `validate` (TOLS 1.0.7): `calc_b1.json` 0/0/125; `calc_b3.json` 0/0/153;
  `calc_b2.json` 950/132/30; `gabung_123.json` 950/132/127 dengan 0 butir duplikat
  dan 0 butir tidak-unik.
- `ukur_status_katalog.py`: 63 bab / 315 subbab / 2.200 field terbangun terhadap target
  41 / 205 / 2.050; 36 berkas target 0 ERROR, 34 WARN, 278 INFO; `Aljabar.md` tidak
  tersentuh (sha `e88bcd307274632d...`); `Calculus.md` sudah dihapus.
- Keterulangan render: `Blueprint Buku 01.md` `dcee2d7e1f15ae9f...` dan
  `Blueprint Buku 03.md` `da9370936f0bdfa2...` sama pada dua kali `run` dan sama dengan
  berkas commit. Rantai lima langkah Bangun Buku 03 menghasilkan `calc_b3.json`
  `7587664b9e2aa84c...` = commit.
- Suite uji perkakas: `Ran 34 tests ... FAILED (failures=8, errors=2)` — dilaporkan apa
  adanya, tidak dinyatakan hijau (T7-1).

## Batas yang dicatat agar tidak disalahbaca

1. Auditor tidak menerima begitu saja klaim Eksekutor: checksum 300 field, sha256 `Calculus.md`,
   jumlah `**Brief:**`, dan keluaran `validate` dihitung ulang dari berkas, bukan dari surat.
2. Angka-angka yang tidak dapat dihitung ulang (misalnya tabel acuan §11-§14 yang lama) dinyatakan
   hilang, bukan dipulihkan dengan tafsir.
3. Berkas ini berada di branch Auditor, bukan di `main`. Eksekutor mengambilnya dengan
   `git fetch origin arena/efbcc74e-panduan-kerja-arena-agent` lalu
   `git show FETCH_HEAD:PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_AUDITOR/INDEKS_B03_PENETAPAN_ULANG_2.md`.
