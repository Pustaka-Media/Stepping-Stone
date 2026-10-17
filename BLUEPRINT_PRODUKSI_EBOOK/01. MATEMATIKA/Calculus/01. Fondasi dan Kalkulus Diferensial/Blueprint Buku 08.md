# Buku 08 — Aproksimasi Linear dan Teorema Nilai Rata-Rata

**Catatan:** Batas: hampiran linier, diferensial, dan teorema nilai rata-rata beserta aturan L'Hopital; bukti formal epsilon-delta menjadi milik Buku 40 dan deret aproksimasi Taylor menjadi milik Buku 32.

# DAFTAR BAB BUKU 08

<details>
<summary><strong>Bab 1: Pengantar Aproksimasi dan Pengukuran Galat</strong></summary>

**Catatan:** Bab ini membedakan galat absolut, galat relatif, dan toleransi hitung sebagai dasar menilai kualitas sebuah pendekatan.

</details>

<details>
<summary><strong>Bab 2: Aproksimasi Linear dan Diferensial</strong></summary>

**Catatan:** Bab ini membangun pendekatan f(x) di sekitar titik sentuh serta menafsirkan diferensial sebagai perubahan kecil nilai fungsi. Batas: pembangunan hanya sejauh teorema nilai rata-rata orde satu, tanpa deret umum.

</details>

<details>
<summary><strong>Bab 3: Ketaksamaan Nilai Mutlak dan Pembatasan Galat</strong></summary>

**Catatan:** Bab ini memakai ketaksamaan nilai mutlak untuk membatasi besar galat aproksimasi linear pada selang di sekitar titik sentuh.

</details>

<details>
<summary><strong>Bab 4: Selisih Pangkat dan Galat Orde Tinggi</strong></summary>

**Catatan:** Bab ini mengenali bahwa galat pendekatan mengecil secepat pangkat selisih, memakai selisih kuadrat dan kubik sebagai pola pembuka.

</details>

<details>
<summary><strong>Bab 5: Teorema Rolle</strong></summary>

**Catatan:** Bab ini menyatakan dan membahas syarat teorema Rolle sebagai fondasi sebelum teorema nilai rata-rata.

</details>

<details>
<summary><strong>Bab 6: Teorema Nilai Rata-Rata Klasik</strong></summary>

**Catatan:** Bab ini menghubungkan laju rata-rata sebuah fungsi dengan keberadaan laju sesaat di titik tertentu pada selangnya.

</details>

<details>
<summary><strong>Bab 7: Ketaksamaan Dasar dari Teorema Nilai Rata-Rata</strong></summary>

**Catatan:** Bab ini menurunkan batas atas dan batas bawah nilai fungsi dari besaran turunannya pada sebuah selang.

</details>

<details>
<summary><strong>Bab 8: Membuktikan Ketaksamaan dan Kemonotonan dengan MVT</strong></summary>

**Catatan:** Bab ini memakai teorema nilai rata-rata untuk membuktikan ketaksamaan dan sifat naik-turun yang lazim muncul dalam analisis. Bab ini khusus pembuktian ketaksamaan konkret dengan teorema nilai rata-rata; bukti monoton tidak diulang di sini.

</details>

<details>
<summary><strong>Bab 9: Teorema Nilai Rata-Rata Cauchy</strong></summary>

**Catatan:** Bab ini memperluas teorema nilai rata-rata pada dua fungsi dan menyiapkan dasar bagi aturan bentuk tak tentu.

</details>

<details>
<summary><strong>Bab 10: Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton</strong></summary>

**Catatan:** Bab ini menyimpulkan bahwa turunan dua fungsi yang sama pada suatu interval hanya menjamin selisih konstan di interval itu — kesamaan nilai di satu titik cukup untuk fungsi sama persis — dan menjadikannya dasar membuktikan kenaikan atau penurunan fungsi pada selangnya.

</details>

<details>
<summary><strong>Bab 11: Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya</strong></summary>

**Catatan:** Bab ini membangun pendekatan derajat dua dan tiga serta membatasi sisa galatnya dengan ketaksamaan. Batas: pendekatan kuadrat dan kubik beserta batas sisa hanya sampai contoh polinomial; teorema Taylor dan sisa menjadi milik Buku 32, sedangkan operasi deret milik Buku 31.

</details>

<details>
<summary><strong>Bab 12: Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri</strong></summary>

**Catatan:** Bab ini menerapkan aproksimasi linear pada fungsi dasar pada titik-titik yang lazim dipakai perhitungan.

</details>

<details>
<summary><strong>Bab 13: Estimasi Nilai Akar Persamaan Nonlinear</strong></summary>

**Catatan:** Bab ini memakai aproksimasi dan teorema nilai rata-rata untuk menaksir akar persamaan f(x) = 0 tanpa solusi tertutup.

</details>

<details>
<summary><strong>Bab 14: Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata</strong></summary>

**Catatan:** Bab ini menghitung pengaruh pembulatan operasi hitung terhadap galat akhir sebuah perhitungan berantai.

</details>

<details>
<summary><strong>Bab 15: Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi</strong></summary>

**Catatan:** Bab ini menunjukkan bahwa aproksimasi linear adalah langkah pertama deret Taylor sebagai jembatan menuju Buku 32. Jembatan ini menyatakan arah perkembangan, bukan penggantian: teorema Taylor beserta sisa tetap milik Buku 32 Bab 7.

</details>

<details>
<summary><strong>Bab 16: Keterbatasan Aproksimasi Linear dan Titik Gagalnya</strong></summary>

**Catatan:** Bab ini menganalisis kapan pendekatan linear kehilangan akurasinya: linearisasi di titik datar atau titik belok tetap sah bagi fungsi terdiferensialkan, sementara yang bisa gagal adalah target akurasi, galat relatif, atau radius pemakaian yang terlalu jauh dari titik sentuh.

</details>

<details>
<summary><strong>Bab 17: Kesalahan Umum Penulisan Galat dan Notasi Diferensial</strong></summary>

**Catatan:** Bab ini menghimpun kesalahan penulisan batas galat, salah tanda, dan tertukarnya diferensial dengan selisih terhingga.

</details>

<details>
<summary><strong>Bab 18: Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata</strong></summary>

**Catatan:** Bab ini merangkum alur dari pendekatan linear sampai teorema nilai rata-rata beserta kapan tiap alat dipakai.

</details>

<details>
<summary><strong>Bab 19: Studi Kasus: Memilih Aproksimasi yang Tepat</strong></summary>

**Catatan:** Bab ini membandingkan beberapa tingkat aproksimasi pada satu masalah nyata dan menentukan pilihan yang paling efisien. Spesifikasi kasus: satu acuan analitik ditetapkan sebagai pembanding verifikasi hasil aproksimasi.

</details>
