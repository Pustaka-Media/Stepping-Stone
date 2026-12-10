# -*- coding: utf-8 -*-
"""bab21_c04.py — Bab 4 Buku 21: Sifat Integral Garis dan Pemotongan Kurva."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 sifat integral garis."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 sifat dan pemotongan kurva."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Line Integrals*, bagian sifat aditif."

BAB = bab(
    "Sifat Integral Garis dan Pemotongan Kurva",
    "Bab ini membahas sifat penjumlahan dan pemotongan kurva menjadi beberapa ruas yang dijumlahkan.",
    "Tanpa orientasi dan tanpa kurva tertutup; keduanya dibahas pada Bab 5.",
    s(
        "Sifat penjumlahan lintasan",
        "Pembaca mampu memakai sifat penjumlahan lintasan, lalu menghitung integral pada kurva bersegmen.",
        [
            "Lintasan gabungan yang bersambung",
            "Titik sambung tanpa panjang tambahan",
            "Contoh kurva berbentuk huruf L",
        ],
        "Integral garis pada lintasan gabungan sama dengan jumlah integral pada setiap ruasnya. Titik sambung tidak menambah "
        "panjang karena hanya berupa satu titik.",
        "Pertama pecah lintasannya di titik sambung, lalu hitung tiap ruas, kemudian jumlahkan hasilnya, misalnya kurva huruf L.",
        "Contoh: kurva huruf L dari (0, 0) ke (1, 0) lalu ke (1, 1) memberi panjang 2. Latihan: hitung panjang kurva huruf L "
        "dari (0, 0) ke (2, 0) lalu ke (2, 3).",
        "Pembahasan tidak membahas lintasan yang berpotongan di tengah; bentuk itu dipecah pada titik potongnya.",
        "Subbab ini memakai penjumlahan lintasan Subbab D Bab 2 dan panjang busur Bab 1.",
        "Menambahkan panjang titik sambung sebagai ruas tambahan, sehingga panjangnya kelebihan.",
        S1,
    ),
    s(
        "Kelinearan dan pengeluaran konstanta",
        "Pembaca mampu memakai kelinearan integral garis, lalu mengeluarkan konstanta dari integralnya.",
        [
            "Pengeluaran konstanta pengali",
            "Penjumlahan dua fungsi",
            "Contoh 3x + 2y pada ruas satuan",
        ],
        "Integral garis bersifat linear sehingga konstanta dapat dikeluarkan dan dua fungsi dapat dipisah. Sifat itu berlaku "
        "pada lintasan mana pun.",
        "Pertama keluarkan konstantanya, lalu pisahkan sukunya, kemudian hitung masing-masing, misalnya 3x + 2y pada ruas "
        "satuan.",
        "Contoh: integral 3x + 2y pada ruas dari (0, 0) ke (1, 1) bernilai 5√2/2 ≈ 3,54. Latihan: hitung integral 2x + y pada "
        "ruas yang sama.",
        "Pembahasan tidak membahas fungsi yang tidak kontinu; fungsi selalu dianggap kontinu pada lintasannya.",
        "Subbab ini memakai kelinearan Subbab D Bab 2 dan Subbab A.",
        "Mengeluarkan konstanta dari dalam akar, sehingga unsurnya berubah.",
        S2,
    ),
    s(
        "Pemotongan kurva di titik sudut",
        "Pembaca mampu memotong kurva di titik sudut, lalu menghitung integral dengan parameterisasi berbeda tiap ruas.",
        [
            "Parameterisasi terpisah untuk tiap ruas",
            "Titik sudut sebagai batas bersama",
            "Contoh segitiga dengan tiga ruas",
        ],
        "Kurva bersudut dipotong di titik sudutnya karena arahnya berubah di sana. Setiap ruas memakai parameterisasi sendiri, "
        "lalu hasilnya dijumlahkan.",
        "Pertama tandai titik sudutnya, lalu parameterisasi tiap ruas, kemudian jumlahkan hasilnya, misalnya segitiga dengan "
        "tiga ruas.",
        "Contoh: segitiga (0, 0), (1, 0), (0, 1) memiliki keliling 2 + √2 ≈ 3,41. Latihan: hitung keliling segitiga (0, 0), "
        "(2, 0), (0, 2).",
        "Pembahasan tidak membahas kurva yang sudutnya membulat; bentuk itu dihitung sebagai satu parameterisasi halus.",
        "Subbab ini memakai Subbab A dan parameterisasi ruas Bab 3.",
        "Memakai satu parameterisasi untuk dua ruas bersudut, sehingga arah di titik sudut terlewat.",
        S3,
    ),
    s(
        "Sifat pembandingan dan taksiran",
        "Pembaca mampu memakai sifat pembandingan, lalu menaksir integral garis dari nilai fungsinya.",
        [
            "Ketaksamaan antarintegran",
            "Taksiran dengan panjang lintasan",
            "Contoh f = 1 dan g = 1 + x pada ruas satuan",
        ],
        "Integran yang lebih besar pada seluruh lintasan memberi integral yang lebih besar pula. Sifat itu dipakai menaksir "
        "hasil tanpa menghitung penuh.",
        "Pertama bandingkan integrannya, lalu hitung integral pembandingnya, kemudian simpulkan arah ketaksamaannya, misalnya "
        "f = 1 dan g = 1 + x.",
        "Contoh: integral 1 + x pada ruas satuan lebih besar daripada integral 1 karena x ≥ 0 pada ruas itu. Latihan: bandingkan "
        "integral 2 dan 2 + y pada ruas yang sama.",
        "Pembahasan tidak membahas pembandingan dengan integran yang berganti tanda; integran pada contoh selalu positif.",
        "Subbab ini memakai Subbab B dan ketaksamaan Buku 19 Bab 6.",
        "Membandingkan nilai fungsi di satu titik saja, sehingga arah ketaksamaannya belum tentu berlaku.",
        S1,
    ),
    s(
        "Pemeriksaan hasil pemotongan",
        "Pembaca mampu memeriksa hasil pemotongan, lalu mencocokkan jumlah panjang ruasnya.",
        [
            "Pemeriksaan panjang total",
            "Pemeriksaan titik sambung",
            "Contoh kurva huruf L",
        ],
        "Hasil pemotongan diperiksa dengan menjumlahkan panjang setiap ruas dan mencocokkannya dengan panjang total. Titik "
        "sambung yang terlewat membuat panjangnya lebih kecil.",
        "Pertama jumlahkan panjang tiap ruas, lalu bandingkan dengan panjang total, kemudian periksa titik sambungnya, misalnya "
        "kurva huruf L.",
        "Contoh: kurva huruf L dari (0, 0) ke (1, 0) dan ke (1, 1) memiliki panjang total 2 yang sama dengan jumlah kedua "
        "ruasnya. Latihan: periksa panjang kurva dari (0, 0) ke (3, 0) dan ke (3, 4).",
        "Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A dan C serta taksiran Bab 2.",
        "Menerima panjang total yang lebih kecil daripada jumlah ruasnya karena salah satu ruas terlewat.",
        S2,
    ),
    s(
        "Kasus batas: ruas yang panjangnya nol",
        "Pembaca mampu mengenali ruas berpanjang nol, lalu menjelaskan mengapa sumbangannya nol.",
        [
            "Ruas dengan titik ujung berimpit",
            "Sumbangan nol pada integral",
            "Contoh ruas dari (1, 1) ke (1, 1)",
        ],
        "Ruas yang titik ujungnya berimpit memiliki panjang nol sehingga sumbangannya pada integral juga nol. Ruas seperti itu "
        "tidak mengubah hasil dan sebaiknya dihilangkan dari penulisan.",
        "Pertama periksa titik ujung setiap ruasnya, lalu hilangkan ruas berpanjang nol, kemudian jumlahkan sisanya, misalnya "
        "ruas dari (1, 1) ke (1, 1).",
        "Contoh: ruas dari (1, 1) ke (1, 1) menyumbang nol sehingga tidak mengubah integral pada lintasan gabungan. Latihan: "
        "periksa lintasan yang memuat ruas dari (2, 0) ke (2, 0).",
        "Pembahasan tidak membahas ruas yang panjangnya menuju nol tetapi tidak nol; bentuk itu tetap dihitung.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian sifat integral garis.",
        "Menghitung ruas berpanjang nol sebagai ruas biasa, sehingga muncul sumbangan palsu.",
        S3,
    ),
)
