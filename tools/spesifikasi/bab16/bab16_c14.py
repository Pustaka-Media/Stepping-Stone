# -*- coding: utf-8 -*-
"""bab16_c14.py — Bab 14 Buku 16: Aplikasi Diferensial Total dalam Model Fisika dan Ekonomi."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Aplikasi Diferensial Total dalam Model Fisika dan Ekonomi",
    "Bab ini memakai diferensial total untuk memperkirakan perubahan model yang dipengaruhi banyak peubah. Setiap model "
    "dibaca sebagai rumus, ditaksir perubahannya, lalu tafsirnya diperiksa dengan satuan.",
    "Tanpa pembahasan model dinamik dan tanpa optimasi; perubahan model dibaca pada satu titik dengan perubahan kecil.",
    s(
        "Menaksir perubahan besaran fisika",
        "Pembaca mampu menaksir perubahan besaran fisika dari perubahan kecil peubahnya, lalu memeriksa satuannya.",
        [
            "Rumus fisika sebagai fungsi beberapa peubah",
            "Penaksiran dengan diferensial total",
            "Contoh volume silinder πr²h",
        ],
        "Besaran fisika yang bergantung beberapa peubah ditaksir perubahannya dengan diferensial total. Satuannya "
        "diperiksa agar tafsirnya tetap sah.",
        "Pertama susun rumusnya, lalu hitung turunan parsialnya, kemudian jumlahkan sumbangan perubahan kecil, misalnya "
        "volume silinder memberi 2πrh dr + πr² dh.",
        "Contoh: volume silinder dengan r = 2, h = 5, dr = 0,1, dan dh = 0,2 berubah dengan taksiran 2π · 2 · 5 · 0,1 + "
        "π · 4 · 0,2 = 2,8π. Latihan: taksir perubahan volume balok p q t dengan perubahan 0,1 pada tiap sisi.",
        "Pembahasan tidak membahas ketidakpastian pengukuran secara statistik; seluruh perubahan dibaca sebagai batas.",
        "Subbab ini memakai diferensial total Bab 7 dan rumus volume Buku 01 Bab 10.",
        "Menjumlahkan sumbangan perubahan tanpa memeriksa satuan tiap suku.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 aplikasi fisika.",
    ),
    s(
        "Menaksir perubahan besaran ekonomi",
        "Pembaca mampu menaksir perubahan besaran ekonomi dengan diferensial total, lalu menafsirkannya sebagai laju "
        "pendapatan atau biaya.",
        [
            "Fungsi pendapatan dua barang",
            "Sumbangan perubahan tiap barang",
            "Contoh pendapatan P(x, y) = 30x + 45y + xy",
        ],
        "Besaran ekonomi seperti pendapatan dan biaya dibaca sebagai fungsi beberapa peubah. Diferensial total menaksir "
        "perubahannya ketika beberapa peubah bergerak bersama.",
        "Pertama susun fungsi ekonominya, lalu hitung turunan parsialnya, kemudian jumlahkan sumbangan perubahannya, "
        "misalnya pendapatan 30x + 45y + xy memberi (30 + y) dx + (45 + x) dy.",
        "Contoh: pendapatan P(x, y) = 30x + 45y + xy di (10, 20) dengan dx = 1 dan dy = 1 berubah dengan taksiran 105. "
        "Latihan: taksir perubahan biaya C(x, y) = 4x + 6y + 0,5xy di (20, 10) dengan dx = 2 dan dy = 1.",
        "Pembahasan tidak membahas elastisitas permintaan; besaran itu hanya disebut sebagai perbandingan laju.",
        "Subbab ini memakai Subbab A dan model verbal Bab 3.",
        "Menjumlahkan sumbangan perubahan pada titik yang salah, sehingga koefisiennya keliru.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 aplikasi ekonomi.",
    ),
    s(
        "Membaca koefisien diferensial sebagai laju nyata",
        "Pembaca mampu membaca koefisien diferensial total sebagai laju nyata, lalu menjelaskan artinya bagi model.",
        [
            "Koefisien tiap peubah sebagai laju parsial",
            "Tafsir koefisien pada titik tertentu",
            "Contoh biaya marginal dua bahan",
        ],
        "Koefisien tiap peubah pada diferensial total adalah turunan parsial di titik itu. Nilainya dibaca sebagai laju "
        "nyata perubahan model terhadap peubah tersebut.",
        "Pertama hitung turunan parsialnya, lalu substitusikan titiknya, kemudian tafsirkan nilainya, misalnya biaya "
        "marginal 4 berarti biaya naik 4 satuan per satuan bahan.",
        "Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), koefisien x adalah 9 dan koefisien y adalah 16. Latihan: "
        "tafsirkan kedua koefisien itu dalam kalimat biaya.",
        "Pembahasan tidak membahas koefisien yang berubah tanda di sekitar titik lain; tafsir dibatasi pada satu titik.",
        "Subbab ini memakai Subbab B dan tafsir laju Bab 2.",
        "Menafsirkan koefisien hasil diferensial sebagai nilai fungsi, padahal koefisien itu laju.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 tafsir koefisien diferensial.",
    ),
    s(
        "Memeriksa taksiran dengan hitungan langsung",
        "Pembaca mampu memeriksa taksiran diferensial dengan hitungan langsung, lalu menyimpulkan apakah taksirannya "
        "memadai.",
        [
            "Perbandingan taksiran dan nilai sebenarnya",
            "Penyimpangan relatif sebagai pemeriksa",
            "Contoh volume silinder dengan perubahan kecil",
        ],
        "Taksiran diferensial diperiksa dengan menghitung perubahan sebenarnya. Penyimpangan relatif yang kecil "
        "menunjukkan taksiran memadai untuk perubahan kecil.",
        "Pertama hitung perubahan sebenarnya, lalu bandingkan dengan taksiran, kemudian hitung penyimpangan relatifnya, "
        "misalnya taksiran 2,8π dan perubahan sebenarnya 2,93π memberi penyimpangan sekitar 5 persen.",
        "Contoh: volume silinder dengan r = 2, h = 5, dr = 0,1, dan dh = 0,2 berubah sebenarnya sekitar 2,93π, sedangkan "
        "taksirannya 2,8π. Latihan: periksa taksiran perubahan luas persegi panjang 4 × 5 dengan perubahan 0,1.",
        "Pembahasan tidak membahas koreksi orde kedua; koreksi itu hanya disebut sebagai sumber penyimpangan.",
        "Subbab ini memakai Subbab A dan pemeriksaan hasil Bab 17 Buku 15.",
        "Menganggap taksiran selalu tepat untuk perubahan besar, sehingga penyimpangannya tidak diperiksa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pemeriksaan taksiran.",
    ),
    s(
        "Kasus batas: model dengan peubah yang saling bergantung",
        "Pembaca mampu mengenali model dengan peubah saling bergantung, lalu memilih alat yang tepat untuk menaksir "
        "perubahannya.",
        [
            "Ketergantungan peubah sebagai batasan",
            "Pemakaian aturan rantai sebagai ganti diferensial total",
            "Contoh volume dengan tinggi bergantung jari-jari",
        ],
        "Bila peubah model saling bergantung, diferensial total yang menganggapnya bebas memberi taksiran terlalu besar. "
        "Aturan rantai dipakai untuk memperhitungkan ketergantungan itu.",
        "Pertama periksa apakah ada hubungan antarbeubah, lalu pilih aturan rantai bila ada, kemudian bandingkan "
        "hasilnya, misalnya h = 2r membuat volume hanya bergantung pada r.",
        "Contoh: volume silinder dengan h = 2r menjadi 2πr³, sehingga perubahannya ditaksir 6πr² dr dan bukan dengan dua "
        "suku terpisah. Latihan: taksir perubahan volume silinder dengan h = 3r pada r = 2 dan dr = 0,1.",
        "Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai Subbab A dan aturan rantai Bab 9.",
        "Memakai diferensial total pada peubah yang sebenarnya terikat, sehingga taksirannya berlebih.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 model dengan peubah terikat.",
    ),
)
