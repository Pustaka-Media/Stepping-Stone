# -*- coding: utf-8 -*-
"""bab11_c08.py — Bab 8 Buku 11: Penguraian Pecahan Parsial dengan Faktor Linier."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Penguraian Pecahan Parsial dengan Faktor Linier",
    "Bab ini menggarap integran rasional dengan penyebut berfaktor linear berbeda. Penguraian mengubah satu hasil bagi "
    "rumit menjadi beberapa hasil bagi sederhana.",
    s(
        "Syarat derajat dan pemeriksaan awal",
        "Pembaca mampu memeriksa derajat pembilang dan penyebut sebelum menguraikan, lalu menentukan langkah pertama yang "
        "tepat.",
        [
            "Penguraian menuntut derajat pembilang lebih kecil",
            "Pembagian polinomial bila syarat tidak terpenuhi",
            "Contoh (x² + 1)/(x − 1)",
        ],
        "Penguraian pecahan parsial hanya berlaku bila derajat pembilang lebih kecil daripada derajat penyebut. Bila "
        "tidak, pembagian polinomial dilakukan lebih dahulu.",
        "Pertama bandingkan derajatnya, lalu bagi bila perlu, kemudian uraikan sisanya, misalnya (x² + 1)/(x − 1).",
        "Contoh: (x² + 1)/(x − 1) dibagi lebih dahulu menjadi x + 1 + 2/(x − 1). Latihan: periksa derajat "
        "(x³ + 1)/(x² + 1).",
        "Pembahasan tidak membahas pembagian panjang secara rinci; langkahnya sama dengan pembagian polinomial biasa.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi pemeriksaan wajib.",
        "Menguraikan tanpa memeriksa derajat, sehingga bentuk penguraiannya tidak berlaku dan hasilnya salah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 syarat pecahan "
        "parsial.",
    ),
    s(
        "Bentuk penguraian untuk faktor linear berbeda",
        "Pembaca mampu menuliskan bentuk penguraian dengan satu konstanta per faktor linear, lalu menentukan "
        "konstantanya.",
        [
            "Bentuk A/(x − a) + B/(x − b)",
            "Penentuan konstanta melalui substitusi titik nol faktor",
            "Contoh (3x + 5)/((x − 2)(x + 2))",
        ],
        "Setiap faktor linear berbeda menyumbang satu suku dengan satu konstanta. Konstanta ditentukan dengan menyamakan "
        "pembilang atau menyubstitusi titik nol faktor.",
        "Pertama tuliskan bentuk penguraiannya, lalu samakan pembilang, kemudian tentukan konstantanya, misalnya "
        "(3x + 5)/((x − 2)(x + 2)).",
        "Contoh: (3x + 5)/((x − 2)(x + 2)) = (11/4)/(x − 2) + (1/4)/(x + 2). Latihan: uraikan "
        "(x + 3)/((x − 1)(x + 1)).",
        "Pembahasan tidak membahas faktor linear yang jumlahnya banyak; polanya sama dengan satu konstanta per faktor.",
        "Subbab ini memakai Subbab A dan menjadi inti bab ini.",
        "Menuliskan konstanta yang sama untuk dua faktor berbeda, sehingga sistemnya tidak dapat diselesaikan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.4 faktor linear berbeda.",
    ),
    s(
        "Mengintegrasikan hasil penguraian",
        "Pembaca mampu mengintegrasikan setiap suku hasil penguraian sebagai logaritma, lalu menyusun hasil akhirnya.",
        [
            "Setiap suku linear menghasilkan logaritma",
            "Penggabungan hasil dengan konstanta",
            "Contoh integrasi hasil penguraian Subbab B",
        ],
        "Setiap suku berbentuk A/(x − a) menghasilkan A ln|x − a|. Hasil akhirnya adalah jumlah logaritma dari semua "
        "faktor, dengan koefisien masing-masing.",
        "Pertama integrasikan setiap suku, lalu gabungkan hasilnya, kemudian periksa dengan penurunan, misalnya "
        "penguraian Subbab B.",
        "Contoh: ∫(3x + 5)/((x − 2)(x + 2)) dx = (11/4) ln|x − 2| + (1/4) ln|x + 2| + C. Latihan: integrasikan "
        "penguraian (x + 3)/((x − 1)(x + 1)).",
        "Pembahasan tidak membahas penggabungan logaritma menjadi satu suku; bentuk terpisah biasanya lebih terbaca.",
        "Subbab ini memakai Subbab B dan Buku 09 Bab 9.",
        "Menghilangkan nilai mutlak pada argumen logaritma, sehingga hasilnya tidak sah untuk argumen negatif.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 integrasi pecahan parsial.",
    ),
    s(
        "Pemeriksaan hasil penguraian melalui nilai titik",
        "Pembaca mampu memeriksa penguraian dengan menyubstitusi beberapa nilai x, lalu menunjukkan kesesuaian kedua "
        "ruas.",
        [
            "Substitusi nilai uji pada kedua ruas",
            "Pemilihan nilai uji yang menghindari penyebut nol",
            "Contoh pemeriksaan pada penguraian Subbab B",
        ],
        "Penguraian dapat diperiksa dengan menyubstitusi nilai x pada kedua ruas. Kesamaan hasilnya menandakan "
        "konstanta yang diperoleh benar.",
        "Pertama pilih nilai uji yang aman, lalu hitung kedua ruas, kemudian bandingkan hasilnya, misalnya x = 0 pada "
        "penguraian Subbab B.",
        "Contoh: pada x = 0, ruas kiri (3x + 5)/((x − 2)(x + 2)) bernilai −5/4 dan ruas kanan juga −5/4. Latihan: "
        "periksa penguraian itu pada x = 1.",
        "Pembahasan tidak membahas pemeriksaan melalui turunan; cara itu tidak menolong karena yang diperiksa bentuk "
        "aljabarnya.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan murah.",
        "Memilih nilai uji yang membuat penyebut nol, sehingga pemeriksaan tidak dapat dijalankan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.4 pemeriksaan penguraian.",
    ),
    s(
        "Kasus batas: penyebut dengan faktor linear yang tidak tampak",
        "Pembaca mampu memfaktorkan penyebut yang bentuknya belum tampak berfaktor, lalu melanjutkan penguraian dengan "
        "benar.",
        [
            "Pemfaktoran penyebut kuadrat yang dapat difaktorkan",
            "Kesalahan menganggap penyebut tak terfaktorkan",
            "Contoh x² + x − 2",
        ],
        "Sebagian penyebut kuadrat masih dapat difaktorkan atas bilangan real. Penguraian menuntut pemfaktoran itu "
        "dilakukan lebih dahulu.",
        "Pertama periksa diskriminan penyebutnya, lalu faktorkan bila mungkin, kemudian uraikan seperti biasa, misalnya "
        "x² + x − 2.",
        "Contoh: x² + x − 2 = (x + 2)(x − 1) sehingga penguraiannya memakai dua suku linear. Latihan: faktorkan "
        "x² − 5x + 6.",
        "Pembahasan tidak membahas penyebut dengan faktor tak rasional; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 8 dan menjadi jembatan ke Bab 9.",
        "Menganggap penyebut kuadrat selalu tak terfaktorkan, sehingga bentuk penguraiannya salah dari awal.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 pemfaktoran penyebut.",
    ),
)
