# INSTRUKSI RE-AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Teknik Produksi dan Manufaktur (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `2a3dc11`; isi stub ronde 1 pada `ad35b18`; instruksi audit ronde 1 pada `022f33b`; klausa balik `ad35b18`). Verifikasi dengan `git log --oneline -13` setelah fetch. Diff yang relevan: `git diff 022f33b..2a3dc11 -- "BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Teknik Produksi dan Manufaktur"`.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (ronde 2 — re-audit setelah perbaikan)

- Ronde 1 (instruksi: `WORKSPACE_EXECUTOR/instruksi_audit_cabang_05_teknik_produksi_manufaktur.md`; laporan audit ronde 1) menghasilkan status **SIAP DENGAN DUA PERBAIKAN WAJIB (P1)**: P0 = 0, P1 = 2 (O-01, O-02), P2 = 10 (O-03…O-12); 58 buku lulus / 24 perlu perbaikan; 132 penyebutan `Buku NN` dengan 0 rujukan telanjang; 8 penanda `[PERLU VERIFIKASI]` di 8 berkas.
- Putusan Operator (2026-11): (1) lingkup **P1 + P2 sekaligus**, termasuk **catatan §8.3 B73** (kalimat penunjuk toleransi/GD&amp;T/roughness); (2) **q1** — **B49 pemilik prinsip NDT** (VT/PT/MT/UT/RT), B34 hanya penerapan pada cor; (3) **q2** — **B01 pemilik istilah/klasifikasi** empat jenis produksi, **B62 pemilik pemilihan sistem** produksi; (4) **q3** — **metalurgi retak dingin (hidrogen, transformasi fasa, pengaruh kekangan) diserahkan ke rumpun Metalurgi Fisik dan Diagram Fasa di Material dan Metalurgi**; (5) **q4** — usulan judul baru disetujui: **B16** “Multi-Material dan Produksi **Massal**: Polyjet dan MJF”, **B39** “Springback dan Tryout: **Membetulkan** Bentuk Akhir”, **B58** “Tujuh Alat Mutu dan 8D: Perkakas Harian **Peningkatan Mutu**”, **B70** “Material Proyek Fabrikasi: Take-Off, Penerimaan, dan Sisa Potong”, **B77** “Pemesinan Berkecepatan Tinggi: Teknik Modern dan Produktivitas”.
- Perbaikan diterapkan pada **`2a3dc11`** (25 berkas, 27+/27−). Tidak ada berkas baru, tidak ada penomoran ulang, tidak ada berkas target yang dihapus/dipindahkan/di-rename.
- **Dua suntingan di luar rekomendasi harfiah Auditor, diinisiasi Eksekutor dan perlu audit Anda:**
  1. **B73** — sisipan kalimat penunjuk (catatan §8.3, bukan temuan ronde 1): “…penyetingan dan pembacaan gambar kerja; **toleransi dan fit ada di Buku 26, GD&amp;T di Buku 27, dan kekasaran permukaan di Buku 25**; …” — dimasukkan ke lingkup perbaikan atas putusan Operator.
  2. **B77** — selain judul, frasa pembuka paragraf diubah dari “Pemesinan produktivitas: high-speed machining (HSC); …” menjadi “Pemesinan berkecepatan tinggi dan produktivitas: high-speed machining (HSC); …” (sekadar konsisten dengan judul baru; isi tidak berubah).
- Tahap tetaplah **blueprint stub**: jangan menuntut kelengkapan Bab/Subbab/Brief. Temuan format hanya untuk markup rusak, label hilang, atau judul kosong.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya)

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

File referensi (baca boleh, ubah jangan): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub); `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Rekayasa Terapan dan Keandalan/**` (cabang SUDAH ADA — hanya untuk memeriksa irisan lintas cabang); `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/{Konstruksi dan Perancangan Mekanikal,Kontrol Mekatronika dan Robotika,Konversi Energi dan Termofluida}/**` (sama); `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`; `BLUEPRINT_PRODUKSI_EBOOK/README.md`. **JANGAN mengaudit ulang cabang Rekayasa Terapan dan Keandalan.**

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is); saran perbaikan terarah, bukan “tulis ulang semua”.
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat.
4. Jangan mengarang sumber/standar/ISO; yang ditandai `[PERLU VERIFIKASI]` adalah jujur, bukan temuan. `[PERLU VERIFIKASI]` saat ronde 1 = **8 kemunculan di 8 berkas** (B11, B18, B21, B26, B27, B30, B50, B51). Sesudah `2a3dc11` tetap **8** — tidak berkurang, tidak bertambah tanpa alasan.
5. Jangan menyalin isi berkas ke laporan (path + judul cukup); kutipan maksimal 1–2 kalimat per butir.
6. Lensa ronde 1 (Kualitas Buku, Tumpang tindih, Duplikat) **tetap berlaku**; fokus ronde 2 adalah **verifikasi tutup temuan O-01…O-12 + regresi**. Temuan baru tetap diberi ID (mulai **O-13** dst.) dengan prioritas P0/P1/P2. P1 ronde 2 hanya untuk kegagalan tutup temuan P1 ronde 1 atau regresi serius.
7. Putusan Operator pada ronde 1 mengikat ronde 2 (lihat §1): jangan menuntut perubahan yang bertentangan dengan keputusan itu (mis. jangan meminta prinsip NDT dipindahkan dari B49; jangan meminta B01 kembali menjadi pemilik taksonomi sistem produksi).

