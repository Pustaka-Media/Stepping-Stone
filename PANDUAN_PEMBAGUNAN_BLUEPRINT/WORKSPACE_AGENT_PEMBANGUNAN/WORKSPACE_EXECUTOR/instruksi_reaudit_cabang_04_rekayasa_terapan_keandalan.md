# INSTRUKSI RE-AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Rekayasa Terapan dan Keandalan (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `6ccb0e4`; isi stub ronde 1 pada `627d141`; instruksi audit ronde 1 pada `0e0b5a5`). Verifikasi dengan `git log --oneline -6` setelah fetch. Diff yang relevan untuk ronde ini: `git diff 0e0b5a5..6ccb0e4 -- "BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan"`.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (ronde 2 — re-audit setelah perbaikan)

- Ronde 1 (instruksi: `WORKSPACE_EXECUTOR/instruksi_audit_cabang_04_rekayasa_terapan_keandalan.md`; laporan audit ronde 1) menghasilkan status **LAYAK DENGAN REVISI**: P0 = 0, P1 = 3 (O-01…O-03), P2 = 12 (O-04…O-15), 37 buku lulus / 36 perlu perbaikan / 9 perbaikan minor.
- Putusan Operator (2026-11): (1) lingkup **P1 + P2 sekaligus**; (2) **O-01** — judul B20 diganti menjadi **“Rantai Tindakan: Integrasi FMEA, RCA, dan CMMS”**; B09 tetap pemilik “menutup loop”/verifikasi tindakan; B18 pemilik taksonomi/basis pengetahuan; B20 pemilik rantai FMEA → RCM → CMMS; (3) **O-02** — pisah pasar: **B78 = armada kendaraan jalan raya** (judul diubah menjadi **“Perawatan Armada Kendaraan: Dari Jadwal ke Ketersediaan”**), **B80 = alat berat**; keduanya merujuk B43 untuk LCC dan saling menunjuk; (4) **O-06** — B52 **boleh menyebut** ISO 50002:2014 dengan penunjuk bahwa metode audit ada di B53 (bukan delegasi penuh); **IPMVP hanya di B59**; B53 tidak lagi menjanjikan IPMVP; (5) **O-13** — delegasi akuntansi biaya energi diganti menjadi **“di luar cakupan seri ini; dasar diskonto ada di rumpun Matematika Keuangan bidang 01 MATEMATIKA”**; (6) **detail P2** — seluruh rekomendasi Auditor diterapkan, termasuk penamaan **“bidang 10 TEKNIK SIPIL”** (mengikuti nama folder di repo), kata “pointer” diganti “rujuk/lihat”, penyeragaman **“homologasi”**, dan klausa B61 (kasus semen → sudut efisiensi energi, menunjuk B19 dan B41).
- Perbaikan diterapkan pada **`6ccb0e4`** (39 berkas, 41+/41−). Tidak ada berkas baru, tidak ada penomoran ulang, tidak ada berkas target yang dihapus/dipindahkan/di-rename.
- **Satu perubahan di luar rekomendasi Auditor, diinisiasi Eksekutor dan perlu audit Anda:** judul **B48** diubah dari *“Integritas Pabrik Proses: Studi Kasus End-to-End”* → *“Integritas Pabrik Proses: Studi Kasus dari Insiden ke Keputusan”*. Alasan: memenuhi kriteria tutup ronde 1 §7.3 butir 1 (kandidat pasangan berbagi ≥2 bigram “end to”/“to end” dengan B53 “Audit Energi End-to-End”). B48 **bukan** temuan ronde 1 (berstatus lulus); judul baru lebih panjang dan lebih spesifik, tetapi Anda diminta menilainya pada konteks kriteria bigram dan jujur-teknis. Jika menurut Anda judul lama lebih baik dan bigram-nya hanya artefak kata majemuk berbahasa Inggris, catat sebagai catatan — jangan meminta pengembalian diam-diam; nyatakan konsekuensinya.
- Tahap tetaplah **blueprint stub**: jangan menuntut kelengkapan Bab/Subbab/Brief. Temuan format hanya untuk markup rusak, label hilang, atau judul kosong.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya)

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

