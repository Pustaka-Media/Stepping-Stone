# -*- coding: utf-8 -*-
"""bab26_c05.py — Bab 5 Buku 26: Menghitung Luas melalui Integral Garis."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 rumus luas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 luas melalui integral garis."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Area by Line Integral*."

BAB = bab(
    "Menghitung Luas melalui Integral Garis Tertutup",
    "Bab ini memakai rumus luas berbasis x dy, y dx, dan setengah selisihnya pada lintasan tertutup.",
    "Tanpa pembahasan luas permukaan; bentuk itu ada pada Buku 21 Bab 7.",
    s(
        "Rumus luas ∮x dy",
        "Pembaca mampu memakai rumus, lalu menghitung luas satu wilayah.",
        ["Rumus ∮x dy", "Orientasi positif", "Contoh segitiga (0, 0), (1, 0), (1, 2)"],
        "Luas wilayah tertutup sama dengan integral garis x dy sepanjang batas positifnya. Rumus itu diperoleh dari teorema Green "
        "dengan P = 0 dan Q = x.",
        "Pertama tentukan batas positifnya, lalu hitung integral x dy tiap segmen, kemudian jumlahkan hasilnya, misalnya segitiga "
        "bersudut tiga titik.",
        "Contoh: segitiga (0, 0), (1, 0), (1, 2) memiliki luas 1 yang juga diperoleh dari ∮x dy. Latihan: hitung luas segitiga "
        "(0, 0), (2, 0), (0, 3).",
        "Pembahasan tidak membahas batas yang berpotongan; contoh memakai batas sederhana.",
        "Subbab ini memakai teorema Green Bab 1 dan luas daerah Buku 20 Bab 2.",
        "Menghitung dengan orientasi negatif sehingga luasnya menjadi negatif.",
        S1,
    ),
    s(
        "Rumus luas ∮−y dx dan bentuk setengah selisih",
        "Pembaca mampu membandingkan tiga rumus, lalu memilih yang paling ringkas.",
        ["Rumus ∮−y dx", "Rumus ½∮(x dy − y dx)", "Contoh lingkaran berjari-jari r"],
        "Luas juga dapat dihitung dengan −y dx atau dengan setengah selisih kedua bentuk. Bentuk setengah selisih sering paling "
        "ringkas pada lintasan melingkar.",
        "Pertama pilih rumus sesuai bentuk batasnya, lalu hitung integralnya, kemudian bandingkan hasilnya, misalnya lingkaran "
        "berjari-jari r.",
        "Contoh: lingkaran berjari-jari r memberi luas πr² melalui ketiga bentuk rumus. Latihan: hitung luas elips dengan bentuk "
        "setengah selisih.",
        "Pembahasan tidak membahas pemilihan rumus secara umum; pemilihan didasarkan pada bentuk batasnya.",
        "Subbab ini memakai Subbab A dan rumus lingkaran Buku 21 Bab 1.",
        "Menjumlahkan kedua bentuk lalu membagi dua, padahal rumusnya memakai selisih.",
        S2,
    ),
    s(
        "Luas wilayah dengan batas bersegmen",
        "Pembaca mampu menghitung luas, lalu memeriksanya dengan rumus geometri.",
        ["Batas bersegmen dan titik sudut", "Pemeriksaan dengan rumus geometri", "Contoh segi banyak"],
        "Luas wilayah bersegmen dihitung per segmen lalu dijumlahkan. Hasilnya diperiksa dengan rumus geometri yang sesuai bentuk "
        "wilayahnya.",
        "Pertama susun segmen batasnya, lalu hitung integral tiap segmen, kemudian periksa dengan rumus geometri, misalnya segi "
        "banyak.",
        "Contoh: persegi satuan memberi luas 1 melalui empat segmen maupun rumus geometri. Latihan: hitung luas segi enam beraturan "
        "berjari-jari 1.",
        "Pembahasan tidak membahas segi banyak dengan sisi lengkung; bentuk itu dipecah pada contoh lain.",
        "Subbab ini memakai Subbab A dan batas bersegmen Bab 4.",
        "Menjumlahkan segmen tanpa memeriksa arah setiap sisinya.",
        S3,
    ),
    s(
        "Luas wilayah berlubang dengan beberapa batas",
        "Pembaca mampu menghitung luas, lalu mengurangkan luas lubangnya.",
        ["Batas luar dan batas lubang", "Pengurangan luas", "Contoh cincin"],
        "Luas wilayah berlubang dihitung dengan menjumlahkan integral garis atas seluruh batasnya, dengan orientasi batas lubang "
        "berlawanan. Hasilnya setara dengan luas luar dikurangi luas lubangnya.",
        "Pertama tentukan orientasi tiap batas, lalu hitung integralnya, kemudian jumlahkan hasilnya, misalnya cincin.",
        "Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi luas 3π. Latihan: hitung luas cincin berjari-jari luar 3 dan dalam 2.",
        "Pembahasan tidak membahas wilayah dengan banyak lubang; contoh memakai satu lubang.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 10.",
        "Menjumlahkan kedua batas dengan orientasi sama sehingga luas lubangnya bertambah.",
        S1,
    ),
    s(
        "Kasus batas: lintasan tertutup yang menempuh wilayah dua kali",
        "Pembaca mampu menjelaskan hasil berlipat, lalu memeriksa batas parameternya.",
        ["Parameter yang menempuh dua kali", "Luas yang berlipat", "Contoh lingkaran dua putaran"],
        "Lintasan yang menempuh batas dua kali menghasilkan luas berlipat dua. Keadaan itu dikenali dari batas parameter yang melebihi "
        "satu putaran.",
        "Pertama periksa batas parameternya, lalu tentukan banyak putarannya, kemudian sesuaikan hasilnya, misalnya lingkaran dua "
        "putaran.",
        "Contoh: lingkaran satuan yang ditempuh dua putaran memberi luas 2π, bukan π. Latihan: hitung untuk tiga putaran.",
        "Pembahasan tidak membahas lintasan yang menempuh sebagian wilayah dua kali; contoh memakai putaran penuh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian luas.",
        "Menerima luas berlipat tanpa memeriksa banyaknya putaran parameternya.",
        S2,
    ),
)
