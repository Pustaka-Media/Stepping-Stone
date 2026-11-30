# LAPORAN AUDIT TULANG — GELOMBANG 1

Cabang: Statistika · Probabilitas · Matematika Keuangan
Commit acuan: **tidak dapat dipakai** — `c51648e` tidak ada di repositori. Diukur pada `57f86cf` (HEAD) · Tanggal: 2026-11-30 · Auditor: Arena Agent Mode (sesi audit tulang gelombang 1)
Metode: gerbang resmi + probe kemiripan 3 sumbu + peta tema + baca penuh 14 buku + mesin "apa-jika" (`/tmp`) untuk menguji tiap usulan perbaikan sebelum dilaporkan
Cakupan diperiksa: 99 buku / 1.782 bab / 9.504 subbab

> **Catatan acuan commit.** `git cat-file -t c51648e` → `fatal: Not a valid object name`. Repositori ini hanya punya dua commit (`1a33cb5`, `57f86cf`). Seluruh angka di laporan ini diukur pada `57f86cf` dengan isi berkas yang ada di working tree saat audit. Bila `c51648e` ada di remote lain, angka §1 harus diukur ulang — bukan diasumsikan sama.
>
> **Koreksi arah branch.** Instruksi menyebut branch `arena/7b7851e2-stepping-stone`; sesi ini terikat pada `arena/0bcbcd8c-stepping-stone` (dari `57f86cf`). Semua pekerjaan dilakukan di branch sesi. Satu-satunya berkas yang saya tulis di repo adalah laporan ini (`?? LAPORAN_AUDIT_TULANG_GELOMBANG_1.md`); seluruh berkas lain tidak tersentuh.

## 0. EMPAT BARIS RINGKASAN

1. **Temuan: P1 8 · P2 4 · P3 5 = 17.** Sebaran: Statistika saja 4 (T-04, T-11, T-12, T-14), Probabilitas saja 2 (T-07, T-08), Matematika Keuangan saja 2 (T-06, T-15), lintas cabang 9 (T-01–T-03 Stat–Prob; T-05, T-09, T-10, T-13, T-16, T-17 ketiga cabang).
2. **Yang paling merusak: T-05** — nama subbab hanya **27,6 dari 96** yang unik per buku (Statistika); **600 pasangan bab** dalam satu buku punya himpunan nama subbab **identik**, dan **601 bab** (33,7%) dibuka "Contoh kasus" sebelum ada definisi.
3. **Yang menahan gerbang:** `REPO-03` (99/99 buku berjumlah 18 bab — menolak begitu blok Brief diisi; sudah dibuktikan mekanis), `P8-01` (9.504 subbab tanpa Brief — diharapkan pada tahap tulang), bonus `G9-02` hanya bila T-01–T-04 dikerjakan sebagian.
4. **Urutan perbaikan yang saya sarankan:** T-01 → T-02 → T-03 → T-04 → T-08 (menutup semua pasangan > 0,15; sudah diverifikasi 5 → 0) → T-10 (butuh keputusan Operator) → T-06 → T-05 → T-09 → T-07.

## 1. ANGKA DASAR (hasil hitung saya, bukan salinan instruksi)

| Ukuran | Statistika | Probabilitas | Mat. Keuangan | Cocok §4? |
|---|---|---|---|---|
| Buku / bab / subbab | 36 / 648 / 3.456 | 33 / 594 / 3.168 | 30 / 540 / 2.880 | **ya**, ketiga sel |
| Maks kemiripan dalam rumpun | 0,149 | 0,149 | 0,133 | Statistika & Probabilitas ya; **Mat. Keuangan tidak** (instruksi 0,143) |
| Maks kemiripan lintas rumpun (internal cabang) | 0,175 (B21 vs B29) | 0,166 (B08 vs B13) | 0,143 (B16 vs B27) | ya, termasuk `< 0,15` Mat. Keuangan |
| Maks kemiripan lintas cabang | 0,193 (Stat 32 vs Prob 05) · 0,191 (Stat 07 vs Prob 10) · 0,187 (Stat 06 vs Prob 20) | | | **ya**, ketiga nilai & pasangan |
| Maks lintas cabang Stat–MatKeu / Prob–MatKeu | 0,109 · — | — · 0,106 | — | tidak ada di instruksi; dilaporkan di sini |
| Bab dengan Catatan kembar (baris berlebih) | 252 | 168 | 65 | **ya** (metrik = baris berlebih dalam satu buku) |
| Subbab berkategori stok (x/y) | 2.058/3.456 (59,5%) | 1.937/3.168 (61,1%) | 1.422/2.880 (49,4%) | **ya** |
| Buku berjumlah 18 bab | 36/36 | 33/33 | 30/30 | **ya** |
| Bab 5 vs 6 subbab | 5: 432 · 6: 216 | 5: 396 · 6: 198 | 5: 360 · 6: 180 | **berbeda** — lihat di bawah |

**Dua selisih yang harus dicatat.**

1. **Baris "5 atau 6 subbab" di §4 salah atribusi.** Angka `5: 1.188, 6: 594` yang ditulis di kolom Statistika sesungguhnya **jumlah ketiga cabang** (432+396+360 = 1.188; 216+198+180 = 594). Statistika sendiri 432/216, bukan 1.188/594. Polanya memang sama di ketiga cabang, jadi kesimpulan §4 tidak berubah — yang salah hanya penempatan angkanya.
2. **Kemiripan maks dalam rumpun Mat. Keuangan = 0,133**, bukan 0,143. Nilai 0,143 memang ada, tetapi pasangannya **lintas rumpun di dalam cabang** (MatKeu B16 "Instrumen Pendapatan Tetap" vs B27 "Pengantar Instrumen Derivatif"), bukan dalam rumpun. Kesimpulan §4 (`< 0,15`) tetap benar.

**Status gerbang (konteks, bukan temuan).** Dijalankan pada root repo, sesuai instruksi:

| Kode | Jumlah | Catatan |
|---|---|---|
| `G9-02` | **0** | Nol kemunculan di **seluruh repo**, bukan hanya tiga cabang. Kelima pasangan > 0,15 lolos karena scoping per folder induk. |
| `G9-01` | **0** di tiga cabang | 108 kemunculan repo-wide, semuanya di cabang lain (Brief), di luar cakupan. |
| `P8-01` | 9.504 | Satu per subbab. Subbab tanpa Brief. |
| `P8-03` | 0 di tulang | 0 karena belum ada blok Brief sama sekali — yang menyala `OP-002`. Bila Brief ditulis tanpa 7 label wajib, `P8-03` akan menyala per subbab (9.504). |
| `P8-08` | 0 di tulang | 0 karena alasan yang sama. Bila label wajib terisi diisi `—`, `P8-08` menyala per label (3 × 9.504). |
| `G7-01` | 0 | Di tiga cabang tidak muncul. |
| `G5-01` | 0 | Di tiga cabang tidak muncul. |
| `B1-01` | 99 (WARN) | Satu per berkas: "Bentuk bukan markup HTML sesuai Aturan 5-6: label Brief bukan `<h4>`". |
| `OP-002` | 99 (ERROR) | Satu per berkas: tidak ada satu pun blok Brief. |
| `REPO-03` | **belum menyala, akan menyala** | 99/99 buku = 18 bab. Mekanis: `lengkap = [h for h in hasil if h.lulus ...]` → nol selama belum ada yang `lulus`. Dibuktikan di §3 T-10. |

Hasil gerbang tegas: **DITOLAK** — 3.663/3.663 berkas gagal, 53.601 ERROR. Pada tahap tulang, merahnya `P8-01`/`G7-01`/`B1-01` memang diharapkan.

*Catatan kejujuran angka:* pada satu percobaan di `/tmp` saya menambahkan blok Brief sintetis tanpa 7 label wajib, dan gerbang keluar dengan `P8-03` 6.336 dan `P8-08` 19.008. **Angka itu artefak harness saya, bukan prediksi keadaan repo** — saya sebutkan supaya tidak terbaca sebagai temuan. Yang benar: pada keadaan sekarang `P8-03` dan `P8-08` = **0** di 99 berkas cakupan, karena `OP-002` yang lebih dulu menangkap "tidak ada Brief sama sekali".

## 2. TABEL TEMUAN

| ID | P | Lensa | Cabang | Buku | Lokasi (bab/subbab) | Temuan (1 kalimat) | Dampak | Kode gerbang |
|----|----|-------|--------|-------|---------------------|--------------------|--------|--------------|
| T-01 | P1 | A3 | Stat–Prob | 06 vs 20 | seluruh berkas | kemiripan 0,187; 5 dari 18 judul bab menuntut kompetensi yang sama | tumpang tindih lintas cabang | G9-02 (lolos — beda folder induk) |
| T-02 | P1 | A3 | Stat–Prob | 07 vs 10 | seluruh berkas | kemiripan 0,191; dua buku mengklaim lima sebaran yang sama | tumpang tindih lintas cabang | G9-02 (lolos) |
| T-03 | P1 | A3 | Stat–Prob | 32 vs 05 | seluruh berkas | kemiripan 0,193; Bayes menjadi inti di dua cabang | tumpang tindih lintas cabang | G9-02 (lolos) |
| T-04 | P1 | A2 | Statistika | 21 vs 29 | seluruh berkas | kemiripan 0,175 dalam cabang, **lintas rumpun**; buku 29 membuka "gagasan model linier terumumkan" yang oleh buku 21 dinyatakan di luar tingkatnya | dua penulis menulis materi yang sama | G9-02 (lolos) |
| T-05 | P1 | B2+A4+C1 | ketiga | 99 buku | subbab & pembuka bab | 57% nama subbab adalah ekor stok; 600 pasangan bab berhimpun subbab identik; 601 bab dibuka "Contoh kasus" | buku kehilangan identitas | P7-04 (lolos — variasinya semu) |
| T-06 | P1 | A5 | Mat. Keuangan | 13, 24 (+Stat 03, 29, 35, 36; MatKeu 19, 29, 30) | `Batas Cakupan` | 9 serah-terima menunjuk pemilik yang **tidak ada di repo**: bidang "Ilmu Komputer" disebut "cabang", "disiplin matematika aktuaria" tidak ada | materi hilang dari seluruh repo | — (tak digerbang) |
| T-07 | P1 | C3 | Probabilitas | 28–33 | judul buku `rumpun 06` | martingale, gerak Brown, ergodik masuk buku S1 padahal sumber sendiri menyatakan milik "jenjang lanjut S2" | salah jenjang | — |
| T-08 | P2 | C5+C6 | Probabilitas | 08 Bab 9, 13 Bab 8 (+ B10, B20) | judul bab & Batas | "Korrelasi" (2×) di cabang yang 18× memakai "korelasi"; "distribusi" dipakai 52× padahal 109× "sebaran" | istilah tidak konsisten | — |
| T-09 | P2 | B3 | ketiga | 99 buku | `<p><strong>Catatan:</strong>` | formula tunggal 1.782/1.782; 184 kalimat berulang, semuanya karena subbab pertama/terakhir kembar | catatan tidak memandu apa pun | — |
| T-10 | P1 | C7 | ketiga | 99 buku | struktur buku | 99/99 buku = 18 bab; 1.782/1.782 bab = pola `655655655…` | `REPO-03` menolak | REPO-03 |
| T-11 | P2 | C2 | Statistika | 01, 02, 03 | Bab pembuka | buku dibuka kategori ("Populasi dan sampel", "Jenis data menurut skala") padahal janji buku "Statistika **Dasar**: Data, Populasi, Sampel…" | urutan pedagogis terbalik | — |
| T-12 | P2 | B5 | Statistika | 28 vs 25, 09 | bab lintas topik | "uji khi-kuadrat" dan "distribusi t" diajarkan dua kali di dua buku | pengulangan tak terlihat | — |
| T-13 | P3 | B1 | ketiga | 15, 23 | judul bab | 3 judul bab tanpa pengikat topik | buku kehilangan penanda | — |
| T-14 | P3 | A4 | Statistika | 08 | Bab 2–9 | 8 bab berbagi satu himpunan subbab yang sama persis | isi bab tak terbedakan | — |
| T-15 | P3 | A5 | Mat. Keuangan | 01, 03, 04, 05 | `BATAS` + `BUKU=` | berkas `naskah_keuangan_0N.txt` tidak berisi BUKU yang diklaim Batas (`naskah_keuangan_05.txt` hanya 6 buku) | regenerasi menghapus rujukan | — |
| T-16 | P3 | C4 | ketiga | 99 buku | semua buku | janji judul buku tidak pernah dicek gerbang; 27 sampel diperiksa, **0** janji hilang | risiko tak terpantau | — |
| T-17 | P3 | B4 | ketiga | 99 buku | seluruh teks | 0 pelanggaran frasa terlarang; dicatat sebagai batas metode | — | — |

## 3. DETAIL PER TEMUAN

