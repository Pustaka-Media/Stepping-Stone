# -*- coding: utf-8 -*-
"""bab30_c05.py — Bab 5 Buku 30: Syarat Keharusan: Batas Suku ke-n Menuju Nol."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 uji divergensi."
S2 = "Paul's Online Math Notes, *Calculus II — Convergence Divergence*, divergence test dan contohnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 syarat perlu konvergensi deret."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret dengan suku menuju nol tetapi divergen."

BAB = bab(
    "Syarat Keharusan: Batas Suku ke-n Menuju Nol",
    "Bab ini menyatakan bahwa suku umum deret konvergen harus menuju nol, lalu memakai pernyataan itu sebagai uji "
    "untuk menolak konvergensi.",
    "Uji ini hanya dapat menolak, tidak dapat membuktikan konvergensi. Kesalahpahaman mengenai arah pemakaiannya "
    "menjadi fokus Subbab C dan D.",
    s(
        "Pernyataan uji divergensi",
        "Pembaca mampu menyatakan uji divergensi dan menempatkannya sebagai syarat perlu.",
        ["Syarat perlu", "Pernyataan kontraposisi", "Batas pemakaian"],
        "Bila deret ∑ a_k konvergen maka a_k menuju 0. Kontraposisinya dipakai sebagai uji: bila a_k tidak menuju 0, "
        "deretnya divergen. Arah sebaliknya tidak berlaku.",
        "Hitung limit suku umum, periksa apakah nol, bila tidak nol simpulkan divergen, bila nol lanjutkan dengan uji lain.",
        "Contoh: ∑ k/(k+1) divergen karena sukunya menuju 1, bukan 0. Latihan: selidiki ∑ (2k + 3)/(k + 5).",
        "Pembahasan tidak menjadikan uji ini alat pembuktian konvergensi; perannya hanya menolak.",
        "Subbab ini melanjutkan definisi Bab 3 dan menjadi uji pertama pada peta keputusan Bab 12.",
        "Menyimpulkan deret konvergen hanya karena suku umumnya menuju nol.",
        S2,
    ),
    s(
        "Penerapan pada deret dengan suku tak menuju nol",
        "Pembaca mampu memilih deret yang paling cepat ditolak dengan uji divergensi.",
        ["Deret rasional berderajat sama", "Deret dengan suku konstan", "Deret berayun"],
        "Deret yang sukunya menuju bilangan bukan nol pasti divergen. Pemeriksaan limit suku umum biasanya menjadi "
        "langkah pertama yang paling murah sebelum uji lain dipertimbangkan.",
        "Hitung limit suku umum, bandingkan dengan nol, bila bukan nol hentikan pemeriksaan, bila nol lanjutkan.",
        "Contoh: ∑ (−1)^k k/(k+2) divergen karena |a_k| menuju 1. Latihan: tolak ∑ (3k² + 1)/(k² + 4).",
        "Pembahasan tidak membahas deret yang sukunya menuju nol tetapi sangat lambat; kasus itu ditangani uji lain.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah pertama pada latihan Bab 17.",
        "Melewatkan pemeriksaan suku umum lalu langsung memakai uji yang lebih rumit.",
        S1,
    ),
    s(
        "Mengapa suku menuju nol belum cukup",
        "Pembaca mampu menjelaskan dengan contoh mengapa a_k menuju 0 tidak menjamin konvergensi.",
        ["Deret harmonik", "Perbandingan dengan deret konvergen", "Batas syarat perlu"],
        "Deret harmonik memiliki suku yang menuju nol tetapi jumlahnya divergen. Jadi syarat suku menuju nol hanya "
        "perlu, tidak cukup, dan harus dilengkapi uji lain.",
        "Beri contoh deret harmonik, tunjukkan divergensinya, lalu simpulkan bahwa syarat perlu tidak dapat dibalik.",
        "Contoh: ∑ 1/k divergen meskipun 1/k → 0, sedangkan ∑ 1/k² konvergen. Latihan: bandingkan keduanya dari sisi "
        "kecepatan penurunan suku.",
        "Pembahasan tidak menuntut bukti baru untuk harmonik; buktinya sudah ada pada Bab 3 Subbab C.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan uji perbandingan pada Bab 7.",
        "Menganggap syarat perlu sudah cukup lalu menyimpulkan deret harmonik konvergen.",
        S3,
    ),
    s(
        "Uji divergensi pada deret berganti tanda",
        "Pembaca mampu memakai nilai mutlak suku pada deret berganti tanda untuk uji divergensi.",
        ["Nilai mutlak suku", "Syarat b_k tidak menuju 0", "Kesimpulan divergen"],
        "Pada deret berganti tanda, uji divergensi memakai nilai mutlak sukunya. Bila b_k tidak menuju nol, deretnya "
        "divergen meskipun tandanya berganti.",
        "Ambil nilai mutlak suku, hitung limitnya, bila bukan nol simpulkan divergen, bila nol pakai uji kebergantian.",
        "Contoh: ∑ (−1)^k (k²)/(k² + 5) divergen karena b_k menuju 1. Latihan: tolak ∑ (−1)^k k/(k + 1).",
        "Pembahasan tidak memakai uji kebergantian sebagai pengganti; uji itu baru dibahas pada Bab 13.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan uji kebergantian pada Bab 13.",
        "Menyimpulkan deret berganti tanda konvergen hanya karena tandanya berganti.",
        S2,
    ),
    s(
        "Langkah pertama yang wajib",
        "Pembaca mampu menjadikan pemeriksaan suku umum sebagai kebiasaan sebelum uji lain dipakai.",
        ["Pemeriksaan awal", "Penghematan langkah", "Pencatatan alasan"],
        "Setiap pemeriksaan deret dimulai dari limit suku umum. Bila limitnya bukan nol, deret langsung dinyatakan "
        "divergen dan uji lain tidak diperlukan.",
        "Hitung limit suku umum lebih dahulu, catat hasilnya, lalu putuskan apakah perlu uji lanjutan.",
        "Contoh: ∑ (k + 1)/(2k + 3) langsung ditolak karena limit sukunya 1/2. Latihan: periksa lima deret pilihan dan "
        "tandai yang cukup ditolak dengan uji ini.",
        "Pembahasan tidak memaksa urutan baku untuk semua deret; urutan ini hanya cara paling hemat.",
        "Subbab ini menutup Bab 5 dan menjadi langkah pertama pada peta keputusan Bab 12.",
        "Memulai dengan uji rasio yang rumit padahal suku umumnya sudah tidak menuju nol.",
        S1,
    ),
)
