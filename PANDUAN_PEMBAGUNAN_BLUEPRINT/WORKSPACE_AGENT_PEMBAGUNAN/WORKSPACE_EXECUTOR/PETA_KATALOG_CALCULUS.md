# Peta Katalog Calculus

Rekaman inventaris yang dibangkitkan oleh `rekam_peta_katalog.py`.
Berkas ini merekam isi yang pada saat pembangkitan HANYA ada di
`BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md`, supaya keputusan
menghapus berkas itu tidak menghilangkan data katalog warisan `origin/main`.

Berkas ini bukan blueprint dan bukan berkas target. Ia tidak pernah dipakai
sebagai masukan `blueprint_tools run`. Isinya dibangkitkan ulang dari sumber,
jadi tidak boleh disunting tangan.

## Sumber

| butir | nilai |
| --- | --- |
| berkas | `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus.md` |
| ukuran | 259,503 karakter, 2582 baris |
| sha256 | `59218501afbb20226723191311e6904746f8efb2b792adfcb364123496e0262b` |
| judul berkas | 'Calculus' |
| segmen buku | 36 |

## Header berkas

Header `Calculus.md` hanya empat baris dan tidak memuat tabel judul:

```
# Calculus

## DAFTAR JUDUL EBOOK

```

## Peta kluster

Teks berikut berada di celah antara header dan segmen pertama. Ia komentar
HTML, bukan bagian segmen buku mana pun, dan hanya ada di berkas ini:

```
<!-- Peta kluster katalog 36 judul: Kluster 1 Fondasi dan Kalkulus Diferensial = Buku 01-08; Kluster 2 Kalkulus Integral = Buku 09-14; Kluster 3 Kalkulus Multivariabel = Buku 15-21; Kluster 4 Kalkulus Vektor = Buku 22-25; Kluster 5 Barisan, Deret, dan Aproksimasi = Buku 26-29; Kluster 6 Kalkulus Terapan dan Lanjutan = Buku 30-36. Peta ini dipindahkan dari heading tingkat-2 ke komentar sesuai Pasal 3A; rincian per buku dicatat pada metadata Posisi dalam seri. -->
```

Kluster pada disk, dibaca dari nama subfolder tempat berkas per-buku berada:

| kluster | buku |
| --- | --- |
| 01. Fondasi dan Kalkulus Diferensial | 01 sampai 08 (8 berkas) |
| 02. Kalkulus Integral | 09 sampai 14 (6 berkas) |
| 03. Kalkulus Multivariabel | 15 sampai 21 (7 berkas) |
| 04. Kalkulus Vektor | 22 sampai 25 (4 berkas) |
| 05. Barisan, Deret, dan Aproksimasi | 26 sampai 29 (4 berkas) |
| 06. Kalkulus Terapan dan Lanjutan | 30 sampai 36 (7 berkas) |

## Inventaris per buku

Kolom `Fokus` adalah baris `**Fokus:**` milik segmen di `Calculus.md`.
Kolom `keadaan` menjelaskan apakah isi segmen itu sudah tertampung di
berkas per-buku yang sepadan.

