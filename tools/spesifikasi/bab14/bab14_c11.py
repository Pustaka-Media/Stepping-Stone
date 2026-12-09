# -*- coding: utf-8 -*-
"""bab14_c11.py — Bab 11 Buku 14: Media dengan Kepadatan Tidak Seragam."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Media dengan Kepadatan Tidak Seragam",
    "Bab ini menangani bahan yang kepadatannya berubah menurut posisi. Polanya sama dengan bab sebelumnya, tetapi "
    "fungsinya berubah dan pemeriksaan satuannya menjadi lebih menuntut.",
    s(
        "Kepadatan sebagai fungsi posisi",
        "Pembaca mampu menyusun kepadatan sebagai fungsi posisi, lalu menjelaskan akibatnya pada besaran total.",
        [
            "Kepadatan yang bergantung pada satu arah",
            "Penjumlahan potongan sebagai jalan satu-satunya",
            "Contoh kepadatan 3 + x pada batang panjang 4",
        ],
        "Bila kepadatan berubah menurut posisi, besaran totalnya tidak dapat dihitung dengan satu perkalian. Setiap "
        "potongan harus dihitung dengan kepadatannya sendiri.",
        "Pertama nyatakan kepadatannya sebagai fungsi, lalu susun potongan besarannya, kemudian integralkan, misalnya "
        "3 + x.",
        "Contoh: kepadatan 3 + x pada batang dari 0 sampai 4 memberi massa 20 satuan. Latihan: hitung massa untuk kepadatan "
        "2 + 2x pada batang dari 0 sampai 3.",
        "Pembahasan tidak membahas kepadatan yang berubah pada dua arah; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 5 Subbab B dan menjadi pola dasar bab ini.",
        "Memakai kepadatan pada satu titik sebagai kepadatan seluruh bahan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kepadatan berubah.",
    ),
    s(
        "Batang dengan kepadatan yang mengecil",
        "Pembaca mampu menghitung besaran pada batang yang kepadatannya mengecil, lalu memeriksanya dengan rata-rata.",
        [
            "Kepadatan yang menurun terhadap posisi",
            "Pemeriksaan melalui kepadatan rata-rata",
            "Contoh kepadatan 5 − x pada [0, 4]",
        ],
        "Batang yang kepadatannya mengecil tetap dihitung dengan integral, dan hasilnya dapat diperiksa dengan kepadatan "
        "rata-ratanya. Pemeriksaan itu menangkap kesalahan tanda pada fungsi kepadatannya.",
        "Pertama susun fungsi kepadatannya, lalu integralkan, kemudian periksa dengan rata-ratanya, misalnya 5 − x.",
        "Contoh: kepadatan 5 − x pada [0, 4] memberi massa 12 satuan. Latihan: hitung massa untuk kepadatan 6 − 2x pada "
        "[0, 2].",
        "Pembahasan tidak membahas kepadatan yang menjadi negatif; bentuk itu menandakan model yang tidak sah.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan model.",
        "Menerima kepadatan negatif di sebagian selang tanpa memeriksa keberlakuan modelnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 kepadatan mengecil.",
    ),
    s(
        "Bahan dengan kepadatan yang berubah menurut ketinggian",
        "Pembaca mampu menghitung besaran pada bahan yang kepadatannya berubah menurut ketinggian, lalu menyesuaikan "
        "peubah integralnya.",
        [
            "Kepadatan sebagai fungsi ketinggian",
            "Luas penampang sebagai pengali",
            "Contoh tanah dengan kepadatan 1 + 0,2y pada kedalaman 5",
        ],
        "Pada bahan yang tersusun tegak, kepadatan berubah menurut ketinggian dan luas penampang menjadi pengali. Integralnya "
        "disusun terhadap ketinggian, bukan terhadap panjang mendatar.",
        "Pertama tentukan luas penampangnya, lalu susun integrannya terhadap ketinggian, kemudian hitung, misalnya tanah "
        "berlapis.",
        "Contoh: tanah dengan penampang 2 meter persegi dan kepadatan 1 + 0,2y pada kedalaman 0 sampai 5 memberi massa 15 "
        "satuan. Latihan: hitung massa untuk kepadatan 1 + 0,4y pada kedalaman 0 sampai 5.",
        "Pembahasan tidak membahas lapisan dengan kepadatan yang melompat; bentuk itu dipecah pada titik lompatnya.",
        "Subbab ini memakai Subbab A dan Bab 6 Subbab A.",
        "Mengintegralkan terhadap panjang mendatar padahal kepadatannya berubah menurut ketinggian.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 kepadatan menurut ketinggian.",
    ),
    s(
        "Pemeriksaan satuan pada media tidak seragam",
        "Pembaca mampu memeriksa satuan pada media tidak seragam, lalu menemukan sumber ketidaksesuaiannya.",
        [
            "Satuan kepadatan dikali satuan panjang atau luas",
            "Contoh kepadatan per meter dan panjang dalam sentimeter",
            "Penyelarasan satuan sebelum integral",
        ],
        "Satuan hasil integral media tidak seragam adalah hasil kali satuan kepadatan dan satuan diferensialnya. "
        "Ketidaksesuaian satuan hampir selalu berasal dari campuran meter dan sentimeter.",
        "Pertama periksa satuan kepadatannya, lalu satuan diferensialnya, kemudian selaraskan, misalnya kepadatan per meter "
        "dengan panjang sentimeter.",
        "Contoh: kepadatan 3 gram per sentimeter pada batang sepanjang 2 meter harus diselaraskan menjadi 200 sentimeter. "
        "Latihan: selaraskan kepadatan 5 gram per meter pada batang 300 sentimeter.",
        "Pembahasan tidak membahas satuan nonmetrik; penyelarasan mengikuti faktor baku.",
        "Subbab ini memakai Subbab A sampai C dan menjadi pemeriksaan satuan.",
        "Mengintegralkan satuan yang berbeda tanpa penyelarasan, sehingga hasilnya keliru sebesar faktor konversi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 satuan media tidak seragam.",
    ),
    s(
        "Kasus batas: kepadatan yang berubah secara mendadak",
        "Pembaca mampu menangani kepadatan yang berubah mendadak, lalu memecah integralnya di titik perubahan itu.",
        [
            "Titik tempat kepadatan melompat",
            "Pemecahan integral di titik itu",
            "Contoh dua lapisan berbeda",
        ],
        "Kepadatan yang berubah mendadak tidak dapat dinyatakan satu fungsi tunggal. Integralnya dipecah di titik perubahan, "
        "dan setiap bagian memakai fungsinya sendiri.",
        "Pertama cari titik perubahannya, lalu pecah integralnya, kemudian jumlahkan bagiannya, misalnya dua lapisan.",
        "Contoh: bahan dengan kepadatan 1 pada [0, 2] dan 3 pada [2, 5] memberi massa 11 satuan. Latihan: hitung massa "
        "untuk kepadatan 2 pada [0, 1] dan 5 pada [1, 3].",
        "Pembahasan tidak membahas perubahan yang berlapis banyak; polanya sama dan diulang.",
        "Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 15.",
        "Memaksakan satu fungsi pada kepadatan yang melompat, sehingga salah satu lapisan terhitung keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kepadatan melompat.",
    ),
)
