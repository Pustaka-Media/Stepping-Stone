# -*- coding: utf-8 -*-
"""bab26_c07.py — Bab 7 Buku 26: Bentuk Fluks Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk fluks."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bentuk normal."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Flux Form of Green's Theorem*."

BAB = bab(
    "Bentuk Fluks Teorema Green (Fluks Melalui Batas)",
    "Bab ini memakai bentuk normal teorema Green untuk menghitung aliran melalui batas wilayah.",
    "Tanpa fluks permukaan ruang; bentuk ruangnya menjadi teorema Gauss pada Buku 28.",
    s(
        "Pernyataan bentuk fluks",
        "Pembaca mampu menyatakan bentuk fluks, lalu menyebutkan integrannya.",
        ["Integral garis komponen normal", "Integran divergensi", "Contoh medan radial"],
        "Bentuk fluks menyatakan integral garis komponen normal medan sepanjang batas sama dengan integral ganda divergensinya di "
        "dalam wilayah. Integrannya jumlah turunan, bukan selisih.",
        "Pertama tentukan komponen normalnya, lalu hitung divergensinya, kemudian integralkan atas wilayah, misalnya medan radial.",
        "Contoh: medan ⟨x, y⟩ memberi fluks 2π keluar lingkaran satuan. Latihan: hitung fluks ⟨3x, 3y⟩ pada lingkaran berjari-jari 1.",
        "Pembahasan tidak membahas penurunan bentuk fluks dari bentuk sirkulasi; penurunannya hanya disarikan.",
        "Subbab ini memakai Subbab B Bab 2 dan divergensi Buku 23 Bab 2.",
        "Memakai selisih turunan sehingga hasilnya nol pada medan radial.",
        S1,
    ),
    s(
        "Komponen normal dan vektor singgung",
        "Pembaca mampu menyusun komponen normal, lalu menjelaskan asalnya dari vektor singgung.",
        ["Vektor singgung satuan", "Normal luar dari putaran singgung", "Contoh lingkaran"],
        "Komponen normal diperoleh dengan memutar vektor singgung satuan seperempat putaran ke arah luar. Pada lingkaran berpusat, "
        "normalnya sejajar vektor posisi.",
        "Pertama tentukan vektor singgungnya, lalu putar ke arah luar, kemudian susun komponen normalnya, misalnya lingkaran.",
        "Contoh: pada lingkaran satuan, vektor singgung berlawanan jarum jam memberi normal luar sejajar posisi. Latihan: tentukan "
        "normal luar pada persegi satuan.",
        "Pembahasan tidak membahas normal pada batas berlekuk tajam; bentuk itu dipecah pada titik sudutnya.",
        "Subbab ini memakai Subbab A dan vektor singgung Buku 21 Bab 6.",
        "Memutar vektor singgung ke arah dalam sehingga tandanya terbalik.",
        S2,
    ),
    s(
        "Fluks keluar dan fluks masuk",
        "Pembaca mampu menafsirkan tanda, lalu menentukan apakah aliran keluar atau masuk.",
        ["Tanda positif untuk aliran keluar", "Tanda negatif untuk aliran masuk", "Contoh medan menyusut"],
        "Fluks bertanda positif berarti aliran keluar wilayah, sedangkan tanda negatif berarti aliran masuk. Tanda itu dibaca dari "
        "divergensi yang menjadi integrannya.",
        "Pertama hitung divergensinya, lalu periksa tandanya, kemudian tafsirkan arah alirannya, misalnya medan menyusut.",
        "Contoh: medan ⟨−x, −y⟩ berdivergensi −2 sehingga fluksnya masuk sebesar 2π pada lingkaran satuan. Latihan: tafsirkan fluks "
        "medan ⟨−2x, −2y⟩.",
        "Pembahasan tidak membahas wilayah dengan sumber dan serapan bercampur; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan tafsir divergensi Buku 23 Bab 3.",
        "Membuang tanda negatif sehingga aliran masuk ditulis keluar.",
        S3,
    ),
    s(
        "Fluks pada wilayah bersegmen",
        "Pembaca mampu menghitung fluks, lalu menjumlahkan sumbangan tiap sisi.",
        ["Fluks per sisi bersegmen", "Penjumlahan aljabar sisi", "Contoh persegi satuan"],
        "Fluks pada wilayah bersegmen dihitung per sisi dengan komponen normal masing-masing. Hasil tiap sisi dijumlahkan secara "
        "aljabar.",
        "Pertama tentukan normal tiap sisinya, lalu hitung fluksnya, kemudian jumlahkan, misalnya persegi satuan.",
        "Contoh: medan ⟨x, y⟩ pada persegi satuan memberi fluks 2 dari keempat sisinya. Latihan: hitung fluks ⟨2x, 0⟩ pada persegi "
        "yang sama.",
        "Pembahasan tidak membahas sisi lengkung pada wilayah bersegmen; bentuk itu dipecah menjadi busur.",
        "Subbab ini memakai Subbab B dan batas bersegmen Bab 4.",
        "Memakai normal yang sama untuk semua sisi sehingga tandanya salah.",
        S1,
    ),
    s(
        "Kasus batas: fluks nol pada wilayah dengan aliran melintas",
        "Pembaca mampu menjelaskan hasil nol, lalu menunjuk aliran yang masuk dan keluar seimbang.",
        ["Aliran masuk sama dengan keluar", "Divergensi nol di dalam wilayah", "Contoh aliran seragam"],
        "Fluks batas dapat nol meski ada aliran melintas wilayah, karena aliran yang masuk sama dengan yang keluar. Keadaan itu "
        "ditandai divergensi nol di seluruh wilayah.",
        "Pertama hitung divergensinya, lalu periksa keseimbangan alirannya, kemudian tafsirkan hasilnya, misalnya aliran seragam.",
        "Contoh: aliran seragam ⟨1, 0⟩ memberi fluks nol pada persegi satuan. Latihan: periksa aliran seragam pada lingkaran satuan.",
        "Pembahasan tidak membahas aliran dengan divergensi nol setempat; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk fluks.",
        "Menyimpulkan tidak ada aliran karena fluksnya nol.",
        S2,
    ),
)