File referensi (baca boleh, ubah jangan): stub cabang bidang 02 lain yang sudah ada (`Konstruksi dan Perancangan Mekanikal/**`, `Kontrol Mekatronika dan Robotika/**`, `Konversi Energi dan Termofluida/**`) — hanya untuk irisan lintas-cabang; `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub); `BLUEPRINT_PRODUKSI_EBOOK/README.md`; `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is); saran perbaikan terarah, bukan “tulis ulang semua”.
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat.
4. Jangan mengarang sumber/standar/ISO; yang ditandai `[PERLU VERIFIKASI]` adalah jujur, bukan temuan. Fakta hitung: ronde 1 melaporkan **20** kemunculan; sesudah `6ccb0e4` jumlahnya **22** kemunculan di 18 berkas. Rekonsiliasi jujur: (i) **satu penanda di B53 dihapus** bersama penghapusan janji IPMVP dari B53 (keputusan Operator atas O-06; IPMVP kini hanya di B59); (ii) **tidak ada penanda baru** — penanda di B10 (×2) dan B66 (×1) sudah ada sejak pembangunan stub dan tidak masuk hitungan auditor ronde 1; (iii) tidak ada tahun/edisi karangan. Seluruh penanda ronde 1 selain B53 **harus tetap ada** (B10 ×2, B22, B32, B34, B38, B42, B44, B45, B52 (kini ×1), B59 ×2, B62, B64 ×2, B65 ×2, B66, B67, B69, B71, B73).
5. Jangan menyalin isi berkas ke laporan (path + judul cukup); kutipan maksimal 1–2 kalimat per butir.
6. Lensa ronde 1 (Kualitas Buku, Tumpang tindih, Duplikat) **tetap berlaku**; fokus ronde 2 adalah **verifikasi tutup temuan O-01…O-15 + regresi**. Temuan baru tetap diberi ID (mulai **O-16** dst.) dengan prioritas P0/P1/P2. P1 ronde 2 hanya untuk kegagalan tutup temuan P1 ronde 1 atau regresi serius (mis. rujukan lintas-cabang kembali telanjang, atau dua buku menjanjikan topik yang sama tanpa pemilik lagi).
7. Putusan Operator pada ronde 1 mengikat ronde 2: jangan menuntut perubahan yang bertentangan dengan keputusan di §1 di atas (mis. jangan meminta B52 menghapus penyebutan ISO 50002 — yang diminta hanya penunjuk ke B53).

## 4. Daftar verifikasi (jalankan satu per satu)

### 4.1 Orisinalitas & pola
1. Pola stub 82/82; nomor 01–82 kontinu & unik; nama berkas/folder identik ronde 1 (`git diff --stat 0e0b5a5..6ccb0e4` hanya menyentuh isi 39 berkas `.md` pada path target; tidak ada rename/penghapusan).
2. Judul: 0 duplikat; 0 awalan-3-kata kembar; 0 pasangan berbagi ≥2 bigram **kecuali** B81–B82 (“alat berat”/“dan alat” — menurut ronde 1 ini kata fungsi, bukan temuan) — jika Anda menilai lain, catat sebagai temuan baru dengan bukti.
3. Uji khusus: bigram “menutup loop” hanya muncul di judul **B09 dan B27** (masing-masing satu bigram bersama; bukan pasangan ≥2); judul B20 **tidak** lagi memuat “Menutup Loop”; “End-to-End” hanya ada di B53.

### 4.2 Tutup temuan P1
- **O-01** — judul B20 = “Rantai Tindakan: Integrasi FMEA, RCA, dan CMMS”; B09 memuat penunjuk finalnya (Basis pengetahuan → B18; integrasi RCM/CMMS → B20); B18 memuat “Mekanisme pelaporan dan verifikasi tindakan ada di Buku 9; integrasi proses ada di Buku 20.” dan **tidak** lagi memuat “pelacakan tindakan korektif sampai verifikasi; audit efektivitas”; B20 memuat “Pelaporan tindakan dan verifikasinya ada di Buku 9; basis pengetahuan kegagalan ada di Buku 18.” dan **tidak** lagi “verifikasi efektivitas tindakan”.
- **O-02** — judul B78 = “Perawatan Armada Kendaraan: Dari Jadwal ke Ketersediaan”; B78 memuat “PM berbasis km/interval” + “Armada alat berat … ada di Buku 80; di sini armada kendaraan jalan raya.”; B80 memuat “Armada kendaraan jalan raya ada di Buku 78 … PM berbasis jam”. Tidak ada sisa janji ganda: “LCC” hanya dirujuk (milik B43), tidak dijanjikan ulang sebagai isi B78/B80.
- **O-03** — 0 pelanggaran pada uji: setiap `Buku NN` yang menunjuk ke **luar** cabang ini harus memuat salah satu penanda cabang/bidang/rumpun (`Konversi|Konstruksi|Kontrol|Material dan Metalurgi|Teknik Produksi|Produksi dan Manufaktur|Matematika Keuangan|bidang \d\d|K3 dan Ergono…`). Khusus B47 (“…di Konversi Energi dan Termofluida (Buku 42)”), B55 (“stasiun anti-surge … Buku 80 di Konversi Energi dan Termofluida”), B56 (“(milik Buku 42 di Konversi Energi dan Termofluida)” — klausa lain di kalimat yang sama tetap lengkap), B64 (“… Getaran Mekanik di Konstruksi dan Perancangan Mekanikal”) — verifikasi keempatnya lengkap. Juga periksa klausa B13 cabang Analisis Kegagalan (“→ rumpun Pengujian Material dan Analisis Kegagalan **di Material dan Metalurgi**”).

