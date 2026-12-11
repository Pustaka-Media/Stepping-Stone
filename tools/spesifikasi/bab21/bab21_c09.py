# -*- coding: utf-8 -*-
"""bab21_c09.py — Bab 9 Buku 21: Luas Permukaan melalui Integral Permukaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.6 luas permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 luas permukaan parametrik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Surface Area*."

BAB = bab(
    "Luas Permukaan melalui Integral Permukaan",
    "Bab ini menghitung luas permukaan parametrik dari norma hasil kali silang dua vektor singgungnya, yaitu "
    "integral ‖r_u × r_v‖ du dv, di bawah syarat parameterisasi reguler dengan titik singular dikecualikan; "
    "integral skalar ini berbeda dari fluks vektor yang menjadi milik Buku 27 sampai Buku 28, dan prasyarat vektor "
    "singgung disediakan modul vektor dasar pada jalur baca, bukan mengandaikan Buku 22 sudah dibaca.",
    "Tanpa fluks medan vektor; aliran melalui permukaan menjadi milik Buku 27 dan Buku 28.",
    s(
        "Luas permukaan sebagai integral skalar",
        "Pembaca mampu merumuskan luas permukaan, lalu menjelaskan mengapa hasilnya skalar.",
        [
            "Integral panjang hasil kali silang",
            "Hasil bersatuan luas",
            "Contoh luas bidang miring di atas persegi satuan",
        ],
        "Luas permukaan adalah integral skalar dari panjang hasil kali silang kedua vektor singgungnya. Hasilnya bersatuan luas "
        "dan tidak bergantung pada arah normal.",
        "Pertama tuliskan parameterisasinya, lalu hitung panjang hasil kali silangnya, kemudian integralkan pada daerah "
        "parameternya, misalnya bidang miring.",
        "Contoh: bidang z = 2x + 3y di atas persegi satuan memiliki luas √14 ≈ 3,74. Latihan: hitung luas bidang z = x − y di "
        "atas persegi satuan.",
        "Pembahasan tidak membahas permukaan yang tidak reguler; titik singular selalu dikecualikan.",
        "Subbab ini memakai unsur luas Bab 8 dan integral lipat Buku 19 Bab 2.",
        "Menambahkan tanda arah pada luas, padahal luas selalu bernilai positif.",
        S1,
    ),
    s(
        "Syarat parameterisasi reguler",
        "Pembaca mampu memeriksa kereguleran parameterisasi, lalu mengecualikan titik singularnya.",
        [
            "Hasil kali silang yang tidak nol",
            "Titik singular pada kutub bola",
            "Contoh parameterisasi bola",
        ],
        "Parameterisasi reguler memiliki hasil kali silang yang tidak nol pada seluruh titiknya. Titik tempat hasil kali silang "
        "lenyap dikecualikan karena sumbangannya pada luas nol.",
        "Pertama hitung hasil kali silangnya, lalu cari titik yang membuatnya nol, kemudian kecualikan titik itu, misalnya "
        "parameterisasi bola.",
        "Contoh: parameterisasi bola memiliki hasil kali silang ρ² sin φ yang lenyap di kedua kutubnya. Latihan: periksa "
        "kutub mana saja yang perlu dikecualikan pada parameterisasi itu.",
        "Pembahasan tidak membahas pembuktian bahwa titik singular tidak mengubah luas; pernyataannya dipakai langsung.",
        "Subbab ini memakai Subbab A dan Subbab F Bab 8.",
        "Menganggap parameterisasi dengan hasil kali silang nol tetap sah, sehingga luasnya menjadi nol.",
        S2,
    ),
    s(
        "Luas permukaan bola dan silinder",
        "Pembaca mampu menghitung luas bola dan silinder, lalu mencocokkannya dengan rumus baku.",
        [
            "Unsur luas bola ρ² sin φ",
            "Unsur luas silinder a du dv",
            "Contoh bola berjari-jari 3",
        ],
        "Luas bola berjari-jari R adalah 4πR², sedangkan luas selimut silinder berjari-jari a dan tinggi h adalah 2πah. Kedua "
        "rumus itu diperoleh langsung dari integral unsur luasnya.",
        "Pertama tuliskan parameterisasinya, lalu integralkan unsurnya, kemudian cocokkan dengan rumus baku, misalnya bola "
        "berjari-jari 3.",
        "Contoh: bola berjari-jari 3 memiliki luas 36π, sedangkan selimut silinder berjari-jari 2 dan tinggi 5 memiliki luas "
        "20π. Latihan: hitung luas bola berjari-jari 1.",
        "Pembahasan tidak membahas silinder dengan tutup; luas tutupnya dihitung terpisah sebagai cakram.",
        "Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8.",
        "Memakai 2πR² untuk luas bola, sehingga hasilnya setengah dari nilai sebenarnya.",
        S3,
    ),
    s(
        "Luas grafik z = f(x, y)",
        "Pembaca mampu menghitung luas grafik, lalu memakai unsur akar yang baku.",
        [
            "Unsur √(1 + f_x² + f_y²) dA",
            "Daerah proyeksi pada bidang xy",
            "Contoh paraboloid z = x² + y² di atas cakram satuan",
        ],
        "Luas grafik dihitung dengan mengintegralkan akar dari satu ditambah kuadrat kedua turunan parsialnya. Daerah "
        "integralnya adalah proyeksi permukaan pada bidang xy.",
        "Pertama hitung kedua turunan parsialnya, lalu susun unsurnya, kemudian integralkan pada proyeksinya, misalnya "
        "paraboloid.",
        "Contoh: paraboloid z = x² + y² di atas cakram satuan memiliki luas (π/6)(5√5 − 1) ≈ 5,33. Latihan: susun integral "
        "luas paraboloid itu di atas cakram berjari-jari 2.",
        "Pembahasan tidak membahas grafik yang proyeksinya bertumpuk; bentuk itu dipecah pada lipatannya.",
        "Subbab ini memakai Subbab E Bab 8 dan integral kutub Buku 20 Bab 3.",
        "Mengintegralkan akar pada daerah yang salah, sehingga luasnya tidak sesuai proyeksinya.",
        S1,
    ),
    s(
        "Pemeriksaan luas dengan kasus khusus",
        "Pembaca mampu memeriksa luas dengan kasus khusus, lalu menolak hasil yang menyimpang.",
        [
            "Kasus bidang datar dan bola",
            "Perbandingan dengan rumus baku",
            "Contoh bidang datar di atas persegi",
        ],
        "Luas hasil perhitungan diperiksa dengan kasus khusus yang rumusnya sudah diketahui. Bidang datar dan bola menjadi "
        "pembanding yang paling mudah.",
        "Pertama pilih kasus khususnya, lalu hitung dengan rumus baku, kemudian bandingkan hasilnya, misalnya bidang datar di "
        "atas persegi.",
        "Contoh: bidang z = 0 di atas persegi satuan memiliki luas 1, sesuai luas perseginya. Latihan: periksa luas bidang "
        "z = 2x di atas persegi satuan.",
        "Pembahasan tidak membahas kasus khusus permukaan yang terpotong; bentuk itu diperiksa pada bagiannya.",
        "Subbab ini memakai Subbab C dan D serta rumus bangun Buku 13.",
        "Menerima luas yang lebih kecil daripada luas proyeksinya, padahal kemiringan selalu memperbesar luas.",
        S2,
    ),
    s(
        "Kasus batas: permukaan yang menutup dirinya sendiri",
        "Pembaca mampu mengenali permukaan yang menutup dirinya sendiri, lalu menjelaskan luas yang terhitung dua kali.",
        [
            "Parameter yang menutup satu putaran penuh",
            "Luas yang berlipat",
            "Contoh silinder dengan sudut 0 sampai 4π",
        ],
        "Parameterisasi yang menutup lebih dari satu putaran menghitung luas yang sama berkali-kali. Keadaan itu dikenali dari "
        "batas parameternya.",
        "Pertama periksa batas parameternya, lalu bandingkan dengan satu putaran, kemudian sesuaikan batasnya, misalnya "
        "silinder dengan sudut 0 sampai 4π.",
        "Contoh: selimut silinder berjari-jari 1 dengan sudut 0 sampai 4π terhitung seluas 8π, dua kali luas sebenarnya. "
        "Latihan: hitung luas selimut itu bila sudutnya 0 sampai 6π.",
        "Pembahasan tidak membahas permukaan yang menutup dirinya sendiri sebagian; bentuk itu diperiksa potongannya.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian luas permukaan.",
        "Menganggap dua putaran memberi luas yang sama dengan satu putaran, sehingga hasilnya terlalu kecil.",
        S3,
    ),
)