## 4. Daftar verifikasi (jalankan satu per satu)

### 4.1 Orisinalitas & pola
1. Pola stub 82/82; nomor 01–82 kontinu & unik; nama berkas/folder identik ronde 1 (`git diff --stat 022f33b..2a3dc11` hanya menyentuh isi 25 berkas `.md` pada path target; tidak ada rename/penghapusan).
2. Judul: 0 duplikat; 0 awalan-3-kata kembar; 0 pasangan berbagi ≥2 bigram (uji pada dua tokenizer bila tersedia; ronde 1 = 0 pasangan; sesudah `2a3dc11` Eksekutor mengukur **0 pasangan** — konfirmasi).
3. Uji khusus: frasa “Pemesinan Produktivitas” dan “Produksi Mass:” tidak muncul lagi di judul; “VT, PT, MT, UT, RT” hanya di B49.

### 4.2 Tutup temuan P1
- **O-01** — B01 berisi “…istilah jenis produksinya (jobbing, batch, mass, continuous — klasifikasi dan istilah di sini; **pemilihan sistem, konsekuensi biaya per unit, dan WIP ada di Buku 62**)” dan memuat TIDAK “tidak membahas **pemilihan sistem produksi per produk (milik Buku 62)**”; B62 berisi “**Klasifikasi dan istilah jenis produksi ada di Buku 01; di sini pemilihan sistem dan konsekuensinya**”. `jobbing` muncul hanya di B01 (istilah), B62 (pemilihan), B09 (kasus mebel) — verifikasi ketiga lokasi.
- **O-02** — B49 berisi “NDT (VT, PT, MT, UT, RT — **prinsip dan aplikasi metode di sini; penerapannya pada cacat cor ada di Buku 34**; konfirmasi laboratorium → rumpun …)”; B34 berisi “**prinsip dan aplikasi metode NDT ada di Buku 49**” dan TIDAK memuat daftar metode VT/PT/MT/UT/RT; daftar metode NDT hanya ada di B49; kedua buku menyebut pasangannya.

### 4.3 Tutup temuan P2
- **O-03** — B55 “(**tujuh alat mutu termasuk fishbone ada di Buku 58**; investigasi kegagalan mesin ada di Buku 12 di Rekayasa Terapan dan Keandalan)”; **judul B58** = “Tujuh Alat Mutu dan 8D: Perkakas Harian Peningkatan Mutu” — kata “Kaizen” hanya pada judul B10; “fishbone” di B55 hanya sebagai penunjuk.
- **O-04** — B06 TIDAK baru: “tidak membahas **pembentukan sel, group technology, dan aliran satu-potong (milik Buku 64)**”; B64 memuat “**Tata letak sel sebagai salah satu jenis layout ada di Buku 06.**”
- **O-05** — B09 memuat “**Studi kasus satu pabrik otomotif dari hulu ke hilir ada di Buku 72; di sini perbandingan lintas industri.**”; B72 memuat “**Perbandingan operasi lintas industri (otomotif, elektronik, mebel) ada di Buku 09; di sini satu pabrik dari hulu ke hilir.**”
- **O-06** — B34: “tidak membahas mode kegagalan mesin (**milik Buku 11 dan Buku 16 di Rekayasa Terapan dan Keandalan**)”.
- **O-07** — B65: “tidak membahas logistik dan transportasi penuh (**milik Buku 69 di cabang ini**)”; B74: “tidak membahas metrologi keausan alat (**alat ukur dan kalibrasinya ada di Buku 22 dan Buku 24 di cabang ini**)”. Tidak ada lagi “di luar cakupan seri ini” untuk topik yang jelas dimiliki cabang ini.
- **O-08** — B41 isi: “(kebakaran, fume, listrik — **detail ada di Buku 50 di cabang ini; sistem K3 pabrik di rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan**)” dan memuat TIDAK “**tidak membahas K3 pengelasan penuh (milik Buku 50 di cabang ini)**”; B50 tetap pemilik K3 las; B44 tidak berubah.
- **O-09** — nol kemunculan (case-insensitive) di 82 berkas: `taktis kapasitas`, `livelling`, `penyusuten`, `Produksi Mass:`, `A&P dari data`, `miss-match`, `guillontine`, `Memberekan`, `Pemesinan Produktivitas`. Judul **B16** = “Multi-Material dan Produksi Massal: Polyjet dan MJF”; `( MRR` → “(MRR — material removal rate)”.
- **O-10** — judul **B70** = “Material Proyek Fabrikasi: Take-Off, Penerimaan, dan Sisa Potong”; B70 memuat “**MTO di sini = material take-off; make-to-order ada di Buku 62**”.
- **O-11** — B63: “**penugasan operator (ergonomi sekilas → rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan); perhitungan angkat-angkut (manual material handling) ada di Buku 67 di Rekayasa Terapan dan Keandalan**; contoh numerik balancing pabrik otomotif.” — “penugasan operator” tidak lagi berada dalam klausa yang menunjuk buku lain; rumpun K3 disebut satu kali di bagian isi.
- **O-12** — B49 TIDAK baru: “tidak membahas **metalurgi retak dingin (hidrogen, transformasi fasa, pengaruh kekangan) — milik rumpun Metalurgi Fisik dan Diagram Fasa di Material dan Metalurgi**”. Keempat buku (B41, B42, B48, B49) menyebut rumpun itu sebagai tujuan penyerahan.

