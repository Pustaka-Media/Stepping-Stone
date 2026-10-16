# STATUS FIELD KATALOG CALCULUS

Diukur oleh `ukur_status_katalog.py` pada 2026-10-16 atas berkas yang benar-benar
ada di disk. Bangkitkan ulang dengan:

    python3 ukur_status_katalog.py

Kolom **Brief** dan **Catatan** diambil dari SPEC bila buku itu punya spec, karena
spec adalah sumber kebenaran bagi perintah `run`; bila tidak ada spec, angkanya
diambil dari berkas target itu sendiri. Kolom E/W/I selalu hasil validasi atas
BERKAS TARGET. Perbedaan keduanya berarti isi sudah dibangun tetapi belum dapat
dirender ke target, sebab `run` bersifat semua-atau-tidak-sama-sekali.

Jumlah berkas per-buku ditemukan: **36**

| Buku | Kluster | Judul | Bab | Subbab | Brief | Cat. bab | Cat. sub | Spec | E/W/I | Keadaan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | Fondasi dan Kalkulus Diferensial | Prasyarat Kalkulus: Fungsi, Aljabar, dan Geometri Analitik | 24 | 120 | 1200/1200 | 24/24 | 120/120 | calc_b1 | 0/0/125 | LENGKAP di spec |
| 02 | Fondasi dan Kalkulus Diferensial | Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi | 0 | 0 | 200/1100 | 0/22 | 0/110 | calc_b2 | 0/1/0 | SEBAGIAN di spec |
| 03 | Fondasi dan Kalkulus Diferensial | Limit dan Kekontinuan | 17 | 85 | 850/850 | 17/17 | 85/85 | calc_b3 | 0/0/155 | LENGKAP di spec |
| 04 | Fondasi dan Kalkulus Diferensial | Turunan dan Aturan Diferensiasi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 05 | Fondasi dan Kalkulus Diferensial | Aplikasi Turunan dalam Optimasi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 06 | Fondasi dan Kalkulus Diferensial | Analisis Kualitatif Fungsi: Monotonisitas, Ekstrem, dan Asimtot | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 07 | Fondasi dan Kalkulus Diferensial | Diferensiasi Implisit dan Fungsi Invers | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 08 | Fondasi dan Kalkulus Diferensial | Aproksimasi Linear dan Teorema Nilai Rata-Rata | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 09 | Kalkulus Integral | Integral Tak Tentu dan Antiturunan | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 10 | Kalkulus Integral | Integral Tentu dan Teorema Dasar Kalkulus | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 11 | Kalkulus Integral | Teknik Integrasi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 12 | Kalkulus Integral | Integral Tak Wajar | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 13 | Kalkulus Integral | Aplikasi Integral pada Luas, Volume, dan Panjang Kurva | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 14 | Kalkulus Integral | Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 15 | Kalkulus Multivariabel | Fungsi Multivariabel dan Geometri Ruang | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 16 | Kalkulus Multivariabel | Turunan Parsial dan Diferensial Total | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 17 | Kalkulus Multivariabel | Gradien, Turunan Berarah, dan Bidang Singgung | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 18 | Kalkulus Multivariabel | Optimasi Multivariabel dan Pengali Lagrange | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 19 | Kalkulus Multivariabel | Integral Lipat Dua dan Tiga | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 20 | Kalkulus Multivariabel | Koordinat Polar, Silinder, dan Bola dalam Integrasi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 21 | Kalkulus Multivariabel | Integral Garis dan Integral Permukaan | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 22 | Kalkulus Vektor | Medan Vektor, Divergensi, dan Curl | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 23 | Kalkulus Vektor | Teorema Green dan Penerapannya | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 24 | Kalkulus Vektor | Teorema Stokes | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 25 | Kalkulus Vektor | Teorema Divergensi Gauss | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 26 | Barisan, Deret, dan Aproksimasi | Barisan dan Kekonvergenan | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 27 | Barisan, Deret, dan Aproksimasi | Deret Tak Hingga dan Uji Konvergensi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 28 | Barisan, Deret, dan Aproksimasi | Deret Pangkat dan Deret Taylor | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 29 | Barisan, Deret, dan Aproksimasi | Aproksimasi Numerik dalam Kalkulus | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 30 | Kalkulus Terapan dan Lanjutan | Pengantar Persamaan Diferensial Biasa: Formulasi dan Model Dasar | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 31 | Kalkulus Terapan dan Lanjutan | Persamaan Diferensial Orde Tinggi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 32 | Kalkulus Terapan dan Lanjutan | Pengantar Sistem Persamaan Diferensial: Formulasi dan Model Multivariabel | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 33 | Kalkulus Terapan dan Lanjutan | Kalkulus Variasi | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 34 | Kalkulus Terapan dan Lanjutan | Kalkulus Fraksional | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 35 | Kalkulus Terapan dan Lanjutan | Analisis Real untuk Kalkulus | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |
| 36 | Kalkulus Terapan dan Lanjutan | Pemodelan Matematika dengan Kalkulus | 0 | 0 | 0/0 | 0/0 | 0/0 | - | 0/1/0 | KERANGKA KOSONG |

## Jumlah seluruh katalog Calculus

Dua jumlah dilaporkan dan tidak boleh dicampur, sebab sebuah buku dapat sudah
dibangun di spec tetapi belum terrender ke berkas target.

**Sudah dibangun, termasuk yang belum terrender ke target**

- Bab: **63**; subbab: **315**
- Field Brief terisi: **2250** dari 3150 yang tersedia pada struktur yang sudah ada
- Catatan bab terisi: **41**; Catatan subbab terisi: **205**

**Benar-benar ada pada berkas target di folder Calculus**

- Bab: **41**; subbab: **205**
- Field Brief terisi: **2050** dari 2050
- Catatan bab terisi: **41**; Catatan subbab terisi: **205**
- Validasi 36 berkas target: **0 ERROR, 34 WARN, 280 INFO**

Selisih **200 field** sudah dibangun di spec tetapi belum terrender ke
target, dan seluruhnya milik Buku 02 (200 field pada `calc_b2.json`),
karena `pipeline.run` bersifat semua-atau-tidak-sama-sekali: selama spec sebuah
buku masih memuat ERROR, berkas target buku itu tidak ditulis sama sekali.

## Di luar folder Calculus, untuk kelengkapan

- `Aljabar.md`: 24 buku, 360 bab, 1802 subbab, 18020/18020 field Brief, Catatan bab 0, Catatan subbab 0, validasi 0/2162/0, 36854 baris, sha256 e88bcd307274632d. Dilindungi Operator dari penghapusan.
- `Calculus.md`: SUDAH DIHAPUS atas perintah Operator 2026-10-16.

