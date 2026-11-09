# INSTRUKSI RE-AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Konversi Energi dan Termofluida (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `c2ddb5e`; isi stub pada `0a31665`; instruksi audit ronde 1 pada `f7aa499`). Verifikasi dengan `git log --oneline -4` setelah fetch. Diff yang relevan untuk ronde ini: `git diff f7aa499..c2ddb5e -- "BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Konversi Energi dan Termofluida"`.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (ronde 2 — re-audit setelah perbaikan)

- Ronde 1 (instruksi: `WORKSPACE_EXECUTOR/instruksi_audit_cabang_03_konversi_energi_termofluida.md`) menghasilkan status **LAYAK DENGAN REVISI**: P0 = 0, P1 = 6 (O-01…O-06), P2 = 9 (O-07…O-15), 15 temuan; 53 berkas direkomendasikan tersentuh, 29 tidak.
- Putusan Operator (2026-11): (q1) pemilik Rankine — **B67 = analisis** (judul: *Siklus Rankine dan Perbaikan Efisiensinya*), **B25 = konfigurasi/operasi** (judul: *Pembangkit Uap: Konfigurasi PLTU dan Operasinya*); (q2) pemilik pembakaran ketel — **B69 = termokimia**, **B36 = perangkat**; (q3) inversi prasyarat diselesaikan dengan **kalimat prasyarat** (B13/B25/B49 → B61–B64; B61 menunjuk Buku 63), **penomoran 01–82 tidak diubah**; (q4) **semua P1 + P2 + 28 baris bahasa batas Bagian 4** diterapkan.
- Perbaikan diterapkan pada `c2ddb5e` (53 berkas, 61+/61−). Tidak ada berkas baru, tidak ada penomoran ulang, tidak ada berkas target yang dihapus/dipindahkan.
- Tahap tetaplah **blueprint stub**: jangan menuntut kelengkapan Bab/Subbab/Brief. Temuan format hanya untuk markup rusak, label hilang, atau judul kosong.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya)

Sama seperti ronde 1:

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Mekanika Fluida | 12 | 01–12 |
| Motor Bakar dan Pembakaran | 12 | 13–24 |
| Pembangkit Daya Termal dan Mesin Energi Terbarukan | 12 | 25–36 |
| Perpindahan Kalor dan Massa | 12 | 37–48 |
| Refrigerasi dan Tata Udara | 12 | 49–60 |
| Termodinamika Teknik | 12 | 61–72 |
| Turbin, Pompa, dan Kompresor | 10 | 73–82 |

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is); saran perbaikan terarah, bukan "tulis ulang semua".
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat.
4. Jangan mengarang sumber/standar/ISO; yang ditandai `[PERLU VERIFIKASI]` adalah jujur, bukan temuan.
5. Jangan menyalin isi berkas ke laporan (path + judul cukup).
6. Lensa ronde 1 (Kualitas Buku, Tumpang tindih, Duplikat) **tetap berlaku**; fokus ronde 2 adalah **verifikasi tutup temuan O-01…O-15 + regresi**. Kalau ada temuan baru, tetap diberi ID (lanjutkan penomoron O-16 dst.) dan prioritas P0/P1/P2. Prioritas P1 pada ronde 2 = kegagalan tutup temuan P1 ronde 1.

## 4. Daftar verifikasi (jalankan satu per satu)

### 4.1 Orisinalitas & pola
1. Pola stub 82/82; nomor 01–82 kontinu & unik; nama berkas/folder identik ronde 1 (`git diff --stat f7aa499..c2ddb5e` hanya menyentuh isi 53 berkas `.md` pada path target; tidak ada rename).
2. Judul: 0 duplikat; 0 awalan-3-kata kembar; tidak ada dua judul yang berbagi dua frasa teknis inti — uji khusus: **"Siklus Rankine" hanya B67; "Pembangkit Uap" hanya B25**.

### 4.2 Tutup temuan P1
- **O-01** — judul B25/B67 sesuai putusan Operator; cari di 82 judul.
- **O-02** — kalimat pembatas dua arah ada dan benar di: B25↔B67 (Rankine: B25 = konfigurasi/heat rate/operasi; B67 = analisis entalpi T–s/SSC), B26↔B66 (Brayton/GTCC: B26 = konfigurasi/HRSG; B66 = siklus), B49↔B68, B28↔B67 (ORC), B72 (studi kasus tidak menurunkan ulang siklus). Istilah `reheat`/`regenerative`/`supercritical` boleh menjadi cakupan utama hanya di satu buku per pasangan (atau sisi analisis di B67 + konfigurasi di B25).
- **O-03** — tidak ada frasa "milik Buku 36" untuk termokimia pembakaran; B36 **tidak** menyatakan pembakaran ketel di luar seri; "efisiensi ketel/stack loss" menjadi cakupan utama hanya B36; B69 pemilik temperatur nyala adiabatik & kerugian gas buang; B14 & B61 menunjuk B69/B36 dengan benar.
- **O-04** — mekanisme surge/rotating stall (histeresis) hanya menjadi cakupan utama B81; B80 hanya strategi anti-surge/deteksi dini/operasi; keduanya menyebut pasangannya.
- **O-05** — rujukan B15 → B21 valid (topik benar-benar dimuat B21); B21 tidak lagi menyatakan "injektor Common-Rail … di luar cakupan seri ini"; B15 tetap "tingkat pengantar".
- **O-06** — B13, B25, B49 memuat kalimat prasyarat yang menunjuk **Buku 61–64**; B61 memuat penunjuk notasi ke **Buku 63**; penomoran 01–82 tidak berubah (tidak ada berkas baru/pindah).

