# Buku 33 — Aproksimasi Numerik dalam Kalkulus

**Catatan:** Batas: metode numerik untuk limit, turunan, dan integral beserta analisis galatnya; Newton-Raphson menjadi milik Buku 08, deret sebagai aproksimasi menjadi milik Buku 32, implementasi komputer menjadi milik cabang Ilmu Komputer.

# DAFTAR BAB BUKU 33

<details>
<summary><strong>Bab 1: Pengantar Metode Numerik dan Klasifikasi Galat</strong></summary>

**Catatan:** Bab ini membedakan galat pembulatan, galat pemotongan (truncation), dan galat model sebagai dasar menilai metode.

</details>

<details>
<summary><strong>Bab 2: Pendekatan Akar Persamaan: Metode Sekan</strong></summary>

**Catatan:** Bab ini menaksir akar melalui garis sekan bertahap dengan prosedur iterasi yang terukur.

</details>

<details>
<summary><strong>Bab 3: Pendekatan Akar Persamaan: Metode Newton-Raphson</strong></summary>

**Catatan:** Bab ini memakai garis singgung untuk mendekati akar beserta syarat keberhasilannya.

</details>

<details>
<summary><strong>Bab 4: Metode Titik Tetap dan Kajiannya secara Numerik</strong></summary>

**Catatan:** Bab ini mengubah persamaan menjadi iterasi titik tetap dan mengamati perilaku konvergennya secara numerik.

</details>

<details>
<summary><strong>Bab 5: Perbandingan Cepat-Lambat dan Kegagalan Metode Akar</strong></summary>

**Catatan:** Bab ini membandingkan tiga metode akar pada soal yang sama termasuk kasus kegagalannya.

</details>

<details>
<summary><strong>Bab 6: Pendekatan Integral: Aturan Trapesium dan Jumlah Riemann</strong></summary>

**Catatan:** Bab ini menaksir integral dengan pelat trapesium bertingkat beserta penulisan batasnya. Batas: aturan di sini satu dimensi; kuadratur multidimensi bukan bagian bab ini.

</details>

<details>
<summary><strong>Bab 7: Aturan Simpson dan Ketepatannya</strong></summary>

**Catatan:** Bab ini memakai parabola penaksir untuk meningkatkan ketepatan integrasi numerik.

</details>

<details>
<summary><strong>Bab 8: Galat Pembulatan dan Galat Pemotongan dalam Integrasi</strong></summary>

**Catatan:** Bab ini membatasi galat hasil integrasi numerik dari dua sumber utamanya.

</details>

<details>
<summary><strong>Bab 9: Pendekatan Turunan melalui Selisih Terhingga</strong></summary>

**Catatan:** Bab ini menurunkan formula turunan maju, mundur, dan tengah dari definisi limit.

</details>

<details>
<summary><strong>Bab 10: Analisis Langkah dan Galat Pendekatan Turunan</strong></summary>

**Catatan:** Bab ini menganalisis pengaruh besar langkah h terhadap ketepatan dan kestabilan hasil turunan.

</details>

<details>
<summary><strong>Bab 11: Interpolasi Polinomial sebagai Penaksir Nilai</strong></summary>

**Catatan:** Bab ini membangun polinomial penaksir dari sejumlah titik data lalu memakainya menilai titik lain.

</details>

<details>
<summary><strong>Bab 12: Penyelesaian Numerik PDB Orde Satu (Pendahuluan Euler)</strong></summary>

**Catatan:** Bab ini menjalankan metode Euler sebagai pengantar, dengan formulasi model PDBnya di Buku 35. Bab ini menerima definisi PDB y′ = f(t, y) dengan kondisi awal y(t₀) = y₀ secara lokal lebih dulu — atau menuntut Buku 35 Bab 1 dan Bab 5 dibaca lebih dahulu — sehingga formulasi nilai awal tidak disyaratkan sudah dikuasai.

</details>

<details>
<summary><strong>Bab 13: Kestabilan, Divergensi, dan Pengendalian Iterasi</strong></summary>

**Catatan:** Bab ini mengamati kapan iterasi menyeret ke solusi dan kapan ia menyebar tanpa kendali.

</details>

<details>
<summary><strong>Bab 14: Propagasi Galat dalam Rangkaian Perhitungan</strong></summary>

**Catatan:** Bab ini menganalisis akumulasi galat dari satu langkah ke langkah berikutnya. Batas: galat di sini akumulasi antar-langkah algoritme dan floating point, bukan sisa Taylor fungsi.

</details>

<details>
<summary><strong>Bab 15: Kapan Metode Analitik Lebih Baik daripada Numerik</strong></summary>

**Catatan:** Bab ini menyusun kriteria memilih penyelesaian eksak, aproksimasi, atau komputasi numerik.

</details>

<details>
<summary><strong>Bab 16: Latihan Terpadu Pendekatan Akar dan Integral</strong></summary>

**Catatan:** Bab ini menggabungkan metode akar dan integrasi numerik dalam satu rangkaian latihan.

</details>

<details>
<summary><strong>Bab 17: Latihan Terpadu Turunan dan Interpolasi</strong></summary>

**Catatan:** Bab ini melatih pendekatan turunan dan penaksiran nilai dari data dalam satu rangkaian.

</details>

<details>
<summary><strong>Bab 18: Kesalahan Umum dalam Komputasi Numerik</strong></summary>

**Catatan:** Bab ini menghimpun kesalahan seperti langkah terlalu besar, iterasi tanpa batas, dan pembulatan berantai.

</details>

<details>
<summary><strong>Bab 19: Tinjauan Metode dan Galat dalam Satu Peta</strong></summary>

**Catatan:** Bab ini merangkum seluruh metode beserta klasifikasi galat dan syarat konvergennya. Perluasan terotorisasi: bab ini juga menampung metode gradien menurun dan menaik beserta laju belajar, kondisi penghentian, serta klasifikasi galatnya, sehingga delegasi Buku 05 Bab 18 dan Buku 18 Bab 15 ke sini terpenuhi.

</details>

<details>
<summary><strong>Bab 20: Latihan Aplikasi Lintas Topik: Metode dan Langkah Numerik</strong></summary>

**Catatan:** Bab ini menyajikan soal yang menuntut pemilihan metode dan langkah yang paling efisien. Paket tugas: satu masalah dengan pilihan akar versus kuadratur beserta toleransi galat yang dinyatakan, dan hasil berupa perbandingan galat kedua metode.

</details>

<details>
<summary><strong>Bab 21: Studi Kasus: Memilih Metode dan Langkah untuk Ketepatan Tertentu</strong></summary>

**Catatan:** Bab ini menuntun pemilihan metode memenuhi toleransi galat yang ditentukan. Spesifikasi: satu model dengan rentang parameter, metode numerik dan langkahnya, serta hasil beserta galatnya.

</details>

<details>
<summary><strong>Bab 22: Verifikasi Hasil Numerik terhadap Penyelesaian Eksak Sederhana</strong></summary>

**Catatan:** Bab ini memeriksa hasil numerik pada kasus yang nilainya eksak diketahui sebagai kalibrasi kepercayaan.

</details>
