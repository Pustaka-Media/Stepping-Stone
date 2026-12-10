# -*- coding: utf-8 -*-
"""bab22_c13.py — Bab 13 Buku 22: Medan Radial dan Medan Sirkular (Deskriptif)."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 medan berpusat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 medan radial dan berputar."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Radial and Rotational Fields*."

BAB = bab(
    "Medan Radial dan Medan Sirkular (Deskriptif)",
    "Bab ini menggambarkan pola medan berpusat dan medan berputar tanpa perhitungan turunan lanjutan.",
    "Tanpa curl dan divergensi; pemeriksaan putaran dan sumber secara kuantitatif ada pada Buku 23.",
    s(
        "Pola medan radial dari satu pusat",
        "Pembaca mampu menggambarkan medan radial, lalu menentukan pusatnya.",
        ["Vektor yang menjauhi atau menuju satu titik", "Besar yang bergantung jarak", "Contoh F = ⟨x, y⟩"],
        "Medan radial memiliki vektor yang seluruhnya menunjuk menjauhi atau menuju satu titik pusat. Besarnya hanya bergantung "
        "pada jarak titik itu dari pusat.",
        "Pertama tentukan pusatnya, lalu periksa arah vektor pada dua titik, kemudian gambarkan beberapa panahnya, misalnya "
        "F = ⟨x, y⟩.",
        "Contoh: F = ⟨x, y⟩ berpusat di titik asal dan menjauhi titik itu dengan besar sebanding jarak. Latihan: tentukan pusat "
        "medan F = ⟨x − 1, y − 2⟩.",
        "Pembahasan tidak membahas medan radial yang pusatnya bergeser secara rumit; contoh memakai pergeseran sederhana.",
        "Subbab ini memakai medan vektor Bab 5 dan panjang vektor Bab 1.",
        "Menentukan pusat dari tempat panah terpanjang, padahal pusat ditentukan dari tempat vektornya lenyap.",
        S1,
    ),
    s(
        "Besar medan radial dan penulisannya",
        "Pembaca mampu menuliskan besar medan radial, lalu membandingkannya pada dua jarak.",
        ["Bentuk g(r) r̂", "Perbandingan besar pada dua jarak", "Contoh F = r r̂"],
        "Medan radial ditulis sebagai hasil kali fungsi jarak dengan vektor satuan arah radial. Bentuk itu memisahkan besar dan "
        "arah medan.",
        "Pertama hitung jaraknya, lalu tentukan vektor satuan radialnya, kemudian kalikan dengan fungsi jaraknya, misalnya "
        "F = r r̂.",
        "Contoh: F = r r̂ pada jarak 2 memberi besar 2, sedangkan pada jarak 3 memberi besar 3. Latihan: tuliskan F = r² r̂ dan "
        "bandingkan besarnya pada jarak 2 dan 3.",
        "Pembahasan tidak membahas medan radial dengan fungsi jarak yang tidak monoton; contoh memakai pangkat sederhana.",
        "Subbab ini memakai Subbab A dan vektor satuan Bab 1.",
        "Menganggap besar medan radial tetap di semua jarak, sehingga gambarnya tidak sesuai.",
        S2,
    ),
    s(
        "Pola medan sirkular dan arah putar",
        "Pembaca mampu menggambar medan sirkular, lalu menetapkan arah putarnya.",
        ["Vektor yang menyinggung lingkaran", "Arah putar berlawanan atau searah jarum jam", "Contoh F = ⟨−y, x⟩"],
        "Medan sirkular memiliki vektor yang menyinggung lingkaran berpusat di satu titik. Arah putarnya ditentukan tanda relatif "
        "kedua komponennya.",
        "Pertama periksa komponennya pada satu titik, lalu tentukan arah putarnya, kemudian gambar beberapa lingkaran, misalnya "
        "F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ berputar berlawanan arah jarum jam dengan besar sebanding jarak. Latihan: tentukan arah putar "
        "F = ⟨y, −x⟩.",
        "Pembahasan tidak membahas medan sirkular yang pusatnya bukan titik asal; contoh memakai pusat di titik asal.",
        "Subbab ini memakai pola berputar Bab 7 dan Subbab A.",
        "Menentukan arah putar dari satu komponen saja, sehingga arahnya sering terbalik.",
        S3,
    ),
    s(
        "Membandingkan medan radial dan sirkular",
        "Pembaca mampu membandingkan kedua pola, lalu memilih pola yang sesuai gambar.",
        ["Arah tegak lurus antar kedua pola", "Perbedaan pada hasil kali titik", "Contoh F = ⟨x, y⟩ dan G = ⟨−y, x⟩"],
        "Medan radial dan sirkular dengan pusat sama saling tegak lurus di setiap titik. Hasil kali titiknya nol sehingga "
        "keduanya mudah dibedakan lewat perhitungan.",
        "Pertama hitung hasil kali titik kedua medan, lalu periksa nilainya nol, kemudian bandingkan gambarnya, misalnya "
        "F = ⟨x, y⟩ dan G = ⟨−y, x⟩.",
        "Contoh: ⟨x, y⟩·⟨−y, x⟩ = −x y + x y = 0 di seluruh bidang. Latihan: periksa ketegaklurusan ⟨2x, 2y⟩ dengan ⟨−y, x⟩.",
        "Pembahasan tidak membahas kombinasi linear dua pola; bentuk itu hanya disebut sebagai medan gabungan pada Bab 19.",
        "Subbab ini memakai Subbab A dan C serta hasil kali titik Bab 2.",
        "Menganggap kedua pola sejajar karena panjang panahnya sama pada satu lingkaran.",
        S1,
    ),
    s(
        "Kasus batas: pusat medan yang bergeser",
        "Pembaca mampu menentukan pusat medan yang bergeser, lalu menuliskan bentuk umumnya.",
        ["Pergeseran pusat pada komponen", "Bentuk (r − r₀)", "Contoh F = ⟨x − 2, y + 1⟩"],
        "Medan radial atau sirkular yang pusatnya bergeser ditulis dengan mengurangkan vektor pusatnya. Pola medannya tetap, hanya "
        "letak pusatnya yang berubah.",
        "Pertama tentukan vektor pusatnya, lalu kurangkan dari vektor posisi, kemudian periksa arahnya di satu titik, misalnya "
        "F = ⟨x − 2, y + 1⟩.",
        "Contoh: F = ⟨x − 2, y + 1⟩ berpusat di (2, −1). Latihan: tentukan pusat medan sirkular ⟨−(y − 3), x − 1⟩.",
        "Pembahasan tidak membahas pergeseran yang disertai rotasi sumbu; contoh hanya memakai pergeseran tegak.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pola medan.",
        "Mengabaikan tanda pada pergeseran, sehingga pusatnya bergeser ke arah yang berlawanan.",
        S2,
    ),
)
