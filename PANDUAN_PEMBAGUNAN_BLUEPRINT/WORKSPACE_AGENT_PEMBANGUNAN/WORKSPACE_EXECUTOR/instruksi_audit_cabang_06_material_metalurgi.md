# INSTRUKSI AUDIT — Blueprint Bidang 02 (TEKNIK MESIN), Cabang: Material dan Metalurgi (Buku 01–82)

Repository: pusakamediaid-dotcom/Stepping-Stone (private)
Branch yang diaudit: arena/a15e9b7e-stepping-stone (commit acuan: `1986a9a`; pembangunan per rumpun `ce40b6a` (Ilmu dan Rekayasa Material, 01–12) → `cb226a8` (Korosi dan Proteksi Permukaan, 13–23) → `0fc56e3` (Metalurgi Fisik dan Diagram Fasa, 24–35) → `2b9bdb0` (Metalurgi Serbuk dan Material Maju, 36–47) → `f7ea40e` (Pengujian Material dan Analisis Kegagalan, 48–59) → `3c60c2e` (Perlakuan Panas dan Pengerasan, 60–70) → `1986a9a` (Polimer, Keramik, dan Komposit, 71–82); `.gitkeep` dihapus). Verifikasi dengan `git log --oneline -10` setelah fetch.
Mode kerja: **MODE AUDIT SAJA**. DILARANG mengubah, membuat, menghapus, memindahkan, commit, atau push berkas apa pun — termasuk berkas target. Keluaran Anda hanya laporan audit.
Bahasa laporan: Bahasa Indonesia. Laporan audit disajikan dalam **tepat satu blok kode Markdown** (tanpa ringkasan di luar blok).

## 1. Konteks (baca sebelum menilai)

- Tahap ini adalah tahap **blueprint stub**: setiap berkas hanya memuat `<summary><h1>judul naskah</h1></summary>` dan satu paragraf `**Batas Cakupan:**`. Itu **memang disengaja**. JANGAN menuntut kelengkapan Bab 18–24, Subbab 5–7, atau Brief 8 label.
- Ini cabang Bidang 02 **terakhir** yang dibangun (urutan: Konstruksi ✅ → Kontrol ✅ → Konversi ✅ → Rekayasa Terapan dan Keandalan ✅ (perbaikan ronde 3 `34b5bcb`) → Teknik Produksi dan Manufaktur ✅ (ronde 2 `0dccfbd`, LAYAK) → **Material dan Metalurgi** (objek audit ini)). Setelah cabang ini, Bidang 02 **lengkap secara stub** — hal itu **relevan terhadap gate merge PR #29**, tetapi **merge tetap hanya atas perintah Operator**; Auditor tidak berhak memutuskannya.
- **Tidak ada rujukan maju ke cabang yang belum ada** di cabang ini: seluruh target rujukan sudah ada di repo (Teknik Produksi; Rekayasa Terapan dan Keandalan; Konstruksi; Konversi; Matematika; bidang lain yang disebut). Cabang ini juga menjadi **tujuan rujukan maju** dari Teknik Produksi (yang menyebutnya tanpa nomor) — cukup catat, **jangan** mengaudit revisi Teknik Produksi.
- Klausa balik yang diminta Re-Audit Teknik Produksi (Teknik Produksi → Material) **sudah disisipkan** di sisi Material:
  1. **B37** — serbuk logam untuk powder bed fusion (rujuk Buku 14 dan Buku 19 di Teknik Produksi dan Manufaktur), serbuk polimer (Buku 14), serbuk keramik (Buku 19), pola pasir binder jetting (Buku 15).
  2. **B32** — “pengaruh HAZ pada pengelasan serta pencegahan retak dingin dari sisi praktik ada di Buku 41, 42, 48, dan 49 di Teknik Produksi dan Manufaktur”.
  3. **B49** — “prinsip dan aplikasi metode NDT pada pengelasan ada di Buku 49 di Teknik Produksi dan Manufaktur; penerapan NDT pada cacat cor ada di Buku 34 di Teknik Produksi dan Manufaktur”.
  4. **B52** — “fraktografi pengantar ada di Buku 15 di Rekayasa Terapan dan Keandalan”.
  Verifikasi keberadaan dan kecocokan topik klausa-klausa itu; Auditor **tidak perlu meminta** klausa balik yang belum ada kecuali Anda menemukan irisan yang tidak tertutup (sebut sebagai catatan, bukan sebagai temuan P0/P1).
