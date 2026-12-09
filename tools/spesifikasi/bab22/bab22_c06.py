# -*- coding: utf-8 -*-
"""bab22_c06.py — Bab 6 Buku 22: Jenis Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 jenis medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 contoh medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Kinds of Vector Fields*."

BAB = bab(
    "Jenis Medan: Kekuatan, Kecepatan, dan Gradien",
    "Bab ini membedakan medan gaya, medan kecepatan, dan medan gradien lewat contoh masing-masing.",
    "Tanpa perhitungan kerja dan fluks; kedua besaran itu dibahas pada Buku 24 dan Buku 27.",
    s(
        "Medan gaya dan tafsir kekuatannya",
        "Pembaca mampu mengenali medan gaya, lalu menjelaskan arti arah dan besarnya pada satu titik.",
        ["Gaya sebagai vektor berarah", "Medan gaya bergantung posisi", "Contoh gaya pegas Hooke"],
        "Medan gaya memasangkan setiap titik dengan vektor gaya yang bekerja pada benda di titik itu. Arahnya menyatakan arah "
        "dorongan dan besarnya menyatakan kekuatan.",
        "Pertama kenali besaran fisisnya, lalu tuliskan komponen gayanya, kemudian tafsirkan arahnya pada satu titik, misalnya "
        "gaya pegas Hooke.",
        "Contoh: gaya pegas F = ⟨−k x, 0⟩ pada x = 2 dengan k = 3 memberi gaya −6 satuan ke arah sumbu x. Latihan: tafsirkan gaya "
        "itu pada x = −1.",
        "Pembahasan tidak membahas dinamika gerak benda; yang dibahas hanya medannya sebagai objek matematis.",
        "Subbab ini memakai medan vektor Bab 5 dan hukum Hooke Buku 14 Bab 1.",
        "Menafsirkan arah gaya sebagai arah gerak, padahal gerak juga ditentukan kecepatan awal.",
        S1,
    ),
    s(
        "Medan kecepatan aliran",
        "Pembaca mampu membaca medan kecepatan, lalu membedakannya dari medan gaya melalui satuannya.",
        ["Kecepatan sebagai laju berarah", "Satuan panjang per waktu", "Contoh aliran berputar"],
        "Medan kecepatan menyatakan laju dan arah gerak partikel fluida pada setiap titik. Satuannya panjang per waktu sehingga "
        "berbeda dari medan gaya.",
        "Pertama periksa satuannya, lalu baca arah vektornya, kemudian hubungkan dengan pola aliran, misalnya aliran berputar.",
        "Contoh: medan kecepatan ⟨−y, x⟩ pada titik (1, 0) mengalir ke arah sumbu y. Latihan: tentukan arah aliran pada titik "
        "(0, 1).",
        "Pembahasan tidak membahas persamaan Navier-Stokes; aliran di sini hanya dibaca dari medannya.",
        "Subbab ini memakai Subbab A dan tafsir laju Bab 5.",
        "Menukar medan kecepatan dengan medan perpindahan, sehingga satuannya tidak lagi panjang per waktu.",
        S2,
    ),
    s(
        "Medan gradien dan medan konservatif",
        "Pembaca mampu membedakan medan gradien, lalu menjelaskan ciri yang membedakannya.",
        ["Medan gradien berasal dari fungsi skalar", "Ciri putaran yang lenyap", "Contoh medan radial"],
        "Medan gradien selalu berbentuk ∇f sehingga berasal dari satu fungsi skalar. Ciri pembedanya adalah tidak adanya putaran "
        "lokal, yang diuji dengan curl pada Buku 23.",
        "Pertama cari fungsi skalar pembangkitnya, lalu periksa apakah medan itu dapat ditulis sebagai gradien, kemudian uji "
        "cirinya, misalnya medan radial.",
        "Contoh: medan ⟨2x, 2y⟩ adalah gradien f = x² + y² sehingga termasuk medan gradien. Latihan: periksa apakah ⟨y, x⟩ "
        "merupakan medan gradien.",
        "Pembahasan tidak membahas uji konservatif secara rinci; uji itu ada pada Buku 25.",
        "Subbab ini memakai gradien Bab 5 dan medan radial Bab 13.",
        "Menganggap semua medan berbentuk radial sebagai medan gradien tanpa memeriksa bentuk fungsinya.",
        S3,
    ),
    s(
        "Membandingkan tiga jenis medan pada satu titik",
        "Pembaca mampu membandingkan tiga jenis medan, lalu memilih tafsir yang sesuai dengan konteksnya.",
        ["Perbandingan satuan dan arah", "Kesesuaian tafsir dengan konteks", "Contoh satu titik pada tiga medan"],
        "Ketiga jenis medan dibedakan dari satuan, sumber, dan tafsirnya. Pemilihan tafsir harus sesuai konteks soal, bukan "
        "sekadar bentuk aljabarnya.",
        "Pertama baca konteks soalnya, lalu periksa satuannya, kemudian pilih tafsirnya, misalnya satu titik pada tiga medan.",
        "Contoh: pada titik (1, 1), medan ⟨1, 1⟩ dapat berarti gaya 1 newton, kecepatan 1 m/s, atau gradien bernilai 1. Latihan: "
        "tentukan tafsir medan ⟨−2, 0⟩ pada konteks aliran.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan mengikuti konteks soal.",
        "Subbab ini memakai Subbab A sampai C dan menutup rangkaian jenis medan.",
        "Memberi tafsir gaya pada medan yang satuannya panjang per waktu, sehingga konteksnya tidak sesuai.",
        S1,
    ),
    s(
        "Kasus batas: medan yang berubah jenis karena konteks",
        "Pembaca mampu mengenali medan yang berubah tafsir, lalu menjelaskan peran konteks dalam penamaannya.",
        ["Bentuk aljabar yang sama, tafsir berbeda", "Peran satuan dalam penamaan", "Contoh medan ⟨−y, x⟩"],
        "Bentuk aljabar yang sama dapat menjadi medan gaya atau medan kecepatan bergantung satuan yang dipakai. Nama medan "
        "ditentukan konteks, bukan bentuk rumusnya.",
        "Pertama periksa satuannya, lalu tentukan konteksnya, kemudian namai medannya, misalnya ⟨−y, x⟩ pada dua konteks.",
        "Contoh: ⟨−y, x⟩ dapat menjadi medan kecepatan pusaran atau medan gaya sentripetal bergantung satuannya. Latihan: tentukan "
        "nama medan ⟨x, 0⟩ pada konteks medan listrik.",
        "Pembahasan tidak membahas medan listrik dan magnet secara fisis; contohnya hanya dipakai sebagai konteks penamaan.",
        "Subbab ini memakai Subbab A sampai D dan menutup Bab 6.",
        "Menamai medan hanya dari bentuk aljabarnya tanpa memeriksa satuan dan konteksnya.",
        S2,
    ),
)
