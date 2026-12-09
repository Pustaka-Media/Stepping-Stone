# -*- coding: utf-8 -*-
"""bab14_c12.py — Bab 12 Buku 14: Tekanan dan Gaya Hidrostatis pada Permukaan Tegak."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tekanan dan Gaya Hidrostatis pada Permukaan Tegak",
    "Bab ini menghitung gaya yang ditimbulkan fluida pada dinding tegak. Tekanan bertambah dengan kedalaman, sehingga gaya "
    "total menuntut integral, bukan satu perkalian.",
    s(
        "Tekanan hidrostatis dan kedalaman",
        "Pembaca mampu menjelaskan tekanan hidrostatis, lalu menyusun gaya pada potongan dinding.",
        [
            "Tekanan p = ρgh",
            "Gaya pada potongan dinding = tekanan kali luas potongan",
            "Contoh kedalaman 2 m pada air",
        ],
        "Tekanan hidrostatis bertambah sebanding kedalaman. Gaya pada setiap potongan dinding adalah tekanan pada kedalaman "
        "itu dikali luas potongan, sehingga gaya total menjadi integral.",
        "Pertama tentukan kedalaman potongan, lalu hitung tekanannya, kemudian kalikan dengan luas potongannya, misalnya "
        "kedalaman 2 m.",
        "Contoh: pada kedalaman 2 m dalam air, tekanan hidrostatisnya 19.600 pascal dengan ρ = 1.000 dan g = 9,8. Latihan: "
        "hitung tekanan pada kedalaman 3 m.",
        "Pembahasan tidak membahas tekanan atmosfer di atas permukaan; bentuk itu ditambahkan bila diperlukan.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi dasar bab ini.",
        "Memakai tekanan pada dasar untuk seluruh dinding, sehingga gayanya terlalu besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 tekanan hidrostatis.",
    ),
    s(
        "Gaya pada dinding tegak berbentuk persegi",
        "Pembaca mampu menghitung gaya hidrostatis pada dinding persegi, lalu memeriksanya dengan tekanan rata-rata.",
        [
            "Lebar dinding tetap",
            "Integral tekanan terhadap kedalaman",
            "Contoh dinding 4 m kali 3 m berisi air penuh",
        ],
        "Pada dinding persegi, lebarnya tetap sehingga gaya hidrostatis menjadi integral tekanan terhadap kedalaman dikali "
        "lebar. Hasilnya dapat diperiksa dengan tekanan pada kedalaman rata-rata.",
        "Pertama susun tebal potongannya, lalu kalikan dengan tekanan dan lebarnya, kemudian integralkan, misalnya dinding "
        "4 m kali 3 m.",
        "Contoh: dinding berlebar 4 m dan tinggi 3 m yang terisi air penuh menerima gaya 176.400 newton. Latihan: hitung "
        "gaya pada dinding berlebar 2 m dan tinggi 5 m.",
        "Pembahasan tidak membahas dinding miring; bentuk itu menuntut lebar sebagai fungsi kedalaman.",
        "Subbab ini memakai Subbab A dan menjadi penerapan pertama.",
        "Mengalikan tekanan dasar dengan seluruh luas dinding tanpa integral.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 gaya hidrostatis.",
    ),
    s(
        "Gaya pada dinding dengan lebar yang berubah",
        "Pembaca mampu menghitung gaya hidrostatis pada dinding yang lebarnya berubah, lalu menyatakan lebarnya sebagai "
        "fungsi kedalaman.",
        [
            "Lebar sebagai fungsi kedalaman",
            "Integral tekanan kali lebar",
            "Contoh dinding berbentuk trapesium",
        ],
        "Dinding yang lebarnya berubah menuntut lebar sebagai fungsi kedalaman. Integralnya tetap sama, tetapi integrannya "
        "memuat dua fungsi kedalaman.",
        "Pertama nyatakan lebarnya, lalu susun integrannya, kemudian hitung, misalnya dinding trapesium.",
        "Contoh: dinding trapesium dengan lebar atas 6 m, lebar dasar 4 m, dan tinggi 2 m menerima gaya yang dihitung dari "
        "lebar linear. Latihan: susun lebar sebagai fungsi kedalaman untuk trapesium berlebar atas 8 m dan dasar 4 m.",
        "Pembahasan tidak membahas dinding yang lebarnya berubah tidak linear; bentuk itu memakai fungsi yang sesuai.",
        "Subbab ini memakai Subbab B dan menjadi perluasan lebar.",
        "Memakai lebar dasar untuk seluruh dinding, sehingga gayanya terlalu kecil.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 dinding berlebar berubah.",
    ),
    s(
        "Pemeriksaan melalui tekanan pada kedalaman rata-rata",
        "Pembaca mampu memeriksa hasil gaya hidrostatis melalui tekanan pada kedalaman rata-rata, lalu menjelaskan "
        "keterbatasannya.",
        [
            "Tekanan pada kedalaman rata-rata kali luas",
            "Keterbatasan pada dinding melebar",
            "Contoh dinding persegi",
        ],
        "Pada dinding dengan lebar tetap, gaya hidrostatis sama dengan tekanan pada kedalaman rata-rata dikali luas. "
        "Pemeriksaan itu tidak berlaku pada dinding yang lebarnya berubah.",
        "Pertama periksa keseragaman lebarnya, lalu pakai tekanan rata-ratanya, kemudian bandingkan dengan hasil integral, "
        "misalnya dinding persegi.",
        "Contoh: dinding persegi berlebar 4 m dan tinggi 3 m menerima gaya 176.400 newton, sama dengan tekanan pada "
        "kedalaman 1,5 m dikali 12 m². Latihan: periksa hasil dinding berlebar 2 m dan tinggi 5 m.",
        "Pembahasan tidak membahas kedalaman rata-rata pada dinding melebar; bentuk itu memerlukan integral langsung.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil.",
        "Memakai pemeriksaan kedalaman rata-rata pada dinding melebar, sehingga hasilnya tidak sesuai.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 kedalaman rata-rata.",
    ),
    s(
        "Kasus batas: dinding yang hanya terisi sebagian",
        "Pembaca mampu menghitung gaya hidrostatis pada dinding yang terisi sebagian, lalu menyesuaikan batas integralnya.",
        [
            "Batas integral mengikuti tinggi isi",
            "Perbandingan dengan dinding penuh",
            "Contoh dinding 4 m kali 3 m terisi 2 m",
        ],
        "Dinding yang terisi sebagian hanya menerima gaya pada bagian yang terendam. Batas integralnya mengikuti tinggi isi, "
        "bukan tinggi dinding.",
        "Pertama tentukan tinggi isinya, lalu susun batas integralnya, kemudian hitung, misalnya dinding terisi 2 m.",
        "Contoh: dinding berlebar 4 m dan tinggi 3 m yang terisi 2 m menerima gaya 78.400 newton. Latihan: hitung gaya pada "
        "dinding berlebar 3 m dan tinggi 4 m yang terisi 3 m.",
        "Pembahasan tidak membahas fluida berbeda lapisan; bentuk itu dijumlahkan dari beberapa bagian.",
        "Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 15.",
        "Memakai tinggi dinding sebagai batas integral walaupun isinya kurang, sehingga gayanya terlalu besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 dinding terisi sebagian.",
    ),
)
