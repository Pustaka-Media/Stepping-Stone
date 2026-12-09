# -*- coding: utf-8 -*-
"""bab28_c02.py — Bab 2 Buku 28: Bentuk Standar dan Fluks Total."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 bentuk standar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 bentuk Gauss."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Standard Form of Gauss*."

BAB = bab(
    "Bentuk Standar dan Kuantitas Fluks Total",
    "Bab ini menuliskan bentuk standar teorema beserta tafsir fluks total di dalam volume.",
    "Tanpa bentuk diferensial tingkat lanjut; notasi dibatasi pada ∬F · n dS dan ∭div F dV.",
    s(
        "Notasi kedua sisi teorema",
        "Pembaca mampu menuliskan kedua sisi, lalu mengenali lambangnya.",
        ["Notasi ∬F · n dS", "Notasi ∭div F dV", "Contoh kubus satuan"],
        "Sisi kiri teorema adalah integral permukaan medan atas batas tertutup, sedangkan sisi kanan integral lipat tiga divergensinya. "
        "Keduanya dihubungkan oleh normal keluar.",
        "Pertama tuliskan sisi permukaannya, lalu sisi volumenya, kemudian periksa normalnya, misalnya kubus satuan.",
        "Contoh: medan ⟨x, y, z⟩ pada kubus satuan memberi sisi permukaan 3 dan sisi volume 3. Latihan: hitung kedua sisi untuk medan "
        "⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membahas notasi bentuk diferensial; notasi yang dipakai notasi integral baku.",
        "Subbab ini memakai Subbab A Bab 1 dan divergensi Buku 23 Bab 2.",
        "Menuliskan normal ke dalam sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Tafsir fluks total sebagai sumber bersih",
        "Pembaca mampu menafsirkan hasil, lalu menentukan sumber atau serapan bersih.",
        ["Fluks positif sebagai sumber bersih", "Fluks negatif sebagai serapan bersih", "Contoh dua medan"],
        "Fluks total bertanda positif berarti volume memuat sumber bersih, sedangkan tanda negatif berarti serapan bersih. Tafsir itu "
        "dibaca langsung dari tanda integral divergensinya.",
        "Pertama hitung divergensinya, lalu periksa tandanya, kemudian tafsirkan sumber atau serapannya, misalnya dua medan berbeda.",
        "Contoh: medan ⟨x, y, z⟩ memberi fluks positif sehingga volumenya bersumber. Latihan: tafsirkan fluks medan ⟨−x, −y, −z⟩.",
        "Pembahasan tidak membahas sebaran sumber di dalam volume; tafsirannya dibatasi pada nilai bersih.",
        "Subbab ini memakai Subbab A dan tafsir sumber Buku 23 Bab 3.",
        "Membuang tanda negatif sehingga serapan ditulis sumber.",
        S2,
    ),
    s(
        "Pemisahan sisi permukaan per bagian",
        "Pembaca mampu memecah permukaan, lalu menjumlahkan fluks tiap bagian.",
        ["Permukaan dengan enam sisi", "Normal tiap bagian", "Contoh kubus"],
        "Permukaan tertutup yang terdiri atas beberapa bagian dipecah menurut sisinya. Fluks tiap bagian dijumlahkan dengan normal "
        "masing-masing.",
        "Pertama daftar bagian permukaannya, lalu tentukan normalnya, kemudian jumlahkan fluksnya, misalnya kubus bersisi enam.",
        "Contoh: kubus satuan dengan medan ⟨x, y, z⟩ memberi fluks 1 pada setiap sisi sehingga jumlahnya 3. Latihan: hitung medan "
        "⟨2x, 0, 0⟩ pada kubus yang sama.",
        "Pembahasan tidak membahas permukaan dengan sisi lengkung; contoh memakai kubus dan bola.",
        "Subbab ini memakai Subbab A dan fluks permukaan Buku 21 Bab 8.",
        "Memakai satu normal untuk semua sisi sehingga tandanya salah.",
        S3,
    ),
    s(
        "Kesesuaian dengan kasus dua dimensi",
        "Pembaca mampu menunjukkan kesesuaian, lalu memakai hasilnya sebagai pemeriksaan.",
        ["Volume berbentuk lempeng tipis", "Kembalinya bentuk fluks Green", "Contoh silinder tipis"],
        "Pada volume berbentuk lempeng tipis, teorema Gauss mengecil menjadi bentuk fluks teorema Green. Kesesuaian itu dipakai sebagai "
        "pemeriksaan pemahaman kedua teorema.",
        "Pertama ambil volume berbentuk lempeng, lalu hitung kedua sisinya, kemudian bandingkan dengan bentuk Green, misalnya silinder "
        "tipis.",
        "Contoh: silinder sangat tipis memberi hasil yang mendekati bentuk fluks Green pada bidang dasarnya. Latihan: jelaskan batas "
        "ketebalan yang membuat kesesuaian itu bertahan.",
        "Pembahasan tidak membahas limit ketebalan secara formal; kesesuaian dijelaskan secara geometris.",
        "Subbab ini memakai Subbab A dan bentuk fluks Buku 26 Bab 7.",
        "Menganggap teorema Gauss tidak berhubungan dengan teorema Green.",
        S1,
    ),
    s(
        "Kasus batas: divergensi nol dengan fluks tidak nol",
        "Pembaca mampu menjelaskan kemungkinan itu, lalu memeriksa singularitasnya.",
        ["Divergensi nol di luar singularitas", "Fluks dari sumber titik", "Contoh medan kebalikan jarak"],
        "Fluks total dapat bukan nol meski divergensi nol di seluruh volume, bila ada singularitas di dalamnya. Keadaan itu menandakan "
        "sumber titik yang tidak tertangkap integral divergensi biasa.",
        "Pertama hitung divergensinya, lalu periksa singularitasnya, kemudian hitung fluksnya langsung, misalnya medan kebalikan jarak.",
        "Contoh: medan r/r³ berdivergensi nol di luar titik asal namun fluksnya 4π pada bola pengeliling. Latihan: hitung fluks pada "
        "bola berjari-jari 2.",
        "Pembahasan tidak membahas sumber titik secara formal; bentuknya dipakai sebagai kasus batas.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk standar.",
        "Menyimpulkan fluks nol dari divergensi nol tanpa memeriksa singularitas.",
        S2,
    ),
)
