# -*- coding: utf-8 -*-
"""bab27_c07.py — Bab 7 Buku 27: Evaluasi pada Permukaan Grafik."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan grafik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan grafik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Surface Integrals over Graphs*."

BAB = bab(
    "Evaluasi Integral Permukaan pada Permukaan Grafik",
    "Bab ini menilai bagian kanan teorema pada permukaan yang dinyatakan sebagai grafik dua peubah.",
    "Tanpa penurunan rumus unsur luas secara rinci; rumusnya dipakai dari Buku 21 Bab 6.",
    s(
        "Menyusun normal permukaan grafik",
        "Pembaca mampu menyusun normal, lalu memilih arah yang sesuai orientasi soal.",
        ["Normal ⟨−g_x, −g_y, 1⟩", "Pilihan arah normal", "Contoh permukaan z = x + y"],
        "Permukaan grafik z = g(x, y) memiliki normal ⟨−g_x, −g_y, 1⟩ atau kebalikannya. Arah yang dipilih harus sesuai dengan arah "
        "batas menurut aturan tangan kanan.",
        "Pertama hitung turunan g, lalu susun normalnya, kemudian pilih arahnya, misalnya permukaan z = x + y.",
        "Contoh: permukaan z = x + y memiliki normal ⟨−1, −1, 1⟩. Latihan: susun normal permukaan z = x² + y².",
        "Pembahasan tidak membahas permukaan yang dinyatakan secara implisit; contoh memakai bentuk eksplisit.",
        "Subbab ini memakai Subbab B Bab 3 dan normal permukaan Buku 21 Bab 6.",
        "Memakai normal ternormalkan tanpa menormalkannya pada unsur luas.",
        S1,
    ),
    s(
        "Unsur luas permukaan grafik",
        "Pembaca mampu menghitung unsur luas, lalu menyusun integralnya.",
        ["Faktor akar satu tambah gradien kuadrat", "Integral atas proyeksi", "Contoh bidang datar"],
        "Unsur luas permukaan grafik sama dengan akar satu ditambah kuadrat gradiennya dikali unsur luas proyeksi. Faktor itu muncul "
        "dari kemiringan permukaannya.",
        "Pertama hitung gradiennya, lalu susun faktornya, kemudian susun integral atas proyeksinya, misalnya bidang datar.",
        "Contoh: bidang datar z = x + y memiliki faktor √3 sehingga luasnya √3 kali luas proyeksinya. Latihan: hitung faktor untuk "
        "permukaan z = 2x.",
        "Pembahasan tidak membahas permukaan dengan gradien tak terbatas; contoh memakai grafik halus.",
        "Subbab ini memakai Subbab A dan unsur luas Buku 21 Bab 6.",
        "Menghilangkan faktor akar sehingga hasilnya terlalu kecil.",
        S2,
    ),
    s(
        "Contoh permukaan paraboloid",
        "Pembaca mampu menghitung integral, lalu menyusun batas proyeksinya.",
        ["Proyeksi berupa cakram", "Koordinat kutub pada proyeksi", "Contoh z = 4 − x² − y²"],
        "Permukaan paraboloid diproyeksikan menjadi cakram sehingga batas integralnya paling mudah disusun dalam koordinat kutub. "
        "Pilihan itu memangkas perhitungan panjang.",
        "Pertama susun normalnya, lalu tentukan proyeksinya, kemudian hitung integralnya dalam koordinat kutub, misalnya "
        "z = 4 − x² − y².",
        "Contoh: paraboloid z = 4 − x² − y² di atas cakram satuan memerlukan faktor akar satu tambah empat r². Latihan: susun "
        "integrannya untuk medan dengan curl tetap ⟨0, 0, 2⟩.",
        "Pembahasan tidak membahas paraboloid yang terpotong miring; contoh memakai potongan mendatar.",
        "Subbab ini memakai Subbab B dan koordinat kutub Buku 20 Bab 3.",
        "Memakai batas kartesius pada proyeksi berbentuk cakram.",
        S3,
    ),
    s(
        "Pemeriksaan hasil melalui luas",
        "Pembaca mampu memeriksa hasil, lalu memakai batas kasar luasnya.",
        ["Batas hasil berdasarkan luas permukaan", "Perbandingan dengan luas proyeksi", "Contoh bidang miring"],
        "Hasil integral permukaan tidak melebihi hasil kali besar curl terbesar dengan luas permukaannya. Batas itu dipakai menolak "
        "hasil yang terlalu besar.",
        "Pertama hitung luas permukaannya, lalu kalikan dengan curl terbesar, kemudian bandingkan dengan hasil, misalnya bidang "
        "miring.",
        "Contoh: curl berukuran 2 pada permukaan seluas 3 memberi hasil paling besar 6. Latihan: periksa hasil 9 pada data yang sama.",
        "Pembahasan tidak membahas taksiran galat relatif; perbandingan memakai batas atas saja.",
        "Subbab ini memakai Subbab B dan verifikasi Buku 26 Bab 18.",
        "Menerima hasil yang melampaui batas atas tanpa memeriksa normalnya.",
        S1,
    ),
    s(
        "Kasus batas: permukaan grafik yang tidak dapat diproyeksikan tunggal",
        "Pembaca mampu memecah permukaan, lalu menyusun integral per bagian.",
        ["Proyeksi yang melipat", "Pemecahan permukaan", "Contoh setengah bola"],
        "Permukaan grafik yang melipat tidak dapat diproyeksikan tunggal sehingga dipecah menjadi bagian yang masing-masing tunggal. "
        "Setiap bagian memakai normal dan faktor luasnya sendiri.",
        "Pertama periksa arah normalnya, lalu pecah permukaannya, kemudian hitung per bagian, misalnya setengah bola.",
        "Contoh: setengah bola dipecah menjadi dua bagian agar proyeksinya tunggal. Latihan: pecah permukaan silinder terbuka menjadi "
        "dua bagian.",
        "Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian permukaan grafik.",
        "Memproyeksikan permukaan melipat sebagai satu bagian.",
        S2,
    ),
    s(
        "Contoh permukaan bidang miring dengan normal tetap",
        "Pembaca mampu menghitung integral, lalu memakai normal tetap sebagai penyederhana.",
        ["Normal tetap pada bidang", "Integran tetap pada bidang", "Contoh bidang 2x + y + z = 4"],
        "Bidang miring memiliki normal tetap sehingga hasil kali titik dengan curl juga tetap bila curl-nya tetap. Keadaan itu membuat "
        "integral permukaan cukup dihitung sebagai hasil kali dengan luasnya.",
        "Pertama hitung normalnya, lalu hitung hasil kali titik dengan curl, kemudian kalikan dengan luasnya, misalnya bidang "
        "2x + y + z = 4.",
        "Contoh: bidang 2x + y + z = 4 memiliki normal ⟨2, 1, 1⟩ berpanjang √6 sehingga faktornya √6 terhadap bidang xy. Latihan: "
        "hitung faktor untuk bidang x + 3y + z = 2.",
        "Pembahasan tidak membahas bidang dengan normal tak ternormalkan pada hasil kali titik; normal selalu dinormalkan.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab B Bab 9.",
        "Memakai normal tanpa menormalkannya sehingga hasilnya berlebih.",
        S1,
    ),
)
