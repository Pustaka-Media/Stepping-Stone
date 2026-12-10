# -*- coding: utf-8 -*-
"""bab26_c08.py — Bab 8 Buku 26: Parameterisasi Tertutup dan Orientasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 orientasi batas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 parameterisasi batas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Orienting the Boundary*."

BAB = bab(
    "Parameterisasi Tertutup dan Pilihan Orientasi yang Tepat",
    "Bab ini melatih memilih arah parameterisasi agar orientasi batas konsisten dengan wilayahnya.",
    "Tanpa orientasi permukaan ruang; aturan itu ada pada Buku 27 Bab 3.",
    s(
        "Arah baku berlawanan jarum jam",
        "Pembaca mampu memeriksa arah, lalu menyesuaikan parameterisasinya.",
        ["Arah baku pada batas luar", "Parameter sudut yang menaik", "Contoh lingkaran dua arah"],
        "Batas luar wilayah ditempuh berlawanan jarum jam dengan wilayah di sebelah kiri. Parameter sudut yang menaik memberi arah "
        "itu secara alami.",
        "Pertama periksa arah bakunya, lalu susun parameter sudutnya, kemudian hitung integralnya, misalnya lingkaran dua arah.",
        "Contoh: parameter sudut menaik pada lingkaran memberi orientasi positif. Latihan: tentukan parameter untuk arah sebaliknya.",
        "Pembahasan tidak membahas orientasi pada batas dalam wilayah berlubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab C Bab 2 dan orientasi Buku 24 Bab 9.",
        "Memakai parameter sudut menurun sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Aturan wilayah di sebelah kiri",
        "Pembaca mampu memeriksa aturan, lalu menentukan arah batas pada bentuk tak lazim.",
        ["Wilayah di sebelah kiri penelusuran", "Pemeriksaan pada bentuk huruf L", "Contoh batas berlekuk"],
        "Aturan orientasi menyatakan wilayah harus berada di sebelah kiri saat batas ditempuh. Aturan itu menentukan arah pada bentuk "
        "batas yang tidak lazim.",
        "Pertama gambar batasnya, lalu periksa sisi kirinya, kemudian tentukan arah tempuhnya, misalnya bentuk huruf L.",
        "Contoh: batas huruf L ditempuh sehingga bagian dalamnya selalu di kiri. Latihan: tentukan arah batas huruf U.",
        "Pembahasan tidak membahas aturan untuk batas dengan banyak komponen; contoh dibatasi satu komponen.",
        "Subbab ini memakai Subbab A dan orientasi Buku 24 Bab 9.",
        "Memilih arah yang menempatkan wilayah di sebelah kanan.",
        S2,
    ),
    s(
        "Menyesuaikan parameter dengan orientasi soal",
        "Pembaca mampu menyusun parameter, lalu menyesuaikannya dengan orientasi yang diminta.",
        ["Parameter yang mengikuti arah soal", "Penyesuaian tanda hasil", "Contoh sketsa berlawanan baku"],
        "Parameter disusun agar arah tempuhnya sesuai permintaan soal, atau hasilnya disesuaikan tandanya bila arahnya berlawanan baku. "
        "Kedua cara itu memberi jawaban yang sama.",
        "Pertama baca arah pada soalnya, lalu susun parameternya, kemudian sesuaikan tandanya, misalnya sketsa berlawanan baku.",
        "Contoh: sirkulasi baku 2π pada sketsa searah jarum jam ditulis −2π. Latihan: sesuaikan hasil 6 untuk sketsa sebaliknya.",
        "Pembahasan tidak membahas soal tanpa sketsa; arah pada soal selalu dinyatakan.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab C Bab 2.",
        "Melupakan penyesuaian tanda saat arah soal berlawanan baku.",
        S3,
    ),
    s(
        "Memecah batas bersudut",
        "Pembaca mampu memecah batas, lalu menyusun parameter tiap bagian.",
        ["Titik sudut sebagai pemecah", "Parameter linear tiap sisi", "Contoh segitiga"],
        "Batas bersudut dipecah pada titik sudutnya, lalu tiap sisi diparameterisasi secara linear. Penyusunan itu menjaga arah "
        "tempuhnya tetap sesuai orientasi wilayah.",
        "Pertama tandai titik sudutnya, lalu parameterisasi tiap sisi, kemudian jumlahkan hasilnya, misalnya segitiga.",
        "Contoh: batas segitiga dipecah menjadi tiga sisi berparameter linear. Latihan: susun parameter batas persegi panjang.",
        "Pembahasan tidak membahas batas dengan sudut tumpul berganda; contoh memakai segitiga dan persegi.",
        "Subbab ini memakai Subbab B dan batas bersegmen Bab 4.",
        "Memparameterisasi seluruh batas bersudut sebagai satu kurva halus.",
        S1,
    ),
    s(
        "Kasus batas: orientasi yang berubah karena wilayah berlubang",
        "Pembaca mampu menentukan orientasi, lalu mengatur arah batas lubangnya.",
        ["Orientasi batas luar", "Orientasi batas lubang yang berlawanan", "Contoh cincin"],
        "Pada wilayah berlubang, batas lubang ditempuh searah jarum jam agar wilayah tetap di sebelah kiri. Arah itu berlawanan "
        "dengan batas luarnya.",
        "Pertama tentukan batas luarnya, lalu tentukan batas lubangnya, kemudian tetapkan arah keduanya, misalnya cincin.",
        "Contoh: cincin berjari-jari luar 2 dan dalam 1 memakai batas luar berlawanan jarum jam dan batas dalam searah jarum jam. "
        "Latihan: tentukan arah untuk wilayah dengan dua lubang.",
        "Pembahasan tidak membahas penanganan penuh wilayah berlubang; rinciannya ada pada Bab 10.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi batas.",
        "Memakai arah yang sama pada batas luar dan batas lubang.",
        S2,
    ),
)