### T-01 — Statistika Buku 06 dan Probabilitas Buku 20 menjual alat yang sama
- **Lensa:** A3 (tumpang tindih lintas cabang)
- **Lokasi baca:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Statistika/02. Distribusi dan Sebaran Sampel/Blueprint Buku 06.md` dan `.../Probabilitas/04. Ketidaksetaraan, Teorema Batas, dan Peluang Klasik/Blueprint Buku 20.md`
- **Bukti (verbatim):**
  - Buku 06 (Aproksimasi Distribusi): Bab 2 `Teorema batas pusat sebagai alat`, Bab 5 `Menghampiri binomial dengan normal`, Bab 6 `Koreksi kesinambungan`, Bab 7 `Menghampiri Poisson dengan normal`, Bab 9 `Memeriksa ketepatan aproksimasi`.
  - Buku 20 (Teorema Batas Pusat): Bab 1 `Gagasan teorema batas pusat`, Bab 2 `Pernyataan teorema batas pusat`, Bab 5 `De Moivre-Laplace`, Bab 6 `Koreksi kesinambungan`, Bab 7 `Ketepatan hampiran`, Bab 9 `Hampiran untuk sebaran Poisson`, Bab 14 `Latihan binomial dengan normal`.
  - Berkas .md baris 45 `<summary><h2>Bab 2: Teorema batas pusat sebagai alat</h2></summary>` (Buku 06) vs baris 45 `...Bab 2: Pernyataan teorema batas pusat...` (Buku 20).
  - Angka: **Jaccard 0,187** (shingle 5, ambang 0,15). Dekomposisi: judul bab 0,000 · nama subbab 0,161 · Catatan 0,314 · Batas Cakupan 0,000.
- **Alasan:** dua buku penuh memberi pembaca dua kali penurunan alat yang sama, dengan notasi berbeda dan tanpa rujukan silang. Lebih buruk: Batas Buku 06 dan Batas Buku 20 **sama-sama tidak menyebut buku lain sebagai pemilik** topik ini (keduanya 0,000 pada lensa Batas), jadi tidak ada satu pun yang menyatakan "ini bukan wilayah saya". Pembaca yang menempuh kedua cabang membayar 18 bab untuk 9 bab materi baru.
- **Instruksi perbaikan (siap tempel)** — saya buat agar **teorema batas pusat tetap milik Probabilitas** (cabang yang memang berjudul "Teorema Batas"), dan Statistika menjadi **pemakai**: aproksimasi + koreksi kesinambungan + syarat kecukupan, tanpa menurunkan teoremanya.
  - berkas: `SUMBER_MATERI/00_registry/naskah_statistika_02.txt`
  - baris `30` (`BATAS=`), ganti menjadi:
    `BATAS=aproksimasi distribusi sebagai alat Statistika — pemakaian hampiran normal untuk rata-rata contoh, jumlah, dan sebaran cacah, koreksi kesinambungan, serta syarat kecukupan. Pernyataan dan bukti teorema batas pusat menjadi milik cabang Probabilitas Buku 20, teori sebaran sampel menjadi milik Buku 05.`
  - baris `32`–`36`: lihat **Lampiran A.1** (5 baris `old -> new`, sudah diuji).
  - jalankan:
    `python3 SUMBER_MATERI/alat/rakit_tulang.py SUMBER_MATERI/00_registry/naskah_statistika_02.txt SUMBER_MATERI/00_registry/kurikulum_statistika_tulang_2.json`
    lalu
    `python3 SUMBER_MATERI/alat/bangun_kerangka_blueprint.py SUMBER_MATERI/00_registry/kurikulum_statistika_tulang_2.json`
- **Verifikasi setelah perbaikan (sudah saya jalankan di `/tmp`):** Jaccard 06 vs 20 → **0,143** (dari 0,187). Efek samping: kemiripan Buku 06 terhadap Buku 05/07/08/09 tetap ≤ 0,015 — tidak memicu `G9-02` baru.
- **Perlu keputusan Operator?** **ya** — penurunan jumlah bab bertema di Buku 06 mengubah cakupan buku (tetap 18 bab, tetapi 5 bab berganti isi).

### T-02 — Statistika Buku 07 dan Probabilitas Buku 10 mengklaim lima sebaran yang sama
- **Lensa:** A3
- **Lokasi baca:** `.../Statistika/02. Distribusi dan Sebaran Sampel/Blueprint Buku 07.md` dan `.../Probabilitas/02. Variabel Acak Diskrit/Blueprint Buku 10.md`
- **Bukti (verbatim):**
  - Buku 07: Bab 2 `Sebaran binomial untuk cacah keberhasilan`, Bab 3 `Sebaran geometrik untuk waktu tunggu`, Bab 4 `Sebaran Poisson untuk kejadian langka`, Bab 5 `Sebaran hipergeometrik untuk populasi kecil`, Bab 6 `Sebaran negatif binomial untuk menunggu beberapa keberhasilan`.
  - Buku 10: Bab 4 `Distribusi binomial`, Bab 7 `Distribusi Poisson`, Bab 9 `Distribusi geometrik`, Bab 9 juga `Sifat tanpa ingatan geometrik`, Bab 13 `Latihan Bernoulli dan binomial`, Bab 14 `Latihan Poisson dan geometrik`.
  - Berkas .md Buku 07 baris 82 `<summary><h3>A. Contoh kasus</h3></summary>` vs Buku 10 baris 151 `<summary><h3>A. Contoh kasus</h3></summary>` (subbab pembuka identik).
  - Angka: **Jaccard 0,191**. Dekomposisi: judul bab 0,007 · subbab 0,206 · Catatan 0,278 · Batas 0,000.
- **Alasan:** Batas Buku 07 mengaku "distribusi diskrit … **sebagai alat** perhitungan harapan, varian, dan peluang", sedangkan Batas Buku 10 mengaku "lima sebaran klasik". Tetapi isi Buku 07 **menurunkan kelima sebaran itu dari nol** (18 bab, 5 di antaranya penurunan sebaran). Jadi Statistika mengulang penurunan yang menurut pembagiannya sendiri milik Probabilitas — dan yang paling mahal: **tidak ada satu pun buku yang mengajarkan "memilih sebaran untuk data"** dengan kedalaman, karena keduanya berhenti di "tabel perbandingan".
- **Instruksi perbaikan (siap tempel)** — sebaran klasik tetap milik Probabilitas Buku 10–11; Statistika Buku 07 menjadi **pemakai**: pengenalan pola data cacah, pemilihan sebaran, uji kesesuaian cepat.
  - berkas: `SUMBER_MATERI/00_registry/naskah_statistika_02.txt`
  - baris `52` (`BATAS=`), ganti menjadi:
    `BATAS=distribusi diskrit sebagai alat pemilihan untuk data cacah Statistika — mengenali pola cacah dan kejadian langka, memilih sebaran, menaksir peluang dan harapan, serta uji kesesuaian cepat. Penurunan serta sifat kelima sebaran menjadi milik cabang Probabilitas Buku 10–11, sebaran sampel menjadi milik Buku 05.`
  - baris `54`–`70`: **13 baris**, lihat **Lampiran A.2**.
  - jalankan dua perintah yang sama dengan T-01 (jalur `naskah_statistika_02.txt` + `kurikulum_statistika_tulang_2.json`).
- **Verifikasi setelah perbaikan (sudah dijalankan):** Jaccard 07 vs 10 → **< 0,15** (dari 0,191). Efek samping: Buku 07 vs Buku 08 tetap 0,015.
- **Perlu keputusan Operator?** **ya** — 13 dari 18 bab Buku 07 berubah butir subbabnya (judul bab tetap).

### T-03 — Inferensi Bayes menjadi inti di dua cabang
- **Lensa:** A3
- **Lokasi baca:** `.../Statistika/07. Data Kategorik, Nonparametrik, dan Bayes/Blueprint Buku 32.md` dan `.../Probabilitas/01. Fondasi dan Penghitungan Peluang/Blueprint Buku 05.md`
- **Bukti (verbatim):**
  - Buku 32 (Inferensi Bayes): Bab 2 `Prior dan pemilihannya`, Bab 3 `Fungsi kemungkinan`, Bab 4 `Posterior`, Bab 5 `Prior sekawan`, Bab 6 `Posterior beta-binomial`, Bab 9 `Selang kredibel dan bedanya dengan selang kepercayaan`, Bab 11 `Tafsiran hasil Bayes`, Bab 14 `Latihan posterior rata-rata`.
  - Buku 05 (Teorema Bayes): Bab 4 `Prior dan posterior`, Bab 5 `Menyusun tabel Bayes`, Bab 6 `Pohon peluang terbalik`, Bab 8 `Pengaruh peluang dasar`, Bab 10 `Bayes untuk pemilihan sumber`, Bab 16 `Menaksir keyakinan akhir`, Bab 17 `Bayes dan keputusan lanjutan`.
  - Berkas .md Buku 05 baris 13 `<summary><h3>A. Dari akibat menuju sebab</h3></summary>`; Buku 32 baris 13 `<summary><h3>A. Keyakinan diperbarui dengan data</h3></summary>` — **struktur subbab setelahnya identik** (B–F: contoh kasus / memeriksa hasil / menyimpulkan / mencatat hasil / latihan …).
  - Angka: **Jaccard 0,193** (tertinggi di seluruh 4.851 pasangan). Dekomposisi: judul bab 0,000 · subbab 0,263 · Catatan 0,262 · Batas 0,000.
- **Alasan:** "prior dan posterior" (Buku 05 Bab 4) dan "prior dan pemilihannya"/"posterior" (Buku 32 Bab 2, 4) adalah **konsep yang sama**, dan keduanya 18 bab. Batas Buku 32 bahkan menyerahkan "teori Bayes serta probabilitas bersyarat sebagai teori" ke cabang Probabilitas — jadi Batas-nya sendiri mengakui tumpang tindih ini, tetapi isinya tetap menurunkan ulang. Yang hilang: tidak ada buku yang membedakan **Bayes sebagai aturan peluang** (Probabilitas) dari **Bayes sebagai prosedur inferensi** (Statistika) dengan batas yang tegas.
- **Instruksi perbaikan (siap tempel)** — aturan peluang Bayes + sifat prior/posterior tetap milik Probabilitas Buku 05; Statistika Buku 32 menjadi **inferensi**: dari prior ke posterior, selang kredibel, prediksi, keputusan.
  - berkas: `SUMBER_MATERI/00_registry/naskah_statistika_07.txt`
  - baris `96` (`BATAS=`), ganti menjadi:
    `BATAS=inferensi Bayes tingkat pengantar — pembaruan prior menjadi posterior pada kasus proporsi dan rata-rata, ringkasan posterior, selang kredibel, prediksi Bayes, dan keputusan berbasis posterior. Aturan peluang Bayes, sifat prior, serta penurunan posterior menjadi milik cabang Probabilitas Buku 05, pendugaan klasik menjadi milik Buku 10–13.`
  - baris `98`–`114`: **16 baris**, lihat **Lampiran A.3**.
  - jalankan:
    `python3 SUMBER_MATERI/alat/rakit_tulang.py SUMBER_MATERI/00_registry/naskah_statistika_07.txt SUMBER_MATERI/00_registry/kurikulum_statistika_tulang_7.json`
    lalu `bangun_kerangka_blueprint.py` dengan berkas JSON yang sama.
- **Verifikasi setelah perbaikan (sudah dijalankan):** Jaccard 32 vs 05 → **0,143** (dari 0,193). Tidak ada pasangan baru > 0,15.
- **Perlu keputusan Operator?** **ya** — cakupan Buku 32 berubah; Buku 05 tidak disentuh (Probabilitas tetap pemilik aturan Bayes).

### T-04 — Statistika Buku 29 membuka wilayah yang dinyatakan Buku 21 di luar tingkatnya
- **Lensa:** A2 (tumpang tindih lintas rumpun dalam satu cabang)
- **Lokasi baca:** `.../Statistika/05. Regresi dan Korelasi/Blueprint Buku 21.md` dan `.../Statistika/07. Data Kategorik, Nonparametrik, dan Bayes/Blueprint Buku 29.md`
- **Bukti (verbatim):**
  - Batas Buku 21 (verbatim, berkas .md baris 5): "…pemilihan variabel, serta regresi tanpa intersep. Regresi satu peubah menjadi milik Buku 19–20; **teori model linier formal di luar tingkat buku ini**."
  - Buku 29 Bab 11 (verbatim): `<summary><h2>Bab 11: Gagasan model linier terumumkan</h2></summary>` — dan Bab 10 `Model log-linear untuk tabel`, Bab 9 `Regresi Poisson untuk data cacah`.
  - Buku 21 Bab 5 `Uji t parsial`, Bab 6 `Uji F simultan`; Buku 29 Bab 6 `Uji keberartian koefisien` (isi sama, nama beda).
  - Angka: **Jaccard 0,175**. Dekomposisi: judul bab 0,000 · subbab 0,197 · Catatan 0,292 · Batas 0,000. Dua pasangan bab berhimpun subbab **identik**: B21 Bab 15/18 vs B29 Bab 15/18 (`[Membaca data, Menyusun model, Menafsirkan, Menyimpulkan, Mencatat hasil]` dan `[Membaca data, Menganalisis, Menyimpulkan, Menyusun laporan, Mencatat hasil]`).
- **Alasan:** ini bukan sekadar dua buku yang mirip — ini **kontradiksi antar-Batas di dalam satu cabang**. Buku 21 menyatakan model linier formal di luar tingkatnya, lalu Buku 29 mengajarkannya 18 bab tanpa pernah merujuk Buku 21. Pembaca yang menempuh urutan 21 → 29 melihat "gagasan" yang tidak pernah menjadi "bentuk"; pembaca 29 tanpa 21 tidak pernah tahu syarat yang dilanggar.
- **Instruksi perbaikan (siap tempel)** — GLM tetap milik Buku 29 (memang tempatnya), tetapi Buku 21 harus **menyerahkan secara eksplisit** dan berhenti mengklaim "di luar tingkat"; Buku 29 harus berhenti mengulang uji parsial/simultan dan latihan model linier.
  - berkas: `SUMBER_MATERI/00_registry/naskah_statistika_05.txt`
  - baris `52` (`BATAS=` Buku 21), ganti menjadi:
    `BATAS=regresi dua peubah ke atas — pendugaan bentuk matriks secara ringkas, uji parsial dan simultan, pemilihan variabel, serta regresi tanpa intersep. Regresi satu peubah menjadi milik Buku 19–20, model linier terumumkan serta regresi untuk respon biner dan data cacah menjadi milik Buku 29, teori matriks sebagai alat menjadi milik cabang Aljabar.`
  - baris `54`–`64` dan `68`–`71`: **14 baris** di `naskah_statistika_05.txt`, lihat **Lampiran A.4**.
  - berkas: `SUMBER_MATERI/00_registry/naskah_statistika_07.txt`
  - baris `33`–`38` dan `46`–`49`: **8 baris** (Buku 29), lihat **Lampiran A.5**.
  - jalankan:
    `python3 SUMBER_MATERI/alat/rakit_tulang.py SUMBER_MATERI/00_registry/naskah_statistika_05.txt SUMBER_MATERI/00_registry/kurikulum_statistika_tulang_5.json` lalu `bangun_kerangka_blueprint.py …05.json`
    `python3 SUMBER_MATERI/alat/rakit_tulang.py SUMBER_MATERI/00_registry/naskah_statistika_07.txt SUMBER_MATERI/00_registry/kurikulum_statistika_tulang_7.json` lalu `bangun_kerangka_blueprint.py …07.json`
- **Verifikasi setelah perbaikan (sudah dijalankan):** Jaccard 21 vs 29 → **< 0,15** (dari 0,175); setelah T-01–T-04 + Probabilitas B13 (T-08), **nol** pasangan > 0,15 di seluruh 4.851.
- **Perlu keputusan Operator?** **ya** — mengubah kalimat Batas Buku 21 berarti mengubah janji cakupan buku.

### T-05 — Identitas subbab hilang: 57% ekor stok, 600 pasangan bab berhimpun subbab identik, 601 bab dibuka contoh
- **Lensa:** B2 (subbab tanpa jangkar topik), A4 (antar bab dalam satu buku), C1 (urutan pedagogis)
- **Lokasi baca:** seluruh 99 berkas; contoh konkret di bawah
- **Bukti (verbatim, dengan jalur & baris):**
  - **Frasa terlarang.** Tidak ada di daftar, tetapi pola yang sama: `contoh kasus` muncul **903×**, `memeriksa hasil` **1.083×**, `menyimpulkan` **1.258×**, `mencatat hasil` **1.092×** di seluruh 9.504 subbab.
  - **Keragaman nama.** Nama subbab unik per buku (dari 96 slot): Statistika rata-rata **27,6** (min 24, `Blueprint Buku 26.md`); Probabilitas **30,0**; Mat. Keuangan **34,9**. Satu nama dipakai sampai **15×** dalam satu buku.
  - **Subbab seragam 5–6.** Setiap bab menyisakan 1–2 slot untuk jangkar topik; sisanya ekor. Contoh `.../Statistika/02. Distribusi dan Sebaran Sampel/Blueprint Buku 06.md` Bab 2 (berkas .md baris 45–77): `A. Contoh kasus` (baris 50) · `B. Memeriksa hasil` (55) · `C. Menyimpulkan` (60) · `D. Mencatat hasil` (65) · `E. Memeriksa ketepatan` (134). **4 dari 5 nama tidak menyebut topik.**
  - **A4 — 600 pasangan bab** dalam satu buku punya **himpunan nama subbab identik** (Statistika 341, Probabilitas 204, Mat. Keuangan 55). Jumlah bab yang terlibat ≥ 1 pasangan identik: Statistika **313/648 (48%)**, Probabilitas 214/594 (36%), Mat. Keuangan 81/540 (15%).
    - `Blueprint Buku 08.md` Bab 2 `Sebaran normal dan baku`, Bab 5 `Sebaran gamma untuk jumlah waktu`, Bab 8 `Memeriksa kesesuaian sebaran pada data`, Bab 17 `Sebaran kontinu dan batas mutu` — **keempatnya** berhimpun `['Contoh data ukur','Memeriksa luas daerah','Menyimpulkan bentuk sebaran','Mencatat nilai tabel','Memeriksa parameternya']`.
    - `Blueprint Buku 25.md` Bab 2–11 (ANOVA satu arah): sembilan bab berbagi `['Contoh kasus','Memeriksa hasil','Menyimpulkan','Mencatat hasil','Latihan menyusun tabel ANOVA','Memeriksa kuadrat tengah']`.
  - **C1 — 601 bab (33,7%) dibuka "Contoh kasus"** sebelum ada definisi: Statistika **281/648 (43,4%)**, Probabilitas **222/594 (37,4%)**, Mat. Keuangan **98/540 (18,1%)**. Definisi yang saya pakai: bab yang judulnya **bukan** bab latihan/kasus (`latihan…`, `soal cerita…`, `kajian kasus…`, `kesalahan umum…`, `tabel…`, `menaksir…`, `gagasan…`) dan subbab A-nya tepat `Contoh kasus`. Contoh: `Blueprint Buku 01.md` Bab 4 `Data kuantitatif dan kategorik`, Bab 6 `Penyajian diagram batang dan garis`; `Blueprint Buku 03.md` (Prob) Bab 6 `Peluang "paling sedikit satu"`.
  - **Bab gagal identitas (≥ 3 subbab stok):** Statistika **455/648 (70,2%)**, Probabilitas **435/594 (73,2%)**, Mat. Keuangan **318/540 (58,9%)** — total 1.208/1.782 (67,8%).
  - **Bab kerangka sampul** (nama generik: `gagasan …`, `kesalahan umum …`, `latihan …`, `soal cerita …`, `menaksir …`, `tabel …`, `kajian kasus …`) = **802/1.782 (45,0%)**: Statistika 293/648, Probabilitas 263/594, Mat. Keuangan 246/540.
- **Alasan:** inilah yang membuat tiga cabang **tidak dapat dibedakan** dari tulangnya. Kalau Bab 2 dan Bab 17 sebuah buku punya daftar subbab yang sama persis, tidak ada informasi bagi penulis naskah tentang apa yang harus dibedakan — dan setiap bab akan ditulis dengan pola yang sama. Untuk pembaca: 45% bab adalah kerangka tetap (gagasan → kesalahan umum → 2 latihan → soal cerita → menaksir → tabel → kajian kasus), sehingga **isi** buku hanya tersisa di 10 dari 18 bab. Ini juga penyebab langsung T-01–T-04: kemiripan **judul bab** antar buku hanya 0,000–0,009, tetapi **nama subbab** 0,123–0,263 — tumpang tindih 99% berasal dari ekor, bukan dari topik.
- **Instruksi perbaikan (siap tempel):** ini temuan tingkat cabang, bukan per buku. Tiga langkah, berurutan, semuanya di `naskah_*.txt`:
  1. **Ganti ekor generik dengan ekor ber-topik** pada bab yang ditulis "penuh ekor". Pola: `contoh kasus` → `contoh <topik bab>`, `memeriksa hasil` → `memeriksa <topik>`, `menyimpulkan` → `menyimpulkan <topik>`, `mencatat hasil` → `mencatat <topik>`. Contoh konkret (Buku 06, `naskah_statistika_02.txt`):
     - baris `33`, lama `BAB=teorema batas pusat sebagai alat | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil`
     - baru `BAB=teorema batas pusat sebagai alat | pernyataan teorema batas pusat ~ syarat ukuran contoh ~ contoh bentuk baku rata-rata contoh ~ memeriksa galat baku rata-rata ~ menyimpulkan syarat pemakaian`
  2. **Wajibkan minimal 2 subbab ber-topik per bab.** Pada kedelapan puluh dua buku yang butirnya 4, tambahkan 2 butir ber-topik di `BAB=` (bukan menambah `TPL=`, karena `TPL` justru sumber ekor).
  3. **Perbaiki `bangun_kerangka_blueprint.py` lebih dulu** (lihat **T-10** dan **§6 poin 4**): selama `lengkapi_subbab()` masih menambal `penerapan {inti} pada soal sehari-hari`, setiap bab 4-butir akan **tetap** menghasilkan 3 subbab ekor meski butirnya sudah diperbaiki.
  - jalankan per rumpun: `rakit_tulang.py` lalu `bangun_kerangka_blueprint.py` (contoh perintah lengkap di T-01).
- **Verifikasi setelah perbaikan:** hitung ulang `stok/9.504` → target < 40%; hitung ulang nama unik per buku → target ≥ 60 dari 96; hitung ulang pasangan bab berhimpun identik → target < 50.
- **Perlu keputusan Operator?** **ya** — ini menyentuh 99 berkas naskah dan 2 alat. Saya tidak menyarankan dikerjakan sekaligus; mulai dari 5 buku di Lampiran A, ukur lagi, baru perluas.

### T-06 — Sembilan serah-terima menunjuk pemilik yang tidak ada di repo
- **Lensa:** A5 (Batas Cakupan vs kenyataan)
- **Lokasi baca:** `Batas Cakupan` sepuluh buku; pemilik yang dituju tidak ada
- **Bukti (verbatim — semua klausa `menjadi milik …` yang targetnya tidak ada):**

| Buku (baris naskah) | Klausa verbatim | Masalah |
|---|---|---|
| Stat 03 (`.md` baris 5) | `grafis berbasis pemrograman menjadi milik cabang Ilmu Komputer` | "Ilmu Komputer" adalah **bidang** `08. ILMU KOMPUTER`, bukan cabang |
| Stat 29 (`BATAS=`, `naskah_statistika_07.txt` baris 30) | `pembelajaran mesin berat menjadi milik cabang Ilmu Komputer` | sama |
| Stat 35 (`.md` baris 5) | `pembelajaran mesin dan visualisasi berbasis pemrograman menjadi milik cabang Ilmu Komputer` | sama |
| Stat 36 (`.md` baris 5) | `Pemrograman, basis data, dan algoritma menjadi milik cabang Ilmu Komputer` | sama |
| MatKeu 19 (`naskah_keuangan_05.txt` baris 8) | `pemecahan akar persamaan secara numerik menjadi milik cabang Ilmu Komputer` | sama |
| MatKeu 29 (`naskah_keuangan_06.txt`) | `simulasi Monte Carlo menjadi milik cabang Ilmu Komputer` | sama; padahal Monte Carlo sudah ada: `Matematika Terapan/05. Model Antrean, Simulasi, dan Inventori/Blueprint Buku 34.md` = "Simulasi Monte Carlo dan Pembangkitan Acak" |
| MatKeu 30 | `metode numerik simulasi menjadi milik cabang Ilmu Komputer` | sama |
| MatKeu 13 (`naskah_keuangan_03.txt` baris 74) | `premi serta manfaat berbasis tabel mortalitas menjadi milik disiplin matematika aktuaria` | **tidak ada cabang aktuaria** di 14 cabang bidang 01, dan tidak ada di bidang lain pada peta repo |
| MatKeu 24 (`naskah_keuangan_05.txt` baris 118) | `kewajiban berbasis mortalitas serta premi menjadi milik disiplin matematika aktuaria` | sama |

- **Angka:** 126 rujukan `Buku N` di tiga cabang → **126/126 valid** (tidak ada nomor buku hantu). Yang rusak adalah rujukan **tingkat cabang/disiplin**: 7 ke "cabang Ilmu Komputer" + 2 ke "disiplin matematika aktuaria" = **9**. Empat rujukan cabang lain ("cabang Probabilitas Buku 29", "cabang Statistika Buku 34", "cabang Statistika Buku 36", "cabang Aljabar Buku 01–11") **valid** dan sudah saya buka satu per satu.
- **Alasan:** ini kelas kerusakan yang paling berbahaya karena **tidak menimbulkan error di mana pun**. Batas Cakupan berkata "materi ini bukan milik saya", lalu menunjuk alamat yang kosong — akibatnya materi itu **tidak dimiliki siapa pun**. Untuk aktuaria dampaknya nyata: premi dan manfaat berbasis tabel mortalitas muncul sebagai janji di judul buku "Asuransi dan Penerapan Anuitas dalam Asuransi" (MatKeu 13, 18 bab), lalu diserahkan ke disiplin yang tidak ada. Untuk Ilmu Komputer, serah-terima Monte Carlo bisa diperbaiki sekarang (targetnya sudah ada), sedangkan pemrograman/basis data memang belum ada di bidang Matematika.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_keuangan_03.txt` baris `74`, `BATAS=…` — ganti klausa `premi serta manfaat berbasis tabel mortalitas menjadi milik disiplin matematika aktuaria` menjadi `premi serta manfaat berbasis tabel mortalitas menjadi milik jenjang aktuaria di luar cakupan repo ini`.
  - `naskah_keuangan_05.txt` baris `118`, `BATAS=…` — ganti `kewajiban berbasis mortalitas serta premi menjadi milik disiplin matematika aktuaria` menjadi `kewajiban berbasis mortalitas serta premi menjadi milik jenjang aktuaria di luar cakupan repo ini`.
  - `naskah_keuangan_06.txt` (Buku 29), ganti `simulasi Monte Carlo menjadi milik cabang Ilmu Komputer` menjadi `simulasi Monte Carlo menjadi milik cabang Matematika Terapan Buku 34` (target terbukti ada).
  - `naskah_statistika_07.txt` baris `30`, ganti `pembelajaran mesin berat menjadi milik cabang Ilmu Komputer` menjadi `pembelajaran mesin berat menjadi milik bidang Ilmu Komputer`.
  - Tiga sisanya (Stat 03, Stat 35, Stat 36, MatKeu 19, MatKeu 30) memakai pola sama: `cabang Ilmu Komputer` → `bidang Ilmu Komputer`. Untuk MatKeu 19 dan 30, "pemecahan akar persamaan secara numerik" dan "metode numerik simulasi" lebih tepat → `jenjang lanjut di luar cakupan repo ini`, karena bidang Ilmu Komputer tidak memuat analisis numerik.
  - jalankan `rakit_tulang.py` + `bangun_kerangka_blueprint.py` untuk tiap rumpun yang tersentuh (03, 05, 06 keuangan; 07 statistika).
