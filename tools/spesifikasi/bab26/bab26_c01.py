# -*- coding: utf-8 -*-
"""bab26_c01.py — Bab 1 Buku 26: Pengantar Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 teorema Green."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar teorema Green."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Green's Theorem*."

BAB = bab(
    "Pengantar Teorema Green dan Makna Sirkulasi-Luas",
    "Bab ini menyatakan teorema Green sebagai penghubung integral garis tertutup dengan integral ganda di dalamnya.",
    "Tanpa pembuktian penuh; gagasan pembuktiannya dibahas pada Bab 3.",
    s(
        "Pernyataan teorema dalam satu kalimat",
        "Pembaca mampu menyatakan teorema, lalu menyebutkan kedua sisi yang dihubungkannya.",
        ["Integral garis tertutup sebagai sisi kiri", "Integral ganda sebagai sisi kanan", "Contoh wilayah lingkaran"],
        "Teorema Green menyatakan bahwa integral garis medan sepanjang batas positif sebuah wilayah sama dengan integral ganda "
        "selisih turunan silangnya di dalam wilayah itu.",
        "Pertama kenali wilayahnya, lalu tentukan batas positifnya, kemudian tuliskan kedua sisinya, misalnya wilayah lingkaran.",
        "Contoh: medan ⟨−y, x⟩ pada lingkaran satuan memberi sisi garis 2π dan sisi ganda 2 dikali luas π. Latihan: hitung kedua sisi "
        "untuk lingkaran berjari-jari 2.",
        "Pembahasan tidak membahas wilayah dengan batas berpotongan; contoh memakai batas sederhana.",
        "Subbab ini memakai sirkulasi Buku 24 Bab 8 dan integral lipat dua Buku 19 Bab 3.",
        "Menuliskan teorema dengan tanda negatif pada sisi gandanya.",
        S1,
    ),
    s(
        "Makna sirkulasi terhadap luas",
        "Pembaca mampu menjelaskan makna, lalu membaca hasilnya sebagai ukuran putaran menyeluruh.",
        ["Sirkulasi sebagai ukuran putaran", "Luas sebagai penjumlah lokal", "Contoh medan putar tegar"],
        "Teorema Green menyatakan sirkulasi sepanjang batas sebagai penjumlahan putaran lokal di seluruh wilayah. Pada medan putar "
        "tegar, penjumlahan itu sebanding luas wilayahnya.",
        "Pertama hitung putaran lokalnya, lalu jumlahkan pada wilayah, kemudian bandingkan dengan sirkulasi batasnya, misalnya medan "
        "putar tegar.",
        "Contoh: putaran lokal 2 pada medan ⟨−y, x⟩ dijumlahkan atas luas π menghasilkan sirkulasi 2π. Latihan: hitung untuk wilayah "
        "persegi satuan.",
        "Pembahasan tidak membahas tafsir fisis secara rinci; tafsirnya dibatasi pada putaran.",
        "Subbab ini memakai Subbab A dan sirkulasi Buku 24 Bab 8.",
        "Menganggap sirkulasi bergantung panjang batas saja, padahal bergantung luasnya.",
        S2,
    ),
    s(
        "Wilayah yang memenuhi teorema",
        "Pembaca mampu memeriksa wilayah, lalu menentukan kelayakan pemakaian teorema.",
        ["Wilayah tertutup dan terbatas", "Batas berorientasi positif", "Contoh cakram dan cincin"],
        "Teorema Green berlaku pada wilayah tertutup terbatas yang batasnya terdiri atas kurva halus dan berorientasi positif. "
        "Wilayah berlubang memerlukan penanganan batas tambahan.",
        "Pertama gambar wilayahnya, lalu periksa batasnya, kemudian tentukan orientasi positifnya, misalnya cakram dan cincin.",
        "Contoh: cakram memenuhi teorema dengan satu batas, sedangkan cincin memerlukan dua batas berorientasi berlawanan. Latihan: "
        "periksa wilayah setengah cakram.",
        "Pembahasan tidak membahas wilayah dengan batas tak halus di satu titik; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan orientasi Buku 24 Bab 9.",
        "Memakai orientasi searah jarum jam pada batas luar sehingga tandanya terbalik.",
        S3,
    ),
    s(
        "Kegunaan praktis teorema",
        "Pembaca mampu memilih sisi yang lebih ringan, lalu menjelaskan keuntungannya.",
        ["Penggantian integral garis sulit", "Penggantian integral ganda sulit", "Contoh keliling bersegi banyak"],
        "Teorema Green dapat dipakai dua arah: mengganti integral garis yang sulit dengan integral ganda, atau sebaliknya. Pemilihan "
        "arah bergantung pada bentuk wilayah dan medannya.",
        "Pertama nilai kesulitan kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya keliling bersegi banyak.",
        "Contoh: keliling segi banyak beraturan lebih mudah dihitung melalui luasnya. Latihan: pilih sisi untuk keliling segitiga "
        "sebarang.",
        "Pembahasan tidak membahas wilayah yang batasnya tidak dapat diparameterisasi; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A sampai C dan peta Buku 24 Bab 15.",
        "Memilih sisi yang lebih sulit karena mengabaikan bentuk wilayahnya.",
        S1,
    ),
    s(
        "Kasus batas: wilayah yang batasnya berpotongan sendiri",
        "Pembaca mampu mengenali batas berpotongan, lalu memecah wilayahnya.",
        ["Batas yang berpotongan sendiri", "Pemecahan menjadi wilayah sederhana", "Contoh kurva angka delapan"],
        "Wilayah yang batasnya berpotongan sendiri tidak dapat langsung memakai teorema. Wilayah itu dipecah menjadi bagian sederhana "
        "yang masing-masing memenuhi syarat.",
        "Pertama tandai titik potongnya, lalu pecah wilayahnya, kemudian terapkan teorema per bagian, misalnya kurva angka delapan.",
        "Contoh: kurva angka delapan dipecah menjadi dua lengkungan yang masing-masing memenuhi teorema. Latihan: pecah wilayah "
        "berbentuk dua lingkaran bersinggungan.",
        "Pembahasan tidak membahas batas dengan banyak titik potong; contoh dibatasi satu titik potong.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar.",
        "Menerapkan teorema pada batas berpotongan tanpa memecah wilayahnya.",
        S2,
    ),
)