### 4.3 Tutup temuan P2
- **O-04** — B11 memuat penunjuk “Alat RCA ada di Buku 12 dan metodologi investigasi di Buku 13 …”; B13 memuat “Alat analisis (5 Why, fishbone, Pareto) ada di Buku 12; investigasi insiden keselamatan ada di Buku 71;”; B71 memuat “(ICAM; alat RCA 5 Why/fishbone ada di Buku 12)” dan “(milik **Buku 13**; alat analisisnya di Buku 12)” — **tidak ada lagi** “milik Buku 12” sebagai rujukan investigasi teknis; pencarian “fishbone” → janji cakupan hanya di B12 (dan B71 menyatakan sebagai rujukan ke B12).
- **O-05** — B23: “penentuan interval (time-based, meter-based)” — **tidak ada** kata “condition-based” sebagai janji isi; B23 memuat “Pemilihan tugas dan konsekuensinya ada di Buku 22; pemantauan berbasis kondisi ada di Buku 27 …”.
- **O-06** — B52 menyebut ISO 50002:2014 **hanya sebagai referensi dengan penunjuk** (“metode audit energi ada di Buku 53; verifikasi penghematan ada di Buku 59”); B52 tidak lagi memuat IPMVP; B53 **tidak** memuat IPMVP (diganti “pengukuran dan batas penghematan pengantar (verifikasi pascaproyek ada di Buku 59)” + penunjuk B59); **IPMVP hanya ada di B59**; B59 tetap pemilik M&amp;V. Cek `grep -i IPMVP` → hanya B59; cek `grep -i "ISO 50002"` → hanya B52 (sebagai referensi, sesuai keputusan Operator).
- **O-07** — B33 memuat “Pemilihan dan kalibrasi instrumen ada di Buku 40; rasionalisasi alarm dan kualitas data ada di Buku 39.”; B39 memuat “Zona dan ambang getaran mengikuti Buku 33; integrasi CMMS mengikuti Buku 24.”; B40 memuat “vibration pen/analyzer” dan “Program getaran dan zona alarm ada di Buku 33 …”. “ISO 20816” sebagai janji perhitungan/rentang zona hanya di B33 (B32 menyebut seri lengkap [PERLU VERIFIKASI] — sama seperti ronde 1, itu jujur).
- **O-08** — B28 memuat “Proyek kapital dan revamping ada di Buku 50; kontrak EPC/EPCM dijelaskan di Buku 46.”; B50 memuat “definisi EPC/EPCM ada di Buku 46”; “EPC versus EPCM” sebagai janji definisi hanya di B46.
- **O-09** — B45 memuat “Penentuan interval berbasis risiko ada di Buku 44 …”; istilah “interval inspeksi” sebagai janji metode hanya di B44.
- **O-10** — B41 memuat “Biaya kegagalan ada di Buku 17, LCC/TCO di Buku 43, dan kelayakan proyek energi di Buku 59 …”; B72 **tidak lagi** memuat “audit K3 internal” (diganti “observasi lapangan”) dan memuat “Audit SMK3 dan sertifikasi ada di Buku 62 …”; “audit SMK3” sebagai janji hanya di B62.
- **O-11** — B73 memuat “Rincian sistem rem, kemudi/suspensi, ban, dan drivetrain ada di Buku 74–77; di sini arsitektur dan pengantar.”
- **O-12** — B01 memuat “Perhitungan RAM … ada di Buku 7; penggunaan sebagai KPI ada di Buku 25.”; B07 memuat “Definisi dasar metrik (MTBF/MTTR) ada di Buku 1; di sini RAM sebagai rekayasa.” dan “metrik harian perawatan” (huruf kecil); B25 memuat “Definisi dasar metrik ada di Buku 1 dan perlakuan rekayasanya di Buku 7 …”. Definisi rumus MTBF/MTTR sebagai janji hanya di B01.
- **O-13** — B52: “akuntansi biaya energi dan pelaporan keuangan (di luar cakupan seri ini; dasar diskonto ada di rumpun Matematika Keuangan bidang 01 MATEMATIKA)” — tidak ada lagi “milik bidang 01 MATEMATIKA” tanpa kualifikasi.
- **O-14** — nol kemunculan (case-insensitive) di 82 berkas: `metrik Harian`, `templet`, `polarisation index`, `vibration pen/analys`, `pln/SIL`, `pointer`, `homolasi`, `closing cabang`, `bidang 10 SIPIL`. Nama bidang 10 seragam **“bidang 10 TEKNIK SIPIL”**. “homologasi” seragam (B73 dan B82).
- **O-15** — B61 memuat “Kasus kegagalan mesin semen ada di Buku 19 dan business case PDM di Buku 41; di sini sudut efisiensi energi.”; B82 menyatakan sudut pandangnya (“…di sini sudut pandang pasar, bisnis, dan kebijakan industri …”); B41 menyatakan business case PDM sebagai sudut pandang. B19 dan B61 tidak lagi sama-sama menjanjikan “kasus kegagalan kiln semen” tanpa pembeda sudut.

