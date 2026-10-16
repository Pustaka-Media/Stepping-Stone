# LEDGER RUJUKAN LINTAS BUKU — KLUSTER 1 (CALCULUS)

Dibangun mesin oleh `bangun_ledger_rujukan.py` (amar A-13 laporan audit enam lensa
ronde 12, kaidah K-2 dan K-5). Berkas ini TIDAK ditulis tangan: jalankan ulang
`python3 bangun_ledger_rujukan.py` dari `WORKSPACE_EXECUTOR/` untuk membangkitkannya.

- Berkas ini byte-reproducible: commit git TIDAK dicetak di sini supaya `git diff
  --exit-code` sesudah membangun ulang selalu bersih (amar A-15). Provenance-nya adalah
  sha256 ketiga spec di atas; cabang dan HEAD dicatat `MANIFES_ARTEFAK.md`.
- Korpus: `calc_b1.json` (sha256 `eaeec541278c22e9...`), `calc_b2.json` (`fc8cfd6f8f7eb9c8...`), `calc_b3.json` (`7ae0425dd51389cd...`).
- Regex: `Buku (\d+) Bab (\d+)(?: sampai Bab (\d+))?(?:, Subbab ([A-Z]))?` untuk rujukan
  bernomor bab; `Buku (\d+)(?!\s+Bab)(?!\d)` untuk rujukan telanjang;
  `berkas ([A-Za-z]+) Buku (\d+)` untuk rujukan katalog warisan.
- Tempat yang dipindai: 10 label META, `fokus`/`capaian`/`batas` bab, `catatan` bab dan
  subbab, serta 10 label Brief setiap subbab.

## 1. Ringkasan terukur

- Kejadian rujukan seluruhnya: **749** (bernomor bab 668, telanjang 70, katalog warisan 11).
- Per buku asal: B1 177, B2 220, B3 197, B4 155.
- Per status: **DI LUAR PENETAPAN** 25, **TAK TERVERIFIKASI** 77, **TANPA NOMOR BAB** 70, **TERVERIFIKASI** 577.
- Rujukan bernomor bab ke sasaran tanpa penetapan: **66** (8.8% dari seluruh kejadian).

Selisih dengan laporan audit ronde 12 T3-4 (dilaporkan, tidak disamakan diam-diam):
Auditor mengukur 423 rujukan `Buku NN Bab M` pada `calc_b1.json` + `calc_b3.json`
(B01 215, B03 208) dan 252 di antaranya ke sasaran tak terverifikasi. Pengukuran
ledger ini atas korpus dan regex yang dicetak di atas: B01 177 kejadian,
B03 197 kejadian, sehingga B01+B03 = 374.
Empat varian regex dan tiga varian korpus (spec saja, spec+target render, spec+indeks+berkas
brief) sudah dicoba dan tidak satu pun menghasilkan 215/208; catatan `catatan` bab dan
subbab memuat 0 rujukan. Korpus ledger ini adalah spec produksi, karena itulah yang
mengikat `run`. Rekonsiliasi diserahkan ke Auditor.

## 2. Registri penetapan (mengikat dua arah)

| Buku | Judul / keadaan | Nomor bab yang ditetapkan | Sumber penetapan |
| --- | --- | --- | --- |
| Buku 01 | Prasyarat Kalkulus: Fungsi, Aljabar, dan Geometri Analitik | 1-24 (struktur ada di repo) | calc_b1.json (struktur terbangun, 24 bab) |
| Buku 02 | Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi | 1-22 (struktur ada di repo) | INDEKS_B02_RANCANGAN_EKSEKUTOR.md blok 231 baris sha256 2590c6e2... (disahkan Auditor bersyarat, T6-3) + calc_b2.json |
| Buku 03 | Limit dan Kekontinuan | 1-17 (struktur ada di repo) | INDEKS_B03_PENETAPAN_ULANG_2.md blok 181 baris sha256 3dcef047... + calc_b3.json |
| Buku 04 | Turunan dan Aturan Diferensiasi | 1-17 (struktur ada di repo) | INDEKS_B04_RANCANGAN_EKSEKUTOR.md blok 181 baris sha256 0758f962... (disahkan Auditor bersyarat mengikuti preseden T6-3) + calc_b4.json |
| Buku 06 | TIDAK TERDAFTAR (perkara P-5) | 6-8 saja | penetapan Auditor: INDEKS_B03_PENETAPAN_ULANG_2.md baris 43 dan calc_b1.json META Batas cakupan (asimtot dan penggambaran kurva) |
| Buku 35 | TIDAK TERDAFTAR (tidak ada registri judul 36 buku, perkara P-5) | 1-3 saja | penetapan Auditor: INDEKS_B03_PENETAPAN_ULANG_2.md baris 43 (aksioma lapangan, konstruksi bilangan real, sifat kelengkapan) |
| Buku 05 | TIDAK TERDAFTAR (perkara P-5) | tidak ada | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) |
| Buku 07 | TIDAK TERDAFTAR (perkara P-5) | tidak ada | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak) |

Seluruh buku lain yang disebut di spec (lihat tabel per sasaran di bawah) TIDAK punya
registri judul maupun penetapan nomor bab di repo, karena `Calculus.md` dihapus pada
commit `686ed59` tanpa pengganti (perkara P-5). Rujukan bernomor bab ke sana berstatus
`TAK TERVERIFIKASI`: bukan berarti salah, tetapi tidak ada yang dapat memutuskannya dari
repo. Nomor bab untuk buku-buku itu TIDAK BOLEH dikarang (indeks B03 bagian 6 angka 3).

## 3. Rujukan per sasaran

| Sasaran | Kejadian | TERVERIFIKASI | DI LUAR PENETAPAN | TAK TERVERIFIKASI | TANPA NOMOR BAB |
| --- | --- | --- | --- | --- | --- |
| Buku 01 | 333 | 328 | 0 | 0 | 5 |
| Buku 02 | 53 | 47 | 0 | 0 | 6 |
| Buku 03 | 95 | 86 | 0 | 0 | 9 |
| Buku 04 | 82 | 70 | 0 | 2 | 10 |
| Buku 05 | 16 | 0 | 0 | 12 | 4 |
| Buku 06 | 48 | 21 | 21 | 0 | 6 |
| Buku 07 | 24 | 0 | 0 | 17 | 7 |
| Buku 08 | 4 | 0 | 0 | 1 | 3 |
| Buku 09 | 4 | 0 | 0 | 3 | 1 |
| Buku 10 | 2 | 0 | 0 | 1 | 1 |
| Buku 11 | 10 | 0 | 0 | 10 | 0 |
| Buku 13 | 8 | 0 | 0 | 6 | 2 |
| Buku 15 | 5 | 0 | 0 | 2 | 3 |
| Buku 18 | 1 | 0 | 0 | 1 | 0 |
| Buku 19 | 2 | 0 | 0 | 1 | 1 |
| Buku 20 | 7 | 0 | 0 | 7 | 0 |
| Buku 26 | 11 | 0 | 0 | 7 | 4 |
| Buku 27 | 2 | 0 | 0 | 0 | 2 |
| Buku 28 | 1 | 0 | 0 | 0 | 1 |
| Buku 29 | 3 | 0 | 0 | 0 | 3 |
| Buku 30 | 1 | 0 | 0 | 1 | 0 |
| Buku 31 | 2 | 0 | 0 | 2 | 0 |
| Buku 35 | 31 | 25 | 4 | 0 | 2 |
| Buku 36 | 4 | 0 | 0 | 4 | 0 |

## 4. Gerbang amar A-13

- Rujukan bernomor bab ke buku tanpa indeks: **66**, dan seluruhnya
  TERDAFTAR di bagian 6 ledger ini. Yang tidak terdaftar: **0**.
- Rujukan `DI LUAR PENETAPAN` (sasaran punya penetapan tetapi nomor babnya di luar itu):
  **25**, dicetak tersendiri di bagian 5 karena inilah yang paling mungkin
  salah alamat dan dapat diputuskan dari repo.
- Dua rujukan telanjang yang diminta amar A-13 didaftarkan di bagian 7.
- Kaidah K-2 ditegakkan sebagai DAFTAR CETAKAN (bagian 6, kolom `padan bentuk` dan
  `judul sasaran`), bukan sebagai ambang tumpang-tindih leksikal: penilaian benar atau
  salah alamat tetap milik manusia per butir, dan ledger ini tidak menyatakan satu pun
  rujukan `salah` hanya karena kata kuncinya tidak cocok.

## 5. Rujukan DI LUAR PENETAPAN (prioritas diputuskan)

