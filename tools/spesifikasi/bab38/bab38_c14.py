# -*- coding: utf-8 -*-
"""bab38_c14.py — Bab 14 Buku 38: Prinsip Aksi Stasioner sebagai Pengantar Fisika."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Principle of Least Action*, aksi stasioner dan persamaan gerak."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan prinsip variasi dalam fisika."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan penerapan variasi."
S4 = "Paul's Online Math Notes, *Differential Equations — Modeling*, contoh persamaan gerak."

BAB = bab(
    "Prinsip Aksi Stasioner sebagai Pengantar Fisika",
    "Bab ini mengaitkan persamaan Euler-Lagrange dengan prinsip aksi stasioner yang dipakai fisika, sekaligus menegaskan bahwa "
    "nilai stasioner belum tentu minimum.",
    "Pembahasan dibatasi pada satu partikel dengan satu koordinat dan energi potensial sederhana. Prinsip aksi untuk medan dan "
    "sistem banyak partikel tidak dibahas.",
    s(
        "Bentuk aksi dan fungsi Lagrange",
        "Pembaca mampu menuliskan bentuk aksi dan fungsi Lagrange untuk satu partikel.",
        ["Energi kinetik", "Energi potensial", "Selisih keduanya"],
        "Fungsi Lagrange untuk satu partikel adalah selisih energi kinetik dan energi potensialnya. Aksi adalah integral fungsi "
        "Lagrange terhadap waktu sepanjang lintasan.",
        "Tulis energi kinetiknya, tulis energi potensialnya, susun fungsi Lagrange, lalu tulis integral aksinya.",
        "Contoh: partikel bermassa satu pada pegas berpotensial setengah kuadrat simpangan memiliki fungsi Lagrange tertentu. "
        "Latihan: tulis fungsi Lagrange untuk partikel jatuh bebas.",
        "Pembahasan tidak membahas sistem dengan banyak koordinat; satu koordinat dipakai.",
        "Subbab ini melanjutkan bentuk fungsional Bab 2 dan menjadi kerangka fisika.",
        "Menjumlahkan energi kinetik dan potensial, padahal fungsi Lagrange adalah selisihnya.",
        S1,
    ),
    s(
        "Menurunkan persamaan gerak",
        "Pembaca mampu menurunkan persamaan gerak dari fungsi Lagrange.",
        ["Persamaan Euler-Lagrange", "Turunan parsial", "Persamaan Newton"],
        "Persamaan Euler-Lagrange yang diterapkan pada fungsi Lagrange memberi persamaan gerak partikel. Untuk potensial sederhana, "
        "persamaan itu sama dengan hukum Newton.",
        "Hitung turunan parsial yang diperlukan, susun persamaan Euler-Lagrange, lalu sederhanakan menjadi persamaan gerak.",
        "Contoh: fungsi Lagrange partikel pada pegas dengan kekakuan empat memberi persamaan simpangan dengan turunan kedua sama "
        "dengan minus empat kali simpangannya. Latihan: turunkan persamaan untuk potensial kubik.",
        "Pembahasan tidak membahas gaya tak konservatif; potensial dianggap ada.",
        "Subbab ini melanjutkan Subbab A dan persamaan Euler-Lagrange Bab 4.",
        "Menukar tanda pada suku potensial sehingga persamaan geraknya terbalik.",
        S4,
    ),
    s(
        "Aksi stasioner, bukan selalu minimum",
        "Pembaca mampu menjelaskan mengapa aksi disebut stasioner, bukan minimum.",
        ["Nilai stasioner", "Contoh maksimum", "Istilah yang tepat"],
        "Lintasan yang ditempuh benda membuat aksi bernilai stasioner, tetapi nilainya belum tentu minimum. Pada sebagian selang "
        "waktu, lintasan yang sama justru memberi nilai maksimum atau titik pelana.",
        "Periksa tanda variasi keduanya, bandingkan dengan kemungkinan yang ada, lalu gunakan istilah stasioner.",
        "Contoh: pada selang waktu yang cukup panjang, lintasan gerak dapat memberi aksi maksimum. Latihan: sebutkan istilah yang "
        "tepat untuk nilai semacam itu.",
        "Pembahasan tidak membahas bukti sifat stasioner secara formal; pengantarnya yang dipakai.",
        "Subbab ini melanjutkan Subbab B dan pemeriksaan Bab 12.",
        "Menyebut prinsip aksi minimum untuk semua keadaan, padahal tidak selalu minimum.",
        S3,
    ),
    s(
        "Contoh osilator harmonik",
        "Pembaca mampu menurunkan persamaan osilator harmonik dari prinsip aksi.",
        ["Fungsi Lagrange", "Frekuensi", "Solusi berosilasi"],
        "Fungsi Lagrange osilator harmonik memberi persamaan gerak berosilasi dengan frekuensi yang ditentukan kekakuan dan massa. "
        "Solusinya berupa kosinus dan sinus dengan amplitudo tetap.",
        "Susun fungsi Lagrangenya, turunkan persamaan geraknya, tentukan frekuensinya, lalu tulis solusinya.",
        "Contoh: kekakuan empat dan massa satu memberi frekuensi dua dan periode π. Latihan: tentukan frekuensi untuk kekakuan "
        "sembilan.",
        "Pembahasan tidak membahas redaman; osilator tanpa redaman dipakai.",
        "Subbab ini melanjutkan Subbab B dan getaran bebas Buku 36 Bab 9.",
        "Menghitung frekuensi sebagai kekakuan dibagi massa, bukan akar nisbahnya.",
        S2,
    ),
    s(
        "Batas penggunaan prinsip aksi",
        "Pembaca mampu menyebutkan batas penggunaan prinsip aksi pada buku ini.",
        ["Tanpa gaya tak konservatif", "Satu partikel", "Arah lanjutan"],
        "Prinsip aksi yang dipakai dibatasi pada sistem konservatif dengan satu partikel. Sistem dengan gesekan, medan, dan banyak "
        "partikel menuntut perluasan yang tidak dibahas di buku ini.",
        "Periksa apakah sistemnya konservatif, hitung jumlah partikelnya, lalu tentukan apakah masalahnya tercakup.",
        "Contoh: gerak dengan gesekan tidak dapat ditulis dengan fungsi Lagrange sederhana. Latihan: sebutkan dua sistem yang "
        "berada di luar batas bab ini.",
        "Pembahasan tidak membahas perumusan gaya tak konservatif; batasnya yang ditandai.",
        "Subbab ini menutup Bab 14 dan menyambung ke pendekatan numerik Bab 15.",
        "Memakai prinsip aksi pada sistem bergesekan tanpa penyesuaian.",
        S1,
    ),
)
