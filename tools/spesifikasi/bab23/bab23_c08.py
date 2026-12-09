# -*- coding: utf-8 -*-
"""bab23_c08.py — Bab 8 Buku 23: Curl pada Medan Sirkular dan Medan Berpusat."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 curl pola medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 curl medan khas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl of Standard Fields*."

BAB = bab(
    "Curl pada Medan Sirkular dan Medan Kekuatan Sentral",
    "Bab ini menghitung curl pada pola putar dan medan berpusat untuk membandingkan keduanya.",
    "Tanpa medan gaya sentral dengan fungsi jarak sembarang; contoh dibatasi pangkat bulat.",
    s(
        "Curl medan sirkular berpangkat satu",
        "Pembaca mampu menghitung curl medan sirkular, lalu menghubungkannya dengan besar putaran.",
        ["curl ⟨−y, x⟩ = ⟨0, 0, 2⟩", "Besar putaran tetap", "Contoh F = ⟨−y, x, 0⟩"],
        "Medan sirkular ⟨−y, x, 0⟩ memiliki curl tetap ⟨0, 0, 2⟩ sehingga setiap titik berputar sama cepat. Nilai itu berasal dari "
        "selisih turunan silangnya.",
        "Pertama turunkan kedua komponennya, lalu hitung selisihnya, kemudian tafsirkan hasilnya, misalnya F = ⟨−y, x, 0⟩.",
        "Contoh: F = ⟨−y, x, 0⟩ memiliki curl ⟨0, 0, 2⟩ sehingga kincir berputar dengan laju tetap. Latihan: hitung curl "
        "F = ⟨−3y, 3x, 0⟩.",
        "Pembahasan tidak membahas medan sirkular yang pusatnya bergeser; contoh memakai pusat di titik asal.",
        "Subbab ini memakai curl Bab 6 dan medan sirkular Buku 22 Bab 13.",
        "Menganggap curl medan sirkular bergantung jarak, padahal pada bentuk ini nilainya tetap.",
        S1,
    ),
    s(
        "Curl medan sirkular berpangkat lebih tinggi",
        "Pembaca mampu menghitung curl medan berpangkat, lalu menentukan tempat curl terbesar.",
        ["Curl yang bergantung jarak", "Titik dengan curl terbesar", "Contoh F = ⟨−y², x², 0⟩"],
        "Medan sirkular berpangkat lebih tinggi memiliki curl yang bergantung posisi. Nilainya dapat membesar atau mengecil "
        "menjauhi pusat, sehingga putaran kincir tidak seragam.",
        "Pertama hitung curl-nya, lalu periksa ketergantungannya pada posisi, kemudian tentukan tempat nilainya terbesar, misalnya "
        "F = ⟨−y², x², 0⟩.",
        "Contoh: F = ⟨−y², x², 0⟩ memiliki curl ⟨0, 0, 2x + 2y⟩ yang terbesar pada arah x + y positif. Latihan: tentukan tempat "
        "curl terbesar untuk F = ⟨−y³, x³, 0⟩.",
        "Pembahasan tidak membahas optimasi curl pada daerah terbatas; contoh dibatasi pada arah dengan nilai terbesar.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 6.",
        "Menganggap curl terbesar selalu di pusat putaran.",
        S2,
    ),
    s(
        "Curl medan berpusat selalu nol",
        "Pembaca mampu menunjukkan curl medan berpusat nol, lalu menjelaskan sebabnya.",
        ["Medan radial dengan fungsi jarak", "Curl nol karena simetri", "Contoh F = ⟨x, y, 0⟩"],
        "Medan berpusat yang komponennya sebanding jarak memiliki curl nol karena tidak ada beda kecepatan yang memutar kincir. "
        "Simetri radial menghapus seluruh suku putaran.",
        "Pertama tuliskan komponennya, lalu hitung curl-nya, kemudian periksa hasilnya nol, misalnya F = ⟨x, y, 0⟩.",
        "Contoh: F = ⟨x, y, 0⟩ memiliki curl nol sehingga tidak ada putaran lokal. Latihan: hitung curl F = ⟨2x, 2y, 0⟩.",
        "Pembahasan tidak membahas medan radial yang bercurl bukan nol pada pusatnya; titik pusat dikecualikan.",
        "Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13.",
        "Menganggap medan berpusat bercurl besar karena panahnya memancar kuat.",
        S3,
    ),
    s(
        "Perbandingan curl kedua pola pada satu titik",
        "Pembaca mampu membandingkan kedua pola, lalu memilih pola yang menghasilkan putaran lebih besar.",
        ["Nilai curl kedua pola di titik sama", "Pemilihan pola berdasarkan putaran", "Contoh titik (1, 1)"],
        "Pada titik yang sama, medan sirkular dan medan berpusat memberi nilai curl yang sangat berbeda. Perbandingan itu dipakai "
        "memilih pola yang sesuai dengan putaran yang diinginkan.",
        "Pertama hitung curl kedua pola, lalu bandingkan nilainya di titik yang sama, kemudian pilih yang lebih besar, misalnya "
        "titik (1, 1).",
        "Contoh: pada (1, 1), medan ⟨−y, x, 0⟩ bercurl 2 sedangkan medan ⟨x, y, 0⟩ bercurl 0. Latihan: bandingkan keduanya pada "
        "titik (2, 0).",
        "Pembahasan tidak membahas kombinasi kedua pola; bentuk gabungan diperiksa pada latihan Bab 17.",
        "Subbab ini memakai Subbab A dan C serta Subbab A Bab 7.",
        "Membandingkan besar panah kedua pola, padahal yang menentukan putaran adalah curl-nya.",
        S1,
    ),
    s(
        "Kasus batas: medan gabungan putar dan pancar",
        "Pembaca mampu memisahkan bagian putar dan bagian pancar, lalu menghitung curl serta divergensinya.",
        ["Gabungan pola sirkular dan radial", "Curl yang hanya melihat bagian putar", "Contoh F = ⟨x − y, x + y, 0⟩"],
        "Medan gabungan dapat memuat bagian yang memancar dan bagian yang berputar sekaligus. Curl hanya menangkap bagian "
        "putarnya, sedangkan divergensi menangkap bagian pancarnya.",
        "Pertama pisahkan bagian radial dan sirkularnya, lalu hitung curl dan divergensinya, kemudian tafsirkan masing-masing, "
        "misalnya F = ⟨x − y, x + y, 0⟩.",
        "Contoh: F = ⟨x − y, x + y, 0⟩ memiliki divergensi 2 dan curl ⟨0, 0, 2⟩ sehingga memancar sekaligus berputar. Latihan: "
        "hitung keduanya untuk F = ⟨2x + y, −x + 2y, 0⟩.",
        "Pembahasan tidak membahas dekomposisi Helmholtz secara umum; pemisahan di sini dilakukan dengan pengamatan pola.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian curl pola medan.",
        "Menyimpulkan medan tidak berputar karena divergensinya bukan nol.",
        S2,
    ),
)
