# -*- coding: utf-8 -*-
"""bab39_c06.py — Bab 6 Buku 39: Aturan yang Mengerut dan Ketunggalan Titik Tetap."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.5 aturan mengerut dan titik tetap."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §6.6 teorema titik tetap."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Contraction Mapping*, aturan mengerut dan ketunggalan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan iterasi dan titik tetap."

BAB = bab(
    "Aturan yang Mengerut dan Ketunggalan Titik Tetap",
    "Bab ini membuktikan keberadaan dan ketunggalan titik tetap sebuah aturan yang mengerut dengan memakai sifat kelengkapan dan "
    "sifat Archimedes, bukan membangunnya ulang.",
    "Pembahasan dibatasi pada aturan mengerut pada selang tertutup dengan konstanta mengerut kurang dari satu. Aturan yang tidak "
    "mengerut tidak dijamin memiliki titik tetap.",
    s(
        "Arti aturan yang mengerut",
        "Pembaca mampu menjelaskan arti aturan yang mengerut.",
        ["Konstanta mengerut", "Jarak mengecil", "Syarat kurang dari satu"],
        "Aturan disebut mengerut bila jarak dua hasilnya selalu tidak lebih besar daripada konstanta mengerut dikali jarak dua "
        "masukannya, dengan konstanta itu kurang dari satu. Akibatnya jarak hasil berulang mengecil menuju nol.",
        "Hitung nisbah jarak hasil terhadap jarak masukan, periksa apakah nisbahnya terbatas oleh konstanta kurang dari satu, lalu "
        "simpulkan.",
        "Contoh: aturan satu ditambah satu per satu ditambah x memiliki konstanta mengerut sekitar 0,1716 pada lingkungan titik "
        "tetapnya. Latihan: periksa aturan setengah x ditambah satu.",
        "Pembahasan tidak membahas aturan yang mengerut hanya secara lokal; selang tertutup dipakai.",
        "Subbab ini melanjutkan kekontinuan Bab 5 dan menjadi definisi pokok.",
        "Menganggap aturan yang memperkecil jarak sedikit selalu mengerut, padahal konstantanya harus kurang dari satu.",
        S3,
    ),
    s(
        "Barisan iterasi dan sifat Cauchy",
        "Pembaca mampu menunjukkan bahwa barisan iterasi aturan mengerut bersifat Cauchy.",
        ["Iterasi berulang", "Taksiran jarak", "Deret geometri"],
        "Barisan iterasi aturan mengerut memiliki jarak antar suku yang mengecil mengikuti deret geometri. Karena itu barisannya "
        "bersifat Cauchy dan karenanya konvergen pada bilangan real.",
        "Taksir jarak antar suku berurutan, jumlahkan dengan deret geometri, lalu simpulkan sifat Cauchy-nya.",
        "Contoh: iterasi mulai dari satu memberi barisan 1; 1,5; 1,4; 1,4167; 1,4138 yang menuju akar dua. Latihan: hitung dua "
        "suku berikutnya.",
        "Pembahasan tidak membahas kelengkapan bilangan real secara rinci; sifat itu diterima dari Bab 1.",
        "Subbab ini melanjutkan Subbab A dan kelengkapan Bab 1.",
        "Menyimpulkan konvergensi dari mengecilnya jarak antar suku saja, padahal sifat Cauchy yang diperlukan.",
        S1,
    ),
    s(
        "Keberadaan titik tetap",
        "Pembaca mampu membuktikan keberadaan titik tetap aturan mengerut.",
        ["Limit barisan", "Kekontinuan aturan", "Titik tetap"],
        "Limit barisan iterasi merupakan titik tetap aturan itu. Pembuktiannya memakai kekontinuan aturan sehingga limit dapat "
        "dipindahkan ke dalam aturan.",
        "Ambil limit barisan iterasinya, gunakan kekontinuan aturannya, lalu tunjukkan bahwa limit itu memenuhi persamaan titik "
        "tetap.",
        "Contoh: limit barisan iterasi aturan yang disebut pada Subbab B adalah akar dua yang memenuhi persamaan titik tetapnya. "
        "Latihan: tentukan titik tetap aturan setengah x ditambah satu.",
        "Pembahasan tidak membahas aturan yang tidak kontinu; aturan kontinu dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil pertama.",
        "Memindahkan limit ke dalam aturan tanpa memeriksa kekontinuannya.",
        S4,
    ),
    s(
        "Ketunggalan titik tetap",
        "Pembaca mampu membuktikan ketunggalan titik tetap aturan mengerut.",
        ["Andaikan dua titik tetap", "Jarak tetap", "Pertentangan"],
        "Ketunggalan dibuktikan dengan mengandaikan adanya dua titik tetap, lalu memakai sifat mengerut untuk menunjukkan bahwa "
        "jaraknya harus lebih kecil daripada dirinya sendiri, suatu pertentangan.",
        "Andaikan dua titik tetap berbeda, terapkan sifat mengerutnya, lalu tunjukkan pertentangannya.",
        "Contoh: dua titik tetap berbeda akan memberi jarak yang lebih kecil daripada dirinya sendiri sehingga keduanya harus sama. "
        "Latihan: susun bukti serupa untuk aturan yang konstanta mengerutnya setengah.",
        "Pembahasan tidak membahas aturan dengan beberapa titik tetap; aturan mengerut dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi hasil kedua.",
        "Menyimpulkan ketunggalan dari konvergensi satu barisan iterasi tanpa memeriksa kemungkinan titik tetap lain.",
        S2,
    ),
    s(
        "Taksiran galat dan pemakaian praktis",
        "Pembaca mampu menaksir galat iterasi dan memakainya untuk menghentikan perhitungan.",
        ["Taksiran jarak", "Kriteria berhenti", "Jumlah langkah"],
        "Galat setelah sejumlah langkah dapat ditaksir dari jarak dua suku berurutan dibagi satu dikurangi konstanta mengerutnya. "
        "Taksiran itu dipakai untuk menghentikan iterasi ketika ketelitian yang dikehendaki tercapai.",
        "Hitung jarak dua suku terakhir, bagi dengan satu dikurangi konstanta mengerutnya, lalu bandingkan dengan toleransi.",
        "Contoh: iterasi akar dua mencapai galat di bawah satu per sejuta setelah sekitar dua puluh langkah dengan konstanta "
        "mengerut 0,1716. Latihan: taksir jumlah langkah untuk galat satu per seribu.",
        "Pembahasan tidak membahas percepatan konvergensi; taksiran galat baku dipakai.",
        "Subbab ini menutup Bab 6 dan menyambung ke akar polinomial Bab 7.",
        "Menghentikan iterasi berdasarkan perubahan hasil tanpa menaksir galatnya.",
        S3,
    ),
)
