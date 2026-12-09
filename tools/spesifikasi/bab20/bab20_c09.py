# -*- coding: utf-8 -*-
"""bab20_c09.py — Bab 9 Buku 20: Volume Bola, Kerucut, dan Tabung melalui Koordinat Khusus."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8 volume bangun simetris."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 volume dengan koordinat khusus."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Volume in Curvilinear Coordinates*."

BAB = bab(
    "Volume Bola, Kerucut, dan Tabung melalui Koordinat Khusus",
    "Bab ini menghitung volume benda simetris radial jauh lebih ringkas dengan koordinat yang sesuai.",
    "Tanpa benda yang sumbunya tidak berimpit dengan sumbu koordinat; bentuk seperti itu memerlukan pergeseran koordinat.",
    s(
        "Volume bola dengan batas konstan",
        "Pembaca mampu menghitung volume bola dengan batas konstan, lalu menjelaskan mengapa hasilnya ringkas.",
        [
            "Batas ρ, φ, dan θ yang konstan",
            "Pemisahan integral menjadi tiga bagian",
            "Contoh bola berjari-jari R",
        ],
        "Bola berpusat di titik asal memiliki ketiga batas konstan pada koordinat bola. Karena itu integralnya terpisah "
        "menjadi hasil kali tiga integral tentu.",
        "Pertama tuliskan ketiga batasnya, lalu pisahkan integralnya, kemudian kalikan hasilnya, misalnya bola berjari-jari R.",
        "Contoh: bola berjari-jari R memiliki volume (2π)(2)(R³/3) = 4πR³/3. Latihan: hitung volume bola berjari-jari 4 dengan "
        "cara pemisahan.",
        "Pembahasan tidak membahas bola yang pusatnya bergeser; bentuknya memerlukan penggantian peubah.",
        "Subbab ini memakai Subbab A Bab 8 dan pemisahan Buku 19 Bab 10.",
        "Memakai batas φ dari 0 sampai 2π, sehingga volumenya menjadi nol.",
        S1,
    ),
    s(
        "Volume kerucut dan irisan kerucut",
        "Pembaca mampu menghitung volume kerucut, lalu menentukan batas φ dari sudut puncaknya.",
        [
            "Batas φ dari kemiringan kerucut",
            "Batas ρ dari titik asal ke bidang atas",
            "Contoh kerucut dengan tinggi h dan jari-jari alas R",
        ],
        "Kerucut dengan puncak di titik asal memiliki batas φ tetap dan batas ρ yang bergantung sudut atasnya. Sudut puncak "
        "kerucut menentukan nilai φ itu.",
        "Pertama tentukan φ dari kemiringan kerucut, lalu susun batas ρ-nya, kemudian integralkan, misalnya kerucut dengan "
        "tinggi h dan jari-jari alas R.",
        "Contoh: kerucut dengan tinggi h dan jari-jari alas R memiliki volume πR²h/3 melalui koordinat bola. Latihan: hitung "
        "volume kerucut dengan R = 2 dan h = 6.",
        "Pembahasan tidak membahas kerucut terpancung; bentuk itu dipecah atau memakai koordinat silinder.",
        "Subbab ini memakai Subbab D Bab 8 dan volume kerucut Buku 13 Bab 2.",
        "Memakai batas ρ berupa konstanta, sehingga bentuk kerucutnya berubah menjadi bola.",
        S2,
    ),
    s(
        "Volume tabung dengan koordinat silinder",
        "Pembaca mampu menghitung volume tabung dengan koordinat silinder, lalu membandingkannya dengan koordinat bola.",
        [
            "Batas r, θ, dan z yang konstan",
            "Perbandingan panjang perhitungan",
            "Contoh tabung berjari-jari 2 dan tinggi 5",
        ],
        "Tabung lebih ringkas dihitung dalam koordinat silinder karena batasnya konstan pada ketiga arah. Koordinat bola "
        "memberi hasil sama dengan perhitungan yang lebih panjang.",
        "Pertama pilih sistem yang sesuai, lalu susun batasnya, kemudian integralkan, misalnya tabung berjari-jari 2 dan "
        "tinggi 5.",
        "Contoh: tabung berjari-jari 2 dan tinggi 5 memiliki volume 20π lewat koordinat silinder. Latihan: hitung volume tabung "
        "berjari-jari 1 dan tinggi 7.",
        "Pembahasan tidak membahas tabung yang sumbunya bergeser; bentuknya memerlukan pergeseran.",
        "Subbab ini memakai Subbab A Bab 6 dan volume tabung Buku 15 Bab 12.",
        "Memakai koordinat bola untuk tabung, sehingga batas ρ dan φ saling bergantung dan perhitungannya berbelit.",
        S3,
    ),
    s(
        "Volume irisan bola dan kerucut",
        "Pembaca mampu menghitung volume irisan bola dan kerucut, lalu memilih batas yang paling ringkas.",
        [
            "Batas φ dari kerucut",
            "Batas ρ dari bola",
            "Contoh irisan dengan φ = π/3 dan ρ sampai 3",
        ],
        "Irisan bola dan kerucut paling ringkas dihitung dalam koordinat bola karena kedua permukaannya berupa batas tetap. "
        "Batas φ berasal dari kerucutnya dan batas ρ dari bolanya.",
        "Pertama tentukan batas φ kerucutnya, lalu tentukan batas ρ bolanya, kemudian integralkan, misalnya irisan dengan "
        "φ = π/3.",
        "Contoh: irisan bola berjari-jari 3 di dalam kerucut φ = π/3 memiliki volume 9π. Latihan: hitung irisan yang sama untuk "
        "φ = π/6.",
        "Pembahasan tidak membahas irisan yang dibatasi bidang datar; bentuk itu memakai batas ρ yang bergantung φ.",
        "Subbab ini memakai Subbab B dan C serta Subbab D Bab 8.",
        "Menukar batas φ dan ρ, sehingga bentuk irisannya terbalik.",
        S1,
    ),
    s(
        "Pemeriksaan dengan perbandingan volume",
        "Pembaca mampu memeriksa hasil dengan perbandingan volume, lalu menolak hasil yang menyimpang.",
        [
            "Perbandingan dengan bola dan kerucut",
            "Pemeriksaan pada kasus sudut istimewa",
            "Contoh irisan setengah bola",
        ],
        "Hasil volume diperiksa dengan membandingkannya terhadap volume bola dan kerucut yang memuatnya. Volume irisan harus "
        "terletak di antara keduanya.",
        "Pertama tentukan bangun pembandingnya, lalu hitung keduanya, kemudian apit hasilnya, misalnya irisan setengah bola.",
        "Contoh: irisan setengah bola berjari-jari 3 bervolume 18π terletak di antara volume kerucut dan volume bola penuh. "
        "Latihan: apit volume irisan pada φ = π/3 dan ρ sampai 3.",
        "Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.",
        "Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6.",
        "Menerima volume irisan yang melebihi volume bola pemuatnya.",
        S2,
    ),
    s(
        "Kasus batas: benda dengan dua simetri sekaligus",
        "Pembaca mampu menangani benda yang simetris terhadap sumbu z dan bidang xy, lalu memilih batas yang benar.",
        [
            "Simetri terhadap sumbu z dan bidang xy",
            "Batas φ yang terbagi dua",
            "Contoh tabung dengan tutup setengah bola",
        ],
        "Benda yang simetris terhadap sumbu z sekaligus bidang xy memerlukan batas φ yang terbagi dua. Bagian atas dan bawah "
        "bendanya memiliki batas permukaan berbeda.",
        "Pertama periksa kedua simetrinya, lalu pecah batas φ-nya, kemudian jumlahkan volumenya, misalnya tabung dengan tutup "
        "setengah bola.",
        "Contoh: tabung berjari-jari 1 dan tinggi 1 dengan tutup setengah bola memiliki volume π + 2π/3 = 5π/3. Latihan: hitung "
        "volume tabung berjari-jari 2 dengan tutup setengah bola.",
        "Pembahasan tidak membahas tutup yang berupa paraboloid; bentuk itu memakai batas ρ yang bergantung φ.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian volume koordinat khusus.",
        "Memakai satu batas permukaan untuk seluruh benda, sehingga tutupnya terlewat.",
        S3,
    ),
)
