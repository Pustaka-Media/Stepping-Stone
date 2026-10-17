# Buku 17 — Gradien, Turunan Berarah, dan Bidang Singgung

**Catatan:** Batas: gradien, turunan berarah, bidang singgung dan normal, serta hampiran linear permukaan; optimasi berbasis gradien menjadi milik Buku 18, medan vektor beserta operasinya menjadi milik Buku 22–23.

# DAFTAR BAB BUKU 17

<details>
<summary><strong>Bab 1: Gradien: Definisi, Notasi, dan Pembacaan</strong></summary>

**Catatan:** Bab ini mendefinisikan gradien sebagai kumpulan turunan parsial dan melatih membacanya sebagai vektor laju. Seluruh pernyataan dibatasi pada fungsi yang terdiferensialkan. Bab ini dimulai dengan modul vektor dasar — dot product, norma, dan vektor arah — tanpa mengandaikan pembaca sudah membaca Buku 22.

</details>

<details>
<summary><strong>Bab 2: Gradien sebagai Arah Kenaikan Tercepat</strong></summary>

**Catatan:** Bab ini menunjukkan bahwa gradien menunjuk arah peningkatan nilai fungsi paling curam. Arah maksimum dinyatakan sebagai ∇f dibagi ‖∇f‖ dan hanya bila ∇f ≠ 0.

</details>

<details>
<summary><strong>Bab 3: Turunan Berarah dan Hubungannya dengan Gradien</strong></summary>

**Catatan:** Bab ini menghitung laju perubahan sepanjang arah sembarang melalui kali titik gradien dengan vektor arah. Hubungan ini memakai vektor arah satuan, sehingga D_u f = ∇f · u dengan ‖u‖ = 1. Perkalian titik yang dipakai didefinisikan pada modul vektor dasar di awal jalur, bukan dari buku vektor yang belum tentu sudah dibaca.

</details>

<details>
<summary><strong>Bab 4: Turunan Berarah Nol, Gradien Nol, dan Kondisi Stasioner</strong></summary>

**Catatan:** Bab ini menetapkan bahwa turunan berarah nol pada semua arah bersyarat gradien nol. Bab ini menginterpretasikan gradien nol sebagai kandidat puncak, lembah, atau bidang datar permukaan. Latihan lawan contoh gradien nol tetapi bukan ekstrem disisakan sebagai subbagian bab ini. Syaratnya fungsi terdiferensialkan pada titik itu.

</details>

<details>
<summary><strong>Bab 5: Bidang Singgung Permukaan Grafik dan Persamaannya</strong></summary>

**Catatan:** Bab ini menyusun persamaan bidang singgung permukaan z = f(x, y) dari turunan parsial di titik tersebut.

</details>

<details>
<summary><strong>Bab 6: Bidang Singgung pada Permukaan Implisit</strong></summary>

**Catatan:** Bab ini memperoleh bidang singgung permukaan F(x, y, z) = 0 memakai tiga turunan parsialnya. Rumus normal ini hanya menjamin garis normal bila ∇F ≠ 0; pada titik dengan ∇F = 0 permukaan bisa singular.

</details>

<details>
<summary><strong>Bab 7: Pendekatan Linear Permukaan dan Perkiraan Nilai</strong></summary>

**Catatan:** Bab ini memakai bidang singgung sebagai alat memperkirakan nilai fungsi di sekitar titik kerja. Bab ini membangun linearisasi permukaan sebagai dasar perkiraan nilai.

</details>

<details>
<summary><strong>Bab 8: Vektor Normal Permukaan dan Garis Normal Tegak</strong></summary>

**Catatan:** Bab ini membentuk vektor normal dari turunan parsial lalu menuliskan garis normal tegak permukaan. Bentuk vektor normal ini dibatasi pada permukaan non-singular tempat ∇F ≠ 0.

</details>

<details>
<summary><strong>Bab 9: Turunan Berarah pada Fungsi Tiga Peubah</strong></summary>

**Catatan:** Bab ini memperluas konsep turunan berarah ke ruang tiga dimensi dengan gradien tiga komponen.

</details>

<details>
<summary><strong>Bab 10: Aplikasi Turunan Berarah dalam Fisika dan Ekonomi</strong></summary>

**Catatan:** Bab ini menerapkan turunan berarah pada medan suhu, potensial, dan fungsi biaya multiinput.

</details>

<details>
<summary><strong>Bab 11: Kesalahan Umum Gradien, Turunan Berarah, dan Bidang Singgung</strong></summary>

**Catatan:** Bab ini menghimpun kesalahan seperti memakai vektor arah tak ternormalisasi dan tertukarnya komponen.

</details>

<details>
<summary><strong>Bab 12: Latihan Terpadu Gradien dan Bidang Singgung</strong></summary>

**Catatan:** Bab ini menggabungkan perhitungan gradien, berarah, dan singgung dalam satu kumpulan soal.

</details>

<details>
<summary><strong>Bab 13: Gradien sebagai Jalan Menuju Optimasi Multivariabel</strong></summary>

**Catatan:** Bab ini menyiapkan gagasan gradien nol sebagai syarat awal optimasi yang dibahas di Buku 18.

</details>

<details>
<summary><strong>Bab 14: Estimasi Nilai Permukaan di Sekitar Titik Kerja</strong></summary>

**Catatan:** Bab ini melatih memperkirakan nilai permukaan pada titik dekat dengan galat yang wajar. Batas: perkiraan nilai di sini dibatasi sisa dengan Hessian pada domain tertentu sehingga galatnya terukur, dengan linearisasi dasar dibangun di Bab 7.

</details>

<details>
<summary><strong>Bab 15: Verifikasi Hasil dengan Pemeriksaan Dimensi dan Tanda</strong></summary>

**Catatan:** Bab ini memeriksa hasil gradien dan bidang singgung melalui satuan, tanda, dan koherensi geometris.

</details>

<details>
<summary><strong>Bab 16: Tinjauan Terpadu Gradien, Berarah, Singgung, dan Normal</strong></summary>

**Catatan:** Bab ini merangkum empat alat utama beserta gambar geometris masing-masing.

</details>

<details>
<summary><strong>Bab 17: Latihan Aplikasi Lintas Topik: Gradien, Singgung, dan Normal Permukaan</strong></summary>

**Catatan:** Bab ini menyajikan soal yang menuntut pemilihan cepat antara gradien, berarah, singgung, dan normal.

</details>

<details>
<summary><strong>Bab 18: Studi Kasus: Menganalisis Permukaan Model di Titik Penting</strong></summary>

**Catatan:** Bab ini menuntun analisis lengkap permukaan model pada titik-titik yang khas dan bermakna. Spesifikasi kasus: suhu pada permukaan paraboloid beserta nilai pada titik-titik titik yang diperiksa.

</details>

