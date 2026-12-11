# -*- coding: utf-8 -*-
"""bab22_c09.py — Bab 9 Buku 22: Aritmetika Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 operasi medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 operasi medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Arithmetic of Vector Fields*."

BAB = bab(
    "Aritmetika Medan: Jumlah, Kelipatan, dan Hasil Kali",
    "Bab ini menjalankan operasi medan titik per titik: penjumlahan, skalar, hasil kali titik, dan hasil kali vektor.",
    "Tanpa turunan dan integral medan; kedua operasi itu dibahas pada Buku 23 dan Buku 24.",
    s(
        "Penjumlahan dan pengurangan medan",
        "Pembaca mampu menjumlahkan dua medan, lalu menafsirkan hasilnya sebagai medan gabungan.",
        ["Penjumlahan komponen sejenis di setiap titik", "Medan gabungan dari dua sumber", "Contoh F + G"],
        "Penjumlahan medan dijalankan komponen demi komponen pada setiap titik. Hasilnya dapat ditafsirkan sebagai medan "
        "gabungan dari dua sumber yang bekerja bersamaan.",
        "Pertama jumlahkan komponen pertama, lalu komponen kedua, kemudian susun medan hasilnya, misalnya F = ⟨x, 0⟩ dan "
        "G = ⟨0, y⟩.",
        "Contoh: F = ⟨x, 0⟩ ditambah G = ⟨0, y⟩ memberi ⟨x, y⟩. Latihan: hitung F − G untuk kedua medan itu.",
        "Pembahasan tidak membahas superposisi fisis yang memerlukan syarat linearitas; operasinya hanya aljabar.",
        "Subbab ini memakai penjumlahan vektor Bab 1 dan komponen medan Bab 5.",
        "Menjumlahkan komponen silang, sehingga medan hasilnya bukan gabungan kedua sumber.",
        S1,
    ),
    s(
        "Perkalian medan dengan fungsi skalar",
        "Pembaca mampu mengalikan medan dengan fungsi skalar, lalu menjelaskan perubahan besarnya.",
        ["Pengalian komponen dengan fungsi skalar", "Perubahan besar tanpa perubahan arah", "Contoh 2x F"],
        "Perkalian medan dengan fungsi skalar mengubah besar vektornya di setiap titik tanpa mengubah arah bila fungsinya positif. "
        "Fungsi negatif membalik arah medannya.",
        "Pertama hitung fungsi skalarnya pada tiap titik, lalu kalikan setiap komponennya, kemudian periksa perubahan arahnya, "
        "misalnya 2x F untuk F = ⟨1, 0⟩.",
        "Contoh: 2x F untuk F = ⟨1, 0⟩ memberi ⟨2x, 0⟩ yang arahnya berbalik pada x negatif. Latihan: hitung (1 + y) F untuk "
        "medan yang sama.",
        "Pembahasan tidak membahas perkalian dua medan secara umum; operasi dibatasi pada fungsi skalar pengali.",
        "Subbab ini memakai Subbab A dan perkalian skalar Bab 1.",
        "Mengalikan hanya satu komponen, sehingga arah medannya berubah tanpa disadari.",
        S2,
    ),
    s(
        "Hasil kali titik dua medan",
        "Pembaca mampu menghitung hasil kali titik dua medan, lalu menafsirkan hasilnya sebagai medan skalar.",
        ["Hasil berupa fungsi skalar", "Kesejajaran medan di setiap titik", "Contoh F · G"],
        "Hasil kali titik dua medan menghasilkan fungsi skalar, bukan medan vektor. Nilainya nol di titik tempat kedua medan tegak "
        "lurus.",
        "Pertama kalikan komponen sejenisnya, lalu jumlahkan, kemudian periksa titik tempat hasilnya nol, misalnya F = ⟨x, 0⟩ dan "
        "G = ⟨0, y⟩.",
        "Contoh: F = ⟨x, 0⟩ dan G = ⟨0, y⟩ memberi F·G = 0 di seluruh bidang. Latihan: hitung F·G untuk F = ⟨x, y⟩ dan "
        "G = ⟨1, 1⟩.",
        "Pembahasan tidak membahas hasil kali dalam berbobot; hasil kali titik memakai bobot satu.",
        "Subbab ini memakai hasil kali titik Bab 2 dan Subbab A.",
        "Menuliskan hasilnya sebagai medan vektor, sehingga operasi lanjutannya salah.",
        S3,
    ),
    s(
        "Hasil kali vektor dua medan",
        "Pembaca mampu menghitung hasil kali vektor dua medan, lalu memeriksa arah hasilnya.",
        ["Hasil berupa medan vektor", "Arah tegak lurus kedua medan", "Contoh F × G"],
        "Hasil kali vektor dua medan menghasilkan medan vektor yang tegak lurus kedua medan asalnya di setiap titik. Hasilnya "
        "dapat lenyap di titik tempat keduanya sejajar.",
        "Pertama hitung hasil kali vektornya, lalu periksa ketegaklurusannya, kemudian cari titik tempat hasilnya lenyap, misalnya "
        "F = ⟨x, 0, 0⟩ dan G = ⟨0, y, 0⟩.",
        "Contoh: F = ⟨x, 0, 0⟩ dan G = ⟨0, y, 0⟩ memberi F × G = ⟨0, 0, x y⟩. Latihan: hitung G × F dan bandingkan tandanya.",
        "Pembahasan tidak membahas hasil kali vektor pada medan berdimensi lebih dari tiga; contoh dibatasi ruang tiga dimensi.",
        "Subbab ini memakai hasil kali vektor Bab 3 dan Subbab A.",
        "Menukar urutan operan tanpa membalik tanda hasilnya.",
        S1,
    ),
    s(
        "Kasus batas: medan yang lenyap pada sebagian wilayah",
        "Pembaca mampu menangani medan yang lenyap di sebagian wilayah, lalu menjelaskan hasil operasinya.",
        ["Titik dan garis tempat medan lenyap", "Hasil operasi pada wilayah lenyap", "Contoh F = ⟨x, 0⟩ pada sumbu y"],
        "Pada wilayah tempat salah satu medan lenyap, hasil penjumlahan sama dengan medan lainnya dan hasil kali titiknya nol. "
        "Keadaan itu mempermudah pemeriksaan hasil hitung.",
        "Pertama cari wilayah tempat medan lenyap, lalu hitung operasinya di sana, kemudian bandingkan dengan di luar wilayah itu, "
        "misalnya F = ⟨x, 0⟩ pada sumbu y.",
        "Contoh: F = ⟨x, 0⟩ lenyap pada sumbu y sehingga F·G = 0 di sana untuk medan G apa pun. Latihan: periksa F × G pada sumbu "
        "y untuk G = ⟨1, 1, 0⟩.",
        "Pembahasan tidak membahas medan yang lenyap pada himpunan tak terbatas; contoh dibatasi garis dan titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup aritmetika medan.",
        "Menganggap hasil operasi selalu lenyap di seluruh wilayah karena lenyap di satu garis.",
        S2,
    ),
)