- Penomoran Buku 01–82 berlanjut lintas rumpun dalam cabang ini (pola cabang lain Bidang 02). Rujukan internal tanpa penanda cabang = dalam cabang ini.
- Rujukan lintas-cabang **wajib** menyebut cabang/bidangnya (mis. `Buku 60 di Teknik Produksi dan Manufaktur`; `rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan`; `bidang 01 MATEMATIKA`). Auditor wajib memverifikasi **topik rujukan cocok dengan isi buku yang ditunjuk** (baca judul dan Batas Cakupan target). Peta aktual yang dihasilkan Eksekutor (hasil grep; verifikasi!):
  - `Buku 11` → Teknik Produksi **Buku 60** (Mutu di Rantai Pasok: Supplier dan Incoming Inspection) — kualifikasi/audit pemasok.
  - `Buku 32` → Teknik Produksi **Buku 41, 42, 48, 49** — praktik pengelasan + cacat las (retak dingin, HAZ).
  - `Buku 37` → Teknik Produksi **Buku 14, 19, 15** — serbuk AM (s.d. di atas).
  - `Buku 39` → Teknik Produksi **Buku 14** (serbuk polimer AM); internal **Buku 81**.
  - `Buku 40` → Teknik Produksi **Buku 74, 75** (fisika pemotongan; Taylor/umur alat) dan **Buku 76** (Material Alat Potong: HSS ke Keramik dan PCD).
  - `Buku 41` → Teknik Produksi **Buku 33** (Presisi dan Volume: Lost-Wax, Die Casting, dan Centrifugal).
  - `Buku 42` → Teknik Produksi **Buku 48** (Material yang Tidak Mau Dibujuk: Stainless, Aluminium, dan Ti — pengelasan titanium).
  - `Buku 43` → Teknik Produksi **Buku 40** (Studi Kasus Pengecoran dan Pembentukan: Komponen Otomotif).
  - `Buku 49` → Teknik Produksi **Buku 34** (Ketika Cor Gagal: Cacat dan Inspeksinya) dan **Buku 49** (Cacat Las dan Cara Mendeteksinya).
  - `Buku 52` → Rekayasa **Buku 15** (Patah Bukan Akhir Cerita: Fractography Pengantar) dan **Buku 71** (Belajar dari Kecelakaan: Investigasi Insiden).
  - `Buku 56` → Rekayasa **Buku 14** (FMEA dan FMECA: Dari Desain ke Operasi Mesin).
  - `Buku 17` → Teknik Produksi (umum, tanpa nomor) — praktik pengelasan diserahkan ke cabang itu.
  - `Buku 23, 59` → Rekayasa rumpun **Manajemen Aset dan Rekayasa Pabrik** (tanpa nomor).
  - `Buku 57` → Rekayasa rumpun **Manajemen Perawatan dan RCM** (tanpa nomor).
  - `Buku 65, 66, 69` → Rekayasa rumpun **K3 dan Ergonomi Industri** (tanpa nomor).
  - `Buku 07, 12, 52(–59)` → Konstruksi rumpun **Kekuatan Material dan Teori Kegagalan**, **Metodologi Perancangan Produk**, **Tribologi dan Pelumasan**, **Elemen Mesin** (tanpa nomor).
  - `Buku 08` → Konversi rumpun **Pembangkit Daya Termal dan Mesin Energi Terbarukan** (tanpa nomor).
  - `Buku 48` → **bidang 01 MATEMATIKA** (ketidakpastian statistik).
  - `Buku 45` → **bidang 04 KELISTRIKAN**; `Buku 46, 77` → **bidang 05 KEDOKTERAN DAN ILMU KESEHATAN**; `Buku 10, 46` → **bidang 09 ILMU LINGKUNGAN**; `Buku 69` → **bidang 03 FISIKA**.
  Perhatikan **kebetulan nomor lintas cabang** (mis. `Buku 33`, `Buku 34`, `Buku 40`, `Buku 41`, `Buku 49` ada di >1 cabang Bidang 02): bukan temuan selama cabang disebut secara eksplisit — tetap verifikasi kecocokan topiknya.
