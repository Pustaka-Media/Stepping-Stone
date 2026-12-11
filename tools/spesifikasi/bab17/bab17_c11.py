# -*- coding: utf-8 -*-
"""bab17_c11.py — Bab 11 Buku 17: Kesalahan Umum Gradien, Turunan Berarah, dan Bidang Singgung."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 kekeliruan gradien."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 kekeliruan turunan berarah."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 kekeliruan bidang singgung."

BAB = bab(
    "Kesalahan Umum Gradien, Turunan Berarah, dan Bidang Singgung",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada gradien, turunan berarah, dan bidang singgung. Setiap "
    "kekeliruan disertai pemeriksa sederhana agar dapat ditemukan sebelum jawaban dikumpulkan.",
    "Tanpa pembahasan kekeliruan pada optimasi dan medan vektor; keduanya dibahas pada Buku 18 dan Buku 21.",
    s(
        "Vektor arah yang belum dinormalkan",
        "Pembaca mampu menemukan kekeliruan vektor arah yang belum dinormalkan, lalu memperbaikinya dengan membagi "
        "normanya.",
        [
            "Hasil yang terlipat panjang vektor arah",
            "Perbandingan dengan laju pada arah satuan",
            "Contoh arah (3, 4) yang dilaporkan laju 11",
        ],
        "Turunan berarah yang dihitung dengan vektor arah belum bersatuan akan terlipat oleh panjang vektor itu. "
        "Pemeriksaannya dilakukan dengan membandingkan hasil terhadap laju pada arah satuannya.",
        "Pertama periksa norma vektor arahnya, lalu bagi hasilnya bila normanya bukan satu, kemudian bandingkan dengan "
        "batas norma gradien, misalnya (3, 4) memberi pembagi 5.",
        "Contoh: pada ∇f = (1, 2) dan arah (3, 4), hasil 11 harus dibagi 5 sehingga laju sebenarnya 2,2. Latihan: perbaiki "
        "hasil 26 pada ∇f = (2, 2) dan arah (3, 4).",
        "Pembahasan tidak membahas penormalan pada arah ruang; caranya sama dengan satu komponen tambahan.",
        "Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1.",
        "Membagi hasil dengan jumlah komponen arah, sehingga pembaginya salah.",
        S1,
    ),
    s(
        "Komponen gradien yang tertukar",
        "Pembaca mampu menemukan kekeliruan komponen gradien yang tertukar, lalu memperbaikinya dengan urutan turunan "
        "parsialnya.",
        [
            "Urutan komponen gradien terhadap x dan y",
            "Pemeriksaan dengan turunan berarah pada arah sumbu",
            "Contoh f(x, y) = x² + 3y",
        ],
        "Komponen gradien tersusun menurut urutan peubah, yaitu terhadap x lebih dahulu lalu terhadap y. Kekeliruan urutan "
        "membuat arah gradien menunjuk arah yang salah.",
        "Pertama periksa urutan penurunannya, lalu bandingkan dengan turunan berarah pada arah sumbu, kemudian susun ulang "
        "komponennya, misalnya x² + 3y memberi (2x, 3).",
        "Contoh: f(x, y) = x² + 3y memiliki ∇f = (2x, 3), bukan (3, 2x), sehingga di (1, 1) arahnya (2, 3). Latihan: periksa "
        "gradien f(x, y) = 4x + y² di (2, 1).",
        "Pembahasan tidak membahas notasi vektor baris dan kolom; komponen selalu ditulis berurutan.",
        "Subbab ini memakai gradien Bab 1.",
        "Menukar komponen setelah menghitung turunan berarah, sehingga hasil akhirnya tidak konsisten.",
        S2,
    ),
    s(
        "Bidang singgung yang kehilangan nilai fungsi",
        "Pembaca mampu menemukan kekeliruan bidang singgung tanpa nilai fungsi, lalu memperbaikinya dengan menambahkan "
        "nilai di titik singgung.",
        [
            "Bidang singgung yang melalui titik asal secara keliru",
            "Pemeriksaan dengan titik singgung",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Bidang singgung yang ditulis tanpa nilai fungsi akan melalui titik asal, bukan melalui titik singgung. "
        "Pemeriksaannya dilakukan dengan memasukkan titik singgung ke persamaan bidangnya.",
        "Pertama masukkan titik singgung ke persamaan, lalu periksa apakah nilainya sesuai, kemudian tambahkan nilai "
        "fungsinya bila belum, misalnya x² + y² di (1, 2) menuntut konstanta −5.",
        "Contoh: bidang singgung yang benar untuk f(x, y) = x² + y² di (1, 2) adalah z = 2x + 4y − 5, bukan z = 2x + 4y. "
        "Latihan: perbaiki bidang singgung z = 3x + 2y untuk f(x, y) = xy di (2, 3).",
        "Pembahasan tidak membahas kekeliruan tanda pada konstanta; pemeriksaan titik singgung sudah menangkapnya.",
        "Subbab ini memakai bidang singgung Bab 5.",
        "Membuang konstanta karena tampak tidak perlu, sehingga bidangnya bergeser.",
        S3,
    ),
    s(
        "Kesalahan tanda pada arah penurunan",
        "Pembaca mampu menemukan kekeliruan tanda pada arah penurunan tercepat, lalu memperbaikinya dengan membalik kedua "
        "komponen.",
        [
            "Arah penurunan sebagai negatif gradien",
            "Pembalikan tanda seluruh komponen",
            "Contoh ∇f = (3, 4)",
        ],
        "Arah penurunan tercepat adalah negatif dari arah kenaikan, sehingga seluruh komponennya berubah tanda. Membalik "
        "satu komponen saja memberi arah yang berbeda sama sekali.",
        "Pertama tentukan arah kenaikan, lalu balik seluruh komponennya, kemudian periksa dengan turunan berarah negatif, "
        "misalnya (0,6; 0,8) menjadi (−0,6; −0,8).",
        "Contoh: ∇f = (3, 4) memberi arah penurunan (−0,6; −0,8), bukan (0,6; −0,8). Latihan: perbaiki arah penurunan yang "
        "ditulis (−0,8; 0,6) untuk ∇f = (3, 4).",
        "Pembahasan tidak membahas arah dengan laju nol; arah itu tegak lurus gradien dan bukan penurunan.",
        "Subbab ini memakai Bab 2 Subbab C dan Bab 4 Subbab A.",
        "Membalik satu komponen saja, sehingga arahnya berputar bukan berlawanan.",
        S1,
    ),
    s(
        "Daftar periksa sebelum jawaban dikumpulkan",
        "Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban gradien sudah layak "
        "dikumpulkan.",
        [
            "Pemeriksaan norma arah dan urutan komponen",
            "Pemeriksaan titik singgung dan tanda arah",
            "Contoh daftar periksa empat butir",
        ],
        "Daftar periksa akhir memuat empat butir: norma vektor arah, urutan komponen, titik singgung, dan tanda arah. "
        "Keempatnya menangkap sebagian besar kekeliruan pada bab ini.",
        "Pertama periksa norma arahnya, lalu urutan komponennya, kemudian titik singgung dan tanda arahnya, misalnya "
        "∇f = (3, 4) dengan arah (0,6; 0,8).",
        "Contoh: hasil turunan berarah 5 pada ∇f = (3, 4) dengan arah (0,6; 0,8) lolos seluruh butir daftar periksa. "
        "Latihan: jalankan daftar periksa pada hasil arah penurunan (−0,6; −0,8).",
        "Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.",
        "Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum.",
        "Melampaui butir urutan komponen karena angkanya tampak wajar, sehingga arah tetap salah.",
        S2,
    ),
)
