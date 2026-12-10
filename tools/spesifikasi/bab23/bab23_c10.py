# -*- coding: utf-8 -*-
"""bab23_c10.py — Bab 10 Buku 23: Identitas Divergensi dari Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 identitas operator."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 identitas div curl."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: div curl F = 0*."

BAB = bab(
    "Identitas Divergensi dari Curl dan Maknanya",
    "Bab ini menunjukkan bahwa divergensi dari curl selalu nol di bawah syarat komponen berkelas C², lalu menafsirannya sebagai "
    "konsistensi medan putar.",
    "Tanpa bukti formal identitas pada koordinat lengkung; bukti dibatasi pada koordinat Kartesius.",
    s(
        "Pernyataan identitas div curl F = 0",
        "Pembaca mampu menyatakan identitas, lalu menyebutkan syarat kehalusan yang diperlukan.",
        ["div(curl F) = 0", "Syarat komponen berkelas C²", "Contoh F = ⟨x y, y z, z x⟩"],
        "Identitas menyatakan bahwa divergensi dari curl setiap medan halus selalu nol. Syaratnya komponen medan memiliki turunan "
        "parsial kedua yang kontinu.",
        "Pertama hitung curl-nya, lalu hitung divergensi hasil itu, kemudian periksa hasilnya nol, misalnya "
        "F = ⟨y z, x z, x y⟩.",
        "Contoh: F = ⟨x y, y z, z x⟩ memiliki curl ⟨−y, −z, −x⟩ yang berdivergensi nol. Latihan: periksa identitas itu pada "
        "F = ⟨z², x², y²⟩.",
        "Pembahasan tidak membahas medan dengan komponen yang hanya sekali terturunkan; syarat C² selalu diandaikan.",
        "Subbab ini memakai curl Bab 6 dan divergensi Bab 2.",
        "Menganggap identitas berlaku untuk setiap medan tanpa memeriksa kehalusannya.",
        S1,
    ),
    s(
        "Penurunan identitas melalui kesamaan turunan campuran",
        "Pembaca mampu menurunkan identitas, lalu menunjukkan pasangan suku yang saling menghapus.",
        ["Enam suku turunan campuran", "Pasangan yang saling menghapus", "Contoh komponen umum P, Q, R"],
        "Divergensi curl menghasilkan enam suku turunan campuran yang berpasangan dengan tanda berlawanan. Kesamaan turunan "
        "campuran membuat setiap pasangan saling menghapus.",
        "Pertama tuliskan curl-nya, lalu turunkan setiap komponennya, kemudian kelompokkan pasangan yang berlawanan, misalnya "
        "komponen umum P, Q, R.",
        "Contoh: suku R_yx dan R_xy pada komponen ketiga saling menghapus karena turunan campurannya sama. Latihan: sebutkan "
        "pasangan yang menghapus suku P_yz.",
        "Pembahasan tidak membahas pembuktian dengan notasi indeks; penurunan memakai komponen eksplisit.",
        "Subbab ini memakai Subbab A dan turunan campuran Bab 1.",
        "Menghapus pasangan suku tanpa memeriksa kesamaan turunan campurannya.",
        S2,
    ),
    s(
        "Tafsir: medan putar tidak memiliki sumber",
        "Pembaca mampu menafsirkan identitas, lalu menjelaskan mengapa medan hasil curl selalu tak termampatkan.",
        ["Medan curl selalu tak termampatkan", "Tidak ada sumber pada medan hasil curl", "Contoh medan sirkular"],
        "Karena divergensi curl nol, medan yang berasal dari curl tidak memiliki sumber maupun serapan. Medan semacam itu "
        "selalu bersifat tak termampatkan.",
        "Pertama kenali medan sebagai hasil curl, lalu periksa divergensinya, kemudian simpulkan sifatnya, misalnya medan sirkular.",
        "Contoh: medan sirkular ⟨−y, x, 0⟩ berdivergensi nol dan sekaligus merupakan curl medan lain. Latihan: periksa apakah "
        "medan ⟨x, y, 0⟩ dapat menjadi hasil curl.",
        "Pembahasan tidak membahas keberadaan medan asal curl; keberadaannya hanya dipakai pada contoh.",
        "Subbab ini memakai Subbab A dan tafsir divergensi Bab 3.",
        "Menganggap setiap medan tak termampatkan pasti merupakan hasil curl.",
        S3,
    ),
    s(
        "Pemeriksaan hasil hitung dengan identitas",
        "Pembaca mampu memakai identitas sebagai pemeriksa, lalu menemukan kekeliruan tanda pada hasil curl.",
        ["Pemeriksaan hasil curl melalui divergensinya", "Kekeliruan tanda yang terdeteksi", "Contoh medan ruang"],
        "Identitas dipakai sebagai pemeriksa hasil: bila divergensi curl yang dihitung tidak nol, pasti ada kekeliruan tanda atau "
        "komponen. Pemeriksaan itu cepat dan tidak memerlukan perhitungan ulang penuh.",
        "Pertama hitung curl-nya, lalu hitung divergensinya, kemudian periksa hasilnya nol, misalnya medan ruang pada Subbab A.",
        "Contoh: bila hasil curl F = ⟨0, x y, x z⟩ memberi divergensi 2x, maka ada kekeliruan tanda karena seharusnya nol. Latihan: "
        "periksa hasil curl F = ⟨x z, y z, x y⟩.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 6.",
        "Menerima hasil curl yang divergensinya tidak nol karena langkahnya tampak rapi.",
        S1,
    ),
    s(
        "Kasus batas: identitas pada medan dengan singularitas",
        "Pembaca mampu mengenali medan bersingularitas, lalu menjelaskan mengapa identitas gagal di titik itu.",
        ["Titik tempat komponen tidak halus", "Identitas yang berlaku di luar titik itu", "Contoh medan kebalikan kuadrat"],
        "Pada medan dengan titik singular, identitas hanya berlaku di luar titik itu. Di titik singular, komponennya tidak berkelas "
        "C² sehingga penurunan identitas tidak sah.",
        "Pertama cari titik singularnya, lalu tentukan daerah berlakunya identitas, kemudian periksa di luar titik itu, misalnya "
        "medan kebalikan kuadrat.",
        "Contoh: medan ⟨x, y, z⟩/r³ memiliki singularitas di titik asal sehingga identitas hanya berlaku untuk r bukan nol. "
        "Latihan: periksa medan ⟨x, y⟩/r² pada bidang.",
        "Pembahasan tidak membahas distribusi delta pada singularitas; kasus itu hanya dicatat sebagai batas.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian identitas.",
        "Menerapkan identitas pada titik singular, sehingga kesimpulannya tidak sah.",
        S2,
    ),
)
