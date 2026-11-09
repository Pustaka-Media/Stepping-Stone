# INSTRUKSI AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Kontrol Mekatronika dan Robotika (Buku 01–80)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan terakhir yang diketahui: `8856e84`; verifikasi dengan `git log --oneline -3` setelah fetch). Ambil branch ini dari remote dan baca berkasnya di sana — jangan mengaudit salinan chat.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (baca sebelum menilai)

- Tahap ini adalah tahap **blueprint stub**: setiap berkas hanya memuat `<summary><h1>judul naskah</h1></summary>` dan satu paragraf `**Batas Cakupan:**`. Itu **memang disengaja**. JANGAN menuntut kelengkapan Bab 18–24, Subbab 5–7, atau Brief 8 label — pembangunan penuh blueprint adalah tahap berikutnya dan belum jadi objek audit ini.
- Bidang 02 sedang dibangun dari nol (tidak ada riset tersambung untuk cabang ini; riset sengaja dilakukan "sekedarnya" lewat internet untuk menentukan judul + batas cakupan). Penomoran Buku 01–80 berlanjut lintas rumpun dalam cabang ini (pola Matematika per cabang); cabang berikutnya nanti mulai lagi dari 01.
- Lokasi: `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Kontrol Mekatronika dan Robotika/`.
- Acuan format: blueprint stub yang sama ada di `01. MATEMATIKA` (ratusan berkas) — bandingkan pola, bukan isi.

## 2. Berkas target (80 berkas, WAJIB dibaca seluruhnya, dari awal sampai akhir)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Hidrolik, Pneumatik, dan Daya Fluida | 12 | 01–12 |
| PLC, SCADA, dan Otomasi Pabrik | 12 | 13–24 |
| Robotika dan Sistem Robot Cerdas | 12 | 25–36 |
| Sensor dan Aktuator | 12 | 37–48 |
| Sistem Mekatronika dan Integrasi Mesin Cerdas | 10 | 49–58 |
| Sistem Tertanam dan Mikrokontroler | 10 | 59–68 |
| Teori Sistem Kendali | 12 | 69–80 |

File referensi yang boleh dibaca (jangan ubah): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub & pola lengkap), `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md` (standar induk), `BLUEPRINT_PRODUKSI_EBOOK/README.md`.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is): jangan mengedit; jangan mengusulkan penulisan ulang total; saran harus berupa perbaikan terarah (ubah judul / ubah batas / pindahkan topik), bukan "tulis ulang semua".
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat. Temuan format hanya boleh untuk: markup rusak/tidak konsisten, label `**Batas Cakupan:**` hilang, atau judul kosong.
4. Jangan mengarang sumber/standar/ISO; bila suatu klaim teknis (mis. standar, persamaan) meragukan, tandai sebagai "perlu verifikasi" dan sebut ketidakpastiannya.
5. Jangan menyalin isi 80 berkas ke dalam laporan (path + judul cukup); kutip bukti seperlunya, maksimal 1–2 kalimat per kutipan.

## 4. Lensa audit (wajib, tiga-tiganya)

### Lensa 1 — Kualitas Buku
- Apakah judul naskah spesifik, unik, jujur (tidak menjanjikan cakupan yang tidak dibahas), dan layak pakai sebagai cetak biru produksi + judul penjualan?
- Apakah `**Batas Cakupan:**` eksplisit, jelas, tidak ambigu, konsisten dengan judulnya, dan menyebutkan batasan antarbuku/antar-rumpun dengan rujukan yang benar (rumpun/buku yang dirujuk benar-benar ada)?
- Apakah pembagian 5–12 buku per rumpun dan urutan 01–80 masuk akal sebagai urutan kurikulum?
- Apakah ada kesalahan teknis material di dalam isi `**Batas Cakupan:**` (istilah, standar, nama metode)?

