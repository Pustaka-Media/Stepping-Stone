# -*- coding: utf-8 -*-
"""bab26_c15.py — Bab 15 Buku 26: Latihan Luas melalui Integral Garis."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan luas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan luas."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Area by Line Integral*."

BAB = bab(
    "Latihan Luas melalui Integral Garis",
    "Bab ini khusus melatih perhitungan luas daerah tertutup melalui berbagai bentuk rumus teorema.",
    "Tanpa latihan luas permukaan lengkung; bentuk itu ada pada Buku 21 Bab 7.",
    s(
        "Latihan luas segitiga dan segi banyak",
        "Pembaca mampu menghitung luas, lalu memeriksanya dengan rumus geometri.",
        ["Rumus setengah selisih pada segitiga", "Pemeriksaan dengan rumus geometri", "Contoh segitiga sebarang"],
        "Luas segitiga dapat dihitung dengan rumus integral garis lalu diperiksa dengan rumus setengah alas kali tinggi. Pemeriksaan "
        "itu memastikan tanda dan orientasinya benar.",
        "Pertama susun batas segitiganya, lalu hitung integral garisnya, kemudian periksa dengan rumus geometri, misalnya segitiga "
        "sebarang.",
        "Contoh: segitiga dengan titik (0, 0), (3, 0), (0, 2) memiliki luas 3 dari kedua cara. Latihan: hitung segitiga (1, 1), "
        "(4, 1), (1, 5).",
        "Pembahasan tidak membahas segi banyak dengan sisi lengkung; latihan dibatasi sisi lurus.",
        "Subbab ini memakai Subbab A Bab 5 dan luas segitiga Buku 20 Bab 2.",
        "Menjumlahkan sisi tanpa memperhatikan arah penelusurannya.",
        S1,
    ),
    s(
        "Latihan luas wilayah lengkung",
        "Pembaca mampu menghitung luas, lalu memakai parameterisasi baku.",
        ["Parameterisasi lingkaran dan elips", "Rumus setengah selisih", "Contoh elips dengan sumbu 3 dan 2"],
        "Wilayah lengkung paling ringkas dihitung dengan parameterisasi baku dan rumus setengah selisih. Bentuk itu menghindari "
        "integral yang rumit.",
        "Pertama parameterisasi batasnya, lalu hitung setengah selisihnya, kemudian periksa hasilnya, misalnya elips.",
        "Contoh: elips dengan setengah sumbu 3 dan 2 memiliki luas 6π. Latihan: hitung luas lingkaran berjari-jari 4 dengan rumus "
        "yang sama.",
        "Pembahasan tidak membahas wilayah dengan batas lengkung tak baku; latihan memakai elips dan lingkaran.",
        "Subbab ini memakai Subbab B Bab 5 dan kurva parametrik Buku 21 Bab 1.",
        "Menukar setengah sumbu pada elips sehingga hasilnya tertukar.",
        S2,
    ),
    s(
        "Latihan luas wilayah berlubang",
        "Pembaca mampu menghitung dua batas, lalu memeriksanya dengan pengurangan.",
        ["Dua batas dengan orientasi berlawanan", "Pemeriksaan dengan pengurangan luas", "Contoh cincin persegi"],
        "Luas wilayah berlubang diperiksa dengan mengurangkan luas lubang dari luas luarnya. Kesamaan hasil kedua cara itu menjadi "
        "pemeriksaan yang kuat.",
        "Pertama hitung luas luarnya, lalu luas lubangnya, kemudian kurangkan, misalnya cincin persegi.",
        "Contoh: cincin persegi berukuran luar 4 dan lubang 2 memiliki luas 12 dari kedua cara. Latihan: hitung cincin berukuran luar "
        "5 dan lubang 3.",
        "Pembahasan tidak membahas lubang berbentuk tak beraturan; latihan memakai bentuk baku.",
        "Subbab ini memakai Subbab D Bab 5 dan Subbab B Bab 10.",
        "Menambahkan luas lubang alih-alih menguranginya.",
        S3,
    ),
    s(
        "Latihan luas dari parameterisasi tak baku",
        "Pembaca mampu menghitung luas, lalu memeriksa hasilnya dengan sketsa.",
        ["Parameterisasi kurva tertutup tak baku", "Pemeriksaan dengan sketsa", "Contoh kurva berbentuk tetes"],
        "Kurva tertutup tak baku diparameterisasi menurut bentuknya, lalu luasnya diperiksa dengan sketsa kasar. Pemeriksaan itu "
        "menangkap hasil yang jauh menyimpang.",
        "Pertama parameterisasi kurvanya, lalu hitung integral garisnya, kemudian periksa dengan sketsa, misalnya kurva berbentuk "
        "tetes.",
        "Contoh: kurva yang membatasi wilayah seluas kira-kira 3 satuan harus memberi hasil mendekati 3. Latihan: periksa hasil 30 "
        "untuk wilayah yang tampak kecil.",
        "Pembahasan tidak membahas kurva dengan parameterisasi tidak halus; latihan memakai kurva halus.",
        "Subbab ini memakai Subbab B dan pemeriksaan sketsa Bab 1.",
        "Menerima hasil jauh dari taksiran sketsa tanpa memeriksa parameternya.",
        S1,
    ),
    s(
        "Latihan gabungan luas dan sirkulasi",
        "Pembaca mampu memilih rumus, lalu menjelaskan hubungan luas dengan sirkulasi.",
        ["Hubungan sirkulasi dan luas pada medan putar", "Pemilihan rumus yang tepat", "Contoh satu wilayah dua besaran"],
        "Pada medan putar tegar, sirkulasi sama dengan dua kali luas sehingga satu perhitungan dapat dipakai untuk keduanya. Latihan "
        "ini menggabungkan kedua besaran pada satu wilayah.",
        "Pertama hitung luasnya, lalu kalikan dua untuk sirkulasi, kemudian periksa dengan integral garis, misalnya satu wilayah dua "
        "besaran.",
        "Contoh: wilayah seluas 3 memberi sirkulasi 6 pada medan putar tegar. Latihan: hitung sirkulasi untuk wilayah seluas 7.",
        "Pembahasan tidak membahas medan putar tak seragam; contoh memakai putaran tetap.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan luas.",
        "Mengalikan luas dengan sembarang faktor tanpa memeriksa medannya.",
        S2,
    ),
    s(
        "Latihan luas dari titik sudut poligon",
        "Pembaca mampu menghitung luas poligon, lalu memeriksanya dengan rumus titik sudut.",
        ["Rumus dari daftar titik sudut", "Urutan titik yang konsisten", "Contoh poligon empat titik"],
        "Luas poligon dapat dihitung dari daftar titik sudutnya melalui integral garis. Urutan titiknya harus konsisten agar "
        "orientasinya benar.",
        "Pertama susun daftar titiknya, lalu hitung integral tiap sisi, kemudian periksa dengan rumus luas poligon, misalnya poligon "
        "empat titik.",
        "Contoh: poligon (0, 0), (2, 0), (2, 2), (0, 1) memiliki luas 3. Latihan: hitung luas poligon (0, 0), (3, 0), (2, 2), "
        "(1, 2).",
        "Pembahasan tidak membahas poligon yang memotong dirinya sendiri; latihan memakai poligon sederhana.",
        "Subbab ini memakai Subbab A dan orientasi Bab 8.",
        "Menyusun titik sudut tidak berurutan sehingga sisi-sisinya bersilangan.",
        S3,
    ),
)