- Lokasi: `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/Material dan Metalurgi/`.
- Acuan format: blueprint stub yang sama ada di `01. MATEMATIKA` — bandingkan pola, bukan isi.
- Riset dilakukan “sekedarnya” (kurikulum S1 Teknik Mesin Indonesia; metalurgi fisik, pengecoran, perlakuan panas, pengujian material, polimer/komposit). Judul diutamakan jujur-teknis Bahasa Indonesia. Cabang ini **tidak memuat penanda `[PERLU VERIFIKASI]`** — jangan mengarang standar/edisi; bila Anda menemukan klaim meragukan tentang standar (mis. nomor ASTM/ISO), nyatakan sebagai temuan/catatan jujur, bukan sebagai fakta yang disalahkan tanpa bukti.

## 2. Berkas target (82 berkas, WAJIB dibaca seluruhnya, dari awal sampai akhir)

| Rumpun (folder) | Berkas | Buku |
|---|---|---|
| Ilmu dan Rekayasa Material | 12 | 01–12 |
| Korosi dan Proteksi Permukaan | 11 | 13–23 |
| Metalurgi Fisik dan Diagram Fasa | 12 | 24–35 |
| Metalurgi Serbuk dan Material Maju | 12 | 36–47 |
| Pengujian Material dan Analisis Kegagalan | 12 | 48–59 |
| Perlakuan Panas dan Pengerasan | 11 | 60–70 |
| Polimer, Keramik, dan Komposit | 12 | 71–82 |

File referensi (baca boleh, ubah jangan): `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/**` (pola stub); `BLUEPRINT_PRODUKSI_EBOOK/02. TEKNIK MESIN/{Konstruksi dan Perancangan Mekanikal,Kontrol Mekatronika dan Robotika,Konversi Energi dan Termofluida,Rekayasa Terapan dan Keandalan,Teknik Produksi dan Manufaktur}/**`; `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`; `BLUEPRINT_PRODUKSI_EBOOK/README.md`. Cabang Teknik Produksi dan Manufaktur serta Rekayasa Terapan dan Keandalan **SUDAH DIAUDIT dan TIDAK diminta diaudit ulang**.

## 3. Batasan penting untuk Auditor

1. Audit **apa adanya** (as-is); saran perbaikan terarah, bukan “tulis ulang semua”.
2. Jangan mempermasalahkan branch yang berbeda dengan milik Anda — itu kebijakan platform.
3. Jangan menilai format minimal stub sebagai cacat.
4. `[PERLU VERIFIKASI]` adalah penanda kejujuran, bukan pelanggaran — **tetapi cabang ini tidak memuatnya**; jangan menambah-nambahinya sendiri; bila Anda ragu, katakan sebagai keterbatasan audit, bukan sebagai temuan otomatis.
5. Jangan menyalin isi berkas ke laporan (path + judul cukup); kutipan maksimal 1–2 kalimat per butir.
6. Temuan diberi ID (**M-01, M-02, …** — mulai dari M-01 untuk cabang ini) dengan prioritas **P0** (kesalahan faktual/irisan fatal/pelanggaran aturan keras), **P1** (konflik pemilik topik antar buku/cabang yang merusak pemetaan), **P2** (bahasa, ketepatan, kosmetik, konsistensi kecil).
7. Jangan meminta pengulangan audit atau perbaikan cabang lain (Teknik Produksi, Rekayasa, dsb.).

