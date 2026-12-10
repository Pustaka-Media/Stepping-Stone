# -*- coding: utf-8 -*-
"""bab22_c07.py — Bab 7 Buku 22: Memvisualisasikan Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 sketsa medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 panah medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Sketching Vector Fields*."

BAB = bab(
    "Memvisualisasikan Medan: Arah, Panah, dan Garis Alir",
    "Bab ini melukis medan melalui panah vektor dan mengenali garis alir yang menyusuri arah medan.",
    "Tanpa penyelesaian persamaan diferensial garis alir; bentuk garis alir hanya dikenali secara grafik.",
    s(
        "Panah medan pada kisi titik",
        "Pembaca mampu memilih kisi titik, lalu melukis panah medan pada kisi itu.",
        ["Kisi persegi berjarak tetap", "Panjang panah mewakili besar medan", "Contoh kisi 3 × 3 pada F = ⟨x, y⟩"],
        "Panah medan dilukis pada kisi titik berjarak tetap. Panjang panah mewakili besar medan dan ujungnya menunjuk arah "
        "medan.",
        "Pertama pilih kisi dengan jarak tetap, lalu hitung vektor pada tiap titik, kemudian gambar panahnya dengan skala tetap, "
        "misalnya F = ⟨x, y⟩ pada kisi 3 × 3.",
        "Contoh: F = ⟨x, y⟩ pada kisi berjarak 1 memberi panah berpanjang 1 pada jarak 1 dari titik asal. Latihan: gambar medan "
        "itu pada kisi berjarak 2.",
        "Pembahasan tidak membahas penskalaan panah yang dinormalkan; panjang panah selalu mewakili besar medan sebenarnya.",
        "Subbab ini memakai komponen medan Bab 5 dan panjang vektor Bab 1.",
        "Menormalkan semua panah sehingga besar medan yang berbeda tampak sama.",
        S1,
    ),
    s(
        "Garis alir dan arah penyusuran",
        "Pembaca mampu mengenali garis alir, lalu menjelaskan hubungannya dengan panah medan.",
        ["Kurva yang menyinggung medan di setiap titik", "Arah penyusuran mengikuti panah", "Contoh garis alir medan radial"],
        "Garis alir adalah kurva yang di setiap titiknya menyinggung vektor medan. Arah penyusurannya mengikuti arah panah pada "
        "titik itu.",
        "Pertama pilih satu titik awal, lalu ikuti arah panahnya, kemudian sambungkan menjadi kurva halus, misalnya medan radial.",
        "Contoh: medan radial ⟨x, y⟩ memiliki garis alir berupa garis lurus dari titik asal. Latihan: tentukan bentuk garis alir "
        "medan ⟨−y, x⟩.",
        "Pembahasan tidak membahas penyelesaian persamaan diferensial garis alir; bentuknya dikenali dari pola panah.",
        "Subbab ini memakai Subbab A dan kurva parametrik Buku 21 Bab 1.",
        "Menggambar garis alir tegak lurus panah, sehingga arahnya tidak sesuai medan.",
        S2,
    ),
    s(
        "Medan berputar dan pusatannya",
        "Pembaca mampu menggambar medan berputar, lalu menentukan pusat putarannya.",
        ["Pola melingkar mengelilingi satu titik", "Pusat putaran dari titik tempat medan lenyap", "Contoh F = ⟨−y, x⟩"],
        "Medan berputar melingkari satu titik pusat tempat vektornya lenyap. Arah putarannya ditentukan tanda komponen medan.",
        "Pertama cari titik tempat medan lenyap, lalu gambar beberapa lingkaran, kemudian tentukan arah putarnya, misalnya "
        "F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ berputar berlawanan arah jarum jam mengelilingi titik asal. Latihan: tentukan arah putar F = ⟨y, −x⟩.",
        "Pembahasan tidak membahas vortisitas secara kuantitatif; besaran itu dihitung dengan curl pada Buku 23.",
        "Subbab ini memakai Subbab B dan medan sirkular Bab 13.",
        "Menentukan pusat putaran dari titik yang bukan tempat medan lenyap.",
        S3,
    ),
    s(
        "Skala dan kerapatan panah",
        "Pembaca mampu memilih skala panah, lalu menjelaskan pengaruh kerapatan panah pada keterbacaan gambar.",
        ["Skala panjang panah", "Kerapatan kisi dan keterbacaan", "Contoh medan dengan besar berubah cepat"],
        "Skala panah ditentukan agar panah terbesar masih muat pada gambar. Kerapatan kisi yang terlalu tinggi membuat panah "
        "saling menutupi.",
        "Pertama cari besar medan terbesar pada kisi, lalu tentukan skala, kemudian atur jarak kisi, misalnya medan yang besarnya "
        "berubah cepat.",
        "Contoh: medan ⟨x, y⟩ pada kisi berjarak 0,5 menghasilkan panah terpanjang 3 satuan sehingga perlu skala 1:3. Latihan: "
        "tentukan skala untuk medan ⟨2x, 2y⟩ pada kisi berjarak 1.",
        "Pembahasan tidak membahas gambar berskala logaritma; skala yang dipakai selalu linear.",
        "Subbab ini memakai Subbab A dan perbandingan Buku 01 Bab 3.",
        "Memakai skala berbeda pada setiap titik, sehingga perbandingan besar medan tidak terbaca.",
        S1,
    ),
    s(
        "Kasus batas: medan dengan panah yang tidak berskala",
        "Pembaca mampu mengenali gambar medan yang menyesatkan, lalu memperbaikinya.",
        ["Panah yang dinormalkan tanpa keterangan", "Kontradiksi panjang panah dengan nilai medan", "Contoh medan berkekuatan besar di dekat asal"],
        "Gambar medan yang menormalkan semua panah menghilangkan informasi besar medan. Gambar seperti itu perlu diberi "
        "keterangan bahwa hanya arah yang ditampilkan.",
        "Pertama periksa keterangan gambar, lalu hitung besar medan pada dua titik, kemudian bandingkan panjang panahnya, misalnya "
        "medan yang kuat di dekat titik asal.",
        "Contoh: medan ⟨1/x, 0⟩ memiliki besar tak hingga di dekat x = 0 sehingga panahnya harus dipotong. Latihan: periksa gambar "
        "medan ⟨1/(1 + r²)⟩ di dekat titik asal.",
        "Pembahasan tidak membahas singularitas medan secara rinci; kasus itu hanya dicatat sebagai batas gambar.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian visualisasi.",
        "Menyimpulkan besar medan dari panjang panah pada gambar yang dinormalkan.",
        S2,
    ),
)
