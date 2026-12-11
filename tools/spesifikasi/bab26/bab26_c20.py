# -*- coding: utf-8 -*-
"""bab26_c20.py — Bab 20 Buku 26: Studi Kasus Integral Sulit dengan Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with Green's Theorem*."

BAB = bab(
    "Studi Kasus: Menyelesaikan Integral Sulit dengan Teorema Green",
    "Bab ini menuntun penyelesaian satu integral garis rumit yang lebih efisien diselesaikan lewat teorema.",
    "Kasus dibatasi pada integral garis dengan komponen polinomial berpangkat tinggi atas wilayah segitiga atau lingkaran.",
    s(
        "Membaca soal integral garis kasus",
        "Pembaca mampu membaca soal, lalu menilai kesulitan jalur langsung.",
        ["Komponen berpangkat tinggi", "Batas wilayah kasus", "Contoh ∮y³ dx − x³ dy"],
        "Soal kasus memuat komponen berpangkat tinggi sehingga jalur langsung memerlukan perhitungan panjang. Penilaian itu menjadi "
        "alasan pemakaian teorema.",
        "Pertama tuliskan komponennya, lalu nilai beban jalur langsungnya, kemudian catat batas wilayahnya, misalnya "
        "∮y³ dx − x³ dy.",
        "Contoh: ∮y³ dx − x³ dy pada lingkaran menuntut integrasi pangkat tiga bila dihitung langsung. Latihan: nilai beban soal "
        "∮x⁵ dy pada persegi.",
        "Pembahasan tidak membahas soal dengan komponen trigonometri; kasus memakai polinomial.",
        "Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 5.",
        "Memilih jalur langsung tanpa menilai bebannya lebih dulu.",
        S1,
    ),
    s(
        "Menyusun integrannya melalui teorema",
        "Pembaca mampu menyusun integrannya, lalu menyederhanakannya.",
        ["Pemilihan bentuk teorema", "Perhitungan selisih turunan", "Contoh integrannya −3(x² + y²)"],
        "Langkah kedua adalah menyusun integrannya melalui selisih turunan silangnya. Penyederhanaan integrannya menentukan kemudahan "
        "integral lipat berikutnya.",
        "Pertama tentukan P dan Q, lalu hitung selisih turunannya, kemudian sederhanakan integrannya, misalnya integrannya "
        "−3(x² + y²).",
        "Contoh: bentuk y³ dx − x³ dy memberi integrannya −3(x² + y²). Latihan: susun integrannya untuk bentuk x⁴ dy − y⁴ dx.",
        "Pembahasan tidak membahas integrannya yang tak dapat disederhanakan; kasus memakai bentuk kuadrat.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 2.",
        "Menghitung jumlah turunan alih-alih selisihnya.",
        S2,
    ),
    s(
        "Memilih koordinat untuk integral lipat",
        "Pembaca mampu memilih koordinat, lalu menyusun batas integralnya.",
        ["Koordinat kartesius untuk wilayah segitiga", "Koordinat kutub untuk wilayah lingkaran", "Contoh dua wilayah"],
        "Pemilihan koordinat mengikuti bentuk wilayahnya: segitiga memakai kartesius, sedangkan lingkaran memakai kutub. Pilihan itu "
        "memangkas batas integral lipatnya.",
        "Pertama kenali bentuk wilayahnya, lalu pilih koordinatnya, kemudian susun batasnya, misalnya dua wilayah berbeda.",
        "Contoh: lingkaran berjari-jari 2 pada integrannya −3(x² + y²) dihitung dengan koordinat kutub dan memberi −24π. Latihan: "
        "hitung integrannya −3(x² + y²) pada segitiga (0, 0), (1, 0), (1, 1).",
        "Pembahasan tidak membahas koordinat lain seperti elips; kasus memakai kartesius dan kutub.",
        "Subbab ini memakai Subbab B dan koordinat kutub Buku 20 Bab 3.",
        "Memakai koordinat kartesius pada lingkaran sehingga batasnya menjadi akar.",
        S3,
    ),
    s(
        "Menghitung dan menafsirkan hasil",
        "Pembaca mampu menghitung hasil, lalu menafsirkan tandanya.",
        ["Perhitungan integral lipat", "Tafsir tanda hasil", "Contoh hasil −24π"],
        "Hasil integral lipat dihitung dengan batas yang sudah disusun, lalu tandanya ditafsirkan menurut orientasi batasnya. Tanda "
        "negatif menandakan putaran berlawanan arah baku.",
        "Pertama hitung integral lipatnya, lalu periksa tandanya, kemudian tafsirkan arah putarannya, misalnya hasil −24π.",
        "Contoh: hasil −24π pada lingkaran berjari-jari 2 menandakan putaran berlawanan arah medan pada arah baku. Latihan: "
        "tafsirkan hasil 12 pada kasus segitiga.",
        "Pembahasan tidak membahas tafsir fisis lanjutan; tafsirnya dibatasi pada arah putaran.",
        "Subbab ini memakai Subbab C dan Subbab A Bab 11.",
        "Membuang tanda negatif sehingga arah putarannya tertukar.",
        S1,
    ),
    s(
        "Verifikasi dan laporan kasus",
        "Pembaca mampu memverifikasi hasil, lalu menyusun laporan kasusnya.",
        ["Verifikasi dengan satu segmen", "Pemeriksaan tanda dan satuan", "Contoh laporan kasus"],
        "Hasil kasus diverifikasi dengan menghitung satu segmen pada jalur langsung atau dengan membandingkan dua bentuk teorema. "
        "Laporan memuat soal, integrannya, hasil, dan verifikasinya.",
        "Pertama verifikasi hasilnya, lalu susun laporannya, kemudian periksa tanda dan satuannya, misalnya laporan kasus.",
        "Contoh: laporan memuat integrannya −3(x² + y²), hasil −24π, dan verifikasi melalui perbandingan dua bentuk. Latihan: susun "
        "laporan untuk kasus segitiga.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini.",
        "Melaporkan hasil tanpa verifikasi sehingga kekeliruan tanda tidak terlacak.",
        S2,
    ),
)
