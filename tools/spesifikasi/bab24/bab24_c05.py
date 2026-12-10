# -*- coding: utf-8 -*-
"""bab24_c05.py — Bab 5 Buku 24: Lintasan Tertutup dan Ketergantungan Lintasan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 ketergantungan lintasan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan tertutup."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Closed Paths and Path Independence*."

BAB = bab(
    "Kerja pada Lintasan Tertutup dan Pengamatan Ketergantungan Lintasan",
    "Bab ini mengamati hasil integral pada lintasan tertutup dan mulai menimbang ketergantungan lintasan.",
    "Tanpa pembuktian syarat bebas lintasan; buktinya dan potensial skalar ada pada Buku 25.",
    s(
        "Notasi integral pada lintasan tertutup",
        "Pembaca mampu menuliskan integral tertutup, lalu menjelaskan arah putar positif.",
        ["Simbol ∮ dan arah putar", "Titik awal dan akhir yang sama", "Contoh lingkaran berlawanan jarum jam"],
        "Integral pada lintasan tertutup ditulis dengan simbol ∮ dan titik awal yang sama dengan titik akhir. Arah putar positif "
        "ditetapkan berlawanan jarum jam.",
        "Pertama tentukan arah putarnya, lalu parameterisasi satu putaran penuh, kemudian hitung integralnya, misalnya lingkaran "
        "satuan.",
        "Contoh: ∮ F · dr untuk F = ⟨−y, x⟩ pada lingkaran satuan berlawanan jarum jam bernilai 2π. Latihan: hitung pada lingkaran "
        "berjari-jari 2.",
        "Pembahasan tidak membahas arah putar pada kurva ruang; contoh dibatasi kurva bidang.",
        "Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5.",
        "Menuliskan ∮ tetapi batas parameternya tidak menutup satu putaran penuh.",
        S1,
    ),
    s(
        "Integral tertutup medan tetap selalu nol",
        "Pembaca mampu menjelaskan hasil nol, lalu memakainya sebagai pemeriksaan.",
        ["Perpindahan total nol", "Hasil ∮ F · dr = 0 untuk medan tetap", "Contoh medan tetap pada segitiga"],
        "Pada medan tetap, perpindahan total satu putaran tertutup adalah nol sehingga integralnya juga nol. Hasil itu dipakai "
        "sebagai pemeriksaan pada medan yang hampir tetap.",
        "Pertama hitung perpindahan totalnya, lalu kalikan dengan medan, kemudian periksa hasil nolnya, misalnya medan tetap pada "
        "segitiga.",
        "Contoh: F = ⟨3, −2⟩ pada segitiga tertutup mana pun memberi ∮ F · dr = 0. Latihan: periksa hasil pada persegi tertutup.",
        "Pembahasan tidak membahas medan tetap pada lintasan yang tidak tertutup; bentuk itu ada pada Bab 4.",
        "Subbab ini memakai Subbab A dan rumus medan tetap Bab 4.",
        "Menghitung kerja per segmen lalu lupa menjumlahkan segmen penutupnya.",
        S2,
    ),
    s(
        "Dua lintasan dengan ujung sama yang hasilnya berbeda",
        "Pembaca mampu membandingkan dua lintasan, lalu menyimpulkan ketergantungan lintasan.",
        ["Hasil berbeda pada ujung yang sama", "Tafsir ketergantungan lintasan", "Contoh F = ⟨−y, x⟩"],
        "Sebagian medan memberi hasil berbeda pada dua lintasan dengan ujung sama. Perbedaan itu menjadi bukti bahwa hasilnya "
        "bergantung lintasan, bukan hanya titik ujungnya.",
        "Pertama hitung hasil pada lintasan pertama, lalu pada lintasan kedua, kemudian bandingkan keduanya, misalnya "
        "F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ dari (0, 0) ke (1, 1) lewat sumbu x lalu ruas tegak memberi 1, sedangkan lewat ruas miring memberi 0. Latihan: "
        "bandingkan kedua lintasan itu untuk F = ⟨y, x⟩.",
        "Pembahasan tidak membahas penyebab aljabar perbedaan itu; penyebabnya dijelaskan pada Buku 25 Bab 3.",
        "Subbab ini memakai Subbab A dan penilaian Bab 3.",
        "Menyimpulkan hasilnya sama karena kedua lintasan berujung sama.",
        S3,
    ),
    s(
        "Lintasan tertutup dari dua lintasan berujung sama",
        "Pembaca mampu menyusun lintasan tertutup, lalu menjelaskan hubungan hasil keduanya.",
        ["Penggabungan lintasan dan pembalikannya", "Selisih hasil sebagai integral tertutup", "Contoh dua lintasan berbeda"],
        "Dua lintasan berujung sama dapat digabung menjadi lintasan tertutup dengan membalik salah satunya. Integral tertutup itu "
        "sama dengan selisih hasil kedua lintasan.",
        "Pertama susun lintasan tertutupnya, lalu hitung integralnya, kemudian hubungkan dengan selisih hasil kedua lintasan, "
        "misalnya dua lintasan berbeda.",
        "Contoh: selisih hasil 1 − 0 pada Subbab C sama dengan integral tertutup sepanjang gabungan kedua lintasan. "
        "Latihan: susun lintasan tertutup dari ruas lurus dan busur.",
        "Pembahasan tidak membahas lintasan yang berpotongan di tengah; contoh memakai lintasan sederhana.",
        "Subbab ini memakai Subbab C dan Subbab A.",
        "Menjumlahkan hasil kedua lintasan tanpa membalik salah satunya.",
        S1,
    ),
    s(
        "Kasus batas: medan yang hasilnya tampak bebas lintasan",
        "Pembaca mampu menguji dugaan bebas lintasan, lalu memutuskan berdasarkan dua lintasan uji.",
        ["Dua lintasan uji sebagai pembanding", "Dugaan yang perlu diuji lagi", "Contoh F = ⟨2x, 2y⟩"],
        "Kesamaan hasil pada dua lintasan belum membuktikan bebas lintasan. Dugaan itu masih perlu diuji pada lintasan lain atau "
        "melalui syarat turunan silang.",
        "Pertama hitung pada dua lintasan, lalu uji lintasan ketiga, kemudian putuskan dugaan bebas lintasannya, misalnya "
        "F = ⟨2x, 2y⟩.",
        "Contoh: F = ⟨2x, 2y⟩ memberi hasil sama pada semua lintasan uji karena bebas lintasan. Latihan: uji F = ⟨2x, y⟩ pada tiga "
        "lintasan berbeda.",
        "Pembahasan tidak membahas bukti bebas lintasan secara lengkap; syaratnya ada pada Buku 25 Bab 2.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengamatan ketergantungan lintasan.",
        "Menyimpulkan bebas lintasan dari dua lintasan uji saja.",
        S2,
    ),
)
