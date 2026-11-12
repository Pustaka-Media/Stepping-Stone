# INSTRUKSI AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Rekayasa Terapan dan Keandalan (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan terakhir yang diketahui: `627d141`; verifikasi dengan `git log --oneline -10` setelah fetch). Ambil branch ini dari remote dan baca berkasnya di sana — jangan mengaudit salinan chat.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (baca sebelum menilai)

- Tahap ini adalah tahap **blueprint stub**: setiap berkas hanya memuat `<summary><h1>judul naskah</h1></summary>` dan satu paragraf `**Batas Cakupan:**`. Itu **memang disengaja**. JANGAN menuntut kelengkapan Bab 18–24, Subbab 5–7, atau Brief 8 label — pembangunan penuh blueprint adalah tahap berikutnya dan belum jadi objek audit ini.
- Bidang 02 sedang dibangun dari nol; riset sengaja dilakukan "sekedarnya" lewat internet untuk menentukan judul + batas cakupan (silabus keandalan/reliability, RCM/CBM/PDM, ISO 55000/ISO 50001, SMK3/PP 50 Tahun 2012/ISO 45001, fleet & alat berat). Penomoran Buku 01–82 berlanjut lintas rumpun dalam cabang ini (pola Matematika per cabang); cabang berikutnya (Teknik Produksi dan Manufaktur) nanti mulai lagi dari 01.
- Lokasi: `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/`.
- Acuan format: blueprint stub yang sama ada di `01. MATEMATIKA` (ratusan berkas) — bandingkan pola, bukan isi.
- Cabang ini adalah cabang keempat bidang 02 yang dibangun (setelah Konstruksi `b345572`, Kontrol Mekatronika dan Robotika `b21ce57`, Konversi Energi dan Termofluida tuntas di `51b3c57`). Cabang sebelumnya (Konstruksi, Kontrol, Konversi) SUDAH diaudit; jangan membuka ulang temuannya kecuali terkait irisan dengan cabang ini.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya, dari awal sampai akhir)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Teknik Keandalan | 10 | 01–10 |
| Analisis Kegagalan Mesin dan FMEA | 10 | 11–20 |
| Manajemen Perawatan dan RCM | 11 | 21–31 |
| Perawatan Prediktif dan Condition Monitoring | 10 | 32–41 |
| Manajemen Aset dan Rekayasa Pabrik | 10 | 42–51 |
| Manajemen Energi dan Utilitas Pabrik | 10 | 52–61 |
| K3 dan Ergonomi Industri | 11 | 62–72 |
| Otomotif dan Mesin Alat Berat | 10 | 73–82 |

File referensi yang boleh dibaca (jangan ubah): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub & pola lengkap), `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md` (standar induk), `BLUEPRINT_PRODUKSI_EBOOK/README.md`, serta stub cabang lain bidang 02 yang sudah ada (`Konstruksi dan Perancangan Mekanikal/**`, `Kontrol Mekatronika dan Robotika/**`, `Konversi Energi dan Termofluida/**`) — hanya untuk memeriksa irisan lintas cabang.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is): jangan mengedit; jangan mengusulkan penulisan ulang total; saran harus berupa perbaikan terarah (ubah judul / ubah batas / pindahkan topik), bukan "tulis ulang semua".
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat. Temuan format hanya boleh untuk: markup rusak/tidak konsisten, label `**Batas Cakupan:**` hilang, atau judul kosong.
4. Jangan mengarang sumber/standar/ISO; bila suatu klaim teknis (mis. standar, persamaan) meragukan, tandai sebagai "perlu verifikasi" dan sebut ketidakpastiannya. Catatan khusus: beberapa standar sengaja ditandai `[PERLU VERIFIKASI]` (mis. edisi IEC 60300/ISO 14224/OREDA, API RP 580/581/510/570/653/579, SAE JA1011/JA1012, AIAG-VDA FMEA 2019, ISO 7243 WBGT, ISO 4406, NIOSH lifting equation 1994, SMK3 PP 50 Tahun 2012, ISO 20816-1:2016 seri lengkap, ISO 55000/55001/55002:2014, ISO 50001:2018, ISO 50002/50003, ISO 45001:2018, homolasi kendaraan, dan RULA/REBA) — itu jujur, bukan kesalahan. Jangan menuntut tahun/edisi yang pasti bila berkas sengaja tidak menyatakannya.
5. Jangan menyalin isi 82 berkas ke dalam laporan (path + judul cukup); kutip bukti seperlunya, maksimal 1–2 kalimat per kutipan.

## 4. Lensa audit (wajib, tiga-tiganya)

