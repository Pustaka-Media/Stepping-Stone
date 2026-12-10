# -*- coding: utf-8 -*-
"""bab14_c13.py — Bab 13 Buku 14: Kerja Memompa Fluida dari Tangki."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kerja Memompa Fluida dari Tangki",
    "Bab ini menghitung kerja untuk mengangkat fluida keluar dari tangki. Setiap lapisan fluida diangkat dengan jarak yang "
    "berbeda, sehingga kerja total menuntut integral.",
    s(
        "Gagasan lapisan fluida dan jarak angkatnya",
        "Pembaca mampu menyusun kerja untuk satu lapisan fluida, lalu menjelaskan mengapa jaraknya berbeda setiap lapisan.",
        [
            "Berat lapisan sebagai gaya",
            "Jarak angkat bergantung ketinggian lapisan",
            "Contoh tangki silinder setinggi 4 m",
        ],
        "Setiap lapisan fluida memiliki berat sendiri dan harus diangkat dengan jarak yang bergantung pada ketinggiannya. "
        "Karena itu kerja total adalah integral, bukan satu perkalian.",
        "Pertama tentukan berat lapisan, lalu tentukan jarak angkatnya, kemudian susun potongan kerjanya, misalnya tangki "
        "silinder.",
        "Contoh: lapisan air paling bawah pada tangki setinggi 4 m diangkat sejauh 4 m, sedangkan lapisan teratas hanya "
        "sejauh 0 m. Latihan: tentukan jarak angkat lapisan pada ketinggian 1 m.",
        "Pembahasan tidak membahas kebocoran atau gesekan pompa; bentuk itu diabaikan pada model sederhana.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi gagasan pokok bab ini.",
        "Memakai satu jarak angkat untuk seluruh lapisan, sehingga kerjanya keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kerja memompa.",
    ),
    s(
        "Rumus kerja memompa dan penerapannya",
        "Pembaca mampu menerapkan rumus kerja memompa, lalu menghitungnya untuk tangki silinder.",
        [
            "W = ∫ρgA(y)·D(y) dy",
            "A(y) luas lapisan dan D(y) jarak angkat",
            "Contoh tangki silinder jari-jari 1 m dan tinggi 4 m",
        ],
        "Kerja memompa adalah integral berat lapisan dikali jarak angkatnya. Luas lapisan dan jarak angkat dinyatakan sebagai "
        "fungsi ketinggian, dan keduanya harus diperiksa pada satu titik sebelum diintegralkan.",
        "Pertama nyatakan luas lapisan, lalu nyatakan jarak angkatnya, kemudian integralkan, misalnya tangki silinder.",
        "Contoh: tangki silinder berjari-jari 1 m dan tinggi 4 m yang dipompa sampai permukaan atas memerlukan kerja sekitar "
        "246.301 joule. Latihan: hitung kerja untuk tangki berjari-jari 2 m dan tinggi 3 m.",
        "Pembahasan tidak membahas pompa yang mengangkat fluida melewati ketinggian tertentu; bentuk itu menambah jarak "
        "angkat tetap.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Menukar luas lapisan dengan volume total, sehingga integrannya tidak berdimensi kerja per ketinggian.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 kerja memompa.",
    ),
    s(
        "Tangki dengan penampang yang berubah",
        "Pembaca mampu menghitung kerja memompa pada tangki yang penampangnya berubah, lalu menyatakan luas lapisannya.",
        [
            "Luas lapisan sebagai fungsi ketinggian",
            "Kesebangunan untuk tangki kerucut",
            "Contoh kerucut terbalik jari-jari 2 m dan tinggi 4 m",
        ],
        "Tangki yang penampangnya berubah menuntut luas lapisan sebagai fungsi ketinggian. Pada tangki kerucut, kesebangunan "
        "menghubungkan jari-jari lapisan dengan ketinggiannya.",
        "Pertama nyatakan jari-jari lapisan, lalu susun luasnya, kemudian integralkan bersama jarak angkatnya, misalnya "
        "kerucut terbalik.",
        "Contoh: kerucut terbalik berjari-jari puncak 2 m dan tinggi 4 m memerlukan kerja sekitar 164.201 joule untuk "
        "dipompa sampai permukaan atas. Latihan: hitung kerja untuk kerucut berjari-jari 1 m dan tinggi 3 m.",
        "Pembahasan tidak membahas bentuk tangki yang tidak sebangun; bentuk itu memerlukan fungsi luas tersendiri.",
        "Subbab ini memakai Subbab B dan Buku 13 Bab 12.",
        "Memakai jari-jari puncak untuk seluruh lapisan, sehingga kerjanya terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 pompa pada tangki berubah.",
    ),
    s(
        "Pemeriksaan melalui energi potensial",
        "Pembaca mampu memeriksa hasil kerja memompa melalui energi potensial, lalu menjelaskan asumsinya.",
        [
            "Energi potensial seluruh fluida bila terkumpul di satu titik",
            "Perbedaan dengan hasil integral",
            "Contoh tangki silinder",
        ],
        "Kerja memompa dapat diperiksa dengan energi potensial jika seluruh fluida dianggap terkumpul pada satu ketinggian. "
        "Pemeriksaan itu memberi batas kasar, bukan kesamaan persis.",
        "Pertama hitung energi potensial kasarnya, lalu bandingkan dengan hasil integral, kemudian tafsirkan selisihnya, "
        "misalnya tangki silinder.",
        "Contoh: energi potensial air tangki silinder jari-jari 1 m dan tinggi 4 m diukur dari pusat massanya memberi batas "
        "bawah kerja pompa. Latihan: periksa hasil tangki berjari-jari 2 m dan tinggi 3 m.",
        "Pembahasan tidak membahas pemeriksaan melalui daya pompa; bentuk itu menjadi bahan pelajaran fisika.",
        "Subbab ini memakai Subbab B dan Bab 7 Subbab C.",
        "Menyamakan kerja pompa dengan energi potensial pada satu titik tanpa memeriksa jarak angkatnya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 pemeriksaan energi potensial.",
    ),
    s(
        "Kasus batas: tangki yang dipompa melewati bibir atas",
        "Pembaca mampu menangani tangki yang dipompa melewati bibir atas, lalu menambahkan jarak angkat tetap.",
        [
            "Jarak angkat tetap di atas tangki",
            "Penambahan pada D(y)",
            "Contoh pompa 2 m di atas tangki",
        ],
        "Bila fluida harus dipompa melewati ketinggian tertentu di atas tangki, jarak angkatnya bertambah dengan nilai tetap. "
        "Penambahan itu harus masuk ke fungsi jarak, bukan ke hasil akhir.",
        "Pertama tentukan jarak tambahannya, lalu susun fungsi jarak angkatnya, kemudian integralkan, misalnya pompa 2 m di "
        "atas tangki.",
        "Contoh: tangki silinder berjari-jari 1 m dan tinggi 4 m yang dipompakan 2 m di atas bibir atas memerlukan kerja "
        "tambahan sebesar berat total dikali 2 m. Latihan: hitung kerja tambahan untuk tinggi 3 m.",
        "Pembahasan tidak membahas pipa dengan gesekan; bentuk itu menjadi bahan pelajaran teknik.",
        "Subbab ini menutup Bab 13 dan menjadi peringatan bagi Bab 14.",
        "Menambahkan jarak tetap pada hasil akhir, sehingga kesalahannya tidak tampak pada satuan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 pompa melewati bibir.",
    ),
)
