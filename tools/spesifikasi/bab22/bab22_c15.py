# -*- coding: utf-8 -*-
"""bab22_c15.py — Bab 15 Buku 22: Kesalahan Umum Penulisan dan Pembacaan Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 pemeriksaan penulisan medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Vector Fields*."

BAB = bab(
    "Kesalahan Umum Penulisan dan Pembacaan Medan Vektor",
    "Bab ini menghimpun kesalahan seperti tertukarnya komponen dan lupa peubah titik evaluasi.",
    "Tanpa daftar kesalahan pada operator turunan medan; daftar itu ada pada Buku 23 Bab 15.",
    s(
        "Menukar komponen x dan y",
        "Pembaca mampu mengenali komponen yang tertukar, lalu memeriksanya dengan satu titik uji.",
        ["Urutan komponen yang tetap", "Gejala arah yang terputar", "Contoh F = ⟨y, x⟩"],
        "Kesalahan menukar komponen membuat arah medan terputar sehingga tidak sesuai konteksnya. Pemeriksaan dengan satu titik "
        "uji memperlihatkan gejala itu dengan cepat.",
        "Pertama hitung medan pada satu titik, lalu bandingkan arahnya dengan gambar atau konteks, kemudian tukar kembali "
        "komponennya bila perlu, misalnya F = ⟨y, x⟩.",
        "Contoh: F = ⟨y, x⟩ pada (2, 1) memberi ⟨1, 2⟩, sedangkan penulisan yang benar menurut konteks mungkin ⟨2, 1⟩. Latihan: "
        "periksa F = ⟨y, x⟩ pada (3, 0).",
        "Pembahasan tidak membahas kesalahan pada komponen ketiga; kesalahan itu dibahas pada bagian berikutnya.",
        "Subbab ini memakai komponen medan Bab 11 dan titik uji Bab 8.",
        "Menukar komponen lalu membetulkannya dengan membalik tanda, sehingga kesalahannya berlipat.",
        S1,
    ),
    s(
        "Lupa mengevaluasi medan pada titik",
        "Pembaca mampu mengenali medan yang tidak dievaluasi, lalu memperbaiki penulisannya.",
        ["Medan yang masih memuat peubah", "Hasil yang seharusnya berupa vektor tetap", "Contoh F(x, y) pada satu titik"],
        "Medan yang dievaluasi pada satu titik harus menghasilkan vektor berkomponen bilangan. Bila hasilnya masih memuat peubah, "
        "evaluasinya belum lengkap.",
        "Pertama substitusikan koordinat titiknya, lalu hitung tiap komponennya, kemudian periksa tidak ada peubah tersisa, "
        "misalnya F = ⟨x + y, x − y⟩ pada (2, 3).",
        "Contoh: F = ⟨x + y, x − y⟩ pada (2, 3) bernilai ⟨5, −1⟩, bukan ⟨x + y, x − y⟩. Latihan: evaluasi medan itu pada (−1, 4).",
        "Pembahasan tidak membahas evaluasi medan pada kurva; evaluasi di sini hanya pada satu titik.",
        "Subbab ini memakai Subbab A dan substitusi Buku 15 Bab 1.",
        "Mensubstitusikan hanya satu peubah, sehingga komponen hasilnya masih memuat peubah lain.",
        S2,
    ),
    s(
        "Menulis medan sebagai titik",
        "Pembaca mampu membedakan medan dan titik, lalu memperbaiki penulisan yang tertukar.",
        ["Titik ditulis (x, y, z)", "Medan ditulis ⟨P, Q, R⟩", "Contoh titik dan vektor medan"],
        "Titik dan vektor memakai tanda kurung berbeda dalam naskah ini. Menuliskan medan dengan tanda titik membuat operasinya "
        "tidak dapat dibedakan dari titik.",
        "Pertama periksa tanda kurungnya, lalu tentukan objeknya, kemudian tuliskan ulang dengan tanda yang sesuai, misalnya titik "
        "dan vektor medan.",
        "Contoh: titik (1, 2, 3) berbeda dari medan ⟨1, 2, 3⟩ yang bernilai tetap di seluruh ruang. Latihan: perbaiki penulisan "
        "medan (x, 0, 0).",
        "Pembahasan tidak membahas konvensi notasi cabang lain; notasi yang dipakai mengikuti panduan buku ini.",
        "Subbab ini memakai Subbab A dan notasi vektor Bab 1.",
        "Menuliskan medan dengan tanda titik, sehingga hasil kali titik dan hasil kali vektor sulit dibedakan.",
        S3,
    ),
    s(
        "Mengabaikan daerah asal medan",
        "Pembaca mampu memeriksa daerah asal, lalu mengecualikan titik yang membuat komponen gagal.",
        ["Penyebut yang tidak boleh nol", "Akar yang menuntut argumen tak negatif", "Contoh F = ⟨1/x, 0⟩"],
        "Setiap medan memiliki daerah asal yang ditentukan oleh batasan komponennya. Titik yang membuat penyebut nol atau akar "
        "imajiner harus dikecualikan.",
        "Pertama periksa penyebut dan akar pada tiap komponen, lalu tentukan titik yang dikecualikan, kemudian tuliskan daerah "
        "asalnya, misalnya F = ⟨1/x, 0⟩.",
        "Contoh: F = ⟨1/x, 0⟩ berdaerah asal seluruh bidang kecuali garis x = 0. Latihan: tentukan daerah asal F = ⟨√(x − 1), 0⟩.",
        "Pembahasan tidak membahas daerah asal yang berupa himpunan rumit; contoh dibatasi garis dan setengah bidang.",
        "Subbab ini memakai Subbab A sampai C dan Subbab E Bab 11.",
        "Menganggap medan terdefinisi di seluruh bidang meskipun ada penyebut yang lenyap.",
        S1,
    ),
    s(
        "Kasus batas: dua kesalahan yang saling menutupi",
        "Pembaca mampu mengenali kesalahan berganda, lalu memeriksa langkah satu per satu.",
        ["Kesalahan komponen dan tanda yang berlawanan", "Hasil yang tampak benar", "Contoh medan simetris"],
        "Dua kesalahan dengan arah berlawanan dapat menghasilkan gambar yang tampak benar pada satu kuadran. Pemeriksaan tetap "
        "diperlukan pada kuadran lain.",
        "Pertama periksa komponennya, lalu periksa tandanya, kemudian uji pada kuadran berbeda, misalnya medan simetris.",
        "Contoh: menukar komponen lalu membalik satu tanda dapat memberi gambar benar di kuadran satu tetapi salah di kuadran "
        "tiga. Latihan: uji medan ⟨−y, x⟩ hasil perbaikan pada kuadran dua.",
        "Pembahasan tidak membahas pemeriksaan formal; pemeriksaan dilakukan dengan titik uji pada beberapa kuadran.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menyimpulkan penulisan benar dari satu kuadran saja.",
        S2,
    ),
)