### 4.3 Tutup temuan P2
- **O-07** — "SEER/SCOP/IPLV" hanya cakupan B59; "superheat" sebagai prosedur desain/pemilihan katup hanya B52; COP definisi di B49/B68; B56 merujuk COP ke B68.
- **O-08** — "metode NTU" hanya B42; "DX/flooded/kondensor evaporatif" hanya B52; B48 memuat penunjuk ke Buku 42; B52 merujuk B40 (boiling/kondensasi).
- **O-09** — "BSFC/BMEP" hanya B17; "oktan/setan" hanya cakupan utama B14; rentang Euro seragam "Euro 4–7" di B20 & B24 (judul B24 memakai usulan Auditor "Masa Depan ICE: … Euro 6/7" — itu disengaja, bukan inkonsistensi); B13→B17 (metrik), B17→B13 (siklus ideal), B16→B14, B14→B16, B69↔B71.
- **O-10** — "model turbulensi" hanya B12; "finite difference" hanya B46; B39 & B46 memuat penunjuk ke Buku 12; B12 memuat penunjuk ke Buku 46.
- **O-11** — "beban pendinginan" hanya menjadi janji utama B54; B53 memuat penunjuk ke Buku 54 dan tidak menjanjikan beban ruangan.
- **O-12** — tabel klasifikasi keselamatan refrigeran (A1/A2L/A2/A3/B1) hanya B50; B60 memuat penunjuk ke Buku 50 dan memuat charge limit/machinery room/detektor sebagai persyaratan standar.
- **O-13** — specific speed sebagai cakupan *pemilihan* hanya B76 (B73 = konsep); "turbocharger" hanya B19; "BEP" hanya B78; "LCC" hanya B82; B08 menunjuk Buku 78; B19 menunjuk Buku 75/79; B78 menunjuk Buku 08 & Buku 82; B82 menunjuk Buku 78; B51 menunjuk Buku 79–80.
- **O-14** — nol kemunculan (case-insensitive): `modul compressibility`, `turbocor`, `tanaga`, `diagnosa`, `writing material`, `Menutup Era`, `Energi dan Volume`, `Kehidupan` (pada judul B62), `eksero-ekonomi`. Satu ejaan **eksergi** (B70; "exergy" hanya sekali dalam kurung pada B70; B25/B49/B68 memakai "eksergi"). Rumus BMEP pada B17 berbentuk baku: `P = BMEP·V_d·N/(60·k)` dan `BMEP = η_m · IMEP` (bukan bentuk `120·N·V_s·imep`). Judul B12/B24/B61/B62 sesuai usulan ronde 1.
- **O-15** — B31: emisi biomassa dibahas di buku itu sendiri (partikulat, NOx, SOx, CO); B20 hanya mesin kendaraan; B23: bahan bakar nabati untuk mesin, konversi biomassa → B31; B45: tidak memuat "waktu respons sensor" sebagai isi (respons termal benda; karakteristik dinamik sensor → rumpun Sensor dan Aktuator); B81: menunjuk rumpun Getaran Mekanik (teori getaran/spektrum/diagnosis) dan rumpun Perawatan Prediktif dan Condition Monitoring; B47 tidak diubah dan tetap membatasi diri dari PCB/desain elektronik → bidang 04.

### 4.4 Regresi & integritas
3. Tidak ada dua rujukan yang saling menyatakan "milik yang lain" untuk objek yang sama (uji khusus: B15↔B21; B14/B69↔B36; B25↔B67; B80↔B81; B49↔B68).
4. Tidak ada rujukan `Buku NN` di luar 01–82; tidak ada rujukan ke berkas yang tidak ada; nama rumpun/cabang/bidang yang dirujuk tetap ada di repo.
5. Semua penanda `[PERLU VERIFIKASI]` ronde 1 **tetap ada** (B18, B20 ×2, B24, B42, B59, B60 — termasuk "[PERLU VERIFIKASI tahun edisi]", B82) — tidak ada yang dihapus diam-diam atau diberi tahun karangan.
6. 82/82 pola stub tetap cocok setelah penyuntingan.

## 5. Cara kerja & keluaran
1. Fetch branch; baca seluruh 82 berkas (bukan hanya diff). Diff `f7aa499..c2ddb5e` dipakai sebagai fokus, bukan pengganti membaca.
2. Tabel status 82 buku (lulus / perlu perbaikan + alasan ringkas).
3. Tabel tutup temuan: O-01…O-15 → **TUTUP / TERBUKA / SEBAGIAN** + bukti (path + istilah kunci).
4. Temuan baru (bila ada): ID mulai **O-16**, prioritas P0/P1/P2, lokasi, kutipan ringkas, dampak, rekomendasi siap tempel. P1 ronde 2 hanya untuk kegagalan tutup/regresi serius.
5. Fakta terverifikasi vs interpretasi vs kebutuhan konfirmasi; keterbatasan audit eksplisit.
6. Jawaban eksplisit: (a) apakah cabang 03 layak menjadi dasar pembangunan penuh Blueprint; (b) apakah boleh lanjut ke cabang berikutnya **Rekayasa Terapan dan Keandalan**; (c) urutan perbaikan bila masih ada yang terbuka.
7. Catatan khusus (bukan temuan): rekomendasi ronde 1 §5.4 (batas B81/B59/B35 ke rumpun Perawatan Prediktif dan Condition Monitoring & Manajemen Energi dan Utilitas Pabrik) harus dipertajam **sebelum** cabang Rekayasa Terapan dan Keandalan dibangun — nyatakan apakah batas pada `c2ddb5e` sudah cukup tegas sebagai pijakan atau belum.
