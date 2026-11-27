# Laporan Eksekusi — Bidang 02: Teknik Mesin

## 1. Identitas

- Branch eksekusi: `arena/ac30425c-stepping-stone` (branch sesi yang sudah aktif).
- Sumber paket baca-saja: `arena/2b57622d-stepping-stone` @ `377f7b8d3f8638a585c1652aa4df0cbd20b233f6`.
- Sumber blueprint audit: `39f50fc035c49be6062c12d4b54c3b97f8e106c0`. Pohon Bidang 02 pada sumber audit, paket Auditor, dan baseline eksekusi identik (`5b9fde7f629f1a61a6d7d28f85e936b014b85930`).
- `git rev-parse HEAD` sebelum edit: `6b8f7e5f67f57faf40dfe6b787a60732ebaa78d0`.
- `git rev-parse HEAD` sesudah edit blueprint, sebelum commit laporan: `6c49ca7eeb61fc6b11d8ca8e8bd1c4765d0389aa`.
- Paket dibaca dari objek Git tanpa checkout branch Auditor. Referensi lokal branch sesi disejajarkan dengan tip remote setelah dipastikan isi pohon kerja sudah identik dengan remote dan indeks tidak memuat perubahan pengguna.

## 2. Cakupan

- 489 blueprint, 6 cabang, 44 rumpun. Format stub dipertahankan pada seluruh berkas.
- 203/203 perintah verbatim diterapkan, berurutan: 86 + 38 + 8 + 71, pada 111 berkas.
- G-01 dijalankan paling akhir: 403 berkas dan 869 rujukan diberi label; pemeriksaan ulang `--cek` menunjukkan 0 berkas dan 0 rujukan tersisa. Daftar minimum G-01 terpenuhi 374/374.
- Total 435 blueprint berubah (111 berkas verbatim + 324 berkas yang hanya berubah karena label); 54 blueprint tidak tersentuh.

## 3. Status 20 ID

| ID | Status | Bukti atau alasan |
|---|---|---|
| N-01 | TERTUTUP | TPM-40 menjadi pemilik; 9/9 buku lain merujuk. |
| N-02 | TERTUTUP | 10/10 buku mencapai minimal 7 butir. |
| N-03 | SEBAGIAN | Edit verbatim diterapkan; 31/31 lolos batas maksimum satu, tetapi seluruhnya menyisakan nol, bukan tepat satu (lihat §4). |
| N-04 | TERTUTUP | Penanda di judul KMR-07 dihapus; masalah sama dengan J-01. |
| T-01 | TERTUTUP | RTK-13 metodologi investigasi; MMD-56 metode laboratorium. |
| T-02 | TERTUTUP | MMD-52 morfologi patah; RTK-15 pengantar. |
| T-03 | TERTUTUP | MMD-09 metode Ashby; KON-63 penerapan. |
| T-04 | TERTUTUP | MMD-53 prosedur; MMD-06 interpretasi; KON-44 kriteria desain. |
| T-05 | TERTUTUP | MMD-49 prinsip NDT; TPM-49 penerimaan las; TPM-34 merujuk. |
| T-06 | TERTUTUP | RTK-34 program analisis oli; KON-78 kimia dan reologi pelumas bekas. |
| T-07 | TERTUTUP | KET-68 analisis siklus; KET-49 pemetaan komponen. |
| T-08 | TERTUTUP | KON-33 acuan tabel zona ISO 20816; ketiga buku lain merujuk. |
| T-09 | TERTUTUP | MMD-05 sifat dan uji tarik; KON-36 definisi kerja analisis. |
| T-10 | TERTUTUP | KON-54 teori dan prosedur balancing; RTK-38 kriteria pasca-balancing. |
| G-01 | TERTUTUP | 374/374 dalam daftar minimum; 0 berkas di luar daftar masih belum berlabel menurut pemeriksa. |
| G-02 | TERTUTUP | 30/30 sasaran dialamatkan; tidak ada buku baru. |
| J-01 | TERTUTUP | 1/1; judul KMR-07 dibersihkan. |
| J-02 | TERTUTUP | 6/6; judul verbatim. |
| J-03 | TERTUTUP | 7/7; judul verbatim. |
| J-04 | TERTUTUP | 8/8; judul verbatim. |

N-04 dicatat sebagai ID tersendiri sebagaimana paket, tetapi merujuk masalah yang sama dengan J-01. Pembahasan berulang belum dapat dinilai; blueprint masih berupa stub.