### Lensa 1 — Kualitas Buku
- Apakah judul naskah spesifik, unik, jujur (tidak menjanjikan cakupan yang tidak dibahas), dan layak pakai sebagai cetak biru produksi + judul penjualan?
- Apakah `**Batas Cakupan:**` eksplisit, jelas, tidak ambigu, konsisten dengan judulnya, dan menyebutkan batasan antarbuku/antar-rumpun dengan rujukan yang benar (rumpun/buku yang dirujuk benar-benar ada dan memuat topiknya)?
- Apakah pembagian 10–11 buku per rumpun dan urutan 01–82 masuk akal sebagai urutan kurikulum?
- Apakah ada kesalahan teknis material di dalam isi `**Batas Cakupan:**` (istilah, standar, nama metode)?

### Lensa 2 — Tumpang tindih (prioritas utama)
Petakan dan laporkan setiap pasang buku/rumpun yang cakupannya beririsan, termasuk:
- Antarbuku dalam satu rumpun.
- Antarbuku antar-rumpun dalam cabang ini (contoh yang perlu diperiksa: RCA — Kegagalan Buku 12 vs FMEA Buku 14 vs RCM Buku 22 vs investigasi insiden Buku 71; metode OEE/KPI — Perawatan Buku 25 vs availability/maintainability Keandalan Buku 07; CBM teknologi per teknologi — PDM 32–41 vs penerapan CBM di RCM Buku 27 vs CMMS integrasi Buku 24/39/41; getaran untuk inspeksi — PDM Buku 33 vs Getaran Mekanik di Konstruksi vs dinamika rotor Buku 81 Konversi; pelumasan/analisa oli — PDM Buku 34 vs Tribologi dan Pelumasan di Konstruksi vs hidrolik oil di Kontrol; presisi maintenance alignment/balancing — PDM Buku 38 vs Elemen Mesin/Getaran; FMEA desain — Kegagalan Buku 14 vs RCM Buku 22 vs FRACAS Buku 09; biaya kegagalan — Kegagalan Buku 17 vs Manfaat PDM Buku 41 vs LCC Buku 43; manajemen aset vs manajemen energi utilitas — Aset 47/55 vs Energi 52–61; K3 keselamatan mesin — Buku 69 vs Kontrol B22 (ISO 13849) vs Robotika; ergonomi — Buku 66/67/68 vs psikologi bidang 12; alat berat vs otomotif — Buku 73–82 internal; alat berat hidrolik — Buku 79 vs Hidrolik di Kontrol (berbeda cakupan: aplikasi vs sirkuit penuh); investigasi insiden keselamatan — Buku 71 vs investigasi kegagalan teknis Buku 12/13).
- Indikasi tumpang tindih ke cabang/bidang lain (dilaporkan sebagai catatan, dengan batas yang diusulkan). Perhatikan khusus: rujukan lintas-cabang WAJIB menyebut cabang/bidang/rumpun secara eksplisit (contoh pola benar: "milik Buku 36 di Konversi Energi dan Termofluida", "milik bidang 04 KELISTRIKAN", "milik rumpun Pengujian Material dan Analisis Kegagalan di Material dan Metalurgi"). Rujukan berbentuk "milik Buku NN" TANPA nama cabang untuk buku di luar 1–82 di cabang ini adalah temuan (ambiguitas identitas buku).
Untuk setiap irisan: nyatakan buku mana yang **memiliki** topik dan buku mana yang **tidak**, dengan usulan bahasa batas yang konkret dan siap tempel ke berkas target.

### Lensa 3 — Duplikat
- Judul identik/mirip dengan fungsi sama; dua buku dengan cakupan efektif sama; isi `**Batas Cakupan:**` yang menduplikasi satu sama lain; rujukan lintas-buku yang saling menunjuk tanpa keputusan pemilik topik.

## 5. Cara kerja
1. Fetch branch `arena/a15e9b7e-stepping-stone` dari remote; baca seluruh 82 berkas (bukan hanya daftar judul / `grep`).
2. Susun tabel hasil pemeriksaan 82 buku (lulus / perlu perbaikan + alasan singkat).
3. Kumpulkan temuan dengan ID, tingkat prioritas **P0** (menghalangi pemakaian), **P1** (harus diperbaiki sebelum pembangunan penuh), **P2** (penyempurnaan), lokasi lengkap (path + nomor buku), kutipan bukti, penjelasan, dampak, rekomendasi spesifik (judul/batas usulan yang konkret), dan cara verifikasi perbaikan.
4. Pisahkan fakta terverifikasi vs interpretasi/kebutuhan konfirmasi. Cantumkan keterbatasan audit secara eksplisit.
5. Akhiri dengan rekomendasi: apakah cabang ini layak dilanjutkan ke cabang berikutnya (Teknik Produksi dan Manufaktur, sesuai urutan alfabet) setelah perbaikan, dan urutan perbaikan yang disarankan.
