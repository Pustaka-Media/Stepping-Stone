# -*- coding: utf-8 -*-
"""bab19_c07.py — Bab 7 Buku 19: Luas dan Volume melalui Integral Lipat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 luas dan volume."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 luas dan volume dengan integral lipat."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian luas dan volume."

BAB = bab(
    "Luas dan Volume melalui Integral Lipat",
    "Bab ini melanjutkan aplikasi luas dan volume dari Buku 13 ke wilayah yang lebih umum.",
    "Tanpa volume benda putar; bentuk itu sudah menjadi milik Buku 13 dan hanya dipakai sebagai pemeriksa hasil.",
    s(
        "Luas wilayah sebagai integral fungsi tetap",
        "Pembaca mampu menghitung luas wilayah dengan integral fungsi tetap, lalu memeriksa hasilnya dengan rumus geometri.",
        [
            "Integran 1 pada wilayah tipe I atau tipe II",
            "Pemeriksaan dengan rumus luas bangun dasar",
            "Contoh wilayah antara y = x² dan y = 4",
        ],
        "Luas wilayah sama dengan integral lipat fungsi tetap 1 pada wilayah itu. Hasilnya diperiksa dengan rumus luas "
        "bangun dasar bila wilayahnya berupa gabungan bangun yang dikenal.",
        "Pertama pilih tipe wilayahnya, lalu tuliskan batasnya, kemudian integralkan fungsi 1, misalnya wilayah antara "
        "y = x² dan y = 4.",
        "Contoh: wilayah antara y = x² dan y = 4 memiliki luas 32/3 ≈ 10,67 satuan luas. Latihan: hitung luas wilayah "
        "antara y = x² dan y = 9 lalu periksa dengan luas persegi panjang 6 × 9 dikurangi bagian parabola.",
        "Pembahasan tidak membahas luas permukaan lengkung; bentuk itu dibahas pada Buku 21.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan luas bidang Buku 13 Bab 1.",
        "Memakai integran selain 1 lalu menyebut hasilnya luas, padahal satuannya berubah.",
        S1,
    ),
    s(
        "Volume di bawah permukaan",
        "Pembaca mampu menghitung volume di bawah permukaan, lalu menentukan integran yang dipakai.",
        [
            "Integran berupa tinggi permukaan",
            "Wilayah proyeksi pada bidang xy",
            "Contoh z = 4 − x² − y² di atas cakram",
        ],
        "Volume benda di bawah permukaan z = f(x, y) dan di atas wilayahnya sama dengan integral lipat f pada wilayah itu. "
        "Wilayahnya adalah proyeksi benda pada bidang xy.",
        "Pertama tentukan proyeksi bendanya, lalu tuliskan tinggi permukaannya sebagai integran, kemudian hitung batasnya, "
        "misalnya z = 4 − x² − y² di atas cakram x² + y² ≤ 1.",
        "Contoh: volume di bawah z = 4 − x² − y² dan di atas cakram satuan bernilai 2π·2 − π/2 = 7π/2. Latihan: hitung "
        "volume di bawah z = 9 − x² − y² pada cakram satuan.",
        "Pembahasan tidak membahas benda yang permukaannya berlubang; bentuk itu dipecah menjadi beberapa bagian.",
        "Subbab ini memakai volume Buku 13 Bab 2 dan permukaan grafik Buku 15 Bab 5.",
        "Memakai batas wilayah proyeksi sebagai batas peubah z, sehingga integralnya tidak dapat dievaluasi.",
        S2,
    ),
    s(
        "Volume antara dua permukaan",
        "Pembaca mampu menghitung volume antara dua permukaan, lalu memilih permukaan atas dan bawahnya.",
        [
            "Selisih permukaan atas dan bawah sebagai integran",
            "Titik potong kedua permukaan",
            "Contoh z = x² + y² dan z = 4",
        ],
        "Volume antara dua permukaan sama dengan integral lipat selisih permukaan atas dan bawahnya. Wilayah integrasinya "
        "adalah proyeksi titik potong kedua permukaan.",
        "Pertama cari titik potong kedua permukaan, lalu tentukan permukaan atas dan bawahnya, kemudian integralkan "
        "selisihnya, misalnya z = x² + y² dan z = 4 berpotongan di x² + y² = 4.",
        "Contoh: volume antara z = x² + y² dan z = 4 bernilai 8π dari selisih 4 − (x² + y²). Latihan: hitung volume antara "
        "z = x² + y² dan z = 9.",
        "Pembahasan tidak membahas permukaan yang saling menembus lebih dari sekali; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai Subbab B dan pertemuan dua permukaan Buku 15 Bab 12.",
        "Mengurangkan permukaan bawah dari permukaan atas secara terbalik, sehingga hasilnya negatif.",
        S3,
    ),
    s(
        "Volume benda dengan alas miring",
        "Pembaca mampu menghitung volume benda beralas miring, lalu menuliskan batas alas dengan benar.",
        [
            "Alas berupa segitiga atau trapesium",
            "Batas miring pada satu sisi",
            "Contoh alas segitiga dengan puncak di (1, 1)",
        ],
        "Benda dengan alas miring memerlukan penulisan batas yang mengikuti kemiringan alasnya. Batas miring itu menjadi "
        "salah satu batas integral dalam atau luarnya.",
        "Pertama gambar alasnya, lalu tuliskan persamaan sisi miringnya, kemudian susun batasnya, misalnya segitiga dengan "
        "sisi miring y = x.",
        "Contoh: alas segitiga dengan titik (0, 0), (1, 0), dan (1, 1) memakai batas y dari 0 sampai x. Latihan: tuliskan "
        "batas alas dengan titik (0, 0), (2, 0), dan (2, 4).",
        "Pembahasan tidak membahas alas dengan sisi lengkung penuh; bentuk itu memakai koordinat kutub pada Buku 20.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan persamaan garis Buku 01 Bab 9.",
        "Memakai batas persegi untuk alas segitiga, sehingga volume benda menjadi terlalu besar.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan rumus geometri",
        "Pembaca mampu memeriksa hasil integral lipat dengan rumus geometri, lalu menjelaskan selisih yang muncul.",
        [
            "Pembandingan dengan prisma dan limas",
            "Pemeriksaan melalui kasus khusus",
            "Contoh limas dengan alas persegi",
        ],
        "Hasil integral lipat untuk volume diperiksa dengan rumus bangun ruang yang sudah dikenal. Bila bendanya bukan "
        "bangun dasar, pemeriksaan dilakukan pada kasus khususnya.",
        "Pertama tentukan bangun pembandingnya, lalu hitung volume dengan rumus bangun itu, kemudian bandingkan hasilnya, "
        "misalnya limas dengan alas persegi berukuran 2 × 2 dan tinggi 2.",
        "Contoh: limas beralas persegi 2 × 2 dan tinggi 2 memiliki volume 8/3, sama dengan hasil integral lipatnya. Latihan: "
        "periksa volume prisma beralas segitiga dengan rumus geometri.",
        "Pembahasan tidak membahas bangun ruang yang tidak memiliki rumus dasar; pemeriksaan memakai taksiran kasar.",
        "Subbab ini memakai volume limas Buku 13 Bab 2 dan Subbab A sampai D.",
        "Menerima hasil integral tanpa membandingkannya dengan rumus bangun yang sama, sehingga kekeliruan batas lolos.",
        S2,
    ),
    s(
        "Kasus batas: luas nol karena batas berimpit",
        "Pembaca mampu mengenali batas yang berimpit, lalu menjelaskan mengapa luasnya nol.",
        [
            "Dua batas yang berimpit sepanjang selang",
            "Hasil integral yang bernilai nol",
            "Contoh y dari x sampai x",
        ],
        "Batas dalam yang berimpit membuat wilayahnya mengecil menjadi ruas garis, sehingga luasnya nol. Keadaan itu "
        "menandakan batas wilayahnya belum ditulis dengan benar.",
        "Pertama periksa kedua batas dalamnya, lalu bandingkan bentuknya, kemudian perbaiki batas yang salah, misalnya "
        "y dari x sampai x.",
        "Contoh: batas y dari x sampai x pada x dari 0 sampai 1 memberi luas nol karena wilayahnya hanya ruas garis. Latihan: "
        "periksa batas y dari x sampai x² pada 0 ≤ x ≤ 1.",
        "Pembahasan tidak membahas wilayah yang menyusut hanya di satu titik; bentuk itu tetap memiliki luas positif.",
        "Subbab ini memakai Subbab A dan menutup rangkaian luas serta volume.",
        "Menyimpulkan wilayahnya kosong padahal hanya kedua batasnya yang tertulis sama.",
        S3,
    ),
)
