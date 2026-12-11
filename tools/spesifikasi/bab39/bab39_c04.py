# -*- coding: utf-8 -*-
"""bab39_c04.py — Bab 4 Buku 39: Supremum, Infimum, dan Jaminan Selang Bersarang."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.3 supremum dan infimum."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §1.3 supremum dan selang bersarang."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Supremum and Infimum*, bukti keberadaan supremum."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan batas himpunan."

BAB = bab(
    "Supremum, Infimum, dan Jaminan Selang Bersarang",
    "Bab ini menjelaskan batas atas terkecil sebagai sebuah bilangan beserta jaminan keberadaan titik persekutuan pada keluarga "
    "selang bersarang.",
    "Pembahasan dibatasi pada himpunan terbatas dan keluarga selang tertutup bersarang. Keluarga selang terbuka yang gagal "
    "bersarang hanya disebut sebagai perbandingan.",
    s(
        "Batas atas, batas atas terkecil",
        "Pembaca mampu membedakan batas atas dari batas atas terkecil.",
        ["Batas atas mana pun", "Yang terkecil", "Ketunggalan"],
        "Batas atas adalah bilangan yang tidak lebih kecil daripada semua anggota himpunan, sedangkan batas atas terkecil adalah "
        "yang paling kecil di antara batas atas itu. Nilainya tunggal bila ada.",
        "Tunjukkan satu batas atas, bandingkan dengan batas atas lain, lalu tetapkan yang terkecil beserta ketunggalannya.",
        "Contoh: himpunan bilangan berbentuk satu dikurangi satu per n memiliki batas atas satu, dan satu itu juga batas atas "
        "terkecilnya. Latihan: tentukan supremum himpunan bilangan berbentuk satu per n.",
        "Pembahasan tidak membahas himpunan tak terbatas atas; himpunan terbatas dipakai.",
        "Subbab ini melanjutkan kelengkapan Bab 1 dan menjadi definisi pokok.",
        "Menganggap batas atas terbesar, padahal yang dipakai batas atas terkecil.",
        S1,
    ),
    s(
        "Sifat epsilon untuk supremum",
        "Pembaca mampu memakai sifat epsilon untuk membuktikan bahwa suatu bilangan adalah supremum.",
        ["Kurang dari epsilon", "Ada anggota himpunan", "Bukti dua arah"],
        "Suatu bilangan adalah supremum bila ia batas atas dan untuk setiap epsilon positif ada anggota himpunan yang lebih besar "
        "daripada bilangan itu dikurangi epsilon. Sifat itu dipakai sebagai alat bukti baku.",
        "Tunjukkan batas atasnya, lalu untuk setiap epsilon tunjukkan adanya anggota yang melewati bilangan itu dikurangi epsilon.",
        "Contoh: membuktikan satu sebagai supremum himpunan satu dikurangi satu per n menuntut pemilihan n yang cukup besar. "
        "Latihan: buktikan supremum himpunan satu per n adalah satu.",
        "Pembahasan tidak membahas bukti dengan barisan; sifat epsilon dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat bukti utama.",
        "Menunjukkan adanya anggota yang lebih besar tanpa menyebut epsilon sehingga sifatnya tidak terbukti.",
        S4,
    ),
    s(
        "Infimum dan hubungannya dengan supremum",
        "Pembaca mampu menentukan infimum dan menghubungkannya dengan supremum.",
        ["Batas bawah terbesar", "Pencerminan tanda", "Ketunggalan"],
        "Infimum adalah batas bawah terbesar, dan nilainya dapat diperoleh dari supremum himpunan yang dicerminkan tandanya. "
        "Karena itu bukti tentang infimum biasanya dipindahkan menjadi bukti tentang supremum.",
        "Cerminkan himpunannya, cari supremumnya, lalu kembalikan tandanya untuk memperoleh infimum.",
        "Contoh: infimum himpunan satu per n adalah nol, diperoleh dari supremum himpunan negatifnya. Latihan: tentukan infimum "
        "himpunan bilangan berbentuk satu ditambah satu per n.",
        "Pembahasan tidak membahas infimum himpunan tak terbatas bawah; himpunan terbatas dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi pasangan supremum.",
        "Menyimpulkan infimum sama dengan minimum sehingga keberadaannya diandaikan tercapai.",
        S2,
    ),
    s(
        "Selang bersarang tertutup",
        "Pembaca mampu membuktikan jaminan titik persekutuan selang bersarang tertutup.",
        ["Selang tertutup", "Panjang mengecil", "Titik persekutuan"],
        "Keluarga selang tertutup yang bersarang memiliki paling sedikit satu titik persekutuan. Jaminan itu diperoleh dengan "
        "mengambil supremum titik ujung kirinya dan menunjukkan bahwa titik itu berada di semua selang.",
        "Ambil titik ujung kirinya, tunjukkan himpunannya terbatas atas, ambil supremumnya, lalu periksa keanggotaannya di setiap "
        "selang.",
        "Contoh: selang tertutup dari nol sampai satu per n bersarang dan berpotongan di nol. Latihan: periksa apakah selang "
        "terbuka dengan bentuk sama tetap berpotongan.",
        "Pembahasan tidak membahas keluarga selang tak berhingga yang tidak mengecil panjangnya; panjang mengecil dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab.",
        "Mengganti selang tertutup dengan selang terbuka sehingga titik persekutuannya hilang.",
        S3,
    ),
    s(
        "Perbandingan dengan selang terbuka",
        "Pembaca mampu menjelaskan mengapa selang terbuka dapat gagal berpotongan.",
        ["Titik ujung tidak termasuk", "Titik persekutuan hilang", "Pelajaran"],
        "Pada keluarga selang terbuka yang panjangnya mengecil menuju nol, titik persekutuannya dapat hilang karena titik ujungnya "
        "tidak termasuk. Perbandingan itu menunjukkan bahwa syarat tertutup tidak dapat diabaikan.",
        "Ambil contoh selang terbuka bersarang, periksa titik persekutuannya, lalu bandingkan dengan kasus tertutup.",
        "Contoh: selang terbuka dari nol sampai satu per n tidak memiliki titik persekutuan karena nol tidak termasuk. Latihan: "
        "berikan contoh lain dengan titik persekutuan tunggal.",
        "Pembahasan tidak membahas keluarga selang yang tidak mengecil panjangnya; contoh mengecil dipakai.",
        "Subbab ini menutup Bab 4 dan menyambung ke teorema kekontinuan Bab 5.",
        "Menyimpulkan keberadaan titik persekutuan hanya dari sifat bersarang tanpa memeriksa ketertutupannya.",
        S1,
    ),
)
