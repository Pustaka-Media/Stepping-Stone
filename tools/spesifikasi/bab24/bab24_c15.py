# -*- coding: utf-8 -*-
"""bab24_c15.py — Bab 15 Buku 24: Pendahuluan Hubungan dengan Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 jembatan Green."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar Green."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Toward Green's Theorem*."

BAB = bab(
    "Pendahuluan Hubungan dengan Teorema Green",
    "Bab ini mengaitkan integral garis tertutup dengan teorema Green yang dibahas di Buku 26.",
    "Tanpa pernyataan teorema Green dan syaratnya; keduanya menjadi isi Buku 26 Bab 1.",
    s(
        "Dugaan hubungan garis dan daerah",
        "Pembaca mampu mengamati hubungan, lalu menjelaskan kecurigaan yang muncul dari dua hitungan.",
        ["Sirkulasi lingkaran dan luasnya", "Hasil yang sebanding luas", "Contoh lingkaran berjari-jari R"],
        "Sirkulasi medan putar tegar pada lingkaran sebanding dengan luas daerah di dalamnya. Pengamatan itu memunculkan dugaan "
        "bahwa integral garis tertutup dapat dihitung melalui integral lipat dua.",
        "Pertama hitung sirkulasinya, lalu hitung luas daerahnya, kemudian bandingkan keduanya, misalnya lingkaran berjari-jari R.",
        "Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2πR² pada lingkaran berjari-jari R, yaitu dua kali luasnya. Latihan: bandingkan "
        "untuk jari-jari 3.",
        "Pembahasan tidak membuktikan hubungan itu; pembuktiannya ada pada Buku 26 Bab 2.",
        "Subbab ini memakai sirkulasi Bab 8 dan luas daerah Buku 20 Bab 2.",
        "Menganggap sirkulasi selalu dua kali luas, padahal faktor itu bergantung medan.",
        S1,
    ),
    s(
        "Peran turunan silang pada dugaan",
        "Pembaca mampu menghubungkan dugaan dengan turunan silang, lalu menjelaskan peran selisih Q_x − P_y.",
        ["Selisih turunan silang", "Kaitannya dengan hasil sirkulasi", "Contoh medan putar tegar"],
        "Dugaan hubungan garis dan daerah memuat selisih turunan silang Q_x − P_y sebagai pengganti medan. Untuk medan putar tegar, "
        "selisih itu tetap sehingga hasilnya sebanding luas.",
        "Pertama hitung turunan silangnya, lalu bandingkan dengan hasil sirkulasi, kemudian periksa kesebandingannya, misalnya medan "
        "putar tegar.",
        "Contoh: medan ⟨−y, x⟩ memiliki Q_x − P_y = 2 sehingga sirkulasinya dua kali luas daerah. Latihan: hitung selisih itu untuk "
        "medan ⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas bentuk umum teorema; bentuknya ada pada Buku 26 Bab 1.",
        "Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1.",
        "Memakai jumlah turunan silang sebagai pengganti selisihnya.",
        S2,
    ),
    s(
        "Pemeriksaan dugaan pada daerah persegi",
        "Pembaca mampu menguji dugaan, lalu menghitung kedua sisi untuk daerah persegi.",
        ["Sisi garis pada keliling persegi", "Sisi luas pada daerah persegi", "Contoh persegi satuan"],
        "Dugaan hubungan garis dan daerah diuji pada persegi dengan menghitung kedua sisinya. Kesamaan hasil pada bentuk sederhana "
        "itu memperkuat dugaan sebelum teoremanya dibuktikan.",
        "Pertama hitung integral garis kelilingnya, lalu hitung integral lipat dua daerahnya, kemudian bandingkan hasilnya, misalnya "
        "persegi satuan.",
        "Contoh: medan ⟨−y, x⟩ pada persegi satuan memberi sirkulasi 2 dari kedua sisi hitungan. Latihan: uji pada persegi dua "
        "satuan.",
        "Pembahasan tidak membahas daerah dengan lubang; bentuk itu ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab A dan Subbab B serta integral lipat dua Buku 19 Bab 3.",
        "Menghitung sisi garis dengan arah yang tidak konsisten pada keempat sisi.",
        S3,
    ),
    s(
        "Arti penting hubungan bagi perhitungan",
        "Pembaca mampu memilih sisi yang lebih mudah, lalu menjelaskan keuntungan hubungan itu.",
        ["Perhitungan garis yang sulit diganti luas", "Syarat kelayakan penggantian", "Contoh keliling bersegi banyak"],
        "Hubungan garis dan daerah memungkinkan penggantian perhitungan keliling yang rumit dengan integral lipat dua yang lebih "
        "ringkas. Penggantian itu hanya sah bila syarat teoremanya terpenuhi.",
        "Pertama nilai kesulitan kedua sisi, lalu pilih sisi yang lebih ringan, kemudian periksa syaratnya, misalnya keliling "
        "bersegi banyak.",
        "Contoh: keliling segi enam beraturan lebih mudah dihitung melalui luasnya, yaitu tiga kali luas. Latihan: pilih sisi untuk "
        "keliling segitiga sebarang.",
        "Pembahasan tidak membahas teorema untuk daerah tak sederhana; bentuk itu ada pada Buku 26 Bab 5.",
        "Subbab ini memakai Subbab A sampai C dan sirkulasi Bab 8.",
        "Memakai penggantian pada medan yang tidak memenuhi syarat, sehingga hasilnya menyimpang.",
        S1,
    ),
    s(
        "Kasus batas: daerah yang memuat singularitas medan",
        "Pembaca mampu mengenali daerah bermasalah, lalu menyimpulkan batas keberlakuan hubungan.",
        ["Singularitas di dalam daerah", "Hasil yang tidak sesuai dugaan", "Contoh medan kebalikan jarak"],
        "Daerah yang memuat singularitas medan tidak memenuhi syarat hubungan garis dan daerah. Hasil kedua sisi dapat berbeda "
        "sehingga dugaan tidak berlaku langsung.",
        "Pertama tandai singularitasnya, lalu periksa daerahnya, kemudian bandingkan kedua sisi, misalnya medan kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² pada lingkaran berpusat memberi sirkulasi 2π, sedangkan integral lipat duanya nol. Latihan: "
        "periksa lingkaran yang tidak memuat titik asal.",
        "Pembahasan tidak membahas penanganan lubang secara rinci; penanganannya ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan Green.",
        "Menerapkan hubungan pada daerah bersingularitas tanpa memeriksa syaratnya.",
        S2,
    ),
    s(
        "Dugaan serupa untuk bentuk fluks",
        "Pembaca mampu membandingkan dua bentuk teorema, lalu menjelaskan beda integrannya.",
        ["Bentuk sirkulasi dan bentuk fluks", "Divergensi sebagai pengganti curl", "Contoh medan radial"],
        "Teorema Green memiliki bentuk kedua yang menghubungkan fluks keluar dengan integral lipat dua divergensi. Kedua bentuk itu "
        "berbeda pada integrannya, bukan pada daerahnya.",
        "Pertama kenali bentuk yang dipakai soal, lalu tentukan integrannya, kemudian pilih rumus yang sesuai, misalnya medan radial.",
        "Contoh: fluks medan radial ⟨x, y⟩ keluar dari lingkaran satuan bernilai 2π, sama dengan integral lipat dua divergensi 2 atas "
        "luas π. Latihan: hitung fluks medan ⟨2x, 2y⟩.",
        "Pembahasan tidak membahas pernyataan resmi bentuk fluks; pernyataannya ada pada Buku 26 Bab 7.",
        "Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2.",
        "Memakai curl pada bentuk fluks sehingga integrannya salah.",
        S3,
    ),
)
