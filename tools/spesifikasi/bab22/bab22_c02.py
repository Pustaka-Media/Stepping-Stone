# -*- coding: utf-8 -*-
"""bab22_c02.py — Bab 2 Buku 22: Hasil Kali Titik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 hasil kali titik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 hasil kali titik dan proyeksi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Dot Products*."

BAB = bab(
    "Hasil Kali Titik dan Sudut Antar Vektor",
    "Bab ini menghitung hasil kali titik beserta makna proyeksi dan sudut yang menyertainya.",
    "Tanpa hasil kali vektor; luas dan arah tegak lurus dibahas pada Bab 3.",
    s(
        "Definisi hasil kali titik melalui komponen",
        "Pembaca mampu menghitung hasil kali titik, lalu menunjukkan bahwa hasilnya berupa skalar.",
        ["Jumlah hasil kali komponen sejenis", "Hasil berupa bilangan, bukan vektor", "Contoh ⟨1, 2, 3⟩·⟨4, −1, 0⟩"],
        "Hasil kali titik u·v adalah jumlah hasil kali komponen sejenisnya. Hasilnya skalar sehingga tidak memiliki arah.",
        "Pertama kalikan komponen yang sejenis, lalu jumlahkan ketiga hasilnya, kemudian periksa tandanya, misalnya "
        "⟨1, 2, 3⟩·⟨4, −1, 0⟩.",
        "Contoh: ⟨1, 2, 3⟩·⟨4, −1, 0⟩ = 4 − 2 + 0 = 2. Latihan: hitung ⟨2, 0, −1⟩·⟨−3, 5, 4⟩.",
        "Pembahasan tidak membahas hasil kali titik pada ruang berdimensi n; contoh dibatasi tiga komponen.",
        "Subbab ini memakai komponen Bab 1 dan menjadi bahan Subbab B serta Bab 3.",
        "Menuliskan hasilnya sebagai vektor, padahal hasil kali titik selalu berupa bilangan.",
        S1,
    ),
    s(
        "Sudut antara dua vektor",
        "Pembaca mampu menghitung sudut dua vektor, lalu menafsirkan hasil lancip atau tumpulnya.",
        ["Rumus kosinus sudut", "Selang sudut 0 sampai π", "Contoh sudut ⟨1, 0, 0⟩ dan ⟨0, 1, 1⟩"],
        "Kosinus sudut antara dua vektor sama dengan hasil kali titiknya dibagi hasil kali panjangnya. Sudut yang diperoleh "
        "selalu berada pada selang 0 sampai π.",
        "Pertama hitung hasil kali titiknya, lalu hitung kedua panjangnya, kemudian bagi dan ambil arkkosinusnya, misalnya "
        "⟨1, 0, 0⟩ dan ⟨0, 1, 1⟩.",
        "Contoh: sudut ⟨1, 0, 0⟩ dengan ⟨0, 1, 1⟩ adalah 90° karena hasil kali titiknya nol. Latihan: hitung sudut ⟨1, 1, 0⟩ "
        "dengan ⟨1, 0, 0⟩.",
        "Pembahasan tidak membahas sudut berorientasi; sudut yang dipakai selalu sudut terkecil antara dua vektor.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Lupa membagi dengan hasil kali panjang, sehingga kosinusnya lebih besar dari satu.",
        S2,
    ),
    s(
        "Proyeksi skalar dan vektor",
        "Pembaca mampu menghitung proyeksi, lalu membedakan proyeksi skalar dengan vektor proyeksinya.",
        ["Proyeksi skalar u pada v", "Vektor proyeksi sebagai kelipatan vektor satuan", "Contoh proyeksi ⟨3, 4⟩ pada ⟨1, 0⟩"],
        "Proyeksi skalar adalah panjang bayangan u pada arah v, sedangkan vektor proyeksinya berarah sama dengan v. Keduanya "
        "berbeda karena satu berupa bilangan dan satu berupa vektor.",
        "Pertama hitung hasil kali titiknya, lalu bagi dengan panjang v, kemudian kalikan dengan vektor satuan v untuk bentuk "
        "vektornya, misalnya ⟨3, 4⟩ pada ⟨1, 0⟩.",
        "Contoh: proyeksi ⟨3, 4⟩ pada ⟨1, 0⟩ bervektor ⟨3, 0⟩ dan proyeksi skalarnya 3. Latihan: hitung proyeksi ⟨2, 5⟩ pada "
        "⟨0, 1⟩.",
        "Pembahasan tidak membahas proyeksi ortogonal pada bidang lengkung; proyeksi di sini selalu pada garis lurus.",
        "Subbab ini memakai Subbab A dan B serta vektor satuan Bab 1.",
        "Menukar peran vektor yang diproyeksikan, sehingga hasilnya bersandar pada arah yang salah.",
        S3,
    ),
    s(
        "Uji tegak lurus dan kerja gaya tetap",
        "Pembaca mampu memakai hasil kali titik sebagai uji tegak lurus, lalu menghitung kerja gaya tetap.",
        ["Syarat tegak lurus u·v = 0", "Kerja sebagai hasil kali titik gaya dan perpindahan", "Contoh kerja 6 joule"],
        "Dua vektor tegak lurus tepat ketika hasil kali titiknya nol. Kerja gaya tetap sepanjang perpindahan lurus dihitung "
        "sebagai hasil kali titik keduanya.",
        "Pertama hitung hasil kali titiknya, lalu tafsirkan nol sebagai tegak lurus, kemudian hitung kerja bila gayanya tetap, "
        "misalnya gaya ⟨2, 3, 0⟩ pada perpindahan ⟨4, 0, 1⟩.",
        "Contoh: gaya ⟨2, 3, 0⟩ newton pada perpindahan ⟨4, 0, 1⟩ meter menghasilkan kerja 8 joule. Latihan: hitung kerja gaya "
        "⟨1, −1, 2⟩ pada perpindahan ⟨3, 1, 0⟩.",
        "Pembahasan tidak membahas kerja gaya berubah; gaya berubah memerlukan integral garis pada Buku 24.",
        "Subbab ini memakai Subbab A dan tafsir kerja Buku 14 Bab 1.",
        "Menganggap kerja selalu hasil kali panjang gaya dengan panjang perpindahan, sehingga sudutnya terlewat.",
        S1,
    ),
    s(
        "Kasus batas: hasil kali titik negatif",
        "Pembaca mampu menafsirkan hasil kali titik negatif, lalu menjelaskan sudut tumpul yang menyertainya.",
        ["Tanda hasil kali titik dan jenis sudut", "Hubungan dengan proyeksi berlawanan arah", "Contoh sudut 120°"],
        "Hasil kali titik negatif menandakan sudut tumpul, sedangkan hasil kali titik positif menandakan sudut lancip. Pada "
        "sudut 90° hasilnya nol.",
        "Pertama hitung hasil kali titiknya, lalu bandingkan tandanya dengan nol, kemudian simpulkan jenis sudutnya, misalnya "
        "sudut 120°.",
        "Contoh: vektor ⟨1, 0⟩ dengan ⟨−1, √3⟩ membentuk sudut 120° sehingga hasil kali titiknya negatif, yaitu −1. Latihan: "
        "tentukan jenis sudut ⟨2, 0⟩ dengan ⟨−1, 1⟩.",
        "Pembahasan tidak membahas sudut lancip dan tumpul pada ruang berdimensi lebih dari tiga; contoh dibatasi bidang.",
        "Subbab ini memakai Subbab B dan D serta menutup rangkaian hasil kali titik.",
        "Membuang tanda negatif karena menganggap hasil kali titik selalu menyatakan panjang.",
        S2,
    ),
)
