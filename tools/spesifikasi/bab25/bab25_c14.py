# -*- coding: utf-8 -*-
"""bab25_c14.py — Bab 14 Buku 25: Potensial Skalar pada Bidang."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 potensial bidang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 analogi dua dimensi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Two-Dimensional Potentials*."

BAB = bab(
    "Potensial Skalar pada Bidang: Analoga Dua Dimensi",
    "Bab ini memindahkan gagasan potensial ke medan dua dimensi dengan tafsir geometrisnya.",
    "Tanpa potensial vektor dua dimensi; bentuk itu di luar cakupan buku ini.",
    s(
        "Penulisan potensial bidang dan gradiennya",
        "Pembaca mampu menuliskan potensial bidang, lalu mencocokkannya dengan medannya.",
        ["Gradien dengan dua komponen", "Potensial sebagai fungsi dua peubah", "Contoh φ = x² − y²"],
        "Pada bidang, potensial adalah fungsi dua peubah dan gradiennya memberi medan dengan dua komponen. Penulisan itu setara "
        "dengan kasus ruang yang komponen z-nya nol.",
        "Pertama tuliskan potensialnya, lalu hitung kedua turunan parsialnya, kemudian susun medannya, misalnya φ = x² − y².",
        "Contoh: φ = x² − y² memberi medan ⟨2x, −2y⟩. Latihan: tentukan medan dari potensial x y + x.",
        "Pembahasan tidak membahas potensial bidang yang berasal dari fungsi implisit; contoh memakai bentuk eksplisit.",
        "Subbab ini memakai gradien Buku 22 Bab 12 dan Subbab A Bab 2.",
        "Menambahkan komponen z pada medan bidang, padahal komponennya hanya dua.",
        S1,
    ),
    s(
        "Tafsir geometris medan potensial bidang",
        "Pembaca mampu membaca arah medan, lalu menghubungkannya dengan kontur potensialnya.",
        ["Medan tegak lurus kontur", "Arah dari kontur rendah ke tinggi", "Contoh pelana φ = x² − y²"],
        "Medan potensial bidang tegak lurus garis konturnya dan berarah menuju kenaikan potensial tercepat. Pada potensial pelana, "
        "arah itu berubah di sekitar titik pelana.",
        "Pertama gambar konturnya, lalu tentukan arah tegak lurusnya, kemudian cocokkan dengan medannya, misalnya pelana "
        "φ = x² − y².",
        "Contoh: kontur x² − y² = tetap berupa hiperbola sehingga medan ⟨2x, −2y⟩ mengarah keluar sepanjang sumbu x dan masuk sepanjang sumbu y. Latihan: gambar arah "
        "medan untuk φ = x y.",
        "Pembahasan tidak membahas titik pelana secara rinci; pelana hanya dipakai sebagai contoh arah.",
        "Subbab ini memakai Subbab A dan kontur Buku 22 Bab 12.",
        "Menggambar medan sejajar kontur, padahal arahnya tegak lurus.",
        S2,
    ),
    s(
        "Aliran potensial dan fungsi arus pendahuluan",
        "Pembaca mampu menyebut pasangan fungsi, lalu menjelaskan hubungannya dengan medan.",
        ["Pasangan potensial dan fungsi arus", "Medan sebagai gradien potensial", "Contoh aliran seragam"],
        "Pada kajian aliran dua dimensi, potensial dipasangkan dengan fungsi arus yang konturnya tegak lurus. Medan kecepatan "
        "diperoleh sebagai gradien potensialnya.",
        "Pertama pilih potensialnya, lalu hitung medannya, kemudian gambarkan kontur pasangannya, misalnya aliran seragam.",
        "Contoh: potensial x memberi medan seragam ⟨1, 0⟩ dengan kontur tegak. Latihan: tentukan medan dari potensial y.",
        "Pembahasan tidak membahas fungsi arus secara rinci; fungsi itu hanya disebut sebagai pasangan.",
        "Subbab ini memakai Subbab A dan medan seragam Buku 22 Bab 6.",
        "Menukar peran potensial dan fungsi arus sehingga medannya salah.",
        S3,
    ),
    s(
        "Potensial bidang dari integral garis titik acuan",
        "Pembaca mampu menghitung potensial, lalu memverifikasinya dengan gradien.",
        ["Integral garis dari titik acuan", "Hasil yang tidak bergantung lintasan", "Contoh medan ⟨2x, 2y⟩"],
        "Potensial bidang dapat dihitung melalui integral garis dari titik acuan tetap ke titik sebarang. Hasilnya tidak bergantung "
        "lintasan bila medannya konservatif.",
        "Pertama pilih titik acuannya, lalu integralkan sepanjang lintasan mudah, kemudian verifikasi gradiennya, misalnya "
        "⟨2x, 2y⟩.",
        "Contoh: integral dari (0, 0) ke (a, b) pada medan ⟨2x, 2y⟩ memberi a² + b². Latihan: hitung untuk medan ⟨3x², 3y²⟩.",
        "Pembahasan tidak membahas pemilihan titik acuan di luar domain; acuan selalu dipilih di dalam domain.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 8.",
        "Memilih lintasan integral yang memotong singularitas medan.",
        S1,
    ),
    s(
        "Kasus batas: potensial bidang yang tidak dapat dinyatakan sederhana",
        "Pembaca mampu memakai bentuk alternatif, lalu memverifikasi hasilnya.",
        ["Potensial berbentuk sudut", "Bentuk alternatif melalui tangen", "Contoh θ = arctan(y/x)"],
        "Sebagian potensial bidang hanya dapat ditulis dengan fungsi sudut atau fungsi invers trigonometri. Bentuk alternatif itu "
        "diverifikasi dengan gradien seperti biasa.",
        "Pertama tulis bentuk alternatifnya, lalu hitung gradiennya, kemudian bandingkan dengan medan, misalnya θ = arctan(y/x).",
        "Contoh: potensial arctan(y/x) memberi medan ⟨−y, x⟩/(x² + y²). Latihan: verifikasi potensial arctan(x/y).",
        "Pembahasan tidak membahas cabang fungsi invers trigonometri; cabangnya diatur oleh potongan domain.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian potensial bidang.",
        "Memakai fungsi sudut tanpa memotong domain sehingga nilainya melompat.",
        S2,
    ),
)
