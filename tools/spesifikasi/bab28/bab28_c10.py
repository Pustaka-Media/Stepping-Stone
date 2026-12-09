# -*- coding: utf-8 -*-
"""bab28_c10.py — Bab 10 Buku 28: Kesalahan Umum Teorema Gauss."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Gauss*."

BAB = bab(
    "Kesalahan Umum Penerapan Teorema Gauss",
    "Bab ini menghimpun kesalahan normal terbalik, permukaan tidak tertutup, dan divergensi yang salah dihitung.",
    "Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 Bab 12 dan Buku 27 Bab 12.",
    s(
        "Normal yang mengarah ke dalam",
        "Pembaca mampu mengenali gejala, lalu memperbaiki tanda hasilnya.",
        ["Normal keluar sebagai syarat", "Gejala tanda yang berlawanan", "Contoh bola dua normal"],
        "Normal yang mengarah ke dalam membalik tanda seluruh fluks sehingga hasilnya berlawanan dengan integral volumenya. Gejala itu "
        "terlihat saat kedua sisi dibandingkan.",
        "Pertama periksa arah normalnya, lalu bandingkan kedua sisinya, kemudian perbaiki tandanya, misalnya bola dua normal.",
        "Contoh: normal ke dalam pada bola memberi −4π padahal seharusnya 4π. Latihan: perbaiki hasil −8π pada medan ⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membahas normal campuran; bentuk itu dipecah per bagian.",
        "Subbab ini memakai Subbab B Bab 3 dan Subbab C Bab 2.",
        "Memakai normal ke dalam lalu membuang tanda negatifnya.",
        S1,
    ),
    s(
        "Permukaan yang tidak tertutup",
        "Pembaca mampu memeriksa ketertutupan, lalu menolak pemakaian teorema.",
        ["Lubang pada permukaan", "Gejala hasil yang terlalu kecil", "Contoh tabung tanpa penutup"],
        "Permukaan yang belum tertutup tidak membentuk volume sehingga teorema tidak dapat dipakai langsung. Hasilnya akan terlalu kecil "
        "karena sebagian fluks tidak terhitung.",
        "Pertama periksa ketertutupannya, lalu tambahkan penutupnya, kemudian hitung ulang, misalnya tabung tanpa penutup.",
        "Contoh: tabung tanpa penutup atas memberi hasil yang kurang dari integral volumenya. Latihan: perbaiki hasil dengan menambah "
        "penutupnya.",
        "Pembahasan tidak membahas penutupan dengan beberapa bagian; bentuknya ada pada Bab 6.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 6.",
        "Memakai teorema pada permukaan berlubang tanpa penutup tambahan.",
        S2,
    ),
    s(
        "Divergensi yang salah dihitung",
        "Pembaca mampu memeriksa pasangan turunan, lalu memperbaiki hasilnya.",
        ["Pasangan komponen dan peubah", "Gejala hasil yang tidak sesuai pola", "Contoh F = ⟨x y, y², z⟩"],
        "Divergensi menuntut setiap komponen diturunkan terhadap peubahnya sendiri. Kekeliruan pada pasangan itu membuat integrannya "
        "salah sejak awal.",
        "Pertama tandai pasangan komponennya, lalu turunkan, kemudian periksa hasilnya, misalnya F = ⟨x y, y², z⟩.",
        "Contoh: F = ⟨x y, y², z⟩ berdivergensi 3y + 1, bukan x + 2y + 1. Latihan: perbaiki divergensi medan ⟨x², y², z²⟩.",
        "Pembahasan tidak membahas kesalahan pada koordinat lengkung; bentuk itu ada pada Buku 23 Bab 12.",
        "Subbab ini memakai Subbab A Buku 23 Bab 15 dan Subbab B Bab 2.",
        "Menurunkan semua komponen terhadap x sehingga divergensinya salah.",
        S3,
    ),
    s(
        "Batas volume yang salah disusun",
        "Pembaca mampu memeriksa batas, lalu memperbaiki urutan integrasinya.",
        ["Batas atas dan bawah tertukar", "Gejala hasil negatif pada volume", "Contoh volume di antara dua permukaan"],
        "Batas volume yang tertukar membalik tanda hasil, termasuk pada volume yang seharusnya positif. Penyusunan batas dari bawah ke "
        "atas perlu diperiksa.",
        "Pertama susun batasnya, lalu periksa urutannya, kemudian hitung ulang, misalnya volume di antara dua permukaan.",
        "Contoh: volume di antara z = 0 dan z = x dengan batas tertukar memberi hasil negatif. Latihan: perbaiki batas untuk volume di "
        "antara z = 1 dan z = 3.",
        "Pembahasan tidak membahas batas berbentuk implisit; contoh memakai bentuk eksplisit.",
        "Subbab ini memakai Subbab A Bab 5 dan integral lipat tiga Buku 19 Bab 6.",
        "Menjumlahkan hasil integrasi dengan batas yang tidak berurutan.",
        S1,
    ),
    s(
        "Kasus batas: dua kekeliruan yang saling menutupi",
        "Pembaca mampu memeriksa kekeliruan berganda, lalu memakai dua jalur sebagai pembanding.",
        ["Kesalahan normal dan batas berpasangan", "Perbandingan dua jalur", "Contoh volume bersegmen"],
        "Kesalahan normal dan kesalahan batas dapat saling menutupi sehingga hasilnya tampak benar. Perbandingan dengan integral volume "
        "memunculkan keduanya.",
        "Pertama hitung jalur permukaannya, lalu jalur volumenya, kemudian bandingkan hasilnya, misalnya volume bersegmen.",
        "Contoh: hasil yang cocok pada dua jalur tetap perlu diperiksa bila divergensinya nol di sebagian volume. Latihan: periksa hasil "
        "pada medan berdivergensi tetap.",
        "Pembahasan tidak membahas pemeriksaan otomatis; perbandingan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menerima hasil yang cocok pada dua jalur tanpa memeriksa integrannya.",
        S2,
    ),
)
