# -*- coding: utf-8 -*-
"""bab21_c16.py — Bab 16 Buku 21: Kesalahan Umum Integral Garis dan Permukaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 dan §16.7 kesalahan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 dan §6.6 pemeriksaan langkah."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors in Line and Surface Integrals*."

BAB = bab(
    "Kesalahan Umum Integral Garis dan Permukaan",
    "Bab ini menghimpun kesalahan seperti lupa parameterisasi, normal terbalik, dan batas parameter yang salah.",
    "Tanpa daftar kesalahan pada medan vektor; kesalahan itu dibahas pada buku berikutnya.",
    s(
        "Lupa parameterisasi kurva",
        "Pembaca mampu mengenali kesalahan lupa parameterisasi, lalu memperbaikinya sebelum mengintegralkan.",
        [
            "Integran yang masih memuat x dan y",
            "Batas integrasi yang tidak jelas",
            "Contoh pengintegralan langsung pada ruas",
        ],
        "Kesalahan ini muncul saat integrannya masih memuat peubah bebas tanpa parameter. Akibatnya batas integrasinya tidak "
        "terdefinisi dan hasilnya tidak bermakna.",
        "Pertama periksa peubah pada integrannya, lalu parameterisasi kurvanya, kemudian tentukan batasnya, misalnya "
        "pengintegralan langsung pada ruas.",
        "Contoh: integrannya masih memuat x dan y pada ruas garis, sehingga parameterisasinya belum dipakai. Latihan: periksa "
        "integran pada integral garis sepanjang lingkaran.",
        "Pembahasan tidak membahas parameterisasi yang rumit; contoh kesalahannya memakai kurva baku.",
        "Subbab ini memakai parameterisasi Bab 3 dan integral garis Bab 2.",
        "Mengintegralkan terhadap x lalu memakai batas titik ujung, sehingga nilainya bukan integral garis.",
        S1,
    ),
    s(
        "Lupa unsur ds",
        "Pembaca mampu mengenali kesalahan lupa unsur ds, lalu memeriksa satuannya.",
        [
            "Integran terintegral tanpa panjang turunan",
            "Satuan hasil yang tidak sesuai",
            "Contoh fungsi tetap pada kurva",
        ],
        "Kesalahan ini muncul saat integrannya diintegralkan terhadap parameter tanpa panjang turunannya. Satuannya menjadi "
        "salah karena tidak ada faktor panjang.",
        "Pertama periksa unsurnya, lalu bandingkan satuannya, kemudian tambahkan panjang turunannya, misalnya fungsi tetap pada "
        "kurva.",
        "Contoh: integral f = 1 pada ruas panjang 3 harus bernilai 3, bukan 1 karena unsurnya ds. Latihan: periksa hasil integral "
        "f = 2 pada ruas panjang 5.",
        "Pembahasan tidak membahas unsur ds pada permukaan; unsurnya dibahas pada Bab 8.",
        "Subbab ini memakai Subbab A dan unsur ds Bab 2.",
        "Menganggap dt sama dengan ds pada kurva yang ditempuh dengan kecepatan bukan satu.",
        S2,
    ),
    s(
        "Normal terbalik pada integral permukaan",
        "Pembaca mampu mengenali normal terbalik, lalu memeriksa arahnya pada seluruh permukaan.",
        [
            "Tanda hasil yang berlawanan",
            "Pemeriksaan arah pada tiap bagian",
            "Contoh tutup dan selimut tabung",
        ],
        "Normal yang terbalik tidak mengubah luas, tetapi membalik tanda pada besaran berorientasi. Kesalahan itu dikenali dari "
        "tanda hasil yang berlawanan dengan perkiraan.",
        "Pertama periksa arah normal tiap bagian, lalu bandingkan tandanya, kemudian betulkan yang terbalik, misalnya tutup dan "
        "selimut tabung.",
        "Contoh: tutup tabung memakai normal tegak, sedangkan selimutnya mendatar, sehingga tandanya harus diperiksa terpisah. "
        "Latihan: periksa arah normal pada bola berongga.",
        "Pembahasan tidak membahas penyesuaian tanda pada teorema; bahasan itu ada pada Buku 28.",
        "Subbab ini memakai Subbab B dan orientasi permukaan Bab 12.",
        "Memakai satu normal untuk seluruh bagian permukaan, sehingga tandanya berlompatan.",
        S3,
    ),
    s(
        "Batas parameter yang salah",
        "Pembaca mampu mengenali batas parameter yang salah, lalu mencocokkannya dengan gambar kurvanya.",
        [
            "Batas yang tidak menutupi kurva penuh",
            "Batas yang melebihi satu putaran",
            "Contoh lingkaran dan heliks",
        ],
        "Batas parameter yang salah membuat kurvanya hanya tertempuh sebagian atau berulang. Pencocokan dengan gambar kurva "
        "menjadi cara tercepat menemukannya.",
        "Pertama gambar kurvanya, lalu periksa batas parameternya, kemudian sesuaikan batasnya, misalnya lingkaran dan heliks.",
        "Contoh: lingkaran penuh memerlukan batas 0 sampai 2π, bukan 0 sampai π. Latihan: periksa batas untuk satu putaran "
        "heliks.",
        "Pembahasan tidak membahas kurva yang batasnya bergantung pada sudut; bentuk itu ada pada Bab 13.",
        "Subbab ini memakai Subbab A dan batas parameter Bab 3.",
        "Memakai batas 0 sampai π untuk lingkaran penuh, sehingga hasilnya setengah.",
        S1,
    ),
    s(
        "Menukar urutan penilaian pada permukaan",
        "Pembaca mampu mengenali penukaran urutan penilaian, lalu mengembalikan urutan yang benar.",
        [
            "Penggantian peubah sebelum menentukan batas",
            "Batas yang masih memuat peubah lain",
            "Contoh integral pada paraboloid",
        ],
        "Pada integral permukaan, peubah diganti lebih dahulu, baru batasnya disusun. Menukar urutan itu menyisakan peubah pada "
        "batas sehingga integralnya tidak dapat diselesaikan.",
        "Pertama ganti peubahnya, lalu susun batasnya, kemudian periksa peubah yang tersisa, misalnya integral pada paraboloid.",
        "Contoh: integral pada paraboloid memerlukan penggantian z = x² + y² sebelum batas kutubnya disusun. Latihan: periksa "
        "urutan pada integral permukaan silinder.",
        "Pembahasan tidak membahas urutan pada integral lipat tiga; urutan itu ada pada Buku 19.",
        "Subbab ini memakai Subbab A sampai D dan Subbab A Bab 10.",
        "Menyusun batas lebih dahulu lalu mengganti peubah, sehingga batasnya menjadi tidak konsisten.",
        S2,
    ),
    s(
        "Kasus batas: kesalahan yang saling menghapus",
        "Pembaca mampu mengenali kesalahan yang saling menghapus, lalu memeriksa langkahnya satu per satu.",
        [
            "Dua kesalahan dengan tanda berlawanan",
            "Hasil yang tampak benar",
            "Contoh faktor dua yang terhapus",
        ],
        "Dua kesalahan dengan arah berlawanan dapat saling menghapus sehingga hasilnya tampak benar. Karena itu pemeriksaan "
        "langkah tetap diperlukan meskipun hasilnya sesuai perkiraan.",
        "Pertama periksa setiap langkahnya, lalu bandingkan dengan kasus khusus, kemudian ulangi bagian yang meragukan, misalnya "
        "faktor dua yang terhapus.",
        "Contoh: faktor dua yang hilang pada unsur luas dapat tertutup oleh batas yang juga salah faktor dua. Latihan: periksa "
        "langkah pada integral permukaan bola.",
        "Pembahasan tidak membahas pemeriksaan formal dengan bukti; pemeriksaan dilakukan dengan kasus khusus.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian kesalahan umum.",
        "Menyimpulkan langkahnya benar hanya karena hasil akhirnya sesuai perkiraan.",
        S3,
    ),
)
