# -*- coding: utf-8 -*-
"""bab13_c14.py — Bab 14 Buku 13: Pendahuluan Integrasi Numerik untuk Luas dan Volume."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pendahuluan Integrasi Numerik untuk Luas dan Volume",
    "Bab ini memakai integrasi numerik ketika antiturunannya tidak tersedia atau tidak praktis. Aturan titik tengah, "
    "trapesium, dan Simpson dipakai sebagai alat hitung, dan ketelitiannya dinyatakan.",
    s(
        "Kapan integrasi numerik diperlukan",
        "Pembaca mampu memutuskan kapan integrasi numerik diperlukan, lalu memilih alasannya dengan tepat.",
        [
            "Integran tanpa antiturunan dasar",
            "Integran yang antiturunannya terlalu rumit",
            "Contoh panjang busur y = x²",
        ],
        "Integrasi numerik diperlukan ketika antiturunannya tidak tersedia atau terlalu rumit untuk dipakai. Keputusan itu "
        "diambil setelah pemeriksaan ketersediaan antiturunan, bukan sebelumnya.",
        "Pertama periksa antiturunannya, lalu putuskan perlunya numerik, kemudian pilih aturannya, misalnya panjang busur "
        "y = x².",
        "Contoh: panjang busur y = x² pada [0, 1] memerlukan numerik karena integran akarnya tidak sederhana. Latihan: "
        "putuskan untuk luas permukaan y = x³.",
        "Pembahasan tidak membahas integrasi numerik adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.",
        "Subbab ini memakai Bab 7 Subbab E dan menjadi dasar bab ini.",
        "Memakai numerik pada integran yang antiturunannya sederhana, sehingga ketelitiannya tidak perlu dikorbankan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 integrasi numerik.",
    ),
    s(
        "Aturan titik tengah dan trapesium pada luas",
        "Pembaca mampu memakai aturan titik tengah dan trapesium pada luas daerah, lalu membandingkan ketelitiannya.",
        [
            "Partisi selang menjadi n bagian",
            "Selisih kedua aturan pada fungsi melengkung",
            "Contoh luas di bawah y = x² pada [0, 1]",
        ],
        "Aturan titik tengah dan trapesium mendekati luas dengan potongan sederhana. Pada fungsi melengkung, titik tengah "
        "dan trapesium memberi hasil dari sisi yang berlawanan.",
        "Pertama bagi selangnya, lalu hitung setiap aturan, kemudian bandingkan hasilnya, misalnya y = x² pada [0, 1].",
        "Contoh: dengan n = 4, aturan titik tengah memberi 0,328125 dan trapesium memberi 0,34375, sedangkan nilai "
        "sebenarnya 1/3. Latihan: hitung kedua aturan untuk y = x³ pada [0, 1].",
        "Pembahasan tidak membahas batas galat kedua aturan; batas itu sudah dibahas pada Buku 10 Bab 15.",
        "Subbab ini memakai Subbab A dan Buku 10 Bab 15.",
        "Menganggap kedua aturan selalu memberi hasil yang sama, sehingga selisihnya tidak diperiksa.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 aturan numerik luas.",
    ),
    s(
        "Aturan Simpson pada volume",
        "Pembaca mampu memakai aturan Simpson pada volume, lalu menjelaskan mengapa ketelitiannya lebih tinggi.",
        [
            "Simpson memakai potongan parabola",
            "Tepat untuk polinomial berderajat tiga",
            "Contoh volume benda putar y = x²",
        ],
        "Aturan Simpson mendekati integran dengan potongan parabola sehingga jauh lebih teliti daripada trapesium. Aturan "
        "itu tepat untuk polinomial berderajat tiga.",
        "Pertama bagi selangnya menjadi jumlah genap, lalu hitung dengan Simpson, kemudian bandingkan hasilnya, misalnya "
        "volume y = x².",
        "Contoh: volume benda putar y = x² pada [0, 1] terhadap sumbu x bernilai π/5, dan Simpson dengan n = 4 memberi "
        "taksiran yang sangat dekat. Latihan: hitung volume y = x³ pada [0, 2] dengan Simpson n = 4.",
        "Pembahasan tidak membahas batas galat Simpson; batas itu sudah dibahas pada Buku 10 Bab 16.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 16.",
        "Memakai jumlah subselang ganjil pada Simpson, sehingga aturannya tidak dapat diterapkan.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 aturan Simpson.",
    ),
    s(
        "Ketelitian taksiran dan penyajiannya",
        "Pembaca mampu menyatakan ketelitian taksiran numerik, lalu menyajikan hasilnya dengan angka yang wajar.",
        [
            "Angka yang wajar sesuai ketelitian",
            "Perbandingan dua nilai n",
            "Contoh hasil 1,48 pada panjang busur",
        ],
        "Taksiran numerik harus disajikan dengan jumlah angka yang sesuai ketelitiannya. Menuliskan banyak angka di luar "
        "ketelitian memberi kesan presisi yang tidak ada.",
        "Pertama tentukan ketelitiannya, lalu bulatkan hasilnya, kemudian periksa dengan n yang lebih besar, misalnya "
        "panjang busur 1,48.",
        "Contoh: panjang busur y = x² pada [0, 1] sekitar 1,4789 sehingga 1,48 sudah memadai untuk banyak keperluan. "
        "Latihan: sajikan taksiran volume y = x³ pada [0, 2].",
        "Pembahasan tidak membahas aturan pembulatan secara rinci; aturan itu menjadi bahan pelajaran umum.",
        "Subbab ini memakai Subbab A sampai C dan menjadi keterampilan penyajian.",
        "Menuliskan delapan angka di belakang koma dari taksiran yang hanya teliti sampai dua angka.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 penyajian taksiran.",
    ),
    s(
        "Pemeriksaan hasil numerik melalui dua nilai n",
        "Pembaca mampu memeriksa kestabilan taksiran numerik melalui dua nilai n, lalu menyimpulkan kewajarannya.",
        [
            "Perbandingan n kecil dan n besar",
            "Kestabilan sebagai tanda kewajaran",
            "Contoh panjang busur dengan n = 4 dan n = 8",
        ],
        "Taksiran numerik yang stabil antara dua nilai n menandakan hasilnya mendekati nilai sebenarnya. Perubahan besar "
        "menandakan n masih terlalu kecil atau integrannya berperilaku buruk.",
        "Pertama hitung dengan n kecil, lalu hitung dengan n lebih besar, kemudian bandingkan hasilnya, misalnya panjang "
        "busur.",
        "Contoh: panjang busur y = x² dengan n = 4 dan n = 8 hanya berbeda pada angka ketiga sehingga taksirannya stabil. "
        "Latihan: periksa kestabilan taksiran untuk y = x³ pada [0, 1].",
        "Pembahasan tidak membahas percepatan konvergensi; bentuk itu menjadi bahan cabang Analisis Numerik.",
        "Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil.",
        "Memakai satu nilai n saja, sehingga kestabilan taksirannya tidak diketahui.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 kestabilan taksiran.",
    ),
    s(
        "Kasus batas: integran yang berperilaku buruk",
        "Pembaca mampu mengenali integran yang berperilaku buruk, lalu memilih penanganan yang sesuai.",
        [
            "Integran yang berubah cepat di sebagian selang",
            "Integran yang turunannya besar",
            "Contoh akar yang hampir tegak",
        ],
        "Integran yang berubah cepat menuntut pembagian selang yang lebih rapat. Tanpa itu, aturan numerik memberi taksiran "
        "yang jauh dari nilai sebenarnya walaupun n tampak besar.",
        "Pertama periksa perilaku integrannya, lalu rapatkan pembagian di bagian itu, kemudian periksa kestabilannya, "
        "misalnya akar yang hampir tegak.",
        "Contoh: integran akar yang hampir tegak di ujung selang memerlukan pembagian lebih rapat di dekat ujung itu. "
        "Latihan: tentukan bagian yang perlu dirapatkan untuk panjang busur y = √x.",
        "Pembahasan tidak membahas metode adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.",
        "Subbab ini menutup Bab 14 dan menjadi peringatan bagi Bab 16.",
        "Memakai pembagian seragam pada integran yang berubah cepat, sehingga taksirannya menyimpang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 integran berperilaku buruk.",
    ),
)
