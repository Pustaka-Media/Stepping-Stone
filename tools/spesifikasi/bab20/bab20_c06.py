# -*- coding: utf-8 -*-
"""bab20_c06.py — Bab 6 Buku 20: Konversi Koordinat dan Integral Lipat dalam Koordinat Silinder."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 integral silinder."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 integral lipat silinder."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals in Cylindrical Coordinates*."

BAB = bab(
    "Konversi Koordinat dan Integral Lipat dalam Koordinat Silinder",
    "Bab ini mengubah integrand dan batas ke silinder lalu menilainya dengan urutan integrasi yang tepat.",
    "Tanpa koordinat bola; perbandingan keempat sistem koordinat ada pada Bab 11.",
    s(
        "Unsur volume r dz dr dθ",
        "Pembaca mampu menjelaskan unsur volume silinder, lalu memakainya pada integral sederhana.",
        [
            "Luas alas juring r dr dθ",
            "Ketinggian dz sebagai pelengkap",
            "Contoh volume tabung berjari-jari 2 dan tinggi 3",
        ],
        "Unsur volume silinder adalah r dz dr dθ, yaitu unsur luas kutub dikali ketinggian. Faktor r tetap muncul seperti "
        "pada integral lipat kutub.",
        "Pertama ganti unsur volumenya dengan r dz dr dθ, lalu susun batasnya, kemudian integralkan, misalnya tabung "
        "berjari-jari 2 dan tinggi 3.",
        "Contoh: tabung berjari-jari 2 dan tinggi 3 memiliki volume ∫₀²π∫₀²∫₀³ r dz dr dθ = 12π. Latihan: hitung volume tabung "
        "berjari-jari 1 dan tinggi 5.",
        "Pembahasan tidak menurunkan unsur volume lewat Jacobian; penurunannya ada pada Bab 12.",
        "Subbab ini memakai Subbab A Bab 5 dan unsur luas Bab 3.",
        "Menghilangkan faktor r, sehingga volumenya terlalu kecil terhadap nilai sebenarnya.",
        S1,
    ),
    s(
        "Mengubah integran dan batas ke silinder",
        "Pembaca mampu mengubah integran dan batas ke silinder, lalu memeriksa peubah yang hilang.",
        [
            "Penggantian x² + y² dengan r²",
            "Batas z dari permukaan bawah ke atas",
            "Contoh z dari 0 sampai 4 − r²",
        ],
        "Integran diubah dengan mengganti x² + y² menjadi r², sedangkan batas z dibaca dari permukaan bawah ke permukaan atas. "
        "Hasilnya harus bebas dari peubah x dan y.",
        "Pertama ubah integrannya, lalu ubah batas z-nya, kemudian periksa tidak ada x dan y yang tersisa, misalnya z dari 0 "
        "sampai 4 − r².",
        "Contoh: benda di bawah z = 4 − r² dan di atas bidang z = 0 memakai batas z dari 0 sampai 4 − r² dengan r dari 0 "
        "sampai 2. Latihan: tuliskan batas untuk z dari 0 sampai 9 − r².",
        "Pembahasan tidak membahas batas z yang bergantung sudut; bentuk itu jarang muncul dan dibahas pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 5.",
        "Membiarkan peubah x pada batas z, sehingga integralnya tidak dapat dievaluasi.",
        S2,
    ),
    s(
        "Urutan integrasi pada koordinat silinder",
        "Pembaca mampu memilih urutan integrasi, lalu menjelaskan pengaruh urutan pada bentuk batasnya.",
        [
            "Urutan dz dr dθ sebagai urutan baku",
            "Urutan dr dz dθ untuk benda berlubang",
            "Contoh kerucut z = r dengan z sampai 3",
        ],
        "Urutan baku pada koordinat silinder adalah dz dr dθ karena batas z biasanya paling mudah dibaca. Urutan lain dipakai "
        "bila batas r-nya justru lebih sederhana.",
        "Pertama periksa bentuk batas z-nya, lalu pilih urutannya, kemudian susun batas kedua peubah lainnya, misalnya kerucut "
        "z = r dengan z sampai 3.",
        "Contoh: kerucut z = r dengan 0 ≤ z ≤ 3 memakai batas r dari 0 sampai 3 dengan urutan dz dr dθ dan volumenya 9π. "
        "Latihan: hitung volume kerucut z = 2r dengan z sampai 4.",
        "Pembahasan tidak membahas keenam urutan secara rinci; hanya dua urutan yang dibandingkan.",
        "Subbab ini memakai Subbab A dan B serta pertukaran urutan Buku 19 Bab 13.",
        "Memakai urutan dr dz dθ pada benda yang batas z-nya justru paling sederhana.",
        S3,
    ),
    s(
        "Evaluasi pada benda putar",
        "Pembaca mampu mengevaluasi integral pada benda putar, lalu memakai hasilnya sebagai pemeriksa rumus volume.",
        [
            "Benda hasil putar kurva terhadap sumbu z",
            "Pemeriksaan dengan rumus kerucut dan tabung",
            "Contoh paraboloid z = r² sampai z = 4",
        ],
        "Benda putar terhadap sumbu z paling mudah dihitung dalam koordinat silinder. Hasilnya diperiksa dengan rumus volume "
        "bangun yang sesuai bila bentuknya sederhana.",
        "Pertama tuliskan batas z-nya, lalu susun batas r dan sudutnya, kemudian periksa hasilnya dengan rumus bangun, "
        "misalnya paraboloid z = r² sampai z = 4.",
        "Contoh: benda antara z = r² dan z = 4 memiliki volume 8π, sama dengan hasil integral silindernya. Latihan: hitung "
        "volume benda antara z = r² dan z = 9.",
        "Pembahasan tidak membahas benda putar yang sumbunya bukan sumbu z; bentuk itu memerlukan pergeseran koordinat.",
        "Subbab ini memakai Subbab A sampai C dan volume Buku 19 Bab 11.",
        "Memakai batas z dari 0 sampai 4 padahal bagian bawah bendanya dibatasi paraboloid.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan taksiran",
        "Pembaca mampu memeriksa hasil integral silinder dengan taksiran, lalu menolak hasil yang menyimpang.",
        [
            "Taksiran dari luas alas dikali tinggi",
            "Perbandingan dengan bangun pembanding",
            "Contoh volume paraboloid 8π",
        ],
        "Hasil integral silinder diperiksa dengan mengalikan luas alasnya dengan tinggi rata-ratanya. Hasil yang jauh dari "
        "taksiran itu perlu dihitung ulang.",
        "Pertama hitung luas alasnya, lalu tentukan tinggi rata-ratanya, kemudian bandingkan hasilnya, misalnya paraboloid "
        "bervolume 8π.",
        "Contoh: paraboloid bervolume 8π terletak di antara tabung bervolume 16π dan kerucut bervolume 16π/3. Latihan: periksa "
        "hasil 30π untuk benda yang sama.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.",
        "Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab D.",
        "Membandingkan hasil dengan tabung yang tingginya diambil dari titik tertinggi saja.",
        S2,
    ),
    s(
        "Kasus batas: benda yang memuat sumbu z",
        "Pembaca mampu menangani benda yang memuat sumbu z, lalu menjelaskan batas sudut dan jari-jarinya.",
        [
            "Batas r dari nol",
            "Batas sudut penuh atau sebagian",
            "Contoh kerucut penuh dan setengah kerucut",
        ],
        "Benda yang memuat sumbu z selalu memakai batas bawah r sama dengan nol. Batas sudutnya penuh bila bendanya berputar "
        "penuh, dan sebagian bila hanya sepotong.",
        "Pertama periksa letak sumbu z terhadap bendanya, lalu tentukan batas r, kemudian tentukan selang sudutnya, misalnya "
        "kerucut penuh dan setengah kerucut.",
        "Contoh: kerucut penuh memakai θ dari 0 sampai 2π, sedangkan setengah kerucutnya memakai θ dari 0 sampai π. Latihan: "
        "tentukan batas untuk seperempat kerucut.",
        "Pembahasan tidak membahas benda yang sumbu z-nya hanya menyinggung tepi; bentuknya memakai batas r yang bergantung "
        "sudut.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral silinder.",
        "Memakai batas sudut penuh pada setengah benda, sehingga volumenya dua kali lipat.",
        S3,
    ),
)