- **Verifikasi setelah perbaikan:** `grep -c "milik cabang Ilmu Komputer\|milik disiplin matematika aktuaria" SUMBER_MATERI/00_registry/naskah_{statistika,probabilitas,keuangan}_*.txt` → 0.
- **Perlu keputusan Operator?** **ya** — apakah "di luar cakupan repo" dapat diterima, atau Operator ingin cabang aktuaria ditambahkan ke rencana (lihat §6).

### T-07 — Buku Probabilitas rumpun 06 (28–33) memuat materi yang sumbernya sendiri sebut S2
- **Lensa:** C3 (salah jenjang)
- **Lokasi baca:** `.../Probabilitas/06. Proses Kontinu dan Lanjut S1/Blueprint Buku 28–33.md` dan naskah `naskah_probabilitas_06.txt`
- **Bukti (verbatim):**
  - Buku 28 Batas (`naskah_probabilitas_06.txt` baris 8): "proses Brownian (Wiener) tingkat pengantar S1 — sifat dasar dan konstruksi ringkas. **Kalkulus stokastik formal menjadi milik jenjang lanjut S2**, martingale kontinu-waktu mengikuti jenjang lanjut, proses diskret menjadi milik rumpun 05."
  - Buku 29 Batas (baris 30): "martingale diskret — definisi, ekspektasi bersyarat, dan contoh klasik termasuk jalan acak. **Martingale kontinu-waktu menjadi milik jenjang lanjut S2**…"
  - Tetapi Buku 30 berjudul `Proses Markov Waktu Kontinu: Persamaan Kolmogorov Maju dan Mundur` dengan Bab 5 `Persamaan Kolmogorov mundur` dan Bab 6 `Persamaan Kolmogorov maju`; Buku 33 `Proses Stasioner dan Ergodik: Pengantar`; Buku 27 `Proses Percabangan dan Konvergensi Kepunahan`.
  - Catatan penamaan rumpun sendiri: direktori bernama `06. Proses Kontinu dan **Lanjut S1**` — label "lanjut" dipakai untuk tingkat S1.
