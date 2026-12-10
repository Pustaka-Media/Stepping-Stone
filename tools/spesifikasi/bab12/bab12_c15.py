# -*- coding: utf-8 -*-
"""bab12_c15.py — Bab 15 Buku 12: Tafsiran Geometri dan Fisis Integral Tak Wajar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tafsiran Geometri dan Fisis Integral Tak Wajar",
    "Bab ini memberi makna pada nilai yang diperoleh. Tafsiran geometri menjelaskan mengapa luas dapat berhingga, dan "
    "tafsiran fisis menjelaskan mengapa jumlah total sepanjang waktu tak berhingga juga dapat berhingga.",
    s(
        "Luas daerah yang memanjang tanpa batas",
        "Pembaca mampu menafsirkan integral tak wajar sebagai luas daerah, lalu menjelaskan mengapa luasnya dapat "
        "berhingga.",
        [
            "Daerah yang memanjang ke arah mendatar",
            "Daerah yang meninggi ke arah tegak",
            "Contoh 1/x² dan 1/√x",
        ],
        "Daerah di bawah kurva dapat memanjang tanpa batas ke arah mendatar atau tegak. Pada kedua keadaan itu luasnya "
        "masih mungkin berhingga bila pelebaran atau penyempitannya cukup cepat menyempit.",
        "Pertama tentukan arah pemanjangannya, lalu taksir penyempitannya, kemudian bandingkan dengan hasil hitung, "
        "misalnya 1/x².",
        "Contoh: daerah di bawah 1/x² pada [1, ∞) luasnya 1, dan daerah di bawah 1/√x pada (0, 1] luasnya 2. Latihan: "
        "taksir luas di bawah 1/x³ pada [1, ∞).",
        "Pembahasan tidak membahas luas daerah yang tidak terdefinisi karena kurvanya berayun; bentuk itu dibahas pada "
        "Bab 13.",
        "Subbab ini memakai Bab 12 Subbab A dan B.",
        "Menganggap daerah yang memanjang tanpa batas selalu memiliki luas tak berhingga.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 tafsiran luas.",
    ),
    s(
        "Jumlah total sepanjang waktu tak berhingga",
        "Pembaca mampu menafsirkan integral tak wajar sebagai jumlah total, lalu memeriksa kewajaran nilainya.",
        [
            "Laju sebagai integran",
            "Jumlah total sebagai nilai integral",
            "Contoh laju peluruhan",
        ],
        "Integral tak wajar atas laju memberi jumlah total sepanjang waktu tak berhingga. Nilainya dapat berhingga bila "
        "lajunya meluruh cukup cepat.",
        "Pertama tafsirkan integrannya sebagai laju, lalu hitung integralnya, kemudian periksa satuannya, misalnya laju "
        "peluruhan.",
        "Contoh: laju 4e^{−0,25t} satuan per jam menghasilkan total 16 satuan. Latihan: hitung total laju 6e^{−0,3t}.",
        "Pembahasan tidak membahas model diskret; bentuk itu menjadi bahan cabang Probabilitas.",
        "Subbab ini memakai Subbab A dan Buku 10 Bab 9.",
        "Menafsirkan hasil tanpa memeriksa satuannya, sehingga angkanya tidak bermakna.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 tafsiran jumlah total.",
    ),
    s(
        "Nilai rata-rata pada selang tak berhingga",
        "Pembaca mampu menaksir nilai rata-rata fungsi pada selang tak berhingga, lalu menyatakan syarat keberadaannya.",
        [
            "Perbandingan integral dengan panjang selang",
            "Syarat agar rata-ratanya berhingga",
            "Contoh 1/x² pada [1, R]",
        ],
        "Nilai rata-rata pada selang tak berhingga membandingkan integral dengan panjang selangnya. Bila integralnya "
        "berhingga sedangkan panjang selangnya tak berhingga, rata-ratanya menuju nol.",
        "Pertama hitung integralnya, lalu bagi dengan panjang selangnya, kemudian ambil limitnya, misalnya 1/x².",
        "Contoh: rata-rata 1/x² pada [1, R] adalah (1 − 1/R)/(R − 1) yang menuju nol ketika R membesar. Latihan: taksir "
        "rata-rata 1/x pada [1, R].",
        "Pembahasan tidak membahas nilai rata-rata pada sebaran peluang; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 17.",
        "Membagi integral berhingga dengan panjang selang berhingga, sehingga rata-ratanya tidak sesuai definisi.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 rata-rata selang tak hingga.",
    ),
    s(
        "Penggunaan pada model yang jujur",
        "Pembaca mampu memakai integral tak wajar pada model sederhana tanpa melampaui keberlakuan modelnya, lalu "
        "menyatakan batas tafsirannya.",
        [
            "Batas keberlakuan model fisis",
            "Bahaya menafsirkan ekor jauh secara harfiah",
            "Contoh model peluruhan jangka panjang",
        ],
        "Model fisis sering hanya berlaku pada rentang terbatas, walaupun rumusnya dapat diintegralkan sampai tak "
        "berhingga. Tafsiran hasilnya harus disertai catatan tentang batas keberlakuan itu.",
        "Pertama tentukan rentang keberlakuan model, lalu hitung integralnya, kemudian nyatakan batas tafsirannya, "
        "misalnya model peluruhan.",
        "Contoh: total 16 satuan pada model peluruhan mewakili jangka panjang, bukan jaminan bahwa model tetap berlaku. "
        "Latihan: tuliskan catatan batas untuk model laju 2e^{−0,1t}.",
        "Pembahasan tidak membahas validasi model melalui data; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab B dan menjadi peringatan tafsiran.",
        "Menafsirkan ekor tak berhingga secara harfiah, seolah-olah model tetap berlaku sepanjang masa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 batas keberlakuan model.",
    ),
    s(
        "Kasus batas: tafsiran yang menuntut satuan berbeda",
        "Pembaca mampu memeriksa kesesuaian satuan pada tafsiran hasil, lalu menemukan sumber ketidaksesuaiannya.",
        [
            "Satuan integran dan satuan diferensial",
            "Contoh laju per jam dan waktu dalam hari",
            "Pemeriksaan satuan sebelum pelaporan",
        ],
        "Satuan hasil integral adalah hasil kali satuan integran dan satuan diferensial. Ketidaksesuaian satuan menandakan "
        "ada faktor konversi yang terlewat.",
        "Pertama periksa satuan integrannya, lalu periksa satuan diferensialnya, kemudian kalikan dan sesuaikan, misalnya "
        "laju per jam.",
        "Contoh: laju 4 satuan per jam yang diintegralkan terhadap waktu dalam hari, misalnya 4e^{−0,25t} dengan t "
        "dalam jam, memerlukan konversi 24 sebelum hasilnya dibaca per hari. Latihan: periksa satuan hasil untuk laju "
        "3 liter per menit terhadap waktu dalam jam.",
        "Pembahasan tidak membahas konversi satuan secara rinci; konversi itu menjadi bahan pelajaran fisika.",
        "Subbab ini menutup Bab 15 dan menjadi peringatan bagi Bab 18.",
        "Melaporkan hasil tanpa memeriksa satuan, sehingga angkanya keliru sebesar faktor konversi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 satuan hasil.",
    ),
)
