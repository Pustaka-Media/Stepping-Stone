# -*- coding: utf-8 -*-
"""bab39_c02.py — Bab 2 Buku 39: Kerapatan Bilangan Rasional dan Aksioma Archimedes."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.4 kerapatan rasional."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §1.4 sifat Archimedes dan kerapatan."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Density of the Rationals*, pembuktian kerapatan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan aproksimasi rasional."

BAB = bab(
    "Kerapatan Bilangan Rasional dan Aksioma Archimedes",
    "Bab ini membuktikan kerapatan bilangan rasional pada bilangan real dan menurunkan sifat Archimedes beserta akibatnya, lalu "
    "memakai keduanya sebagai bahan bukti sepanjang buku.",
    "Pembahasan dibatasi pada bukti kedua hasil itu beserta pemakaiannya. Sifat kelengkapan dipakai sebagai dasar dan tidak "
    "dibangun ulang.",
    s(
        "Sifat Archimedes dan artinya",
        "Pembaca mampu menyatakan sifat Archimedes dan menjelaskan artinya.",
        ["Bilangan asli melebihi bilangan real", "Tanpa tak hingga aktual", "Akibat pada hampiran"],
        "Sifat Archimedes menyatakan bahwa untuk setiap bilangan real ada bilangan asli yang lebih besar. Sifat itu menjamin tidak "
        "ada bilangan real yang lebih besar daripada semua bilangan asli.",
        "Ambil satu bilangan real, tunjukkan adanya bilangan asli yang melebihinya, lalu jelaskan akibatnya.",
        "Contoh: untuk bilangan real 1000 ada bilangan asli 1001 yang lebih besar. Latihan: tunjukkan bilangan asli yang melebihi "
        "sejuta.",
        "Pembahasan tidak membahas bilangan hiperreal; sistem bilangan real yang dipakai.",
        "Subbab ini melanjutkan kelengkapan Bab 1 dan menjadi sifat pertama bab ini.",
        "Menyimpulkan adanya bilangan real terbesar, padahal sifat Archimedes melarangnya.",
        S2,
    ),
    s(
        "Menurunkan sifat Archimedes dari kelengkapan",
        "Pembaca mampu menurunkan sifat Archimedes dari aksioma kelengkapan.",
        ["Bukti tak langsung", "Supremum", "Pertentangan"],
        "Penurunan dilakukan dengan mengandaikan adanya bilangan real yang melebihi semua bilangan asli, lalu memakai supremum "
        "himpunan bilangan asli untuk memperoleh pertentangan.",
        "Andaikan kebalikannya, ambil supremumnya, turunkan pertentangan, lalu simpulkan sifat Archimedes.",
        "Contoh: andaikan bilangan real x melebihi semua bilangan asli, maka x dikurangi satu masih batas atas yang lebih kecil. "
        "Latihan: susun pertentangan serupa untuk himpunan bilangan asli itu sendiri.",
        "Pembahasan tidak membahas bukti langsung tanpa supremum; bukti tak langsung dipakai.",
        "Subbab ini melanjutkan Subbab A dan kelengkapan Bab 1.",
        "Mengandaikan supremum himpunan bilangan asli tercapai sebagai maksimum sehingga pertentangannya tidak muncul.",
        S1,
    ),
    s(
        "Membuktikan kerapatan bilangan rasional",
        "Pembaca mampu membuktikan bahwa bilangan rasional kerap di antara dua bilangan real.",
        ["Dua bilangan real", "Rasional di antaranya", "Pemakaian Archimedes"],
        "Pembuktian kerapatan memakai sifat Archimedes untuk memilih penyebut yang cukup besar, lalu memilih pembilang terkecil "
        "yang menempatkan pecahannya di antara kedua bilangan real itu.",
        "Ambil dua bilangan real berjarak positif, pilih penyebut dengan Archimedes, tentukan pembilangnya, lalu periksa "
        "ketaksamaannya.",
        "Contoh: di antara 1,4142 dan 1,4143 terdapat pecahan dengan penyebut besar seperti 14142/10000. Latihan: cari satu "
        "rasional di antara 2 dan 2,001.",
        "Pembahasan tidak membahas kerapatan bilangan irasional; kerapatan rasional yang dibuktikan.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab.",
        "Memilih penyebut tanpa memakai Archimedes sehingga keberadaannya tidak terjamin.",
        S3,
    ),
    s(
        "Akibat kerapatan bagi hampiran",
        "Pembaca mampu menjelaskan akibat kerapatan bagi hampiran dengan bilangan rasional.",
        ["Hampiran sebarang", "Galat sekecil apa pun", "Pemakaian pada hitungan"],
        "Kerapatan menjamin bahwa setiap bilangan real dapat dihampiri bilangan rasional dengan galat sekecil apa pun. Jaminan itu "
        "menjadi dasar penulisan desimal dan perhitungan numerik.",
        "Ambil satu bilangan real dan satu toleransi, gunakan kerapatan untuk memilih rasionalnya, lalu periksa galatnya.",
        "Contoh: akar dua dapat dihampiri 1,4142 dengan galat kurang dari 0,00002. Latihan: hampiri akar tiga dengan galat kurang "
        "dari 0,001.",
        "Pembahasan tidak membahas barisan hampiran terbaik; jaminan keberadaannya yang dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi penerapan.",
        "Menganggap hampiran rasional harus berbentuk desimal berhingga, padahal pecahan lain juga sah.",
        S4,
    ),
    s(
        "Pemakaian pada bukti berikutnya",
        "Pembaca mampu menyebutkan tempat kerapatan dan Archimedes dipakai pada bab berikutnya.",
        ["Pemilihan epsilon", "Selang bersarang", "Kekontinuan seragam"],
        "Kerapatan dipakai untuk memilih titik rasional di dalam selang, sedangkan Archimedes dipakai untuk memilih indeks yang "
        "cukup besar. Keduanya muncul berulang pada bukti limit dan kekontinuan.",
        "Tandai hasil yang tersedia, hubungkan dengan bab pemakainya, lalu catat bentuk pemakaiannya.",
        "Contoh: Archimedes dipakai memilih indeks sehingga suku barisan masuk ke dalam selang epsilon. Latihan: sebutkan bentuk "
        "pemakaian kerapatan pada bukti kekontinuan.",
        "Pembahasan tidak membahas seluruh pemakaian; dua contoh utama dicatat.",
        "Subbab ini menutup Bab 2 dan menyambung ke logika epsilon-delta Bab 3.",
        "Merujuk kerapatan tanpa menyebut bahwa hasilnya sudah dibuktikan pada bab ini.",
        S1,
    ),
)
