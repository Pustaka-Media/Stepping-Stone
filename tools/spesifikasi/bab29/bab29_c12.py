# -*- coding: utf-8 -*-
"""bab29_c12.py — Bab 12 Buku 29: Kebergantungan Cauchy, Teorema Bolzano-Weierstrass, dan Sub-barisan Konvergen."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sub-barisan dan catatan Bolzano-Weierstrass."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 sub-barisan dan teorema titik batas."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, sub-barisan dan barisan Cauchy secara pengantar."
S4 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh sub-barisan dengan limit berbeda."

BAB = bab(
    "Kebergantungan Cauchy, Teorema Bolzano-Weierstrass, dan Sub-barisan Konvergen",
    "Bab ini memperkenalkan sub-barisan, sifat Cauchy secara pengantar, serta jaminan bahwa setiap barisan terbatas "
    "memiliki sub-barisan yang konvergen.",
    "Barisan Cauchy hanya diperkenalkan sebagai ciri: suku-suku akhirnya saling berdekatan. Bukti kesetaraannya dengan "
    "kekonvergenan disimpan untuk Buku 39.",
    s(
        "Sub-barisan: memilih sebagian indeks",
        "Pembaca mampu membentuk sub-barisan dari barisan yang diketahui dan menentukan limitnya.",
        ["Indeks naik n_1 < n_2 < ...", "Penulisan a_{n_k}", "Limit tetap sama"],
        "Sub-barisan dibentuk dengan memilih indeks yang naik dan mengambil suku pada indeks itu. Bila barisan aslinya "
        "konvergen ke L, setiap sub-barisannya juga konvergen ke L.",
        "Pilih aturan indeks, tulis suku sub-barisannya, lalu hitung limitnya dengan aturan yang sama.",
        "Contoh: dari a_n = 1/n diambil indeks n_k = 2k sehingga sub-barisannya 1/(2k) → 0. Latihan: bentuk sub-barisan "
        "dari a_n = n/(n+1) dengan indeks n_k = k².",
        "Pembahasan tidak membahas sub-barisan dengan indeks tidak beraturan; indeks selalu berbentuk rumus sederhana.",
        "Subbab ini melanjutkan barisan berayun Bab 2 dan menjadi alat utama Subbab B dan C.",
        "Mengambil indeks yang tidak naik sehingga hasilnya bukan sub-barisan.",
        S1,
    ),
    s(
        "Barisan berayun dan dua sub-barisan berbeda limit",
        "Pembaca mampu membuktikan ketidakkonvergenan dengan menunjukkan dua sub-barisan yang limitnya berbeda.",
        ["Sub-barisan genap dan ganjil", "Dua nilai berbeda", "Kesimpulan divergen"],
        "Bila dua sub-barisan dari satu barisan menuju nilai berbeda, barisan aslinya tidak konvergen. Cara ini lebih "
        "ringkas daripada memeriksa definisi epsilon secara langsung.",
        "Pilih dua aturan indeks, hitung limit masing-masing sub-barisan, bandingkan hasilnya, lalu simpulkan.",
        "Contoh: dari a_n = (−1)^n diperoleh a_{2k} = 1 dan a_{2k−1} = −1 sehingga barisannya divergen. Latihan: "
        "selidiki b_n = cos(nπ/2) dengan cara yang sama.",
        "Pembahasan tidak memakai sub-barisan yang lebih rumit daripada pemisahan ganjil-genap.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan deret berganti di Buku 30 Bab 13.",
        "Menyimpulkan divergensi dari satu sub-barisan yang divergen padahal barisan aslinya bisa konvergen.",
        S4,
    ),
    s(
        "Teorema Bolzano-Weierstrass",
        "Pembaca mampu menyatakan teorema dan memakainya untuk menjamin adanya sub-barisan konvergen.",
        ["Syarat terbatas", "Jaminan sub-barisan konvergen", "Letak limit di dalam batas"],
        "Setiap barisan terbatas memiliki paling sedikit satu sub-barisan yang konvergen. Limit sub-barisan itu berada "
        "di dalam batas barisan aslinya.",
        "Periksa keterbatasan barisan, gunakan teorema untuk menjamin sub-barisan, lalu tentukan arah limitnya dari batas.",
        "Contoh: a_n = sin(n) terbatas antara −1 dan 1 sehingga memiliki sub-barisan konvergen. Latihan: jelaskan "
        "mengapa b_n = n/(n+1) memenuhi syarat teorema ini.",
        "Pembahasan tidak membuktikan teoremanya; bukti lewat selang bersarang cukup disebut pada Bab 3 Subbab D.",
        "Subbab ini melanjutkan Subbab A dan B serta menopang tinjauan sifat pada Bab 13.",
        "Memakai teorema pada barisan tak terbatas sehingga jaminannya tidak berlaku.",
        S3,
    ),
    s(
        "Ciri Cauchy secara pengantar",
        "Pembaca mampu menjelaskan ciri barisan Cauchy dan membedakannya dari sekadar barisan terbatas.",
        ["Suku-suku akhir berdekatan", "Tanpa menyebut nilai limit", "Cauchy berarti konvergen"],
        "Barisan disebut Cauchy bila untuk setiap toleransi positif, suku-suku setelah indeks tertentu saling berjarak "
        "kurang dari toleransi itu. Ciri ini tidak menyebut nilai limit, tetapi tetap menjamin kekonvergenan.",
        "Ambil dua indeks besar, tulis jarak antar sukunya, tunjukkan jarak itu menuju nol, lalu simpulkan ciri Cauchy.",
        "Contoh: a_n = 1/n memenuhi |a_m − a_n| ≤ 1/min(m,n) sehingga Cauchy. Latihan: tunjukkan b_n = 1/n² juga "
        "memenuhi ciri itu.",
        "Bukti kesetaraan Cauchy dan konvergen menjadi isi Buku 39; di sini ciri dipakai sebagai alat periksa.",
        "Subbab ini melanjutkan Subbab C dan menjadi bekal rangkuman sifat pada Bab 13.",
        "Menyebut setiap barisan terbatas sebagai Cauchy padahal barisan berayun bukan Cauchy.",
        S2,
    ),
    s(
        "Pemakaian bersama ketiga alat",
        "Pembaca mampu memilih antara sub-barisan, Bolzano-Weierstrass, dan ciri Cauchy sesuai pertanyaan yang diajukan.",
        ["Pertanyaan nilai limit", "Pertanyaan jaminan keberadaan", "Pertanyaan kedekatan suku"],
        "Sub-barisan dipakai untuk membuktikan ketidakkonvergenan atau menghitung limit bagian, Bolzano-Weierstrass "
        "untuk menjamin keberadaan sub-barisan, dan ciri Cauchy untuk memeriksa kedekatan suku tanpa nilai limit.",
        "Baca pertanyaannya, pilih alat yang sesuai, jalankan langkahnya, lalu nyatakan kesimpulan yang benar-benar diperoleh.",
        "Contoh: untuk menolak kekonvergenan (−1)^n dipakai dua sub-barisan, bukan ciri Cauchy. Latihan: pilih alat "
        "untuk menunjukkan bahwa barisan terbatas selalu punya titik kumpul.",
        "Pembahasan tidak menuntut pembuktian kesetaraan antar alat; pemilihan alat menjadi fokus.",
        "Subbab ini merangkum Bab 12 dan menyambung ke rangkuman sifat limit pada Bab 13.",
        "Memakai Bolzano-Weierstrass untuk menyimpulkan barisan aslinya konvergen.",
        S1,
    ),
)