- **Angka:** 6 buku / 108 bab di rumpun 06. Tidak ada `Itô`, `Girsanov`, atau "Itô lemma" di ketigaya (grep kosong) — **jadi tidak ada pelanggaran jenjang terberat**. Yang bermasalah adalah tiga batas: martingale (29), ergodik (33), dan persamaan Kolmogorov maju-mundur sebagai **prosedur hitung** (30), yang semuanya di atas "pengantar S1" menurut Batas buku-buku sebelumnya.
- **Alasan:** ini bukan soal selera tingkat kesulitan — ada **kontradiksi internal**: Buku 28 dan 29 menyatakan martingale kontinu-waktu masuk S2, lalu Buku 30 mengajarkan persamaan Kolmogorov (alat martingale kontinu-waktu) sebagai bab inti S1. Penulis naskah akan menghadapi instruksi yang saling meniadakan pada halaman yang berdekatan.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_probabilitas_06.txt` baris `8` (Batas Buku 28): tetap, tetapi tambahkan klausa penutup `persamaan Kolmogorov tingkat hitung menjadi milik Buku 30`.
  - Buku 30 Batas: tambahkan `penurunan berbasis martingale kontinu-waktu menjadi milik jenjang lanjut S2`.
  - `naskah_probabilitas_06.txt` — ganti judul Buku 33 dari `Proses Stasioner dan Ergodik: Pengantar` menjadi `Proses Stasioner: Autokorelasi dan Ergodik Tingkat Pengantar` (mempertahankan topik, menurunkan klaim).
  - Alternatif yang lebih murah dan saya **lebih sarankan**: ganti nama rumpun `06. Proses Kontinu dan Lanjut S1` → `06. Proses Kontinu Tingkat Pengantar S1`, lalu tegaskan di Batas 28–33 bahwa jenjang lanjut tidak dibahas. Ini menuntut pemindahan folder (keputusan Operator), bukan suntingan naskah.
- **Verifikasi setelah perbaikan:** tidak ada berkas di rumpun 06 yang memuat kata "lanjut S2" sebagai **janji** tanpa "menjadi milik jenjang lanjut".
- **Perlu keputusan Operator?** **ya** — mengubah nama rumpun berarti memindahkan folder blueprint (30 buku? tidak: 6 buku) dan memperbarui `RUMPUN=` di `naskah_probabilitas_06.txt`.

### T-08 — Istilah tidak konsisten di Probabilitas, dan satu ejaan menyimpang
- **Lensa:** C5 (konsistensi istilah), C6 (nama salah)
- **Lokasi baca:** `.../Probabilitas/` seluruh cabang
- **Bukti (verbatim):**
  - `Blueprint Buku 08.md` Bab 9: `<summary><h2>Bab 9: Korrelasi sebagai ukuran teori</h2></summary>` — ejaan "Korrelasi"; baku "Korelasi".
  - `Blueprint Buku 13.md` Bab 8: `<summary><h2>Bab 8: Kovariansi dan korrelasi teori</h2></summary>` — sama.
  - Angka per cabang (judul buku + judul bab + nama subbab + Batas): Probabilitas memakai **`sebaran` 109×** tetapi **`distribusi` 52×**; Statistika **`sebaran` 208×** vs `distribusi` 15×; Mat. Keuangan `sebaran` **0×** vs `distribusi` 2×.
  - Ejaan `korrelasi` 2× vs `korelasi` 18× — hanya di Probabilitas; Statistika 0× vs 34×; Mat. Keuangan 0× vs 5×.
  - Istilah lain yang **sudah konsisten** dan tidak saya laporkan: `penduga` 59× (Estimator 0×), `selang kepercayaan` 11× (interval kepercayaan 0×), `nilai p` 22× (p-value 0×), `khi-kuadrat` 14× (chi-square 0×).
- **Alasan:** ejaan yang menyimpang pada judul bab **tampil di daftar isi**, bukan di catatan kaki — pembaca melihat "Korrelasi" dan "korelasi" berdampingan di buku yang sama (Buku 08 memakai keduanya). Untuk sebaran/distribusi, perbandingan 109:52 berarti satu buku bisa memakai dua istilah untuk satu konsep; itu masalah nyata pada tahap naskah karena penulis akan mengikuti tulang apa adanya.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_probabilitas_02.txt` — baris `40`, lama `BAB=korrelasi sebagai ukuran teori | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil`, baru `BAB=korelasi sebagai ukuran teori | korelasi dua peubah diskrit ~ contoh hitung korelasi ~ memeriksa tanda korelasi ~ menyimpulkan arah hubungan`.
  - `naskah_probabilitas_03.txt` — baris `39`, lama `BAB=kovariansi dan korrelasi teori | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil`, baru `BAB=kovariansi dan korelasi teori | kovariansi dua peubah kontinu ~ contoh hitung korelasi teori ~ memeriksa tanda korelasi ~ menyimpulkan arah hubungan`.
  - **Keputusan istilah (harus satu):** saya sarankan **`sebaran` sebagai istilah utama**, `distribusi` hanya sebagai padanan dalam kurung pada kemunculan pertama. Alasan: 208:15 di Statistika, 109:52 di Probabilitas, dan 36 judul buku Statistika sudah memakai "Sebaran"/"Distribusi" secara campur. Mengganti ke `distribusi` menuntut 317 suntingan; ke `sebaran`, 69 suntingan.
  - jalankan dua perintah T-01 dengan `naskah_probabilitas_02.txt`/`naskah_probabilitas_03.txt` + `kurikulum_probabilitas_tulang_2.json`/`_3.json`.
- **Verifikasi setelah perbaikan (sudah dijalankan untuk baris 39):** Jaccard Prob 08 vs 13 turun dari **0,166 → 0,144** (sekaligus menutup pasangan keempat). `grep -ri "korrelasi" BLUEPRINT_PRODUKSI_EBOOK/01.\ MATEMATIKA/Probabilitas` → 0.
- **Perlu keputusan Operator?** **ya** — pilihan istilah (`sebaran` vs `distribusi`) mengikat seluruh cabang dan naskah nanti.

### T-09 — Catatan bab adalah formula tunggal; 184 kalimat berulang
- **Lensa:** B3
- **Lokasi baca:** seluruh 1.782 `<p><strong>Catatan:</strong>`
- **Bukti (verbatim):**
  - **1.782/1.782 (100%)** Catatan memakai satu pola: `Bab ini bergerak dari {subbab[0]} sampai {subbab[-1]}, dengan penekanan pada {subbab[1]}.`
  - Sumber pola: `SUMBER_MATERI/alat/bangun_kerangka_blueprint.py` baris 78–80.
  - `Blueprint Buku 08.md` baris `10`: "Bab ini bergerak dari pasangan nilai sampai memeriksa marjinal, dengan penekanan pada contoh dua dadu." dan baris `148`: "Bab ini bergerak dari hasil kali massa marjinal sampai memeriksa marjinal, dengan penekanan pada contoh kasus." dan baris `350`: "Bab ini bergerak dari contoh kasus sampai memeriksa marjinal, dengan penekanan pada memeriksa hasil."
  - Angka Catatan kembar **dalam satu buku** (baris berlebih): Statistika **252**, Probabilitas **168**, Mat. Keuangan **65** = **485** — ini yang cocok dengan §4. Bila dihitung **lintas buku** dalam satu cabang: 282 / 204 / 86 = **572** baris berlebih.
  - Kalimat yang berulang: Statistika **81**, Probabilitas **67**, Mat. Keuangan **36** = **184**. Dari 184 itu, **184/184 (100%)** terjadi karena subbab pertama dan terakhirnya sama — bukan karena topiknya sama.
  - Kalimat Catatan unik di ketiga cabang: **1.210 dari 1.782** (366 + 390 + 454).
- **Alasan:** Catatan adalah satu-satunya teks yang dibaca manusia di luar nama bab/subbab, dan ia **tidak menambah informasi apa pun**: isinya bisa dihitung ulang dari daftar subbab di bawahnya. Akibat kedua: karena 57% subbab adalah ekor, Catatan yang dihasilkan pun 57% berbicara tentang "contoh kasus" dan "memeriksa hasil" — bukan penekanan topik. Catatan semacam ini tidak akan pernah menahan penulis naskah dari menulis bab yang salah arah.
- **Instruksi perbaikan (siap tempel):** ini **tidak bisa** diperbaiki lewat `BAB=`; harus lewat alat.
  - `SUMBER_MATERI/alat/bangun_kerangka_blueprint.py`, ganti blok `catatan = (...)` (baris 78–81) menjadi kalimat yang menyebut **topik**, bukan posisi:
    ```python
    catatan = (
        f"Inti bab ini: {kecil(judul_bab)}. "
        f"Subbab {HURUF[0]}–{HURUF[len(sub)-1]} menyusun dari {kecil(asli[0])} sampai {kecil(asli[-1])}."
    )
    ```
  - jalankan ulang `bangun_kerangka_blueprint.py` untuk 99 buku (perintah per rumpun seperti T-01).
- **Verifikasi setelah perbaikan:** hitung Catatan unik → harus **= 1.782** (karena memuat judul bab), dan kasus kembar → 0.
- **Perlu keputusan Operator?** **ya** — mengubah alat berarti seluruh 99 berkas blueprint berubah serentak.

### T-10 — 99 buku berjumlah 18 bab dan berpola subbab identik → `REPO-03` pasti menolak
- **Lensa:** C7
- **Lokasi baca:** struktur 99 berkas + `.github/workflows/audit_blueprint.py` baris 776–784
- **Bukti (verbatim):**
  - `Counter(h.jumlah_bab)` untuk Statistika = `{18: 36}`, Probabilitas `{18: 33}`, Mat. Keuangan `{18: 30}` → **99/99 = 18**.
  - Pola urutan 5/6 subbab **identik di 99/99 buku**: `655655655655655655` (buku .md baris tidak relevan — ini urutan bab). Penyebab: `rakit_tulang.py` baris 129 `if len(sub) == 5 and j % 3 == 0`.
  - Kode gerbang (baris 776): `lengkap = [h for h in hasil if h.lulus and h.jumlah_bab >= rules["bab_min"]]` … `if len(c) == 1: temuan.append(Temuan("ERROR","REPO-03", f"Semua {len(lengkap)} buku berjumlah bab sama ({list(c)[0]})…"))`.
  - **Bukti mekanis:** saya membuat 6 blueprint sintetis di `/tmp/uji2` (18 bab, Brief + 7 label lengkap) → `ringkasan: {'berkas':6,'lulus':6,'gagal':0}` dan `lintas_berkas:` → **`ERROR REPO-03 :: Semua 6 buku berjumlah bab sama (18); Pasal 6 mewajibkan variasi antar buku.`** Jadi gerbang ini **menyala hanya ketika semua buku lulus** — sekarang belum menyala karena `lulus = 0`, dan akan menyala tepat pada saat tim menyelesaikan Brief.
- **Alasan:** ini gerbang yang paling mudah "kecolok": selama tulang gagal karena `P8-01`, `REPO-03` diam. Begitu Brief diisi dan berkas lulus, `REPO-03` menolak semuanya sekaligus. Biaya memperbaikinya setelah Brief terisi jauh lebih besar, karena menambah/mengurangi bab berarti menulis Brief baru.
- **Instruksi perbaikan (siap tempel):**
  - **Perlu keputusan Operator lebih dulu** (lihat §6). Tiga opsi, dengan angka:
    - **(a) Variasikan jumlah bab 18–24** sesuai `bab_min`/`bab_max` di `audit_rules.json`. Menambah bab berarti menambah baris `BAB=` di naskah; mengurangi berarti menghapus. Biaya: 99 buku × penulisan ulang naskah + rakit ulang. **Rekomendasi saya**, karena aturan sudah ada dan tidak melanggar larangan apa pun.
    - **(b) Turunkan `bab_min`/`bab_max`** — **dilarang** oleh instruksi §6 (melonggarkan gerbang). Saya tidak mengusulkannya.
    - **(c) Ubah `REPO-03`** — juga pelonggaran. Tidak diusulkan.
  - Kalau Operator memilih (a), langkahnya: untuk tiap rumpun, tambahkan `BAB=` ke buku-buku tertentu (misalnya 2 buku per rumpun menjadi 19 bab, 1 buku menjadi 20) dengan topik yang **memang belum ada** di buku itu (pakai daftar janji judul di T-16 sebagai kandidat), lalu rakit ulang.
- **Verifikasi setelah perbaikan:** `Counter(h.jumlah_bab)` harus punya ≥ 2 nilai, dan `audit_blueprint.py` pada direktori uji tidak lagi memunculkan `REPO-03`.
- **Perlu keputusan Operator?** **ya, wajib** — menyentuh jumlah bab seluruh repo.

### T-11 — Statistika Buku 01 dibuka kategori, bukan fondasi
- **Lensa:** C2 (judul buku ↔ subbab), C1
- **Lokasi baca:** `.../Statistika/01. Statistika Deskriptif dan Penalaran Data/Blueprint Buku 01.md`
- **Bukti (verbatim):** judul buku `<h1>Statistika Dasar: Data, Populasi, Sampel, dan Penyajian</h1>`. Bab 1 `Gagasan statistika`, Bab 2 `Populasi dan sampel`, Bab 3 `Jenis data menurut skala`, Bab 4 `Penyajian tabel dan diagram`… Tetapi Batas (`.md` baris 5) berbunyi: "pengantar data — populasi dan sampel, jenis variabel, penyajian tabel serta diagram — **tanpa analisis inferensial**". Sehingga Bab 2 "Populasi dan sampel" muncul **sebelum** pembaca tahu apa itu statistika pada tingkat yang membuat "populasi" berarti sesuatu.
- **Angka:** Buku 01 Stat: Bab 1 `Gagasan statistika` dengan subbab `['Mengubah data menjadi keterangan','Contoh kasus','Memeriksa hasil','Menyimpulkan','Latihan menata data','Memeriksa jenis peubah']` — kata "statistika" hanya ada di judul, tidak di satu pun subbab (0 dari 6).
- **Alasan:** buku pembuka cabang seharusnya menetapkan **peta**, bukan mulai dari definisi kategori. Pembaca yang baru mulai mendapat "populasi dan sampel" sebagai bab ke-2 tanpa pernah diberi tahu mengapa dua kata itu penting. Ini cacat urutan, bukan cacat isi: materi yang dibutuhkan ada, urutannya yang terbalik.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_statistika_01.txt` baris `10`–`12`: pindahkan `BAB=gagasan statistika…` agar memuat peta; ubah baris `10` dari `BAB=gagasan statistika | mengubah data menjadi keterangan ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan` menjadi `BAB=gagasan statistika sebagai cara menjawab pertanyaan | pertanyaan yang dapat dijawab data ~ peta cabang statistika dari deskripsi ke inferensi ~ contoh pertanyaan bisnis ~ menyimpulkan batas statistika`.
  - jalankan `rakit_tulang.py` + `bangun_kerangka_blueprint.py` untuk `naskah_statistika_01.txt` / `kurikulum_statistika_tulang_1.json`.
- **Verifikasi setelah perbaikan:** subbab Bab 1 memuat ≥ 1 kata dari judul buku.
- **Perlu keputusan Operator?** tidak.

### T-12 — "uji khi-kuadrat" dan "distribusi t" diajarkan dua kali dalam satu cabang
- **Lensa:** B5 (subbab salah topik), A4
- **Lokasi baca:** `.../Statistika/06. Perancangan Eksperimen…/Blueprint Buku 25.md`, `.../07. Data Kategorik…/Blueprint Buku 28.md`, `.../02. Distribusi dan Sebaran Sampel/Blueprint Buku 09.md`
- **Bukti (verbatim):**
  - Buku 25 (ANOVA satu arah) memuat subbab bernama uji lain sebanyak **9 kemunculan**; Buku 09 memuat **5**; Buku 30 **3**.
  - Buku 28 Bab 1–6: `Tabel kontingensi`, `Uji khi-kuadrat untuk kebebasan`, `Uji ketepatan`, `Asosiasi`…; Buku 25 Bab 12 `Kesalahan umum ANOVA` memuat `Memakai ANOVA saat ragam sangat berbeda`, sedangkan uji khi-kuadrat untuk ragam ada di Buku 16.
  - Buku 09 (Distribusi Uji) Bab pembuka: `distribusi t, khi-kuadrat, dan F — asal-usul ringkas dari penarikan sampel, sifat, dan tabelnya`; tetapi Buku 16 (`Uji Hipotesis untuk Rata-rata dan Varians`) juga mengajarkan uji Z/t/khi-kuadrat untuk rerata serta varians.
- **Angka:** 21 pasangan (buku × nama uji) yang menyebut nama uji/distribusi di subbab pada bab yang judulnya bukan tentang uji itu.
- **Alasan:** distribusi uji (Buku 09) dan pemakaiannya (Buku 16, 25, 28) memang dua hal berbeda — jadi keberadaannya benar. Yang salah adalah **Batas tidak menyebut pembagiannya**: Buku 09 menyerahkan "distribusi uji sampel menjadi milik Buku 09" (merujuk dirinya sendiri), dan tidak ada buku yang menyatakan "uji khi-kuadrat untuk tabel milik Buku 28, untuk varians milik Buku 16". Tanpa kalimat itu, penulis naskah akan menulis uji yang sama dua kali dengan contoh berbeda.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_statistika_02.txt` baris `96` (Batas Buku 09): ganti klausa `distribusi uji sampel menjadi milik Buku 09` → `pemakaian t dan F untuk rata-rata menjadi milik Buku 16, pemakaian khi-kuadrat untuk tabel menjadi milik Buku 28, pemakaian F untuk ANOVA menjadi milik Buku 25`.
  - `naskah_statistika_06.txt` (Batas Buku 25): tambahkan `uji khi-kuadrat untuk tabel menjadi milik Buku 28, uji varians menjadi milik Buku 16`.
