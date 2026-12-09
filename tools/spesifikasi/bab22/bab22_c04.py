# -*- coding: utf-8 -*-
"""bab22_c04.py — Bab 4 Buku 22: Garis dan Bidang Melalui Vektor Arah."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 garis dan bidang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 persamaan garis dan bidang."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Lines and Planes*."

BAB = bab(
    "Garis dan Bidang Melalui Vektor Arah",
    "Bab ini menulis persamaan garis dan bidang dengan bahasa vektor sebagai kelanjutan Buku 15.",
    "Tanpa jarak titik ke bidang yang memerlukan optimasi; bentuk itu dipakai hanya sebagai pemeriksaan.",
    s(
        "Persamaan parametrik garis",
        "Pembaca mampu menuliskan persamaan garis, lalu menentukan vektor arahnya dari dua titik.",
        ["Bentuk r = r₀ + t v", "Vektor arah dari selisih dua titik", "Contoh garis melalui (1, 2, 3) arah ⟨2, −1, 0⟩"],
        "Garis ditulis r(t) = r₀ + t v dengan r₀ titik pada garis dan v vektor arah bukan nol. Setiap nilai t memberi satu titik "
        "pada garis.",
        "Pertama tentukan titik pangkalnya, lalu tentukan vektor arahnya, kemudian susun persamaan komponennya, misalnya garis "
        "melalui (1, 2, 3) dengan arah ⟨2, −1, 0⟩.",
        "Contoh: garis melalui (1, 2, 3) berarah ⟨2, −1, 0⟩ adalah (1 + 2t, 2 − t, 3). Latihan: tuliskan garis melalui (0, 1, 4) "
        "berarah ⟨1, 1, −2⟩.",
        "Pembahasan tidak membahas garis di ruang berdimensi lebih dari tiga; contoh dibatasi ruang tiga dimensi.",
        "Subbab ini memakai vektor posisi Bab 1 dan garis lurus Buku 01 Bab 9.",
        "Memakai titik sebagai vektor arah, sehingga parameternya tidak bergerak sepanjang garis.",
        S1,
    ),
    s(
        "Persamaan simetris dan pemilihan parameter",
        "Pembaca mampu mengubah persamaan parametrik menjadi bentuk simetris, lalu memilih parameter yang lebih ringkas.",
        ["Penyelesaian t pada setiap komponen", "Penanganan komponen arah yang nol", "Contoh bentuk simetris garis"],
        "Bentuk simetris diperoleh dengan menyelesaikan t pada setiap komponen lalu menyamakan hasilnya. Komponen arah yang nol "
        "ditulis sebagai persamaan tetap, bukan sebagai pembagian.",
        "Pertama selesaikan t pada tiap komponen, lalu samakan, kemudian tuliskan komponen nol sebagai persamaan tetap, misalnya "
        "garis pada Subbab A.",
        "Contoh: garis (1 + 2t, 2 − t, 3) bersimetris (x − 1)/2 = (y − 2)/(−1) dengan z = 3. Latihan: tuliskan bentuk simetris "
        "garis (0, 1 + t, 4 − 2t).",
        "Pembahasan tidak membahas bentuk simetris untuk garis yang arahnya nol pada dua komponen; bentuk itu ditulis sebagai "
        "titik tetap.",
        "Subbab ini memakai Subbab A dan pembagian dengan nol Bab 1.",
        "Membagi dengan komponen arah nol, sehingga muncul bentuk tak terdefinisi.",
        S2,
    ),
    s(
        "Persamaan bidang melalui titik dan normal",
        "Pembaca mampu menyusun persamaan bidang, lalu memeriksa normalnya tegak lurus vektor arah bidangnya.",
        ["Bentuk n · (r − r₀) = 0", "Normal dari hasil kali vektor dua arah", "Contoh bidang melalui (1, 1, 1)"],
        "Bidang ditentukan oleh satu titik dan satu vektor normal. Persamaannya n · (r − r₀) = 0 dengan n normal bidang.",
        "Pertama tentukan normalnya, lalu susun persamaan titik normalnya, kemudian sederhanakan menjadi ax + by + cz = d, "
        "misalnya bidang melalui (1, 1, 1) dengan normal ⟨2, 3, 1⟩.",
        "Contoh: bidang melalui (1, 1, 1) bernormal ⟨2, 3, 1⟩ adalah 2x + 3y + z = 6. Latihan: susun bidang melalui (0, 2, 1) "
        "bernormal ⟨1, −1, 4⟩.",
        "Pembahasan tidak membahas bidang di ruang berdimensi lebih dari tiga; normal selalu berkomponen tiga.",
        "Subbab ini memakai Subbab A dan hasil kali vektor Bab 3.",
        "Memakai vektor arah garis sebagai normal bidang, sehingga bidangnya tidak tegak lurus garis itu.",
        S3,
    ),
    s(
        "Bidang melalui tiga titik",
        "Pembaca mampu menyusun bidang melalui tiga titik, lalu memastikan ketiganya tidak segaris.",
        ["Dua vektor arah dari tiga titik", "Normal dari hasil kali vektor", "Contoh bidang melalui (0, 0, 0), (1, 0, 1), (0, 1, 2)"],
        "Bidang melalui tiga titik disusun dari dua vektor arah yang diambil antar titik. Normalnya adalah hasil kali vektor kedua "
        "arah itu, sehingga ketiga titik harus tidak segaris.",
        "Pertama bentuk dua vektor arahnya, lalu hitung hasil kali vektornya, kemudian susun persamaan bidangnya, misalnya tiga "
        "titik pada contoh.",
        "Contoh: titik (0, 0, 0), (1, 0, 1), (0, 1, 2) memberi normal ⟨−1, −2, 1⟩ dan bidang x + 2y − z = 0. Latihan: susun "
        "bidang melalui (1, 0, 0), (0, 1, 0), (0, 0, 1).",
        "Pembahasan tidak membahas tiga titik yang hampir segaris dan galat pembulatan; contoh memakai bilangan bulat.",
        "Subbab ini memakai Subbab C dan Subbab C Bab 3.",
        "Memakai dua titik sebagai arah, sehingga normalnya menjadi nol dan bidangnya tidak terdefinisi.",
        S1,
    ),
    s(
        "Hubungan garis dan bidang",
        "Pembaca mampu menentukan posisi garis terhadap bidang, lalu menghitung titik tembusnya.",
        ["Garis sejajar, terletak, atau menembus", "Pemeriksaan melalui hasil kali titik normal dan arah", "Contoh garis menembus bidang"],
        "Garis sejajar bidang bila arah garis tegak lurus normalnya. Garis menembus bidang bila hasil kali titik arah dan normal "
        "tidak nol, dan titik tembusnya dicari dengan substitusi.",
        "Pertama hitung hasil kali titik arah garis dengan normal bidang, lalu tentukan posisinya, kemudian substitusikan "
        "parameternya untuk titik tembus, misalnya garis pada Subbab A terhadap bidang Subbab C.",
        "Contoh: garis (1 + 2t, 2 − t, 3) menembus bidang 2x + 3y + z = 6 pada t = −1/2 sehingga titiknya (0; 2,5; 3). Latihan: "
        "tentukan titik tembus garis (t, t, t) pada bidang x + y + z = 3.",
        "Pembahasan tidak membahas sudut antara garis dan bidang secara rinci; sudutnya dihitung lewat sinus di latihan.",
        "Subbab ini memakai Subbab A dan C serta menutup rangkaian garis dan bidang.",
        "Menganggap hasil kali titik nol selalu berarti garis terletak pada bidang, padahal dapat pula sejajar.",
        S2,
    ),
)
