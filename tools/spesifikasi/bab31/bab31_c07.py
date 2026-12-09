# -*- coding: utf-8 -*-
"""bab31_c07.py — Bab 7 Buku 31: Fungsi Geometri sebagai Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 fungsi 1/(1 − x) sebagai deret."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, manipulasi fungsi rasional menjadi deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 deret geometri sebagai fungsi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh 1/(5 − x) dan variannya."

BAB = bab(
    "Fungsi Geometri sebagai Deret Pangkat",
    "Bab ini memakai deret geometri sebagai sumber utama deret pangkat untuk fungsi rasional, lalu melatih manipulasi "
    "aljabar yang diperlukan.",
    "Setiap fungsi rasional yang dapat dibawa ke bentuk 1/(1 − u) memiliki deret pangkat. Batas daerahnya mengikuti "
    "syarat |u| < 1, bukan selalu |x| < 1.",
    s(
        "Fungsi 1/(1 − x) dan deretnya",
        "Pembaca mampu menuliskan 1/(1 − x) sebagai deret pangkat beserta daerah berlakunya.",
        ["Bentuk 1/(1 − x)", "Deret ∑ x^k", "Syarat |x| < 1"],
        "Fungsi 1/(1 − x) memiliki deret pangkat ∑ x^k yang berlaku untuk |x| < 1. Di luar daerah itu, deretnya divergen "
        "meskipun fungsinya tetap terdefinisi.",
        "Tulis bentuk fungsinya, samakan dengan rumus jumlah geometri, tulis deretnya, lalu sebutkan syaratnya.",
        "Contoh: 1/(1 − x) = 1 + x + x² + ... untuk |x| < 1. Latihan: tulis 1/(1 − x) sampai suku x⁴.",
        "Pembahasan tidak membahas nilai di x = 1; di sana fungsinya tidak terdefinisi dan deretnya divergen.",
        "Subbab ini melanjutkan deret geometri Buku 30 Bab 2 dan menjadi sumber seluruh contoh pada bab ini.",
        "Menuliskan deretnya tanpa syarat |x| < 1 sehingga kesetaraannya salah.",
        S2,
    ),
    s(
        "Membawa fungsi rasional ke bentuk baku",
        "Pembaca mampu mengubah fungsi rasional menjadi bentuk 1/(1 − u) lewat pembagian.",
        ["Faktor penyebut", "Pembagian agar angka satu", "Bentuk u"],
        "Fungsi seperti 1/(5 − x) dibawa ke bentuk baku dengan membagi penyebutnya oleh 5 sehingga muncul 1/(1 − x/5). "
        "Bentuk u inilah yang dipakai pada deret.",
        "Faktorkan penyebutnya, bagi agar angka pertamanya satu, tentukan u, lalu tulis deret beserta syarat |u| < 1.",
        "Contoh: 1/(5 − x) = (1/5)/(1 − x/5) sehingga deretnya ∑ x^k/5^{k+1} untuk |x| < 5. Latihan: ubah "
        "1/(2 + x) ke bentuk baku.",
        "Pembahasan tidak memakai fungsi rasional dengan penyebut berderajat dua; kasus itu dibahas lewat faktorisasi "
        "sederhana.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan inti bab ini.",
        "Menuliskan syarat |x| < 1 padahal bentuk bakunya memuat x/5.",
        S1,
    ),
    s(
        "Fungsi dengan tanda negatif pada variabel",
        "Pembaca mampu menangani bentuk 1/(1 + x) dan variannya dengan benar.",
        ["Bentuk 1 + x pada penyebut", "Pergantian tanda suku", "Syarat |x| < 1"],
        "Bentuk 1/(1 + x) sama dengan 1/(1 − (−x)) sehingga deretnya ∑ (−1)^k x^k. Tanda suku berganti karena bentuk "
        "bakunya memuat −x.",
        "Tulis penyebutnya sebagai 1 − u dengan u = −x, lalu susun deret dan syaratnya.",
        "Contoh: 1/(1 + x) = 1 − x + x² − x³ + ... untuk |x| < 1. Latihan: tulis 1/(1 + 2x) sampai suku x³.",
        "Pembahasan tidak membahas bentuk dengan dua suku berpangkat pada penyebut; contoh diambil dari bentuk linear.",
        "Subbab ini melanjutkan Subbab B dan menjadi bekal integrasi deret pada Bab 18.",
        "Menghilangkan tanda negatif pada u sehingga suku deretnya salah tanda.",
        S3,
    ),
    s(
        "Fungsi dengan pangkat pada variabel",
        "Pembaca mampu menuliskan deret untuk fungsi seperti 1/(1 − x²) atau 1/(1 + x³).",
        ["Substitusi u = x²", "Pangkat kelipatan", "Syarat |x| < 1"],
        "Bila penyebutnya memuat x² atau x³, substitusi u = x² atau u = x³ dipakai pada deret geometri. Hasilnya deret "
        "yang hanya memuat pangkat kelipatan.",
        "Tentukan u, tulis deret dalam u, ganti u dengan pangkatnya, lalu tentukan syaratnya.",
        "Contoh: 1/(1 − x²) = ∑ x^{2k} untuk |x| < 1. Latihan: tulis 1/(1 + x³) sampai suku x⁶.",
        "Pembahasan tidak memakai pangkat yang lebih tinggi dari tiga; contoh dibatasi agar tetap sederhana.",
        "Subbab ini melanjutkan Subbab B dan menjadi bekal integrasi untuk arctan pada Bab 18.",
        "Mengganti u dengan x² tanpa menyesuaikan syarat |u| < 1.",
        S4,
    ),
    s(
        "Perkalian dengan pangkat x di luar deret",
        "Pembaca mampu menangani fungsi dengan pembilang berbentuk pangkat x.",
        ["Faktor x di luar deret", "Pergeseran pangkat", "Daerah yang tetap"],
        "Faktor x^m pada pembilang dapat dikeluarkan dari deret lalu dikalikan kembali, sehingga hanya menggeser pangkat "
        "tanpa mengubah daerah kekonvergenan.",
        "Keluarkan faktor pembilang, tulis deret bagian penyebutnya, kalikan kembali, lalu sesuaikan pangkatnya.",
        "Contoh: x/(1 − x) = ∑ x^{k+1} untuk |x| < 1. Latihan: tulis x²/(1 + x) sampai suku x⁵.",
        "Pembahasan tidak membahas pembilang yang memuat lebih dari satu suku; kasus itu dipecah lebih dahulu.",
        "Subbab ini menutup Bab 7 dan menyambung ke substitusi linear Bab 8.",
        "Mengalikan faktor pembilang ke dalam deret tanpa menyesuaikan pangkatnya.",
        S2,
    ),
)
