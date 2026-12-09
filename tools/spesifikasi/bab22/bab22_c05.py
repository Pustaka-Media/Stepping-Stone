# -*- coding: utf-8 -*-
"""bab22_c05.py — Bab 5 Buku 22: Pengantar Medan Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 medan vektor."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 medan vektor."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Vector Fields*, bagian definisi."

BAB = bab(
    "Pengantar Medan Vektor: Definisi dan Tafsir Laju",
    "Bab ini mendefinisikan medan vektor sebagai pemetaan titik ke vektor beserta tafsir laju atau kekuatannya.",
    "Tanpa divergensi dan curl; kedua operator itu dibahas pada Buku 23.",
    s(
        "Medan vektor sebagai pemetaan titik ke vektor",
        "Pembaca mampu menuliskan medan vektor, lalu menyebutkan daerah asal dan daerah hasilnya.",
        ["F(x, y) = P i + Q j", "Daerah asal berupa himpunan titik", "Contoh F = ⟨−y, x⟩"],
        "Medan vektor pada bidang adalah fungsi yang memasangkan setiap titik (x, y) dengan vektor F(x, y). Pada ruang, medan "
        "serupa memasangkan setiap titik dengan vektor tiga komponen.",
        "Pertama tentukan banyaknya komponen medan, lalu tuliskan fungsi setiap komponennya, kemudian tentukan daerah asalnya, "
        "misalnya F = ⟨−y, x⟩.",
        "Contoh: F(x, y) = ⟨−y, x⟩ memasangkan titik (1, 0) dengan vektor ⟨0, 1⟩. Latihan: tentukan F(0, 2) untuk medan yang "
        "sama.",
        "Pembahasan tidak membahas medan pada lipatan lengkung; daerah asal selalu himpunan bagian bidang atau ruang.",
        "Subbab ini memakai fungsi dua peubah Buku 15 Bab 1 dan vektor Bab 22 Bab 1.",
        "Menukar peran titik dan vektor, sehingga medan dibaca sebagai satu vektor tunggal.",
        S1,
    ),
    s(
        "Komponen medan dan penulisan matriks Jacobi",
        "Pembaca mampu memisahkan komponen medan, lalu menyusun tabel nilai untuk beberapa titik.",
        ["Dua atau tiga fungsi komponen", "Tabel nilai medan pada kisi titik", "Contoh F = ⟨x + y, x − y⟩"],
        "Setiap komponen medan adalah fungsi skalar tersendiri. Tabel nilai pada kisi titik membantu membaca pola medan sebelum "
        "digambar.",
        "Pertama pilih beberapa titik pada kisi, lalu hitung kedua komponennya, kemudian susun tabelnya, misalnya "
        "F = ⟨x + y, x − y⟩.",
        "Contoh: F = ⟨x + y, x − y⟩ pada titik (1, 0) memberi ⟨1, 1⟩ dan pada (0, 1) memberi ⟨1, −1⟩. Latihan: lengkapi tabel "
        "pada titik (−1, 0) dan (0, −1).",
        "Pembahasan tidak membahas medan dengan komponen yang tidak kontinu; komponen selalu dianggap kontinu pada contoh.",
        "Subbab ini memakai Subbab A dan fungsi linear Buku 01 Bab 5.",
        "Menghitung hanya satu komponen lalu menganggap komponen lainnya nol.",
        S2,
    ),
    s(
        "Tafsir laju dan kekuatan medan",
        "Pembaca mampu menafsirkan besar medan, lalu menghubungkannya dengan laju aliran pada titik itu.",
        ["Besar vektor sebagai kekuatan", "Arah vektor sebagai arah aliran", "Contoh medan kecepatan air"],
        "Pada medan kecepatan, besar vektor menyatakan laju aliran dan arahnya menyatakan arah gerak. Pada medan gaya, besar "
        "vektor menyatakan kekuatan gaya.",
        "Pertama hitung besar vektornya, lalu tentukan arahnya, kemudian tafsirkan besaran fisisnya, misalnya medan kecepatan "
        "air.",
        "Contoh: medan F = ⟨2x, 0⟩ pada titik (1, 3) menyatakan laju 2 satuan ke arah sumbu x. Latihan: tafsirkan F = ⟨0, −4⟩ "
        "pada titik (2, 2).",
        "Pembahasan tidak membahas satuan fisis secara rinci; satuan mengikuti soal yang dipakai.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Menafsirkan besar medan sebagai besar perpindahan, padahal satuannya berbeda.",
        S3,
    ),
    s(
        "Gradien sebagai contoh medan vektor",
        "Pembaca mampu membentuk medan gradien, lalu menjelaskan arah kenaikan terbesarnya.",
        ["Medan gradien dari fungsi skalar", "Arah kenaikan terbesar", "Contoh f = x² + y²"],
        "Gradien fungsi skalar menghasilkan medan vektor yang menunjuk arah kenaikan terbesar fungsi itu. Medan gradien menjadi "
        "contoh medan yang seluruhnya berasal dari satu fungsi skalar.",
        "Pertama hitung kedua turunan parsialnya, lalu susun vektornya, kemudian tafsirkan arahnya, misalnya f = x² + y².",
        "Contoh: f = x² + y² memiliki medan gradien ⟨2x, 2y⟩ yang menjauhi titik asal. Latihan: bentuk medan gradien f = x y.",
        "Pembahasan tidak membahas hubungan gradien dengan medan konservatif secara rinci; hubungan itu ada pada Buku 25.",
        "Subbab ini memakai gradien Buku 17 Bab 2 dan Subbab A.",
        "Menukar tanda gradien sehingga arahnya menunjuk penurunan, bukan kenaikan.",
        S1,
    ),
    s(
        "Kasus batas: medan yang bergantung satu peubah saja",
        "Pembaca mampu menangani medan satu peubah, lalu menjelaskan pola yang tetap pada arah tertentu.",
        ["Medan yang hanya bergantung x", "Pola berulang pada arah y", "Contoh F = ⟨0, x⟩"],
        "Sebagian medan hanya bergantung pada satu peubah sehingga polanya berulang pada arah peubah lain. Keadaan itu "
        "dikenali dari komponen yang tidak memuat peubah tersebut.",
        "Pertama periksa peubah pada tiap komponennya, lalu tentukan arah pola berulangnya, kemudian gambar potongannya, misalnya "
        "F = ⟨0, x⟩.",
        "Contoh: F = ⟨0, x⟩ berulang pada arah y karena komponennya hanya memuat x. Latihan: periksa pola berulang F = ⟨0, y²⟩.",
        "Pembahasan tidak membahas medan dengan periode spasial; pola berulang di sini hanya akibat ketiadaan satu peubah.",
        "Subbab ini memakai Subbab B dan C serta menutup pengantar medan.",
        "Menganggap medan yang hanya bergantung x selalu seragam, padahal arahnya dapat berubah terhadap x.",
        S2,
    ),
)
