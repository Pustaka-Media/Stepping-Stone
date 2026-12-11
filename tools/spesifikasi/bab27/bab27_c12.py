# -*- coding: utf-8 -*-
"""bab27_c12.py — Bab 12 Buku 27: Kesalahan Umum Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Stokes*."

BAB = bab(
    "Kesalahan Umum Penerapan Stokes",
    "Bab ini menghimpun kesalahan orientasi, permukaan yang tidak lengkap menutup lintasan, dan salah memakai normal.",
    "Tanpa daftar kesalahan pada teorema Gauss; daftar itu ada pada Buku 28 Bab 12.",
    s(
        "Permukaan yang tidak membentangi lintasan",
        "Pembaca mampu mengenali gejala, lalu memilih permukaan yang benar.",
        ["Batas permukaan yang berbeda", "Gejala hasil tidak cocok", "Contoh cakram yang salah letak"],
        "Permukaan yang batasnya tidak tepat sama dengan lintasan soal membuat hasil kedua sisi teorema tidak cocok. Pemeriksaan "
        "batas permukaan menangkap kekeliruan itu.",
        "Pertama periksa batas permukaannya, lalu bandingkan dengan lintasan, kemudian pilih permukaan yang benar, misalnya cakram "
        "yang salah letak.",
        "Contoh: cakram pada z = 1 tidak membentangi lintasan pada z = 0 sehingga hasilnya tidak cocok. Latihan: perbaiki permukaan "
        "untuk lintasan lingkaran miring.",
        "Pembahasan tidak membahas permukaan yang batasnya beririsan sebagian; bentuk itu dipecah lebih dulu.",
        "Subbab ini memakai Subbab E Bab 1 dan Subbab A Bab 5.",
        "Memakai permukaan yang batasnya hanya beririsan dengan lintasan soal.",
        S1,
    ),
    s(
        "Normal yang tidak ternormalkan",
        "Pembaca mampu memeriksa normal, lalu memperbaiki satuannya.",
        ["Normal ternormalkan pada hasil kali titik", "Gejala hasil berlebih", "Contoh bidang dengan normal panjang"],
        "Hasil kali titik dengan normal harus memakai normal ternormalkan agar unsur luasnya sesuai. Normal yang belum ternormalkan "
        "membuat hasilnya berlebih.",
        "Pertama periksa panjang normalnya, lalu normalkan, kemudian hitung ulang hasilnya, misalnya bidang dengan normal panjang.",
        "Contoh: normal ⟨1, 1, 1⟩ memiliki panjang √3 sehingga harus dibagi panjangnya sebelum dipakai. Latihan: perbaiki hasil yang "
        "memakai normal ⟨2, 0, 0⟩ tanpa normalisasi.",
        "Pembahasan tidak membahas normal yang berubah panjang pada permukaan lengkung; bentuk itu dihitung per titik.",
        "Subbab ini memakai Subbab B Bab 7 dan Subbab A Bab 8.",
        "Mengalikan integran dengan normal bersatuan panjang.",
        S2,
    ),
    s(
        "Arah batas yang tidak mengikuti aturan tangan kanan",
        "Pembaca mampu memeriksa arah batas, lalu menyusun ulang parameterisasinya.",
        ["Arah tempuh batas yang terbalik", "Pemeriksaan dengan ibu jari normal", "Contoh lingkaran pada bidang miring"],
        "Arah batas yang tidak mengikuti aturan tangan kanan membuat sisi garis teorema bertanda berlawanan dengan sisi permukaannya. "
        "Pemeriksaan dilakukan dengan menunjuk normal lalu memutar jari sesuai arah batas.",
        "Pertama tunjuk normalnya dengan ibu jari, lalu periksa arah batasnya, kemudian susun ulang parameternya, misalnya lingkaran "
        "pada bidang miring.",
        "Contoh: lingkaran pada bidang miring yang ditempuh terbalik memberi −2π padahal seharusnya 2π. Latihan: perbaiki arah batas "
        "untuk segitiga ruang.",
        "Pembahasan tidak membahas aturan tangan kiri; hanya aturan tangan kanan yang dipakai.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab A.",
        "Membalik arah parameter batas tanpa memeriksa normalnya.",
        S3,
    ),
    s(
        "Menghitung curl setelah integral permukaan disusun",
        "Pembaca mampu memperbaiki urutan, lalu menyederhanakan perhitungannya.",
        ["Urutan kerja yang benar", "Gejala integrannya berantakan", "Contoh medan polinomial"],
        "Menyusun integral permukaan sebelum menghitung curl membuat integrannya berantakan. Urutan kerja yang benar adalah curl lebih "
        "dulu, lalu normal, kemudian integral.",
        "Pertama hitung curl-nya, lalu susun integrannya, kemudian integralkan, misalnya medan polinomial.",
        "Contoh: curl medan ⟨x y, x², 0⟩ adalah ⟨0, 0, x⟩ sehingga integrannya sederhana. Latihan: kerjakan urutan yang benar untuk "
        "medan ⟨x² y, x y², 0⟩.",
        "Pembahasan tidak membahas penyederhanaan dengan identitas vektor; curl dihitung langsung.",
        "Subbab ini memakai Subbab A Bab 6 dan Subbab B Bab 3.",
        "Menyusun unsur luas lebih dulu lalu menghitung curl di tengah perhitungan.",
        S1,
    ),
    s(
        "Kasus batas: dua kekeliruan yang saling menutupi",
        "Pembaca mampu memeriksa kekeliruan berganda, lalu memakai dua jalur sebagai pembanding.",
        ["Kesalahan normal dan orientasi berpasangan", "Perbandingan dua jalur", "Contoh permukaan miring"],
        "Kesalahan normalisasi dan kesalahan orientasi dapat saling menutupi sehingga hasilnya tampak benar. Perbandingan dengan jalur "
        "garis memunculkan keduanya.",
        "Pertama hitung jalur garisnya, lalu jalur permukaannya, kemudian bandingkan hasilnya, misalnya permukaan miring.",
        "Contoh: hasil yang cocok pada dua jalur tetap perlu diperiksa bila integrannya nol di sebagian permukaan. Latihan: periksa "
        "hasil pada medan bercurl tetap.",
        "Pembahasan tidak membahas pemeriksaan otomatis; perbandingan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menerima hasil yang cocok pada dua jalur tanpa memeriksa integrannya.",
        S2,
    ),
)
