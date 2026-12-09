# -*- coding: utf-8 -*-
"""bab25_c01.py — Bab 1 Buku 25: Pengantar Medan Konservatif."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan konservatif."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan konservatif."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Conservative Fields*."

BAB = bab(
    "Pengantar Medan Konservatif: Kerja yang Tidak Bergantung Lintasan",
    "Bab ini mendefinisikan medan konservatif melalui sifat kerja yang sama pada semua lintasan.",
    "Tanpa uji turunan silang dan uji curl; kedua uji itu menjadi isi Bab 3 dan Bab 4.",
    s(
        "Definisi melalui kerja yang tidak bergantung lintasan",
        "Pembaca mampu memakai definisi, lalu memutuskan sifat satu medan dari dua lintasan uji.",
        ["Kerja sama pada semua lintasan berujung sama", "Definisi medan konservatif", "Contoh pegas dan medan putar"],
        "Medan disebut konservatif bila kerja sepanjang setiap lintasan hanya bergantung pada titik awal dan titik akhirnya. "
        "Kesamaan hasil pada dua lintasan berujung sama adalah petunjuk awal, belum bukti.",
        "Pertama pilih dua lintasan berujung sama, lalu hitung kerja keduanya, kemudian bandingkan hasilnya, misalnya pegas dan "
        "medan putar.",
        "Contoh: medan pegas ⟨−x, 0⟩ memberi kerja sama pada dua lintasan uji, sedangkan medan ⟨−y, x⟩ tidak. Latihan: uji medan "
        "⟨2x, 2y⟩ pada dua lintasan.",
        "Pembahasan tidak membuktikan definisi melalui potensial; kaitannya dibahas pada Bab 2.",
        "Subbab ini memakai bebas lintasan Buku 24 Bab 5 dan kerja Buku 24 Bab 2.",
        "Menyimpulkan konservatif dari dua lintasan yang kebetulan memberi hasil sama.",
        S1,
    ),
    s(
        "Kerja nol pada setiap lintasan tertutup",
        "Pembaca mampu memeriksa lintasan tertutup, lalu memakai hasil nol sebagai ciri medan konservatif.",
        ["Ciri kerja tertutup nol", "Hubungan dengan bebas lintasan", "Contoh medan tetap dan medan putar"],
        "Pada medan konservatif, kerja sepanjang lintasan tertutup mana pun bernilai nol. Ciri itu setara dengan bebas lintasan "
        "karena lintasan tertutup dapat dipecah menjadi dua lintasan berujung sama.",
        "Pertama susun lintasan tertutupnya, lalu hitung kerjanya, kemudian periksa hasilnya nol, misalnya medan tetap dan medan "
        "putar.",
        "Contoh: medan tetap dan medan radial memberi kerja nol pada lingkaran tertutup, sedangkan ⟨−y, x⟩ memberi 2π. Latihan: "
        "periksa medan ⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas lintasan tertutup yang memotong singularitas; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan lintasan tertutup Buku 24 Bab 5.",
        "Menganggap satu lintasan tertutup bernilai nol sudah cukup membuktikan sifat konservatif.",
        S2,
    ),
    s(
        "Medan konservatif dan medan nonkonservatif berdampingan",
        "Pembaca mampu membandingkan dua medan, lalu menyebutkan pembeda utamanya.",
        ["Pembanding kerja pada dua lintasan", "Pembeda hasil tertutup", "Contoh F = ⟨2x, 2y⟩ dan ⟨−y, x⟩"],
        "Medan konservatif dan nonkonservatif dapat memiliki bentuk serupa sehingga perlu dibandingkan melalui kerja. Pembeda "
        "utamanya adalah hasil pada lintasan tertutup atau pada dua lintasan berujung sama.",
        "Pertama hitung kerja kedua medan pada lintasan yang sama, lalu bandingkan hasilnya, kemudian tentukan sifat masing-masing, "
        "misalnya dua medan putar dan radial.",
        "Contoh: F = ⟨2x, 2y⟩ konservatif dengan hasil 5 dari (0, 0) ke (1, 2), sedangkan ⟨−y, x⟩ tidak. Latihan: bandingkan "
        "⟨x, y⟩ dan ⟨y, −x⟩.",
        "Pembahasan tidak membahas gabungan kedua medan; bentuk campuran ada pada Bab 15.",
        "Subbab ini memakai Subbab A dan pembandingan Buku 24 Bab 12.",
        "Menganggap medan yang komponennya serupa pasti memiliki sifat yang sama.",
        S3,
    ),
    s(
        "Arti nama konservatif pada energi",
        "Pembaca mampu menjelaskan asal nama, lalu menghubungkannya dengan kekekalan energi.",
        ["Kerja yang tersimpan sebagai energi", "Kembalinya energi pada putaran penuh", "Contoh pegas"],
        "Nama konservatif berasal dari sifat kerja yang tersimpan sebagai energi dan kembali utuh pada satu putaran penuh. Pada "
        "medan nonkonservatif, sebagian energi berubah bentuk dan tidak kembali.",
        "Pertama hitung kerja putaran penuhnya, lalu tafsirkan energinya, kemudian bandingkan dengan medan hambat, misalnya pegas.",
        "Contoh: pegas yang diregangkan lalu dilepas mengembalikan seluruh kerja sehingga kerja putarannya nol. Latihan: bandingkan "
        "dengan medan gesek tetap.",
        "Pembahasan tidak membahas hukum kekekalan energi secara formal; tafsirannya dibatasi pada kerja.",
        "Subbab ini memakai Subbab B dan kerja pegas Buku 24 Bab 6.",
        "Menganggap semua gaya alamiah bersifat konservatif tanpa pemeriksaan.",
        S1,
    ),
    s(
        "Kasus batas: medan yang konservatif hanya pada sebagian domain",
        "Pembaca mampu membatasi domain, lalu menjelaskan perubahan sifat medan.",
        ["Domain yang terpotong", "Sifat yang berubah pada lubang", "Contoh medan kebalikan jarak"],
        "Sebagian medan konservatif pada satu bagian domain tetapi tidak pada bagian lain karena adanya lubang. Sifat konservatif "
        "karena itu selalu disertai keterangan domainnya.",
        "Pertama tentukan domainnya, lalu periksa lubangnya, kemudian uji sifat konservatif pada tiap bagian, misalnya medan "
        "kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² konservatif pada setengah bidang kanan tetapi tidak pada bidang berlubang. Latihan: periksa "
        "domain yang memuat titik asal.",
        "Pembahasan tidak membahas teori domain secara umum; domain dibatasi bidang atau ruang berlubang sederhana.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar.",
        "Menyebut medan konservatif tanpa menyatakan domain berlakunya.",
        S2,
    ),
)
