# -*- coding: utf-8 -*-
"""bab26_c17.py — Bab 17 Buku 26: Persiapan Teorema Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 menuju Stokes."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 jembatan ke Stokes."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Preparing for Stokes' Theorem*."

BAB = bab(
    "Persiapan Teorema Stokes dari Sisi Dua Dimensi",
    "Bab ini menunjukkan pola yang akan diangkat teorema Stokes ke permukaan ruang.",
    "Tanpa pernyataan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.",
    s(
        "Pola Green yang diangkat ke permukaan",
        "Pembaca mampu menyebutkan pola, lalu menjelaskan perpindahan dari bidang ke permukaan.",
        ["Batas wilayah bidang", "Batas permukaan ruang", "Contoh bidang datar dalam ruang"],
        "Teorema Green menghubungkan batas wilayah bidang dengan integral luasnya, sedangkan teorema Stokes menghubungkan batas "
        "permukaan dengan integral curl atas permukaan itu. Polanya sama dengan wilayah yang dinaikkan dimensinya.",
        "Pertama kenali batasnya, lalu tentukan permukaannya, kemudian bandingkan pola kedua teorema, misalnya bidang datar dalam "
        "ruang.",
        "Contoh: segitiga pada bidang z = 0 memakai Green, sedangkan segitiga pada bidang miring memerlukan Stokes. Latihan: tentukan "
        "batas segitiga pada bidang x + y + z = 1.",
        "Pembahasan tidak membahas orientasi permukaan; aturannya ada pada Buku 27 Bab 3.",
        "Subbab ini memakai teorema Green Bab 1 dan permukaan parametrik Buku 21 Bab 6.",
        "Menganggap Green berlaku pada permukaan miring tanpa penyesuaian.",
        S1,
    ),
    s(
        "Batas tertutup pada bidang miring",
        "Pembaca mampu menyusun batas, lalu menjelaskan orientasinya terhadap permukaan.",
        ["Batas segitiga pada bidang miring", "Arah tempuh terhadap normal", "Contoh bidang x + y + z = 1"],
        "Batas permukaan miring ditempuh sehingga permukaan berada di sebelah kiri arah normalnya. Aturan itu memperluas orientasi "
        "positif pada bidang.",
        "Pertama tentukan normal permukaannya, lalu susun arah batasnya, kemudian hitung integralnya, misalnya bidang "
        "x + y + z = 1.",
        "Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memiliki batas berarah sesuai normal bidangnya. Latihan: tentukan arah "
        "batas untuk normal sebaliknya.",
        "Pembahasan tidak membahas permukaan dengan batas bercabang; contoh memakai segitiga.",
        "Subbab ini memakai Subbab A dan bidang datar Buku 22 Bab 4.",
        "Memilih arah batas yang menempatkan permukaan di kanan normalnya.",
        S2,
    ),
    s(
        "Komponen curl yang berperan pada bidang datar",
        "Pembaca mampu menghitung integran, lalu menjelaskan komponen curl yang dipakai.",
        ["Curl penuh pada permukaan miring", "Komponen normal pada bidang datar", "Contoh bidang miring"],
        "Pada permukaan miring, seluruh komponen curl berperan melalui hasil kali titik dengan normalnya. Pada bidang datar mendatar, "
        "hanya komponen tegak yang berperan seperti pada teorema Green.",
        "Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian hitung hasil kali titiknya, misalnya bidang miring.",
        "Contoh: pada bidang z = 0 hanya komponen z curl yang berperan. Latihan: tentukan komponen yang berperan pada bidang "
        "y = 0.",
        "Pembahasan tidak membahas permukaan lengkung; contoh memakai bidang datar.",
        "Subbab ini memakai curl Buku 23 Bab 6 dan normal permukaan Buku 21 Bab 6.",
        "Memakai hanya komponen z curl pada permukaan miring.",
        S3,
    ),
    s(
        "Mengapa luas permukaan menggantikan luas wilayah",
        "Pembaca mampu menjelaskan penggantian, lalu memakainya pada satu contoh.",
        ["Unsur luas permukaan", "Proyeksi pada bidang koordinat", "Contoh bidang miring dengan normal tetap"],
        "Pada teorema Stokes, unsur luas permukaan menggantikan unsur luas wilayah bidang. Unsur itu memuat faktor proyeksi yang "
        "bergantung arah normalnya.",
        "Pertama tentukan unsur luas permukaannya, lalu hitung integrannya, kemudian bandingkan dengan proyeksinya, misalnya bidang "
        "miring dengan normal tetap.",
        "Contoh: bidang dengan normal ⟨1, 1, 1⟩/√3 memiliki faktor proyeksi √3 terhadap bidang xy. Latihan: hitung faktor proyeksi "
        "untuk normal ⟨0, 0, 1⟩.",
        "Pembahasan tidak membahas unsur luas pada permukaan lengkung; bentuknya ada pada Buku 27 Bab 4.",
        "Subbab ini memakai Subbab C dan unsur luas Buku 21 Bab 6.",
        "Menghilangkan faktor proyeksi sehingga hasilnya terlalu kecil.",
        S1,
    ),
    s(
        "Kasus batas: permukaan yang tidak dapat diproyeksikan tunggal",
        "Pembaca mampu mengenali batas proyeksi, lalu memecah permukaannya.",
        ["Permukaan yang melipat", "Pemecahan menjadi bagian tunggal", "Contoh setengah bola"],
        "Permukaan yang melipat tidak dapat diproyeksikan tunggal ke bidang koordinat sehingga dipecah menjadi bagian yang masing-"
        "masing tunggal. Pemecahan itu menjaga agar parameternya tetap sah.",
        "Pertama periksa arah normalnya, lalu pecah permukaannya, kemudian hitung per bagian, misalnya setengah bola.",
        "Contoh: setengah bola dipecah menjadi dua bagian agar proyeksinya tunggal. Latihan: pecah permukaan berbentuk pelana menjadi "
        "dua bagian.",
        "Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.",
        "Subbab ini memakai Subbab D dan Subbab A sampai C serta menutup rangkaian persiapan.",
        "Memproyeksikan permukaan melipat sebagai satu bagian.",
        S2,
    ),
)