## 4. Fokus lensa audit

### 4.1 Orisinalitas & pola
1. Pola stub 82/82 (`<details>` → `<summary><h1>…</h1></summary>` → `**Batas Cakupan:**` → `</details>`); nomor 01–82 kontinu & unik; nama berkas/folder persis seperti tercantum di §2.
2. Judul: 0 duplikat; 0 awalan-3-kata kembar; 0 pasangan berbagi ≥2 bigram (uji pada dua tokenizer bila tersedia).
3. Karakter `?` tidak muncul sama sekali (grep): konfirmasi.

### 4.2 Integritas rujukan lintas-cabang (fokus utama)
4. Setiap `Buku NN di <Cabang>` pada §1 benar-benar **memuat topiknya** — verifikasi judul + Batas Cakupan target per judul (daftar lengkap di §1).
5. Tidak ada rujukan bernomor lintas cabang **tanpa** nama cabang/bidang; tidak ada rujukan ke cabang yang tidak ada; nama rumpun yang dirujuk benar ada di repo.
6. Beranda klausa balik §1 (B37, B32, B49, B52) ada dan topiknya cocok; catat bila ada irisan penting yang **belum** tertutup (catatan, bukan temuan).
7. **Kebetulan nomor** (Buku 33/34/40/41/49 di >1 cabang): pastikan cabang disebut — waspada, bukan otomatis temuan.

### 4.3 Irisan internal dan batas antarbuku (contoh yang patut diperiksa — bukan daftar tertutup)
8. B03 (cacat/dislokasi/Hall–Petch) vs B28 (penguatan) vs B60-an (perlakuan panas): pembagian teori vs mekanisme vs praktik tegas.
9. B05 vs B53 vs B54 (sifat mekanis teori vs uji laboratorium vs uji lelah/K_IC): tidak ada tumpang tindih janji.
10. B07 (patah/lelah/creep teori) vs B54 (uji lelah/K_IC lab) vs B52 (fraktografi) vs B56 (analisis kegagalan sistematis) dan B57 (studi kasus): urutan logis dan tanpa duplikasi.
11. B50 ↔ B51 ↔ B55 ↔ B58 (metalografi, SEM/EDS, OES/XRF/XRD, metalografi kuantitatif): tidak saling mengklaim instrumen yang sama.
12. B24 ↔ B25 ↔ B26 ↔ B27 ↔ B29 (diagram fasa, Fe–Fe3C, TTT/CCT, martensit, presipitasi): benar secara metalurgi fisik.
13. B64 ↔ B65 ↔ B66 (karburisasi, nitriding, induksi): urutan dan pembagian jelas; B65 soal gas/keselamatan diserahkan ke Rekayasa (rumpun K3) — cek.
14. B18 ↔ B77 (korosi temperatur tinggi vs TBC keramik) dan B41 (superalloy): batas kimia-korosi vs keramik-aplikasi.
15. B31 ↔ B17 ↔ B32 (sisi gelap paduan vs korosi antarbutir/SCC vs HAZ/retak dingin): tidak saling klaim.
16. B43 (AHSS) ↔ B34 (teori baja) ↔ B62-B63 (perlakuan panas): tidak menjanjikan hal yang sama.
17. Judul dan isi jujur Bahasa Indonesia; tidak ada terjemahan mesin yang rusak; istilah asing disertai konteks.

