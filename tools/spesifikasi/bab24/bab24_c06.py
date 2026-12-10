# -*- coding: utf-8 -*-
"""bab24_c06.py — Bab 6 Buku 24: Kerja Medan Pegas dan Gravitasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan pegas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan gaya fisika."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Spring and Gravity Work*."

BAB = bab(
    "Kerja pada Medan Pegas dan Gravitasi secara Langsung",
    "Bab ini menghitung kerja dua medan terkenal lewat integral garis sebelum teori konservatif dibahas.",
    "Tanpa pemakaian fungsi potensial; kerja dihitung langsung dari integral garis.",
    s(
        "Kerja pegas satu arah",
        "Pembaca mampu menghitung kerja pegas, lalu menjelaskan tanda hasilnya saat pegas diregangkan dan dilepas.",
        ["Medan pegas ⟨−kx, 0⟩", "Kerja saat meregang dan kembali", "Contoh k = 2 dari 0 ke 3"],
        "Medan pegas satu arah berbentuk ⟨−k x, 0⟩ dengan k tetapan pegas. Kerjanya negatif saat pegas diregangkan dan positif saat "
        "pegas kembali ke posisi setimbang.",
        "Pertama tuliskan medan pegasnya, lalu integralkan sepanjang perpindahannya, kemudian tafsirkan tandanya, misalnya k = 2 "
        "dari 0 ke 3.",
        "Contoh: pegas k = 2 dari 0 ke 3 memerlukan kerja luar 9 joule sehingga kerja pegas −9 joule. Latihan: hitung kerja pegas "
        "k = 4 dari 0 ke 2.",
        "Pembahasan tidak membahas osilasi pegas terhadap waktu; gaya yang dipakai hanya bergantung posisi.",
        "Subbab ini memakai kerja Bab 2 dan integral tentu Buku 10 Bab 3.",
        "Menuliskan kerja pegas positif saat pegas diregangkan, padahal gayanya berlawanan arah.",
        S1,
    ),
    s(
        "Kerja pegas pada perpindahan bolak-balik",
        "Pembaca mampu menghitung kerja bolak-balik, lalu menjelaskan hasil nol pada satu putaran penuh.",
        ["Perjalanan pergi dan kembali", "Hasil nol pada putaran penuh", "Contoh k = 2 dari 0 ke 3 lalu kembali"],
        "Kerja pegas pada perjalanan pergi lalu kembali ke titik semula berjumlah nol. Sifat itu berlaku karena medan pegas hanya "
        "bergantung posisi.",
        "Pertama hitung kerja perjalanan perginya, lalu kerja kembalinya, kemudian jumlahkan keduanya, misalnya k = 2 dari 0 ke 3 "
        "lalu kembali.",
        "Contoh: pegas k = 2 dari 0 ke 3 lalu kembali ke 0 memberi −9 + 9 = 0. Latihan: hitung kerja pegas k = 5 dari 0 ke 1 lalu "
        "kembali.",
        "Pembahasan tidak membahas gesekan pada pegas; contoh mengabaikan hambatan.",
        "Subbab ini memakai Subbab A dan lintasan tertutup Bab 5.",
        "Menjumlahkan besar kerja kedua arah tanpa memperhatikan tandanya.",
        S2,
    ),
    s(
        "Kerja gravitasi sepanjang lintasan tegak",
        "Pembaca mampu menghitung kerja gravitasi, lalu menjelaskan ketergantungannya pada selisih ketinggian.",
        ["Medan ⟨0, −mg⟩", "Hasil bergantung selisih ketinggian", "Contoh m = 2, g = 10 dari 0 ke 3"],
        "Kerja gravitasi dekat permukaan bergantung pada selisih ketinggian, bukan pada lintasan yang ditempuh. Medannya berbentuk "
        "⟨0, −m g⟩ dengan arah ke bawah.",
        "Pertama tuliskan medan gravitasinya, lalu hitung kerja sepanjang lintasan tegaknya, kemudian periksa ketergantungan "
        "ketinggiannya, misalnya m = 2 dan g = 10.",
        "Contoh: benda bermassa 2 kg dengan g = 10 dari ketinggian 0 ke 3 mengalami kerja gravitasi −60 joule. Latihan: hitung kerja "
        "gravitasi saat benda turun dari 5 ke 2.",
        "Pembahasan tidak membahas perubahan g terhadap ketinggian; g dianggap tetap.",
        "Subbab ini memakai Subbab A dan medan tetap Bab 4.",
        "Menghitung kerja gravitasi positif saat benda naik, padahal gayanya ke bawah.",
        S3,
    ),
    s(
        "Kerja gravitasi pada lintasan miring",
        "Pembaca mampu menghitung kerja gravitasi pada lintasan miring, lalu membandingkannya dengan lintasan tegak.",
        ["Hasil sama dengan lintasan tegak", "Peran komponen mendatar yang tidak bekerja", "Contoh bidang miring"],
        "Pada lintasan miring, hanya komponen tegak perpindahan yang menghasilkan kerja gravitasi. Hasilnya sama dengan lintasan "
        "tegak dengan selisih ketinggian yang sama.",
        "Pertama tentukan selisih ketinggiannya, lalu hitung kerjanya, kemudian bandingkan dengan lintasan tegak, misalnya bidang "
        "miring.",
        "Contoh: benda 2 kg yang naik 3 m lewat bidang miring mengalami kerja gravitasi −60 joule, sama dengan lintasan tegak. "
        "Latihan: hitung untuk kenaikan 4 m.",
        "Pembahasan tidak membahas gesekan bidang miring; contoh hanya menghitung kerja gravitasi.",
        "Subbab ini memakai Subbab C dan Subbab B Bab 4.",
        "Memakai panjang bidang miring sebagai pengganti selisih ketinggian.",
        S1,
    ),
    s(
        "Kasus batas: medan gravitasi dua titik",
        "Pembaca mampu menghitung kerja gravitasi dua titik, lalu menjelaskan hasilnya pada lintasan melingkar.",
        ["Medan gravitasi berpangkat dua", "Kerja pada lintasan melingkar", "Contoh orbit lingkaran"],
        "Medan gravitasi dua titik berkekuatan sebanding kebalikan kuadrat jarak. Pada lintasan melingkar mengelilingi pusatnya, "
        "kerja medan itu nol karena gayanya selalu menuju pusat.",
        "Pertama tuliskan medan gravitasinya, lalu periksa arah gaya terhadap lintasan, kemudian hitung kerjanya, misalnya orbit "
        "lingkaran.",
        "Contoh: satelit pada orbit lingkaran mengalami kerja gravitasi nol karena gaya tegak lurus perpindahan. Latihan: jelaskan "
        "hasil kerja pada orbit elips.",
        "Pembahasan tidak membahas energi orbit; perhitungannya dibatasi pada kerja medan.",
        "Subbab ini memakai Subbab C dan Subbab D serta menutup rangkaian medan terkenal.",
        "Menyimpulkan kerja nol karena gaya gravitasinya nol pada orbit.",
        S2,
    ),
)
