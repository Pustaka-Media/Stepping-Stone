# -*- coding: utf-8 -*-
"""bab26_c16.py — Bab 16 Buku 26: Tinjauan Curl, Sirkulasi, dan Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 rangkuman."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Review of Green's Theorem*."

BAB = bab(
    "Tinjauan Kaitan Curl, Sirkulasi, dan Green",
    "Bab ini merangkum hubungan curl lokal dengan sirkulasi global yang diwujudkan teorema Green.",
    "Tanpa rangkuman teorema Stokes; rangkumannya ada pada Buku 27 Bab 13.",
    s(
        "Curl sebagai kerapatan sirkulasi",
        "Pembaca mampu menjelaskan hubungan, lalu memakainya untuk menaksir sirkulasi.",
        ["Curl sebagai putaran per satuan luas", "Penaksiran sirkulasi kecil", "Contoh medan putar tegar"],
        "Curl dapat dibaca sebagai kerapatan sirkulasi sehingga sirkulasi kecil sebanding curl dikali luasnya. Gagasan itu menjelaskan "
        "mengapa integral ganda curl memberi sirkulasi menyeluruh.",
        "Pertama hitung curl-nya, lalu kalikan dengan luas kecil, kemudian bandingkan dengan sirkulasi sesungguhnya, misalnya medan "
        "putar tegar.",
        "Contoh: curl 2 pada medan putar tegar memberi sirkulasi 0,02 pada wilayah seluas 0,01. Latihan: taksir sirkulasi wilayah "
        "seluas 0,5.",
        "Pembahasan tidak membahas penurunan formal kerapatan sirkulasi; gagasannya dipakai secara intuitif.",
        "Subbab ini memakai tafsir curl Buku 23 Bab 7 dan Subbab A Bab 1.",
        "Mengalikan curl dengan keliling alih-alih luas wilayah.",
        S1,
    ),
    s(
        "Alur dari lokal ke global",
        "Pembaca mampu menyusun alur, lalu menjelaskan peran penjumlahan.",
        ["Curl lokal pada setiap titik", "Penjumlahan atas wilayah", "Contoh wilayah terbagi"],
        "Alur dari lokal ke global berjalan melalui penjumlahan curl pada potongan kecil wilayah. Batas dalam potongan saling "
        "meniadakan sehingga yang tersisa hanya batas luar.",
        "Pertama bagi wilayah menjadi potongan, lalu jumlahkan sirkulasi potongannya, kemudian periksa batas dalamnya, misalnya "
        "wilayah terbagi.",
        "Contoh: wilayah yang dibagi dua memberi jumlah sirkulasi sama dengan sirkulasi batas luarnya. Latihan: jelaskan alur untuk "
        "wilayah terbagi empat.",
        "Pembahasan tidak membahas penjumlahan limit secara formal; alurnya dijelaskan melalui potongan berhingga.",
        "Subbab ini memakai Subbab A dan penggabungan wilayah Bab 3.",
        "Menjumlahkan sirkulasi potongan tanpa meniadakan batas dalamnya.",
        S2,
    ),
    s(
        "Rangkuman tiga besaran",
        "Pembaca mampu membandingkan tiga besaran, lalu menyebutkan hubungannya.",
        ["Curl, sirkulasi, dan luas", "Hubungan pada medan putar tetap", "Contoh tiga besaran satu wilayah"],
        "Curl, sirkulasi, dan luas terhubung melalui teorema Green: sirkulasi adalah integral curl atas luas. Rangkuman itu menyatukan "
        "ketiga besaran yang dibahas pada bab-bab sebelumnya.",
        "Pertama hitung curl-nya, lalu sirkulasinya, kemudian hubungkan dengan luasnya, misalnya medan putar tetap.",
        "Contoh: curl 3 pada wilayah seluas 4 memberi sirkulasi 12. Latihan: hitung sirkulasi bila curl 5 dan luas 2.",
        "Pembahasan tidak membahas medan dengan curl berubah tanda; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan B serta Subbab D Bab 6.",
        "Menukar peran curl dan sirkulasi pada rangkuman.",
        S3,
    ),
    s(
        "Rangkuman dua bentuk teorema",
        "Pembaca mampu membandingkan kedua bentuk, lalu memilih yang sesuai.",
        ["Bentuk sirkulasi dan bentuk fluks", "Perbedaan integrannya", "Contoh satu medan dua besaran"],
        "Kedua bentuk teorema Green berbagi wilayah dan orientasi tetapi berbeda integrannya. Rangkuman itu memudahkan pemilihan bentuk "
        "pada soal baru.",
        "Pertama kenali besaran yang dicari, lalu pilih bentuknya, kemudian periksa integrannya, misalnya satu medan dua besaran.",
        "Contoh: medan ⟨x − y, x + y⟩ memberi sirkulasi 2π dan fluks 2π pada lingkaran satuan. Latihan: hitung kedua besaran untuk "
        "medan ⟨2x, −2y⟩.",
        "Pembahasan tidak membahas bentuk ketiga teorema; hanya dua bentuk standar yang dirangkum.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 7.",
        "Memakai integrannya yang satu untuk besaran yang lain.",
        S1,
    ),
    s(
        "Kasus batas: rangkuman yang gagal pada wilayah berlubang",
        "Pembaca mampu membatasi rangkuman, lalu menambahkan batas lubangnya.",
        ["Batas lubang yang harus dihitung", "Rangkuman yang perlu disesuaikan", "Contoh cincin"],
        "Rangkuman curl dan sirkulasi harus disesuaikan pada wilayah berlubang karena batas lubang ikut menyumbang sirkulasi. Tanpa "
        "penyesuaian itu hasilnya terlalu besar.",
        "Pertama hitung batas luarnya, lalu batas lubangnya, kemudian jumlahkan sesuai orientasinya, misalnya cincin.",
        "Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π, bukan 8π. Latihan: sesuaikan rangkuman untuk jari-jari "
        "luar 3 dan dalam 2.",
        "Pembahasan tidak membahas lubang dengan singularitas di dalamnya; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan.",
        "Memakai rangkuman tanpa menghitung batas lubang pada wilayah berlubang.",
        S2,
    ),
)
