# -*- coding: utf-8 -*-
"""bab27_c11.py — Bab 11 Buku 27: Hasil Sama pada Berbagai Permukaan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 ketidakbergantungan permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan pengganti."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Surface Independence*."

BAB = bab(
    "Hasil Sama pada Berbagai Permukaan Penutup",
    "Bab ini mendemonstrasikan bahwa hasil teorema tidak bergantung permukaan penutup yang dipilih.",
    "Tanpa pembuktian melalui teorema Gauss; pembuktiannya cukup disebut sebagai akibat teorema itu.",
    s(
        "Dua permukaan dengan batas sama",
        "Pembaca mampu menghitung dua permukaan, lalu membandingkan hasilnya.",
        ["Cakram datar dan setengah bola", "Hasil yang sama", "Contoh medan dengan curl tetap"],
        "Dua permukaan yang batasnya sama memberi hasil integral permukaan yang sama. Kesamaan itu berlaku bila medannya halus pada "
        "kedua permukaan.",
        "Pertama hitung hasil pada permukaan pertama, lalu pada permukaan kedua, kemudian bandingkan hasilnya, misalnya cakram dan "
        "setengah bola.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram dan setengah bola dengan batas lingkaran satuan sama-sama memberi 2π. Latihan: hitung "
        "kedua permukaan untuk medan ⟨−2y, 2x, 0⟩.",
        "Pembahasan tidak membahas permukaan yang menyentuh singularitas medan; bentuk itu dikecualikan.",
        "Subbab ini memakai Subbab A Bab 5 dan Subbab A Bab 8.",
        "Menyimpulkan hasil berbeda karena integrannya tampak berbeda.",
        S1,
    ),
    s(
        "Selisih dua permukaan sebagai permukaan tertutup",
        "Pembaca mampu menyusun selisih, lalu menjelaskan hasil nolnya.",
        ["Selisih membentuk permukaan tertutup", "Hasil nol pada medan bercurl nol", "Contoh cakram dan mangkuk"],
        "Selisih dua permukaan dengan batas sama membentuk permukaan tertutup. Hasil integral pada permukaan tertutup itu nol bila "
        "curl medannya nol di dalamnya.",
        "Pertama susun selisih kedua permukaannya, lalu hitung integralnya, kemudian tafsirkan hasil nolnya, misalnya cakram dan "
        "mangkuk.",
        "Contoh: selisih cakram dan setengah bola membentuk permukaan tertutup dengan integral nol pada medan bercurl nol. Latihan: "
        "susun selisih untuk dua bidang miring.",
        "Pembahasan tidak membahas permukaan tertutup dengan singularitas di dalamnya; bentuk itu ada pada Bab 12.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 3.",
        "Menjumlahkan kedua hasil tanpa membalik orientasi salah satunya.",
        S2,
    ),
    s(
        "Pemilihan permukaan untuk memeriksa hasil",
        "Pembaca mampu memilih permukaan kedua, lalu memakainya sebagai pemeriksaan.",
        ["Permukaan pengganti paling ringan", "Pemeriksaan hasil permukaan pertama", "Contoh permukaan lengkung"],
        "Permukaan pengganti yang paling ringan dipakai memeriksa hasil permukaan pertama. Kesamaan hasil itu menangkap kekeliruan "
        "parameterisasi.",
        "Pertama hitung permukaan aslinya, lalu hitung permukaan penggantinya, kemudian bandingkan hasilnya, misalnya permukaan "
        "lengkung.",
        "Contoh: hasil pada setengah bola diperiksa dengan cakram datar yang batasnya sama. Latihan: periksa hasil pada kerucut terbuka "
        "dengan cakram datar.",
        "Pembahasan tidak membahas pemeriksaan untuk permukaan yang tidak memiliki pengganti datar; bentuk itu dihitung langsung.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 5.",
        "Memilih permukaan pengganti yang batasnya berbeda.",
        S3,
    ),
    s(
        "Ketidakbergantungan permukaan dan medan konservatif",
        "Pembaca mampu menghubungkan keduanya, lalu menjelaskan hasil nol pada medan konservatif.",
        ["Curl nol pada medan konservatif", "Hasil permukaan nol", "Contoh medan gradien"],
        "Pada medan konservatif, curl-nya nol sehingga integral permukaan pada setiap permukaan penutup bernilai nol. Keadaan itu "
        "menyatukan sifat konservatif dengan ketidakbergantungan permukaan.",
        "Pertama hitung curl-nya, lalu periksa hasil nolnya, kemudian hubungkan dengan sifat konservatif, misalnya medan gradien.",
        "Contoh: medan ⟨2x, 2y, 2z⟩ bercurl nol sehingga integral permukaannya nol pada semua permukaan. Latihan: periksa medan "
        "⟨y z, x z, x y⟩.",
        "Pembahasan tidak membahas medan curl nol pada domain berlubang; bentuk itu ada pada Bab 12.",
        "Subbab ini memakai Subbab A dan sifat konservatif Buku 25 Bab 1.",
        "Menganggap ketidakbergantungan permukaan hanya berlaku pada medan konservatif.",
        S1,
    ),
    s(
        "Kasus batas: permukaan yang memotong singularitas",
        "Pembaca mampu memeriksa singularitas, lalu membatasi kesimpulannya.",
        ["Permukaan yang memuat singularitas", "Hasil yang tidak sama", "Contoh medan kebalikan jarak"],
        "Ketidakbergantungan permukaan hanya berlaku bila medan halus pada semua permukaan yang dipilih. Permukaan yang memuat "
        "singularitas memberi hasil berbeda.",
        "Pertama tandai singularitasnya, lalu periksa kedua permukaannya, kemudian bandingkan hasilnya, misalnya medan kebalikan "
        "jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² memberi hasil berbeda pada permukaan yang memuat titik asal dan yang menghindarinya. Latihan: "
        "periksa dua permukaan untuk lingkaran berjari-jari 2.",
        "Pembahasan tidak membahas penanganan lubang secara rinci; bentuknya ada pada Buku 26 Bab 10.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian ketidakbergantungan permukaan.",
        "Menyimpulkan hasil sama tanpa memeriksa singularitas medan.",
        S2,
    ),
)
