# -*- coding: utf-8 -*-
"""bab23_c14.py — Bab 14 Buku 23: Aplikasi Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 penerapan curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 penerapan curl."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl in Practice*."

BAB = bab(
    "Aplikasi Curl: Pembacaan Vortisitas dan Putaran",
    "Bab ini memakai curl untuk membaca pusaran dan vortisitas pada medan fluida sederhana.",
    "Tanpa perhitungan sirkulasi total; sirkulasi memerlukan integral garis pada Buku 24.",
    s(
        "Vortisitas sebagai besar curl",
        "Pembaca mampu menghitung vortisitas, lalu membandingkannya pada dua titik.",
        ["Vortisitas sebagai curl medan kecepatan", "Perbandingan pada dua titik", "Contoh F = ⟨−y, x, 0⟩"],
        "Vortisitas adalah besar curl medan kecepatan. Nilainya menyatakan seberapa cepat partikel fluida berputar di sekitar "
        "titiknya.",
        "Pertama hitung curl medan kecepatannya, lalu hitung panjangnya, kemudian bandingkan pada dua titik, misalnya "
        "F = ⟨−y, x, 0⟩.",
        "Contoh: F = ⟨−y, x, 0⟩ memiliki vortisitas tetap 2 di setiap titik. Latihan: hitung vortisitas F = ⟨−2y, 2x, 0⟩.",
        "Pembahasan tidak membahas medan kecepatan tiga dimensi yang rumit; contoh memakai medan bidang.",
        "Subbab ini memakai curl Bab 6 dan tafsir putaran Bab 7.",
        "Menganggap vortisitas sama dengan besar kecepatan, padahal satuannya berbeda.",
        S1,
    ),
    s(
        "Pusaran dengan vortisitas menurun",
        "Pembaca mampu menghitung vortisitas yang menurun, lalu menjelaskan pola pusarannya.",
        ["Vortisitas yang bergantung jarak", "Pusaran kuat di pusat", "Contoh F = ⟨−y, x, 0⟩/r²"],
        "Sebagian pusaran memiliki vortisitas yang menurun menjauhi pusat sehingga putarannya paling kuat di dekat pusat. Pola "
        "itu berbeda dari pusaran berputar tegar.",
        "Pertama hitung curl-nya, lalu periksa ketergantungannya pada jarak, kemudian jelaskan pola pusarannya, misalnya "
        "F = ⟨−y, x, 0⟩/r².",
        "Contoh: F = ⟨−y, x, 0⟩/r² memiliki vortisitas nol di luar pusat meskipun medannya berputar. Latihan: periksa vortisitas "
        "medan F = ⟨−y, x, 0⟩/r.",
        "Pembahasan tidak membahas perilaku vortisitas tepat di pusat; titik itu dikecualikan.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 8.",
        "Menyimpulkan pusaran kuat dari vortisitas nol karena panahnya tampak berputar.",
        S2,
    ),
    s(
        "Aliran irrotasional dan penerapannya",
        "Pembaca mampu mengenali aliran irrotasional, lalu menjelaskan ciri gerak partikelnya.",
        ["Vortisitas nol di seluruh aliran", "Partikel yang tidak berputar pada dirinya", "Contoh aliran radial"],
        "Pada aliran irrotasional, partikel fluida bergerak tanpa berputar pada dirinya sendiri meskipun lintasannya melengkung. "
        "Ciri itu dipakai membedakan aliran potensial dari aliran berpusar.",
        "Pertama hitung curl medannya, lalu periksa hasilnya nol, kemudian jelaskan gerak partikelnya, misalnya aliran radial.",
        "Contoh: aliran radial ⟨x, y, 0⟩ bersifat irrotasional sehingga partikelnya tidak berputar pada dirinya. Latihan: periksa "
        "aliran ⟨2x, 2y, 0⟩.",
        "Pembahasan tidak membahas potensial kecepatan; pembahasannya ada pada cabang Mekanika Fluida.",
        "Subbab ini memakai Subbab A dan medan irrotasional Bab 7.",
        "Menganggap lintasan melengkung selalu berarti aliran berotasi.",
        S3,
    ),
    s(
        "Pemeriksaan model pusaran dengan curl",
        "Pembaca mampu memeriksa model pusaran, lalu menolak model yang tidak sesuai data vortisitas.",
        ["Data vortisitas sebagai pembanding", "Model yang cocok pada dua titik", "Contoh dua model pusaran"],
        "Model pusaran diperiksa dengan membandingkan vortisitas hitung dan vortisitas terukur pada dua titik. Model yang tidak "
        "cocok pada kedua titik ditolak.",
        "Pertama hitung vortisitas modelnya, lalu bandingkan dengan data, kemudian putuskan kesesuaiannya, misalnya dua model "
        "pusaran.",
        "Contoh: model berputar tegar cocok bila vortisitas terukur tetap, sedangkan model kebalikan jarak cocok bila vortisitas "
        "menurun. Latihan: pilih model untuk data vortisitas 2 pada r = 1 dan 0,5 pada r = 2.",
        "Pembahasan tidak membahas pencocokan dengan lebih dari dua titik data; contoh dibatasi dua titik.",
        "Subbab ini memakai Subbab A dan B serta Subbab A Bab 8.",
        "Memilih model hanya dari satu titik data, sehingga model lain yang juga cocok terabaikan.",
        S1,
    ),
    s(
        "Kasus batas: putaran yang tidak terdeteksi curl titik",
        "Pembaca mampu menjelaskan keterbatasan pembacaan curl, lalu memakai pengamatan pada wilayah lebih luas.",
        ["Curl nol pada pusaran yang berputar", "Pengamatan pada lintasan tertutup", "Contoh pusaran kebalikan jarak"],
        "Sebagian pusaran berputar mengelilingi pusatnya tetapi curl-nya nol di setiap titik di luar pusat. Keadaan itu hanya "
        "terdeteksi melalui pengamatan pada lintasan tertutup, bukan pada satu titik.",
        "Pertama hitung curl-nya, lalu periksa nilainya di luar pusat, kemudian gunakan pengamatan lintasan tertutup, misalnya "
        "pusaran kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol di luar pusat namun mengelilingi pusat dengan sirkulasi 2π. Latihan: jelaskan "
        "mengapa pengamatan titik tidak menangkapnya.",
        "Pembahasan tidak menghitung sirkulasi; perhitungannya ada pada Buku 24 Bab 5.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi curl.",
        "Menyimpulkan tidak ada pusaran hanya karena curl di satu titik nol.",
        S2,
    ),
)
