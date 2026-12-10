# -*- coding: utf-8 -*-
"""bab21_c17.py — Bab 17 Buku 21: Peta Keputusan Integral Garis, Permukaan, atau Lipat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 sampai §16.7 pemilihan rumus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 dan §6.6 pemilihan jenis integral."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Which Integral Do I Need*."

BAB = bab(
    "Peta Keputusan: Integral Garis, Permukaan, atau Lipat",
    "Bab ini menyusun kriteria pemilihan jenis integral berdasarkan besaran yang dicari.",
    "Tanpa integral medan vektor; peta keputusan dibatasi pada integral skalar dan integral lipat.",
    s(
        "Pertanyaan pertama: objek atau besaran",
        "Pembaca mampu memakai pertanyaan pertama peta keputusan, lalu menentukan objek perhitungannya.",
        [
            "Objek berupa kurva, permukaan, atau benda",
            "Besaran yang dicari pada objek itu",
            "Contoh massa kawat dan massa selimut",
        ],
        "Langkah pertama peta keputusan adalah menentukan objeknya: kurva, permukaan, atau benda berdimensi tiga. Objek itu "
        "langsung menunjuk jenis integral yang dipakai.",
        "Pertama tentukan objeknya, lalu tentukan besarannya, kemudian pilih jenis integralnya, misalnya massa kawat dan massa "
        "selimut.",
        "Contoh: massa kawat memakai integral garis, sedangkan massa selimut memakai integral permukaan. Latihan: tentukan jenis "
        "integral untuk massa benda pejal berkepadatan ruang.",
        "Pembahasan tidak membahas objek berupa titik; besaran pada titik dihitung tanpa integral.",
        "Subbab ini memakai kurva Bab 2 dan permukaan Bab 11 serta integral lipat Buku 19 Bab 4.",
        "Memilih integral lipat untuk besaran pada kurva, sehingga muncul peubah yang tidak diperlukan.",
        S1,
    ),
    s(
        "Pertanyaan kedua: dimensi wilayah",
        "Pembaca mampu memakai pertanyaan kedua, lalu mencocokkan dimensi wilayah dengan jenis integralnya.",
        [
            "Wilayah satu, dua, dan tiga dimensi",
            "Pencocokan dimensi dengan unsur integralnya",
            "Contoh kawat, selimut, dan balok",
        ],
        "Langkah kedua adalah mencocokkan dimensi wilayah dengan unsur integralnya. Unsur ds untuk kurva, dS untuk permukaan, dan "
        "dV untuk benda.",
        "Pertama ukur dimensi wilayahnya, lalu pilih unsurnya, kemudian susun integralnya, misalnya kawat, selimut, dan balok.",
        "Contoh: kawat memakai ds, selimut memakai dS, dan balok memakai dV. Latihan: tentukan unsur yang dipakai pada plat "
        "datar tipis.",
        "Pembahasan tidak membahas wilayah berdimensi pecahan seperti fractal; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A dan unsur integral Bab 8 serta Buku 19 Bab 2.",
        "Memakai dV pada wilayah dua dimensi, sehingga hasilnya bersatuan salah.",
        S2,
    ),
    s(
        "Pertanyaan ketiga: jenis kepadatan atau fungsi",
        "Pembaca mampu memakai pertanyaan ketiga, lalu memastikan satuan fungsi sesuai wilayahnya.",
        [
            "Kepadatan linier, permukaan, dan ruang",
            "Satuan fungsi yang sesuai",
            "Contoh kepadatan kg/m, kg/m², dan kg/m³",
        ],
        "Langkah ketiga adalah memeriksa satuan fungsi terhadap wilayahnya. Kepadatan linier bersatuan massa per panjang, "
        "kepadatan permukaan massa per luas, dan kepadatan ruang massa per volume.",
        "Pertama periksa satuan fungsinya, lalu cocokkan dengan wilayahnya, kemudian susun integralnya, misalnya tiga jenis "
        "kepadatan.",
        "Contoh: kepadatan 3 kg/m pada kawat 2 m memberi massa 6 kg, sedangkan kepadatan 3 kg/m² pada selimut 2 m² juga 6 kg. "
        "Latihan: tentukan satuan hasil untuk kepadatan ruang 3 kg/m³ pada balok 2 m³.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai.",
        "Subbab ini memakai Subbab B dan satuan Bab 6.",
        "Memakai satuan kepadatan ruang pada besaran permukaan, sehingga hasilnya tidak sesuai besarannya.",
        S3,
    ),
    s(
        "Peta keputusan dalam satu tabel",
        "Pembaca mampu memakai tabel peta keputusan, lalu memilih rumus untuk soal baru dalam satu langkah.",
        [
            "Baris objek dan kolom besaran",
            "Rumus yang tertulis pada setiap sel",
            "Contoh empat soal berbeda",
        ],
        "Tabel peta keputusan memuat objek pada barisnya dan besaran pada kolomnya. Setiap sel berisi rumus yang dipakai "
        "sehingga pemilihan tidak perlu diulang dari awal.",
        "Pertama tentukan barisnya, lalu tentukan kolomnya, kemudian bacalah rumusnya, misalnya empat soal berbeda.",
        "Contoh: sel massa kawat berisi ∫ρ ds, sedangkan sel massa selimut berisi ∬ρ dS. Latihan: bacakan rumus untuk luas "
        "permukaan parametrik.",
        "Pembahasan tidak membahas soal yang memerlukan dua jenis integral sekaligus; bentuk itu dipecah pada Bab 22.",
        "Subbab ini memakai Subbab A sampai C dan peta keputusan Bab 17.",
        "Membaca tabel tanpa memeriksa satuan fungsinya, sehingga rumus yang dipilih tidak sesuai.",
        S1,
    ),
    s(
        "Kasus batas: soal yang dapat dikerjakan dua cara",
        "Pembaca mampu mengenali soal yang dapat dikerjakan dua cara, lalu memilih cara yang lebih ringkas.",
        [
            "Luas permukaan yang juga dapat dihitung dengan integral lipat",
            "Perbandingan panjang langkah",
            "Contoh bidang datar",
        ],
        "Sebagian soal dapat dikerjakan dengan dua jenis integral dan memberi hasil sama. Pilihan dijatuhkan pada cara yang "
        "batasnya lebih sederhana.",
        "Pertama kerjakan dengan cara pertama, lalu periksa kemungkinan cara kedua, kemudian bandingkan panjang langkahnya, "
        "misalnya bidang datar.",
        "Contoh: luas bidang datar dapat dihitung sebagai luas proyeksi kali faktor kemiringan atau lewat integral permukaan. "
        "Latihan: bandingkan kedua cara untuk bidang z = 2x.",
        "Pembahasan tidak membahas pembuktian kesamaan kedua cara; kesamaannya dipakai sebagai pemeriksaan.",
        "Subbab ini memakai Subbab D dan menutup rangkaian peta keputusan.",
        "Memilih cara yang lebih panjang hanya karena sudah terbiasa, sehingga langkahnya berlipat.",
        S2,
    ),
)
