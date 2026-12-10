# -*- coding: utf-8 -*-
"""bab12_c16.py — Bab 16 Buku 12: Integral Tak Wajar dalam Model Peluruhan dan Sebaran."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integral Tak Wajar dalam Model Peluruhan dan Sebaran",
    "Bab ini memakai integral tak wajar pada dua model yang paling sering muncul: peluruhan yang berlangsung lama dan "
    "sebaran yang menyebar pada seluruh garis bilangan.",
    s(
        "Model peluruhan eksponen dan totalnya",
        "Pembaca mampu menyusun integral total dari model peluruhan eksponen, lalu menghitung totalnya.",
        [
            "Bentuk laju A e^{−kt}",
            "Total sebagai integral dari nol sampai tak berhingga",
            "Contoh total peluruhan dengan A = 12 dan k = 0,5",
        ],
        "Model peluruhan eksponen memiliki laju yang meluruh sebanding e^{−kt}. Total sepanjang waktu adalah integral laju "
        "itu dari nol sampai tak berhingga, yang bernilai A/k.",
        "Pertama tetapkan A dan k, lalu susun integralnya, kemudian hitung totalnya, misalnya A e^{−kt}.",
        "Contoh: laju 12e^{−0,5t} menghasilkan total 24 satuan. Latihan: hitung total laju 20e^{−0,4t}.",
        "Pembahasan tidak membahas penaksiran parameter dari data; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Bab 12 Subbab B dan Buku 09 Bab 9.",
        "Mengintegralkan laju pada selang berhingga lalu menyebutnya total sepanjang waktu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 model peluruhan.",
    ),
    s(
        "Waktu paruh dan kaitan dengan parameter",
        "Pembaca mampu menghubungkan waktu paruh dengan parameter peluruhan, lalu memakai hubungan itu pada integral "
        "totalnya.",
        [
            "Hubungan waktu paruh dengan k",
            "Total sebagai fungsi waktu paruh",
            "Contoh waktu paruh 4 satuan waktu",
        ],
        "Waktu paruh mengukur lama waktu sampai laju menjadi setengah. Hubungannya dengan parameter peluruhan memungkinkan "
        "total dinyatakan melalui waktu paruh, bukan parameter mentah.",
        "Pertama hitung k dari waktu paruh, lalu susun integral totalnya, kemudian hitung nilainya, misalnya waktu paruh "
        "4 satuan.",
        "Contoh: waktu paruh 4 memberi k sekitar 0,1733 sehingga total laju 12e^{−kt} sekitar 69,25 satuan. Latihan: "
        "hitung k untuk waktu paruh 10.",
        "Pembahasan tidak membahas peluruhan berlapis; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Buku 09 Bab 9.",
        "Menukar waktu paruh dengan parameter peluruhan, sehingga totalnya menjadi keliru.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 waktu paruh.",
    ),
    s(
        "Sebaran pada seluruh garis bilangan",
        "Pembaca mampu menilai integral sebaran pada seluruh garis, lalu memastikan luas totalnya sama dengan satu.",
        [
            "Bentuk sebaran yang meluruh ke dua arah",
            "Syarat luas total sama dengan satu",
            "Contoh sebaran dengan puncak di nol",
        ],
        "Sebaran dinyatakan oleh fungsi kepadatan yang luas totalnya sama dengan satu. Integral pada seluruh garis "
        "bilangan menuntut pemecahan di satu titik dan penilaian dua limit.",
        "Pertama periksa bentuk sebarannya, lalu pecah integralnya, kemudian nilai kedua bagiannya, misalnya sebaran "
        "dengan puncak di nol.",
        "Contoh: kepadatan ½e^{−|x|} memiliki luas total satu pada seluruh garis. Latihan: periksa luas total "
        "kepadatan e^{−|x|}.",
        "Pembahasan tidak membahas sebaran yang tidak simetris; bentuk itu ditangani dengan pemecahan yang sama.",
        "Subbab ini memakai Subbab A dan Bab 8 Subbab B.",
        "Menilai integral pada seluruh garis dengan satu limit, sehingga salah satu ujungnya tidak diperiksa.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 sebaran pada seluruh garis.",
    ),
    s(
        "Nilai harapan sebagai integral tak wajar",
        "Pembaca mampu menghitung nilai harapan sebaran sederhana, lalu menafsirkan hasilnya.",
        [
            "Bentuk integral x kali kepadatan",
            "Penilaian melalui parsial",
            "Contoh nilai harapan sebaran eksponen",
        ],
        "Nilai harapan dihitung sebagai integral x kali kepadatan pada seluruh daerah sebarannya. Untuk sebaran eksponen, "
        "integral itu diselesaikan dengan integrasi parsial.",
        "Pertama susun integrannya, lalu selesaikan dengan parsial, kemudian tafsirkan hasilnya, misalnya sebaran "
        "eksponen dengan parameter satu.",
        "Contoh: nilai harapan sebaran eksponen dengan parameter satu adalah 1. Latihan: hitung nilai harapan sebaran "
        "dengan parameter dua.",
        "Pembahasan tidak membahas ragam dan momen lain; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab C dan Buku 11 Bab 3.",
        "Menghitung nilai harapan tanpa memeriksa kekonvergenan integralnya lebih dahulu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 nilai harapan.",
    ),
    s(
        "Kasus batas: model yang totalnya tak berhingga",
        "Pembaca mampu mengenali model yang totalnya tak berhingga, lalu menyatakan akibatnya pada tafsiran.",
        [
            "Contoh laju 1/(1 + t)",
            "Total yang menuju tak berhingga",
            "Akibat tafsiran pada model",
        ],
        "Sebagian model memiliki laju yang meluruh terlalu lambat sehingga totalnya tak berhingga. Pada keadaan itu, "
        "modelnya tidak dapat dipakai untuk menyatakan jumlah total yang berhingga.",
        "Pertama periksa peluruhan lajunya, lalu hitung totalnya, kemudian simpulkan, misalnya 1/(1 + t).",
        "Contoh: laju 1/(1 + t) menghasilkan total tak berhingga sehingga tidak dapat dipakai sebagai jumlah total. "
        "Latihan: periksa total laju 1/(1 + t)².",
        "Pembahasan tidak membahas pemotongan model pada waktu tertentu; bentuk itu menjadi pilihan pemodel sendiri.",
        "Subbab ini menutup Bab 16 dan menjadi peringatan bagi Bab 18.",
        "Melaporkan total berhingga dari model yang sebenarnya menghasilkan total tak berhingga.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 total tak berhingga.",
    ),
)