| Perujuk | Lokasi | Rujukan | Penetapan yang ada | Padan bentuk (K-2) |
| --- | --- | --- | --- | --- |
| B1 | 2E [Keterkaitan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | ar dan nilai uji yang sama dipakai ulang pada tabel tanda di |
| B1 | 3A [Keterkaitan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | ang sama menjadi dasar penentuan interval kenaikan fungsi di |
| B1 | 3B [Keterkaitan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 |  sedangkan analisis tanda untuk interval kenaikan dibahas di |
| B1 | 3C [Keterkaitan] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | saian pertidaksamaan kuadrat dalam konteks grafik dibahas di |
| B1 | 5C [Keterkaitan] | `Buku 06 Bab 2` | Buku 06 bab 6-8 | dan akar polinomial sebagai pembuat nol grafik dianalisis di |
| B1 | 5D [Keterkaitan] | `Buku 06 Bab 5` | Buku 06 bab 6-8 | yaknya akar real menentukan bentuk grafik yang dianalisis di |
| B1 | 5E [Keterkaitan] | `Buku 35 Bab 5` | Buku 35 bab 1-3 | n keberadaan akar real dibahas lewat analisis kelengkapan di |
| B1 | 9E [Keterkaitan] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | la, pemeriksaan bentuk kurva dari persamaannya dikerjakan di |
| B1 | 11D [Keterkaitan] | `Buku 06 Bab 5` | Buku 06 bab 6-8 |  range lewat grafik serta perilaku ujung kurva dikerjakan di |
| B1 | Bab 20 [batas] | `Buku 06 Bab 3 sampai Bab 5` | Buku 06 bab 6-8 | Tanpa uji turunan pertama dan kedua yang milik |
| B1 | 20A [Keterkaitan] | `Buku 06 Bab 5` | Buku 06 bab 6-8 | ilkan titik potong, sedangkan sketsa lengkapnya diperiksa di |
| B1 | 20B [Asumsi dan batas] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | ial perilaku di titik nol memerlukan pemeriksaan terpisah di |
| B1 | 20B [Keterkaitan] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | edataran kurva di sekitar akar dikonfirmasi lewat turunan di |
| B1 | 20D [Asumsi dan batas] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | cak dan lembah kurva memerlukan alat turunan yang dibahas di |
| B1 | 20D [Keterkaitan] | `Buku 06 Bab 4` | Buku 06 bab 6-8 | tik puncak serta lembah yang melengkapi sketsa dikerjakan di |
| B2 | META [Batas cakupan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | monotonan, kecekungan, dan asimtot sebagai objek analisis di |
| B2 | Bab 19 [batas] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | tonan, kecekungan, dan asimtot sebagai alat sketsa tuntas di |
| B2 | 19A [Asumsi dan batas] | `Buku 06 Bab 3` | Buku 06 bab 6-8 |  sebagai alat sketsa tidak dibahas di sini karena tuntas di: |
| B3 | 10D [Keterkaitan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 |  selalu naik sehingga tiap loncatannya positif dijelaskan di |
| B3 | 14A [Keterkaitan] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | fsiran arah perubahan nilai dari sebuah grafik dikerjakan di |
| B3 | 15B [Asumsi dan batas] | `Buku 35 Bab 4` | Buku 35 bab 1-3 | aturan yang mengerut tidak dibahas di sini karena tuntas di: |
| B3 | 15B [Keterkaitan] | `Buku 35 Bab 4` | Buku 35 bab 1-3 | n titik tetap bagi sebuah aturan yang mengerut dibuktikan di |
| B3 | 15E [Asumsi dan batas] | `Buku 35 Bab 4` | Buku 35 bab 1-3 | aturan yang mengerut tidak dibahas di sini karena tuntas di: |
| B4 | 13C [Asumsi dan batas] | `Buku 06 Bab 3` | Buku 06 bab 6-8 | cekungan secara umum tidak dibahas di sini karena tuntas di: |
| B4 | 17D [Asumsi dan batas] | `Buku 06 Bab 3` | Buku 06 bab 6-8 |  lengkap dari grafik tidak dibahas di sini karena tuntas di: |

## 6. Ledger lengkap (satu baris per kejadian rujukan)

| # | Perujuk | Lokasi | Rujukan | Bab | Status | Judul / keadaan sasaran | Padan bentuk sebelum rujukan |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | B1 | 10A [Asumsi dan batas] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | reduksi lewat rotasi sumbu diperlukan dan dirujuk ke berkas Geometri |
| 2 | B1 | 10A [Asumsi dan batas] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | suku xy muncul, reduksi lewat rotasi sumbu diperlukan dan dirujuk ke |
| 3 | B1 | 10A [Keterkaitan] | `Buku 18 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | s, dan kurva tingkat berbentuk elips pada fungsi dua peubah muncul di |
| 4 | B1 | 10B [Keterkaitan] | `Buku 20 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | la yang berbeda tanda dikerjakan pada subbab C serta dipakai ulang di |
| 5 | B1 | 10C [Keterkaitan] | `Buku 06 Bab 7` | 7 | TERVERIFIKASI | (tidak ada strukturnya di repo) | dan cabang kurva yang mendekati garis bantu dianalisis perilakunya di |
| 6 | B1 | 10D [Asumsi dan batas] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | secara formal melalui limit dan perilaku ujung kurva menjadi wewenang |
| 7 | B1 | 10D [Keterkaitan] | `Buku 06 Bab 7` | 7 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ekatan nilai fungsi terhadap sebuah garis ditetapkan secara formal di |
| 8 | B1 | 10E [Keterkaitan] | `Buku 20 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | dan bentuk standar kurva kuadrat dipakai lagi pada koordinat kutub di |
| 9 | B1 | 11A [Keterkaitan] | `Buku 03 Bab 1` | 1 | TERVERIFIKASI | Pengertian limit sebagai pendekatan terukur | rkas Aljabar Buku 04, dan fungsi sebagai objek limit diperkenalkan di |
| 10 | B1 | 11A [Keterkaitan] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | gertian pemetaan sebagai struktur aljabar diperluas di berkas Aljabar |
| 11 | B1 | 11A [Keterkaitan] | `berkas Aljabar Buku 04` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Aljabar' tidak ada di repo | yang gagal, pengertian pemetaan sebagai struktur aljabar diperluas di |
| 12 | B1 | 11B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | gi beda hingga, dan notasi yang sama dipakai pada definisi turunan di |
| 13 | B1 | 11C [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | tma ditetapkan pada Bab 17 buku ini serta dipakai pada kekontinuan di |
| 14 | B1 | 11D [Keterkaitan] | `Buku 06 Bab 5` | 5 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | penentuan range lewat grafik serta perilaku ujung kurva dikerjakan di |
| 15 | B1 | 11E [Keterkaitan] | `Buku 02 Bab 3` | 3 | TERVERIFIKASI | Membaca domain dan range langsung dari grafik | idak tercapai, dan pembacaan range langsung dari grafik dikerjakan di |
| 16 | B1 | 12A [Keterkaitan] | `Buku 02 Bab 2` | 2 | TERVERIFIKASI | Kalibrasi pembacaan grafik: skala sumbu dan satuan | bbab B di bab ini dan digunakan kembali pada kalibrasi baca grafik di |
| 17 | B1 | 12B [Keterkaitan] | `Buku 07 Bab 3` | 3 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | ngannya, dan garis singgung tegak yang tidak melanggar uji dibahas di |
| 18 | B1 | 12C [Keterkaitan] | `Buku 07 Bab 8` | 8 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | dan cabang utama invers trigonometri dipilih dengan logika serupa di |
| 19 | B1 | 12D [Keterkaitan] | `Buku 20 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ama lebih ringkas lewat persamaan parametrik serta koordinat kutub di |
| 20 | B1 | 12E [Keterkaitan] | `Buku 07 Bab 1` | 1 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | dapat dipisah secara aljabar ditangani lewat diferensiasi implisit di |
| 21 | B1 | 13A [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | tmetika fungsi yang sama dipakai saat menurunkan aturan hasil kali di |
| 22 | B1 | 13B [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | upa komposisi, dan aturan rantai sebagai turunan komposisi dibahas di |
| 23 | B1 | 13C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | an dekomposisi ini menjadi langkah pertama penerapan aturan rantai di |
| 24 | B1 | 13D [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | domain alami yang menjadi dasar syarat pertama serta dipakai ulang di |
| 25 | B1 | 13E [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | n, dan urutan operasi yang sama menentukan penerapan aturan rantai di |
| 26 | B1 | 14A [Keterkaitan] | `Buku 02 Bab 6` | 6 | TERVERIFIKASI | Simetri grafik dan pembacaan bentuk tangga | sebut, dan simetri grafik sebagai alat bantu melukis kurva dibahas di |
| 27 | B1 | 14B [Keterkaitan] | `Buku 36 Bab 6` | 6 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ilai 2π, dan fungsi periodik sebagai model gejala berulang dipakai di |
| 28 | B1 | 14C [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | rafik, dan transformasi pencerminan sebagai operasi grafik dibahas di |
| 29 | B1 | 14D [Keterkaitan] | `Buku 10 Bab 8` | 8 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | at periodik menyederhanakan perhitungan integral pada satu periode di |
| 30 | B1 | 14D [Keterkaitan] | `Buku 19` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ku 10 Bab 8, dan deret fungsi periodik dibahas di berkas Trigonometri |
| 31 | B1 | 14D [Keterkaitan] | `berkas Trigonometri Buku 19` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Trigonometri' tidak ada di repo | a satu periode di Buku 10 Bab 8, dan deret fungsi periodik dibahas di |
| 32 | B1 | 14E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | rafik, dan penelusuran efek transformasi secara sistematis dibahas di |
| 33 | B1 | 15A [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | memakai radian saat menurunkan turunan fungsi trigonometri dibahas di |
| 34 | B1 | 15B [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | si pada sudut negatif dipakai saat menurunkan turunan trigonometri di |
| 35 | B1 | 15C [Keterkaitan] | `Buku 13 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | anjang busur, dan panjang busur kurva umum dihitung lewat integral di |
| 36 | B1 | 15D [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | asi tanda per kuadran dipakai pada identitas di Bab 16 buku ini serta |
| 37 | B1 | 15E [Asumsi dan batas] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | tuan; penurunan rumus turunan trigonometri secara penuh dikerjakan di |
| 38 | B1 | 15E [Kedalaman] | `Buku 03 Bab 4` | 4 | TERVERIFIKASI | Teknik pembuktian limit dan penolakannya | dalam dua satuan, tanpa pembuktian limit formal yang menjadi wewenang |
| 39 | B1 | 15E [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | dan penurunan lengkap turunan trigonometri dalam radian dikerjakan di |
| 40 | B1 | 16A [Keterkaitan] | `Buku 11 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | urunkan pada subbab C dipakai mengintegralkan pangkat trigonometri di |
| 41 | B1 | 16B [Keterkaitan] | `Buku 11 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | li sinus dengan kosinus yang muncul di sini diintegralkan langsung di |
| 42 | B1 | 16C [Keterkaitan] | `Buku 11 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | nus serta kosinus yang sudah turun menjadi langsung terintegralkan di |
| 43 | B1 | 16D [Keterkaitan] | `Buku 11 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | tas hasil kali ke jumlah menjadi alat utama integrasi trigonometri di |
| 44 | B1 | 16E [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | argumen fungsi yang sama diperlukan saat menerapkan aturan rantai di |
| 45 | B1 | 17A [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | an inversnya dibahas pada subbab C sementara turunannya dikerjakan di |
| 46 | B1 | 17B [Asumsi dan batas] | `Buku 26 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | bukti formalnya menuntut kemonotonan dan keterbatasan yang dibahas di |
| 47 | B1 | 17B [Keterkaitan] | `Buku 26 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | n, dan kekonvergenan barisan yang menjamin keberadaan e dibuktikan di |
| 48 | B1 | 17C [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | aannya, dan domain fungsi logaritma dipakai menentukan kekontinuan di |
| 49 | B1 | 17D [Keterkaitan] | `Buku 09 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ritma, dan bentuk ln/x/ muncul kembali sebagai hasil integrasi 1/x di |
| 50 | B1 | 17E [Keterkaitan] | `Buku 09 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | resi akar, dan hasil integrasi 1/x yang benar dituliskan ln/x/ + C di |
| 51 | B1 | 18A [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | n perlakuan titik percabangan sebagai calon diskontinuitas dibahas di |
| 52 | B1 | 18B [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | n nilai kiri kanan ini menjadi bahan penyusun definisi kekontinuan di |
| 53 | B1 | 18C [Keterkaitan] | `Buku 36 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | tangga sebagai model besaran diskret dipakai pada pemodelan biaya di |
| 54 | B1 | 18D [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | kar, sedangkan grafik berbentuk V dan titik sudut tajamnya dibahas di |
| 55 | B1 | 18E [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | ihat akibatnya, dan loncatan nilai di titik batas diklasifikasikan di |
| 56 | B1 | 19B [Keterkaitan] | `Buku 07 Bab 9` | 9 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | kasi invers, dan turunan fungsi invers lewat aturan rantai dibahas di |
| 57 | B1 | 19C [Keterkaitan] | `Buku 07 Bab 8` | 8 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | n cabang utama invers trigonometri dipilih dengan logika yang sama di |
| 58 | B1 | 19D [Keterkaitan] | `Buku 07 Bab 8` | 8 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | mbanding, dan pemakaian invers trigonometri pada persamaan dibahas di |
| 59 | B1 | 19E [Keterkaitan] | `Buku 07 Bab 9` | 9 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | sial yang tidak memakai notasi pangkat, dan turunan invers dibahas di |
| 60 | B1 | 1A [Kedalaman] | `Buku 35` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | t, tanpa pembuktian formal ketidakrasionalan √2 yang menjadi wewenang |
| 61 | B1 | 1A [Keterkaitan] | `Buku 02 Bab 1` | 1 | TERVERIFIKASI | Fungsi sebagai kurva bidang: dari pemetaan ke grafik | ak dua titik, dan penafsiran pemetaan sebagai kurva bidang dibahas di |
| 62 | B1 | 1B [Keterkaitan] | `Buku 26 Bab 10` | 10 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | mbuat nol, sedangkan landasan barisan dan kelengkapan real dibahas di |
| 63 | B1 | 1C [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | amaan nilai mutlak, dan penulisan domain fungsi memakainya kembali di |
| 64 | B1 | 1D [Keterkaitan] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | tan ke turunan, dan definisi limit yang memperketat intuisi ini milik |
| 65 | B1 | 1E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | / sebagai fungsi sepotong, sedangkan sifat /x/ pada grafik dibahas di |
| 66 | B1 | 20A [Keterkaitan] | `Buku 06 Bab 5` | 5 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | k menghasilkan titik potong, sedangkan sketsa lengkapnya diperiksa di |
| 67 | B1 | 20B [Asumsi dan batas] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | n-polinomial perilaku di titik nol memerlukan pemeriksaan terpisah di |
| 68 | B1 | 20B [Keterkaitan] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | ut, dan kedataran kurva di sekitar akar dikonfirmasi lewat turunan di |
| 69 | B1 | 20C [Keterkaitan] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ku, dan penentuan nilai ujung secara formal lewat limit dikerjakan di |
| 70 | B1 | 20D [Asumsi dan batas] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | ntuan puncak dan lembah kurva memerlukan alat turunan yang dibahas di |
| 71 | B1 | 20D [Keterkaitan] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | entuan titik puncak serta lembah yang melengkapi sketsa dikerjakan di |
| 72 | B1 | 20E [Keterkaitan] | `Buku 03 Bab 8` | 8 | TERVERIFIKASI | Teorema nilai antara dan keberadaan akar | s, sedangkan jaminan satu akar real pada derajat ganjil dibuktikan di |
| 73 | B1 | 21A [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | n klasifikasi titik ini sebagai diskontinuitas terhapuskan dibahas di |
| 74 | B1 | 21B [Keterkaitan] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | ang muncul pada bentuk asal diselesaikan secara formal lewat limit di |
| 75 | B1 | 21C [Asumsi dan batas] | `Buku 06 Bab 6` | 6 | TERVERIFIKASI | (tidak ada strukturnya di repo) | nakan; perilaku tersebut memerlukan analisis limit yang menjadi milik |
| 76 | B1 | 21C [Keterkaitan] | `Buku 06 Bab 6` | 6 | TERVERIFIKASI | (tidak ada strukturnya di repo) | lewat syarat domain, dan perilaku grafik di sekitarnya ditetapkan di |
| 77 | B1 | 21D [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | dan domain hasil penyederhanaan ini dipakai memeriksa kekontinuan di |
| 78 | B1 | 21E [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | ang dilanggar, dan diskontinuitas terhapuskan ini diklasifikasikan di |
| 79 | B1 | 22A [Keterkaitan] | `Buku 04 Bab 7` | 7 | TERVERIFIKASI | Turunan kurva parametrik dan laju berkaitan | dan turunan kurva parametrik sebagai laju perubahan posisi dibahas di |
| 80 | B1 | 22B [Keterkaitan] | `Buku 07 Bab 2` | 2 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | yang menjadi dasar syarat wilayah dibahas pada Bab 19 buku ini serta |
| 81 | B1 | 22C [Keterkaitan] | `Buku 20 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | aran hasil konversi, dan integrasi pada koordinat kutub dikerjakan di |
| 82 | B1 | 22D [Keterkaitan] | `Buku 20 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | karan sebagai hasil konversi r = a, dan luas daerah kutub dihitung di |
| 83 | B1 | 22E [Keterkaitan] | `Buku 20 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | t pelebaran, dan tafsir r negatif dipakai pada lukisan kurva kutub di |
| 84 | B1 | 23A [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | yempitan interval menuju satu titik menjadi dasar definisi turunan di |
| 85 | B1 | 23B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | n, dan bentuk 6x + 3h ini menjadi turunan 6x setelah batas diambil di |
| 86 | B1 | 23C [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | gsi rasional, dan bentuk sederhana ini menjadi turunan fungsi akar di |
| 87 | B1 | 23D [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | sis, dan laju sesaat sebagai nilai batas hasil bagi ini ditetapkan di |
| 88 | B1 | 23E [Keterkaitan] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | r, dan perlakuan bentuk 0/0 secara formal melalui limit dikerjakan di |
| 89 | B1 | 24A [Keterkaitan] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | engukur laju perubahan rata-rata, dan optimasi nilainya dikerjakan di |
| 90 | B1 | 24B [Keterkaitan] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | at untuk kendala berbentuk jarak, dan optimasi modelnya dikerjakan di |
| 91 | B1 | 24C [Keterkaitan] | `Buku 05 Bab 4` | 4 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | agai pembandingnya, dan optimasi pada interval tertutup dikerjakan di |
| 92 | B1 | 24D [Keterkaitan] | `Buku 36 Bab 7` | 7 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | model yang sama, dan verifikasi model terhadap data nyata dibahas di |
| 93 | B1 | 24E [Keterkaitan] | `Buku 05 Bab 4` | 4 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | n yang ditetapkan, dan optimasi model pada domain fisis dikerjakan di |
| 94 | B1 | 2A [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | , dan penerapan pertidaksamaan pada penentuan domain fungsi muncul di |
| 95 | B1 | 2B [Keterkaitan] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | jarak, dan konsep ε sebagai radius lingkungan sebuah titik dipakai di |
| 96 | B1 | 2C [Keterkaitan] | `Buku 08 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | g, dan ketaksamaan nilai mutlak dipakai menaksir galat aproksimasi di |
| 97 | B1 | 2D [Keterkaitan] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | a hingga, dan peran ε serta δ sebagai besaran yang ditaksir muncul di |
| 98 | B1 | 2E [Keterkaitan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | si digambar dan nilai uji yang sama dipakai ulang pada tabel tanda di |
| 99 | B1 | 3A [Keterkaitan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | partisi yang sama menjadi dasar penentuan interval kenaikan fungsi di |
| 100 | B1 | 3B [Keterkaitan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | k grafik, sedangkan analisis tanda untuk interval kenaikan dibahas di |
| 101 | B1 | 3C [Keterkaitan] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | n penyelesaian pertidaksamaan kuadrat dalam konteks grafik dibahas di |
| 102 | B1 | 3D [Kedalaman] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | satu sisi dan tanpa klasifikasi diskontinuitas yang menjadi wewenang |
| 103 | B1 | 3D [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | ngkan klasifikasi titik tak terdefinisi menjadi diskontinuitas ada di |
| 104 | B1 | 3E [Keterkaitan] | `Buku 11 Bab 6` | 6 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ni muncul kembali sebagai penyebut pada penguraian pecahan parsial di |
| 105 | B1 | 4A [Keterkaitan] | `Buku 09 Bab 1` | 1 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | agi polinomial dan antiturunan suku berpangkat rasional dikerjakan di |
| 106 | B1 | 4B [Keterkaitan] | `Buku 15 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | agi beda hingga, sedangkan bentuk akar dalam geometri ruang muncul di |
| 107 | B1 | 4C [Keterkaitan] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | dan teknik konjugat untuk menghitung limit bentuk akar dikerjakan di |
| 108 | B1 | 4D [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | an penyederhanaan selisih kubik pada hasil bagi beda hingga muncul di |
| 109 | B1 | 4E [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | gai jarak, sedangkan perlakuan /x/ pada kekontinuan fungsi dibahas di |
| 110 | B1 | 5A [Keterkaitan] | `Buku 11 Bab 6` | 6 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | pembagian polinomial sebagai langkah awal pecahan parsial dibahas di |
| 111 | B1 | 5B [Keterkaitan] | `Buku 11 Bab 7` | 7 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | dan pembagian yang sama menjadi syarat penguraian pecahan parsial di |
| 112 | B1 | 5C [Keterkaitan] | `Buku 06 Bab 2` | 2 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | tuntas, dan akar polinomial sebagai pembuat nol grafik dianalisis di |
| 113 | B1 | 5D [Keterkaitan] | `Buku 06 Bab 5` | 5 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | , dan banyaknya akar real menentukan bentuk grafik yang dianalisis di |
| 114 | B1 | 5E [Keterkaitan] | `Buku 35 Bab 5` | 5 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | an jaminan keberadaan akar real dibahas lewat analisis kelengkapan di |
| 115 | B1 | 6A [Keterkaitan] | `Buku 11 Bab 6` | 6 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | kuadrat tak tereduksi muncul lagi sebagai penyebut pecahan parsial di |
| 116 | B1 | 6B [Keterkaitan] | `Buku 11 Bab 7` | 7 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | or hasil pola ini menjadi penyebut pada penguraian pecahan parsial di |
| 117 | B1 | 6C [Keterkaitan] | `Buku 31 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ersebut, dan akar kompleks sebagai sumber solusi berosilasi muncul di |
| 118 | B1 | 6D [Keterkaitan] | `Buku 03 Bab 8` | 8 | TERVERIFIKASI | Teorema nilai antara dan keberadaan akar | polinomial berderajat ganjil dibuktikan lewat teorema nilai antara di |
| 119 | B1 | 6E [Keterkaitan] | `Buku 31 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | asil kalinya, dan akar kompleks sebagai pembangkit osilasi dipakai di |
| 120 | B1 | 7A [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | is bilangan, dan domain alami fungsi ditentukan dengan cara serupa di |
| 121 | B1 | 7B [Keterkaitan] | `Buku 11 Bab 6` | 6 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ecahan hasil penjumlahan diuraikan kembali menjadi pecahan parsial di |
| 122 | B1 | 7C [Keterkaitan] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | , dan penyederhanaan yang sama dipakai menyiapkan limit bentuk 0/0 di |
| 123 | B1 | 7D [Keterkaitan] | `Buku 04 Bab 5` | 5 | TERVERIFIKASI | Aturan hasil bagi dan turunan fungsi rasional | , dan bentuk serupa muncul saat menurunkan turunan fungsi rasional di |
| 124 | B1 | 7E [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | 21 buku ini, sedangkan diskontinuitas terhapuskan diklasifikasikan di |
| 125 | B1 | 8A [Keterkaitan] | `Buku 13 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | i dasar Δx, dan panjang kurva yang bukan ruas garis dihitung ulang di |
| 126 | B1 | 8B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | n kemiringan garis sekan menjadi pendahulu langsung garis singgung di |
| 127 | B1 | 8C [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | jadi bentuk standar, dan persamaan garis singgung kurva diturunkan di |
| 128 | B1 | 8D [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | garis normal sebagai garis yang tegak lurus garis singgung dibahas di |
| 129 | B1 | 8E [Keterkaitan] | `Buku 07 Bab 3` | 3 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | sar uji garis vertikal, dan garis singgung tegak pada kurva muncul di |
| 130 | B1 | 9A [Keterkaitan] | `Buku 13 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | gsi, dan cakram lingkaran sebagai unsur volume benda putar dibahas di |
| 131 | B1 | 9B [Keterkaitan] | `Buku 15 Bab 2` | 2 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ng sama, sedangkan pelengkapan kuadrat pada persamaan bola dipakai di |
| 132 | B1 | 9C [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | dan garis singgung kurva umum yang diperoleh lewat turunan dibahas di |
| 133 | B1 | 9D [Asumsi dan batas] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | engan suku xy memerlukan rotasi sumbu yang dirujuk ke berkas Geometri |
| 134 | B1 | 9D [Asumsi dan batas] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | inat; parabola dengan suku xy memerlukan rotasi sumbu yang dirujuk ke |
| 135 | B1 | 9D [Keterkaitan] | `Buku 36 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | rupakan fungsi, dan parabola sebagai lintasan proyektil dimodelkan di |
| 136 | B1 | 9E [Keterkaitan] | `Buku 06 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | n hiperbola, pemeriksaan bentuk kurva dari persamaannya dikerjakan di |
| 137 | B1 | 9E [Keterkaitan] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | n klasifikasi kurva kuadrat lewat invarian dirujuk ke berkas Geometri |
| 138 | B1 | 9E [Keterkaitan] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | uku 06 Bab 4, dan klasifikasi kurva kuadrat lewat invarian dirujuk ke |
| 139 | B1 | Bab 1 [batas] | `Buku 26 Bab 10` | 10 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | an pembuktian kelengkapan; landasan formalnya milik Buku 35 Bab 1 dan |
| 140 | B1 | Bab 1 [batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | aksioma lapangan dan pembuktian kelengkapan; landasan formalnya milik |
| 141 | B1 | Bab 10 [batas] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Tanpa penurunan sifat fokus-direktriks yang milik berkas Geometri |
| 142 | B1 | Bab 10 [batas] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | Tanpa penurunan sifat fokus-direktriks yang milik |
| 143 | B1 | Bab 11 [batas] | `Buku 03 Bab 1 sampai Bab 10` | 1-10 | TERVERIFIKASI | Pengertian limit sebagai pendekatan terukur | ena kriteria itu milik Bab 12; kekontinuan dan limit menjadi wewenang |
| 144 | B1 | Bab 12 [batas] | `Buku 07 Bab 1` | 1 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | nvers fungsional yang milik Bab 19 dan tanpa diferensiasi implisit di |
| 145 | B1 | Bab 13 [batas] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | si yang milik Buku 04 Bab 3 dan tanpa efek grafik akibat komposisi di |
| 146 | B1 | Bab 13 [batas] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | Tanpa turunan fungsi komposisi yang milik |
| 147 | B1 | Bab 14 [batas] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | akai sebagai alat baca grafik, bukan pengganti analisis kualitatif di |
| 148 | B1 | Bab 15 [batas] | `Buku 13` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | serta penyelesaian segitiga sembarang yang milik berkas Trigonometri |
| 149 | B1 | Bab 15 [batas] | `berkas Trigonometri Buku 13` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Trigonometri' tidak ada di repo | an sinus dan kosinus serta penyelesaian segitiga sembarang yang milik |
| 150 | B1 | Bab 17 [batas] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | Tanpa turunan aˣ maupun ln x yang milik |
| 151 | B1 | Bab 17 [batas] | `Buku 30 Bab 4` | 4 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | n aˣ maupun ln x yang milik Buku 04 Bab 6 dan tanpa model logistik di |
| 152 | B1 | Bab 18 [batas] | `Buku 03 Bab 9 sampai Bab 10` | 9-10 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | Tanpa definisi kekontinuan dan klasifikasi diskontinuitas yang milik |
| 153 | B1 | Bab 19 [batas] | `Buku 07 Bab 9` | 9 | TAK TERVERIFIKASI | turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak | Tanpa rumus turunan fungsi invers yang milik |
| 154 | B1 | Bab 20 [batas] | `Buku 06 Bab 3 sampai Bab 5` | 3-5 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | Tanpa uji turunan pertama dan kedua yang milik |
| 155 | B1 | Bab 21 [batas] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | Tanpa pembahasan asimtot datar, tegak, dan miring yang milik |
| 156 | B1 | Bab 22 [batas] | `Buku 13 Bab 5` | 5 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | Tanpa panjang busur yang milik |
| 157 | B1 | Bab 22 [batas] | `Buku 20 Bab 3` | 3 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | milik Buku 13 Bab 5 dan tanpa integral lipat pada koordinat kutub di |
| 158 | B1 | Bab 23 [batas] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | Tanpa mengambil batas h menuju 0 dan tanpa notasi turunan yang milik |
| 159 | B1 | Bab 24 [batas] | `Buku 04 Bab 7` | 7 | TERVERIFIKASI | Turunan kurva parametrik dan laju berkaitan | melalui turunan yang milik Buku 05 Bab 3 dan tanpa laju berkaitan di |
| 160 | B1 | Bab 24 [batas] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | Tanpa optimasi melalui turunan yang milik |
| 161 | B1 | Bab 3 [batas] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | kecualikan. lubang fungsi rasional milik Bab 21; asimtot formal milik |
| 162 | B1 | Bab 4 [batas] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | dibatasi pada bentuk prasyarat, sedangkan bentuk tak tentu 0/0 milik |
| 163 | B1 | Bab 9 [batas] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | suku xy; penurunan sifat fokus-direktriks dirujuk ke berkas Geometri |
| 164 | B1 | Bab 9 [batas] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | untuk mereduksi suku xy; penurunan sifat fokus-direktriks dirujuk ke |
| 165 | B1 | META [Batas cakupan] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | i tempat lain: definisi limit epsilon-delta dan kekontinuan formal di |
| 166 | B1 | META [Batas cakupan] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | dan kekontinuan formal di Buku 03; turunan dan aturan diferensiasi di |
| 167 | B1 | META [Batas cakupan] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ometri Buku 07; teori pemetaan dan struktur abstrak di berkas Aljabar |
| 168 | B1 | META [Batas cakupan] | `berkas Aljabar Buku 04` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Aljabar' tidak ada di repo | xy di berkas Geometri Buku 07; teori pemetaan dan struktur abstrak di |
| 169 | B1 | META [Batas cakupan] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | Buku 04 dan 11; penentuan asimtot formal melalui limit dan turunan di |
| 170 | B1 | META [Batas cakupan] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | irektriks dan rotasi sumbu untuk mereduksi suku xy di berkas Geometri |
| 171 | B1 | META [Batas cakupan] | `berkas Geometri Buku 07` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Geometri' tidak ada di repo | geometri fokus-direktriks dan rotasi sumbu untuk mereduksi suku xy di |
| 172 | B1 | META [Batas cakupan] | `Buku 13` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | kosinus serta penyelesaian segitiga sembarang di berkas Trigonometri |
| 173 | B1 | META [Batas cakupan] | `berkas Trigonometri Buku 13` | - | TAK TERVERIFIKASI | berkas katalog warisan 'Trigonometri' tidak ada di repo | 04; aturan sinus dan kosinus serta penyelesaian segitiga sembarang di |
| 174 | B1 | META [Posisi dalam seri] | `Buku 01` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Kluster 1: Fondasi dan Kalkulus Diferensial, |
| 175 | B1 | META [Posisi dalam seri] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ku 01 dari 36. Menjadi fondasi awal wajib dan prasyarat langsung bagi |
| 176 | B1 | META [Posisi dalam seri] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | i 36. Menjadi fondasi awal wajib dan prasyarat langsung bagi Buku 02, |
| 177 | B1 | META [Posisi dalam seri] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | fondasi awal wajib dan prasyarat langsung bagi Buku 02, Buku 03, dan |
| 178 | B2 | 10A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | an masukan sebagai penggantian peubah pada sebuah aturan diberikan di |
| 179 | B2 | 10B [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | k antar-puncak sebuah gelombang sebagai lebar yang terukur digarap di |
| 180 | B2 | 10C [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | sedangkan bentuk kurva akar yang menjadi contoh pertama diberikan di |
| 181 | B2 | 10D [Asumsi dan batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | ar pembacaan sebuah gelombang tidak dibahas di sini karena tuntas di: |
| 182 | B2 | 10D [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | alian keluaran sebagai operasi yang dibandingkan di sini diberikan di |
| 183 | B2 | 10E [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | askan mengapa parabola tidak berubah oleh faktor negatif diberikan di |
| 184 | B2 | 11A [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | beserta titik baliknya yang menjadi fungsi dasar contoh diberikan di |
| 185 | B2 | 11B [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | aljabar pada dua fungsi yang menjadi dasar hitungan ini diberikan di |
| 186 | B2 | 11C [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | lik sebuah parabola sebagai titik kunci yang dipindahkan diberikan di |
| 187 | B2 | 11D [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | di sekitar akarnya yang menjadi bahan bacaan titik kunci diberikan di |
| 188 | B2 | 11E [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | ua fungsi yang menjadi dasar hitung pasangan sekoordinat diberikan di |
| 189 | B2 | 12A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | si aljabar fungsi beserta dekomposisinya secara simbolik diberikan di |
| 190 | B2 | 12B [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | dari syarat akar dan penyebut tidak dibahas di sini karena tuntas di: |
| 191 | B2 | 12B [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | k, sedangkan pengertian domain dan range sebuah pemetaan diberikan di |
| 192 | B2 | 12C [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | n range sebuah pemetaan yang menjadi dasar pembacaan ini diberikan di |
| 193 | B2 | 12D [Asumsi dan batas] | `Buku 03 Bab 15` | 15 | TERVERIFIKASI | Bentuk berulang, bersarang, dan rekursif | genan sebuah barisan berulang tidak dibahas di sini karena tuntas di: |
| 194 | B2 | 12D [Keterkaitan] | `Buku 03 Bab 15` | 15 | TERVERIFIKASI | Bentuk berulang, bersarang, dan rekursif | an bentuk berulang dan cara menemukan nilainya dari grafik digarap di |
| 195 | B2 | 12E [Asumsi dan batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | ibalik beserta cabang akarnya tidak dibahas di sini karena tuntas di: |
| 196 | B2 | 12E [Keterkaitan] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | asi yang gagal menjadi fungsi beserta uji garis tegaknya diberikan di |
| 197 | B2 | 13A [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | aitan dengan pembalikan tanda tidak dibahas di sini karena tuntas di: |
| 198 | B2 | 13A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | lian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan di |
| 199 | B2 | 13B [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | berubah oleh pencerminan ini tidak dibahas di sini karena tuntas di: |
| 200 | B2 | 13B [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | ah fungsi akar yang berasal dari syarat di dalam akarnya diberikan di |
| 201 | B2 | 13C [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | g beserta evaluasi aljabarnya tidak dibahas di sini karena tuntas di: |
| 202 | B2 | 13C [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | ilai mutlak beserta penulisannya sebagai aturan sepotong diberikan di |
| 203 | B2 | 13D [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | aris bilangan yang menjelaskan ketergantungan pada jarak diberikan di |
| 204 | B2 | 13E [Asumsi dan batas] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | daan turunan pada titik sudut tidak dibahas di sini karena tuntas di: |
| 205 | B2 | 13E [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | lak sebagai aturan sepotong yang menjelaskan dua ruasnya diberikan di |
| 206 | B2 | 14A [Asumsi dan batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | eserta satuannya dalam radian tidak dibahas di sini karena tuntas di: |
| 207 | B2 | 14A [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | n gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di |
| 208 | B2 | 14B [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | n sifat periodik sebuah fungsi sebagai pengulangan nilai diberikan di |
| 209 | B2 | 14C [Asumsi dan batas] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | pat mengubah bentuk gelombang tidak dibahas di sini karena tuntas di: |
| 210 | B2 | 14C [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | igonometri dalam radian yang menjadi satuan fase di sini diberikan di |
| 211 | B2 | 14D [Keterkaitan] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | onometri yang dapat mengubah tampang gelombang yang sama diberikan di |
| 212 | B2 | 14E [Asumsi dan batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | keluaran sebuah model berkala tidak dibahas di sini karena tuntas di: |
| 213 | B2 | 14E [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | ng sinus beserta garis tengahnya sebagai nilai rata-rata diberikan di |
| 214 | B2 | 15A [Asumsi dan batas] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | beserta multiplisitas akarnya tidak dibahas di sini karena tuntas di: |
| 215 | B2 | 15A [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | awanan, sedangkan bentuk parabola beserta titik baliknya diberikan di |
| 216 | B2 | 15B [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | lik sebuah parabola beserta cara menemukannya dari rumus diberikan di |
| 217 | B2 | 15C [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | n bentuk umum parabola dalam kedudukan titik terendahnya diberikan di |
| 218 | B2 | 15D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | galat penyederhanaan yang mengubah bentuk sebuah grafik diberikan di |
| 219 | B2 | 15E [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | turan sepotong yang dapat meniru gambar pada satu selang diberikan di |
| 220 | B2 | 16A [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | ekomposisinya secara simbolik tidak dibahas di sini karena tuntas di: |
| 221 | B2 | 16A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | operasi aljabar pada dua fungsi beserta domain irisannya diberikan di |
| 222 | B2 | 16B [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | mbolik beserta pemfaktorannya tidak dibahas di sini karena tuntas di: |
| 223 | B2 | 16B [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | angkan pemfaktoran sebuah bentuk kuadrat beserta akarnya diberikan di |
| 224 | B2 | 16C [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | gkan pengertian domain sebuah pemetaan beserta notasinya diberikan di |
| 225 | B2 | 16D [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | bar pada dua fungsi yang menjadi dasar hitungan titiknya diberikan di |
| 226 | B2 | 16E [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | angkan pemfaktoran sebuah bentuk kuadrat beserta akarnya diberikan di |
| 227 | B2 | 17A [Asumsi dan batas] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | sebuah fungsi yang berosilasi tidak dibahas di sini karena tuntas di: |
| 228 | B2 | 17A [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | n gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di |
| 229 | B2 | 17B [Asumsi dan batas] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | sebuah osilasi yang terkurung tidak dibahas di sini karena tuntas di: |
| 230 | B2 | 17B [Keterkaitan] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | ngkan teorema apit yang mengatasi osilasi yang terkurung diberikan di |
| 231 | B2 | 17C [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | buah fungsi sebagai pengulangan nilai dengan jarak tetap diberikan di |
| 232 | B2 | 17D [Asumsi dan batas] | `Buku 03 Bab 12` | 12 | TERVERIFIKASI | Perilaku tak hingga dua arah | i beserta cara membuktikannya tidak dibahas di sini karena tuntas di: |
| 233 | B2 | 17D [Keterkaitan] | `Buku 03 Bab 12` | 12 | TERVERIFIKASI | Perilaku tak hingga dua arah | a, sedangkan perilaku tak hingga dan osilasi tanpa redaman digarap di |
| 234 | B2 | 17E [Asumsi dan batas] | `Buku 03 Bab 12` | 12 | TERVERIFIKASI | Perilaku tak hingga dua arah | cam itu tidak mempunyai limit tidak dibahas di sini karena tuntas di: |
| 235 | B2 | 17E [Keterkaitan] | `Buku 03 Bab 12` | 12 | TERVERIFIKASI | Perilaku tak hingga dua arah | edangkan bentuk penolakan limit bagi osilasi tanpa redaman digarap di |
| 236 | B2 | 18A [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | onal beserta faktor sekutunya tidak dibahas di sini karena tuntas di: |
| 237 | B2 | 18A [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | dan titik lubang terhapuskan yang menjadi sumber contoh diberikan di |
| 238 | B2 | 18B [Asumsi dan batas] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | dari nilai dan pendekatannya tidak dibahas di sini karena tuntas di: |
| 239 | B2 | 18B [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | ntinuan satu titik dari nilai dan ketinggian pendekatannya digarap di |
| 240 | B2 | 18C [Asumsi dan batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | gai satu jenis diskontinuitas tidak dibahas di sini karena tuntas di: |
| 241 | B2 | 18C [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | angkan klasifikasi diskontinuitas loncat beserta syaratnya digarap di |
| 242 | B2 | 18D [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | ada fungsi rasional yang menjadi sumber salah satu cacat diberikan di |
| 243 | B2 | 18E [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | kedua cacat ini sebagai jenis diskontinuitas yang berbeda digarap di |
| 244 | B2 | 19A [Asumsi dan batas] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | ecekungan sebagai alat sketsa tidak dibahas di sini karena tuntas di: |
| 245 | B2 | 19A [Asumsi dan batas] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | t sketsa tidak dibahas di sini karena tuntas di: Buku 06 Bab 3 sampai |
| 246 | B2 | 19A [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | an, sedangkan bentuk nilai mutlak beserta titik sudutnya diberikan di |
| 247 | B2 | 19B [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | an keluaran sebagai operasi aljabar yang mendasari skala diberikan di |
| 248 | B2 | 19C [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | turan sepotong yang memberi dua ruas dari titik sudutnya diberikan di |
| 249 | B2 | 19D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | g mengubah bentuk sebuah grafik beserta syarat domainnya diberikan di |
| 250 | B2 | 19E [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | skan beserta faktor sekutunya tidak dibahas di sini karena tuntas di: |
| 251 | B2 | 19E [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | sekutu dan titik lubang terhapuskan pada fungsi rasional diberikan di |
| 252 | B2 | 1A [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | ungsi sebagai sebuah pemetaan tidak dibahas di sini karena tuntas di: |
| 253 | B2 | 1A [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | n beserta notasi fungsi yang menjadi sumber pasangannya dijelaskan di |
| 254 | B2 | 1B [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | a kedudukan titik pada bidang tidak dibahas di sini karena tuntas di: |
| 255 | B2 | 1B [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | ada bidang koordinat beserta pengertian jarak dua titik disediakan di |
| 256 | B2 | 1C [Asumsi dan batas] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | ku ujung kurva secara aljabar tidak dibahas di sini karena tuntas di: |
| 257 | B2 | 1C [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | rilaku akar, multiplisitas, dan ujung kurva secara aljabar digarap di |
| 258 | B2 | 1D [Asumsi dan batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | serta seluruh pengecualiannya tidak dibahas di sini karena tuntas di: |
| 259 | B2 | 1D [Keterkaitan] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | elasi yang bukan fungsi beserta seluruh pengecualiannya dijelaskan di |
| 260 | B2 | 1E [Asumsi dan batas] | `Buku 01 Bab 22` | 22 | TERVERIFIKASI | Kurva parametrik dan koordinat kutub dasar | atau sebagai kurva parametrik tidak dibahas di sini karena tuntas di: |
| 261 | B2 | 1E [Keterkaitan] | `Buku 01 Bab 22` | 22 | TERVERIFIKASI | Kurva parametrik dan koordinat kutub dasar | metrik beserta parameter yang membebaskan masukan tetap dijelaskan di |
| 262 | B2 | 20A [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | baliknya yang menjadi fungsi dasar paling sering diramal diberikan di |
| 263 | B2 | 20B [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | i sekitar akarnya yang menjadi patokan perkiraan besaran diberikan di |
| 264 | B2 | 20C [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | lubang sebuah fungsi rasional tidak dibahas di sini karena tuntas di: |
| 265 | B2 | 20C [Keterkaitan] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | sedangkan syarat keabsahan pemisahan cabang sebuah akar diberikan di |
| 266 | B2 | 20D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | erhanaan tanpa syarat domain pada sebuah pecahan aljabar diberikan di |
| 267 | B2 | 20E [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | dan range yang dibaca dari gambar bersumbu terpotong itu diberikan di |
| 268 | B2 | 21A [Asumsi dan batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | i kendala geometri atau fisis tidak dibahas di sini karena tuntas di: |
| 269 | B2 | 21A [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | nan sebuah fungsi model dari kendala geometri atau fisis diberikan di |
| 270 | B2 | 21B [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | ometri atau fisis yang menjadi pembanding pencocokan ini diberikan di |
| 271 | B2 | 21C [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | erhanaan tanpa syarat domain pada sebuah pecahan aljabar diberikan di |
| 272 | B2 | 21D [Asumsi dan batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | yang berlaku di luar rentang tidak dibahas di sini karena tuntas di: |
| 273 | B2 | 21D [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | nan sebuah fungsi model dari kendala geometri atau fisis diberikan di |
| 274 | B2 | 21E [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | dala geometri atau fisis yang membedakan dua rentang itu diberikan di |
| 275 | B2 | 22A [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | eserta titik baliknya yang menjadi contoh peta keputusan diberikan di |
| 276 | B2 | 22B [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | i model dari kendala yang berlaku di luar rentang gambar diberikan di |
| 277 | B2 | 22C [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | pada dua fungsi yang menjadi dasar pemeriksaan titiknya diberikan di |
| 278 | B2 | 22D [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | k lubang terhapuskan yang menjadi salah satu cacat acuan diberikan di |
| 279 | B2 | 22E [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | ar pada dua fungsi yang menjadi dasar daftar langkah itu diberikan di |
| 280 | B2 | 2A [Asumsi dan batas] | `Buku 01 Bab 1` | 1 | TERVERIFIKASI | Sistem bilangan real dan garis bilangan | udukannya pada garis bilangan tidak dibahas di sini karena tuntas di: |
| 281 | B2 | 2A [Keterkaitan] | `Buku 01 Bab 1` | 1 | TERVERIFIKASI | Sistem bilangan real dan garis bilangan | n sebuah bilangan pada garis bilangan beserta urutannya dijelaskan di |
| 282 | B2 | 2B [Asumsi dan batas] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | uran laju perubahan rata-rata tidak dibahas di sini karena tuntas di: |
| 283 | B2 | 2B [Keterkaitan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | enjadi ukuran laju perubahan rata-rata antara dua titik dijelaskan di |
| 284 | B2 | 2C [Asumsi dan batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | s beserta pemilihan satuannya tidak dibahas di sini karena tuntas di: |
| 285 | B2 | 2C [Keterkaitan] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | ari besaran geometri dan fisis beserta pemilihan satuannya digarap di |
| 286 | B2 | 2D [Asumsi dan batas] | `Buku 03 Bab 1` | 1 | TERVERIFIKASI | Pengertian limit sebagai pendekatan terukur | endasari penilaian ketelitian tidak dibahas di sini karena tuntas di: |
| 287 | B2 | 2D [Keterkaitan] | `Buku 03 Bab 1` | 1 | TERVERIFIKASI | Pengertian limit sebagai pendekatan terukur | rukur beserta tabel nilai dua arah yang menggantikannya dijelaskan di |
| 288 | B2 | 2E [Asumsi dan batas] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | ar sebuah skala tidak seragam tidak dibahas di sini karena tuntas di: |
| 289 | B2 | 2E [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | lkan selisih yang tampak seragam pada sumbu semacam itu dijelaskan di |
| 290 | B2 | 3A [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | a syarat penyebut dan akarnya tidak dibahas di sini karena tuntas di: |
| 291 | B2 | 3A [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | buah aturan aljabar beserta syarat penyebut dan akarnya dijelaskan di |
| 292 | B2 | 3B [Asumsi dan batas] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | yang tidak tampak pada gambar tidak dibahas di sini karena tuntas di: |
| 293 | B2 | 3B [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | a yang dapat memperlihatkan nilai tidak tampak pada gambar digarap di |
| 294 | B2 | 3C [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | pada interval secara aljabar tidak dibahas di sini karena tuntas di: |
| 295 | B2 | 3C [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | i interval beserta operasi pada interval secara aljabar dijelaskan di |
| 296 | B2 | 3D [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | syarat penyebutnya tidak nol tidak dibahas di sini karena tuntas di: |
| 297 | B2 | 3D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | ah pecahan aljabar beserta syarat penyebutnya tidak nol dijelaskan di |
| 298 | B2 | 3E [Asumsi dan batas] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | ebuah bentuk akar terdefinisi tidak dibahas di sini karena tuntas di: |
| 299 | B2 | 3E [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | ntuk akar terdefinisi beserta rasionalisasi konjugatnya dijelaskan di |
| 300 | B2 | 4A [Asumsi dan batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | sebagai grafik sebuah fungsi tidak dibahas di sini karena tuntas di: |
| 301 | B2 | 4A [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | omain dan range sebagai bahan yang diterjemahkan di sini diberikan di |
| 302 | B2 | 4B [Asumsi dan batas] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | sebuah fungsi pada satu titik tidak dibahas di sini karena tuntas di: |
| 303 | B2 | 4B [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | rva polinomial di sekitar akarnya dan di ujung-ujungnya dijelaskan di |
| 304 | B2 | 4C [Asumsi dan batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | ri kendala geometri dan fisis tidak dibahas di sini karena tuntas di: |
| 305 | B2 | 4C [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | kan arti nilai mutlak sebagai jarak pada garis bilangan dijelaskan di |
| 306 | B2 | 4D [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | gai kasus yang paling bergantung pada pilihan penyajian dijelaskan di |
| 307 | B2 | 4E [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | buat kedua rumus itu berulang tidak dibahas di sini karena tuntas di: |
| 308 | B2 | 4E [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | fungsi trigonometri dalam radian yang dipakai keduanya dijelaskan di |
| 309 | B2 | 5A [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | utlak sebagai aturan sepotong tidak dibahas di sini karena tuntas di: |
| 310 | B2 | 5A [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | n yang berbeda per selang sebagai bahan dasar bentuk ini diberikan di |
| 311 | B2 | 5B [Asumsi dan batas] | `Buku 02 Bab 18` | 18 | TERVERIFIKASI | Menandai lubang dan loncatan pada sebuah grafik | ang resmi sebuah cacat gambar tidak dibahas di sini karena tuntas di: |
| 312 | B2 | 5B [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | tu, sedangkan penggolongan loncatan sebagai diskontinuitas digarap di |
| 313 | B2 | 5C [Asumsi dan batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | gai satu jenis diskontinuitas tidak dibahas di sini karena tuntas di: |
| 314 | B2 | 5C [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | kan akibat keikutsertaan ujung bagi kekontinuan satu titik digarap di |
| 315 | B2 | 5D [Asumsi dan batas] | `Buku 02 Bab 14` | 14 | TERVERIFIKASI | Transformasi grafik trigonometri: amplitudo, periode, dan fase | buah gelombang dari gambarnya tidak dibahas di sini karena tuntas di: |
| 316 | B2 | 5D [Keterkaitan] | `Buku 02 Bab 15` | 15 | TERVERIFIKASI | Membangun persamaan fungsi dari grafiknya | milihan fungsi dasar dari bentuk keseluruhan sebuah gambar digarap di |
| 317 | B2 | 5E [Asumsi dan batas] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | kontinuan dan limit satu sisi tidak dibahas di sini karena tuntas di: |
| 318 | B2 | 5E [Asumsi dan batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | t satu sisi tidak dibahas di sini karena tuntas di: Buku 03 Bab 3 dan |
| 319 | B2 | 5E [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | bagai aturan sepotong yang menjadi pembanding bentuk ini diberikan di |
| 320 | B2 | 6A [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | enap dan ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: |
| 321 | B2 | 6A [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | genap sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di |
| 322 | B2 | 6B [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | ar sifat ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: |
| 323 | B2 | 6B [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | anjil sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di |
| 324 | B2 | 6C [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | serta titik baliknya yang menjadi contoh utama pelukisan diberikan di |
| 325 | B2 | 6D [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | an pengertian range sebagai himpunan nilai yang tercapai diberikan di |
| 326 | B2 | 6E [Asumsi dan batas] | `Buku 01 Bab 9` | 9 | TERVERIFIKASI | Lingkaran dan parabola dalam bentuk standar | h kurva terhadap garis miring tidak dibahas di sini karena tuntas di: |
| 327 | B2 | 6E [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | ku ini, sedangkan bentuk parabola beserta titik baliknya diberikan di |
| 328 | B2 | 7A [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | ngsi beserta domain irisannya tidak dibahas di sini karena tuntas di: |
| 329 | B2 | 7A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | nambahan konstanta pada keluaran sebagai operasi aljabar diberikan di |
| 330 | B2 | 7B [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | , sedangkan sifat nilai mutlak yang menjadi contoh kedua diberikan di |
| 331 | B2 | 7C [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | gkan bentuk kurva akar sebagai fungsi dasar yang digeser diberikan di |
| 332 | B2 | 7D [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | caan domain dan range yang ikut berpindah bersama kurvanya digarap di |
| 333 | B2 | 7E [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | n gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di |
| 334 | B2 | 8A [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | dari syarat penyebut dan akar tidak dibahas di sini karena tuntas di: |
| 335 | B2 | 8A [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | n sebuah fungsi akar yang ikut bergeser bersama kurvanya diberikan di |
| 336 | B2 | 8B [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | , sedangkan titik balik sebuah parabola beserta letaknya diberikan di |
| 337 | B2 | 8C [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | main hasil operasi dua fungsi tidak dibahas di sini karena tuntas di: |
| 338 | B2 | 8C [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | k sebagai jarak yang menentukan titik sudut contoh kedua diberikan di |
| 339 | B2 | 8D [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | akukan, sedangkan bentuk parabola beserta titik baliknya diberikan di |
| 340 | B2 | 8E [Asumsi dan batas] | `Buku 02 Bab 18` | 18 | TERVERIFIKASI | Menandai lubang dan loncatan pada sebuah grafik | terbuka sebagai lambang resmi tidak dibahas di sini karena tuntas di: |
| 341 | B2 | 8E [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | l dan titik lubang terhapuskan yang menjadi contoh kedua diberikan di |
| 342 | B2 | 9A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | lian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan di |
| 343 | B2 | 9B [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | g sinus yang tingginya menjadi bahan penerapan skala ini diberikan di |
| 344 | B2 | 9C [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | bentuk gelombang sinus yang tingginya diskalakan di sini diberikan di |
| 345 | B2 | 9D [Keterkaitan] | `Buku 02 Bab 14` | 14 | TERVERIFIKASI | Transformasi grafik trigonometri: amplitudo, periode, dan fase | angkan pembacaan amplitudo sebuah gelombang dari gambarnya digarap di |
| 346 | B2 | 9E [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | an sebagai operasi aljabar yang mendasari faktor negatif diberikan di |
| 347 | B2 | Bab 1 [batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | Definisi formal pemetaan dan domain alami tuntas di |
| 348 | B2 | Bab 1 [batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | n domain alami tuntas di Buku 01 Bab 11; uji garis vertikal tuntas di |
| 349 | B2 | Bab 10 [batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | antian peubah pada sebuah persamaan beserta penyelesaiannya tuntas di |
| 350 | B2 | Bab 11 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | Dekomposisi sebuah fungsi menjadi komposisi dua fungsi tuntas di |
| 351 | B2 | Bab 12 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | Operasi aljabar komposisi beserta dekomposisinya tuntas di |
| 352 | B2 | Bab 12 [batas] | `Buku 03 Bab 15` | 15 | TERVERIFIKASI | Bentuk berulang, bersarang, dan rekursif | u 01 Bab 13; pengulangan komposisi sebagai bentuk berulang digarap di |
| 353 | B2 | Bab 13 [batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | Sifat aljabar nilai mutlak tuntas di |
| 354 | B2 | Bab 13 [batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | ntas di Buku 01 Bab 2; penulisannya sebagai aturan sepotong tuntas di |
| 355 | B2 | Bab 14 [batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | Nilai fungsi trigonometri dalam radian tuntas di |
| 356 | B2 | Bab 14 [batas] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | m radian tuntas di Buku 01 Bab 15; identitas kerja kalkulus tuntas di |
| 357 | B2 | Bab 15 [batas] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | Perilaku grafik berupa akar, multiplisitas, dan ujung kurva tuntas di |
| 358 | B2 | Bab 16 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | erasi aljabar fungsi beserta dekomposisinya secara simbolik tuntas di |
| 359 | B2 | Bab 17 [batas] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | eberadaan limit pada fungsi berosilasi beserta teorema apit tuntas di |
| 360 | B2 | Bab 17 [batas] | `Buku 03 Bab 12` | 12 | TERVERIFIKASI | Perilaku tak hingga dua arah | pit tuntas di Buku 03 Bab 6; perilaku osilasi tanpa redaman tuntas di |
| 361 | B2 | Bab 18 [batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | Titik lubang terhapuskan pada fungsi rasional tuntas di |
| 362 | B2 | Bab 18 [batas] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | untas di Buku 01 Bab 21; penggolongan jenis diskontinuitas digarap di |
| 363 | B2 | Bab 18 [batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | ab 21; penggolongan jenis diskontinuitas digarap di Buku 03 Bab 9 dan |
| 364 | B2 | Bab 19 [batas] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | pa kemonotonan, kecekungan, dan asimtot sebagai alat sketsa tuntas di |
| 365 | B2 | Bab 19 [batas] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ungan, dan asimtot sebagai alat sketsa tuntas di Buku 06 Bab 3 sampai |
| 366 | B2 | Bab 2 [batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | Pengertian fungsi dan cara menghitung nilainya dari aturan tuntas di |
| 367 | B2 | Bab 20 [batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | lat penyederhanaan tanpa syarat domain pada pecahan aljabar tuntas di |
| 368 | B2 | Bab 20 [batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | pecahan aljabar tuntas di Buku 01 Bab 7; pada titik lubang tuntas di |
| 369 | B2 | Bab 21 [batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | Fungsi model dari kendala geometri atau fisis tuntas di |
| 370 | B2 | Bab 22 [batas] | `Buku 01` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | a disusun dari Bab 1 sampai Bab 21 buku ini dan dari alat baca grafik |
| 371 | B2 | Bab 3 [batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | Domain alami dari aturan aljabar tuntas di |
| 372 | B2 | Bab 3 [batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | an aljabar tuntas di Buku 01 Bab 11; domain pecahan aljabar tuntas di |
| 373 | B2 | Bab 4 [batas] | `Buku 01 Bab 24` | 24 | TERVERIFIKASI | Formulasi fungsi model dari kendala geometri dan fisis | Penyusunan fungsi model dari kendala geometri atau fisis tuntas di |
| 374 | B2 | Bab 5 [batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | Penulisan nilai mutlak sebagai fungsi sepotong tuntas di |
| 375 | B2 | Bab 5 [batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | Buku 01 Bab 18; akibat kepotongan aturan pada kekontinuan digarap di |
| 376 | B2 | Bab 6 [batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | Uji aljabar sifat genap dan ganjil beserta periodisitas tuntas di |
| 377 | B2 | Bab 7 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | Operasi aljabar pada dua fungsi beserta domain irisannya tuntas di |
| 378 | B2 | Bab 8 [batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | amaan dan pertidaksamaan yang mendasari penggantian masukan tuntas di |
| 379 | B2 | Bab 9 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | fat perkalian bilangan real dan operasi aljabar pada fungsi tuntas di |
| 380 | B2 | META [Batas cakupan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | as di tempat lain: definisi formal pemetaan dan uji garis vertikal di |
| 381 | B2 | META [Batas cakupan] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | definisi formal pemetaan dan uji garis vertikal di Buku 01 Bab 11 dan |
| 382 | B2 | META [Batas cakupan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | 01 Bab 11 dan Buku 01 Bab 12; limit dan klasifikasi diskontinuitas di |
| 383 | B2 | META [Batas cakupan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | 01 Bab 12; limit dan klasifikasi diskontinuitas di Buku 03 Bab 9 dan |
| 384 | B2 | META [Batas cakupan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | Bab 9 dan Buku 03 Bab 10; turunan serta kemiringan garis singgung di |
| 385 | B2 | META [Batas cakupan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | Bab 1; kemonotonan, kecekungan, dan asimtot sebagai objek analisis di |
| 386 | B2 | META [Batas cakupan] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ecekungan, dan asimtot sebagai objek analisis di Buku 06 Bab 3 sampai |
| 387 | B2 | META [Posisi dalam seri] | `Buku 01` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | sial, Buku 02 dari 36. Menjadi jembatan antara penguasaan fungsi pada |
| 388 | B2 | META [Posisi dalam seri] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Kluster 1: Fondasi dan Kalkulus Diferensial, |
| 389 | B2 | META [Posisi dalam seri] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | batan antara penguasaan fungsi pada Buku 01 dan penelaahan limit pada |
| 390 | B2 | META [Posisi dalam seri] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | imit pada Buku 03, sekaligus penyediaan keterampilan baca grafik bagi |
| 391 | B2 | META [Posisi dalam seri] | `Buku 08` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | 03, sekaligus penyediaan keterampilan baca grafik bagi Buku 04 sampai |
| 392 | B2 | META [Prasyarat] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | bab Buku 01, khususnya pemetaan fungsi beserta domain dan range pada |
| 393 | B2 | META [Prasyarat] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | eserta domain dan range pada Buku 01 Bab 11, relasi bukan fungsi pada |
| 394 | B2 | META [Prasyarat] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | relasi bukan fungsi pada Buku 01 Bab 12, operasi aljabar fungsi pada |
| 395 | B2 | META [Prasyarat] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | ljabar fungsi pada Buku 01 Bab 13, simetri genap ganjil periodik pada |
| 396 | B2 | META [Prasyarat] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | i genap ganjil periodik pada Buku 01 Bab 14, dan fungsi sepotong pada |
| 397 | B2 | META [Prasyarat] | `Buku 01` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Seluruh bab |
| 398 | B3 | 10A [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | yang menjadi contoh utamanya tidak dibahas di sini karena tuntas di: |
| 399 | B3 | 10A [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | ngkan penafsiran selisih dua nilai sebagai sebuah jarak dijelaskan di |
| 400 | B3 | 10B [Asumsi dan batas] | `Buku 01 Bab 3` | 3 | TERVERIFIKASI | Analisis tanda himpunan penyelesaian | tu dari sebuah pertidaksamaan tidak dibahas di sini karena tuntas di: |
| 401 | B3 | 10B [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | edangkan notasi kurung kurawal untuk aturan per wilayah dijelaskan di |
| 402 | B3 | 10C [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | i dua titik pada sebuah garis tidak dibahas di sini karena tuntas di: |
| 403 | B3 | 10C [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | ini, sedangkan ketiadaan turunan di sebuah titik sudut dijelaskan di |
| 404 | B3 | 10D [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | yang membuat polanya berulang tidak dibahas di sini karena tuntas di: |
| 405 | B3 | 10D [Keterkaitan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | ah fungsi selalu naik sehingga tiap loncatannya positif dijelaskan di |
| 406 | B3 | 10E [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | ebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: |
| 407 | B3 | 10E [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | ni, sedangkan sifat fungsi signum sebagai fungsi ganjil dijelaskan di |
| 408 | B3 | 11A [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | saja, dan landasan sifat itu tidak dibahas di sini karena tuntas di: |
| 409 | B3 | 11A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | dan hasil bagi atas dua fungsi beserta domain irisannya dijelaskan di |
| 410 | B3 | 11B [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | sudah dikuasai, dan keduanya tidak dibahas di sini karena tuntas di: |
| 411 | B3 | 11B [Keterkaitan] | `Buku 01 Bab 5` | 5 | TERVERIFIKASI | Struktur polinomial, pembagian, dan teorema sisa | teorema faktor sebagai alat menemukan faktor pembilang dijelaskan di |
| 412 | B3 | 11C [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: |
| 413 | B3 | 11C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | syarat fungsi luar pada aturan rantai turunan komposisi dijelaskan di |
| 414 | B3 | 11D [Asumsi dan batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | sudah tersedia, dan keduanya tidak dibahas di sini karena tuntas di: |
| 415 | B3 | 11D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | penataan pecahan bersusun menjadi satu pecahan tunggal dijelaskan di |
| 416 | B3 | 11E [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: |
| 417 | B3 | 11E [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | kan grafik dan notasi fungsi lantai beserta fungsi atap dijelaskan di |
| 418 | B3 | 12A [Asumsi dan batas] | `Buku 06 Bab 6` | 6 | TERVERIFIKASI | (tidak ada strukturnya di repo) | atas bukan milik buku ini dan tidak dibahas di sini karena tuntas di: |
| 419 | B3 | 12A [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | n penyebut bernilai nol dan pengecualiannya dari domain dijelaskan di |
| 420 | B3 | 12B [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | ebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: |
| 421 | B3 | 12B [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | ran selisih dua nilai sebagai jarak pada garis bilangan dijelaskan di |
| 422 | B3 | 12C [Asumsi dan batas] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ini bukan milik buku ini dan tidak dibahas di sini karena tuntas di: |
| 423 | B3 | 12C [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | aan perilaku ujung kurva dari suku berderajat tertinggi dijelaskan di |
| 424 | B3 | 12D [Asumsi dan batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | ahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: |
| 425 | B3 | 12D [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | an kuadrat dan pola selisih kuadrat untuk merasionalkan dijelaskan di |
| 426 | B3 | 12E [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | gai bahan baca, dan sifat itu tidak dibahas di sini karena tuntas di: |
| 427 | B3 | 12E [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | ukuran radian dan nilai eksak sudut istimewa pada sinus dijelaskan di |
| 428 | B3 | 13A [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | begitu saja, dan landasan itu tidak dibahas di sini karena tuntas di: |
| 429 | B3 | 13A [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | sih, dan hasil kali dua fungsi beserta domain irisannya dijelaskan di |
| 430 | B3 | 13B [Asumsi dan batas] | `Buku 01 Bab 3` | 3 | TERVERIFIKASI | Analisis tanda himpunan penyelesaian | atakan selangnya, dan caranya tidak dibahas di sini karena tuntas di: |
| 431 | B3 | 13B [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | nilai nol dan penentuan domain keabsahan sebuah pecahan dijelaskan di |
| 432 | B3 | 13C [Asumsi dan batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: |
| 433 | B3 | 13C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | syarat itu pada aturan rantai turunan sebuah komposisi dijelaskan di |
| 434 | B3 | 13D [Asumsi dan batas] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | diterima dari sumbernya, dan tidak dibahas di sini karena tuntas di: |
| 435 | B3 | 13D [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | alami sebuah fungsi dari penyebut, akar, dan logaritma dijelaskan di |
| 436 | B3 | 13E [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | ahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: |
| 437 | B3 | 13E [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | ekutu dan titik lubang terhapuskan pada fungsi rasional dijelaskan di |
| 438 | B3 | 14A [Asumsi dan batas] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | tanda selisih memakai turunan tidak dibahas di sini karena tuntas di: |
| 439 | B3 | 14A [Keterkaitan] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | gkan penafsiran arah perubahan nilai dari sebuah grafik dikerjakan di |
| 440 | B3 | 14B [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | fat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: |
| 441 | B3 | 14B [Keterkaitan] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | a batas atas terkecil bagi himpunan nilai yang terbatas dijelaskan di |
| 442 | B3 | 14C [Asumsi dan batas] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | kecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: |
| 443 | B3 | 14C [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | il bagi yang menjadi sumber contoh tak terbatas di sini disediakan di |
| 444 | B3 | 14D [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | at dua sebuah bilangan real yang dipakai contoh pertama dijelaskan di |
| 445 | B3 | 14E [Asumsi dan batas] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | ebagai sebuah fungsi sepotong tidak dibahas di sini karena tuntas di: |
| 446 | B3 | 14E [Keterkaitan] | `Buku 02 Bab 6` | 6 | TERVERIFIKASI | Simetri grafik dan pembacaan bentuk tangga | ngkan pembacaan bentuk tangga pada grafik fungsi lantai dikerjakan di |
| 447 | B3 | 15A [Asumsi dan batas] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | komposisi fungsi yang diulang tidak dibahas di sini karena tuntas di: |
| 448 | B3 | 15A [Keterkaitan] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | enulisan bentuk berulang sebagai komposisi yang diulang dijelaskan di |
| 449 | B3 | 15B [Asumsi dan batas] | `Buku 35 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | i sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: |
| 450 | B3 | 15B [Keterkaitan] | `Buku 35 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | etunggalan titik tetap bagi sebuah aturan yang mengerut dibuktikan di |
| 451 | B3 | 15C [Asumsi dan batas] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | elang bersarang yang mengecil tidak dibahas di sini karena tuntas di: |
| 452 | B3 | 15C [Keterkaitan] | `Buku 26 Bab 10` | 10 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ngkan pengertian baris nilai yang menuju satu bilangan dituntaskan di |
| 453 | B3 | 15D [Asumsi dan batas] | `Buku 26 Bab 10` | 10 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | rgenan sebuah relasi berulang tidak dibahas di sini karena tuntas di: |
| 454 | B3 | 15D [Keterkaitan] | `Buku 26 Bab 10` | 10 | TAK TERVERIFIKASI | (tidak ada strukturnya di repo) | ngkan syarat umum kekonvergenan sebuah relasi berulang dituntaskan di |
| 455 | B3 | 15E [Asumsi dan batas] | `Buku 35 Bab 4` | 4 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | i sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: |
| 456 | B3 | 15E [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | i akar dan pangkat yang dipakai untuk menyaring akarnya disediakan di |
| 457 | B3 | 16A [Asumsi dan batas] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | kecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: |
| 458 | B3 | 16A [Keterkaitan] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ngertian batas atas terkecil bagi sebuah himpunan nilai dijelaskan di |
| 459 | B3 | 16B [Asumsi dan batas] | `Buku 35 Bab 3` | 3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ngan real, dan pembuktian itu tidak dibahas di sini karena tuntas di: |
| 460 | B3 | 16B [Keterkaitan] | `Buku 06 Bab 6` | 6 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ncarian nilai ekstrem sebuah fungsi dengan alat turunan dikerjakan di |
| 461 | B3 | 16C [Asumsi dan batas] | `Buku 35 Bab 3` | 3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ktinya dari sifat kelengkapan tidak dibahas di sini karena tuntas di: |
| 462 | B3 | 16C [Keterkaitan] | `Buku 35 Bab 3` | 3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | taan bahwa selang tertutup menjamin kekontinuan seragam dibuktikan di |
| 463 | B3 | 16D [Asumsi dan batas] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | san yang paling sering muncul tidak dibahas di sini karena tuntas di: |
| 464 | B3 | 16D [Keterkaitan] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | dangkan fungsi sepotong sebagai sumber keterputusan itu dijelaskan di |
| 465 | B3 | 16E [Keterkaitan] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | acaan grafik sebuah fungsi yang meledak di ujung selang dikerjakan di |
| 466 | B3 | 17A [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | bacaan grafik osilasi yang menjadi salah satu cabangnya dikerjakan di |
| 467 | B3 | 17B [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | edangkan penyajian klaim semacam itu pada sebuah grafik dikerjakan di |
| 468 | B3 | 17C [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | ik fungsi yang sama sebagai pelengkap telaah numeriknya dikerjakan di |
| 469 | B3 | 17D [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | penolakan sebuah klaim dengan membaca grafik osilasinya dikerjakan di |
| 470 | B3 | 17E [Keterkaitan] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | grafik sebuah fungsi yang berosilasi rapat seperti ini dikerjakan di |
| 471 | B3 | 1A [Asumsi dan batas] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | inggung sebagai objek turunan tidak dibahas di sini karena tuntas di: |
| 472 | B3 | 1A [Keterkaitan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | kan penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di |
| 473 | B3 | 1B [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | alami dari penyebut dan akar tidak dibahas di sini karena tuntas di: |
| 474 | B3 | 1B [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | ya, sedangkan perbedaan notasi f(a) dari peubah bebas x dijelaskan di |
| 475 | B3 | 1C [Asumsi dan batas] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | ketsa kurva memakai nilai uji tidak dibahas di sini karena tuntas di: |
| 476 | B3 | 1C [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | r, sedangkan lukisan kurva dari akar dan perilaku ujungnya dibahas di |
| 477 | B3 | 1D [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | yebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: |
| 478 | B3 | 1D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | ngkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di |
| 479 | B3 | 1E [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | tur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: |
| 480 | B3 | 1E [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di |
| 481 | B3 | 2A [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: |
| 482 | B3 | 2A [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | sir /x − a/ sebagai jarak dua titik pada garis bilangan dijelaskan di |
| 483 | B3 | 2B [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | / > c beserta penyelesaiannya tidak dibahas di sini karena tuntas di: |
| 484 | B3 | 2B [Keterkaitan] | `Buku 01 Bab 1` | 1 | TERVERIFIKASI | Sistem bilangan real dan garis bilangan | ngkan konversi sebuah pertidaksamaan ke notasi interval dikerjakan di |
| 485 | B3 | 2C [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | yederhanaan /2x − 2/ menjadi 2/x − 1/ memakai sifat nilai mutlak dari |
| 486 | B3 | 2D [Asumsi dan batas] | `Buku 35 Bab 1 sampai Bab 3` | 1-3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | n supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: |
| 487 | B3 | 2D [Keterkaitan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | gi beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di |
| 488 | B3 | 2E [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | kontinu di titik percabangan tidak dibahas di sini karena tuntas di: |
| 489 | B3 | 2E [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | identitas /x² − 4/ = /x + 2//x − 2/ yang dipakai di sini berasal dari |
| 490 | B3 | 3A [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | yelesaian bentuk /ax + b/ < c tidak dibahas di sini karena tuntas di: |
| 491 | B3 | 3A [Keterkaitan] | `Buku 01 Bab 3` | 3 | TERVERIFIKASI | Analisis tanda himpunan penyelesaian | isis tanda untuk menentukan wilayah positif dan negatif dikerjakan di |
| 492 | B3 | 3B [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | , sedangkan lukisan grafiknya tidak dibahas di sini karena tuntas di: |
| 493 | B3 | 3B [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | ra membaca syarat wilayah pada sebuah fungsi bertingkat dijelaskan di |
| 494 | B3 | 3C [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | laahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di |
| 495 | B3 | 3D [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | an domain alami dari penyebut tidak dibahas di sini karena tuntas di: |
| 496 | B3 | 3D [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | pasangan domain dan range dari ln x sebagai invers exp dijelaskan di |
| 497 | B3 | 3E [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | membaca notasi kurung kurawal tidak dibahas di sini karena tuntas di: |
| 498 | B3 | 3E [Keterkaitan] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | edangkan syarat keabsahan pemisahan cabang sebuah kurva dijelaskan di |
| 499 | B3 | 4A [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | logis definisi epsilon-delta tidak dibahas di sini karena tuntas di: |
| 500 | B3 | 4A [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | sir pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di |
| 501 | B3 | 4B [Asumsi dan batas] | `Buku 29` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | n perambatan galat pembulatan tidak dibahas di sini karena tuntas di: |
| 502 | B3 | 4B [Keterkaitan] | `Buku 01 Bab 3` | 3 | TERVERIFIKASI | Analisis tanda himpunan penyelesaian | penentuan wilayah tempat sebuah faktor bernilai positif dikerjakan di |
| 503 | B3 | 4C [Asumsi dan batas] | `Buku 15` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | lewat pendekatan berupa kurva tidak dibahas di sini karena tuntas di: |
| 504 | B3 | 4C [Kedalaman] | `Buku 26` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik |
| 505 | B3 | 4C [Kedalaman] | `Buku 35` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | limit tidak dibuktikan di buku ini karena menjadi milik Buku 26 serta |
| 506 | B3 | 4C [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | sisinya, sedangkan ukuran radian dan hubungan 2π = 360° dijelaskan di |
| 507 | B3 | 4D [Asumsi dan batas] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | elalui derajat dan uji formal tidak dibahas di sini karena tuntas di: |
| 508 | B3 | 4D [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | atan, sedangkan fungsi aˣ dengan syarat a > 0 dan a ≠ 1 dijelaskan di |
| 509 | B3 | 4E [Asumsi dan batas] | `Buku 01 Bab 1` | 1 | TERVERIFIKASI | Sistem bilangan real dan garis bilangan | rima, sedangkan pembuktiannya tidak dibahas di sini karena tuntas di: |
| 510 | B3 | 4E [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | n uji aljabar fungsi ganjil yang memenuhi f(−x) = −f(x) dijelaskan di |
| 511 | B3 | 5A [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | ubang sebagai objek geometris tidak dibahas di sini karena tuntas di: |
| 512 | B3 | 5A [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | an pembatalan faktor sekutu pada sebuah pecahan aljabar dikerjakan di |
| 513 | B3 | 5B [Asumsi dan batas] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | akar beserta syarat basisnya tidak dibahas di sini karena tuntas di: |
| 514 | B3 | 5B [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | ngkan pola sekawan kuadrat untuk merasionalkan penyebut dijelaskan di |
| 515 | B3 | 5C [Asumsi dan batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | sih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: |
| 516 | B3 | 5C [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | ngkan sekawan akar pangkat tiga dan pola jumlah pangkat dijelaskan di |
| 517 | B3 | 5D [Keterkaitan] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | makai bentuk penurunan pangkat untuk kuadrat sinus yang dijelaskan di |
| 518 | B3 | 5E [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | yebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: |
| 519 | B3 | 5E [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | keharusan menuliskan syarat domain saat menyederhanakan dijelaskan di |
| 520 | B3 | 6A [Asumsi dan batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | a apit dari sifat kelengkapan tidak dibahas di sini karena tuntas di: |
| 521 | B3 | 6A [Keterkaitan] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | kan pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di |
| 522 | B3 | 6B [Keterkaitan] | `Buku 01 Bab 5` | 5 | TERVERIFIKASI | Struktur polinomial, pembagian, dan teorema sisa | efisien, dan derajat polinomial sebagai sumber penjepit dijelaskan di |
| 523 | B3 | 6C [Asumsi dan batas] | `Buku 01 Bab 15 sampai Bab 16` | 15-16 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | lus yang dipakai sebagai alat tidak dibahas di sini karena tuntas di: |
| 524 | B3 | 6C [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | edangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di |
| 525 | B3 | 6D [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | menyederhanakan lukisan kurva tidak dibahas di sini karena tuntas di: |
| 526 | B3 | 6D [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | i aljabar fungsi ganjil yang menjelaskan pembalikan itu dikerjakan di |
| 527 | B3 | 6E [Asumsi dan batas] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | ng membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: |
| 528 | B3 | 6E [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | gkan lingkaran satuan sebagai sumber keterbatasan sinus dijelaskan di |
| 529 | B3 | 7A [Asumsi dan batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | nometri dari lingkaran satuan tidak dibahas di sini karena tuntas di: |
| 530 | B3 | 7A [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | genap dan ganjil yang memperluas limitnya ke arah kiri dijelaskan di |
| 531 | B3 | 7B [Asumsi dan batas] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | dari identitas sudut rangkap tidak dibahas di sini karena tuntas di: |
| 532 | B3 | 7B [Keterkaitan] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | angkan identitas kerja kalkulus yang memuat sudut paruh dijelaskan di |
| 533 | B3 | 7C [Asumsi dan batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | lami sebuah hasil bagi fungsi tidak dibahas di sini karena tuntas di: |
| 534 | B3 | 7C [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | i fungsi trigonometri yang dibaca dari lingkaran satuan dijelaskan di |
| 535 | B3 | 7D [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | ungsi menjadi komposisi dua fungsi yang lebih sederhana dijelaskan di |
| 536 | B3 | 7E [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | skan pada fungsi rasional sebagai pembanding aljabarnya dijelaskan di |
| 537 | B3 | 8A [Asumsi dan batas] | `Buku 35 Bab 2` | 2 | TERVERIFIKASI | (tidak ada strukturnya di repo) | fat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: |
| 538 | B3 | 8A [Keterkaitan] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | sifat kelengkapan yang menjamin kebenaran teorema ini dituntaskan di |
| 539 | B3 | 8B [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | n sebelum tabel tanda disusun tidak dibahas di sini karena tuntas di: |
| 540 | B3 | 8B [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | r beserta multiplisitasnya dari bentuk kurva polinomial dijelaskan di |
| 541 | B3 | 8C [Asumsi dan batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | sangan akar kompleks konjugat tidak dibahas di sini karena tuntas di: |
| 542 | B3 | 8C [Keterkaitan] | `Buku 01 Bab 5` | 5 | TERVERIFIKASI | Struktur polinomial, pembagian, dan teorema sisa | gkan pengertian derajat, suku, dan koefisien polinomial dijelaskan di |
| 543 | B3 | 8D [Asumsi dan batas] | `Buku 35 Bab 3` | 3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | menjadi landasan teorema ini tidak dibahas di sini karena tuntas di: |
| 544 | B3 | 8D [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | asi kurung kurawal untuk fungsi yang aturannya berganti dijelaskan di |
| 545 | B3 | 8E [Asumsi dan batas] | `Buku 01 Bab 5` | 5 | TERVERIFIKASI | Struktur polinomial, pembagian, dan teorema sisa | uk menemukan akar semacam itu tidak dibahas di sini karena tuntas di: |
| 546 | B3 | 8E [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | edangkan arti multiplisitas genap terhadap bentuk kurva dijelaskan di |
| 547 | B3 | 9A [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | ungsi semacam itu terdefinisi tidak dibahas di sini karena tuntas di: |
| 548 | B3 | 9A [Keterkaitan] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | an domain alami sebuah fungsi dari penyebut dan akarnya dijelaskan di |
| 549 | B3 | 9B [Asumsi dan batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | k menemukan faktor sekutu itu tidak dibahas di sini karena tuntas di: |
| 550 | B3 | 9B [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | n titik lubang terhapuskan pada fungsi rasional dibahas tersendiri di |
| 551 | B3 | 9C [Asumsi dan batas] | `Buku 01 Bab 2` | 2 | TERVERIFIKASI | Pertidaksamaan linear, interval, dan geometri nilai mutlak | ebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: |
| 552 | B3 | 9C [Keterkaitan] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | evaluasi fungsi sepotong tepat di titik percabangannya dijelaskan di |
| 553 | B3 | 9D [Asumsi dan batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | , dan cara membaca notasi itu tidak dibahas di sini karena tuntas di: |
| 554 | B3 | 9D [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | antara lubang dan penyebut yang nol tanpa faktor sekutu dijelaskan di |
| 555 | B3 | 9E [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | dan teknik penyederhanaannya tidak dibahas di sini karena tuntas di: |
| 556 | B3 | 9E [Keterkaitan] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | kan kerapatan bilangan rasional di antara bilangan real dijelaskan di |
| 557 | B3 | Bab 1 [batas] | `Buku 01 Bab 11` | 11 | TERVERIFIKASI | Pemetaan fungsi: definisi, notasi, domain, dan range | efinisikan pada Bab 2 buku ini, dan domain alami bentuk aljabar milik |
| 558 | B3 | Bab 10 [batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | erta grafik fungsi lantai dan aturan diterima sebagai bahan baca dari |
| 559 | B3 | Bab 12 [batas] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | Penamaan asimtot dituntaskan di |
| 560 | B3 | Bab 14 [batas] | `Buku 26` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Teori kekonvergenan barisan dan seluruh uji deret dituntaskan di |
| 561 | B3 | Bab 14 [batas] | `Buku 27` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ekonvergenan barisan dan seluruh uji deret dituntaskan di Buku 26 dan |
| 562 | B3 | Bab 15 [batas] | `Buku 26` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Bukti umum kekonvergenan relasi berulang milik |
| 563 | B3 | Bab 16 [batas] | `Buku 35 Bab 1 sampai Bab 3` | 1-3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | Pembuktian kedua teorema tidak diulang di sini dan tuntas di: |
| 564 | B3 | Bab 17 [batas] | `Buku 02 Bab 17` | 17 | TERVERIFIKASI | Membaca grafik fungsi berosilasi | a disusun dari Bab 1 sampai Bab 16 buku ini, dengan rujukan keluar ke |
| 565 | B3 | Bab 2 [batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | ilangan real dan sifat kelengkapannya tidak diulang karena tuntas di: |
| 566 | B3 | Bab 3 [batas] | `Buku 01 Bab 18` | 18 | TERVERIFIKASI | Fungsi sepotong-sepotong dan fungsi tangga | kurva didefinisikan pada Bab 9 buku ini, dan fungsi bertingkat milik |
| 567 | B3 | Bab 4 [batas] | `Buku 15` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Fungsi dua peubah dan perambatan galat pembulatan tuntas di: |
| 568 | B3 | Bab 4 [batas] | `Buku 29` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | gsi dua peubah dan perambatan galat pembulatan tuntas di: Buku 15 dan |
| 569 | B3 | Bab 5 [batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | bar pembatalan faktor serta pola selisih dan jumlah pangkat tuntas di |
| 570 | B3 | Bab 5 [batas] | `Buku 01 Bab 6` | 6 | TERVERIFIKASI | Faktorisasi lanjut dan akar kompleks konjugat | tor serta pola selisih dan jumlah pangkat tuntas di Buku 01 Bab 7 dan |
| 571 | B3 | Bab 5 [batas] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Aturan turunan sebagai alat hitung tuntas di: |
| 572 | B3 | Bab 6 [batas] | `Buku 35 Bab 1` | 1 | TERVERIFIKASI | (tidak ada strukturnya di repo) | idak dibuktikan dari kelengkapan di sini dan pembuktiannya tuntas di: |
| 573 | B3 | Bab 7 [batas] | `Buku 01 Bab 15 sampai Bab 16` | 15-16 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | trigonometri tidak diturunkan di sini karena penurunannya tuntas di: |
| 574 | B3 | Bab 8 [batas] | `Buku 35 Bab 1 sampai Bab 3` | 1-3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | an pada Bab 9 buku ini, dan kepastian selang bersarang dituntaskan di |
| 575 | B3 | META [Batas cakupan] | `Buku 01 Bab 15 sampai Bab 16` | 15-16 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | ab 1 sampai Bab 3; penurunan identitas trigonometri kerja kalkulus di |
| 576 | B3 | META [Batas cakupan] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Bab 15 sampai Bab 16; serta pembacaan grafik dan tafsir visualnya di |
| 577 | B3 | META [Batas cakupan] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ena tuntas di tempat lain: turunan dan seluruh aturan diferensiasi di |
| 578 | B3 | META [Batas cakupan] | `Buku 05` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | i Buku 04 dan Buku 07; penerapan turunan pada ekstrem dan optimasi di |
| 579 | B3 | META [Batas cakupan] | `Buku 06 Bab 6 sampai Bab 8` | 6-8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | asi di Buku 05; penentuan asimtot sebagai objek penggambaran kurva di |
| 580 | B3 | META [Batas cakupan] | `Buku 07` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | i tempat lain: turunan dan seluruh aturan diferensiasi di Buku 04 dan |
| 581 | B3 | META [Batas cakupan] | `Buku 08` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Bab 6 sampai Bab 8; aproksimasi linear dan teorema nilai rata-rata di |
| 582 | B3 | META [Batas cakupan] | `Buku 09` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ma nilai rata-rata di Buku 08; integral dan teorema dasar kalkulus di |
| 583 | B3 | META [Batas cakupan] | `Buku 10` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | a-rata di Buku 08; integral dan teorema dasar kalkulus di Buku 09 dan |
| 584 | B3 | META [Batas cakupan] | `Buku 15` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | di Buku 09 dan Buku 10; limit serta kekontinuan fungsi dua peubah di |
| 585 | B3 | META [Batas cakupan] | `Buku 26` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | i dua peubah di Buku 15; teori kekonvergenan barisan dan uji deret di |
| 586 | B3 | META [Batas cakupan] | `Buku 27` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | di Buku 15; teori kekonvergenan barisan dan uji deret di Buku 26 dan |
| 587 | B3 | META [Batas cakupan] | `Buku 28` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | n uji deret di Buku 26 dan Buku 27; deret pangkat dan deret Taylor di |
| 588 | B3 | META [Batas cakupan] | `Buku 29` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | t dan deret Taylor di Buku 28; perambatan galat dan metode numerik di |
| 589 | B3 | META [Batas cakupan] | `Buku 35 Bab 1 sampai Bab 3` | 1-3 | TERVERIFIKASI | (tidak ada strukturnya di repo) | aksioma lapangan, konstruksi bilangan real, dan sifat kelengkapan di |
| 590 | B3 | META [Posisi dalam seri] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Kluster 1: Fondasi dan Kalkulus Diferensial, |
| 591 | B3 | META [Posisi dalam seri] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | nsial, Buku 03 dari 36. Menjadi pintu masuk kalkulus diferensial bagi |
| 592 | B3 | META [Posisi dalam seri] | `Buku 08` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | dari 36. Menjadi pintu masuk kalkulus diferensial bagi Buku 04 sampai |
| 593 | B3 | META [Prasyarat] | `Buku 01` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Seluruh bab |
| 594 | B3 | META [Prasyarat] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | eda hingga; ditambah kemampuan membaca grafik fungsi yang dibangun di |
| 595 | B4 | 10A [Asumsi dan batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | cara memeriksa keinvertibelan tidak dibahas di sini karena tuntas di: |
| 596 | B4 | 10A [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | ini, sedangkan pengertian fungsi invers sebagai operasi dibangun pada |
| 597 | B4 | 10B [Keterkaitan] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | ini, sedangkan invers trigonometri sebagai fungsi diperkenalkan pada |
| 598 | B4 | 10C [Keterkaitan] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | Bab 2 buku ini, sedangkan pembatasan daerah untuk invers dibahas pada |
| 599 | B4 | 10D [Keterkaitan] | `Buku 03 Bab 13` | 13 | TERVERIFIKASI | Kekontinuan hasil operasi dan fungsi elementer | i bab ini, sedangkan kekontinuan invers yang menopangnya dibahas pada |
| 600 | B4 | 10E [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | 12 buku ini, sedangkan fungsi pangkat tiga dan inversnya dilatih pada |
| 601 | B4 | 11A [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | an eksponensial yang menjadi bahan kedua aturan lama itu dilatih pada |
| 602 | B4 | 11B [Keterkaitan] | `Buku 04 Bab 9` | 9 | TERVERIFIKASI | Diferensiasi implisit | ngkan penurunan implisit yang menjadi langkah tengahnya dibangun pada |
| 603 | B4 | 11C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | sedangkan aturan hasil kali yang menjadi pembandingnya dibangun pada |
| 604 | B4 | 11D [Keterkaitan] | `Buku 02 Bab 11` | 11 | TERVERIFIKASI | Gabungan transformasi dan urutan yang menentukan hasil | embaca struktur terluar sebuah bentuk dari luar ke dalam dilatih pada |
| 605 | B4 | 11E [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | tong, sedangkan sifat logaritma pada bilangan positif ditetapkan pada |
| 606 | B4 | 12A [Asumsi dan batas] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | ertian kekontinuan satu titik tidak dibahas di sini karena tuntas di: |
| 607 | B4 | 12A [Kedalaman] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | s; syarat kekontinuan yang dipakai adalah kekontinuan satu titik dari |
| 608 | B4 | 12A [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | edangkan kekontinuan satu titik yang menjadi bahannya ditetapkan pada |
| 609 | B4 | 12B [Asumsi dan batas] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | k; pengertian limit satu sisi tidak dibahas di sini karena tuntas di: |
| 610 | B4 | 12B [Kedalaman] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | hubungannya dengan limit satu sisi fungsi dianggap sudah dikenal dari |
| 611 | B4 | 12B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | di bab ini, sedangkan kasus titik sudut pertamanya sudah muncul pada |
| 612 | B4 | 12C [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | ngkan klasifikasi diskontinuitas yang berbeda darinya ditetapkan pada |
| 613 | B4 | 12D [Keterkaitan] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | i, sedangkan syarat titik sambungnya dirumuskan dari kekontinuan pada |
| 614 | B4 | 12E [Asumsi dan batas] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | orema apit sebagai alat limit tidak dibahas di sini karena tuntas di: |
| 615 | B4 | 12E [Keterkaitan] | `Buku 03 Bab 6` | 6 | TERVERIFIKASI | Teorema apit dan batas geometris | ensialan, sedangkan teorema apit yang menjadi alatnya ditetapkan pada |
| 616 | B4 | 13A [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | ab ini, sedangkan garis singgung yang menjadi sumbernya dibangun pada |
| 617 | B4 | 13B [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | i bab ini, sedangkan turunan akar yang menjadi bahannya dihitung pada |
| 618 | B4 | 13C [Asumsi dan batas] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | alisis kecekungan secara umum tidak dibahas di sini karena tuntas di: |
| 619 | B4 | 13C [Kedalaman] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | embuktian umum lewat turunan kedua hanya disinggung dan menjadi milik |
| 620 | B4 | 13C [Keterkaitan] | `Buku 02 Bab 6` | 6 | TERVERIFIKASI | Simetri grafik dan pembacaan bentuk tangga | b ini, sedangkan pembacaan lengkung kurva dari grafiknya dilatih pada |
| 621 | B4 | 13D [Keterkaitan] | `Buku 04 Bab 11` | 11 | TERVERIFIKASI | Diferensiasi logaritmik untuk fungsi berpangkat peubah | ab ini, sedangkan turunan pangkat yang menjadi bahannya dibangun pada |
| 622 | B4 | 13E [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | bab ini, sedangkan garis singgung yang diperpanjang itu dibangun pada |
| 623 | B4 | 14A [Keterkaitan] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | ini, sedangkan aturan sepotong sebagai penyajian fungsi dibahas pada |
| 624 | B4 | 14B [Keterkaitan] | `Buku 04 Bab 12` | 12 | TERVERIFIKASI | Keterdiferensialan dan kekontinuan: turunan sepihak dan garis singgung tegak | ubbab E di bab ini, sedangkan urutan pemeriksaan umumnya disusun pada |
| 625 | B4 | 14C [Asumsi dan batas] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | k nilai mutlak sebagai gambar tidak dibahas di sini karena tuntas di: |
| 626 | B4 | 14C [Keterkaitan] | `Buku 04 Bab 12` | 12 | TERVERIFIKASI | Keterdiferensialan dan kekontinuan: turunan sepihak dan garis singgung tegak | bab D di bab ini, sedangkan titik sudut sebagai golongan dibahas pada |
| 627 | B4 | 14D [Asumsi dan batas] | `Buku 02 Bab 6` | 6 | TERVERIFIKASI | Simetri grafik dan pembacaan bentuk tangga | atan; pembacaan grafik tangga tidak dibahas di sini karena tuntas di: |
| 628 | B4 | 14D [Kedalaman] | `Buku 02` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ringan cabang; penggambaran bentuk tangga dianggap sudah dikenal dari |
| 629 | B4 | 14D [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | sedangkan klasifikasi loncatan sebagai diskontinuitas ditetapkan pada |
| 630 | B4 | 14E [Keterkaitan] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | u ini, sedangkan penggambaran fungsi sepotongnya sendiri dilatih pada |
| 631 | B4 | 15A [Asumsi dan batas] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | ai ekstrem sebagai alat bukti tidak dibahas di sini karena tuntas di: |
| 632 | B4 | 15A [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | gkan titik singgung mendatar yang menjadi kesimpulannya dibangun pada |
| 633 | B4 | 15B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | , sedangkan kemiringan sekan yang menjadi pembandingnya dibangun pada |
| 634 | B4 | 15C [Keterkaitan] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | pemakaian nilai ekstrem yang menjadi alat buktinya dikembangkan pada |
| 635 | B4 | 15D [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | angkan pengertian laju terikat itu berpangkal pada makna turunan pada |
| 636 | B4 | 15E [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | ni, sedangkan klasifikasi diskontinuitas contoh kedua ditetapkan pada |
| 637 | B4 | 16A [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | ab ini, sedangkan aturan pangkat yang menjadi contohnya dibangun pada |
| 638 | B4 | 16B [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | Subbab C di bab ini, sedangkan aturan rantai dua lapis dibangun pada |
| 639 | B4 | 16C [Keterkaitan] | `Buku 04 Bab 5` | 5 | TERVERIFIKASI | Aturan hasil bagi dan turunan fungsi rasional | an pada Bab 17 buku ini, sedangkan aturan hasil baginya dibangun pada |
| 640 | B4 | 16D [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | b 17 buku ini, sedangkan faktor sekutu dan pencoretannya dilatih pada |
| 641 | B4 | 16E [Keterkaitan] | `Buku 04 Bab 11` | 11 | TERVERIFIKASI | Diferensiasi logaritmik untuk fungsi berpangkat peubah | an diferensiasi logaritmik yang menjadi jalan ketiganya dibangun pada |
| 642 | B4 | 17A [Asumsi dan batas] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | erapan turunan untuk optimasi tidak dibahas di sini karena tuntas di: |
| 643 | B4 | 17A [Keterkaitan] | `Buku 04 Bab 16` | 16 | TERVERIFIKASI | Strategi diferensiasi: memilih dan menggabungkan aturan | ab ini, sedangkan peta strategi yang menjadi kerangkanya disusun pada |
| 644 | B4 | 17B [Keterkaitan] | `Buku 04 Bab 15` | 15 | TERVERIFIKASI | Teorema Rolle dan teorema nilai rata-rata | sedangkan ikatan perubahan yang menjadi pembenarannya dibuktikan pada |
| 645 | B4 | 17C [Keterkaitan] | `Buku 04 Bab 3 sampai Bab 5` | 3-5 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | bab B di bab ini, sedangkan galeri kesalahan per aturan tersebar pada |
| 646 | B4 | 17D [Asumsi dan batas] | `Buku 06 Bab 3` | 3 | DI LUAR PENETAPAN | (tidak ada strukturnya di repo) | sis kurva lengkap dari grafik tidak dibahas di sini karena tuntas di: |
| 647 | B4 | 17D [Keterkaitan] | `Buku 02 Bab 20` | 20 | TERVERIFIKASI | Grafik sebagai alat periksa hasil numerik dan aljabar | dangkan pembacaan grafik yang menjadi konteks pertamanya dilatih pada |
| 648 | B4 | 17E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | ngkan campuran nilai mutlak dengan fungsi lain grafiknya dibahas pada |
| 649 | B4 | 1A [Keterkaitan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | b ini, sedangkan penyederhanaan aljabarnya sendiri sudah dilatih pada |
| 650 | B4 | 1B [Asumsi dan batas] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | an limit secara epsilon-delta tidak dibahas di sini karena tuntas di: |
| 651 | B4 | 1B [Keterkaitan] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | bab ini, sedangkan gagasan limit yang dipakai di sini ditetapkan pada |
| 652 | B4 | 1C [Keterkaitan] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | , sedangkan perhitungan limit satu sisi yang menopangnya dibahas pada |
| 653 | B4 | 1D [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | ersamaan garis dari dua titik tidak dibahas di sini karena tuntas di: |
| 654 | B4 | 1D [Keterkaitan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | dangkan laju rata-rata yang menjadi titik tolaknya sudah dibahas pada |
| 655 | B4 | 1E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | i, sedangkan sifat grafik nilai mutlaknya sendiri sudah digambar pada |
| 656 | B4 | 2A [Keterkaitan] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | b ini, sedangkan penguraian pangkat yang dipakai di sini dilatih pada |
| 657 | B4 | 2B [Asumsi dan batas] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | sekawan sebagai alat aljabar tidak dibahas di sini karena tuntas di: |
| 658 | B4 | 2B [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | an penafsiran kemiringan hasilnya mengikuti makna garis singgung pada |
| 659 | B4 | 2C [Keterkaitan] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | di bab ini, sedangkan pembacaan domain fungsi pangkatnya dilatih pada |
| 660 | B4 | 2D [Keterkaitan] | `Buku 04 Bab 5` | 5 | TERVERIFIKASI | Aturan hasil bagi dan turunan fungsi rasional | di bab ini, sedangkan bentuk umumnya sebagai hasil bagi dibangun pada |
| 661 | B4 | 2E [Keterkaitan] | `Buku 02 Bab 2` | 2 | TERVERIFIKASI | Kalibrasi pembacaan grafik: skala sumbu dan satuan | a Bab 12 buku ini, sedangkan gambar grafik akarnya sudah dilukis pada |
| 662 | B4 | 3A [Keterkaitan] | `Buku 03 Bab 11` | 11 | TERVERIFIKASI | Hukum aljabar limit dan limit komposisi | B di bab ini, sedangkan hukum limit yang menopangnya ditetapkan pada |
| 663 | B4 | 3B [Keterkaitan] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | angkan aritmetika fungsi yang menjadi prasyaratnya sudah dibahas pada |
| 664 | B4 | 3C [Keterkaitan] | `Buku 03 Bab 5` | 5 | TERVERIFIKASI | Bentuk tak tentu 0/0 dan pembatalan faktor sekutu | an gagasan orde suku yang lenyap sejalan dengan pembahasan limit pada |
| 665 | B4 | 3D [Asumsi dan batas] | `Buku 03 Bab 13` | 13 | TERVERIFIKASI | Kekontinuan hasil operasi dan fungsi elementer | ngsi dalam pada pembuktiannya tidak dibahas di sini karena tuntas di: |
| 666 | B4 | 3D [Keterkaitan] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | omposisi dan pengulangannya sebagai operasi fungsi sudah dibahas pada |
| 667 | B4 | 3E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | buku ini, sedangkan bentuk grafik nilai mutlaknya sudah dibahas pada |
| 668 | B4 | 4A [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | miringan dari persamaan garis tidak dibahas di sini karena tuntas di: |
| 669 | B4 | 4A [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | da Subbab B di bab ini, sedangkan makna kemiringannya ditetapkan pada |
| 670 | B4 | 4B [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | syarat dua garis tegak lurus tidak dibahas di sini karena tuntas di: |
| 671 | B4 | 4B [Keterkaitan] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | kan syarat dua garis tegak lurus yang dipakai di sini ditetapkan pada |
| 672 | B4 | 4C [Kedalaman] | `Buku 05` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | k singgung mendatar; penafsirannya sebagai titik ekstrem adalah milik |
| 673 | B4 | 4C [Keterkaitan] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | Penafsiran titik stasioner sebagai calon ekstrem diserahkan kepada |
| 674 | B4 | 4D [Keterkaitan] | `Buku 01 Bab 10` | 10 | TERVERIFIKASI | Elips dan hiperbola dalam bentuk standar | 9 buku ini, sedangkan bentuk parabola dan titik-titiknya dilatih pada |
| 675 | B4 | 4E [Keterkaitan] | `Buku 04 Bab 7` | 7 | TERVERIFIKASI | Turunan kurva parametrik dan laju berkaitan | , sedangkan garis singgung tegak dari kurva parametrik ditangani pada |
| 676 | B4 | 5A [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | urunan 1/x yang menjadi bahan bangunannya dihitung dari definisi pada |
| 677 | B4 | 5B [Asumsi dan batas] | `Buku 01 Bab 4` | 4 | TERVERIFIKASI | Eksponen rasional, sifat radikal, dan rasionalisasi konjugat | toran polinomial yang dipakai tidak dibahas di sini karena tuntas di: |
| 678 | B4 | 5B [Keterkaitan] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | an pengertian fungsi rasional dan faktor sekutunya sudah dibahas pada |
| 679 | B4 | 5C [Asumsi dan batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | laku grafik di sekitar lubang tidak dibahas di sini karena tuntas di: |
| 680 | B4 | 5C [Keterkaitan] | `Buku 01 Bab 7` | 7 | TERVERIFIKASI | Pecahan aljabar rasional dan domainnya | bbab E di bab ini, sedangkan cara mencoret faktor sekutu dilatih pada |
| 681 | B4 | 5D [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | buku ini, sedangkan aturan rantai yang menjadi bahannya dibangun pada |
| 682 | B4 | 5E [Asumsi dan batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | ai diskontinuitas terhapuskan tidak dibahas di sini karena tuntas di: |
| 683 | B4 | 5E [Kedalaman] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | or sekutu linear; penggolongan diskontinuitas titik itu sudah dibahas |
| 684 | B4 | 5E [Keterkaitan] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | edangkan klasifikasi lubangnya sebagai diskontinuitas ditetapkan pada |
| 685 | B4 | 6A [Asumsi dan batas] | `Buku 01 Bab 16` | 16 | TERVERIFIKASI | Identitas trigonometri kerja kalkulus | adian; identitas jumlah sudut tidak dibahas di sini karena tuntas di: |
| 686 | B4 | 6A [Asumsi dan batas] | `Buku 03 Bab 7` | 7 | TERVERIFIKASI | Limit trigonometri khusus dan syarat radian | di sini karena tuntas di: Buku 01 Bab 16 serta limit dasar sinus pada |
| 687 | B4 | 6A [Keterkaitan] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | b ini, sedangkan ukuran radian yang menjadi syaratnya ditetapkan pada |
| 688 | B4 | 6B [Asumsi dan batas] | `Buku 01 Bab 15` | 15 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | lah kuadrat sinus dan cosinus tidak dibahas di sini karena tuntas di: |
| 689 | B4 | 6B [Keterkaitan] | `Buku 04 Bab 5` | 5 | TERVERIFIKASI | Aturan hasil bagi dan turunan fungsi rasional | b ini, sedangkan aturan hasil bagi yang dipakai di sini dibangun pada |
| 690 | B4 | 6C [Asumsi dan batas] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | t eksponensial sebagai fungsi tidak dibahas di sini karena tuntas di: |
| 691 | B4 | 6C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | ini, sedangkan aturan rantai yang dipakai untuk basis a dibangun pada |
| 692 | B4 | 6D [Keterkaitan] | `Buku 04 Bab 10` | 10 | TERVERIFIKASI | Turunan fungsi invers dan trigonometri invers | angkan fungsi invers yang menjadi dasar rumus ini dibahas tuntas pada |
| 693 | B4 | 6E [Keterkaitan] | `Buku 02 Bab 14` | 14 | TERVERIFIKASI | Transformasi grafik trigonometri: amplitudo, periode, dan fase | sedangkan grafik nilai mutlak sinus sebagai gambar sudah dibahas pada |
| 694 | B4 | 7A [Asumsi dan batas] | `Buku 01 Bab 22` | 22 | TERVERIFIKASI | Kurva parametrik dan koordinat kutub dasar | urva parametrik sebagai gerak tidak dibahas di sini karena tuntas di: |
| 695 | B4 | 7A [Keterkaitan] | `Buku 04 Bab 1` | 1 | TERVERIFIKASI | Definisi turunan: kemiringan garis singgung dan laju sesaat | ab B di bab ini, sedangkan makna turunan sebagai laju ditetapkan pada |
| 696 | B4 | 7B [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | bbab E di bab ini, sedangkan bentuk persamaan garisnya mengikuti pola |
| 697 | B4 | 7C [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | antai yang membuat penurunan terhadap waktu itu mungkin dibangun pada |
| 698 | B4 | 7D [Keterkaitan] | `Buku 01 Bab 20` | 20 | TERVERIFIKASI | Perilaku grafik: akar, multiplisitas, dan ujung kurva | 7 buku ini, sedangkan volume bola sebagai rumus geometri dilatih pada |
| 699 | B4 | 7E [Keterkaitan] | `Buku 01 Bab 22` | 22 | TERVERIFIKASI | Kurva parametrik dan koordinat kutub dasar | uku ini, sedangkan kurva parametrik sebagai sajian gerak dibahas pada |
| 700 | B4 | 8A [Kedalaman] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | pkan di sini; makna turunan kedua untuk kecekungan kurva adalah milik |
| 701 | B4 | 8A [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | i bab ini, sedangkan aturan menurunkan yang dipakai tetap aturan pada |
| 702 | B4 | 8B [Keterkaitan] | `Buku 04 Bab 2` | 2 | TERVERIFIKASI | Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar | Subbab C di bab ini, sedangkan aturan pangkat dasarnya dibangun pada |
| 703 | B4 | 8C [Keterkaitan] | `Buku 04 Bab 6` | 6 | TERVERIFIKASI | Turunan fungsi trigonometri, eksponensial, dan logaritma | buku ini, sedangkan rumus turunan pertama keluarga ini dibangun pada |
| 704 | B4 | 8D [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | kan pada Bab 9 buku ini, sedangkan aturan hasil kalinya dibangun pada |
| 705 | B4 | 8E [Keterkaitan] | `Buku 02 Bab 13` | 13 | TERVERIFIKASI | Pencerminan grafik, nilai mutlak, dan titik sudut tajam | ini, sedangkan grafik nilai mutlak yang menjadi bahannya dibahas pada |
| 706 | B4 | 9A [Asumsi dan batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | fungsi dan garis vertikalnya tidak dibahas di sini karena tuntas di: |
| 707 | B4 | 9A [Keterkaitan] | `Buku 04 Bab 3` | 3 | TERVERIFIKASI | Aturan penjumlahan, aturan hasil kali, dan aturan rantai | bab ini, sedangkan aturan rantai yang menjadi mesinnya dibangun pada |
| 708 | B4 | 9B [Keterkaitan] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | i bab ini, sedangkan dua cabang lingkaran sebagai fungsi dibahas pada |
| 709 | B4 | 9C [Asumsi dan batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | ris dari titik dan kemiringan tidak dibahas di sini karena tuntas di: |
| 710 | B4 | 9C [Keterkaitan] | `Buku 04 Bab 4` | 4 | TERVERIFIKASI | Persamaan garis singgung dan garis normal kurva | n pola garis singgung dan normal untuk fungsi eksplisit dibangun pada |
| 711 | B4 | 9D [Keterkaitan] | `Buku 04 Bab 5` | 5 | TERVERIFIKASI | Aturan hasil bagi dan turunan fungsi rasional | ab 8 buku ini, sedangkan aturan hasil bagi yang dipakai dibangun pada |
| 712 | B4 | 9E [Keterkaitan] | `Buku 01 Bab 10` | 10 | TERVERIFIKASI | Elips dan hiperbola dalam bentuk standar | Bab 4 buku ini, sedangkan lingkaran sebagai kurva konik dibahas pada |
| 713 | B4 | Bab 1 [batas] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | Hasil bagi beda hingga sebagai laju rata-rata sudah tuntas di |
| 714 | B4 | Bab 10 [batas] | `Buku 01 Bab 14` | 14 | TERVERIFIKASI | Simetri fungsi: genap, ganjil, dan periodik | ers sebagai operasi dan cara memeriksa keinvertibelan sudah tuntas di |
| 715 | B4 | Bab 11 [batas] | `Buku 01 Bab 17` | 17 | TERVERIFIKASI | Fungsi eksponensial, bilangan e, dan logaritma natural | Sifat logaritma sebagai invers eksponensial sudah tuntas di |
| 716 | B4 | Bab 12 [batas] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | Klasifikasi diskontinuitas dan kekontinuan satu titik sudah tuntas di |
| 717 | B4 | Bab 12 [batas] | `Buku 03 Bab 10` | 10 | TERVERIFIKASI | Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak | tinuitas dan kekontinuan satu titik sudah tuntas di Buku 03 Bab 9 dan |
| 718 | B4 | Bab 14 [batas] | `Buku 02 Bab 5` | 5 | TERVERIFIKASI | Fungsi sepotong: aturan per bagian dan grafiknya | Penggambaran grafik fungsi sepotong dan bentuk tangga sudah tuntas di |
| 719 | B4 | Bab 14 [batas] | `Buku 02 Bab 6` | 6 | TERVERIFIKASI | Simetri grafik dan pembacaan bentuk tangga | k fungsi sepotong dan bentuk tangga sudah tuntas di Buku 02 Bab 5 dan |
| 720 | B4 | Bab 15 [batas] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | trem dan syarat titik ekstrem sebagai penerapan optimasi adalah milik |
| 721 | B4 | Bab 17 [batas] | `Buku 05` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | pan: pemakaian turunan untuk optimasi dan analisis kurva adalah milik |
| 722 | B4 | Bab 17 [batas] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | an turunan untuk optimasi dan analisis kurva adalah milik Buku 05 dan |
| 723 | B4 | Bab 3 [batas] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | il bagi buku ini; aritmetika fungsi sebagai prasyarat sudah tuntas di |
| 724 | B4 | Bab 3 [batas] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | gsi sebagai prasyarat sudah tuntas di Buku 01 Bab 13 dan komposisi di |
| 725 | B4 | Bab 4 [batas] | `Buku 01 Bab 8` | 8 | TERVERIFIKASI | Geometri koordinat: jarak, kemiringan, dan persamaan garis | n garis dari dua titik dan syarat sejajar tegak lurus sudah tuntas di |
| 726 | B4 | Bab 5 [batas] | `Buku 01 Bab 21` | 21 | TERVERIFIKASI | Fungsi rasional: faktor sekutu dan titik lubang terhapuskan | dan titik lubang terhapuskan sebagai perilaku grafik sudah tuntas di |
| 727 | B4 | Bab 6 [batas] | `Buku 01 Bab 15 sampai Bab 16` | 15-16 | TERVERIFIKASI | Trigonometri radian, lingkaran satuan, dan nilai fungsi | Identitas trigonometri yang dipakai sudah tuntas di |
| 728 | B4 | Bab 6 [batas] | `Buku 03 Bab 7` | 7 | TERVERIFIKASI | Limit trigonometri khusus dan syarat radian | di Buku 01 Bab 15 sampai Bab 16 dan limit dasar sinus sudah tuntas di |
| 729 | B4 | Bab 7 [batas] | `Buku 01 Bab 22` | 22 | TERVERIFIKASI | Kurva parametrik dan koordinat kutub dasar | Kurva parametrik sebagai cara menyajikan gerak sudah tuntas di |
| 730 | B4 | Bab 7 [batas] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | sudah tuntas di Buku 01 Bab 22 dan optimasi satu peubah adalah milik |
| 731 | B4 | Bab 8 [batas] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | ungan dan laju perubahan kemiringan untuk analisis kurva adalah milik |
| 732 | B4 | Bab 9 [batas] | `Buku 01 Bab 12` | 12 | TERVERIFIKASI | Relasi bukan fungsi dan uji garis vertikal | Relasi yang bukan fungsi dan uji garis vertikalnya sudah tuntas di |
| 733 | B4 | Bab 9 [batas] | `Buku 02 Bab 1` | 1 | TERVERIFIKASI | Fungsi sebagai kurva bidang: dari pemetaan ke grafik | n fungsi dan uji garis vertikalnya sudah tuntas di Buku 01 Bab 12 dan |
| 734 | B4 | META [Batas cakupan] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | ntas di tempat lain: hasil bagi beda hingga sebagai laju rata-rata di |
| 735 | B4 | META [Batas cakupan] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | rata-rata di Buku 01 Bab 23; limit yang mendasari definisi turunan di |
| 736 | B4 | META [Batas cakupan] | `Buku 05 Bab 3` | 3 | TAK TERVERIFIKASI | penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan) | unan di Buku 03 Bab 2; penerapan turunan pada ekstrem dan optimasi di |
| 737 | B4 | META [Batas cakupan] | `Buku 06 Bab 6` | 6 | TERVERIFIKASI | (tidak ada strukturnya di repo) | dan optimasi di Buku 05 Bab 3; kecekungan kurva dan asimtot formal di |
| 738 | B4 | META [Batas cakupan] | `Buku 06 Bab 8` | 8 | TERVERIFIKASI | (tidak ada strukturnya di repo) | 05 Bab 3; kecekungan kurva dan asimtot formal di Buku 06 Bab 6 sampai |
| 739 | B4 | META [Posisi dalam seri] | `Buku 03` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | al, Buku 04 dari 36. Mengubah penguasaan limit serta kekontinuan pada |
| 740 | B4 | META [Posisi dalam seri] | `Buku 04` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | Kluster 1: Fondasi dan Kalkulus Diferensial, |
| 741 | B4 | META [Posisi dalam seri] | `Buku 05` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | keterampilan menurunkan, dan menjadi prasyarat penerapan turunan pada |
| 742 | B4 | META [Posisi dalam seri] | `Buku 06` | - | TANPA NOMOR BAB | (rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5) | prasyarat penerapan turunan pada Buku 05 beserta analisis kurva pada |
| 743 | B4 | META [Prasyarat] | `Buku 01 Bab 23` | 23 | TERVERIFIKASI | Laju perubahan rata-rata dan hasil bagi beda hingga | 3 Bab 11, kekontinuan pada Buku 03 Bab 9, hasil bagi beda hingga pada |
| 744 | B4 | META [Prasyarat] | `Buku 01 Bab 13` | 13 | TERVERIFIKASI | Operasi aljabar fungsi dan dekomposisi komposisi | sil bagi beda hingga pada Buku 01 Bab 23, serta komposisi fungsi pada |
| 745 | B4 | META [Prasyarat] | `Buku 02 Bab 12` | 12 | TERVERIFIKASI | Komposisi fungsi dan pengulangan komposisi pada grafik | a pada Buku 01 Bab 23, serta komposisi fungsi pada Buku 01 Bab 13 dan |
| 746 | B4 | META [Prasyarat] | `Buku 03 Bab 2` | 2 | TERVERIFIKASI | Definisi epsilon-delta dan urutan kuantornya | Definisi limit dan limit satu sisi pada |
| 747 | B4 | META [Prasyarat] | `Buku 03 Bab 3` | 3 | TERVERIFIKASI | Limit satu sisi dan syarat keterbatasan limit | Definisi limit dan limit satu sisi pada Buku 03 Bab 2 dan |
| 748 | B4 | META [Prasyarat] | `Buku 03 Bab 11` | 11 | TERVERIFIKASI | Hukum aljabar limit dan limit komposisi | u sisi pada Buku 03 Bab 2 dan Buku 03 Bab 3, hukum aljabar limit pada |
| 749 | B4 | META [Prasyarat] | `Buku 03 Bab 9` | 9 | TERVERIFIKASI | Kekontinuan satu titik dan klasifikasi diskontinuitas | u 03 Bab 3, hukum aljabar limit pada Buku 03 Bab 11, kekontinuan pada |

## 7. Rujukan telanjang yang wajib terdaftar (amar A-13)

| Perujuk | Lokasi | Rujukan | Keadaan |
| --- | --- | --- | --- |
| B3 | 4B [Asumsi dan batas] | `Buku 29` | tanpa nomor bab, jadi tidak menggantung menurut Q12 (AMAR_AUDITOR_B03_RONDE1.md baris 3.5); alamatnya tetap tak terverifikasi (P-5) |
| B3 | 4C [Asumsi dan batas] | `Buku 15` | tanpa nomor bab, jadi tidak menggantung menurut Q12 (AMAR_AUDITOR_B03_RONDE1.md baris 3.5); alamatnya tetap tak terverifikasi (P-5) |

Rujukan telanjang lain (tanpa nomor bab) juga terdaftar di bagian 6 dengan status
`TANPA NOMOR BAB`; jumlahnya 70 kejadian.

## 8. Rujukan katalog warisan `berkas X Buku NN`

| Perujuk | Lokasi | Rujukan | Keadaan |
| --- | --- | --- | --- |
| B1 | META [Batas cakupan] | `berkas Trigonometri Buku 13` | berkas katalog warisan 'Trigonometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | META [Batas cakupan] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | META [Batas cakupan] | `berkas Aljabar Buku 04` | berkas katalog warisan 'Aljabar' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | Bab 9 [batas] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | 9D [Asumsi dan batas] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | 9E [Keterkaitan] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | Bab 10 [batas] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | 10A [Asumsi dan batas] | `berkas Geometri Buku 07` | berkas katalog warisan 'Geometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | 11A [Keterkaitan] | `berkas Aljabar Buku 04` | berkas katalog warisan 'Aljabar' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | 14D [Keterkaitan] | `berkas Trigonometri Buku 19` | berkas katalog warisan 'Trigonometri' tidak ada di repo; tak terverifikasi (P-5) |
| B1 | Bab 15 [batas] | `berkas Trigonometri Buku 13` | berkas katalog warisan 'Trigonometri' tidak ada di repo; tak terverifikasi (P-5) |

Bentuk ini warisan katalog lama yang satu berkasnya memuat banyak buku. Putusan Operator
atas perkara P-1 (2026-10-17, opsi A) sudah mengalihkan rujukan identitas trigonometri ke
`Buku 01 Bab 15 sampai Bab 16`; yang tersisa di tabel ini adalah topik yang pemiliknya
tidak dapat diverifikasi dari repo, jadi nomornya tidak diubah dan tidak dikarang.

