# -*- coding: utf-8 -*-
"""bab18_c12.py — Bab 12 Buku 18: Aplikasi Pengali Lagrange dalam Ekonomi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi ekonomi "
S1 += "Lagrange."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala anggaran."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 aplikasi ekonomi."

BAB = bab(
    "Aplikasi Pengali Lagrange dalam Ekonomi",
    "Bab ini menyelesaikan masalah biaya minimum dan utilitas maksimum dengan satu kendala anggaran.",
    "Tanpa pembahasan permintaan pasar dan kesetimbangan; seluruh kasus dibatasi pada satu kendala anggaran linear.",
    s(
        "Kendala anggaran dan fungsi sasaran",
        "Pembaca mampu menyusun kendala anggaran beserta fungsi sasarannya, lalu menyebutkan besaran yang dioptimalkan.",
        [
            "Kendala anggaran berbentuk linear",
            "Fungsi sasaran berupa biaya atau manfaat",
            "Contoh anggaran 4x + 6y = 120",
        ],
        "Kendala anggaran menyatakan batas pengeluaran sebagai persamaan linear dua peubah. Fungsi sasaran menyatakan "
        "besaran yang hendak diminimumkan atau dimaksimumkan.",
        "Pertama susun kendala anggarannya, lalu tentukan fungsi sasarannya, kemudian tuliskan masalahnya, misalnya "
        "4x + 6y = 120 dengan manfaat x y.",
        "Contoh: anggaran 4x + 6y = 120 dengan manfaat U(x, y) = x y menjadi masalah optimasi terbatas. Latihan: susun "
        "kendala anggaran 5x + 10y = 100 dengan manfaat x²y.",
        "Pembahasan tidak membahas anggaran berbentuk pertidaksamaan; bentuk itu diselesaikan dengan memeriksa batas.",
        "Subbab ini memakai pengali Lagrange Bab 8 dan model ekonomi Buku 16 Bab 14.",
        "Memasukkan harga sebagai peubah, padahal harga pada kendala anggaran sudah tetap.",
        S1,
    ),
    s(
        "Manfaat maksimum dengan anggaran linear",
        "Pembaca mampu menentukan kombinasi masukan yang memaksimumkan manfaat, lalu memeriksanya pada kendala anggaran.",
        [
            "Sistem Lagrange dengan kendala linear",
            "Kandidat dengan perbandingan manfaat dan harga",
            "Contoh U(x, y) = x y dengan 4x + 6y = 120",
        ],
        "Manfaat maksimum dicari dengan menyamakan gradien manfaat dan gradien anggaran. Kandidatnya memenuhi perbandingan "
        "manfaat marginal terhadap harga masing-masing masukan.",
        "Pertama susun sistem Lagrange, lalu selesaikan dengan kendala anggarannya, kemudian periksa hasilnya, misalnya "
        "x y dengan 4x + 6y = 120 memberi (15, 10).",
        "Contoh: U(x, y) = x y dengan anggaran 4x + 6y = 120 memiliki kandidat (15, 10) dengan manfaat 150. Latihan: cari "
        "kandidat U(x, y) = x y dengan 5x + 5y = 100.",
        "Pembahasan tidak membahas batas maksimum tiap masukan; kendala dibatasi pada anggaran linear saja.",
        "Subbab ini memakai Subbab A dan sistem Lagrange Bab 8.",
        "Memakai perbandingan manfaat tanpa memperhatikan harga, sehingga kandidatnya tidak memenuhi anggaran.",
        S2,
    ),
    s(
        "Biaya minimum dengan target keluaran",
        "Pembaca mampu menentukan kombinasi masukan berbiaya minimum untuk target keluaran tertentu, lalu menafsirkan "
        "hasilnya.",
        [
            "Fungsi biaya sebagai sasaran",
            "Target keluaran sebagai kendala",
            "Contoh C(x, y) = 4x + 6y dengan x y = 150",
        ],
        "Biaya minimum untuk target keluaran tertentu dicari dengan meminimumkan fungsi biaya pada kendala keluaran. "
        "Kandidatnya memenuhi perbandingan harga terhadap keluaran marginal.",
        "Pertama susun fungsi biayanya, lalu susun kendala keluarannya, kemudian selesaikan sistem Lagrangenya, misalnya "
        "4x + 6y dengan x y = 150 memberi (15, 10).",
        "Contoh: C(x, y) = 4x + 6y dengan kendala x y = 150 memiliki kandidat (15, 10) dengan biaya 120. Latihan: cari "
        "kandidat C(x, y) = 2x + 8y dengan x y = 100.",
        "Pembahasan tidak membahas target keluaran yang berubah; target dianggap tetap sepanjang perhitungan.",
        "Subbab ini memakai Subbab B dan kendala Bab 8.",
        "Meminimumkan biaya tanpa memenuhi kendala keluaran, sehingga hasilnya tidak sah.",
        S3,
    ),
    s(
        "Tafsir pengali sebagai nilai bayangan anggaran",
        "Pembaca mampu menafsirkan pengali sebagai nilai bayangan anggaran, lalu menjelaskan artinya bagi keputusan.",
        [
            "Pengali sebagai tambahan manfaat per tambahan anggaran",
            "Tafsir tanda dan besar pengali",
            "Contoh λ = 2,5 pada anggaran tertentu",
        ],
        "Pada masalah anggaran, pengali menyatakan tambahan manfaat yang diperoleh dari satu satuan tambahan anggaran. "
        "Nilainya karena itu disebut nilai bayangan anggaran.",
        "Pertama tentukan nilai pengalinya, lalu tafsirkan besarannya, kemudian hubungkan dengan keputusan, misalnya "
        "λ = 2,5 berarti tambahan satu satuan anggaran menaikkan manfaat 2,5.",
        "Contoh: pada U(x, y) = x y dengan anggaran 4x + 6y = 120, pengali bernilai 2,5 sehingga tambahan satu satuan "
        "anggaran menaikkan manfaat sekitar 2,5. Latihan: tafsirkan pengali 1,5 pada masalah anggaran lain.",
        "Pembahasan tidak membahas tafsir nilai bayangan dalam pasar nyata; tafsir dibatasi pada perubahan manfaat.",
        "Subbab ini memakai Subbab B dan tafsir pengali Bab 8.",
        "Menafsirkan pengali sebagai total manfaat, padahal pengali adalah tambahan manfaat per satuan anggaran.",
        S1,
    ),
    s(
        "Kasus batas: anggaran tidak cukup untuk target",
        "Pembaca mampu menentukan bahwa anggaran tidak cukup untuk mencapai target, lalu menyatakan kesimpulan yang tepat.",
        [
            "Target yang tidak dapat dicapai",
            "Ketiadaan kandidat yang sah",
            "Contoh anggaran 100 dengan target x y = 900",
        ],
        "Sebagian target tidak dapat dicapai dengan anggaran yang tersedia, sehingga masalahnya tidak memiliki jawaban "
        "sah. Keadaan itu dikenali dari perbandingan target dengan kemampuan anggaran.",
        "Pertama hitung kemampuan maksimum anggaran, lalu bandingkan dengan target, kemudian simpulkan, misalnya anggaran "
        "100 tidak mencapai keluaran 900.",
        "Contoh: anggaran 2x + 2y = 100 dengan target x y = 900 tidak tercapai, karena keluaran maksimumnya hanya 625. "
        "Latihan: periksa target x y = 400 pada anggaran 2x + 2y = 100.",
        "Pembahasan tidak membahas anggaran berlebih; seluruh kasus dibatasi pada anggaran yang terbatas.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi ekonomi.",
        "Melaporkan kandidat dari sistem yang tidak berpenyelesaian, padahal targetnya tidak tercapai.",
        S2,
    ),
)