### 4.4 Regresi & integritas
3. Tidak ada dua rujukan yang saling menyatakan “milik yang lain” untuk objek yang sama — uji khusus: B01↔B62; B34↔B49; B06↔B64; B09↔B72; B55↔B58; B63; B66↔B67↔B68; B05↔B72↔Rekayasa B25; B10↔B52; B54↔B53↔B29↔B23.
4. Tidak ada rujukan `Buku NN` di luar 01–82; **0 rujukan bernomor untuk Material dan Metalurgi** (hanya nama cabang+rumpun); nama rumpun/cabang/bidang yang dirujuk tetap ada di repo.
5. Seluruh 8 penanda `[PERLU VERIFIKASI]` ronde 1 **tetap ada**.
6. 82/82 pola stub tetap cocok setelah penyuntingan.
7. **B73** (suntingan di luar rekomendasi Auditor — nilai kejujuran dan tidak menimbulkan benturan): sisipan “Toleransi dan fit ada di Buku 26, GD&amp;T di Buku 27, dan kekasaran permukaan di Buku 25” — konfirmasi topiknya benar (B26 toleransi &amp; fit; B27 GD&amp;T; B25 roughness) dan tidak menggeser pemilik topik.
8. **B77** (suntingan serupa): konfirmasi “Pemesinan berkecepatan tinggi dan produktivitas: high-speed machining (HSC)” jujur; judul baru tetap 0 benturan bigram.
9. Cek lingkungan klausa balik yang diterapkan sebelumnya (`ad35b18`) tetap valid setelah suntingan ini (B09 → Rekayasa B73; B21 → R08; B57 → R14/R17; B63 → R67; B66 → R38).

## 5. Cara kerja & keluaran
1. Fetch branch; baca seluruh 82 berkas (bukan hanya diff). Diff `022f33b..2a3dc11` dipakai sebagai fokus, bukan pengganti membaca.
2. Tabel status 82 buku (lulus / perlu perbaikan + alasan ringkas).
3. Tabel tutup temuan: O-01…O-12 → **TUTUP / TERBUKA / SEBAGIAN** + bukti (path + istilah kunci).
4. Temuan baru (bila ada): ID mulai **O-13**, prioritas P0/P1/P2, lokasi, kutipan ringkas, dampak, rekomendasi siap tempel.
5. Fakta terverifikasi vs interpretasi vs kebutuhan konfirmasi (bila ada pertanyaan untuk Operator, nomori q1, q2, dst. seperti ronde 1); keterbatasan audit eksplisit.
6. Jawaban eksplisit: (a) apakah cabang 05 layak menjadi dasar pembangunan penuh Blueprint; (b) **apakah boleh lanjut ke cabang berikutnya — Material dan Metalurgi** (cabang Bidang 02 terakhir yang tersisa); (c) urutan perbaikan bila masih ada yang terbuka.
7. Catatan khusus (bukan temuan): ketegasan batas stub cabang 05 sebagai pijakan **Material dan Metalurgi**, khususnya: pemilik sementara prinsip NDT (B49) vs laboratorium pengujian (rumpun Pengujian Material dan Analisis Kegagalan — Material); fraktografi pengantar (R15) vs lanjut (Material); serbuk AM; metalurgi HAZ/retak dingin. Nyatakan apakah cukup tegas atau masih ada yang perlu dilengkapi SEBELUM Material dibangun.
8. Ingat keputusan Operator (di luar lingkup cabang ini): **merge PR #29 baru boleh dilakukan setelah semua Bidang memiliki Blueprint** — jadi jawaban (b) tetap relevan untuk Material dan Metalurgi, dan hasil cabang ini adalah bahan pertimbangan, bukan sinyal merge.