| buku | judul | Fokus | berkas per-buku | baris | keadaan |
| --- | --- | --- | --- | --- | --- |
| 01 | Prasyarat Kalkulus: Fungsi, Aljabar, dan Geometri Analitik | Fondasi aritmetika real, pertidaksamaan interval dan analisis tanda, manipulasi aljabar polinomial dan pecahan rasional, geometri analitik garis dan kurva kuadrat, konsep pemetaan fungsi real, simetri, trigonometri analitik radian, fungsi transenden, kurva berparameter dan koordinat kutub, serta jembatan beda hingga menuju kalkulus. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 01.md` | 2336 | LENGKAP, byte-per-byte identik |
| 02 | Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi | representasi fungsi, pembacaan grafik, dan transformasi. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 02.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 03 | Limit dan Kekontinuan | konsep limit, kekontinuan, dan penerapannya. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md` | 5 | HILANG, baris Fokus hanya ada di Calculus.md |
| 04 | Turunan dan Aturan Diferensiasi | konsep turunan beserta aturan diferensiasi utama. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 04.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 05 | Aplikasi Turunan dalam Optimasi | masalah maksimum-minimum dan optimasi menggunakan turunan. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 05.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 06 | Analisis Kualitatif Fungsi: Monotonisitas, Ekstrem, dan Asimtot | analisis interval, titik kritis, kecekungan, dan sketsa grafik. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 06.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 07 | Diferensiasi Implisit dan Fungsi Invers | diferensiasi implisit serta turunan fungsi invers. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 07.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 08 | Aproksimasi Linear dan Teorema Nilai Rata-Rata | aproksimasi lokal dan penggunaan teorema nilai rata-rata. | `01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 08.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 09 | Integral Tak Tentu dan Antiturunan | antiturunan dan integral tak tentu. | `02. Kalkulus Integral/Blueprint Buku 09.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 10 | Integral Tentu dan Teorema Dasar Kalkulus | integral tentu serta hubungan diferensiasi dan integrasi. | `02. Kalkulus Integral/Blueprint Buku 10.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 11 | Teknik Integrasi | metode substitusi, integrasi parsial, dan teknik integrasi lain. | `02. Kalkulus Integral/Blueprint Buku 11.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 12 | Integral Tak Wajar | integral dengan batas tak hingga atau integran tak terbatas. | `02. Kalkulus Integral/Blueprint Buku 12.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 13 | Aplikasi Integral pada Luas, Volume, dan Panjang Kurva | luas daerah, volume benda putar, dan panjang kurva. | `02. Kalkulus Integral/Blueprint Buku 13.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 14 | Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata | aplikasi integral pada kerja, massa, dan nilai rata-rata. | `02. Kalkulus Integral/Blueprint Buku 14.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 15 | Fungsi Multivariabel dan Geometri Ruang | fungsi beberapa variabel dan geometri dalam ruang. | `03. Kalkulus Multivariabel/Blueprint Buku 15.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 16 | Turunan Parsial dan Diferensial Total | turunan parsial, diferensial, dan pendekatan perubahan total. | `03. Kalkulus Multivariabel/Blueprint Buku 16.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 17 | Gradien, Turunan Berarah, dan Bidang Singgung | gradien, arah perubahan maksimum, dan bidang singgung. | `03. Kalkulus Multivariabel/Blueprint Buku 17.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 18 | Optimasi Multivariabel dan Pengali Lagrange | optimasi dengan beberapa variabel dan pengali Lagrange. | `03. Kalkulus Multivariabel/Blueprint Buku 18.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 19 | Integral Lipat Dua dan Tiga | integrasi pada daerah dua dimensi dan tiga dimensi. | `03. Kalkulus Multivariabel/Blueprint Buku 19.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 20 | Koordinat Polar, Silinder, dan Bola dalam Integrasi | pemilihan koordinat untuk menyederhanakan integral lipat. | `03. Kalkulus Multivariabel/Blueprint Buku 20.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 21 | Integral Garis dan Integral Permukaan | integral sepanjang kurva dan pada permukaan. | `03. Kalkulus Multivariabel/Blueprint Buku 21.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 22 | Medan Vektor, Divergensi, dan Curl | medan vektor dan operator diferensial utama. | `04. Kalkulus Vektor/Blueprint Buku 22.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 23 | Teorema Green dan Penerapannya | hubungan integral garis dengan integral ganda melalui Teorema Green. | `04. Kalkulus Vektor/Blueprint Buku 23.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 24 | Teorema Stokes | hubungan integral garis dan integral permukaan melalui Teorema Stokes. | `04. Kalkulus Vektor/Blueprint Buku 24.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 25 | Teorema Divergensi Gauss | fluks medan vektor dan Teorema Divergensi Gauss. | `04. Kalkulus Vektor/Blueprint Buku 25.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 26 | Barisan dan Kekonvergenan | barisan, limit barisan, dan kriteria kekonvergenan. | `05. Barisan, Deret, dan Aproksimasi/Blueprint Buku 26.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 27 | Deret Tak Hingga dan Uji Konvergensi | deret tak hingga dan pengujian konvergensi. | `05. Barisan, Deret, dan Aproksimasi/Blueprint Buku 27.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 28 | Deret Pangkat dan Deret Taylor | deret pangkat serta representasi Taylor. | `05. Barisan, Deret, dan Aproksimasi/Blueprint Buku 28.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 29 | Aproksimasi Numerik dalam Kalkulus | metode numerik untuk menghampiri nilai dan integral. | `05. Barisan, Deret, dan Aproksimasi/Blueprint Buku 29.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 30 | Pengantar Persamaan Diferensial Biasa: Formulasi dan Model Dasar | model persamaan diferensial orde satu dan metode penyelesaian dasar. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 30.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 31 | Persamaan Diferensial Orde Tinggi | persamaan diferensial orde tinggi dan penerapannya. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 31.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 32 | Pengantar Sistem Persamaan Diferensial: Formulasi dan Model Multivariabel | sistem persamaan diferensial dan dinamika solusi. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 32.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 33 | Kalkulus Variasi | optimasi fungsional dan prinsip variasional. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 33.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 34 | Kalkulus Fraksional | konsep serta penerapan kalkulus berorde nonbilangan bulat. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 34.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 35 | Analisis Real untuk Kalkulus | landasan analisis real yang memperketat konsep kalkulus. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 35.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |
| 36 | Pemodelan Matematika dengan Kalkulus | penerjemahan masalah nyata menjadi model matematis berbasis kalkulus. | `06. Kalkulus Terapan dan Lanjutan/Blueprint Buku 36.md` | 2 | HILANG, baris Fokus hanya ada di Calculus.md |

