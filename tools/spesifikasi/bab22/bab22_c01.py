# -*- coding: utf-8 -*-
"""bab22_c01.py — Bab 1 Buku 22: Vektor di Ruang."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 dan §12.3."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 vektor di ruang."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Vectors in Space*."

BAB = bab(
    "Vektor di Ruang: Komponen, Panjang, dan Vektor Satuan",
    "Bab ini menetapkan pembacaan komponen, panjang vektor, dan vektor satuan sebagai bahasa dasar seluruh buku.",
    "Tanpa hasil kali titik dan hasil kali vektor; keduanya dibahas pada Bab 2 dan Bab 3.",
    s(
        "Menuliskan vektor dengan tiga komponen",
        "Pembaca mampu menuliskan vektor dari satu titik ke titik lain, lalu membedakan vektor dengan titik.",
        ["Komponen sebagai selisih koordinat", "Vektor posisi dari titik asal", "Contoh vektor dari (3, −1, 2) ke (5, 0, −4)"],
        "Vektor ditulis ⟨a, b, c⟩ dengan a, b, c berupa bilangan real, sedangkan titik ditulis (x, y, z). Vektor dari titik A "
        "ke titik B berkomponen B dikurangi A.",
        "Pertama kurangkan koordinat ujung dengan koordinat pangkal, lalu tuliskan dalam kurung siku, kemudian periksa tandanya "
        "satu per satu, misalnya vektor dari (3, −1, 2) ke (5, 0, −4).",
        "Contoh: vektor dari (3, −1, 2) ke (5, 0, −4) adalah ⟨2, 1, −6⟩. Latihan: tuliskan vektor dari (0, 4, 1) ke (−2, 4, 7).",
        "Pembahasan tidak memakai vektor berdimensi lebih dari tiga; ruang yang dipakai adalah bidang dan ruang tiga dimensi.",
        "Subbab ini melanjutkan koordinat ruang Buku 15 Bab 2 dan menjadi bahan Bab 2 serta Bab 3.",
        "Mengurangkan koordinat pangkal dengan ujung, sehingga seluruh tanda komponen terbalik.",
        S1,
    ),
    s(
        "Panjang vektor dan jarak dua titik",
        "Pembaca mampu menghitung panjang vektor, lalu memakainya untuk mengukur jarak dua titik.",
        ["Akar jumlah kuadrat komponen", "Jarak sebagai panjang selisih vektor", "Contoh ⟨2, 1, −6⟩ berpanjang 41^½"],
        "Panjang vektor ‖v‖ adalah akar dari jumlah kuadrat komponennya. Jarak dua titik sama dengan panjang vektor selisih "
        "keduanya.",
        "Pertama kuadratkan setiap komponen, lalu jumlahkan, kemudian tarik akarnya, misalnya pada ⟨2, 1, −6⟩.",
        "Contoh: ‖⟨2, 1, −6⟩‖ = √(4 + 1 + 36) = √41 ≈ 6,40. Latihan: hitung jarak (1, 2, 2) ke (4, 6, 2).",
        "Pembahasan tidak membahas ruang berdimensi n; panjang hanya dihitung untuk vektor dua dan tiga komponen.",
        "Subbab ini memakai rumus jarak Buku 15 Bab 2 dan komponen Subbab A.",
        "Menjumlahkan komponen tanpa menguadratkannya, sehingga panjangnya bisa lebih kecil dari komponen terbesar.",
        S2,
    ),
    s(
        "Vektor satuan dan arah",
        "Pembaca mampu membentuk vektor satuan, lalu menafsirkan arah yang diwakilinya.",
        ["Pembagian vektor dengan panjangnya", "Vektor satuan baku i, j, k", "Contoh arah ⟨3, 0, 4⟩"],
        "Vektor satuan memiliki panjang satu dan ditulis v/‖v‖ untuk v bukan vektor nol. Vektor satuan mewakili arah tanpa "
        "membawa besar.",
        "Pertama hitung panjangnya, lalu bagi setiap komponennya, kemudian periksa panjang hasilnya sama dengan satu, misalnya "
        "⟨3, 0, 4⟩.",
        "Contoh: vektor satuan searah ⟨3, 0, 4⟩ adalah ⟨0,6; 0; 0,8⟩ karena panjangnya 5. Latihan: bentuk vektor satuan dari "
        "⟨1, −2, 2⟩.",
        "Pembahasan tidak membahas normalisasi vektor nol; vektor nol tidak memiliki arah sehingga tidak dapat dinormalkan.",
        "Subbab ini memakai Subbab B dan vektor basis Buku 15 Bab 3.",
        "Membagi hanya sebagian komponen, sehingga panjang vektor hasilnya tidak sama dengan satu.",
        S3,
    ),
    s(
        "Penjumlahan dan kelipatan skalar secara komponen",
        "Pembaca mampu menjumlahkan vektor dan mengalikannya dengan skalar, lalu menafsirkan hasilnya secara geometris.",
        ["Penjumlahan komponen sejajar", "Kelipatan skalar dan pembalikan arah", "Contoh 2u − 3v"],
        "Penjumlahan vektor dijalankan komponen demi komponen, begitu pula kelipatan skalar. Kelipatan negatif membalik arah "
        "vektornya.",
        "Pertama kalikan tiap vektor dengan skalarnya, lalu jumlahkan komponen yang sejenis, kemudian periksa arah hasilnya, "
        "misalnya 2u − 3v.",
        "Contoh: untuk u = ⟨1, 2, 0⟩ dan v = ⟨0, 1, −1⟩ diperoleh 2u − 3v = ⟨2, 1, 3⟩. Latihan: hitung 3u + v untuk vektor yang "
        "sama.",
        "Pembahasan tidak membahas ruang vektor abstrak; operasi dibatasi pada vektor berkomponen real di bidang dan ruang.",
        "Subbab ini memakai Subbab A dan operasi aljabar Buku 01 Bab 2.",
        "Menjumlahkan komponen silang, misalnya komponen x vektor pertama dengan komponen y vektor kedua.",
        S1,
    ),
    s(
        "Penulisan dengan vektor basis",
        "Pembaca mampu berpindah antara kurung siku dan penulisan i, j, k, lalu memilih bentuk yang lebih ringkas.",
        ["Kesetaraan ⟨a, b, c⟩ dengan a i + b j + c k", "Keuntungan tiap bentuk penulisan", "Contoh konversi dua arah"],
        "Vektor basis i, j, k berturut-turut menunjuk arah sumbu x, y, dan z. Penulisan a i + b j + c k setara dengan ⟨a, b, c⟩.",
        "Pertama baca koefisien setiap basis, lalu susun dalam kurung siku, kemudian periksa urutan komponennya, misalnya "
        "konversi dua arah.",
        "Contoh: 2i − j + 5k setara dengan ⟨2, −1, 5⟩. Latihan: tuliskan ⟨0, 7, −2⟩ dalam bentuk basis.",
        "Pembahasan tidak memakai basis miring; basis yang dipakai selalu ortonormal baku.",
        "Subbab ini memakai Subbab A dan vektor basis Buku 15 Bab 3.",
        "Menukar urutan j dan k, sehingga komponen y dan z bertukar tempat.",
        S2,
    ),
    s(
        "Kasus batas: vektor nol dan ketiadaan arah",
        "Pembaca mampu menangani vektor nol, lalu menjelaskan mengapa arahnya tidak terdefinisi.",
        ["Komponen nol seluruhnya", "Panjang nol dan vektor satuan yang gagal", "Contoh selisih titik yang sama"],
        "Vektor nol berkomponen ⟨0, 0, 0⟩ dan berpanjang nol. Karena panjangnya nol, vektor ini tidak memiliki vektor satuan "
        "maupun arah.",
        "Pertama periksa apakah semua komponennya nol, lalu hentikan penormalan, kemudian tafsirkan hasilnya sebagai tiadanya "
        "perpindahan, misalnya selisih titik yang sama.",
        "Contoh: selisih (2, 3, 4) dengan dirinya sendiri adalah vektor nol sehingga tidak dapat dinormalkan. Latihan: periksa "
        "apakah ⟨0, 0, 0⟩ sejajar dengan ⟨1, 0, 0⟩.",
        "Pembahasan tidak membahas pembagian dengan nol sebagai limit; kasus itu hanya dinyatakan tidak terdefinisi.",
        "Subbab ini memakai Subbab B dan C serta menutup rangkaian dasar vektor.",
        "Menuliskan vektor satuan vektor nol sebagai ⟨0, 0, 0⟩, padahal hasil itu tidak sah.",
        S3,
    ),
)
