# INSTRUKSI RE-AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Material dan Metalurgi (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `8e670e3`; pembangunan per rumpun `ce40b6a`…`1986a9a`; instruksi audit ronde 1 `686531a`). Verifikasi dengan `git log --oneline -10` setelah fetch. Diff fokus: `git diff 1986a9a..8e670e3 -- "BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Material dan Metalurgi"`.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (ronde 2 — re-audit setelah perbaikan)

- Ronde 1 (instruksi: `WORKSPACE_EXECUTOR/instruksi_audit_cabang_06_material_metalurgi.md`; laporan audit ronde 1) memutuskan: **P0 = 0, P1 = 1 (M-01), P2 = 9 (M-02…M-10)**; 64 buku lulus / **18 perlu perbaikan** (B12, B19, B23, B26, B30, B31, B32, B35, B37, B47, B48, B49, B51, B52, B67, B70, B71, B82); 4 klausa balik §1 semua ada dan menyebut cabang tujuan; 15/15 pasangan rujukan lintas-cabang cocok topiknya; 159 penyebutan `Buku NN`; 0 `[PERLU VERIFIKASI]`; 1 soft hyphen (B30); 3 label `klausa balik:` (B37, B49, B52).
- Putusan Operator (2026-11): (1) **q1 = Opsi A** untuk M-01 — **B49 cabang Material dan Metalurgi = penerapan lima metode VT/PT/MT/UT/RT + evaluasi hasil laboratorium pihak ketiga; prinsip fisika metode tetap milik B49 cabang Teknik Produksi dan Manufaktur**; (2) **q2 = ya** — B12/B47/B82 boleh saling menunjuk tanpa memindahkan contoh kasus; (3) **q3 = ya** — judul B31 boleh diubah menjadi **“Pertumbuhan Butir dan Fasa Rapuh: Sisi Gelap Paduan”**; (4) lingkup penerapan = **M-01…M-10 sekaligus**.
- Perbaikan diterapkan pada **`8e670e3`** (18 berkas, 19+/19−). Tidak ada berkas baru, tidak ada penomoran ulang, tidak ada penghapusan/rename. Satu perubahan judul: **B31**.
- **Dua keputusan sadar di luar rekomendasi harfiah Auditor, perlu konfirmasi Anda:**
  1. **B32** — butir isi diubah menjadi “**dasar metalurgis** preheat dan PWHT (parameter praktik ada di Buku 42, 48, dan 49 di Teknik Produksi dan Manufaktur)”, tetapi **judul B32 TIDAK diubah** (Auditor mencantumkan “pertimbangkan juga judul …: Retak Dingin dan Dasar Pencegahannya” bersifat opsional — bukan perintah; bila Anda menilai judul tetap menjanjikan resep praktik, beri catatan, bukan pelanggaran).
  2. Auditor memverifikasi M-07 dengan kriteria “B26 tidak lagi memuat daftar media quench” dan “B32 tidak lagi memuat ‘pemilihan preheat’” — kedua kriteria itu kini terpenuhi tanpa mengubah judul/klausa TIDAK masing-masing buku.
- Tahap tetaplah **blueprint stub**: jangan menuntut kelengkapan Bab/Subbab/Brief. Temuan format hanya untuk markup rusak, label hilang, atau judul kosong.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Ilmu dan Rekayasa Material | 12 | 01–12 |
| Korosi dan Proteksi Permukaan | 11 | 13–23 |
| Metalurgi Fisik dan Diagram Fasa | 12 | 24–35 |
| Metalurgi Serbuk dan Material Maju | 12 | 36–47 |
| Pengujian Material dan Analisis Kegagalan | 12 | 48–59 |
| Perlakuan Panas dan Pengerasan | 11 | 60–70 |
| Polimer, Keramik, dan Komposit | 12 | 71–82 |

