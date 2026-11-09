# INSTRUKSI AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Teknik Produksi dan Manufaktur (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `ad35b18`; pembangunan per rumpun `18c401c`…`c204055`; klausa balik `ad35b18`). Verifikasi dengan `git log --oneline -10` setelah fetch.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (baca sebelum menilai)

- Tahap ini adalah tahap **blueprint stub**: setiap berkas hanya memuat `<summary><h1>judul naskah</h1></summary>` dan satu paragraf `**Batas Cakupan:**`. Itu **memang disengaja**. JANGAN menuntut kelengkapan Bab 18–24, Subbab 5–7, atau Brief 8 label — pembangunan penuh blueprint adalah tahap berikutnya dan belum jadi objek audit ini.
- Ini cabang **kelima** Bidang 02 yang dibangun (urutan pengerjaan: Konstruksi `b345572`, Kontrol Mekatronika dan Robotika `b21ce57`, Konversi Energi dan Termofluida `51b3c57`, Rekayasa Terapan dan Keandalan `34b5bcb`). **Material dan Metalurgi (M) belum dibangun** — seluruh rujukan ke cabang itu di berkas target adalah **rujukan maju**; WAJIB menyebut cabang + rumpun secara eksplisit, TIDAK BOLEH berupa “Buku NN” bernomor.
- **Rekayasa Terapan dan Keandalan SUDAH ADA** dan sudah dua ronde diaudit. Rujukan ke sana di berkas target menyebut cabangnya dan/atau `Buku NN di Rekayasa Terapan dan Keandalan`. Verifikasi bahwa topik pada `Buku NN di Rekayasa …` yang dirujuk BENAR-BENAR menjadi cakupan buku itu (cek judul dan Batas Cakupannya setelah fetch):
  - `Buku 08` = Keandalan yang Tumbuh: Test–Analyze–Fix dan Model Pertumbuhan → ditunjuk B21 (metrologi).
  - `Buku 12` = Lima Mengapa dan Tulang Ikan: RCA Praktis → ditunjuk B55, B58 (sebagai pembeda konteks fishbone).
  - `Buku 13` = Jejak di Tempat Kejadian: Investigasi Kegagalan Terstruktur → ditunjuk B71? — **hati-hati:** B58 juga menyebut Buku 71 (Belajar dari Kecelakaan: Investigasi Insiden); verifikasi kecocokannya.
  - `Buku 14` = FMEA dan FMECA → ditunjuk B57.
  - `Buku 17` = Biaya Kegagalan → ditunjuk B57.
  - `Buku 25` = KPI Perawatan: MTBF, MTTR, dan OEE → ditunjuk B05, B72 (OEE).
  - `Buku 38` = Lurus dan Seimbang: Precision Maintenance sebagai Pencegahan → ditunjuk B66.
  - `Buku 62` = SMK3 dan ISO 45001 → ditunjuk B50, B59, B62? (cek per berkas).
  - `Buku 63` = JSA dan HIRADC → tidak dirujuk; B63 dokumen ini (BN?) — verifikasi.
  - `Buku 66–68` = ergonomi (antropometri, MMH, kognitif) → ditunjuk B63, B67.
  - `Buku 70` = Izin Kerja (PTW) → ditunjuk B50.
  - `Buku 71` = Belajar dari Kecelakaan → ditunjuk B58.
  - `Buku 73` = Kendaraan Masa Kini: Sistem dan Arsitektur → ditunjuk B09.
  Semua rujukan BENAR berbentuk “Buku NN di Rekayasa Terapan dan Keandalan”. Verifikasi kecocokan topik–rujukan judul per judul; peta rujukan aktual (hasil grep Eksekutor):
  - `Buku 05` (cabang ini) → Rekayasa **Buku 25** (KPI Perawatan: MTBF, MTTR, dan OEE) — konteks OEE; tidak menjanjikan OEE sebagai isi utama.
  - `Buku 09` → Rekayasa **Buku 73** (Kendaraan Masa Kini: Sistem dan Arsitektur).
  - `Buku 10` → Rekayasa **Buku 62** (SMK3 dan ISO 45001).
  - `Buku 21` → Rekayasa **Buku 08** (Keandalan yang Tumbuh: Test–Analyze–Fix dan Model Pertumbuhan).
  - `Buku 50` → Rekayasa **Buku 70** (Izin Kerja: Panas, Ruang Terbatas, dan Ketinggian).
  - `Buku 55` → Rekayasa **Buku 12** (Lima Mengapa dan Tulang Ikan: RCA Praktis).
  - `Buku 57` → Rekayasa **Buku 14** (FMEA dan FMECA) dan **Buku 17** (Biaya Kegagalan: Menghitung Kerugian dan Prioritas).
  - `Buku 58` → Rekayasa **Buku 12–13** (RCA; Jejak di Tempat Kejadian) dan **Buku 71** (Belajar dari Kecelakaan: Investigasi Insiden).
  - `Buku 59` → Rekayasa **Buku 62** (SMK3 dan ISO 45001).
  - `Buku 63` → Rekayasa **Buku 66–68** (antropometri; ergonomi beban kerja; ergonomi kognitif) dan khususnya **Buku 67** (MMH).
  - `Buku 66` → Rekayasa **Buku 38** (Lurus dan Seimbang: Precision Maintenance sebagai Pencegahan).
  - `Buku 67` → Rekayasa **Buku 67** (ergonomi MMH — nomor kebetulan sama).
  - `Buku 72` → Rekayasa **Buku 25** (OEE) — dua kali disebut dalam satu berkas.
  Catatan kebetulan nomor (**Buku 25→25, Buku 67→67**) sudah ditangani konvensi penulisan “di Rekayasa Terapan dan Keandalan”; tetap waspada, tapi bukan temuan selama cabang disebut.