## 4. Penyimpangan dan hal yang perlu dikonfirmasi

- Tidak ada `LAMA` yang gagal ditemukan tepat sekali, tidak ada tujuan rujukan baru dengan judul yang tidak cocok, dan tidak ada pengganti karangan eksekutor.
- **N-03:** Instruksi ringkas meminta tepat satu kata `sekilas` per berkas. Blok verbatim menghapus seluruh kemunculan di 31 berkas, dan `cek02.py` hanya menolak lebih dari satu kemunculan dalam butir cakupan. Contoh `TPM-60`: `sampling ANSI/ASQ Z1.4 sekilas` → `sampling ANSI/ASQ Z1.4` dan `PPAP dan APQP sekilas` → `PPAP dan APQP`. Saya tidak menyisipkan `sekilas` sendiri; Auditor perlu mengonfirmasi apakah nol dapat diterima atau memberikan pengganti verbatim.
- Hitungan literal penanda `[PERLU VERIFIKASI]` pada pohon sumber yang sama: 54 sebelum dan 53 sesudah, bukan 66 seperti angka di agenda. Pemeriksaan per berkas mengonfirmasi seluruh penanda dalam batas cakupan tetap; satu-satunya penghapusan ada di judul KMR-07.

<details>
<summary>31 path N-03 (relatif terhadap Bidang 02)</summary>

- `Kontrol Mekatronika dan Robotika/Teori Sistem Kendali/Blueprint Buku 80.md`
- `Konversi Energi dan Termofluida/Mekanika Fluida/Blueprint Buku 11.md`
- `Konversi Energi dan Termofluida/Mekanika Fluida/Blueprint Buku 12.md`
- `Konversi Energi dan Termofluida/Pembangkit Daya Termal dan Mesin Energi Terbarukan/Blueprint Buku 33.md`
- `Konversi Energi dan Termofluida/Perpindahan Kalor dan Massa/Blueprint Buku 43.md`
- `Konversi Energi dan Termofluida/Perpindahan Kalor dan Massa/Blueprint Buku 44.md`
- `Konversi Energi dan Termofluida/Perpindahan Kalor dan Massa/Blueprint Buku 45.md`
- `Konversi Energi dan Termofluida/Termodinamika Teknik/Blueprint Buku 68.md`
- `Konversi Energi dan Termofluida/Termodinamika Teknik/Blueprint Buku 72.md`
- `Konversi Energi dan Termofluida/Turbin, Pompa, dan Kompresor/Blueprint Buku 82.md`
- `Material dan Metalurgi/Ilmu dan Rekayasa Material/Blueprint Buku 06.md`
- `Material dan Metalurgi/Korosi dan Proteksi Permukaan/Blueprint Buku 15.md`
- `Material dan Metalurgi/Pengujian Material dan Analisis Kegagalan/Blueprint Buku 54.md`
- `Rekayasa Terapan dan Keandalan/K3 dan Ergonomi Industri/Blueprint Buku 64.md`
- `Rekayasa Terapan dan Keandalan/Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 45.md`
- `Rekayasa Terapan dan Keandalan/Otomotif dan Mesin Alat Berat/Blueprint Buku 73.md`
- `Rekayasa Terapan dan Keandalan/Otomotif dan Mesin Alat Berat/Blueprint Buku 74.md`
- `Rekayasa Terapan dan Keandalan/Otomotif dan Mesin Alat Berat/Blueprint Buku 77.md`
- `Rekayasa Terapan dan Keandalan/Otomotif dan Mesin Alat Berat/Blueprint Buku 81.md`
- `Rekayasa Terapan dan Keandalan/Perawatan Prediktif dan Condition Monitoring/Blueprint Buku 36.md`
- `Teknik Produksi dan Manufaktur/Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 18.md`
- `Teknik Produksi dan Manufaktur/Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 20.md`
- `Teknik Produksi dan Manufaktur/Metrologi dan Inspeksi Teknik/Blueprint Buku 24.md`
- `Teknik Produksi dan Manufaktur/Metrologi dan Inspeksi Teknik/Blueprint Buku 27.md`
- `Teknik Produksi dan Manufaktur/Pengelasan dan Penyambungan/Blueprint Buku 42.md`
- `Teknik Produksi dan Manufaktur/Pengelasan dan Penyambungan/Blueprint Buku 48.md`
- `Teknik Produksi dan Manufaktur/Pengelasan dan Penyambungan/Blueprint Buku 49.md`
- `Teknik Produksi dan Manufaktur/Pengelasan dan Penyambungan/Blueprint Buku 51.md`
- `Teknik Produksi dan Manufaktur/Pengendalian Mutu dan Six Sigma/Blueprint Buku 60.md`
- `Teknik Produksi dan Manufaktur/Sistem Produksi dan Penanganan Material/Blueprint Buku 69.md`
- `Teknik Produksi dan Manufaktur/Teknologi Pemesinan dan CNC/Blueprint Buku 76.md`

