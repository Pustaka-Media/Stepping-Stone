# -*- coding: utf-8 -*-
"""bab23_c12.py — Bab 12 Buku 23: Divergensi dan Curl pada Koordinat Kutub."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 bentuk kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 operator pada koordinat kutub."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Divergence and Curl in Polar Coordinates*."

BAB = bab(
    "Divergensi dan Curl pada Koordinat Kutub (Pendahuluan)",
    "Bab ini menyajikan bentuk ringkas divergensi dan curl pada koordinat kutub sebagai pengantar.",
    "Tanpa penurunan penuh bentuk kutub dan tanpa bentuk silinder serta bola; keduanya diserahkan ke cabang lanjutan.",
    s(
        "Komponen medan pada arah radial dan sudut",
        "Pembaca mampu menuliskan medan dalam komponen radial dan sudut, lalu menghubungkannya dengan komponen kartesius.",
        ["Komponen F_r dan F_θ", "Hubungan dengan komponen kartesius", "Contoh medan radial"],
        "Pada koordinat kutub, medan ditulis dengan komponen radial F_r dan komponen sudut F_θ. Vektor satuannya berubah arah "
        "menurut sudut, berbeda dari vektor basis kartesius.",
        "Pertama tentukan arah radialnya, lalu proyeksikan medan pada arah itu, kemudian proyeksikan pada arah sudut, misalnya "
        "medan radial.",
        "Contoh: medan radial ⟨x, y⟩ memiliki F_r = r dan F_θ = 0. Latihan: tentukan komponen kutub medan ⟨−y, x⟩.",
        "Pembahasan tidak membahas medan dengan komponen kutub yang bergantung sudut secara rumit; contoh dibatasi bentuk "
        "sederhana.",
        "Subbab ini memakai medan radial Buku 22 Bab 13 dan koordinat kutub Buku 20 Bab 1.",
        "Menganggap vektor satuan kutub tetap arahnya, sehingga komponennya tidak berubah terhadap sudut.",
        S1,
    ),
    s(
        "Bentuk divergensi pada koordinat kutub",
        "Pembaca mampu memakai bentuk divergensi kutub, lalu memeriksanya pada medan radial.",
        ["div F = (1/r)(r F_r)_r + (1/r) F_θθ", "Pemeriksaan pada medan radial", "Contoh F_r = r"],
        "Bentuk kutub divergensi memuat faktor 1/r dan turunan hasil kali r F_r. Bentuk itu memberi hasil sama dengan bentuk "
        "kartesius bila diterapkan pada medan yang sama.",
        "Pertama tuliskan komponen kutubnya, lalu terapkan rumusnya, kemudian bandingkan dengan hasil kartesius, misalnya "
        "F_r = r.",
        "Contoh: medan F_r = r, F_θ = 0 berdivergensi (1/r)(r²)_r = 2, sama dengan bentuk kartesiusnya. Latihan: hitung divergensi "
        "medan F_r = r².",
        "Pembahasan tidak menurunkan rumus itu dari aturan rantai; rumus dipakai langsung sebagai bentuk jadi.",
        "Subbab ini memakai Subbab A dan divergensi Bab 2.",
        "Menghilangkan faktor 1/r, sehingga hasilnya bersatuan salah.",
        S2,
    ),
    s(
        "Bentuk curl pada koordinat kutub",
        "Pembaca mampu memakai bentuk curl kutub, lalu memeriksanya pada medan sirkular.",
        ["curl F = (1/r)(r F_θ)_r − (1/r) F_rθ", "Pemeriksaan pada medan sirkular", "Contoh F_θ = r"],
        "Bentuk kutub curl pada bidang berupa selisih dua suku yang memuat faktor 1/r. Hasilnya berarah tegak lurus bidang, sama "
        "seperti curl kartesius medan bidang.",
        "Pertama tuliskan komponen kutubnya, lalu terapkan rumusnya, kemudian bandingkan dengan hasil kartesius, misalnya "
        "F_θ = r.",
        "Contoh: medan F_θ = r bercurl (1/r)(r²)_r = 2, sama dengan curl kartesius medan sirkular. Latihan: hitung curl medan "
        "F_θ = r².",
        "Pembahasan tidak menurunkan bentuk itu melalui hasil kali vektor pada basis kutub; rumus dipakai langsung.",
        "Subbab ini memakai Subbab A dan curl Bab 6.",
        "Menukar urutan pengurangan kedua suku, sehingga arah putarnya terbalik.",
        S3,
    ),
    s(
        "Pemeriksaan silang bentuk kutub dan kartesius",
        "Pembaca mampu memeriksa kedua bentuk, lalu memilih bentuk yang lebih ringkas untuk satu medan.",
        ["Hasil yang sama pada kedua bentuk", "Pemilihan bentuk berdasarkan simetri", "Contoh medan simetri radial"],
        "Kedua bentuk harus memberi hasil sama pada medan yang sama. Pemilihan bentuk ditentukan simetri medannya: medan radial "
        "lebih ringkas dihitung dalam bentuk kutub.",
        "Pertama hitung dengan bentuk kutub, lalu hitung dengan bentuk kartesius, kemudian bandingkan hasilnya, misalnya medan "
        "simetri radial.",
        "Contoh: medan F_r = r² memberi divergensi 3r dalam bentuk kutub dan 3√(x² + y²) dalam bentuk kartesius. Latihan: "
        "bandingkan kedua bentuk untuk medan F_θ = r.",
        "Pembahasan tidak membahas medan yang tidak bersimetri radial; bentuk kutubnya menjadi lebih rumit.",
        "Subbab ini memakai Subbab B dan C serta Subbab A.",
        "Membandingkan kedua hasil tanpa mengubah satuan peubahnya, sehingga terlihat berbeda.",
        S1,
    ),
    s(
        "Kasus batas: perilaku bentuk kutub di titik asal",
        "Pembaca mampu menjelaskan perilaku bentuk kutub di titik asal, lalu mengecualikan titik itu.",
        ["Faktor 1/r yang meledak di titik asal", "Daerah berlaku rumus", "Contoh medan F_r = r"],
        "Bentuk kutub memuat faktor 1/r sehingga tidak berlaku tepat di titik asal. Titik itu harus dikecualikan meskipun hasil "
        "kartesiusnya terdefinisi.",
        "Pertama periksa faktor 1/r, lalu tentukan daerah berlakunya, kemudian bandingkan dengan bentuk kartesiusnya, misalnya "
        "medan F_r = r.",
        "Contoh: rumus kutub medan F_r = r hanya berlaku untuk r > 0, sedangkan bentuk kartesiusnya berlaku di mana-mana. Latihan: "
        "periksa medan F_r = 1/r di dekat titik asal.",
        "Pembahasan tidak membahas nilai limit di titik asal; titik itu dikecualikan tanpa dihitung.",
        "Subbab ini memakai Subbab B sampai D dan menutup rangkaian bentuk kutub.",
        "Menerapkan rumus kutub di titik asal, sehingga hasilnya berupa pembagian dengan nol.",
        S2,
    ),
)
