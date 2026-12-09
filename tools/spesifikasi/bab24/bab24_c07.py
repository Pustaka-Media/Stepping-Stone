# -*- coding: utf-8 -*-
"""bab24_c07.py — Bab 7 Buku 24: Medan Hambatan dan Medan Nonkonservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan nonkonservatif."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan bukan konservatif."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Nonconservative Fields*."

BAB = bab(
    "Kerja pada Medan Hambatan dan Medan Nonkonservatif",
    "Bab ini menghitung kerja medan yang hasilnya berbeda tiap lintasan sebagai pembanding.",
    "Tanpa uji turunan silang sebagai syarat; ujinya dibahas pada Buku 25 Bab 2.",
    s(
        "Medan hambatan sebanding kecepatan",
        "Pembaca mampu menghitung kerja hambatan, lalu menjelaskan mengapa hasilnya selalu negatif.",
        ["Medan hambatan berlawanan arah gerak", "Kerja selalu negatif", "Contoh F = −v pada ruas lurus"],
        "Medan hambatan selalu berlawanan arah gerak sehingga hasil kali titiknya dengan perpindahan selalu negatif. Kerjanya karena "
        "itu mengurangi energi benda di setiap lintasan.",
        "Pertama tentukan arah geraknya, lalu tuliskan medan hambatannya, kemudian hitung kerjanya, misalnya F = −v pada ruas "
        "lurus.",
        "Contoh: benda bergerak 4 satuan dengan hambatan tetap −2 satuan gaya mengalami kerja −8. Latihan: hitung kerja hambatan "
        "tetap −3 sepanjang 5 satuan.",
        "Pembahasan tidak membahas hambatan yang bergantung laju secara kuadratik; contoh memakai hambatan tetap.",
        "Subbab ini memakai kerja Bab 2 dan tafsir tanda Bab 1.",
        "Menuliskan kerja hambatan positif karena menjumlahkan besarnya saja.",
        S1,
    ),
    s(
        "Kerja berbeda pada lintasan berbeda",
        "Pembaca mampu membandingkan kerja pada dua lintasan, lalu menyimpulkan sifat medannya.",
        ["Dua lintasan berujung sama", "Hasil yang berbeda", "Contoh F = ⟨−y, x⟩"],
        "Medan nonkonservatif memberi kerja berbeda pada dua lintasan dengan ujung sama. Perbedaan itu dipakai sebagai pemeriksaan "
        "sifat medannya.",
        "Pertama pilih dua lintasan, lalu hitung kerja masing-masing, kemudian bandingkan hasilnya, misalnya F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ memberi kerja 1 dan 0 pada dua lintasan dari (0, 0) ke (1, 1). Latihan: ulangi untuk F = ⟨x, y⟩.",
        "Pembahasan tidak membahas ukuran perbedaan kerja; contoh hanya membandingkan tandanya.",
        "Subbab ini memakai Subbab A dan pembandingan lintasan Bab 5.",
        "Menyimpulkan medan konservatif dari satu lintasan saja.",
        S2,
    ),
    s(
        "Kerja pada putaran tertutup medan nonkonservatif",
        "Pembaca mampu menghitung kerja putaran tertutup, lalu menjelaskan hasil bukan nol.",
        ["Hasil bukan nol pada putaran tertutup", "Tafsir energi yang tidak kembali", "Contoh F = ⟨−y, x⟩ pada lingkaran"],
        "Pada medan nonkonservatif, kerja satu putaran tertutup umumnya bukan nol. Hasil itu menunjukkan energi tidak kembali ke "
        "nilai semula setelah satu putaran.",
        "Pertama parameterisasi putarannya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya F = ⟨−y, x⟩ pada "
        "lingkaran.",
        "Contoh: F = ⟨−y, x⟩ pada lingkaran satuan memberi kerja 2π. Latihan: hitung pada lingkaran berjari-jari 3.",
        "Pembahasan tidak membahas kerja putaran pada medan dengan singularitas di dalamnya; bentuk itu ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab B dan lintasan tertutup Bab 5.",
        "Menganggap semua integral tertutup bernilai nol tanpa memeriksa medannya.",
        S3,
    ),
    s(
        "Medan gesek kinetik pada lintasan bolak-balik",
        "Pembaca mampu menghitung kerja gesek bolak-balik, lalu menjelaskan hasil yang berlipat.",
        ["Hambatan yang selalu berlawanan gerak", "Kerja berlipat pada perjalanan bolak-balik", "Contoh gesek tetap 2"],
        "Medan gesek selalu berlawanan arah gerak sehingga kerja pada perjalanan pergi dan kembali berjumlah negatif dua kali, bukan "
        "nol. Sifat itu membedakannya dari medan pegas.",
        "Pertama hitung kerja perginya, lalu kerja kembalinya, kemudian jumlahkan hasilnya, misalnya gesek tetap 2.",
        "Contoh: gesek tetap 2 sepanjang 3 satuan pergi dan kembali memberi −6 − 6 = −12. Latihan: hitung untuk panjang 5.",
        "Pembahasan tidak membahas perbedaan gesek statik dan kinetik; contoh memakai gesek kinetik tetap.",
        "Subbab ini memakai Subbab A dan perbandingan pegas Bab 6.",
        "Mengharapkan kerja gesek bolak-balik nol karena lintasannya tertutup.",
        S1,
    ),
    s(
        "Kasus batas: medan yang hampir konservatif",
        "Pembaca mampu mengukur penyimpangan kecil, lalu memutuskan pemakaian pendekatan konservatif.",
        ["Penyimpangan yang kecil", "Keputusan berdasarkan toleransi", "Contoh medan dengan suku kecil"],
        "Sebagian medan nonkonservatif memiliki penyimpangan yang sangat kecil sehingga dapat diperlakukan sebagai konservatif "
        "dalam batas toleransi tertentu. Keputusannya bergantung pada besar penyimpangan yang masih diterima.",
        "Pertama ukur kerja putaran tertutupnya, lalu bandingkan dengan skala kerja yang diharapkan, kemudian putuskan "
        "pendekatannya, misalnya medan dengan suku kecil.",
        "Contoh: medan ⟨−y, x⟩ yang diperkecil 0,01 kali memberi kerja putaran 0,02π sehingga dapat diabaikan pada skala 1. "
        "Latihan: putuskan untuk perbesaran 0,1 kali.",
        "Pembahasan tidak membahas taksiran galat baku; keputusan diambil dari perbandingan langsung.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan nonkonservatif.",
        "Menganggap medan konservatif hanya karena kerja putarannya kecil, tanpa menyebut toleransinya.",
        S2,
    ),
)