</details>

## 5. Keluaran lengkap `cek02.py`

Baseline: `496 butir BELUM`. Setelah paket edit pertama: `448 butir BELUM` (pemeriksaan kemajuan). Keluaran akhir, kode keluar 0:

```text
Populasi 489 berkas | ID temuan terbaca 20
1  struktur stub utuh (7 baris, <details><summary><h1>, Batas Cakupan): LULUS (0 rusak)
2  tidak ada bab/brief baru: LULUS
3  J-01 judul sesuai aturan: 1/1
3  J-02 judul sesuai aturan: 6/6
3  J-03 judul sesuai aturan: 7/7
3  J-04 judul sesuai aturan: 8/8
4  G-01 seluruh rujukan berlabel cabang: 374/374
4b berkas di luar G-01 yang rujukannya juga belum berlabel: 0 (informasi)
5  N-01 pemilik TPM-40 menyatakan cakupan cetakan/die: LULUS
5b N-01 sembilan berkas lain merujuk Buku 40: 9/9
6  N-02 berkas dengan >= 7 butir cakupan: 10/10
7  N-03 berkas dengan > 1 'sekilas': 31/31
8  G-02 berkas yang masih memuat 'di luar cakupan seri ini': 30/30
9  rujukan timbal balik Lensa 2 terpenuhi: 17/17
10 label 'belum dialokasikan' disertai 'kandidat buku baru': LULUS

PUTUSAN: SEMUA LOLOS
```

## 6. Keluaran gerbang CI

Dijalankan dengan `GITHUB_BEFORE=6b8f7e5f67f57faf40dfe6b787a60732ebaa78d0` agar `--changed-only` memeriksa tepat 435 blueprint perubahan ini. Kode keluar 1. Pada set berkas yang sama, jumlah error turun dari 1.715 menjadi 1.675: `STUB` turun dari 410 ke 370 berdasarkan ambang ukuran, sementara `P3A-02`, `P3A-05`, dan `P6-01` tetap 435 masing-masing. Tidak ada kode pelanggaran tambahan. Turunnya `STUB` berbasis byte tidak berarti ada bab atau brief yang ditambahkan.

```text
==============================================================================
  AUDIT BLUEPRINT — STEPPING-STONE
==============================================================================
  Berkas diperiksa : 435
  LULUS            : 0
  GAGAL            : 435
  Stub (<1000 B)   : 370
  ERROR total      : 1675
  WARN total       : 0
  Putusan          : DITOLAK — perbaiki dulu
------------------------------------------------------------------------------
  Pelanggaran terbanyak:
    P3A-02    435 berkas
    P3A-05    435 berkas
    P6-01     435 berkas
    STUB      370 berkas
------------------------------------------------------------------------------
  Berkas bermasalah:

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 56.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 1040 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Teknik Produksi dan Manufaktur/Pengelasan dan Penyambungan/Blueprint Buku 51.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 715 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 715 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konstruksi dan Perancangan Mekanikal/Elemen Mesin/Blueprint Buku 03.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 1197 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Teknik Produksi dan Manufaktur/Metrologi dan Inspeksi Teknik/Blueprint Buku 27.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 809 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 809 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Material dan Metalurgi/Polimer, Keramik, dan Komposit/Blueprint Buku 80.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 540 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 540 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konstruksi dan Perancangan Mekanikal/Elemen Mesin/Blueprint Buku 11.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 575 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 575 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Kontrol Mekatronika dan Robotika/Robotika dan Sistem Robot Cerdas/Blueprint Buku 30.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 852 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 852 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Material dan Metalurgi/Perlakuan Panas dan Pengerasan/Blueprint Buku 64.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 629 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 629 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 48.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 831 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 831 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konversi Energi dan Termofluida/Motor Bakar dan Pembakaran/Blueprint Buku 13.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 1165 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konversi Energi dan Termofluida/Motor Bakar dan Pembakaran/Blueprint Buku 20.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 897 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 897 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Material dan Metalurgi/Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 35.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 1009 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 20.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 787 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 787 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Teknik Produksi dan Manufaktur/Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 20.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 780 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 780 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ✗ BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konstruksi dan Perancangan Mekanikal/Getaran Mekanik/Blueprint Buku 27.md
    judul: (tidak ada) | bab: 0 | subbab: 0 | brief: 0 | 775 B
      ERROR P3A-02  Judul buku masih dibungkus <details><summary><h1> (format lama). Pasal 3A: judul wajib H1 biasa di baris pertama.
      ERROR P3A-05  Tidak ada H2 '## Daftar Bab Buku NN'.
      ERROR STUB    Berkas hanya 775 byte (< 1000). Ini stub, bukan blueprint.
      ERROR P6-01   Tidak ada bab terdeteksi (pola '<strong>Bab N: ...</strong>').

  ... 420 berkas gagal lainnya (pakai --format json untuk semua).
==============================================================================
```

