# -*- coding: utf-8 -*-
"""bab24_c08.py — Bab 8 Buku 24: Pendahuluan Sirkulasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 sirkulasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 sirkulasi aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Circulation*."

BAB = bab(
    "Pendahuluan Sirkulasi dan Medan Kekuatan Putar",
    "Bab ini memperkenalkan integral garis tertutup sebagai sirkulasi pada medan berputar.",
    "Tanpa hubungan sirkulasi dengan curl melalui teorema; hubungan itu ada pada Buku 27.",
    s(
        "Sirkulasi sebagai ukuran putaran menyeluruh",
        "Pembaca mampu menghitung sirkulasi, lalu menjelaskan bedanya dari putaran lokal.",
        ["Sirkulasi sebagai integral tertutup", "Ukuran menyeluruh, bukan lokal", "Contoh aliran berputar tegar"],
        "Sirkulasi adalah integral garis medan sepanjang kurva tertutup. Nilainya mengukur putaran menyeluruh sepanjang kurva, bukan "
        "putaran pada satu titik.",
        "Pertama pilih kurva tertutupnya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya aliran berputar tegar.",
        "Contoh: medan ⟨−y, x⟩ pada lingkaran berjari-jari 1 memberi sirkulasi 2π, sedangkan pada jari-jari 2 memberi 8π. Latihan: "
        "hitung pada jari-jari 3.",
        "Pembahasan tidak membahas sirkulasi pada kurva ruang; contoh dibatasi kurva bidang.",
        "Subbab ini memakai integral tertutup Bab 5 dan tafsir putaran Buku 23 Bab 7.",
        "Menganggap sirkulasi bergantung panjang kurva saja, padahal juga bergantung medannya.",
        S1,
    ),
    s(
        "Sirkulasi pada medan seragam dan radial",
        "Pembaca mampu menyimpulkan sirkulasi nol, lalu menjelaskan alasannya.",
        ["Medan seragam pada kurva tertutup", "Medan radial pada lingkaran berpusat", "Contoh dua medan"],
        "Medan seragam memberi sirkulasi nol pada kurva tertutup mana pun, dan medan radial memberi sirkulasi nol pada lingkaran "
        "berpusat. Keduanya tidak memiliki komponen searah keliling.",
        "Pertama periksa arah medannya, lalu bandingkan dengan arah keliling, kemudian simpulkan hasilnya, misalnya dua medan "
        "tersebut.",
        "Contoh: medan ⟨3, 1⟩ dan medan ⟨x, y⟩ keduanya memberi sirkulasi nol pada lingkaran berpusat di titik asal. Latihan: "
        "periksa sirkulasi medan ⟨2x, 2y⟩ pada lingkaran berjari-jari 4.",
        "Pembahasan tidak membahas kurva tertutup yang tidak berpusat pada asal; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan pola medan Buku 22 Bab 13.",
        "Menyimpulkan sirkulasi nol karena medannya nol, padahal hanya arahnya yang tegak lurus.",
        S2,
    ),
    s(
        "Sirkulasi dan pemilihan arah putar",
        "Pembaca mampu menentukan tanda sirkulasi, lalu menghubungkannya dengan arah putar medan.",
        ["Tanda positif pada arah berlawanan jarum jam", "Tanda negatif pada arah sebaliknya", "Contoh dua arah putar"],
        "Sirkulasi bertanda positif bila medan mendukung arah putar berlawanan jarum jam, dan negatif bila mendukung arah "
        "sebaliknya. Tanda itu menyatakan arah putaran medannya.",
        "Pertama tentukan arah putarnya, lalu hitung integralnya, kemudian periksa tandanya, misalnya dua arah putar berbeda.",
        "Contoh: medan ⟨y, −x⟩ pada lingkaran berlawanan jarum jam memberi −2π. Latihan: tentukan tanda sirkulasi medan ⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas penetapan arah pada kurva yang tidak sederhana; contoh memakai lingkaran.",
        "Subbab ini memakai Subbab A dan orientasi Bab 3.",
        "Membuang tanda negatif karena menganggap sirkulasi besaran panjang.",
        S3,
    ),
    s(
        "Sirkulasi pada medan putar tak seragam",
        "Pembaca mampu menghitung sirkulasi medan tak seragam, lalu membandingkan hasil dua jari-jari.",
        ["Kekuatan putar yang bergantung jarak", "Perbandingan dua jari-jari", "Contoh F = ⟨−y, x⟩/r"],
        "Pada medan putar tak seragam, sirkulasi bergantung pada jari-jari kurvanya. Perbandingan dua jari-jari memperlihatkan pola "
        "ketergantungan itu.",
        "Pertama parameterisasi lingkarannya, lalu hitung integralnya, kemudian bandingkan dua jari-jari, misalnya "
        "F = ⟨−y, x⟩/r.",
        "Contoh: F = ⟨−y, x⟩/r memberi sirkulasi 2πR pada lingkaran berjari-jari R sehingga nilainya naik sebanding jari-jari. "
        "Latihan: hitung sirkulasi medan ⟨−y, x⟩/r² pada jari-jari 2.",
        "Pembahasan tidak membahas medan dengan singularitas di dalam kurva; bentuk itu ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab A dan pola sirkular Buku 22 Bab 13.",
        "Menganggap sirkulasi selalu sebanding jari-jari, padahal sebagian medan memberi nilai tetap.",
        S1,
    ),
    s(
        "Kasus batas: sirkulasi nol dengan medan berputar",
        "Pembaca mampu menjelaskan sirkulasi nol, lalu memakai dua putaran berlawanan sebagai pemeriksaan.",
        ["Putaran berlawanan yang saling meniadakan", "Kurva tertutup berlekuk", "Contoh kurva berbentuk angka delapan"],
        "Sebagian kurva tertutup berlekuk menghasilkan sirkulasi nol meskipun medan berputar, karena bagian yang satu meniadakan "
        "bagian lainnya. Keadaan itu dikenali dari arah putaran pada kedua lengkungannya.",
        "Pertama periksa arah putaran pada tiap lengkungan, lalu hitung sumbangannya, kemudian jumlahkan hasilnya, misalnya kurva "
        "berbentuk angka delapan.",
        "Contoh: kurva angka delapan pada medan ⟨−y, x⟩ memberi sirkulasi nol karena kedua lengkungannya berlawanan arah. Latihan: "
        "periksa kurva dua lingkaran terpisah yang dihubungkan.",
        "Pembahasan tidak membahas kurva dengan bilangan lilit yang lebih besar dari satu; bentuk itu tidak muncul.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian sirkulasi.",
        "Menyimpulkan medan tidak berputar karena sirkulasinya nol pada satu kurva berlekuk.",
        S2,
    ),
    s(
        "Sirkulasi pada lintasan bersegmen tertutup",
        "Pembaca mampu menghitung sirkulasi segi banyak, lalu memeriksanya dengan arah putar bakunya.",
        ["Segi banyak sebagai lintasan tertutup", "Arah putar berlawanan jarum jam", "Contoh persegi satuan"],
        "Sirkulasi pada segi banyak dihitung per sisi lalu dijumlahkan dengan tanda sesuai arah putarnya. Arah berlawanan jarum jam "
        "dipakai sebagai arah baku.",
        "Pertama tentukan arah putarnya, lalu hitung tiap sisi, kemudian jumlahkan hasilnya, misalnya persegi satuan.",
        "Contoh: medan ⟨−y, x⟩ pada persegi satuan berlawanan jarum jam memberi sirkulasi 2. Latihan: hitung pada persegi berukuran "
        "dua satuan.",
        "Pembahasan tidak membahas segi banyak yang tidak beraturan; contoh memakai persegi dan segitiga.",
        "Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4.",
        "Menjumlahkan panjang sisi sebagai pengganti sirkulasinya.",
        S3,
    ),
)