- Lima klausa balik ke Rekayasa Terapan dan Keandalan sudah disisipkan Eksekutor (B21, B55/B57, B63, B66, B09) — auditor tidak perlu meminta; cukup **verifikasi** keberadaan dan kecocokan topiknya.
- Rujukan lintas-cabang memakai konvensi “Buku NN di &lt;Cabang&gt;” untuk luar cabang; untuk bidang lain menyebut bidangnya (mis. “bidang 04 KELISTRIKAN”, “bidang 10 TEKNIK SIPIL”).
- Penomoran Buku 01–82 berlanjut lintas rumpun dalam cabang ini (pola Matematika per cabang); cabang berikutnya (Material dan Metalurgi) nanti mulai lagi dari 01.
- Lokasi: `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Teknik Produksi dan Manufaktur/`.
- Acuan format: blueprint stub yang sama ada di `01. MATEMATIKA` (ratusan berkas) — bandingkan pola, bukan isi.
- Riset dilakukan “sekedarnya” (kurikulum S1 Pendidikan Teknik Mesin UM/Unesa; metrologi industri, pengecoran/pengelasan, SMK3). Judul diutamakan jujur-teknis Bahasa Indonesia.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya, dari awal sampai akhir)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Manajemen Operasi Manufaktur | 10 | 01–10 |
| Manufaktur Aditif dan Pencetakan 3D | 10 | 11–20 |
| Metrologi dan Inspeksi Teknik | 10 | 21–30 |
| Pengecoran, Tempa, dan Pembentukan Logam | 10 | 31–40 |
| Pengelasan dan Penyambungan | 11 | 41–51 |
| Pengendalian Mutu dan Six Sigma | 10 | 52–61 |
| Sistem Produksi dan Penanganan Material | 11 | 62–72 |
| Teknologi Pemesinan dan CNC | 10 | 73–82 |