File referensi (baca boleh, ubah jangan): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**`; `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/{Konstruksi dan Perancangan Mekanikal,Kontrol Mekatronika dan Robotika,Konversi Energi dan Termofluida,Rekayasa Terapan dan Keandalan,Teknik Produksi dan Manufaktur}/**`. Cabang Teknik Produksi dan Manufaktur dan Rekayasa Terapan dan Keandalan **TIDAK diminta diaudit ulang**.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya**; saran perbaikan terarah, bukan “tulis ulang semua”.
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat.
4. `[PERLU VERIFIKASI]` tidak dipakai di cabang ini — bila ragu, laporkan sebagai temuan/catatan kejujuran atau keterbatasan audit, bukan fakta yang dikarang.
5. Jangan menyalin isi berkas ke laporan; kutipan maksimal 1–2 kalimat per butir.
6. Fokus ronde 2 adalah **verifikasi tutup M-01…M-10 + regresi**. Temuan baru (bila ada) diberi ID **M-11** dst. dengan prioritas P0/P1/P2. P1 hanya untuk kegagalan tutup M-01 atau regresi serius.
7. Putusan Operator ronde 1 mengikat ronde 2 (lihat §1): jangan menuntut pembagian NDT yang bertentangan dengan Opsi A (B49 cabang ini = penerapan laboratorium; prinsip fisika = TPM B49).

## 4. Daftar verifikasi (jalankan satu per satu)

### 4.1 Orisinalitas & pola (kriteria tutup ronde 2 #1, #5)
1. Pola stub 82/82; nomor 01–82 kontinu & unik; nama berkas/folder identik ronde 1 (`git diff --stat 1986a9a..8e670e3` = 18 M, 0 A/D/R).
2. Judul: 0 duplikat; 0 awalan-3-kata kembar; 0 pasangan berbagi ≥2 bigram (uji dua tokenizer bila tersedia). Konfirmasi judul baru **B31 = “Pertumbuhan Butir dan Fasa Rapuh: Sisi Gelap Paduan”** lulus uji bigram (Eksekutor mengukur 0 — konfirmasi).
3. Karakter `?` = 0; tidak ada U+00AD; U+2013/U+2014 hanya pada pemisah judul/daftar (periksa manual).

### 4.2 Tutup M-01 (P1 — q1 Opsi A)
4. **B49** tidak lagi memuat “prinsip umum metode” dan butir isi-nya kini “**kelebihan dan keterbatasan tiap metode beserta dasar pemilihan**”; klausanya berbunyi “…penerapan kelima metode dan evaluasi hasil untuk material tempa dan cor di laboratorium pihak ketiga (**prinsip fisika metode tetap di Buku 49 di Teknik Produksi dan Manufaktur**)”; “prinsip dan aplikasi metode NDT pada pengelasan ada di Buku 49 di Teknik Produksi dan Manufaktur” tetap ada; “penerapan NDT pada cacat cor ada di Buku 34 di Teknik Produksi dan Manufaktur” tetap ada.
5. Tidak ada buku lain di cabang ini yang mengklaim “prinsip fisika” kelima metode NDT; `grep -n "prinsip"` periksa satu per satu (B49 pengecualian klausanya sendiri).

### 4.3 Tutup M-02…M-10
- **M-02** — `grep "klausa balik"` = **0** (B37, B49, B52).
- **M-03** — `grep -cP "\x{00AD}"` = **0** (B30 → “nukleasi”).
- **M-04** — **B23** memuat “RBI penuh dan integrity management ada di Buku 44 di Rekayasa Terapan dan Keandalan”.
- **M-05** — **B48** memuat “laboratorium kalibrasi dan akreditasi metrologi ada di Buku 21 dan Buku 30 di Teknik Produksi dan Manufaktur”.
- **M-06** — **B51** memuat “…(penafsiran morfologi patah ada di Buku 52)” dan **B52** memuat “…(prinsip instrumen SEM dan EDS ada di Buku 51)”; B51 tidak lagi memuat “permukaan patah” sebagai contoh aplikasi yang mengambang.
- **M-07** — **B26** tidak lagi memuat daftar “(air, oli, polimer, garam)” dan memuat “media serta peralatan quench ada di Buku 61”; **B32** tidak lagi memuat “pemilihan preheat”, memuat “dasar metalurgis preheat dan PWHT (parameter praktik ada di Buku 42, 48, dan 49 di Teknik Produksi dan Manufaktur)”; keduanya tetap menunjuk B61 / TPM dengan benar.
- **M-08** — **B12** memuat “(kasus material maju ada di Buku 47 dan kasus material modern ada di Buku 82)”; **B47** memuat “(studi pengantar lintas kelas material ada di Buku 12; kasus material modern ada di Buku 82)”; **B82** memuat “(kasus pengantar ada di Buku 12; material maju ada di Buku 47)”.
- **M-09** — `grep -E "penghijauan|aus temper|aus-ulet|semicristaline"` = **0**; B35 memuat “tempering untuk ketahanan aus”; B70 memuat “oil quench plus tempering”; B67 memuat “bainit yang ulet dan tahan aus”; B71 memuat “semikristalin”; judul **B31** = “Pertumbuhan Butir dan Fasa Rapuh: Sisi Gelap Paduan”.
- **M-10** — **B19** memuat “sensitasi (mekanismenya di Buku 17) dan solusi annealing (perlakuan panasnya di rumpun Perlakuan Panas dan Pengerasan)”.

### 4.4 Regresi & integritas (kriteria tutup ronde 2 #6–#9)
6. Setiap `Buku NN` di luar cabang diikuti nama cabang dalam ≤60 karakter → **100%** (kini 24 dengan nama cabang); **tidak ada** rujukan bernomor lintas cabang tanpa nama cabang; rujukan ke bidang (01/03/04/05/09) menyebut bidangnya.
7. Delapan penunjuk wajib ada: B49→TPM 49 (dan 34); B23→Rekayasa 44; B48→TPM 21 & 30; B51→B52; B52→B51; B26→B61; B32→TPM 42/48/49; B19→B17.
8. Total penyebutan `Buku NN` **≥ 155** (kini **174** — penambahan penunjuk boleh menaikkan; penghapusan label tidak boleh memutus rujukan).
9. Tidak ada buku yang memuat butir isi yang sama dengan butir yang didelegasikannya (uji manual terarah pada B26 dan B32 saja).
10. 82/82 pola stub; nomor 01–82; judul 82 unik; awalan-3-kata 0.
11. Klausa balik §1 ronde 1 (B32, B37, B49, B52) tetap ada dan menyebut cabang tujuan; **B37 tetap paling tegas** (lima jalur serbuk → TPM).
12. Konfirmasi ulang ketegasan batas Material ↔ Rekayasa: **RBI sekarang tegas** (B23 → Rekayasa B44) — konfirmasi judul B44 Rekayasa = “Berani Berisiko: Risk-Based Inspection dan Integrity Management”.

## 5. Cara kerja & jawaban eksplisit

1. Fetch branch; baca seluruh 82 berkas (bukan hanya diff). Diff `1986a9a..8e670e3` dipakai sebagai fokus.
2. Tabel status 82 buku (lulus / perlu perbaikan + alasan ringkas); hitung P0/P1/P2 baru.
3. Tabel tutup temuan: M-01…M-10 → **TUTUP / TERBUKA / SEBAGIAN** + bukti (path + istilah kunci).
4. Temuan baru (bila ada): ID mulai **M-11**, prioritas P0/P1/P2, lokasi, kutipan ringkas, dampak, rekomendasi siap tempel.
5. Fakta terverifikasi vs interpretasi vs kebutuhan konfirmasi (bila ada pertanyaan untuk Operator, nomori q1, q2, dst.); keterbatasan audit eksplisit.
6. Jawaban eksplisit:
   (a) Apakah cabang 06 layak menjadi dasar pembangunan penuh Blueprint?
   (b) **Apakah Bidang 02 TEKNIK MESIN kini lengkap secara stub** — 6 cabang, 489 berkas, semua cabang sudah diaudit (ronde 1–3 sesuai cabangnya)? Jika ya, sebutkan sisa langkah menuju gate merge PR #29 **tanpa memutuskan merge** (keputusan merge ada di Operator).
   (c) Urutan perbaikan bila masih ada yang terbuka; kriteria tutup ronde 3 (bila diperlukan) yang dapat diuji skrip.
7. Catatan khusus (bukan temuan): ketegasan batas **Material ↔ Teknik Produksi** (NDT — status pasca-Opsi A; HAZ/B32; serbuk AM B37/B39) dan **Material ↔ Rekayasa** (fraktografi B52; FMEA B56; RBI B23 pasca-M-04). Nyatakan apakah cukup tegas setelah perbaikan.
8. Ingat keputusan Operator (di luar lingkup cabang ini): **merge PR #29 hanya atas perintah Operator setelah semua Bidang memiliki Blueprint** — jawaban (b) adalah penilaian Bidang 02, bukan keputusan merge.

Format: satu blok kode Markdown, Bahasa Indonesia, tanpa salinan isi berkas.
