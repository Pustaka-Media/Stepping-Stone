# Buku 06 — Analisis Kualitatif Fungsi: Monotonisitas, Ekstrem, dan Asimtot

**Catatan:** Batas: membaca perilaku fungsi dari hasil turunan — kemonotonan, klasifikasi ekstrem, kelengkungkan, dan asimtot — tanpa masalah optimasi terapan; prosedur optimasi dan laju tersambung menjadi milik Buku 05.

# DAFTAR BAB BUKU 06

<details>
<summary><strong>Bab 1: Pengantar Analisis Kualitatif Fungsi dan Kerangka Sketsa</strong></summary>

**Catatan:** Bab ini memperkenalkan analisis kualitatif sebagai kegiatan membaca sifat-sifat fungsi (kemonotonan, ekstrem, kecekungan, dan asimtot) tanpa menghitung nilai tunggal, serta menetapkan kerangka lima langkah penyusunan sketsa grafik yang dipakai pada seluruh buku.

</details>

<details>
<summary><strong>Bab 2: Pembuat Nol, Akar Polinomial, dan Interval Tanda</strong></summary>

**Catatan:** Bab ini menganalisis akar polinomial sebagai pembuat nol grafik, membangun tabel tanda, dan menentukan interval-domain yang dikecualikan, sesuai rujukan silang dari Buku 03 dan Buku 04.

</details>

<details>
<summary><strong>Bab 3: Kemonotonan dan Uji Turunan Pertama</strong></summary>

**Catatan:** Bab ini menentukan interval kenaikan dan penurunan suatu fungsi melalui analisis tanda turunan pertama, memakai teknik partisi dan nilai uji yang menjadi dasar pembacaan arah perubahan grafik. Uji turunan dipakai sebagai alat baca-tanda prasyarat, bukan derivasi ulang, karena penyelesaian optimasi objektif menjadi milik Buku 05.

</details>

<details>
<summary><strong>Bab 4: Ekstrem Lokal, Titik Belok, dan Uji Turunan Kedua</strong></summary>

**Catatan:** Bab ini menentukan titik puncak dan lembah dengan uji turunan pertama maupun kedua, mengklasifikasikan titik belok, serta memeriksa bentuk kurva dari persamaannya. Batas: penilaian optimalitas pada model tetap di Buku 05; bab ini menggarap pembacaan bentuk kurva.

</details>

<details>
<summary><strong>Bab 5: Sketsa Kurva dan Rentang Fungsi</strong></summary>

**Catatan:** Bab ini merangkum seluruh alat kualitatif menjadi sketsa kurva lengkap, menentukan rentang fungsi lewat pembacaan grafik dan perilaku ujung, serta menghitung banyaknya akar real sebagai penentu bentuk grafik.

</details>

<details>
<summary><strong>Bab 6: Asimtot Datar dan Analisis Limit di Titik</strong></summary>

**Catatan:** Bab ini menetapkan asimtot datar melalui limit f(x) ketika x menuju tak hingga positif maupun negatif beserta tafsir fungsi yang mendekati garis y = L, sedangkan lubang dan titik pengecualian bukan asimtot dan tidak digarap di sini.

</details>

<details>
<summary><strong>Bab 7: Asimtot Miring dan Pendekatan Garis Bantu</strong></summary>

**Catatan:** Bab ini menetapkan secara formal pendekatan nilai fungsi terhadap sebuah garis bantu, termasuk analisis perilaku cabang kurva (seperti hiperbola) yang mendekati garis bantu.

</details>

<details>
<summary><strong>Bab 8: Asimtot Tegak dan Perilaku Ujung Kurva</strong></summary>

**Catatan:** Bab ini menangani limit tak hingga ketika x mendekati sebuah titik dari kiri atau kanan sehingga terbentuk asimtot tegak berupa garis x = a, lalu membaca fungsi yang meledak di ujung selang dan menentukan nilai ujung secara formal lewat limit.

</details>

<details>
<summary><strong>Bab 9: Kemonotonan Fungsi Non-Polinomial (Nilai Mutlak dan Pangkat Pecah)</strong></summary>