### 4.4 Substansi teknis (contoh — bukan daftar tertutup)
18. Standar yang disebut ada dan bidangnya benar: uji tarik (ASTM E8 / ISO 6892), kekerasan (ASTM E10 / E18 / E92), impak Charpy (ASTM E23 / ISO 148), uji lelah (ASTM E466), ketangguhan patah (ASTM E399), ukuran butir (ASTM E112), inklusi (ASTM E45), metalografi optik (ASTM E3), Jominy (ASTM A255), kabut garam (ISO 9227 / ASTM B117), perendaman korosi (ASTM G31), pembersihan permukaan (ISO 8501), kompetensi lab (ISO/IEC 17025). **Nomor/edisi tidak perlu diverifikasi ke teks asli** — yang dinilai adalah kecocokan “standar ↔ topik”, bukan nomor edisi.
19. Istilah metalurgi benar: sensitasi (450–850 °C), eutektoid, martensit (Ms/Mf), austenit sisa, γ′, Hall–Petch, Weibull, PREN, retak dingin, HAZ, PWHT, MEFF? (abaikan bila tidak muncul). Bahasa Indonesia konsisten.
20. Klausa “TIDAK membahas …” menunjuk pemilik yang **benar ada dan benar topiknya** — cek setiap milik satu per satu.

### 4.5 Tumpang tindih dan duplikat lintas-cabang
21. Cabang ini adalah **pemilik** prinsip metalurgi/material; verifikasi tidak ada yang menabrak klaim “pemilik” cabang lain:
    - **Teknik Produksi**: praktik las (buku 41–51), pengecoran (31–40), pemesinan (73–82), Metrologi (21–30), AM (11–20) — di sini hanya boleh membahas *sisi material* dengan penunjuk balik yang jelas.
    - **Rekayasa Terapan dan Keandalan**: FMEA (B14), RCA (B12), fraktografi pengantar (B15), K3 (rumpun K3), manajemen aset (rumpun Manajemen Aset) — tidak boleh diklaim ulang di sini.
    - **Konstruksi**: teori kegagalan untuk desain, metodologi perancangan produk, tribologi, elemen mesin — batas dijaga lewat rujukan.
    - **Konversi**: pembangkit daya (referensi ke rumpun itu untuk konteks, bukan klaim).
22. Tidak ada dua berkas di cabang ini yang menjanjikan isi sama (cek judul + Batas Cakupan, semua 82 pasang).

## 5. Cara kerja & jawaban eksplisit

1. Fetch branch; baca seluruh 82 berkas (bukan hanya rumpun tertentu). Audit diff `c204055..` tidak tersedia karena berkas baru — baca apa adanya.
2. Tabel status 82 buku (lulus / perlu perbaikan + alasan ringkas); hitung P0/P1/P2.
3. Temuan: ID mulai **M-01**; prioritas; lokasi; kutipan ringkas; dampak; rekomendasi siap tempel; cara verifikasi.
4. Fakta terverifikasi vs interpretasi vs kebutuhan konfirmasi (jika ada pertanyaan untuk Operator, nomori q1, q2, dst.); keterbatasan audit eksplisit.
5. Jawaban eksplisit:
   (a) Apakah cabang 06 ini **layak menjadi dasar pembangunan penuh Blueprint**?
   (b) **Apakah Bidang 02 TEKNIK MESIN kini lengkap secara stub** (6 cabang × 82/81 buku, semua audit/re-audit)? Jika ya, sebutkan sisa langkah menuju gate merge PR #29 **tanpa memutuskan merge** (keputusan merge ada di Operator).
   (c) Urutan perbaikan bila ada yang terbuka; kriteria tutup ronde 2 yang dapat diuji skrip.
6. Catatan khusus (bukan temuan): ketegasan batas **Material ↔ Teknik Produksi** setelah cabang ini ada (B49 prinsip NDT di TPM vs lab di cabang ini; HAZ; serbuk AM) dan **Material ↔ Rekayasa** (fraktografi; FMEA; K3). Nyatakan apakan cukup tegas.

Format: satu blok kode Markdown, Bahasa Indonesia, tanpa salinan isi berkas.
