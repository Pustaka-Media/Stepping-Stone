# -*- coding: utf-8 -*-
"""bab39_c11.py — Bab 11 Buku 39: Kekonvergenan Seragam Fungsi dan Sifatnya."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §8.2 konvergensi seragam."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §6.2 konvergensi seragam fungsi."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Uniform Convergence*, perbedaan dengan konvergensi titik."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan barisan fungsi."

BAB = bab(
    "Kekonvergenan Seragam Fungsi dan Sifatnya",
    "Bab ini membedakan konvergen titik per titik dari konvergen seragam beserta akibatnya bagi kekontinuan fungsi limitnya.",
    "Yang dibedakan adalah kekontinuan fungsi limit, bukan sekadar kekonvergenan seragam fungsi. Turunan per suku dibahas pada "
    "bab deret fungsi.",
    s(
        "Konvergen titik per titik",
        "Pembaca mampu menjelaskan arti konvergen titik per titik pada barisan fungsi.",
        ["Setiap titik", "Indeks bergantung titik", "Fungsi limit"],
        "Barisan fungsi konvergen titik per titik bila di setiap titik nilai barisannya konvergen. Indeks yang diperlukan untuk "
        "mencapai ketelitian tertentu boleh bergantung pada titiknya.",
        "Ambil satu titik, tentukan barisan nilainya, lalu periksa kekonvergenannya beserta ketergantungan indeksnya.",
        "Contoh: barisan fungsi pangkat n pada selang nol sampai satu konvergen titik per titik menuju nol di dalam selang dan satu "
        "di titik satu. Latihan: tentukan fungsi limitnya.",
        "Pembahasan tidak membahas barisan fungsi yang tidak konvergen di sebagian titik; kekonvergenan di seluruh selang dipakai.",
        "Subbab ini melanjutkan barisan bilangan Bab 2 dan menjadi pembanding.",
        "Menyimpulkan fungsi limit dari beberapa titik saja.",
        S3,
    ),
    s(
        "Konvergen seragam",
        "Pembaca mampu menjelaskan arti konvergen seragam dan membedakannya dari konvergen titik.",
        ["Satu indeks untuk semua titik", "Selisih terbesar", "Supremum selisih"],
        "Barisan fungsi konvergen seragam bila satu indeks berlaku untuk semua titik pada selangnya. Ukurannya adalah supremum "
        "selisih antara fungsi dan limitnya, bukan selisih di satu titik.",
        "Hitung supremum selisihnya, periksa apakah nilainya menuju nol, lalu bandingkan dengan kasus titik per titik.",
        "Contoh: barisan fungsi pangkat n pada selang nol sampai satu tidak konvergen seragam karena supremum selisihnya tetap "
        "satu. Latihan: periksa kekonvergenan seragam barisan itu pada selang nol sampai setengah.",
        "Pembahasan tidak membahas ukuran keseragaman secara kuantitatif; supremum selisih dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi gagasan utama bab.",
        "Memakai nilai selisih di satu titik sebagai ukuran keseragaman.",
        S1,
    ),
    s(
        "Kekontinuan fungsi limit",
        "Pembaca mampu membuktikan bahwa limit seragam fungsi kontinu tetap kontinu.",
        ["Tiga suku selisih", "Pemilihan indeks", "Pemilihan titik"],
        "Limit seragam barisan fungsi kontinu tetap kontinu. Pembuktiannya memecah selisih nilai menjadi tiga suku dan memilih "
        "indeks yang berlaku untuk semua titik berkat keseragamannya.",
        "Pecah selisihnya menjadi tiga, pilih indeks dengan keseragaman, lalu pilih lingkungan titik yang cukup kecil.",
        "Contoh: fungsi limit barisan yang konvergen seragam pada selang tertutup tetap kontinu di setiap titiknya. Latihan: "
        "tunjukkan kekontinuan gagal pada contoh Subbab B.",
        "Pembahasan tidak membahas keseragaman lokal; keseragaman pada seluruh selang dipakai.",
        "Subbab ini melanjutkan Subbab B dan kekontinuan Bab 5.",
        "Memilih indeks yang bergantung pada titik sehingga keseragamannya tidak terpakai.",
        S2,
    ),
    s(
        "Uji keseragaman yang praktis",
        "Pembaca mampu memakai uji praktis untuk memeriksa keseragaman.",
        ["Selisih supremum", "Batas fungsi", "Pemeriksaan langsung"],
        "Uji praktis yang lazim adalah menghitung supremum selisih antara fungsi dan limitnya, lalu memeriksa apakah nilainya "
        "menuju nol. Bila ya, kekonvergenannya seragam.",
        "Tulis fungsi limitnya, susun selisihnya, cari supremumnya, lalu periksa apakah nilainya menuju nol.",
        "Contoh: selisih fungsi pangkat n dan nol memiliki supremum satu sehingga tidak seragam. Latihan: periksa keseragaman "
        "barisan fungsi linear nol sampai satu per n.",
        "Pembahasan tidak membahas uji lain seperti uji Weierstrass; uji supremum dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi keterampilan memeriksa.",
        "Mengambil supremum selisih pada titik ujung yang tidak termasuk selangnya.",
        S4,
    ),
    s(
        "Batas dan pemakaian di bab berikutnya",
        "Pembaca mampu menyebutkan batas bab ini dan pemakaiannya pada bab berikutnya.",
        ["Tanpa turunan per suku", "Tanpa integral per suku", "Arah lanjutan"],
        "Bab ini belum membahas penurunan dan pengintegralan per suku. Kedua hal itu menuntut syarat tambahan dan dibahas pada bab "
        "deret fungsi serta integrabilitas.",
        "Catat hasil yang diperoleh, tandai yang belum, lalu hubungkan dengan bab pemakainya.",
        "Contoh: kekontinuan fungsi limit sudah diperoleh, sedangkan penurunan per suku belum. Latihan: sebutkan dua hal yang belum "
        "dibahas pada bab ini.",
        "Pembahasan tidak membahas penurunan per suku; batasnya yang ditandai.",
        "Subbab ini menutup Bab 11 dan menyambung ke deret bilangan Bab 12.",
        "Menyimpulkan turunan per suku boleh dilakukan hanya karena kekonvergenannya seragam.",
        S1,
    ),
)
