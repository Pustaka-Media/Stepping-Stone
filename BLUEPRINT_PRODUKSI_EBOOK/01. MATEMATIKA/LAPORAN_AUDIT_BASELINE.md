# Laporan Audit Baseline — Bidang Matematika

Tanggal baseline: 2026-12-02 · Branch sesi Executor: `arena/56637d09-stepping-stone`
Dokumen ini adalah titik awal program **audit + upgrade kualitas seluruh Blueprint Bidang Matematika** agar layak ditulis menjadi naskah. Dokumen dirawat bersama Agent Auditor (sesi lain); setiap gelombang upgrade memperbarui tabel status di §3.

Di luar cakupan program ini: Supabase dan `SUMBER_MATERI/BAHAN_PEMBANGUNAN_BLUEPRINT`.

## 1. Ringkasan sensus (500 berkas, 14 cabang)

| Cabang | Berkas | Brief terparse | Tanpa Sumber | Tanpa contoh terhitung | Brief templat |
|---|---:|---:|---:|---:|---:|
| Aljabar | 38 | 664 | 0 | 0 | 0 |
| Aritmatika | 42 | 4.452 | 4.452 | 4.452 | 4.452 |
| Calculus | 40 | 0 | — | — | — |
| Geometri | 30 | 2.865 | 2.865 | 2.592 | 2.865 |
| Logika Matematika | 34 | 3.264 | 3.264 | 3.264 | 3.264 |
| Matematika Diskrit | 35 | 3.360 | 3.360 | 3.360 | 3.360 |
| Matematika Keuangan | 30 | 2.921 | 2.921 | 2.921 | 2.921 |
| Matematika Terapan | 40 | 3.837 | 3.837 | 3.837 | 3.837 |
| Persamaan Diferensial | 41 | 3.936 | 3.936 | 3.936 | 3.936 |
| Probabilitas | 33 | 3.209 | 3.209 | 3.209 | 3.209 |
| Statistika | 36 | 3.509 | 3.509 | 3.509 | 3.509 |
| Teori Bilangan | 39 | 3.744 | 3.744 | 3.744 | 3.744 |
| Topologi | 38 | 3.648 | 3.648 | 3.648 | 3.648 |
| Trigonometri | 24 | 2.384 | 2.384 | 2.057 | 2.384 |
| **Total** | **500** | **41.793** | **41.129** | **40.793** | **41.129** |

## 2. Tiga kelompok kondisi

1. **Selesai & lulus gerbang (6 berkas)** — `Aljabar/01. Aljabar Elementer` Buku 01–06: 118 bab, 664 Brief, `audit_blueprint.py --gerbang` 0 error/0 warning, temuan audit manual DITAHAN sudah diremediasi (commit `b3ca1fc`).
2. **Format baru tetapi templat (422 berkas, 41.129 Brief)** — struktur `<details>/<h2>/<h3>/<h4>` dan 7 label wajib lengkap, tetapi:
   - 100% Brief tanpa penanda sumber yang terlacak (`Sumber: … §…`);
   - ±99% label `Contoh & latihan` hanya berisi janji prosedural ("contoh terpandu … sampai penafsiran hasil"), tanpa satu pun contoh numerik yang dikerjakan sampai hasil;
   - isi berputar dari kumpulan frasa templat cabang ("pakem cabang", dst.) sehingga pokok bahasan kerap **tidak relevan** dengan judul subbab (mis. subbab membilang 1–10 diisi strategi porogapit/Kabataku);
   - konsekuensi: penulis naskah tidak menerima contoh, angka, maupun rujukan nyata — kualitas saat ditulis menjadi naskah rendah dan rawan salah konsep.
3. **Kerangka bab saja (72 berkas)** — 32 berkas Aljabar di luar Aljabar Elementer + 40 berkas Calculus: hanya judul bab + catatan bab, tanpa subbab dan tanpa Brief. Ini bukan Blueprint siap produksi; perlu pembangunan Brief dari nol.

## 3. Standar upgrade (definisi "layak naskah")

Sebuah berkas dinyatakan selesai bila memenuhi seluruhnya:

1. `audit_blueprint.py --gerbang` LULUS (0 error, 0 warning).
2. Setiap Brief punya sumber nyata & terlacak (`Sumber: <judul> (<tahun>), §<bagian>`).
3. Setiap `Contoh & latihan` memuat **contoh terhitung** (dikerjakan sampai hasil, terverifikasi) dan latihan yang berbeda dari contohnya.
4. Isi spesifik terhadap judul subbab: tidak ada frasa templat berputar; istilah, rumus, dan prosedur relevan dengan pokoknya.
5. Matematika benar dan layak soal (diperiksa sampel per buku; kesalahan konsep = temuan mayor).
6. Rujukan internal (`Bab N`, `Buku NN`) menunjuk sasaran yang benar.
7. Diferensiasi antar-Brief nyata (tidak lolos hanya dengan mengganti sinonim/angka).

## 4. Rencana gelombang

| Gelombang | Cakupan | Berkas | Status |
|---|---|---:|---|
| 0 | Aljabar Elementer (Buku 01–06) | 6 | ✅ Selesai (commit `b3ca1fc`) |
| 1 | Aritmatika | 42 | ⏳ Berikutnya — fondasi paling hilir, dampak terbesar ke cabang lain |
| 2 | Geometri + Trigonometri | 54 | Belum mulai |
| 3 | Logika Matematika + Matematika Diskrit + Teori Bilangan | 108 | Belum mulai |
| 4 | Probabilitas + Statistika + Matematika Keuangan | 99 | Belum mulai |
| 5 | Matematika Terapan + Persamaan Diferensial | 81 | Belum mulai |
| 6 | Topologi | 38 | Belum mulai |
| 7 | Kerangka: Aljabar lanjutan (32) + Calculus (40) — bangun Brief dari nol | 72 | Belum mulai |

Urutan dapat ditukar mengikuti prioritas penerbitan; tabel status diperbarui pada commit yang sama dengan penyelesaian tiap gelombang.

## 5. Aturan kerja sesi (tetap)

- **Setiap perubahan wajib di-commit (dan di-push) ke branch sesi ini** — `arena/56637d09-stepping-stone` — tanpa perlu diingatkan.
- Executor (sesi ini) mengerjakan upgrade; Agent Auditor (sesi lain) mengaudit hasil; temuan Auditor diperbaiki pada commit berikutnya di branch ini.
- Validasi per berkas memakai mode terbatas (`audit_blueprint.py <berkas> --gerbang`), bukan audit penuh repo yang berat.
- Tidak menulis naskah buku — hanya Blueprint produksi.