### Lensa 2 — Tumpang tindih (prioritas utama)
Petakan dan laporkan setiap pasang buku/rumpun yang cakupannya beririsan, termasuk:
- Antarbuku dalam satu rumpun.
- Antarbuku antar-rumpun dalam cabang ini (contoh yang perlu diperiksa: aliran udara tekan & keselamatan — Hidrolik Buku 12 vs PLC Buku 22; loop PID — Teori Sistem Kendali Buku 74 vs Sensor dan Aktuator Buku 44 vs PLC Buku 19; protokol internal mesin — Mekatronika Buku 53 (CAN/LIN) vs Sistem Tertanam Buku 62 (UART/SPI/I2C) vs PLC Buku 20; keselamatan robotik — Robotika Buku 34 vs PLC Buku 22 vs Hidrolik Buku 12; sensor — Robotika Buku 32 vs Sensor dan Aktuator Buku 37–48; HMI — Mekatronika Buku 54 vs PLC Buku 21; keselamatan fungsional — PLC Buku 22 vs Mekatronika Buku 56 vs Hidrolik Buku 12).
- Indikasi tumpang tindih ke cabang/bidang lain (dilaporkan sebagai catatan, dengan batas yang diusulkan).
Untuk setiap irisan: nyatakan buku mana yang **memiliki** topik dan buku mana yang **tidak**, dengan usulan bahasa batas yang konkret dan siap tempel ke berkas target.

### Lensa 3 — Duplikat
- Judul identik/mirip dengan fungsi sama; dua buku dengan cakupan efektif sama; isi `**Batas Cakupan:**` yang menduplikasi satu sama lain; rujukan lintas-buku yang saling menunjuk tanpa keputusan pemilik topik.

## 5. Cara kerja
1. Fetch branch `arena/a15e9b7e-stepping-stone` dari remote; baca seluruh 80 berkas (bukan hanya daftar judul / `grep`).
2. Susun tabel hasil pemeriksaan 80 buku (lulus / perlu perbaikan + alasan singkat).
3. Kumpulkan temuan dengan ID, tingkat prioritas **P0** (menghalangi pemakaian), **P1** (harus diperbaiki sebelum pembangunan penuh), **P2** (penyempurnaan), lokasi lengkap (path + nomor buku), kutipan bukti, penjelasan, dampak, rekomendasi spesifik (judul/batas usulan yang konkret), dan cara verifikasi perbaikan.
4. Pisahkan fakta terverifikasi vs interpretasi/kebutuhan konfirmasi. Cantumkan keterbatasan audit secara eksplisit.
5. Akhiri dengan rekomendasi: apakah cabang ini layak dilanjutkan ke cabang berikutnya (Konversi Energi dan Termofluida) setelah perbaikan, dan urutan perbaikan yang disarankan.

## 6. Struktur laporan (satu blok kode Markdown, di dalamnya boleh ada heading dan tabel)
1. Ringkasan eksekutif + status kelayakan tahap stub (LAYAK / LAYAK DENGAN REVISI / BELUM LAYAK) dengan alasan.
2. Tabel 80 buku: nomor | judul | status (lulus/perlu perbaikan) | catatan ringkas.
3. Temuan per lensa (Kualitas Buku / Tumpang tindih / Duplikat), dikelompokkan per prioritas P0/P1/P2, dengan bukti dan rekomendasi konkret.
4. Peta irisan antarbuku/antar-rumpun + usulan revisi batas yang siap diterapkan ke berkas target.
5. Rencana tindak lanjut (urutan perbaikan) + jawaban eksplisit: "boleh lanjut cabang berikutnya?" (ya/tidak/ya-setelah-perbaikan).
6. Keterbatasan audit (apa yang TIDAK diperiksa).

Catatan: jangan buat temuan demi mengisi laporan; jika nol temuan pada suatu lensa, katakan demikian. Jangan menyertakan pujian atau bagian yang sudah benar di luar keperluan tabel.
