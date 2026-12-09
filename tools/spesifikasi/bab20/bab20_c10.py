# -*- coding: utf-8 -*-
"""bab20_c10.py — Bab 10 Buku 20: Batas Integrasi dan Pemilihan Batas yang Efisien."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8 penentuan batas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3 batas pada koordinat khusus."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Setting Up Limits*, bagian batas pada koordinat lengkung."

BAB = bab(
    "Batas Integrasi dan Pemilihan Batas yang Efisien",
    "Bab ini melatih menentukan batas integrasi dari gambar wilayah pada tiap sistem koordinat.",
    "Tanpa integral garis dan permukaan; batas di sini tetap batas wilayah lipat.",
    s(
        "Membaca batas dari gambar wilayah bidang",
        "Pembaca mampu membaca batas dari gambar wilayah bidang, lalu memilih batas dalam yang tepat.",
        [
            "Panah dari kutub ke tepi wilayah",
            "Selang sudut dari arah sapuan",
            "Contoh daerah di kuadran pertama di dalam r = 1",
        ],
        "Batas kutub dibaca dengan menarik sinar dari kutub ke tepi wilayah. Ujung dalam sinar memberi batas bawah r dan "
        "ujung luarnya memberi batas atas r.",
        "Pertama gambar wilayahnya, lalu tarik sinar dari kutub, kemudian baca kedua ujungnya, misalnya daerah kuadran "
        "pertama di dalam r = 1.",
        "Contoh: daerah kuadran pertama di dalam r = 1 memakai batas r dari 0 sampai 1 dan θ dari 0 sampai π/2. Latihan: "
        "tentukan batas daerah kuadran kedua di dalam r = 2.",
        "Pembahasan tidak membahas wilayah yang tidak memuat kutub; bentuk itu memakai batas r bawah positif.",
        "Subbab ini memakai Subbab C Bab 3 dan Subbab A Bab 1.",
        "Memakai batas r dari nol pada wilayah yang tidak menyentuh kutub, sehingga sebagian wilayah tambahan ikut terhitung.",
        S1,
    ),
    s(
        "Batas pada koordinat silinder",
        "Pembaca mampu menyusun batas silinder, lalu memilih peubah luar yang sesuai.",
        [
            "Batas z dari permukaan bawah ke atas",
            "Batas r dari sumbu z ke tepi alas",
            "Contoh tabung dengan alas cakram",
        ],
        "Pada koordinat silinder, batas z dibaca dari permukaan bawah ke atas, sedangkan batas r dan θ dibaca dari alasnya. "
        "Peubah luar yang dipilih hendaknya membuat batasnya konstan.",
        "Pertama tentukan alas bendanya, lalu baca batas z-nya, kemudian susun batas r dan θ, misalnya tabung dengan alas "
        "cakram.",
        "Contoh: tabung berjari-jari 1 dan tinggi 2 memakai batas z dari 0 sampai 2, r dari 0 sampai 1, dan θ penuh. Latihan: "
        "susun batas untuk benda di bawah z = 4 − r².",
        "Pembahasan tidak membahas alas yang tidak berbentuk cakram; bentuk itu memakai batas r yang bergantung sudut.",
        "Subbab ini memakai Subbab C Bab 6 dan Subbab A.",
        "Membaca batas r dari gambar tampak atas tanpa memperhatikan ketinggian z.",
        S2,
    ),
    s(
        "Batas pada koordinat bola",
        "Pembaca mampu menyusun batas bola, lalu membaca kolatitud dari gambar potongan melintang.",
        [
            "Batas ρ dari titik asal ke permukaan",
            "Batas φ dari sumbu z ke tepi benda",
            "Contoh irisan bola di dalam kerucut",
        ],
        "Pada koordinat bola, batas ρ dibaca dari titik asal ke permukaan luar, sedangkan batas φ dibaca pada potongan "
        "melintang dari sumbu z ke tepi bendanya.",
        "Pertama gambar potongan melintangnya, lalu baca batas φ, kemudian susun batas ρ dan θ, misalnya irisan bola di dalam "
        "kerucut.",
        "Contoh: irisan bola berjari-jari 2 di dalam kerucut φ = π/4 memakai ρ dari 0 sampai 2 dan φ dari 0 sampai π/4. "
        "Latihan: susun batas untuk irisan bola berjari-jari 3 di dalam kerucut φ = π/6.",
        "Pembahasan tidak membahas benda yang tidak memuat titik asal; bentuk itu memakai batas ρ bawah positif.",
        "Subbab ini memakai Subbab B Bab 8 dan Subbab A.",
        "Membaca batas φ dari gambar tampak atas, sehingga nilainya tertukar dengan θ.",
        S3,
    ),
    s(
        "Batas yang bergantung sudut",
        "Pembaca mampu menangani batas yang bergantung sudut, lalu memeriksa tanda nilainya di seluruh selang.",
        [
            "Batas r berupa fungsi sudut",
            "Pemeriksaan nilai positif pada selang",
            "Contoh r dari 0 sampai 2 cos θ",
        ],
        "Sebagian wilayah memiliki batas r yang bergantung sudut. Batas seperti itu harus bernilai tak negatif pada seluruh "
        "selang sudutnya.",
        "Pertama tentukan selang sudut yang membuat batasnya tak negatif, lalu susun batas r-nya, kemudian periksa pada "
        "beberapa sudut, misalnya r dari 0 sampai 2 cos θ.",
        "Contoh: batas r dari 0 sampai 2 cos θ hanya sah pada −π/2 ≤ θ ≤ π/2 karena di luar selang itu batasnya negatif. "
        "Latihan: tentukan selang sah untuk batas r = 1 + sin θ.",
        "Pembahasan tidak membahas batas yang berubah tanda di tengah selang; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A dan B serta Subbab C Bab 3.",
        "Memakai selang sudut penuh pada batas yang bernilai negatif di sebagian selang.",
        S1,
    ),
    s(
        "Memilih batas yang paling efisien",
        "Pembaca mampu membandingkan dua susunan batas, lalu memilih yang paling sedikit batas bergantungnya.",
        [
            "Perbandingan jumlah batas bergantung",
            "Pengaruh pilihan peubah luar",
            "Contoh benda di bawah z = r dan di atas z = r²",
        ],
        "Susunan batas yang efisien memiliki batas konstan sebanyak mungkin. Perbandingan dilakukan dengan menghitung berapa "
        "banyak batas yang masih memuat peubah.",
        "Pertama susun batas pada dua urutan, lalu hitung batas bergantungnya, kemudian pilih yang paling sedikit, misalnya "
        "benda antara z = r² dan z = r.",
        "Contoh: benda antara z = r² dan z = r memakai batas z dari r² sampai r dengan r dari 0 sampai 1. Latihan: bandingkan "
        "dengan susunan batas yang memakai r sebagai batas luar.",
        "Pembahasan tidak membahas pemilihan sistem koordinat; keputusan itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 19 Bab 20.",
        "Memilih susunan batas dengan batas bergantung terbanyak karena terbiasa pada urutan baku.",
        S2,
    ),
    s(
        "Kasus batas: wilayah yang terbelah pada satu sistem",
        "Pembaca mampu mengenali wilayah yang terbelah, lalu memilih sistem lain yang membuatnya utuh.",
        [
            "Wilayah terbelah pada batas r",
            "Sistem lain yang menyatukannya",
            "Contoh daerah di luar r = 1 dan di dalam r = 2 cos θ",
        ],
        "Sebagian wilayah terbelah dua pada satu sistem koordinat, tetapi utuh pada sistem lain. Pemilihan sistem yang tepat "
        "menghindari pemecahan integral.",
        "Pertama periksa apakah wilayahnya terbelah, lalu coba sistem lain, kemudian bandingkan hasilnya, misalnya daerah di "
        "luar r = 1 dan di dalam r = 2 cos θ.",
        "Contoh: daerah di luar r = 1 dan di dalam r = 2 cos θ terbelah dua pada batas r tetapi tetap perlu dua bagian karena "
        "kedua kurvanya berpotongan. Latihan: tentukan titik potong r = 1 dan r = 2 cos θ.",
        "Pembahasan tidak membahas perbandingan panjang aljabar secara rinci; pilihan didasarkan pada bentuk batasnya.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian batas integrasi.",
        "Memaksa satu integral pada wilayah yang terbelah, sehingga sebagian wilayahnya terlewat.",
        S3,
    ),
)