## Ringkasan

- segmen LENGKAP di berkas per-buku : 1
- segmen yang isinya hanya di sini   : 35
- baris Fokus unik                   : 35

## Mengapa rintisan tidak dapat dipindahkan lewat perkakas

Diukur dengan `run --dry-run` atas spec uji di `/tmp` (1 buku, 0 bab,
meta kosong), hasilnya:

```
[ERROR] Buku 02 META Fokus: belum diisi
[ERROR] Buku 02 META Tujuan buku: belum diisi
[ERROR] Buku 02 META Cakupan: belum diisi
[ERROR] Buku 02 META Batas cakupan: belum diisi
[ERROR] Buku 02: jumlah bab 0 di bawah minimum 15 (Pasal 6)
DITOLAK: spec memiliki 5 kesalahan. Berkas tidak ditulis.
```

Jadi satu-satunya jalur tulis resmi menolak buku rintisan, sedangkan
menulis Markdown tangan ke berkas target terlarang. Konsekuensinya baris
Fokus Buku 02 sampai 36 tidak dapat dipindahkan ke berkas per-buku sebelum
buku yang bersangkutan benar-benar dibangun (minimum 15 bab per Pasal 6).

## Keterlacakan

Rintisan Buku 02-36 berasal dari katalog `origin/main`. Pada merge-base
`af9a8e6` dan pada `origin/main`, `Calculus.md` berukuran 269 baris dengan
sha256 `51204ad1f6ef9c16...` dan header lama `# Daftar Judul Ebook: Calculus`.
Berkas di HEAD berukuran 2.581 baris karena `pipeline.run` MELEBUR: ia
membaca target yang ada lalu `splice_book` per buku, sehingga segmen buku
lain tidak tersentuh. Buku 01 ditulis penuh pada commit `809efc9`.

Riwayat git tetap menyimpan kedua keadaan itu, jadi penghapusan dapat
dipulihkan. Yang tidak dapat dipulihkan adalah penghapusan sebelum
keadaan terakhir di-commit.