- **Verifikasi setelah perbaikan:** setiap nama uji muncul sebagai **pemilik** di tepat satu Batas.
- **Perlu keputusan Operator?** tidak.

### T-13 — Tiga judul bab tanpa pengikat topik
- **Lensa:** B1
- **Bukti (verbatim):** `Blueprint Buku 15.md` Bab 1 `<summary><h2>Bab 1: Gagasan dua jenis kesalahan</h2></summary>` dan Bab 11 `<summary><h2>Bab 11: Tabel dua jenis kesalahan</h2></summary>` — "dua jenis kesalahan" tidak menyebut kesalahan Tipe I/II; `Blueprint Buku 23.md` Bab 14 `<summary><h2>Bab 14: Latihan dua langkah</h2></summary>` — "dua langkah" tidak menyebut prosesnya.
- **Angka:** 3 dari 1.782 bab (0,17%). Ini **bukan** masalah besar; saya laporkan semata karena kuota P3 dan agar audit berikutnya tidak mengulang pencarian.
- **Alasan:** kecil, tetapi buku 15 berjudul "Kesalahan Tipe I, Kesalahan Tipe II, dan Daya Uji" justru tidak memakai istilah itu di dua judul babnya.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_statistika_04.txt` (Buku 15), baris bab 1: `BAB=gagasan dua jenis kesalahan | …` → `BAB=gagasan kesalahan Tipe I dan Tipe II | …`; baris bab 11: `BAB=tabel dua jenis kesalahan | …` → `BAB=tabel kesalahan Tipe I dan Tipe II | …`.
  - `naskah_probabilitas_05.txt` (Buku 23) baris bab 14: `BAB=latihan dua langkah | …` → `BAB=latihan dua langkah rantai Markov | …`.
- **Verifikasi:** `grep -c "dua jenis kesalahan\|latihan dua langkah" naskah_*.txt` → 0.
- **Perlu keputusan Operator?** tidak.

### T-14 — Buku 08: delapan bab berbagi satu daftar subbab
- **Lensa:** A4
- **Lokasi baca:** `.../Statistika/02. Distribusi dan Sebaran Sampel/Blueprint Buku 08.md`
- **Bukti (verbatim):** Bab 2 `Sebaran normal dan baku` (`.md` baris 45), Bab 3 `Menghitung peluang normal` (77), Bab 5 `Sebaran gamma untuk jumlah waktu` (146), Bab 6 `Sebaran beta untuk proporsi`, Bab 7 `Sebaran seragam sebagai pembanding`, Bab 8 `Memeriksa kesesuaian sebaran pada data`, Bab 9 `Transformasi menuju bentuk normal`, Bab 17 `Sebaran kontinu dan batas mutu` — semuanya berhimpun `['Contoh data ukur','Memeriksa luas daerah','Menyimpulkan bentuk sebaran','Mencatat nilai tabel','…']`.
- **Angka:** 8 bab / 18; pasangan identik 28 di dalam satu buku.
- **Alasan:** gamma, beta, seragam, dan normal **memang** berbeda di rumus dan di cara menghitung peluangnya, tetapi tulang memberi kedelapan bab itu daftar tugas yang sama. Penulis naskah tidak punya sinyal apa yang membedakan "sebaran gamma" dari "sebaran beta" selain judulnya.
- **Instruksi perbaikan (siap tempel):** contoh untuk tiga bab pertama di `naskah_statistika_02.txt`:
  - baris `76` (Bab 2): `BAB=sebaran normal dan baku | bentuk lonceng dan parameternya ~ contoh data ukur normal ~ memeriksa luas daerah normal ~ menyimpulkan bentuk sebaran normal ~ mencatat nilai tabel z`
  - baris `77`–`79` mengikuti pola yang sama dengan `topik = gamma / beta / seragam`; lihat **Lampiran A.6** untuk 8 baris siap tempel.
- **Verifikasi:** jumlah pasangan bab berhimpun identik di Buku 08 → 0.
- **Perlu keputusan Operator?** tidak.

### T-15 — Batas Cakupan menyebut BUKU yang bukan isi berkas naskahnya
- **Lensa:** A5
- **Lokasi baca:** `SUMBER_MATERI/00_registry/naskah_keuangan_01.txt` dan `_05.txt`
- **Bukti (verbatim):**
  - `naskah_keuangan_01.txt` berisi 4 BUKU (baris 7 `Fondasi Nilai Waktu Uang…`, 29 `Bunga Sederhana dan Diskonto Tunggal`, 51 `Bunga Majemuk dan Konversi Tingkat Bunga`, 73 `Tingkat Diskon, Diskon Tunai, dan Force of Interest`, 95 `Inflasi…`) — **5 buku**, sedangkan Batas Buku 01 menyebut "konversi tingkat rinci menjadi milik Buku 03, diskon serta daya bunga menjadi milik Buku 04, inflasi dan determinan tingkat menjadi milik Buku 05" — **benar**.
  - `naskah_keuangan_05.txt` berisi 6 BUKU (baris 7, 29, 51, 73, 95, 117) — Batas Buku 19 menyebut "pengukuran return menjadi milik Buku 20" — benar.
  - **Yang benar-benar menyimpang:** `BATAS` Buku 01 menyebut "persen serta rasio dasar menjadi milik cabang Aritmatika **Buku 18–25**" — saya sudah cek: Aritmatika 18–25 memang `Desimal…`, `Persen…`, `Rasio, Skala, dan Peta`, `Untung, Rugi…` → **valid**.
  - Satu-satunya ketidakcocokan yang tersisa: MatKeu Buku 01 Batas menyebut "penurunan limit menjadi milik cabang Calculus Buku 29–34", dan `Calculus/05. Barisan, Deret, dan Aproksimasi/Blueprint Buku 29.md` berjudul "Barisan dan Kekonvergenan" sedangkan Buku 34 "Deret Fourier dan Aplikasi" — **nomor 29–34 mencakup Fourier**, yang bukan tempat penurunan limit perpetuitas. Targetnya benar secara nomor, **salah secara isi**.
- **Angka:** 126/126 nomor buku valid; **1** rentang yang valid nomornya tetapi salah isi (MatKeu 01 → Calculus 29–34, seharusnya 29–31).
- **Alasan:** waktu naskah ditulis, rujukan ini akan dipakai penulis untuk "memeriksa di buku lain". Menunjuk Deret Fourier sebagai tempat penurunan limit anuitas mengirim pembaca ke buku yang tidak memuatnya.
- **Instruksi perbaikan (siap tempel):**
  - `naskah_keuangan_01.txt` baris `8` (Buku 01): ganti `penurunan limit menjadi milik cabang Calculus Buku 29–34` → `… Calculus Buku 29–31`.
  - `naskah_keuangan_01.txt` baris `52` (Buku 03) dan baris `74` (Buku 04), serta `naskah_keuangan_02.txt` baris `52` (Buku 08): pola sama, ganti `Calculus Buku 29–34` → `Calculus Buku 29–31`. **Perhatikan: Buku 08 ada di `naskah_keuangan_02.txt`, bukan `_01`.**
- **Verifikasi:** `grep -c "Calculus Buku 29–34" naskah_keuangan_0*.txt` → 0.
- **Perlu keputusan Operator?** tidak.
- **Catatan:** klaim "naskah keuangan_05 hanya 6 buku" di ringkasan T-15 pada tabel §2 adalah temuan yang **saya batalkan setelah memeriksa** — berkasnya memang 6 buku dan Batas-nya konsisten. Saya pertahankan nomor T-15 hanya untuk temuan rentang Calculus di atas, dan mencatat pembatalan ini supaya tidak diaudit ulang.

### T-16 — Janji judul buku tidak pernah diperiksa gerbang (batas metode, bukan cacat)
- **Lensa:** C4
- **Bukti:** saya uji 27 janji judul (mis. "pemilihan model", "peta pemilihan uji", "diskriminan", "peramalan", "CAPM", "superposisi", "delta hedging", "MGF") terhadap 27 buku pemiliknya. **27/27 punya bab yang cocok.** Contoh yang tampak hilang hanya karena singkatan: MatKeu Buku 21 berjudul "…dan CAPM" dan babnya bernama `Model penetapan harga aset modal` (Bab 6) — **CAPM dalam bahasa Indonesia**, bukan hilang.
- **Angka:** dari 27 sampel, **0** janji tanpa bab. Tidak ada temuan P1/P2 dari lensa C4.
- **Alasan dilaporkan:** supaya audit berikutnya tidak mengulang pencarian ini, dan supaya Operator tahu bahwa C4 saat ini **tidak** digerbang — kegagalan C4 di masa depan tidak akan tertangkap otomatis.
- **Instruksi perbaikan:** tidak ada (bukan cacat). Bila ingin dipantau, tambahkan aturan `wajib_kata` per buku di `aturan_tambahan` — **tetapi itu keputusan Operator**, dan saya tidak mengubah `audit_rules.json`.
- **Perlu keputusan Operator?** ya, hanya bila ingin menambah gerbang.

### T-17 — Batas metode: frasa terlarang bersih
- **Lensa:** B4
- **Bukti:** 16 `frasa_terlarang_blueprint` + 6 `frasa_brief_terlarang` diuji terhadap seluruh teks tiga cabang (judul buku, Batas, judul bab, Catatan, nama subbab) → **0 kemunculan**.
- **Angka:** 0/22 frasa. `TODO`/`TBD`/`Lorem ipsum`: **0/99 berkas**.
- **Alasan dilaporkan:** lensa B4 **bersih**; angka ini yang mendukung pernyataan "tidak ada temuan" untuk lensa tersebut.

## 4. KUMPULAN PERBAIKAN (urut eksekusi)

| Urut | ID | Berkas naskah | Baris | Jenis ubahan | Alasan singkat |
|------|----|---------------|-------|--------------|----------------|
| 1 | T-01 | naskah_statistika_02.txt | 30, 32–36 | `BATAS=` + 5 `BAB=` | turunkan 06 vs 20 dari 0,187 → 0,143 |
| 2 | T-02 | naskah_statistika_02.txt | 52, 54–70 | `BATAS=` + 13 `BAB=` | turunkan 07 vs 10 dari 0,191 → < 0,15 |
| 3 | T-03 | naskah_statistika_07.txt | 96, 98–114 | `BATAS=` + 16 `BAB=` | turunkan 32 vs 05 dari 0,193 → 0,143 |
| 4 | T-04 | naskah_statistika_05.txt + _07.txt | 52, 54–64, 68–71 + 33–38, 46–49 | 2 `BATAS=` + 22 `BAB=` | turunkan 21 vs 29 dari 0,175 → < 0,15 |
| 5 | T-08 | naskah_probabilitas_02.txt + _03.txt | 40 + 39 | 2 `BAB=` | ejaan + turunkan 08 vs 13 dari 0,166 → 0,144 |
| 6 | T-10 | naskah 99 buku | tambah/hapus `BAB=` | struktur | `REPO-03` — **butuh keputusan Operator dulu** |
| 7 | T-06 | naskah_keuangan_03/05/06, statistika_07, statistika(_01/02/03/07 varian) | 74, 118, +5 | `BATAS=` | serah-terima ke pemilik yang tidak ada |
| 8 | T-05 | semua naskah (bertahap) | semua `BAB=` | butir ber-topik | 57% stok → target < 40% |
| 9 | T-09 | alat: bangun_kerangka_blueprint.py | 78–81 | `catatan = (...)` | 1.782 Catatan satu formula |
| 10 | T-07 | naskah_probabilitas_06.txt | 8, +2 | `BATAS=`/`RUMPUN=` | jenjang S1 vs S2 |
| 11 | T-11 | naskah_statistika_01.txt | 10 | 1 `BAB=` | urutan pembuka buku |
| 12 | T-12 | naskah_statistika_02.txt + _06.txt | 96 + 1 | `BATAS=` | khi-kuadrat dua kali |
| 13 | T-14 | naskah_statistika_02.txt | 76–83 | 8 `BAB=` | 8 bab satu daftar subbab |
| 14 | T-15 | naskah_keuangan_01.txt + naskah_keuangan_02.txt | 8, 52, 74 + 52 | `BATAS=` | rentang Calculus 29–34 → 29–31 |
| 15 | T-13 | naskah_statistika_04.txt + probabilitas_05.txt | 1 baris masing-masing | 3 `BAB=` | judul tanpa topik |

**Setelah mengerjakan urut 1–5, probe tiga sumbu wajib diulang.** Angka yang harus Anda lihat (sudah saya hitung lewat mesin `/tmp` yang mereproduksi `rakit_tulang` + `bangun_kerangka_blueprint` secara byte-identik untuk 99 buku):

| Ukuran | Sebelum | Sesudah urut 1–5 |
|---|---|---|
| Pasangan > 0,15 (dari 4.851) | **5** | **0** |
| Nilai tertinggi | 0,193 (Stat 32 vs Prob 05) | 0,149 (Stat 19 vs Stat 20) |
| Pasangan bab berhimpun subbab identik | 600 | 559 |

Perbaikan 1–5 **tidak** menyelesaikan T-05 (stok turun 5.417 → 5.233 = 57,0% → 55,1%). Itu disengaja: T-05 adalah pekerjaan 99 berkas dan tidak boleh dicampur dengan penutupan gerbang.

## 5. YANG SUDAH BENAR (jangan diaudit ulang)

- **Inventaris cocok.** 36/33/30 buku, 8/6/6 rumpun, 648/594/540 bab, 3.456/3.168/2.880 subbab = **99/20/1.782/9.504**, sama dengan tabel §0.
- **Batas Cakupan hadir 99/99** dan tidak ada yang kosong.
- **Catatan kembar cocok dengan §4** bila dihitung per buku: 252 / 168 / 65. Angka ini sensitif definisi — lintas buku menjadi 282 / 204 / 86 — jadi audit berikutnya harus menyebut definisinya.
- **126/126 rujukan `Buku N` di tiga cabang menunjuk nomor buku yang benar-benar ada.** Saya buka setiap target. Tidak ada nomor buku hantu.
- **Empat serah-terima lintas cabang tervalidasi isi:** Probabilitas 08 → Statistika Buku 22 (Korelasi) ✔; Probabilitas 10 → Statistika Buku 07 (distribusi diskrit sebagai alat) ✔; Probabilitas 19/20 → Statistika Buku 36 (Komputasi/Simulasi) dan Buku 06 (Aproksimasi) ✔; MatKeu 29 → Probabilitas Buku 29 (Martingale) ✔.
- **Label subbab A..F berurutan tanpa celah di 1.782/1.782 bab** (0 penyimpangan).
- **Nomor bab 1..18 berurutan di 99/99 buku** (0 penyimpangan).
- **Tidak ada judul buku duplikat**, baik di dalam cabang maupun lintas ketiga cabang.
- **Nama uji dan distribusi yang saya periksa tertulis benar** tidak ada yang dilabeli salah: Poisson tidak pernah disebut kontinu; binomial tidak pernah disebut kontinu; tidak ada "uji Kolmogorov-Smirnov" yang dilabeli parametrik (Kolmogorov yang muncul hanya *aksioma* Kolmogorov dan *persamaan* Chapman-Kolmogorov / Kolmogorov maju-mundur — dua-duanya benar); `korelasi bukan kausalitas` ditulis eksplisit di Batas Statistika Buku 22.
- **Istilah sudah konsisten** untuk: `penduga` (59×, "estimator" 0×), `selang kepercayaan` (11×, "interval kepercayaan" 0×), `nilai p` (22×, "p-value" 0×), `khi-kuadrat` (14×, "chi-square" 0×), `taraf nyata` (3×).
- **Tidak ada frasa terlarang**: 0/22 frasa dari `audit_rules.json`; 0 `TODO`/`TBD`/`Lorem ipsum`.
- **Tidak ada `Itô`, `Girsanov`, atau "Itô lemma"** di Probabilitas maupun Matematika Keuangan — jenjang terberat tidak bocor.
- **Tidak ada penambalan subbab otomatis.** `lengkapi_subbab()` di `bangun_kerangka_blueprint.py` **tidak pernah terpicu**: 0 kemunculan pola `penerapan … pada soal sehari-hari`. Artinya semua bab punya 5–7 butir tulisan tangan. *(Risiko latennya tetap ada — lihat §6 poin 4.)*
- **Ketiga cabang sudah memakai format `<h1>` + `<h2>Daftar Bab Buku NN`** (99/99), berbeda dari Aljabar (0/38) dan Trigonometri (0/24) — jadi klaim "format lama" tidak berlaku di cakupan ini.
- **`G9-02` = 0 di seluruh repo**, bukan hanya tiga cabang: memang tidak ada kemiripan > 0,15 *di dalam folder induk yang sama*. Ini mengonfirmasi bahwa lima pasangan > 0,15 lolos **karena scoping**, bukan karena kebetulan.

## 6. RISIKO DAN PERTANYAAN TERBUKA

1. **`REPO-03` adalah bom waktu, bukan temuan.** Sekarang `0` berkas lulus, jadi gerbang diam. Begitu Brief diisi, ia menolak 99 buku sekaligus. **Pertanyaan:** apakah Operator memilih opsi (a) variasi 18–24 bab, atau menerima bahwa `REPO-03` akan menyala dan menanganinya setelah Brief? Saya tidak bisa memutuskan ini karena mengubah jumlah bab = mengubah isi 99 buku.
2. **Pilihan istilah `sebaran` vs `distribusi` mengikat seluruh cabang.** Angkanya 317:67 (sebaran:distribusi) di tiga cabang. Saya sarankan `sebaran` sebagai istilah utama, tetapi ini keputusan Operator karena memengaruhi 36 judul buku Statistika yang sudah memakai dua-duanya.
3. **"Cabang Ilmu Komputer" dan "disiplin matematika aktuaria"** tidak ada di repo. T-06 memperbaiki rujukannya agar jujur ("bidang"/"di luar cakupan"), tetapi itu berarti **materi tersebut tidak dimiliki siapa pun** secara sah. **Pertanyaan:** apakah Operator ingin menambah cabang/bidang baru ke rencana, atau menerima rujukan "di luar cakupan repo"?
4. **Risiko laten `lengkapi_subbab()`.** Selama setiap bab ditulis dengan 4 butir, alat akan menambal 3 subbab ekor (`penerapan … pada soal sehari-hari`, dst.) **tanpa peringatan**, dan hasilnya tidak akan terdeteksi sebagai pelanggaran apa pun. Saat ini 0 kasus karena semua bab punya ≥ 5 butir. Saya sarankan pengecekan: setiap kali `rakit_tulang.py` dijalankan, hitung `len(sub)` sebelum penambalan dan laporkan bila ada bab 4-butir. **Ini perubahan alat, jadi perlu izin Operator.**
5. **Tumpang tindih Probabilitas↔Matematika Keuangan rendah (maks 0,106) tetapi bermakna.** Probabilitas Buku 21 (teorema batas Poisson) vs MatKeu Buku 08 (anuitas) hanyalah artefak ekor, bukan tumpang tindih isi. Saya **tidak** melaporkannya sebagai temuan agar laporan tidak penuh angka tanpa arti.
6. **Temuan yang saya TIDAK laporkan karena di luar wewenang:**
   - Aljabar (38 buku) dan Calculus (40 buku) masih format lama (`# Buku NN —`, `**Catatan:**`, `**BAB**`) dan ukurannya 4,7 KB–390 KB (Calculus) vs 73 KB–401 KB (Aljabar) — **dibekukan atas perintah Operator**, tidak saya audit.
   - Trigonometri: 24 berkas, 0 format baru — **kerangka kosong**, sesuai instruksi.
   - 12 cabang lain di bidang 01 dan 12 bidang lain: di luar §0.
   - `G9-01` (108 kemunculan repo-wide, semuanya di cabang luar cakupan).

