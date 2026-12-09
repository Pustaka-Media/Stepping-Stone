# -*- coding: utf-8 -*-
"""bab26_c11.py — Bab 11 Buku 26: Aplikasi Sirkulasi dan Fluks."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 aplikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 penerapan aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Applications of Green's Theorem*."

BAB = bab(
    "Aplikasi Sirkulasi dan Fluks pada Medan Fluida Sederhana",
    "Bab ini membaca gerak putar dan aliran keluar wilayah dari dua bentuk teorema.",
    "Tanpa penyelesaian persamaan gerak fluida; medan kecepatan diberikan sebagai titik tolak.",
    s(
        "Membaca pusaran dan sumber dari medan kecepatan",
        "Pembaca mampu memilih bentuk teorema, lalu menafsirkan hasilnya.",
        ["Sirkulasi untuk pusaran", "Fluks untuk sumber", "Contoh dua medan kecepatan"],
        "Sirkulasi dibaca sebagai ukuran pusaran, sedangkan fluks sebagai ukuran sumber di dalam wilayah. Pemilihan bentuk teorema "
        "mengikuti besaran yang ditanyakan.",
        "Pertama kenali besaran yang ditanyakan, lalu pilih bentuknya, kemudian tafsirkan hasilnya, misalnya dua medan kecepatan.",
        "Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2π dan fluks 0 pada lingkaran satuan. Latihan: tafsirkan kedua besaran untuk medan "
        "⟨x, y⟩.",
        "Pembahasan tidak membahas aliran tak tetap; medan kecepatan pada contoh tetap.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 7.",
        "Memakai bentuk sirkulasi untuk besaran fluks sehingga tafsirnya tertukar.",
        S1,
    ),
    s(
        "Wilayah dengan sumber di dalam",
        "Pembaca mampu menghitung fluks, lalu membandingkannya dengan besar sumbernya.",
        ["Divergensi positif sebagai sumber", "Fluks sebanding besar sumber", "Contoh medan dengan sumber tetap"],
        "Wilayah yang memuat sumber memiliki fluks positif yang besarnya bergantung pada divergensi dan luas wilayahnya. Perbandingan "
        "itu memperlihatkan peran keduanya.",
        "Pertama hitung divergensinya, lalu kalikan dengan luas wilayahnya, kemudian bandingkan dengan fluks batasnya, misalnya medan "
        "dengan sumber tetap.",
        "Contoh: medan ⟨2x, 2y⟩ memberi fluks 2 dikali luas wilayah. Latihan: hitung fluks pada lingkaran berjari-jari 3.",
        "Pembahasan tidak membahas sumber terlokalisasi; contoh memakai sumber tersebar merata.",
        "Subbab ini memakai Subbab A dan tafsir sumber Buku 23 Bab 3.",
        "Menyamakan fluks dengan divergensi tanpa mengalikannya dengan luas.",
        S2,
    ),
    s(
        "Wilayah dengan putaran merata",
        "Pembaca mampu menghitung sirkulasi, lalu menjelaskan hasilnya sebanding luas.",
        ["Putaran merata di dalam wilayah", "Sirkulasi sebanding luas", "Contoh medan putar tegar"],
        "Wilayah dengan putaran merata memiliki sirkulasi sebanding luasnya. Faktor kesebandingannya adalah nilai putaran lokal "
        "medannya.",
        "Pertama hitung putaran lokalnya, lalu kalikan dengan luas wilayahnya, kemudian periksa satuannya, misalnya medan putar "
        "tegar.",
        "Contoh: putaran 2 pada medan ⟨−y, x⟩ memberi sirkulasi 2π untuk lingkaran satuan. Latihan: hitung untuk luas 9π.",
        "Pembahasan tidak membahas putaran yang berubah tanda; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 6.",
        "Mengalikan putaran dengan keliling sehingga hasilnya terlalu besar.",
        S3,
    ),
    s(
        "Membandingkan dua wilayah pada medan yang sama",
        "Pembaca mampu membandingkan hasil, lalu menjelaskan peran luas.",
        ["Dua wilayah berbeda luas", "Rasio hasil sebanding rasio luas", "Contoh lingkaran dua jari-jari"],
        "Pada medan dengan putaran atau divergensi merata, hasil kedua bentuk teorema sebanding luas wilayahnya. Perbandingan dua "
        "wilayah karena itu sama dengan perbandingan luasnya.",
        "Pertama hitung hasil wilayah pertama, lalu wilayah kedua, kemudian bandingkan rasionya, misalnya lingkaran dua jari-jari.",
        "Contoh: sirkulasi pada lingkaran jari-jari 2 empat kali sirkulasi pada jari-jari 1. Latihan: bandingkan fluks medan "
        "⟨2x, 2y⟩ pada kedua lingkaran itu.",
        "Pembahasan tidak membahas wilayah dengan bentuk berbeda; contoh memakai lingkaran.",
        "Subbab ini memakai Subbab B dan C serta Subbab B Bab 10.",
        "Membandingkan hasil berdasarkan keliling wilayahnya.",
        S1,
    ),
    s(
        "Kasus batas: wilayah yang memuat sumber dan pusaran sekaligus",
        "Pembaca mampu menghitung kedua besaran, lalu menjelaskan bahwa keduanya tidak saling mengganggu.",
        ["Sumber dan putaran dalam satu medan", "Perhitungan kedua bentuk terpisah", "Contoh medan gabungan"],
        "Medan dapat memuat sumber dan putaran sekaligus sehingga kedua bentuk teorema memberi hasil bukan nol. Kedua besaran itu "
        "dihitung terpisah dan tidak saling mengganggu.",
        "Pertama hitung divergensinya, lalu curl-nya, kemudian hitung kedua bentuk teoremanya, misalnya medan gabungan.",
        "Contoh: medan ⟨x − y, x + y⟩ memberi fluks 2π dan sirkulasi 2π pada lingkaran satuan. Latihan: hitung kedua besaran untuk "
        "medan ⟨2x − y, x + 2y⟩.",
        "Pembahasan tidak membahas medan dengan sumber dan putaran yang bergantung posisi; contoh memakai bentuk tetap.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi.",
        "Menganggap medan dengan sumber otomatis tidak berputar.",
        S2,
    ),
)