**Catatan:** Bab ini menguji kemonotonan fungsi non-polinomial seperti nilai mutlak dan pangkat pecah, termasuk penanganan perilaku di titik nol yang memerlukan pemeriksaan terpisah.

</details>

<details>
<summary><strong>Bab 10: Ekstrem Fungsi Trigonometri dan Periodik</strong></summary>

**Catatan:** Bab ini menganalisis ekstrem dan kemonotonan fungsi trigonometri serta fungsi periodik dengan membatasi pemeriksaan pada satu periode penuh.

</details>

<details>
<summary><strong>Bab 11: Ekstrem Fungsi Eksponensial, Logaritmik, dan Komposisi</strong></summary>

**Catatan:** Bab ini menganalisis ekstrem fungsi eksponensial, logaritmik, dan fungsi majemuk, dengan penekanan pada domain dan rantai komposisi.

</details>

<details>
<summary><strong>Bab 12: Kekonkavan Fungsi Aljabar dan Transenden serta Titik Belok Lanjutan</strong></summary>

**Catatan:** Bab ini menganalisis kecekungan dan titik belok pada fungsi aljabar rasional serta fungsi transenden — eksponensial, logaritmik, trigonometri — melalui turunan kedua.

</details>

<details>
<summary><strong>Bab 13: Analisis Perbandingan Pertumbuhan Fungsi</strong></summary>

**Catatan:** Bab ini membandingkan laju pertumbuhan fungsi melalui limit hasil bagi, memakai hukum pangkat dan perilaku ujung sebagai dasar penamaan asimtot.

</details>

<details>
<summary><strong>Bab 14: Analisis Kualitatif Fungsi Rasional Lengkap</strong></summary>

**Catatan:** Bab ini menyusun analisis kualitatif lengkap fungsi rasional: pembuat nol pembilang dan penyebut, lubang, asimtot, kemonotonan, kecekungan, dan sketsa akhir.

</details>

<details>
<summary><strong>Bab 15: Analisis Kualitatif untuk Persamaan Implisit</strong></summary>

**Catatan:** Bab ini mengkaji bentuk kurva yang didefinisikan persamaan implisit menggunakan turunan implisit untuk kemonotonan dan titik-titik istimewa.

</details>

<details>
<summary><strong>Bab 16: Nilai Ekstrem Global dan Batas Fungsi</strong></summary>

**Catatan:** Bab ini menentukan nilai ekstrem global dengan membandingkan nilai kritis dan nilai batas di ujung domain, termasuk fungsi yang tidak terbatas pada selangnya. Ekstrem global yang menjadi penyelesaian optimasi interval tertutup tetap dirujuk ke Buku 05 Bab 4, dengan fokus sini pada nilai ujung dan perilaku fungsi.

</details>

<details>
<summary><strong>Bab 17: Analisis Kualitatif dengan Bantuan Teknologi (Plot dan Tabel)</strong></summary>

**Catatan:** Bab ini memakai grafik tabel dan perangkat lunak plot untuk memverifikasi analisis kualitatif, termasuk interpretasi visual hasil komputasi.

</details>

<details>
<summary><strong>Bab 18: Kasus Batas dan Kesalahan Umum Analisis Kualitatif</strong></summary>

**Catatan:** Bab ini membahas kasus batas seperti fungsi yang tidak terturunkan pada titik domainnya, osilasi, dan kumpulan kesalahan umum dalam analisis kualitatif.

</details>

<details>
<summary><strong>Bab 19: Aplikasi Analisis Kualitatif dalam Model Terapan</strong></summary>

**Catatan:** Bab ini menerapkan analisis kualitatif pada model terapan (pertumbuhan, lintasan, reaksi) untuk menafsirkan perilaku model tanpa perhitungan nilai tunggal.

</details>

<details>
<summary><strong>Bab 20: Studi Kasus Terpadu dan Verifikasi Sketsa</strong></summary>

**Catatan:** Bab ini merangkum satu studi kasus terpadu dari pembuat nol sampai sketsa akhir, beserta strategi verifikasi silang antara analisis aljabar, limit, dan tampilan grafik.

</details>
