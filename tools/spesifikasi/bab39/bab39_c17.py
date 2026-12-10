# -*- coding: utf-8 -*-
"""bab39_c17.py — Bab 17 Buku 39: Latihan Pembuktian: Kelengkapan dan Supremum."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan supremum dan infimum."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §1.3 dan §1.4."
S3 = "MIT OpenCourseWare 18.100A, *Problem Sets*, latihan kelengkapan dan kerapatan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan batas himpunan."

BAB = bab(
    "Latihan Pembuktian: Kelengkapan dan Supremum",
    "Bab ini melatih pembuktian berbasis supremum, infimum, dan sifat kelengkapan dengan pola bukti yang baku dan pemeriksaan yang "
    "ketat.",
    "Pembahasan dibatasi pada himpunan bagian bilangan real yang terbatas. Himpunan tak terbatas hanya dipakai sebagai pembanding.",
    s(
        "Pola bukti supremum",
        "Pembaca mampu menjalani pola bukti supremum secara baku.",
        ["Dua langkah", "Batas atas", "Sifat epsilon"],
        "Pola bukti supremum selalu terdiri atas dua langkah: menunjukkan bilangan itu batas atas, lalu menunjukkan tidak ada batas "
        "atas yang lebih kecil dengan memakai sifat epsilon.",
        "Tunjukkan batas atasnya, ambil epsilon sebarang, pilih anggota himpunan yang melewati bilangan dikurangi epsilon, lalu "
        "simpulkan.",
        "Contoh: membuktikan satu sebagai supremum himpunan satu dikurangi satu per n menuntut pemilihan n yang cukup besar. "
        "Latihan: buktikan supremum himpunan satu per n adalah satu.",
        "Pembahasan tidak membahas supremum himpunan yang tidak ada; himpunan terbatas dipakai.",
        "Subbab ini melanjutkan Bab 1 dan Bab 4 serta menjadi pola pertama.",
        "Melewati langkah pertama sehingga hanya terbukti tidak ada batas atas yang lebih besar.",
        S1,
    ),
    s(
        "Bukti infimum dengan pencerminan",
        "Pembaca mampu membuktikan klaim infimum dengan memindahkannya ke supremum.",
        ["Pencerminan tanda", "Supremum hasil", "Kembali ke infimum"],
        "Klaim tentang infimum dipindahkan menjadi klaim tentang supremum himpunan yang dicerminkan tandanya. Pola itu menghindari "
        "penulisan ulang bukti yang serupa.",
        "Cerminkan himpunannya, buktikan supremumnya dengan pola baku, lalu kembalikan tandanya.",
        "Contoh: infimum himpunan satu per n adalah nol, dibuktikan lewat supremum himpunan negatifnya. Latihan: buktikan infimum "
        "himpunan satu ditambah satu per n adalah satu.",
        "Pembahasan tidak membahas bukti langsung infimum; pencerminan dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi pola kedua.",
        "Lupa membalik arah ketaksamaan saat mencerminkan sehingga klaimnya berubah.",
        S4,
    ),
    s(
        "Latihan kerapatan rasional",
        "Pembaca mampu membuktikan klaim kerapatan rasional pada kasus konkret.",
        ["Dua bilangan", "Penyebut besar", "Pembilang terkecil"],
        "Klaim kerapatan pada kasus konkret dibuktikan dengan memilih penyebut yang cukup besar, lalu memilih pembilang terkecil "
        "yang menempatkan pecahannya di antara kedua bilangan itu.",
        "Tetapkan kedua bilangannya, pilih penyebut dengan Archimedes, tentukan pembilangnya, lalu periksa ketaksamaannya.",
        "Contoh: di antara akar dua dan akar dua ditambah seperseribu terdapat pecahan dengan penyebut seribu. Latihan: cari "
        "rasional di antara sepertiga dan 0,334.",
        "Pembahasan tidak membahas hampiran terbaik; keberadaan satu rasional yang dibuktikan.",
        "Subbab ini melanjutkan Subbab A dan kerapatan Bab 2.",
        "Memilih pembilang tanpa memeriksa kedua sisi ketaksamaannya.",
        S3,
    ),
    s(
        "Latihan sifat Archimedes",
        "Pembaca mampu memakai sifat Archimedes dalam bukti konkret.",
        ["Bilangan real", "Bilangan asli lebih besar", "Pemilihan indeks"],
        "Sifat Archimedes dipakai untuk memilih bilangan asli yang melebihi suatu bilangan real. Pemilihan itu menjadi langkah awal "
        "pada banyak bukti limit dan kerapatan.",
        "Tetapkan bilangan realnya, pilih bilangan asli yang melebihinya, lalu pakai pilihan itu pada langkah berikutnya.",
        "Contoh: untuk membuktikan satu per n kurang dari seperseribu cukup dipilih n lebih besar daripada seribu. Latihan: pilih n "
        "yang membuat satu per n kurang dari satu per sejuta.",
        "Pembahasan tidak membahas bilangan asli terkecil yang memenuhi; keberadaannya yang dipakai.",
        "Subbab ini melanjutkan Subbab C dan sifat Archimedes Bab 2.",
        "Memilih bilangan asli tanpa dasar sehingga keberadaannya tidak terjamin.",
        S2,
    ),
    s(
        "Pemeriksaan bukti latihan",
        "Pembaca mampu memeriksa bukti latihan secara sistematis.",
        ["Kedua langkah", "Kuantor", "Epsilon konsisten"],
        "Pemeriksaan bukti supremum mencakup kelengkapan dua langkahnya, ketepatan urutan kuantornya, dan konsistensi pemakaian "
        "epsilon. Ketiga hal itu menangkap kekeliruan yang paling sering muncul.",
        "Periksa kedua langkahnya, periksa urutan kuantornya, lalu periksa konsistensi epsilonnya.",
        "Contoh: bukti yang hanya menunjukkan batas atas belum membuktikan supremum. Latihan: periksa bukti Latihan Subbab A dengan "
        "daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 17 dan menyambung ke latihan limit Bab 18.",
        "Menerima bukti yang hanya memuat satu dari dua langkah yang diperlukan.",
        S1,
    ),
)
