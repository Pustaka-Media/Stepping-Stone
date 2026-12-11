# -*- coding: utf-8 -*-
"""bab19_c20.py — Bab 20 Buku 19: Peta Keputusan: Memilih Urutan Integrasi dan Wilayah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 strategi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 strategi penulisan batas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian strategi memilih urutan."

BAB = bab(
    "Peta Keputusan: Memilih Urutan Integrasi dan Wilayah",
    "Bab ini menyusun kriteria pemilihan peubah integrasi pertama berdasarkan bentuk batas wilayah.",
    "Tanpa pemilihan sistem koordinat; keputusan itu menjadi milik Buku 20 Bab 11.",
    s(
        "Pertanyaan pertama: berapa dimensi wilayahnya",
        "Pembaca mampu menentukan dimensi wilayah lebih dahulu, lalu memilih jenis integral yang dipakai.",
        [
            "Wilayah bidang dan wilayah ruang",
            "Besaran yang dicari sebagai penentu kedua",
            "Contoh luas pelat dan volume benda",
        ],
        "Pertanyaan pertama selalu dimensi wilayahnya, karena dimensi itu menentukan jenis integral yang dipakai. Besaran "
        "yang dicari menjadi penentu kedua.",
        "Pertama tentukan dimensi wilayahnya, lalu tentukan besarannya, kemudian pilih integral lipat dua atau tiga, misalnya "
        "luas pelat dan volume benda.",
        "Contoh: luas pelat memakai integral lipat dua, sedangkan volume benda ruang memakai integral lipat tiga. Latihan: "
        "tentukan jenis integral untuk massa pelat.",
        "Pembahasan tidak membahas besaran yang dapat dihitung dengan kedua jenis integral; pilihan jatuh pada yang lebih "
        "sederhana.",
        "Subbab ini memakai Bab 7 dan Bab 11 serta peta keputusan Buku 01 Bab 1.",
        "Memilih integral lipat tiga untuk wilayah bidang, sehingga muncul batas yang tidak diperlukan.",
        S1,
    ),
    s(
        "Pertanyaan kedua: sisi mana yang paling mudah dijadikan batas dalam",
        "Pembaca mampu memilih sisi batas dalam, lalu menjelaskan alasan pilihannya.",
        [
            "Perbandingan sisi datar dan sisi lengkung",
            "Sisi yang tidak memerlukan akar",
            "Contoh wilayah antara y = x² dan y = 2x",
        ],
        "Batas dalam dipilih dari sisi wilayah yang bentuk fungsinya paling sederhana. Sisi yang memerlukan akar atau dua "
        "cabang dihindari bila ada pilihan lain.",
        "Pertama periksa bentuk setiap sisinya, lalu pilih sisi yang tanpa akar, kemudian susun batasnya, misalnya wilayah "
        "antara y = x² dan y = 2x.",
        "Contoh: wilayah antara y = x² dan y = 2x lebih mudah ditulis dengan y sebagai batas dalam. Latihan: bandingkan kedua "
        "pilihan untuk wilayah antara x = y² dan x = 4.",
        "Pembahasan tidak membahas sisi yang keduanya memerlukan akar; bentuk itu memakai pemecahan wilayah.",
        "Subbab ini memakai Subbab A dan wilayah tipe I serta tipe II Bab 4.",
        "Memilih sisi lengkung sebagai batas dalam, sehingga perhitungannya memerlukan akar yang tidak perlu.",
        S2,
    ),
    s(
        "Pertanyaan ketiga: apakah wilayah perlu dipecah",
        "Pembaca mampu menentukan kebutuhan pemecahan, lalu memilih titik pecahnya.",
        [
            "Sisi yang berganti fungsi",
            "Titik potong sebagai titik pecah",
            "Contoh wilayah berbentuk huruf L",
        ],
        "Wilayah perlu dipecah bila salah satu sisinya berganti fungsi. Titik pecahnya adalah titik potong tempat pergantian "
        "itu terjadi.",
        "Pertama periksa sisi wilayahnya, lalu cari titik potongnya, kemudian pecah wilayahnya, misalnya wilayah huruf L.",
        "Contoh: wilayah huruf L dengan sisi 2 perlu dipecah pada x = 1 menjadi dua bagian. Latihan: tentukan titik pecah "
        "wilayah di bawah y = x² dan di atas y = 0 dengan x sampai 2.",
        "Pembahasan tidak membahas wilayah dengan lebih dari dua titik pecah; bentuk itu dipecah berulang.",
        "Subbab ini memakai Subbab B dan pemecahan wilayah Bab 14.",
        "Menuliskan satu integral untuk wilayah yang sisinya berganti, sehingga sebagian wilayahnya terlewat.",
        S3,
    ),
    s(
        "Pertanyaan keempat: apakah ada simetri yang dapat dipakai",
        "Pembaca mampu memakai simetri wilayah, lalu menyederhanakan integralnya.",
        [
            "Simetri wilayah dan integran",
            "Suku yang langsung hilang",
            "Contoh x pada cakram berpusat di titik asal",
        ],
        "Simetri wilayah yang disertai integran ganjil membuat sebagian suku langsung hilang. Pemeriksaan itu dilakukan "
        "sebelum integrasi dimulai.",
        "Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian hilangkan suku ganjilnya, misalnya x "
        "pada cakram.",
        "Contoh: integran x pada cakram berpusat di titik asal bernilai nol sehingga tidak perlu dihitung. Latihan: periksa "
        "integran x y pada cakram yang sama.",
        "Pembahasan tidak membahas simetri terhadap garis miring; simetri dibatasi pada sumbu koordinat.",
        "Subbab ini memakai simetri Bab 6 dan Subbab A sampai C.",
        "Menyimpulkan integral nol tanpa memeriksa kegenapan integrannya.",
        S1,
    ),
    s(
        "Peta keputusan dalam satu tabel",
        "Pembaca mampu menyusun peta keputusan dalam satu tabel, lalu menerapkannya pada tiga soal berbeda.",
        [
            "Empat pertanyaan berurutan",
            "Pilihan tindakan pada setiap jawaban",
            "Contoh tiga soal dengan jalur berbeda",
        ],
        "Peta keputusan memuat empat pertanyaan berurutan tentang dimensi, sisi batas, pemecahan, dan simetri. Keempat "
        "jawaban itu menentukan bentuk integral yang ditulis.",
        "Pertama ajukan keempat pertanyaannya, lalu tuliskan integralnya, kemudian periksa hasilnya, misalnya soal luas, "
        "volume, dan massa.",
        "Contoh: soal luas wilayah lengkung berhenti pada pertanyaan pertama, sedangkan soal massa ruang melewati keempat "
        "pertanyaan. Latihan: susun jalur untuk soal volume bersisi miring.",
        "Pembahasan tidak membahas pemilihan koordinat khusus; keputusan itu ada pada Buku 20 Bab 11.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 01 Bab 1.",
        "Melewati pertanyaan simetri, sehingga perhitungannya menjadi jauh lebih panjang.",
        S2,
    ),
    s(
        "Kasus batas: soal yang dapat diselesaikan dua jalur",
        "Pembaca mampu menyelesaikan satu soal dengan dua jalur, lalu membandingkan hasil dan panjang langkahnya.",
        [
            "Jalur tipe I dan tipe II",
            "Kesamaan hasil sebagai pemeriksa",
            "Contoh segitiga 0 ≤ y ≤ 1 − x",
        ],
        "Sebagian soal dapat diselesaikan dengan dua jalur dan memberi hasil yang sama. Perbandingan itu dipakai sebagai "
        "pemeriksa, bukan sebagai keharusan.",
        "Pertama pilih satu jalur, lalu selesaikan dengan jalur lain, kemudian bandingkan hasilnya, misalnya segitiga "
        "0 ≤ y ≤ 1 − x.",
        "Contoh: segitiga 0 ≤ y ≤ 1 − x memberi luas 1/2 pada kedua jalur penulisan batas. Latihan: bandingkan kedua jalur "
        "untuk wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.",
        "Pembahasan tidak membahas soal yang hanya dapat diselesaikan satu jalur; contoh dibatasi pada wilayah sederhana.",
        "Subbab ini memakai Subbab A sampai E dan menutup peta keputusan.",
        "Menganggap kesamaan hasil membuktikan kebenaran cara, padahal keduanya dapat salah pada batas yang sama.",
        S3,
    ),
)