File referensi yang boleh dibaca (jangan ubah): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub & pola lengkap), `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/**` (cabang yang SUDAH ADA — hanya untuk memeriksa irisan lintas cabang; jangan mengaudit ulang cabang itu), `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/{Konstruksi dan Perancangan Mekanikal,Kontrol Mekatronika dan Robotika,Konversi Energi dan Termofluida}/**` (sama), `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md` (standar induk), `BLUEPRINT_PRODUKSI_EBOOK/README.md`.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is): jangan mengedit; jangan mengusulkan penulisan ulang total; saran harus berupa perbaikan terarah (ubah judul / ubah batas / pindahkan topik), bukan "tulis ulang semua".
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat. Temuan format hanya boleh untuk: markup rusak/tidak konsisten, label `**Batas Cakupan:**` hilang, atau judul kosong.
4. Jangan mengarang sumber/standar/ISO; bila suatu klaim teknis (mis. standar, persamaan) meragukan, tandai sebagai "perlu verifikasi" dan sebut ketidakpastiannya. Catatan khusus: berkas target sengaja memuat **8** penanda `[PERLU VERIFIKASI]` (B11, B18, B21, B26 ×1, B27, B30, B50, B51) — itu jujur, bukan kesalahan. Beberapa standar teknis sengaja ditulis TANPA tahun/edisi (mis. ISO 9001:2015, IATF 16949:2016, ISO/IEC 17025, ISO 1101, AWS D1.1, ISO 5817, ISO 15614, ISO 3834, ISO 286, ISO/ASTM 52900, AIAG MSA-4, ANSI/ASQ Z1.4) — jangan menuntut tahun bila berkas tidak menyatakannya.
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
- Antarbuku antar-rumpun dalam cabang ini (contoh yang perlu diperiksa: MSA Buku 29 vs capability Buku 53 vs SPC Buku 54 — siapa pemilik apa; fishbone Buku 55/B58 konteks mutu vs Buku 12 cabang Rekayasa; B10 kaizen vs B55 DMAIC vs B52 TQM; OEE Buku 05 (pointer) vs KPI Rekayasa B25; B65 persediaan vs B04 JIT vs B07 MRP; B66 konveyor vs B67 forklift/crane vs B68 AGV/AS/RS vs Buku 38 Rekayasa; B03 lean vs B64 cellular vs B63 line balancing; B11–20 AM vs rumpun Metalurgi Serbuk dan Material Maju di Material dan Metalurgi (produksi serbuk di sana, parameter proses di sini); B34 cacat cor vs NDT rumpun Pengujian Material dan Analisis Kegagalan; B49 NDT las vs rumpun Pengujian Material dan Analisis Kegagalan; B50 K3 las vs Buku 70 Rekayasa (izin kerja) vs Buku 62 Rekayasa (SMK3); B41–51 pengelasan vs rumpun Metalurgi Fisik dan Diagram Fasa (HAZ/sensitisasi); B73–82 machining vs rumpun Gambar Teknik, CAD, dan Simulasi di Konstruksi (CAD/CAM) vs rumpun Getaran Mekanik (chatter) vs B79 CAM vs B80 5-axis vs B81 non-tradisional; B33 die casting/lost-wax vs Metalurgi Serbuk; B17 DFAM vs rumpun Metodologi Perancangan Produk; B09/B72 studi kasus otomotif vs Buku 73 Rekayasa).
- Indikasi tumpang tindih ke cabang/bidang lain (dilaporkan sebagai catatan, dengan batas yang diusulkan). Perhatikan khusus: rujukan lintas-cabang WAJIB menyebut cabang/bidang/rumpun secara eksplisit. Rujukan berbentuk “Buku NN” TANPA nama cabang untuk buku di luar 01–82 **di cabang ini** adalah temuan (ambiguitas identitas buku). Untuk rujukan ke cabang yang BELUM ADA isinya (Material dan Metalurgi): wajib menyebut cabang + rumpun, tanpa nomor buku — bila ada nomor buku di sana, itu temuan.
Untuk setiap irisan: nyatakan buku mana yang **memiliki** topik dan buku mana yang **tidak**, dengan usulan bahasa batas yang konkret dan siap tempel ke berkas target.

### Lensa 3 — Duplikat
- Judul identik/mirip dengan fungsi sama; dua buku dengan cakupan efektif sama; isi `**Batas Cakupan:**` yang menduplikasi satu sama lain; rujukan lintas-buku yang saling menunjuk tanpa keputusan pemilik topik.

## 5. Cara kerja
1. Fetch branch `arena/a15e9b7e-stepping-stone` dari remote; baca seluruh 82 berkas (bukan hanya daftar judul / `grep`).
2. Susun tabel hasil pemeriksaan 82 buku (lulus / perlu perbaikan + alasan singkat).
3. Kumpulkan temuan dengan ID, tingkat prioritas **P0** (menghalangi pemakaian), **P1** (harus diperbaiki sebelum pembangunan penuh), **P2** (penyempurnaan), lokasi lengkap (path + nomor buku), kutipan bukti, penjelasan, dampak, rekomendasi spesifik (judul/batas usulan yang konkret), dan cara verifikasi perbaikan.
4. Pisahkan fakta terverifikasi vs interpretasi/kebutuhan konfirmasi (bila ada pertanyaan untuk Operator, nomori q1, q2, dst.). Cantumkan keterbatasan audit secara eksplisit.
5. Akhiri dengan rekomendasi: apakah cabang ini layak dilanjutkan ke cabang berikutnya — **Material dan Metalurgi** (yang tersisa alfabet; cabang Rekayasa Terapan dan Keandalan sudah tuntas audit ronde 1 dan sedang menunggu verifikasi ronde 3) — setelah perbaikan, dan urutan perbaikan yang disarankan. Periksa pula apakah batas-batas stub cabang ini sudah cukup tegas sebagai pijakan cabang yang akan dibangun berikutnya (Material dan Metalurgi), khususnya untuk: fraktografi/inspeksi cor-las; metalurgi serbuk vs AM; metalurgi HAZ vs las; sifat material vs proses; dan dasar-dasar prasyarat buku-buku Teknologi Pemesinan.
