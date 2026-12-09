# -*- coding: utf-8 -*-
"""bab23_c06.py — Bab 6 Buku 23: Curl Definisi dan Perhitungan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 curl."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Curl*."

BAB = bab(
    "Curl: Definisi dan Perhitungan",
    "Bab ini mendefinisikan curl sebagai operasi ∇× pada koordinat Kartesius, bukan perkalian gradien dengan medan, lalu melatih "
    "perhitungannya pada komponen medan.",
    "Tanpa bentuk curl pada koordinat lengkung; bentuk silinder dan bola diserahkan ke cabang lanjutan.",
    s(
        "Definisi curl melalui determinan",
        "Pembaca mampu menuliskan definisi curl, lalu membedakannya dari hasil kali vektor biasa.",
        ["curl F = ∇ × F", "Determinan tiga baris dengan baris turunan", "Contoh F = ⟨−y, x, 0⟩"],
        "Curl medan F adalah hasil kali vektor operator nabla dengan medan itu. Baris kedua determinan berisi operator turunan, "
        "bukan bilangan biasa.",
        "Pertama susun determinan dengan baris i, j, k, lalu baris turunan, kemudian baris komponen medan, misalnya "
        "F = ⟨−y, x, 0⟩.",
        "Contoh: curl ⟨−y, x, 0⟩ = ⟨0, 0, 2⟩ karena turunan silangnya menghasilkan 2. Latihan: hitung curl ⟨0, 0, y⟩.",
        "Pembahasan tidak membahas definisi curl melalui sirkulasi kecil; definisi operator dipakai sebagai titik tolak.",
        "Subbab ini memakai hasil kali vektor Buku 22 Bab 3 dan turunan komponen Bab 1.",
        "Mengalikan komponen medan dengan operator turunan secara acak, sehingga urutan suku tertukar.",
        S1,
    ),
    s(
        "Perhitungan curl pada medan bidang",
        "Pembaca mampu menghitung curl medan bidang, lalu menafsirkan arah hasilnya.",
        ["Curl medan bidang berarah sumbu z", "Selisih Q_x − P_y", "Contoh F = ⟨x y, 0⟩"],
        "Curl medan bidang selalu berarah sepanjang sumbu z dengan besar Q_x − P_y. Arah sumbu z positif menandakan putaran "
        "berlawanan arah jarum jam.",
        "Pertama turunkan Q terhadap x, lalu turunkan P terhadap y, kemudian kurangkan, misalnya F = ⟨x y, 0⟩.",
        "Contoh: F = ⟨x y, 0⟩ memiliki Q_x − P_y = 0 − x = −x sehingga curl-nya ⟨0, 0, −x⟩. Latihan: hitung curl ⟨0, x²⟩.",
        "Pembahasan tidak membahas medan bidang yang diletakkan pada bidang miring; bidang yang dipakai selalu bidang xy.",
        "Subbab ini memakai Subbab A dan medan bidang Buku 22 Bab 11.",
        "Membalik urutan pengurangan, sehingga tanda putarannya terbalik.",
        S2,
    ),
    s(
        "Perhitungan curl pada medan ruang",
        "Pembaca mampu menghitung curl medan ruang, lalu memeriksa hasilnya pada satu titik.",
        ["Tiga komponen hasil curl", "Pemeriksaan pada satu titik", "Contoh F = ⟨x y z, y², z³⟩"],
        "Curl medan ruang memiliki tiga komponen yang masing-masing berupa selisih turunan silang. Pemeriksaan pada satu titik "
        "memastikan tidak ada komponen yang tertukar.",
        "Pertama hitung komponen pertama, lalu komponen kedua dan ketiga, kemudian periksa pada satu titik, misalnya "
        "F = ⟨x y z, y², z³⟩.",
        "Contoh: F = ⟨x y z, y², z³⟩ memiliki curl ⟨0 − 0, x y − 0, 0 − x z⟩ = ⟨0, x y, −x z⟩. Latihan: hitung curl medan itu "
        "pada titik (1, 2, 3).",
        "Pembahasan tidak membahas medan dengan komponen trigonometri; contoh memakai komponen polinomial.",
        "Subbab ini memakai Subbab A dan hasil kali vektor Buku 22 Bab 3.",
        "Menukar urutan pengurangan pada satu komponen, sehingga tandanya berbeda dari komponen lain.",
        S3,
    ),
    s(
        "Curl sebagai medan vektor dan uji nol",
        "Pembaca mampu menafsirkan curl sebagai medan vektor, lalu memakai uji nol untuk medan irrotasional.",
        ["Hasil berupa medan vektor", "Medan irrotasional bercurl nol", "Contoh F = ⟨x, y, z⟩"],
        "Curl menghasilkan medan vektor yang dapat berbeda di setiap titik. Medan yang curl-nya nol di seluruh daerah disebut "
        "irrotasional.",
        "Pertama hitung curl-nya, lalu periksa apakah hasilnya nol di seluruh daerah, kemudian namai sifat medannya, misalnya "
        "F = ⟨x, y, z⟩.",
        "Contoh: F = ⟨x, y, z⟩ memiliki curl ⟨0, 0, 0⟩ sehingga irrotasional. Latihan: periksa apakah F = ⟨y, 0, 0⟩ irrotasional.",
        "Pembahasan tidak membahas hubungan irrotasional dengan konservatif secara rinci; hubungan itu ada pada Buku 25.",
        "Subbab ini memakai Subbab A sampai C dan medan vektor Buku 22 Bab 5.",
        "Menyimpulkan medan irrotasional dari satu titik saja, padahal pemeriksaannya menyeluruh.",
        S1,
    ),
    s(
        "Kasus batas: curl yang hanya bernilai pada satu komponen",
        "Pembaca mampu mengenali curl satu komponen, lalu menjelaskan arah sumbu putarnya.",
        ["Curl dengan dua komponen nol", "Sumbu putar yang sejajar sumbu koordinat", "Contoh F = ⟨0, x, 0⟩"],
        "Sebagian medan memiliki curl dengan hanya satu komponen bukan nol. Keadaan itu menandakan sumbu putarnya sejajar sumbu "
        "koordinat yang sesuai.",
        "Pertama hitung curl-nya, lalu periksa komponen yang bukan nol, kemudian tentukan sumbu putarnya, misalnya F = ⟨0, x, 0⟩.",
        "Contoh: F = ⟨0, x, 0⟩ memiliki curl ⟨0, 0, 1⟩ sehingga sumbu putarnya sejajar sumbu z. Latihan: tentukan sumbu putar "
        "F = ⟨0, 0, y⟩.",
        "Pembahasan tidak membahas sumbu putar miring; contoh memakai medan dengan curl sejajar sumbu koordinat.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian definisi curl.",
        "Menganggap komponen curl yang nol berarti putarannya tidak ada sama sekali.",
        S2,
    ),
)
