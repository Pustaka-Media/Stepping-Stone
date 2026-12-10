# -*- coding: utf-8 -*-
"""bab25_c13.py — Bab 13 Buku 25: Kekeliruan Umum Uji dan Penulisan Potensial."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Potentials*."

BAB = bab(
    "Kekeliruan Umum dalam Uji dan Penulisan Potensial",
    "Bab ini menghimpun kesalahan seperti lupa fungsi sisa dan uji pada domain yang tidak sederhana.",
    "Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 dan Buku 27.",
    s(
        "Lupa menambahkan fungsi sisa",
        "Pembaca mampu mengenali gejala, lalu memperbaiki potensialnya.",
        ["Fungsi sisa yang hilang", "Gejala pada komponen kedua", "Contoh F = ⟨2x, 2y + 3⟩"],
        "Potensial yang ditulis tanpa fungsi sisa sering gagal pada komponen kedua. Gejalanya berupa selisih tetap yang seharusnya "
        "masuk ke fungsi sisa.",
        "Pertama verifikasi gradiennya, lalu cari selisih pada komponen kedua, kemudian tambahkan fungsi sisanya, misalnya "
        "F = ⟨2x, 2y + 3⟩.",
        "Contoh: F = ⟨2x, 2y + 3⟩ memiliki potensial x² + y² + 3y, bukan x² + y². Latihan: perbaiki potensial medan ⟨3x², 2y + 1⟩.",
        "Pembahasan tidak membahas fungsi sisa dua peubah; bentuk itu menandakan medan tidak konservatif.",
        "Subbab ini memakai prosedur Bab 6 dan verifikasi Subbab C.",
        "Menuliskan potensial hanya dari komponen pertama lalu berhenti.",
        S1,
    ),
    s(
        "Menguji pada domain yang tidak simpel terhubung",
        "Pembaca mampu memeriksa domain, lalu menolak kesimpulan yang terlalu luas.",
        ["Uji lolos pada domain berlubang", "Kesimpulan yang harus dibatasi", "Contoh medan kebalikan jarak"],
        "Uji turunan silang atau uji curl yang lolos pada domain berlubang belum menjamin potensial menyeluruh. Kesimpulannya harus "
        "dibatasi pada potongan domain yang tidak memuat lubang.",
        "Pertama periksa domainnya, lalu jalankan ujinya, kemudian batasi kesimpulannya, misalnya medan kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² lolos uji di luar pusat namun potensialnya hanya setempat. Latihan: periksa domain setengah "
        "bidang atas untuk medan itu.",
        "Pembahasan tidak membahas bentuk domain lain selain lubang titik dan garis; contoh dibatasi dua bentuk itu.",
        "Subbab ini memakai Subbab A Bab 3 dan domain berlubang Bab 5.",
        "Menyebut potensial menyeluruh tanpa menyebut domain yang dipakai.",
        S2,
    ),
    s(
        "Menukar pasangan turunan silang",
        "Pembaca mampu memeriksa pasangan, lalu memperbaiki ujinya.",
        ["P_y dibandingkan dengan Q_x", "Gejala kegagalan palsu", "Contoh medan konservatif"],
        "Uji yang benar membandingkan P_y dengan Q_x, bukan P_x dengan Q_y. Pasangan yang tertukar membuat medan konservatif tampak "
        "gagal uji.",
        "Pertama tandai pasangan turunannya, lalu hitung, kemudian bandingkan hasilnya, misalnya medan konservatif.",
        "Contoh: medan ⟨y, x⟩ memiliki P_y = 1 dan Q_x = 1 sehingga lolos, bukan P_x = 0 dan Q_y = 0. Latihan: perbaiki uji untuk "
        "medan ⟨2x y, x²⟩.",
        "Pembahasan tidak membahas kesalahan serupa pada uji curl; kesalahan itu disebut pada Subbab E.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab B.",
        "Menurunkan komponen terhadap peubahnya sendiri sehingga ujinya membandingkan besaran yang salah.",
        S3,
    ),
    s(
        "Menganggap potensial berlaku pada medan nonkonservatif",
        "Pembaca mampu melacak akibatnya, lalu menghentikan pemakaian potensial.",
        ["Selisih potensial yang tidak konsisten", "Gejala hasil berbeda tiap lintasan", "Contoh F = ⟨y, −x⟩"],
        "Pemakaian potensial pada medan nonkonservatif memberi hasil yang berbeda dari integral langsung. Gejala itu terlihat saat "
        "dua lintasan berujung sama diberi hasil berbeda.",
        "Pertama jalankan ujinya, lalu hentikan pemakaian potensial bila gagal, kemudian hitung dengan integral garis, misalnya "
        "F = ⟨y, −x⟩.",
        "Contoh: medan ⟨y, −x⟩ tidak memiliki potensial sehingga kerja harus dihitung langsung dan hasilnya 2π pada lingkaran "
        "satuan. Latihan: hitung langsung medan ⟨y, −x⟩ pada lingkaran berjari-jari 2.",
        "Pembahasan tidak membahas potensial setempat untuk medan semacam ini; bentuknya ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Memaksakan potensial dari komponen pertama saja pada medan yang gagal uji.",
        S1,
    ),
    s(
        "Kasus batas: dua kekeliruan yang saling menutupi",
        "Pembaca mampu memeriksa kekeliruan berganda, lalu memakai verifikasi gradien sebagai penentu.",
        ["Kesalahan tanda pada komponen berbeda", "Verifikasi gradien sebagai penentu", "Contoh potensial bertanda salah"],
        "Kekeliruan tanda pada dua komponen potensial dapat saling menutupi pada satu titik uji. Verifikasi gradien pada beberapa "
        "titik memunculkannya kembali.",
        "Pertama verifikasi gradiennya, lalu uji di dua titik berbeda, kemudian perbaiki tandanya, misalnya potensial bertanda salah.",
        "Contoh: potensial −x² + y² memberi gradien ⟨−2x, 2y⟩ sehingga salah tanda pada komponen pertama medan ⟨2x, 2y⟩. Latihan: "
        "perbaiki potensial −x² − y² untuk medan yang sama.",
        "Pembahasan tidak membahas verifikasi otomatis; verifikasi dilakukan manual di dua titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kekeliruan.",
        "Memeriksa potensial hanya di satu titik sehingga kesalahan tanda lolos.",
        S2,
    ),
)
