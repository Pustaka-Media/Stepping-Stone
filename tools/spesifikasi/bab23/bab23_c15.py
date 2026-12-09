# -*- coding: utf-8 -*-
"""bab23_c15.py — Bab 15 Buku 23: Kesalahan Umum Menghitung Divergensi dan Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil operator."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with div and curl*."

BAB = bab(
    "Kesalahan Umum Menghitung Divergensi dan Curl",
    "Bab ini menghimpun kesalahan seperti urutan turunan yang salah dan komponen hasil kali yang tertukar.",
    "Tanpa daftar kesalahan pada teorema vektor; daftar itu muncul pada Buku 26 sampai Buku 28.",
    s(
        "Menurunkan komponen terhadap peubah yang salah",
        "Pembaca mampu mengenali peubah turunan yang tertukar, lalu memperbaikinya.",
        ["P diturunkan terhadap x, bukan y", "Gejala hasil yang tidak sesuai pola", "Contoh F = ⟨x y, y², z⟩"],
        "Divergensi menuntut komponen pertama diturunkan terhadap x, komponen kedua terhadap y, dan seterusnya. Kekeliruan pada "
        "pasangan ini membuat hasilnya tidak sesuai pola medan.",
        "Pertama tandai pasangan komponen dan peubahnya, lalu turunkan, kemudian periksa kesesuaiannya dengan pola medan, "
        "misalnya F = ⟨x y, y², z⟩.",
        "Contoh: F = ⟨x y, y², z⟩ berdivergensi y + 2y + 1 = 3y + 1, bukan x + 2y + 1. Latihan: perbaiki hasil yang memakai x "
        "sebagai turunan komponen pertama.",
        "Pembahasan tidak membahas kesalahan pada bentuk kutub; bentuk itu diperiksa pada Bab 12.",
        "Subbab ini memakai divergensi Bab 2 dan tabel turunan Bab 1.",
        "Menurunkan semua komponen terhadap x, sehingga divergensinya menjadi turunan total.",
        S1,
    ),
    s(
        "Menukar urutan pengurangan pada curl",
        "Pembaca mampu mengenali pengurangan yang terbalik, lalu memperbaiki tanda hasilnya.",
        ["Urutan R_y − Q_z pada komponen pertama", "Tanda yang terbalik seluruhnya", "Contoh F = ⟨x, y, 0⟩"],
        "Curl memakai urutan pengurangan yang tetap pada setiap komponen. Menukarnya membalik tanda seluruh hasil sehingga arah "
        "putarnya menjadi kebalikan.",
        "Pertama tuliskan urutan pengurangannya, lalu hitung komponennya, kemudian periksa tanda hasilnya terhadap pola medan, "
        "misalnya F = ⟨x, y, 0⟩.",
        "Contoh: F = ⟨x, y, 0⟩ bercurl nol sehingga kekeliruan tanda tidak terlihat, tetapi F = ⟨0, x, 0⟩ bercurl ⟨0, 0, 1⟩ bukan "
        "⟨0, 0, −1⟩. Latihan: perbaiki curl ⟨y, 0, 0⟩ yang dihitung sebagai ⟨0, 0, 1⟩.",
        "Pembahasan tidak membahas kesalahan pada determinan yang disusun terbalik; bentuk itu hanya disebut sebagai penyebab.",
        "Subbab ini memakai curl Bab 6 dan Subbab A Bab 8.",
        "Menukar urutan pengurangan pada satu komponen, sehingga tandanya tidak seragam.",
        S2,
    ),
    s(
        "Menganggap divergensi dan curl sebagai hasil kali biasa",
        "Pembaca mampu membedakan operator dari hasil kali, lalu memperbaiki penulisan yang salah.",
        ["Nabla sebagai operator turunan", "Hasil kali titik dan silang setelah penurunan", "Contoh penulisan yang salah"],
        "Divergensi dan curl bukan hasil kali biasa antara vektor nabla dan medan. Operator nabla menurunkan komponen sebelum "
        "hasil kali dijalankan.",
        "Pertama turunkan komponennya, lalu jalankan hasil kali titik atau silangnya, kemudian periksa jenis hasilnya, misalnya "
        "penulisan yang salah.",
        "Contoh: menulis div F = ⟨1, 1, 1⟩·⟨x, y, z⟩ memberi x + y + z, padahal hasil benarnya 3. Latihan: perbaiki penulisan "
        "curl F = ∇ × ⟨x, y, z⟩ yang dihitung tanpa turunan.",
        "Pembahasan tidak membahas aljabar operator secara formal; penekanannya pada urutan kerja.",
        "Subbab ini memakai Subbab A dan operator nabla Buku 22 Bab 12.",
        "Mengalikan komponen medan dengan nabla sebelum menurunkan, sehingga hasilnya berupa fungsi posisi.",
        S3,
    ),
    s(
        "Lupa bahwa hasil curl berupa vektor",
        "Pembaca mampu menjaga jenis hasil, lalu memperbaiki penulisan hasil curl yang menjadi skalar.",
        ["Curl menghasilkan tiga komponen", "Divergensi menghasilkan satu nilai", "Contoh F = ⟨0, x, 0⟩"],
        "Curl selalu menghasilkan vektor dengan tiga komponen, sedangkan divergensi menghasilkan satu nilai skalar. Kekeliruan "
        "jenis hasil membuat operasi berikutnya tidak dapat dijalankan.",
        "Pertama periksa operatornya, lalu tentukan jenis hasilnya, kemudian lengkapi komponen yang hilang, misalnya "
        "F = ⟨0, x, 0⟩.",
        "Contoh: curl F = ⟨0, x, 0⟩ adalah ⟨0, 0, 1⟩, bukan 1. Latihan: lengkapi penulisan curl medan ⟨0, 0, y⟩.",
        "Pembahasan tidak membahas notasi curl pada ruang dua dimensi; bentuk bidang selalu ditulis dengan komponen z.",
        "Subbab ini memakai Subbab A dan B serta Subbab D Bab 6.",
        "Menuliskan hasil curl sebagai bilangan, sehingga operasi lanjutannya kehilangan arah.",
        S1,
    ),
    s(
        "Kasus batas: dua kesalahan yang saling menutupi",
        "Pembaca mampu mengenali kesalahan berganda, lalu memeriksa dengan identitas sebagai pemeriksa.",
        ["Kesalahan tanda yang berpasangan", "Pemeriksaan dengan div curl = 0", "Contoh medan ruang"],
        "Dua kesalahan tanda pada komponen berbeda dapat menghasilkan divergensi yang tampak benar. Identitas div curl = 0 dipakai "
        "sebagai pemeriksa bebas.",
        "Pertama periksa tiap komponennya, lalu uji identitasnya, kemudian ulangi bagian yang meragukan, misalnya medan ruang.",
        "Contoh: kesalahan tanda pada dua komponen curl dapat menutupi diri pada divergensinya, tetapi gagal pada pemeriksaan "
        "pola. Latihan: periksa hasil curl ⟨0, x y, x z⟩ dengan identitas.",
        "Pembahasan tidak membahas pemeriksaan formal; pemeriksaan memakai identitas dan pola medan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menyimpulkan hasil benar karena satu pemeriksaan lolos, padahal komponen lain masih salah.",
        S2,
    ),
)
