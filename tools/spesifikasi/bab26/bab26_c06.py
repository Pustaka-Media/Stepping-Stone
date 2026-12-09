# -*- coding: utf-8 -*-
"""bab26_c06.py — Bab 6 Buku 26: Sirkulasi sepanjang Keliling."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 sirkulasi batas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 sirkulasi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Circulation around a Boundary*."

BAB = bab(
    "Sirkulasi sepanjang Keliling dan Tafsirnya",
    "Bab ini menghitung sirkulasi medan sepanjang batas wilayah beserta pembacaan fisiknya.",
    "Tanpa pembahasan vortisitas secara mikroskopik; tafsirnya dibatasi pada sirkulasi menyeluruh.",
    s(
        "Sirkulasi sebagai sisi kiri teorema",
        "Pembaca mampu menghitung sirkulasi, lalu menyetarakannya dengan sisi ganda.",
        ["Integral garis sepanjang batas", "Penyetaraan dengan integral ganda", "Contoh medan ⟨−y, x⟩"],
        "Sirkulasi sepanjang batas wilayah adalah sisi kiri teorema Green. Nilainya sama dengan integral ganda selisih turunan "
        "silang di dalam wilayah.",
        "Pertama hitung sirkulasinya, lalu hitung sisi gandanya, kemudian bandingkan hasilnya, misalnya medan putar tegar.",
        "Contoh: medan ⟨−y, x⟩ pada keliling persegi satuan memberi sirkulasi 2 dari kedua sisi. Latihan: hitung pada persegi "
        "berukuran dua.",
        "Pembahasan tidak membahas sirkulasi pada batas berlubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A Bab 2 dan sirkulasi Buku 24 Bab 8.",
        "Menghitung sisi ganda dengan selisih terbalik sehingga hasilnya negatif.",
        S1,
    ),
    s(
        "Tafsir sirkulasi pada aliran fluida",
        "Pembaca mampu menafsirkan hasil, lalu menyebutkan ciri aliran yang berputar.",
        ["Sirkulasi besar pada aliran berputar", "Sirkulasi nol pada aliran irrotasional", "Contoh dua aliran"],
        "Sirkulasi besar menandakan aliran berputar menyeluruh sepanjang batas, sedangkan sirkulasi nol menandakan aliran "
        "irrotasional di dalam wilayah. Tafsir itu dipakai membaca pola aliran.",
        "Pertama hitung sirkulasinya, lalu bandingkan dengan aliran pembanding, kemudian tafsirkan polanya, misalnya dua aliran.",
        "Contoh: aliran ⟨−y, x⟩ memberi sirkulasi 2π sedangkan aliran radial memberi 0. Latihan: tafsirkan sirkulasi aliran "
        "⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas aliran dengan putaran berlawanan di dalam wilayah; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan tafsir putaran Buku 23 Bab 7.",
        "Menyimpulkan aliran lurus dari sirkulasi nol pada satu batas.",
        S2,
    ),
    s(
        "Sirkulasi pada wilayah yang terbagi",
        "Pembaca mampu memakai sifat penjumlahan, lalu menghitung sirkulasi wilayah gabungan.",
        ["Penjumlahan sirkulasi dua bagian", "Batas dalam yang meniadakan", "Contoh persegi panjang terbagi"],
        "Sirkulasi wilayah gabungan sama dengan jumlah sirkulasi bagiannya karena batas dalam ditempuh dua arah. Sifat itu memudahkan "
        "perhitungan wilayah tak beraturan.",
        "Pertama pecah wilayahnya, lalu hitung sirkulasi tiap bagian, kemudian jumlahkan, misalnya persegi panjang terbagi.",
        "Contoh: persegi panjang berukuran dua kali satu memberi sirkulasi 4 baik dihitung utuh maupun terbagi. Latihan: hitung "
        "wilayah huruf L pada medan yang sama.",
        "Pembahasan tidak membahas pemecahan minimal; jumlah bagian tidak dioptimalkan.",
        "Subbab ini memakai Subbab A dan penggabungan wilayah Bab 3.",
        "Menjumlahkan batas dalam dua kali sehingga hasilnya berlipat.",
        S3,
    ),
    s(
        "Sirkulasi dan putaran lokal",
        "Pembaca mampu menghubungkan keduanya, lalu menjelaskan peran sebaran putaran.",
        ["Putaran lokal yang tersebar", "Penjumlahan atas wilayah", "Contoh putaran yang mengecil ke tepi"],
        "Sirkulasi batas merupakan penjumlahan putaran lokal di seluruh wilayah. Sebaran putaran yang mengecil ke tepi memberi "
        "sirkulasi lebih kecil daripada putaran tetap.",
        "Pertama hitung putaran lokalnya, lalu integralkan atas wilayah, kemudian bandingkan dengan putaran tetap, misalnya medan "
        "yang melemah ke tepi.",
        "Contoh: medan ⟨−y, x⟩ memberi putaran tetap 2 sehingga sirkulasinya dua kali luas. Latihan: hitung untuk medan "
        "⟨−y, x⟩(1 − r).",
        "Pembahasan tidak membahas medan dengan putaran berlawanan tanda dalam satu wilayah; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan tafsir curl Buku 23 Bab 7.",
        "Menganggap sirkulasi hanya ditentukan nilai putaran di batas.",
        S1,
    ),
    s(
        "Kasus batas: sirkulasi nol pada wilayah dengan putaran berlawanan",
        "Pembaca mampu menjelaskan hasil nol, lalu memakai pemisahan wilayah.",
        ["Putaran berlawanan yang seimbang", "Pemisahan wilayah", "Contoh medan berganti tanda"],
        "Sirkulasi batas dapat nol meski di dalam wilayah ada putaran, karena bagian yang berlawanan saling meniadakan. Pemisahan "
        "wilayah memperlihatkan kedua bagian itu.",
        "Pertama hitung putaran lokalnya, lalu periksa tandanya per bagian, kemudian jumlahkan, misalnya medan berganti tanda.",
        "Contoh: medan yang berputar berlawanan di dua belahan memberi sirkulasi total nol. Latihan: periksa medan "
        "⟨−y, x⟩·tanda(x).",
        "Pembahasan tidak membahas medan dengan sebaran putaran rumit; contoh memakai dua belahan sederhana.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian sirkulasi batas.",
        "Menyimpulkan tidak ada putaran karena sirkulasi totalnya nol.",
        S2,
    ),
    s(
        "Sirkulasi pada batas segitiga dan pemeriksaan luas",
        "Pembaca mampu menghitung sirkulasi segitiga, lalu memeriksanya dengan luasnya.",
        ["Sirkulasi per sisi segitiga", "Pemeriksaan dengan luas segitiga", "Contoh segitiga (0, 0), (1, 0), (1, 2)"],
        "Sirkulasi segitiga dihitung per sisi lalu diperiksa melalui hubungannya dengan luas. Pemeriksaan itu menangkap kekeliruan "
        "arah pada salah satu sisi.",
        "Pertama hitung sirkulasi tiap sisinya, lalu jumlahkan, kemudian periksa dengan luasnya, misalnya segitiga bersudut tiga "
        "titik.",
        "Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi sirkulasi 2, yaitu dua kali luasnya. Latihan: hitung "
        "untuk segitiga (0, 0), (2, 0), (0, 2).",
        "Pembahasan tidak membahas segitiga dengan orientasi negatif; contoh memakai arah baku.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 5.",
        "Menjumlahkan sisi tanpa memeriksa arah tempuhnya.",
        S3,
    ),
)
