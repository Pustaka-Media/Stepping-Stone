# -*- coding: utf-8 -*-
"""bab27_c06.py — Bab 6 Buku 27: Menghitung Curl Lebih Dulu."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 urutan kerja."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 urutan kerja."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl First*."

BAB = bab(
    "Menghitung Curl Lebih Dulu sebagai Langkah Wajib",
    "Bab ini menegaskan urutan kerja: curl medan sebelum integral permukaan disusun.",
    "Tanpa penyederhanaan curl melalui identitas vektor lanjut; contoh memakai perhitungan langsung.",
    s(
        "Alasan curl didahulukan",
        "Pembaca mampu menjelaskan alasannya, lalu menyusun urutan kerjanya.",
        ["Curl menyederhanakan integrannya", "Pemeriksaan curl nol lebih awal", "Contoh medan dengan curl nol"],
        "Curl dihitung lebih dulu karena hasilnya menentukan bentuk integrannya. Bila curl nol, integral permukaannya nol sehingga "
        "perhitungan dapat dihentikan lebih awal.",
        "Pertama hitung curl-nya, lalu periksa hasilnya, kemudian susun sisi permukaannya, misalnya medan dengan curl nol.",
        "Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga sisi permukaannya nol. Latihan: hitung curl medan ⟨x y, y z, z x⟩ lebih "
        "dulu.",
        "Pembahasan tidak membahas penyederhanaan curl dengan identitas; curl dihitung langsung.",
        "Subbab ini memakai curl Buku 23 Bab 6 dan Subbab A Bab 3.",
        "Menyusun integral permukaan lebih dulu lalu menghitung curl di tengah jalan.",
        S1,
    ),
    s(
        "Contoh curl tetap pada medan linear",
        "Pembaca mampu menghitung curl, lalu menyusun integran tetapnya.",
        ["Curl tetap pada medan linear", "Integran yang tidak bergantung posisi", "Contoh medan putar tegar"],
        "Medan linear sering memberi curl tetap sehingga integrannya tidak bergantung posisi. Keadaan itu membuat integral permukaan "
        "cukup dihitung sebagai hasil kali integran dengan luas.",
        "Pertama hitung curl-nya, lalu periksa ketetapannya, kemudian kalikan dengan luas permukaannya, misalnya medan putar tegar.",
        "Contoh: medan ⟨−y, x, 0⟩ bercurl tetap ⟨0, 0, 2⟩ sehingga integral permukaannya 2 dikali luas permukaan. Latihan: hitung "
        "curl medan ⟨−2y, 2x, 0⟩.",
        "Pembahasan tidak membahas medan linear dengan curl bergantung posisi; contoh memakai bentuk tetap.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 3.",
        "Mengalikan curl dengan luas proyeksi alih-alih luas permukaan.",
        S2,
    ),
    s(
        "Curl yang perlu disederhanakan",
        "Pembaca mampu menyederhanakan curl, lalu menyusun bentuk akhirnya.",
        ["Pengelompokan suku", "Penyederhanaan sebelum integral", "Contoh medan polinomial"],
        "Curl medan polinomial sering memuat suku yang dapat dikelompokkan sehingga bentuknya lebih ringkas. Penyederhanaan itu "
        "mempermudah penilaian integral permukaan.",
        "Pertama hitung curl-nya, lalu kelompokkan sukunya, kemudian sederhanakan, misalnya medan polinomial.",
        "Contoh: curl medan ⟨x y, x², 0⟩ adalah ⟨0, 0, x⟩ sehingga integrannya sederhana. Latihan: hitung dan sederhanakan curl medan "
        "⟨x² y, x y², 0⟩.",
        "Pembahasan tidak membahas penyederhanaan dengan faktorisasi tingkat lanjut; contoh memakai pengelompokan sederhana.",
        "Subbab ini memakai Subbab A dan aturan turunan Buku 23 Bab 1.",
        "Membiarkan curl dalam bentuk panjang sehingga integrannya sulit dihitung.",
        S3,
    ),
    s(
        "Pemeriksaan hasil curl sebelum melangkah",
        "Pembaca mampu memeriksa hasil, lalu menolak curl yang keliru.",
        ["Pemeriksaan dengan div curl", "Pemeriksaan pada satu titik", "Contoh medan ruang"],
        "Hasil curl diperiksa dengan identitas div curl = 0 atau dengan evaluasi pada satu titik. Pemeriksaan itu menangkap kekeliruan "
        "tanda sebelum integral disusun.",
        "Pertama hitung curl-nya, lalu periksa identitasnya, kemudian evaluasi pada satu titik, misalnya medan ruang.",
        "Contoh: curl medan ⟨x y, y z, z x⟩ adalah ⟨−y, −z, −x⟩ yang berdivergensi nol. Latihan: periksa curl medan "
        "⟨x z, y z, x y⟩.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A dan identitas Buku 23 Bab 10.",
        "Melangkah ke integral permukaan tanpa memeriksa hasil curl.",
        S1,
    ),
    s(
        "Kasus batas: curl nol pada medan yang tidak konservatif",
        "Pembaca mampu menjelaskan hasil, lalu membatasi kesimpulannya pada domainnya.",
        ["Curl nol pada domain berlubang", "Sisi permukaan yang nol", "Contoh medan kebalikan jarak"],
        "Curl nol membuat sisi permukaan teorema nol, tetapi hasil itu tidak selalu berarti integral garisnya nol pada domain berlubang. "
        "Kesimpulannya harus dibatasi pada permukaan yang tidak memuat singularitas.",
        "Pertama hitung curl-nya, lalu periksa domainnya, kemudian batasi kesimpulannya, misalnya medan kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol di luar sumbu sehingga sisi permukaannya nol pada permukaan yang menghindari sumbu. "
        "Latihan: periksa permukaan cakram yang memuat titik asal.",
        "Pembahasan tidak membahas penanganan lubang secara rinci; bentuknya ada pada Buku 26 Bab 10.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian langkah curl.",
        "Menyimpulkan integral garis nol dari curl nol pada permukaan yang menghindari singularitas.",
        S2,
    ),
)