### 4.4 Regresi & integritas
3. Tidak ada dua rujukan yang saling menyatakan “milik yang lain” untuk objek yang sama — uji khusus: B11↔B12↔B13↔B71; B09↔B18↔B20; B22↔B23↔B27; B52↔B53↔B59; B33↔B39↔B40; B78↔B80; B44↔B45; B46↔B50↔B28; B01↔B07↔B25; B17↔B41↔B43↔B59; B62↔B72.
4. Tidak ada rujukan `Buku NN` di luar 01–82; nama rumpun/cabang/bidang yang dirujuk tetap ada di repo (termasuk rumpun yang baru disebut lengkap seperti “Getaran Mekanik di Konstruksi dan Perancangan Mekanikal” dan “Pengujian Material dan Analisis Kegagalan di Material dan Metalurgi”).
5. Penanda `[PERLU VERIFIKASI]`: seluruh penanda ronde 1 **tetap ada kecuali B53** (lihat §3 butir 4); tidak ada edisi karangan; selisih hitung dijelaskan di §3 butir 4 — jangan hitung selisih sebagai temuan baru.
6. 82/82 pola stub tetap cocok.
7. Periksa **B48** (judul baru, bukan temuan ronde 1): nilai apakah judul "Integritas Pabrik Proses: Studi Kasus dari Insiden ke Keputusan" masih jujur (aman/sesuai isi stub-nya) dan sah menurut kriteria bigram. Nyatakan konsekuensi jika Anda merekomendasikan kembali ke judul lama (pertukaran: kepatuhan bigram vs kesederhanaan judul).
8. Peta 14 irisan pada Bagian 3 laporan ronde 1 — konfirmasi bahwa setiap baris **sudah diterapkan** secara substantif (bukan hanya ada klausa, tapi pembagian pemiliknya konsisten): B09/B18/B20; B78/B80; B11/B12/B13/B71; B22/B23/B27; B52/B53/B59; B33/B39/B40; B28/B46/B50; B44/B45; B17/B41/B43/B59; B62/B72; B73; B01/B07/B25; B19/B41/B61; B47/B54–B58 (B54/B55/B57/B58 memuat/dipertahankan penunjuk ke B47? — jika Anda menilai perlu, catat sebagai catatan/temuan P2, bukan gagal tutup, karena klausa tersebut adalah penyerahan yang sudah diakui “sudah benar” di ronde 1).

## 5. Cara kerja & keluaran
1. Fetch branch; baca seluruh 82 berkas (bukan hanya diff). Diff `0e0b5a5..6ccb0e4` dipakai sebagai fokus, bukan pengganti membaca.
2. Tabel status 82 buku (lulus / perlu perbaikan + alasan ringkas).
3. Tabel tutup temuan: O-01…O-15 → **TUTUP / TERBUKA / SEBAGIAN** + bukti (path + istilah kunci).
4. Temuan baru (bila ada): ID mulai **O-16**, prioritas P0/P1/P2, lokasi, kutipan ringkas, dampak, rekomendasi siap tempel.
5. Fakta terverifikasi vs interpretasi vs kebutuhan konfirmasi (bila ada pertanyaan untuk Operator, nomori q1, q2, dst. seperti ronde 1); keterbatasan audit eksplisit.
6. Jawaban eksplisit: (a) apakah cabang 04 layak menjadi dasar pembangunan penuh Blueprint; (b) apakah boleh lanjut ke cabang berikutnya **Teknik Produksi dan Manufaktur** sesuai urutan alfabet; (c) urutan perbaikan bila masih ada yang terbuka.
7. Catatan khusus (bukan temuan): nyatakan apakah batas-batas stub cabang 04 sudah cukup tegas sebagai pijakan cabang berikutnya — khususnya penyerahan ke rumpun/cabang yang justru akan dibangun setelah ini (Teknik Produksi dan Manufaktur; Material dan Metalurgi).
