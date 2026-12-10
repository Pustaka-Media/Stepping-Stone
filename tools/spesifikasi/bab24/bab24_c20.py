# -*- coding: utf-8 -*-
"""bab24_c20.py — Bab 20 Buku 24: Medan Gaya dan Medan Kecepatan Fluida."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penerapan fisika."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penerapan aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Work and Flow Applications*."

BAB = bab(
    "Aplikasi pada Medan Gaya dan Medan Kecepatan Fluida",
    "Bab ini menerapkan integral garis pada dua konteks utama: gaya mekanis dan aliran fluida.",
    "Tanpa perhitungan fluks permukaan; fluks permukaan ada pada Buku 21 Bab 8 dan Buku 28.",
    s(
        "Tafsir integral garis pada medan gaya",
        "Pembaca mampu menafsirkan hasil, lalu menyebutkan satuannya pada medan gaya.",
        ["Hasil sebagai kerja", "Satuan joule", "Contoh gaya dorong pada lintasan"],
        "Pada medan gaya, integral garis medan dibaca sebagai kerja dengan satuan joule. Tanda hasilnya menyatakan arah kerja relatif "
        "terhadap gerak benda.",
        "Pertama kenali medan sebagai gaya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya gaya dorong.",
        "Contoh: gaya dorong tetap 5 newton sepanjang 4 meter melakukan kerja 20 joule. Latihan: hitung kerja gaya 3 newton sepanjang "
        "7 meter.",
        "Pembahasan tidak membahas perubahan energi kinetik; tafsirannya dibatasi pada kerja.",
        "Subbab ini memakai kerja Bab 2 dan satuan Bab 18.",
        "Menuliskan hasil tanpa satuan sehingga tafsirnya kabur.",
        S1,
    ),
    s(
        "Tafsir integral garis pada medan kecepatan",
        "Pembaca mampu menafsirkan hasil, lalu menjelaskan arti sirkulasi pada aliran.",
        ["Hasil sebagai sirkulasi aliran", "Tafsir putaran menyeluruh", "Contoh aliran berputar"],
        "Pada medan kecepatan, integral garis tertutup dibaca sebagai sirkulasi aliran. Nilainya menyatakan kecenderungan aliran "
        "berputar sepanjang kurva itu.",
        "Pertama kenali medan sebagai kecepatan, lalu hitung sirkulasinya, kemudian tafsirkan hasilnya, misalnya aliran berputar.",
        "Contoh: medan kecepatan ⟨−y, x⟩ pada lingkaran satuan memberi sirkulasi 2π. Latihan: hitung pada lingkaran berjari-jari 2.",
        "Pembahasan tidak membahas hubungan sirkulasi dengan vortisitas; hubungan itu ada pada Buku 27.",
        "Subbab ini memakai sirkulasi Bab 8 dan tafsir putaran Buku 23 Bab 7.",
        "Membaca sirkulasi sebagai laju aliran, padahal laju aliran diukur melalui fluks.",
        S2,
    ),
    s(
        "Perpindahan partikel pada aliran",
        "Pembaca mampu menghitung perpindahan partikel, lalu menjelaskan artinya pada aliran tetap.",
        ["Garis arus sebagai lintasan partikel", "Integral sepanjang garis arus", "Contoh aliran seragam"],
        "Pada aliran tetap, partikel mengikuti garis arus sehingga lintasannya ditentukan medan kecepatan. Integral sepanjang garis "
        "arus memberi ukuran sepanjang lintasan, dan versi ternormalkan memberi waktu tempuh.",
        "Pertama tentukan garis arusnya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya aliran seragam.",
        "Contoh: aliran seragam ⟨2, 0⟩ sepanjang ruas berpanjang 4 memberi hasil 8. Latihan: hitung aliran seragam ⟨3, 1⟩ sepanjang "
        "ruas mendatar berpanjang 2.",
        "Pembahasan tidak membahas aliran tak tetap; aliran pada contoh selalu tetap.",
        "Subbab ini memakai Subbab B dan medan seragam Buku 22 Bab 6.",
        "Menganggap hasil integral langsung sebagai waktu tempuh tanpa menormalkan medan.",
        S3,
    ),
    s(
        "Kerja dan daya pada medan gaya berubah",
        "Pembaca mampu membandingkan kerja dan daya, lalu menghitung keduanya pada contoh sederhana.",
        ["Kerja sebagai integral garis", "Daya sebagai kerja per waktu", "Contoh gaya berubah pada lintasan"],
        "Kerja dihitung melalui integral garis medan gaya, sedangkan daya adalah kerja per satuan waktu. Keduanya berbeda satuan dan "
        "tidak dapat disamakan.",
        "Pertama hitung kerjanya, lalu bagi dengan waktu tempuhnya, kemudian periksa satuannya, misalnya gaya berubah pada lintasan.",
        "Contoh: kerja 20 joule yang berlangsung 4 sekon memberi daya 5 watt. Latihan: hitung daya bila kerjanya 45 joule dalam "
        "9 sekon.",
        "Pembahasan tidak membahas daya sesaat melalui turunan; contoh memakai daya rata-rata.",
        "Subbab ini memakai Subbab A dan satuan kerja Bab 18.",
        "Menyamakan kerja dengan daya karena satuannya mirip.",
        S1,
    ),
    s(
        "Kasus batas: aliran berputar dengan sirkulasi nol",
        "Pembaca mampu menjelaskan hasil nol, lalu membedakannya dari aliran tanpa putaran.",
        ["Sirkulasi nol pada aliran berputar", "Pembedaan dengan aliran lurus", "Contoh aliran kebalikan jarak"],
        "Aliran yang tampak berputar dapat memberi sirkulasi nol pada kurva tertentu, misalnya kurva berbentuk angka delapan. Keadaan "
        "itu berbeda dari aliran lurus yang sirkulasinya nol pada semua kurva.",
        "Pertama periksa arah putaran alirannya, lalu hitung sirkulasi pada dua kurva, kemudian bandingkan hasilnya, misalnya aliran "
        "kebalikan jarak.",
        "Contoh: aliran ⟨−y, x⟩/r² memberi sirkulasi 2π pada lingkaran berpusat dan nol pada kurva angka delapan. Latihan: periksa "
        "kurva dua lingkaran terpisah.",
        "Pembahasan tidak membahas bilangan lilit; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi gaya dan aliran.",
        "Menyimpulkan aliran tanpa putaran karena satu kurva memberi sirkulasi nol.",
        S2,
    ),
)