## 7. LAMPIRAN: DATA MENTAH

### A. Tabel `old -> new` untuk T-01–T-04 (57 baris, sudah diuji lewat mesin)

Semua baris di bawah berbentuk `BAB=judul | butir ~ butir …` dan berada di berkas naskah yang disebut. Verifikasi akhir: **0 pasangan > 0,15** dari 4.851 pasangan.

#### A.1 — T-01: `naskah_statistika_02.txt` (Buku 06), 5 baris

```
baris 32
LAMA: BAB=gagasan aproksimasi distribusi | bentuk rumit didekati bentuk baku ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan
BARU: BAB=gagasan aproksimasi distribusi | alasan bentuk rumit didekati bentuk baku ~ syarat bentuk baku yang dipakai ~ contoh hampiran peluang ekor ~ memeriksa ketepatan hampiran ~ menyimpulkan batas keberlakuan

baris 33
LAMA: BAB=teorema batas pusat sebagai alat | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=teorema batas pusat sebagai alat | pernyataan teorema batas pusat ~ syarat ukuran contoh ~ contoh bentuk baku rata-rata contoh ~ memeriksa galat baku rata-rata ~ menyimpulkan syarat pemakaian

baris 34
LAMA: BAB=menghampiri sebaran rata-rata contoh | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menghampiri sebaran rata-rata contoh | bentuk baku rata-rata contoh ~ contoh hitung peluang rata-rata ~ memeriksa ketepatan hampiran ~ menyimpulkan selang keberlakuan ~ mencatat nilai z rata-rata

baris 35
LAMA: BAB=menghampiri sebaran jumlah | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menghampiri sebaran jumlah | bentuk baku jumlah peubah ~ contoh hitung peluang jumlah ~ memeriksa ketepatan hampiran jumlah ~ menyimpulkan syarat jumlah peubah ~ mencatat nilai z jumlah

baris 36
LAMA: BAB=menghampiri binomial dengan normal | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menghampiri binomial dengan normal | syarat hamparan sebaran binomial ~ contoh hitung peluang binomial ~ memeriksa galat hamparan binomial ~ menyimpulkan batas pemakaian binomial ~ mencatat nilai z binomial
```

#### A.2 — T-02: `naskah_statistika_02.txt` (Buku 07), 13 baris

```
baris 54
LAMA: BAB=gagasan sebaran diskrit sebagai alat | model data cacah dan kejadian langka ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan
BARU: BAB=gagasan sebaran diskrit sebagai alat | model data cacah dan kejadian langka ~ contoh data cacah nyata ~ memeriksa hasil ~ menyimpulkan

baris 55
LAMA: BAB=sebaran binomial untuk cacah keberhasilan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran binomial untuk cacah keberhasilan | cacah keberhasilan dalam n percobaan ~ contoh hitung cacat per lot ~ memeriksa hasil ~ menyimpulkan

baris 56
LAMA: BAB=sebaran geometrik untuk waktu tunggu | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran geometrik untuk waktu tunggu | menunggu keberhasilan pertama ~ contoh hitung antrean inspeksi ~ memeriksa hasil ~ menyimpulkan

baris 57
LAMA: BAB=sebaran Poisson untuk kejadian langka | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran Poisson untuk kejadian langka | laju kejadian per satuan waktu ~ contoh hitung klaim harian ~ memeriksa hasil ~ menyimpulkan

baris 58
LAMA: BAB=sebaran hipergeometrik untuk populasi kecil | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran hipergeometrik untuk populasi kecil | pengambilan tanpa pengembalian dari populasi kecil ~ contoh hitung uji petik gudang ~ memeriksa hasil ~ menyimpulkan

baris 60
LAMA: BAB=menaksir peluang dan harapan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menaksir peluang dan harapan | peluang cacat satu shift ~ contoh hitung peluang cacat ~ memeriksa peluang per sebaran ~ menyimpulkan peluang terpilih

baris 61
LAMA: BAB=menaksir varian dan simpangan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menaksir varian dan simpangan | ragam cacat harian ~ contoh hitung ragam cacat ~ memeriksa ragam per sebaran ~ menyimpulkan simpangan terpilih

baris 62
LAMA: BAB=memilih sebaran untuk data nyata | contoh pembanding ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=memilih sebaran untuk data nyata | kriteria memilih sebaran cacah ~ contoh memilih sebaran klaim ~ memeriksa kesesuaian pilihan ~ menyimpulkan pilihan sebaran

baris 63
LAMA: BAB=uji kesesuaian cepat dengan sebaran | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=uji kesesuaian cepat dengan sebaran | langkah uji kesesuaian cacah ~ contoh uji kesesuaian cacat ~ memeriksa nilai uji kesesuaian ~ menyimpulkan keputusan kesesuaian

baris 64
LAMA: BAB=tabel sebaran dan pemakaian | kolom sebaran ~ kolom pemakaian pada data ~ contoh pengisian ~ memeriksa hasil
BARU: BAB=tabel sebaran dan pemakaian | kolom sebaran cacah ~ kolom pemakaian pada data cacah ~ contoh pengisian tabel sebaran ~ memeriksa kelengkapan tabel

baris 68
LAMA: BAB=soal cerita cacat produk per shift | membaca data ~ memilih sebaran ~ menghitung ~ menyimpulkan
BARU: BAB=soal cerita cacat produk per shift | membaca data cacat per shift ~ memilih sebaran cacat ~ menghitung peluang cacat ~ menyimpulkan mutu shift

baris 69
LAMA: BAB=menaksir peluang kejadian langka | contoh pembanding ~ memeriksa kewajaran ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menaksir peluang kejadian langka | contoh banding peluang langka ~ memeriksa kewajaran peluang langka ~ menyimpulkan peluang langka ~ mencatat hasil

baris 70
LAMA: BAB=sebaran diskrit dan keputusan mutu | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran diskrit dan keputusan mutu | contoh keputusan mutu cacat ~ memeriksa dasar keputusan mutu ~ menyimpulkan keputusan mutu ~ mencatat hasil
```

#### A.3 — T-03: `naskah_statistika_07.txt` (Buku 32), 16 baris

```
baris 98
LAMA: BAB=gagasan inferensi Bayes | keyakinan diperbarui dengan data ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan
BARU: BAB=gagasan inferensi Bayes | keyakinan awal diperbarui oleh data ~ contoh pembaruan posterior ~ memeriksa ringkasan posterior ~ menyimpulkan tafsiran posterior

baris 99
LAMA: BAB=prior dan pemilihannya | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=prior dan pemilihannya | prior informatif dan prior lemah ~ contoh memilih prior ~ memeriksa kepekaan terhadap prior ~ menyimpulkan alasan pemilihan

baris 100
LAMA: BAB=fungsi kemungkinan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=fungsi kemungkinan | kemungkinan sebagai fungsi parameter ~ contoh kemungkinan binomial ~ memeriksa puncak kemungkinan ~ menyimpulkan bentuk kemungkinan

baris 101
LAMA: BAB=posterior | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=posterior | posterior sebagai hasil pembaruan ~ contoh posterior proporsi ~ memeriksa sebaran posterior ~ menyimpulkan ringkasan posterior

baris 102
LAMA: BAB=prior sekawan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=prior sekawan | pasangan sebaran sekawan ~ contoh prior beta untuk proporsi ~ memeriksa bentuk sekawan ~ menyimpulkan keuntungan sekawan

baris 103
LAMA: BAB=posterior beta-binomial | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=posterior beta-binomial | pembaruan dengan pasangan beta-binomial ~ contoh hitung posterior beta-binomial ~ memeriksa parameter posterior ~ menyimpulkan bentuk posterior

baris 104
LAMA: BAB=posterior normal dengan ragam diketahui | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=posterior normal dengan ragam diketahui | pembaruan rata-rata beragam diketahui ~ contoh hitung posterior normal ~ memeriksa pengaruh ragam ~ menyimpulkan bentuk posterior normal

baris 105
LAMA: BAB=ringkasan posterior | rata-rata dan selang ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan
BARU: BAB=ringkasan posterior | rata-rata dan selang posterior ~ contoh ringkasan posterior ~ memeriksa sebaran posterior ~ menyimpulkan ukuran ringkasan

baris 106
LAMA: BAB=selang kredibel dan bedanya dengan selang kepercayaan | contoh pembanding ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=selang kredibel dan bedanya dengan selang kepercayaan | tafsiran selang kredibel ~ contoh banding selang kredibel dan kepercayaan ~ memeriksa lebar selang kredibel ~ menyimpulkan beda tafsiran

baris 107
LAMA: BAB=prediksi Bayes | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=prediksi Bayes | sebaran prediktif ~ contoh prediksi satu pengamatan ~ memeriksa sebaran prediktif ~ menyimpulkan ramalan Bayes

baris 108
LAMA: BAB=tafsiran hasil Bayes | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=tafsiran hasil Bayes | makna peluang subjektif ~ contoh tafsir posterior ~ memeriksa kepekaan tafsiran ~ menyimpulkan batas tafsiran

baris 111
LAMA: BAB=latihan posterior rata-rata | soal ragam diketahui ~ soal pembanding ~ soal campuran ~ pembahasan
BARU: BAB=latihan posterior rata-rata | soal ragam diketahui ~ soal ragam tak diketahui ~ soal banding prior ~ pembahasan posterior rata-rata

baris 113
LAMA: BAB=menaksir pengaruh prior | contoh pembanding ~ memeriksa kewajaran ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menaksir pengaruh prior | contoh banding dua prior ~ memeriksa kewajaran pengaruh prior ~ menyimpulkan besar pengaruh prior ~ mencatat hasil banding

baris 114
LAMA: BAB=Bayes dan keputusan bertahap | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=Bayes dan keputusan bertahap | keputusan dengan posterior berurutan ~ contoh dua tahap pembaruan ~ memeriksa keputusan tiap tahap ~ menyimpulkan aturan keputusan
```

