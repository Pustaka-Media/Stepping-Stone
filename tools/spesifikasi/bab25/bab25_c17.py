# -*- coding: utf-8 -*-
"""bab25_c17.py — Bab 17 Buku 25: Persiapan Teorema Vektor lewat Medan Konservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 jembatan teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 menuju teorema integral."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: From Potentials to Integral Theorems*."

BAB = bab(
    "Persiapan Teorema Vektor melalui Medan Konservatif",
    "Bab ini mengaitkan sifat konservatif dengan teorema Green dan Stokes berikutnya.",
    "Tanpa pernyataan teorema; pernyataannya ada pada Buku 26 dan Buku 27.",
    s(
        "Sifat konservatif sebagai kasus khusus teorema",
        "Pembaca mampu menjelaskan hubungan, lalu menempatkan sifat konservatif pada teorema yang sesuai.",
        ["Curl nol sebagai syarat", "Teorema Stokes pada permukaan tertentu", "Contoh medan konservatif"],
        "Sifat konservatif dapat dipandang sebagai kasus khusus teorema Stokes ketika curl medannya nol. Integral permukaan curl "
        "menjadi nol sehingga integral garisnya hanya bergantung ujung.",
        "Pertama hitung curl-nya, lalu terapkan teoremanya, kemudian simpulkan sifat garisnya, misalnya medan konservatif.",
        "Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga integral garisnya hanya bergantung ujung. Latihan: jelaskan akibatnya "
        "untuk medan ⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membuktikan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.",
        "Subbab ini memakai uji curl Bab 4 dan Subbab A Bab 8.",
        "Menganggap teorema Stokes hanya berlaku pada medan konservatif.",
        S1,
    ),
    s(
        "Potensial dan integral lintasan tertutup",
        "Pembaca mampu menjelaskan hasil nol, lalu menghubungkannya dengan teorema daerah.",
        ["Kerja tertutup nol", "Pengaitan dengan integral luasan", "Contoh lingkaran bersingularitas"],
        "Pada medan konservatif, integral tertutupnya nol sehingga integral luas pada teorema Green juga nol. Kasus berlubang menjadi "
        "pengecualian yang dibahas pada Buku 26.",
        "Pertama hitung curl-nya, lalu hubungkan dengan integral luasnya, kemudian simpulkan hasil garisnya, misalnya lingkaran "
        "bersingularitas.",
        "Contoh: medan ⟨2x, 2y⟩ memberi integral luas nol dan integral garis tertutup nol, sedangkan ⟨−y, x, 0⟩/r² memberi "
        "pengecualian. Latihan: jelaskan kasus medan ⟨x, −y⟩ pada lingkaran berpusat.",
        "Pembahasan tidak membahas teorema Green untuk daerah berlubang; bentuknya ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 11.",
        "Menganggap hasil nol selalu berlaku meski medan memiliki singularitas di dalam daerah.",
        S2,
    ),
    s(
        "Peta pemakaian potensial pada buku berikutnya",
        "Pembaca mampu menempatkan potensial pada peta buku, lalu menyebutkan pemakaiannya.",
        ["Potensial pada perhitungan kerja", "Potensial pada teorema Stokes", "Contoh tiga soal"],
        "Potensial dipakai untuk menghitung kerja, menjelaskan sifat konservatif, dan menyederhanakan teorema Stokes. Peta itu "
        "memperlihatkan kelanjutan bahasan ke buku berikutnya.",
        "Pertama kenali jenis soalnya, lalu tentukan peran potensialnya, kemudian pilih buku rujukannya, misalnya tiga soal "
        "berbeda.",
        "Contoh: soal kerja berliku diselesaikan dengan selisih potensial, sedangkan soal permukaan memakai teorema Stokes. Latihan: "
        "tempatkan soal sirkulasi tertutup pada buku yang sesuai.",
        "Pembahasan tidak membahas potensial vektor; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A dan peta jembatan Buku 24 Bab 17.",
        "Menempatkan soal permukaan pada buku potensial sehingga metodenya salah.",
        S3,
    ),
    s(
        "Kesalahan yang harus dihindari saat melanjutkan",
        "Pembaca mampu menyebut kesalahan, lalu menjelaskan akibatnya pada teorema berikutnya.",
        ["Uji tanpa memeriksa domain", "Potensial setempat dipakai menyeluruh", "Contoh medan kebalikan jarak"],
        "Kesalahan paling berbahaya saat melanjutkan adalah memakai potensial setempat sebagai potensial menyeluruh. Kesalahan itu "
        "membuat teorema berikutnya memberi hasil yang bertentangan.",
        "Pertama periksa domainnya, lalu tentukan keberlakuan potensialnya, kemudian sesuaikan pemakaian teoremanya, misalnya medan "
        "kebalikan jarak.",
        "Contoh: memakai potensial sudut tanpa potongan membuat sirkulasi medan kebalikan jarak tampak nol. Latihan: jelaskan hasil "
        "yang benar untuk lingkaran pengeliling.",
        "Pembahasan tidak membahas penyambungan potensial; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab B dan Subbab A Bab 11.",
        "Mengabaikan potongan domain sehingga hasil teoremanya bertentangan.",
        S1,
    ),
    s(
        "Kasus batas: teorema yang tetap berlaku tanpa potensial",
        "Pembaca mampu memisahkan peran potensial, lalu menjelaskan teorema yang tidak memerlukannya.",
        ["Teorema tanpa syarat konservatif", "Peran potensial sebagai penyederhana", "Contoh teorema Gauss"],
        "Sebagian teorema vektor berlaku tanpa syarat konservatif sehingga potensial bukan prasyaratnya. Potensial hanya berperan "
        "sebagai penyederhana pada kasus khusus.",
        "Pertama tentukan teoremanya, lalu periksa syaratnya, kemudian tentukan peran potensialnya, misalnya teorema Gauss.",
        "Contoh: teorema Gauss berlaku untuk medan mana pun yang halus sehingga potensial tidak diperlukan. Latihan: tentukan peran "
        "potensial pada teorema Green bentuk sirkulasi.",
        "Pembahasan tidak membahas pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan teorema.",
        "Menuntut syarat konservatif pada teorema yang tidak memerlukannya.",
        S2,
    ),
)
