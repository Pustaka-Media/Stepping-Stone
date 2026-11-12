# INSTRUKSI AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Konversi Energi dan Termofluida (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan terakhir yang diketahui: `0a31665`; verifikasi dengan `git log --oneline -3` setelah fetch). Ambil branch ini dari remote dan baca berkasnya di sana — jangan mengaudit salinan chat.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (baca sebelum menilai)

- Tahap ini adalah tahap **blueprint stub**: setiap berkas hanya memuat `<summary><h1>judul naskah</h1></summary>` dan satu paragraf `**Batas Cakupan:**`. Itu **memang disengaja**. JANGAN menuntut kelengkapan Bab 18–24, Subbab 5–7, atau Brief 8 label — pembangunan penuh blueprint adalah tahap berikutnya dan belum jadi objek audit ini.
- Bidang 02 sedang dibangun dari nol; riset sengaja dilakukan "sekedarnya" lewat internet untuk menentukan judul + batas cakupan (kurikulum S1 Teknik Mesin: FM/Motor Bakar/Konversi Energi; LMSpada Kemendikbud TFI2C3; GTU Turbo Machines 3171927; ITS/Unesa/Unissula EBT). Penomoran Buku 01–82 berlanjut lintas rumpun dalam cabang ini (pola Matematika per cabang); cabang berikutnya nanti mulai lagi dari 01.
- Lokasi: `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konversi Energi dan Termofluida/`.
- Acuan format: blueprint stub yang sama ada di `01. MATEMATIKA` (ratusan berkas) — bandingkan pola, bukan isi.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya, dari awal sampai akhir)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Mekanika Fluida | 12 | 01–12 |
| Motor Bakar dan Pembakaran | 12 | 13–24 |
| Pembangkit Daya Termal dan Mesin Energi Terbarukan | 12 | 25–36 |
| Perpindahan Kalor dan Massa | 12 | 37–48 |
| Refrigerasi dan Tata Udara | 12 | 49–60 |
| Termodinamika Teknik | 12 | 61–72 |
| Turbin, Pompa, dan Kompresor | 10 | 73–82 |

File referensi yang boleh dibaca (jangan ubah): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub & pola lengkap), `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md` (standar induk), `BLUEPRINT_PRODUKSI_EBOOK/README.md`.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is): jangan mengedit; jangan mengusulkan penulisan ulang total; saran harus berupa perbaikan terarah (ubah judul / ubah batas / pindahkan topik), bukan "tulis ulang semua".
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat. Temuan format hanya boleh untuk: markup rusak/tidak konsisten, label `**Batas Cakupan:**` hilang, atau judul kosong.
4. Jangan mengarang sumber/standar/ISO; bila suatu klaim teknis (mis. standar, persamaan) meragukan, tandai sebagai "perlu verifikasi" dan sebut ketidakpastiannya. Catatan khusus: beberapa standar sengaja ditandai `[PERLU VERIFIKASI]` (mis. ASHRAE Standard 15, ISO 5149, regulasi emisi Euro 6/7, API/ASME, SNI terkait) — itu jujur, bukan kesalahan.
5. Jangan menyalin isi 82 berkas ke dalam laporan (path + judul cukup); kutip bukti seperlunya, maksimal 1–2 kalimat per kutipan.

## 4. Lensa audit (wajib, tiga-tiganya)

### Lensa 1 — Kualitas Buku
- Apakah judul naskah spesifik, unik, jujur (tidak menjanjikan cakupan yang tidak dibahas), dan layak pakai sebagai cetak biru produksi + judul penjualan?
- Apakah `**Batas Cakupan:**` eksplisit, jelas, tidak ambigu, konsisten dengan judulnya, dan menyebutkan batasan antarbuku/antar-rumpun dengan rujukan yang benar (rumpun/buku yang dirujuk benar-benar ada dan memuat topiknya)?
- Apakah pembagian 10–12 buku per rumpun dan urutan 01–82 masuk akal sebagai urutan kurikulum?
- Apakah ada kesalahan teknis material di dalam isi `**Batas Cakupan:**` (istilah, standar, nama metode)?

### Lensa 2 — Tumpang tindih (prioritas utama)
Petakan dan laporkan setiap pasang buku/rumpun yang cakupannya beririsan, termasuk:
- Antarbuku dalam satu rumpun.
- Antarbuku antar-rumpun dalam cabang ini (contoh yang perlu diperiksa: siklus termal — Termodinamika 61–72 vs Pembangkit 25–36 vs Motor Bakar 13–24; turbin sebagai mesin vs turbin sebagai komponen pembangkit — Turbin 73–76 vs Pembangkit 25–26/32; ketel/HRSG — Buku 36 vs Termodinamika Buku 67; turbocharger — Motor Bakar Buku 19 vs Turbin Buku 75/80; refrigerasi vs termodinamika siklus refrigerasi — Refrigerasi Buku 49 vs Termodinamika Buku 68; heat exchanger — Perpindahan Kalor Buku 42 vs Refrigerasi Buku 52; psikrometri — Buku 53 vs Perpindahan Massa Buku 44; CFD — Mekanika Fluida Buku 12 vs Perpindahan Kalor Buku 39/46; pompa — Mekanika Fluida Buku 07–08 vs Turbin/Pompa Buku 77–78; surge/stall — Buku 80 vs Buku 81; kompresor — Buku 51 vs Buku 79–80; pembuangan panas elektronik — Perpindahan Kalor Buku 47 vs Elektronika bidang 04).
- Indikasi tumpang tindih ke cabang/bidang lain (dilaporkan sebagai catatan, dengan batas yang diusulkan).
Untuk setiap irisan: nyatakan buku mana yang **memiliki** topik dan buku mana yang **tidak**, dengan usulan bahasa batas yang konkret dan siap tempel ke berkas target.

### Lensa 3 — Duplikat
- Judul identik/mirip dengan fungsi sama; dua buku dengan cakupan efektif sama; isi `**Batas Cakupan:**` yang menduplikasi satu sama lain; rujukan lintas-buku yang saling menunjuk tanpa keputusan pemilik topik.

## 5. Cara kerja
1. Fetch branch `arena/a15e9b7e-stepping-stone` dari remote; baca seluruh 82 berkas (bukan hanya daftar judul / `grep`).
2. Susun tabel hasil pemeriksaan 82 buku (lulus / perlu perbaikan + alasan singkat).
3. Kumpulkan temuan dengan ID, tingkat prioritas **P0** (menghalangi pemakaian), **P1** (harus diperbaiki sebelum pembangunan penuh), **P2** (penyempurnaan), lokasi lengkap (path + nomor buku), kutipan bukti, penjelasan, dampak, rekomendasi spesifik (judul/batas usulan yang konkret), dan cara verifikasi perbaikan.
4. Pisahkan fakta terverifikasi vs interpretasi/kebutuhan konfirmasi. Cantumkan keterbatasan audit secara eksplisit.
5. Akhiri dengan rekomendasi: apakah cabang ini layak dilanjutkan ke cabang berikutnya (Rekayasa Terapan dan Keandalan, sesuai urutan alfabet) setelah perbaikan, dan urutan perbaikan yang disarankan.