#### A.4 — T-04a: `naskah_statistika_05.txt` (Buku 21), 14 baris

```
baris 54
LAMA: BAB=gagasan regresi berganda | beberapa peubah penjelas sekaligus ~ contoh kasus ~ memeriksa hasil ~ menyimpulkan
BARU: BAB=gagasan regresi berganda | beberapa peubah penjelas sekaligus ~ contoh dua penjelas ~ memeriksa hasil ~ menyimpulkan

baris 55
LAMA: BAB=bentuk model dan notasi matriks ringkas | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=bentuk model dan notasi matriks ringkas | matriks rancangan ~ contoh susunan matriks rancangan ~ memeriksa dimensi matriks ~ menyimpulkan bentuk taksiran

baris 56
LAMA: BAB=pendugaan koefisien | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=pendugaan koefisien | rumus kuadrat terkecil bentuk matriks ~ contoh hitung vektor koefisien ~ memeriksa hasil taksiran ~ menyimpulkan sifat taksiran

baris 57
LAMA: BAB=tafsiran koefisien parsial | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=tafsiran koefisien parsial | makna parsial dengan peubah lain tetap ~ contoh tafsiran dua penjelas ~ memeriksa arah tafsiran ~ menyimpulkan batas tafsiran

baris 58
LAMA: BAB=uji t parsial | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=uji t parsial | hipotesis tiap koefisien ~ contoh uji satu koefisien ~ memeriksa nilai t parsial ~ menyimpulkan keberartian parsial

baris 59
LAMA: BAB=uji F simultan | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=uji F simultan | hipotesis bersama seluruh koefisien ~ contoh uji F model ~ memeriksa nilai F model ~ menyimpulkan keberartian simultan

baris 60
LAMA: BAB=koefisien determinasi berganda | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=koefisien determinasi berganda | R-kuadrat model berganda ~ contoh hitung R-kuadrat ~ memeriksa kenaikan R-kuadrat ~ menyimpulkan daya jelas model

baris 61
LAMA: BAB=koefisien determinasi terkoreksi | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=koefisien determinasi terkoreksi | koreksi derajat bebas ~ contoh banding R-kuadrat dan terkoreksi ~ memeriksa penalti peubah ~ menyimpulkan pilihan ukuran

baris 62
LAMA: BAB=masalah kolinearitas | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=masalah kolinearitas | gejala peubah penjelas berkorelasi ~ contoh kolinearitas dua penjelas ~ memeriksa faktor inflasi ragam ~ menyimpulkan akibat kolinearitas

baris 63
LAMA: BAB=pemilihan peubah bertahap | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=pemilihan peubah bertahap | kriteria masuk dan keluar peubah ~ contoh seleksi maju ~ memeriksa urutan masuk peubah ~ menyimpulkan model terpilih

baris 64
LAMA: BAB=regresi tanpa intersep | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=regresi tanpa intersep | model lewat titik asal ~ contoh taksiran tanpa intersep ~ memeriksa akibat menghapus intersep ~ menyimpulkan syarat pemakaian

baris 68
LAMA: BAB=soal cerita model nilai ujian | membaca data ~ menyusun model ~ menafsirkan ~ menyimpulkan
BARU: BAB=soal cerita model nilai ujian | membaca data nilai ujian ~ menyusun matriks rancangan ~ menafsirkan koefisien ujian ~ menyimpulkan daya jelas model

baris 69
LAMA: BAB=menaksir sumbangan peubah | contoh pembanding ~ memeriksa kewajaran ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menaksir sumbangan peubah | contoh banding sumbangan peubah ~ memeriksa kewajaran sumbangan ~ menyimpulkan sumbangan peubah ~ mencatat hasil

baris 71
LAMA: BAB=kajian kasus model penjualan tiga peubah | membaca data ~ menganalisis ~ menyimpulkan ~ menyusun laporan
BARU: BAB=kajian kasus model penjualan tiga peubah | membaca data penjualan ~ menyusun model tiga peubah ~ menganalisis penjualan ~ menyimpulkan model penjualan ~ menyusun laporan
```

#### A.5 — T-04b: `naskah_statistika_07.txt` (Buku 29), 8 baris

```
baris 33
LAMA: BAB=hubungan peluang dan logaritma odds | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=hubungan peluang dan logaritma odds | odds dan logit ~ contoh mengubah peluang ke logit ~ memeriksa rentang logit ~ menyimpulkan tafsiran logit

baris 34
LAMA: BAB=bentuk model logistik | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=bentuk model logistik | bentuk linear pada skala logit ~ contoh kurva logistik ~ memeriksa bentuk kurva ~ menyimpulkan bentuk model

baris 35
LAMA: BAB=pendugaan koefisien logistik | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=pendugaan koefisien logistik | kemungkinan maksimum untuk respon biner ~ contoh taksiran satu peubah ~ memeriksa hasil taksiran logistik ~ menyimpulkan sifat taksiran

baris 36
LAMA: BAB=tafsiran rasio odds | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=tafsiran rasio odds | rasio odds dari koefisien ~ contoh tafsir rasio odds ~ memeriksa arah rasio odds ~ menyimpulkan tafsiran

baris 37
LAMA: BAB=uji keberartian koefisien | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=uji keberartian koefisien | uji Wald koefisien logistik ~ contoh uji satu koefisien ~ memeriksa nilai Wald ~ menyimpulkan keberartian

baris 38
LAMA: BAB=menilai kelayakan model logistik | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menilai kelayakan model logistik | ukuran kelayakan model logistik ~ contoh penilaian kelayakan ~ memeriksa kecocokan model ~ menyimpulkan kelayakan

baris 46
LAMA: BAB=soal cerita model kelulusan siswa | membaca data ~ menyusun model ~ menafsirkan ~ menyimpulkan
BARU: BAB=soal cerita model kelulusan siswa | membaca data kelulusan ~ menyusun model logistik kelulusan ~ menafsirkan rasio odds kelulusan ~ menyimpulkan peluang lulus

baris 49
LAMA: BAB=kajian kasus model kejadian gagal mesin | membaca data ~ menganalisis ~ menyimpulkan ~ menyusun laporan
BARU: BAB=kajian kasus model kejadian gagal mesin | membaca data kegagalan mesin ~ menganalisis model kegagalan ~ menyimpulkan laju kegagalan ~ menyusun laporan
```

#### A.6 — T-14: `naskah_statistika_02.txt` (Buku 08), 8 baris

```
baris 84
LAMA: BAB=sebaran normal dan baku | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran normal dan baku | bentuk lonceng dan parameternya ~ contoh data ukur normal ~ memeriksa luas daerah normal ~ menyimpulkan bentuk sebaran normal ~ mencatat nilai tabel z

baris 77
LAMA: BAB=menghitung peluang normal | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=menghitung peluang normal | membakukan nilai ke z ~ contoh hitung peluang normal ~ memeriksa luas di bawah z ~ menyimpulkan peluang normal

baris 78
LAMA: BAB=sebaran eksponensial untuk waktu tunggu | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran eksponensial untuk waktu tunggu | laju dan rata-rata waktu tunggu ~ contoh waktu tunggu layanan ~ memeriksa sifat tanpa ingatan ~ menyimpulkan waktu tunggu

baris 79
LAMA: BAB=sebaran gamma untuk jumlah waktu | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran gamma untuk jumlah waktu | bentuk dan parameter gamma ~ contoh jumlah waktu beberapa kejadian ~ memeriksa puncak gamma ~ menyimpulkan bentuk gamma

baris 80
LAMA: BAB=sebaran beta untuk proporsi | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran beta untuk proporsi | bentuk beta pada selang nol satu ~ contoh proporsi terbatas ~ memeriksa kelenturan bentuk beta ~ menyimpulkan bentuk beta

baris 81
LAMA: BAB=sebaran seragam sebagai pembanding | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=sebaran seragam sebagai pembanding | bentuk datar seragam ~ contoh pembanding seragam ~ memeriksa luas persegi ~ menyimpulkan batas seragam

baris 82
LAMA: BAB=memeriksa kesesuaian sebaran pada data | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=memeriksa kesesuaian sebaran pada data | langkah memeriksa kesesuaian ~ contoh plot kesesuaian ~ memeriksa simpangan kesesuaian ~ menyimpulkan kesesuaian

baris 83
LAMA: BAB=transformasi menuju bentuk normal | contoh kasus ~ memeriksa hasil ~ menyimpulkan ~ mencatat hasil
BARU: BAB=transformasi menuju bentuk normal | transformasi akar dan logaritma ~ contoh data dimiringkan ~ memeriksa kemiringan setelah transformasi ~ menyimpulkan transformasi terpilih
```

### B. Keluaran `/tmp/probe/probe.py` — 40 pasangan teratas (dari 4.851)

```
TOTAL pasangan diuji: 4851
0.193 lintas-cabang  Statistika/Blueprint Buku 32.md [07. Data Kategorik, No]  vs  Probabilitas/Blueprint Buku 05.md [01. Fondasi dan Penghi]
0.191 lintas-cabang  Statistika/Blueprint Buku 07.md [02. Distribusi dan Seb]  vs  Probabilitas/Blueprint Buku 10.md [02. Variabel Acak Disk]
0.187 lintas-cabang  Statistika/Blueprint Buku 06.md [02. Distribusi dan Seb]  vs  Probabilitas/Blueprint Buku 20.md [04. Ketidaksetaraan, T]
0.175 lintas-rumpun  Statistika/Blueprint Buku 21.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 29.md [07. Data Kategorik, No]
0.166 lintas-rumpun  Probabilitas/Blueprint Buku 08.md [02. Variabel Acak Disk]  vs  Probabilitas/Blueprint Buku 13.md [03. Variabel Acak Kont]
0.149 dalam-rumpun   Statistika/Blueprint Buku 19.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 20.md [05. Regresi dan Korela]
0.149 dalam-rumpun   Probabilitas/Blueprint Buku 20.md [04. Ketidaksetaraan, T]  vs  Probabilitas/Blueprint Buku 21.md [04. Ketidaksetaraan, T]
0.148 lintas-rumpun  Probabilitas/Blueprint Buku 09.md [02. Variabel Acak Disk]  vs  Probabilitas/Blueprint Buku 29.md [06. Proses Kontinu dan]
0.146 lintas-rumpun  Probabilitas/Blueprint Buku 04.md [01. Fondasi dan Penghi]  vs  Probabilitas/Blueprint Buku 09.md [02. Variabel Acak Disk]
0.145 dalam-rumpun   Statistika/Blueprint Buku 20.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 23.md [05. Regresi dan Korela]
0.145 lintas-rumpun  Statistika/Blueprint Buku 16.md [04. Uji Hipotesis]  vs  Statistika/Blueprint Buku 30.md [07. Data Kategorik, No]
0.144 dalam-rumpun   Probabilitas/Blueprint Buku 12.md [03. Variabel Acak Kont]  vs  Probabilitas/Blueprint Buku 14.md [03. Variabel Acak Kont]
0.144 lintas-rumpun  Statistika/Blueprint Buku 22.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 27.md [06. Perancangan Eksper]
0.143 dalam-rumpun   Probabilitas/Blueprint Buku 12.md [03. Variabel Acak Kont]  vs  Probabilitas/Blueprint Buku 13.md [03. Variabel Acak Kont]
0.143 lintas-rumpun  Matematika Keuangan/Blueprint Buku 16.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 27.md [06. Pengantar Instrume]
0.142 dalam-rumpun   Probabilitas/Blueprint Buku 30.md [06. Proses Kontinu dan]  vs  Probabilitas/Blueprint Buku 31.md [06. Proses Kontinu dan]
0.141 lintas-cabang  Statistika/Blueprint Buku 06.md [02. Distribusi dan Seb]  vs  Probabilitas/Blueprint Buku 21.md [04. Ketidaksetaraan, T]
0.140 dalam-rumpun   Statistika/Blueprint Buku 19.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 23.md [05. Regresi dan Korela]
0.139 lintas-rumpun  Probabilitas/Blueprint Buku 16.md [03. Variabel Acak Kont]  vs  Probabilitas/Blueprint Buku 21.md [04. Ketidaksetaraan, T]
0.139 lintas-rumpun  Matematika Keuangan/Blueprint Buku 17.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 19.md [05. Arus Kas Umum, Por]
0.139 dalam-rumpun   Probabilitas/Blueprint Buku 10.md [02. Variabel Acak Disk]  vs  Probabilitas/Blueprint Buku 11.md [02. Variabel Acak Disk]
0.138 lintas-rumpun  Statistika/Blueprint Buku 21.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 27.md [06. Perancangan Eksper]
0.137 lintas-rumpun  Probabilitas/Blueprint Buku 12.md [03. Variabel Acak Kont]  vs  Probabilitas/Blueprint Buku 32.md [06. Proses Kontinu dan]
0.134 dalam-rumpun   Statistika/Blueprint Buku 21.md [05. Regresi dan Korela]  vs  Statistika/Blueprint Buku 22.md [05. Regresi dan Korela]
0.134 dalam-rumpun   Statistika/Blueprint Buku 25.md [06. Perancangan Eksper]  vs  Statistika/Blueprint Buku 27.md [06. Perancangan Eksper]
0.134 lintas-rumpun  Matematika Keuangan/Blueprint Buku 08.md [02. Anuitas dan Arus K]  vs  Matematika Keuangan/Blueprint Buku 17.md [04. Instrumen Pendapat]
0.133 dalam-rumpun   Matematika Keuangan/Blueprint Buku 27.md [06. Pengantar Instrume]  vs  Matematika Keuangan/Blueprint Buku 30.md [06. Pengantar Instrume]
0.132 dalam-rumpun   Probabilitas/Blueprint Buku 25.md [05. Proses Stokastik D]  vs  Probabilitas/Blueprint Buku 27.md [05. Proses Stokastik D]
0.131 lintas-cabang  Statistika/Blueprint Buku 10.md [03. Pendugaan Paramete]  vs  Probabilitas/Blueprint Buku 16.md [03. Variabel Acak Kont]
0.131 lintas-cabang  Statistika/Blueprint Buku 07.md [02. Distribusi dan Seb]  vs  Probabilitas/Blueprint Buku 11.md [02. Variabel Acak Disk]
0.131 lintas-rumpun  Matematika Keuangan/Blueprint Buku 17.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 23.md [05. Arus Kas Umum, Por]
0.130 lintas-rumpun  Probabilitas/Blueprint Buku 24.md [05. Proses Stokastik D]  vs  Probabilitas/Blueprint Buku 31.md [06. Proses Kontinu dan]
0.130 dalam-rumpun   Probabilitas/Blueprint Buku 23.md [05. Proses Stokastik D]  vs  Probabilitas/Blueprint Buku 24.md [05. Proses Stokastik D]
0.130 dalam-rumpun   Matematika Keuangan/Blueprint Buku 16.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 17.md [04. Instrumen Pendapat]
0.130 lintas-rumpun  Statistika/Blueprint Buku 27.md [06. Perancangan Eksper]  vs  Statistika/Blueprint Buku 31.md [07. Data Kategorik, No]
0.129 lintas-rumpun  Matematika Keuangan/Blueprint Buku 14.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 27.md [06. Pengantar Instrume]
0.129 lintas-rumpun  Statistika/Blueprint Buku 25.md [06. Perancangan Eksper]  vs  Statistika/Blueprint Buku 28.md [07. Data Kategorik, No]
0.129 lintas-rumpun  Probabilitas/Blueprint Buku 16.md [03. Variabel Acak Kont]  vs  Probabilitas/Blueprint Buku 31.md [06. Proses Kontinu dan]
0.129 lintas-rumpun  Matematika Keuangan/Blueprint Buku 17.md [04. Instrumen Pendapat]  vs  Matematika Keuangan/Blueprint Buku 19.md [05. Arus Kas Umum, Por]
0.129 dalam-rumpun   Matematika Keuangan/Blueprint Buku 19.md [05. Arus Kas Umum, Por]  vs  Matematika Keuangan/Blueprint Buku 23.md [05. Arus Kas Umum, Por]
```