## 7. Diff dan status Git

`git diff --stat=110,65` (baseline → commit blueprint):

```text
 .../Elemen Mesin/Blueprint Buku 01.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 02.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 03.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 04.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 05.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 06.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 07.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 08.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 09.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 11.md                             | 2 +-
 .../Elemen Mesin/Blueprint Buku 12.md                             | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 13.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 14.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 15.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 16.md         | 4 ++--
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 17.md         | 4 ++--
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 18.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 19.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 20.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 21.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 22.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 23.md         | 2 +-
 .../Gambar Teknik, CAD, dan Simulasi/Blueprint Buku 24.md         | 2 +-
 .../Getaran Mekanik/Blueprint Buku 25.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 26.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 27.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 28.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 29.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 30.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 31.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 32.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 33.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 34.md                          | 2 +-
 .../Getaran Mekanik/Blueprint Buku 35.md                          | 4 ++--
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 36.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 37.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 38.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 39.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 40.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 42.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 43.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 44.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 45.md    | 2 +-
 .../Kekuatan Material dan Teori Kegagalan/Blueprint Buku 46.md    | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 47.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 48.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 49.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 52.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 54.md            | 4 ++--
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 56.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 57.md            | 2 +-
 .../Kinematika dan Dinamika Mesin/Blueprint Buku 58.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 59.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 62.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 63.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 64.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 65.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 66.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 67.md            | 2 +-
 .../Metodologi Perancangan Produk/Blueprint Buku 69.md            | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 71.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 72.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 73.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 74.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 75.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 76.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 78.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 80.md                  | 2 +-
 .../Tribologi dan Pelumasan/Blueprint Buku 81.md                  | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 01.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 02.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 03.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 04.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 06.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 07.md     | 4 ++--
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 08.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 10.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 11.md     | 2 +-
 .../Hidrolik, Pneumatik, dan Daya Fluida/Blueprint Buku 12.md     | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 13.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 14.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 15.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 16.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 17.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 19.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 20.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 21.md           | 2 +-
 .../PLC, SCADA, dan Otomasi Pabrik/Blueprint Buku 24.md           | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 25.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 26.md         | 4 ++--
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 27.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 28.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 29.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 30.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 31.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 32.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 33.md         | 2 +-
 .../Robotika dan Sistem Robot Cerdas/Blueprint Buku 34.md         | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 37.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 38.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 39.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 41.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 43.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 44.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 45.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 46.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 47.md                      | 2 +-
 .../Sensor dan Aktuator/Blueprint Buku 48.md                      | 2 +-
 .../Blueprint Buku 50.md                                          | 2 +-
 .../Blueprint Buku 52.md                                          | 2 +-
 .../Blueprint Buku 55.md                                          | 2 +-
 .../Blueprint Buku 56.md                                          | 2 +-
 .../Blueprint Buku 58.md                                          | 2 +-
 .../Sistem Tertanam dan Mikrokontroler/Blueprint Buku 61.md       | 2 +-
 .../Sistem Tertanam dan Mikrokontroler/Blueprint Buku 65.md       | 2 +-
 .../Sistem Tertanam dan Mikrokontroler/Blueprint Buku 67.md       | 2 +-
 .../Sistem Tertanam dan Mikrokontroler/Blueprint Buku 68.md       | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 69.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 70.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 71.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 72.md                     | 4 ++--
 .../Teori Sistem Kendali/Blueprint Buku 73.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 74.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 75.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 76.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 78.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 79.md                     | 2 +-
 .../Teori Sistem Kendali/Blueprint Buku 80.md                     | 2 +-
 .../Mekanika Fluida/Blueprint Buku 02.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 03.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 04.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 06.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 07.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 08.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 09.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 10.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 11.md                          | 2 +-
 .../Mekanika Fluida/Blueprint Buku 12.md                          | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 13.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 14.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 15.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 16.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 17.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 18.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 19.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 20.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 21.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 23.md               | 2 +-
 .../Motor Bakar dan Pembakaran/Blueprint Buku 24.md               | 2 +-
 .../Blueprint Buku 25.md                                          | 2 +-
 .../Blueprint Buku 26.md                                          | 2 +-
 .../Blueprint Buku 27.md                                          | 2 +-
 .../Blueprint Buku 28.md                                          | 2 +-
 .../Blueprint Buku 30.md                                          | 2 +-
 .../Blueprint Buku 31.md                                          | 2 +-
 .../Blueprint Buku 32.md                                          | 4 ++--
 .../Blueprint Buku 33.md                                          | 2 +-
 .../Blueprint Buku 34.md                                          | 2 +-
 .../Blueprint Buku 35.md                                          | 2 +-
 .../Blueprint Buku 36.md                                          | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 37.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 38.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 39.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 40.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 42.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 43.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 44.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 45.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 46.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 47.md              | 2 +-
 .../Perpindahan Kalor dan Massa/Blueprint Buku 48.md              | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 49.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 50.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 51.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 52.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 53.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 54.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 56.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 57.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 58.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 59.md               | 2 +-
 .../Refrigerasi dan Tata Udara/Blueprint Buku 60.md               | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 61.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 62.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 63.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 64.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 65.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 66.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 67.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 68.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 69.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 70.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 71.md                     | 2 +-
 .../Termodinamika Teknik/Blueprint Buku 72.md                     | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 73.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 74.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 75.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 76.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 77.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 78.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 79.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 80.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 81.md             | 2 +-
 .../Turbin, Pompa, dan Kompresor/Blueprint Buku 82.md             | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 01.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 02.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 03.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 05.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 06.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 07.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 08.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 09.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 11.md               | 2 +-
 .../Ilmu dan Rekayasa Material/Blueprint Buku 12.md               | 4 ++--
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 13.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 14.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 15.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 16.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 17.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 18.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 19.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 20.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 21.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 22.md            | 2 +-
 .../Korosi dan Proteksi Permukaan/Blueprint Buku 23.md            | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 24.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 25.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 26.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 27.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 28.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 29.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 30.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 31.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 32.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 33.md         | 2 +-
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 34.md         | 4 ++--
 .../Metalurgi Fisik dan Diagram Fasa/Blueprint Buku 35.md         | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 36.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 37.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 38.md       | 4 ++--
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 39.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 40.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 41.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 42.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 43.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 44.md       | 2 +-
 .../Metalurgi Serbuk dan Material Maju/Blueprint Buku 47.md       | 2 +-
 .../Blueprint Buku 48.md                                          | 2 +-
 .../Blueprint Buku 49.md                                          | 2 +-
 .../Blueprint Buku 50.md                                          | 2 +-
 .../Blueprint Buku 51.md                                          | 2 +-
 .../Blueprint Buku 52.md                                          | 2 +-
 .../Blueprint Buku 53.md                                          | 2 +-
 .../Blueprint Buku 54.md                                          | 2 +-
 .../Blueprint Buku 55.md                                          | 2 +-
 .../Blueprint Buku 56.md                                          | 2 +-
 .../Blueprint Buku 58.md                                          | 2 +-
 .../Blueprint Buku 59.md                                          | 4 ++--
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 60.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 61.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 62.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 63.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 64.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 65.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 66.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 67.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 68.md           | 2 +-
 .../Perlakuan Panas dan Pengerasan/Blueprint Buku 69.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 71.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 72.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 73.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 74.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 75.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 76.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 77.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 78.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 79.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 80.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 81.md           | 2 +-
 .../Polimer, Keramik, dan Komposit/Blueprint Buku 82.md           | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 11.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 12.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 13.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 14.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 15.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 17.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 18.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 19.md        | 2 +-
 .../Analisis Kegagalan Mesin dan FMEA/Blueprint Buku 20.md        | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 62.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 63.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 64.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 66.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 67.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 69.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 70.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 71.md                 | 2 +-
 .../K3 dan Ergonomi Industri/Blueprint Buku 72.md                 | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 42.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 43.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 44.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 45.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 47.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 48.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 49.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 50.md       | 2 +-
 .../Manajemen Aset dan Rekayasa Pabrik/Blueprint Buku 51.md       | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 52.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 53.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 54.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 55.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 56.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 57.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 58.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 59.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 60.md     | 2 +-
 .../Manajemen Energi dan Utilitas Pabrik/Blueprint Buku 61.md     | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 21.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 22.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 23.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 24.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 25.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 26.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 27.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 28.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 29.md              | 2 +-
 .../Manajemen Perawatan dan RCM/Blueprint Buku 31.md              | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 73.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 74.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 75.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 76.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 77.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 78.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 79.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 80.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 81.md            | 2 +-
 .../Otomotif dan Mesin Alat Berat/Blueprint Buku 82.md            | 2 +-
 .../Blueprint Buku 32.md                                          | 2 +-
 .../Blueprint Buku 33.md                                          | 2 +-
 .../Blueprint Buku 34.md                                          | 2 +-
 .../Blueprint Buku 35.md                                          | 2 +-
 .../Blueprint Buku 36.md                                          | 2 +-
 .../Blueprint Buku 37.md                                          | 2 +-
 .../Blueprint Buku 38.md                                          | 2 +-
 .../Blueprint Buku 39.md                                          | 2 +-
 .../Blueprint Buku 40.md                                          | 2 +-
 .../Blueprint Buku 41.md                                          | 2 +-
 .../Teknik Keandalan/Blueprint Buku 01.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 02.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 03.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 04.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 05.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 06.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 07.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 08.md                         | 2 +-
 .../Teknik Keandalan/Blueprint Buku 09.md                         | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 01.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 02.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 03.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 04.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 05.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 06.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 07.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 08.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 09.md             | 2 +-
 .../Manajemen Operasi Manufaktur/Blueprint Buku 10.md             | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 11.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 12.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 13.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 14.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 15.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 16.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 18.md      | 2 +-
 .../Manufaktur Aditif dan Pencetakan 3D/Blueprint Buku 20.md      | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 21.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 22.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 23.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 24.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 25.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 26.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 27.md            | 4 ++--
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 28.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 29.md            | 2 +-
 .../Metrologi dan Inspeksi Teknik/Blueprint Buku 30.md            | 4 ++--
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 31.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 32.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 33.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 34.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 35.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 36.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 37.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 38.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 39.md | 2 +-
 .../Pengecoran, Tempa, dan Pembentukan Logam/Blueprint Buku 40.md | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 41.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 42.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 43.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 44.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 45.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 46.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 47.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 48.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 49.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 50.md              | 2 +-
 .../Pengelasan dan Penyambungan/Blueprint Buku 51.md              | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 52.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 53.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 54.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 55.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 56.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 57.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 58.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 59.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 60.md          | 2 +-
 .../Pengendalian Mutu dan Six Sigma/Blueprint Buku 61.md          | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 62.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 63.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 64.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 65.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 66.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 67.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 69.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 70.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 71.md  | 2 +-
 .../Sistem Produksi dan Penanganan Material/Blueprint Buku 72.md  | 4 ++--
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 73.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 74.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 75.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 76.md              | 4 ++--
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 77.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 78.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 79.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 80.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 81.md              | 2 +-
 .../Teknologi Pemesinan dan CNC/Blueprint Buku 82.md              | 2 +-
 435 files changed, 451 insertions(+), 451 deletions(-)
```

`git status --short` setelah commit blueprint dan sebelum laporan ditulis: tidak menghasilkan keluaran (pohon kerja bersih).

## 8. Pernyataan

`LAPORAN_AUDIT/`, paket Auditor, dan aturan CI tidak diubah. Tidak ada blueprint baru, dihapus, dipindah, atau diganti nama; tidak ada bab, subbab, atau Brief baru. Tidak ada PR, merge ke `main`, atau push ke branch Auditor.