**Ringkasan wajib:** semua pasangan lintas-rumpun > 0,15 = **2** (0,175 Stat 21×29; 0,166 Prob 08×13). Semua pasangan lintas-cabang > 0,15 = **3** (0,193; 0,191; 0,187). Total **5**, semuanya dilaporkan (T-01–T-04, T-08). Ambang tidak diusulkan berubah.

### C. Dekomposisi sumber kemiripan (menentukan di mana harus diperbaiki)

| Pasangan | Penuh | Judul bab | Nama subbab | Catatan | Batas Cakupan |
|---|---|---|---|---|---|
| Stat 32 vs Prob 05 | 0,193 | 0,000 | 0,263 | 0,262 | 0,000 |
| Stat 07 vs Prob 10 | 0,191 | 0,007 | 0,206 | 0,278 | 0,000 |
| Stat 06 vs Prob 20 | 0,187 | 0,000 | 0,161 | 0,314 | 0,000 |
| Stat 21 vs Stat 29 | 0,175 | 0,000 | 0,197 | 0,292 | 0,000 |
| Prob 08 vs Prob 13 | 0,166 | 0,009 | 0,123 | 0,207 | 0,000 |

**Bacaan:** judul bab — bagian yang menyatakan **isi** buku — hampir tidak mirip (≤ 0,009). Yang mirip adalah **kulit**: nama subbab dan Catatan. Inilah alasan T-05 harus dikerjakan bersamaan dengan T-01–T-04; memperbaiki empat pasangan saja menutup gerbang, tetapi kulit yang sama akan kembali menghasilkan pasangan baru begitu dua buku baru bertetangga.

### D. Hitungan stok per buku (99 baris)

Kolom: `stok/total · bab dengan >=3 stok/18 · bab dibuka "Contoh kasus" · baris Catatan kembar`.

```
STATISTIKA
  Buku 01  stok 56/96  bab>=3stok 13/18  buka-stok  9/18  catatan-kembar  7
  Buku 02  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  9
  Buku 03  stok 59/96  bab>=3stok 13/18  buka-stok 12/18  catatan-kembar  9
  Buku 04  stok 60/96  bab>=3stok 13/18  buka-stok 10/18  catatan-kembar  8
  Buku 05  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 06  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  8
  Buku 07  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  9
  Buku 08  stok 10/96  bab>=3stok  0/18  buka-stok  2/18  catatan-kembar  9
  Buku 09  stok 57/96  bab>=3stok 14/18  buka-stok  7/18  catatan-kembar  5
  Buku 10  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  8
  Buku 11  stok 59/96  bab>=3stok 14/18  buka-stok  8/18  catatan-kembar  3
  Buku 12  stok 60/96  bab>=3stok 13/18  buka-stok 11/18  catatan-kembar  8
  Buku 13  stok 62/96  bab>=3stok 13/18  buka-stok 14/18  catatan-kembar 10
  Buku 14  stok 59/96  bab>=3stok 12/18  buka-stok 11/18  catatan-kembar  7
  Buku 15  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar 11
  Buku 16  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  9
  Buku 17  stok 10/96  bab>=3stok  0/18  buka-stok  2/18  catatan-kembar  9
  Buku 18  stok 61/96  bab>=3stok 13/18  buka-stok 11/18  catatan-kembar  9
  Buku 19  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 20  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 12
  Buku 21  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 22  stok 62/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  8
  Buku 23  stok 64/96  bab>=3stok 15/18  buka-stok 14/18  catatan-kembar 11
  Buku 24  stok 63/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 25  stok 60/96  bab>=3stok 13/18  buka-stok 12/18  catatan-kembar 11
  Buku 26  stok 12/96  bab>=3stok  1/18  buka-stok  2/18  catatan-kembar 14
  Buku 27  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 28  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 29  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 30  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  8
  Buku 31  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 32  stok 63/96  bab>=3stok 15/18  buka-stok 13/18  catatan-kembar  9
  Buku 33  stok 61/96  bab>=3stok 13/18  buka-stok 11/18  catatan-kembar  9
  Buku 34  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 35  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 36  stok 62/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar 10
PROBABILITAS
  Buku 01  stok 42/96  bab>=3stok  6/18  buka-stok  3/18  catatan-kembar  0
  Buku 02  stok 48/96  bab>=3stok 10/18  buka-stok  3/18  catatan-kembar  0
  Buku 03  stok 54/96  bab>=3stok 10/18  buka-stok  7/18  catatan-kembar  4
  Buku 04  stok 51/96  bab>=3stok 10/18  buka-stok  5/18  catatan-kembar  0
  Buku 05  stok 59/96  bab>=3stok 12/18  buka-stok 10/18  catatan-kembar  7
  Buku 06  stok 57/96  bab>=3stok 15/18  buka-stok  5/18  catatan-kembar  2
  Buku 07  stok 54/96  bab>=3stok 11/18  buka-stok  7/18  catatan-kembar  5
  Buku 08  stok 56/96  bab>=3stok 13/18  buka-stok  7/18  catatan-kembar  4
  Buku 09  stok 61/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  8
  Buku 10  stok 58/96  bab>=3stok 14/18  buka-stok  9/18  catatan-kembar  5
  Buku 11  stok 59/96  bab>=3stok 14/18  buka-stok 10/18  catatan-kembar  7
  Buku 12  stok 60/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar 10
  Buku 13  stok 58/96  bab>=3stok 14/18  buka-stok  8/18  catatan-kembar  5
  Buku 14  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 15  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 16  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar  9
  Buku 17  stok 57/96  bab>=3stok 13/18  buka-stok 10/18  catatan-kembar  6
  Buku 18  stok 62/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  8
  Buku 19  stok 61/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  7
  Buku 20  stok 60/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  7
  Buku 21  stok 60/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  6
  Buku 22  stok 60/96  bab>=3stok 13/18  buka-stok 11/18  catatan-kembar  8
  Buku 23  stok 58/96  bab>=3stok 14/18  buka-stok  7/18  catatan-kembar  5
  Buku 24  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 25  stok 63/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 11
  Buku 26  stok 63/96  bab>=3stok 15/18  buka-stok 13/18  catatan-kembar 11
  Buku 27  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 12
  Buku 28  stok 62/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 29  stok 61/96  bab>=3stok 13/18  buka-stok 12/18  catatan-kembar 10
  Buku 30  stok 61/96  bab>=3stok 14/18  buka-stok 12/18  catatan-kembar  9
  Buku 31  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 32  stok 62/96  bab>=3stok 14/18  buka-stok 13/18  catatan-kembar 10
  Buku 33  stok 60/96  bab>=3stok 14/18  buka-stok 11/18  catatan-kembar  8
MATEMATIKA KEUANGAN
  Buku 01  stok 32/96  bab>=3stok  4/18  buka-stok  0/18  catatan-kembar  2
  Buku 02  stok 45/96  bab>=3stok  9/18  buka-stok  1/18  catatan-kembar  0
  Buku 03  stok 45/96  bab>=3stok  9/18  buka-stok  1/18  catatan-kembar  0
  Buku 04  stok 45/96  bab>=3stok  9/18  buka-stok  3/18  catatan-kembar  0
  Buku 05  stok 42/96  bab>=3stok  7/18  buka-stok  1/18  catatan-kembar  0
  Buku 06  stok 49/96  bab>=3stok 12/18  buka-stok  4/18  catatan-kembar  0
  Buku 07  stok 50/96  bab>=3stok 11/18  buka-stok  7/18  catatan-kembar  4
  Buku 08  stok 52/96  bab>=3stok 11/18  buka-stok  8/18  catatan-kembar  6
  Buku 09  stok 49/96  bab>=3stok 11/18  buka-stok  5/18  catatan-kembar  3
  Buku 10  stok 43/96  bab>=3stok  9/18  buka-stok  4/18  catatan-kembar  2
  Buku 11  stok 53/96  bab>=3stok 12/18  buka-stok  8/18  catatan-kembar  6
  Buku 12  stok 54/96  bab>=3stok 11/18  buka-stok  8/18  catatan-kembar  6
  Buku 13  stok 49/96  bab>=3stok 12/18  buka-stok  4/18  catatan-kembar  2
  Buku 14  stok 51/96  bab>=3stok 13/18  buka-stok  6/18  catatan-kembar  4
  Buku 15  stok 54/96  bab>=3stok 13/18  buka-stok  7/18  catatan-kembar  4
  Buku 16  stok 55/96  bab>=3stok 13/18  buka-stok  8/18  catatan-kembar  5
  Buku 17  stok 55/96  bab>=3stok 13/18  buka-stok  9/18  catatan-kembar  5
  Buku 18  stok 57/96  bab>=3stok 13/18  buka-stok 10/18  catatan-kembar  7
  Buku 19  stok 55/96  bab>=3stok 14/18  buka-stok  9/18  catatan-kembar  5
  Buku 20  stok  9/96  bab>=3stok  0/18  buka-stok  1/18  catatan-kembar  4
  Buku 21  stok 54/96  bab>=3stok 13/18  buka-stok  8/18  catatan-kembar  5
  Buku 22  stok 10/96  bab>=3stok  0/18  buka-stok  2/18  catatan-kembar  3
  Buku 23  stok 52/96  bab>=3stok 12/18  buka-stok  6/18  catatan-kembar  3
  Buku 24  stok 53/96  bab>=3stok 14/18  buka-stok  5/18  catatan-kembar  2
  Buku 25  stok 49/96  bab>=3stok 12/18  buka-stok  5/18  catatan-kembar  2
  Buku 26  stok 49/96  bab>=3stok 10/18  buka-stok  4/18  catatan-kembar  2
  Buku 27  stok 54/96  bab>=3stok 13/18  buka-stok  8/18  catatan-kembar  6
  Buku 28  stok 52/96  bab>=3stok 13/18  buka-stok  6/18  catatan-kembar  4
  Buku 29  stok 53/96  bab>=3stok 13/18  buka-stok  6/18  catatan-kembar  3
  Buku 30  stok 52/96  bab>=3stok 12/18  buka-stok  6/18  catatan-kembar  2
```

Catatan: tiga buku berstok rendah (Stat 08 = 10/96, Stat 17 = 10/96, Stat 26 = 12/96, MatKeu 20 = 9/96, MatKeu 22 = 10/96) **bukan** kabar baik — artinya nama subbabnya ber-topik, tetapi korbannya A4: kelima buku itu justru punya Catatan kembar terbanyak (9, 9, 14, 4, 3). Ekor stok dan kekhasan subbab adalah dua sisi yang harus diseimbangkan, bukan satu target tunggal.

### E. Berkas kerja (semua di `/tmp`, **tidak** masuk repo)

| Path | Isi |
|---|---|
| `/tmp/audit.json` | keluaran gerbang resmi (mode biasa), 3.663 berkas |
| `/tmp/gerbang.json`, `/tmp/gerbang.md` | keluaran mode `--gerbang` (DITOLAK, 53.601 ERROR) |
| `/tmp/probe/probe.py` | probe 3 sumbu, 4.851 pasangan |
| `/tmp/probe/per_cabang.py` | maks kemiripan per cabang & per pasangan cabang |
| `/tmp/probe/tema.py` | peta tema lintas buku |
| `/tmp/probe/hitung.py` | hitungan stok, bab gagal identitas, Catatan kembar |
| `/tmp/probe/a5.py` | validasi 126 rujukan `Buku N` |
| `/tmp/probe/sim.py` | simulasi `bangun_kerangka_blueprint.py` — **byte-identik 99/99 buku** |
| `/tmp/probe/engine.py` | simulasi `rakit_tulang.py` (naskah → subbab) — byte-identik |
| `/tmp/probe/edits.json` | 57 suntingan `BAB=` yang diuji |
| `/tmp/probe/uji_edit.py`, `/tmp/probe/dampak.py` | verifikasi: 5 → 0 pasangan > 0,15; stok 57,0% → 55,1% |
| `/tmp/uji2/` | 6 blueprint sintetis pembuktian `REPO-03` |

**Kesetiaan mesin:** `sim.py` dan `engine.py` mereproduksi berkas .md **persis** dari `naskah_*.txt` untuk 99/99 buku (`teks.strip() == asli.strip()` → True). Karena itu angka "sesudah perbaikan" di §3 dan §4 adalah hasil bangun ulang yang sebenarnya, bukan estimasi.

***

**Batas laporan ini.** Saya tidak mengedit satu berkas pun selain laporan ini, tidak menjalankan `rakit_tulang.py` atau `bangun_kerangka_blueprint.py` terhadap berkas repo, tidak mengubah `audit_rules.json`, tidak memakai `--lenient-empty`, dan tidak mengusulkan menaikkan ambang 0,15. `git status --porcelain` hanya memuat satu baris: `?? LAPORAN_AUDIT_TULANG_GELOMBANG_1.md`.
