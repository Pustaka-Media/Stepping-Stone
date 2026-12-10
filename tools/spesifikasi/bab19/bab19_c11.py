# -*- coding: utf-8 -*-
"""bab19_c11.py — Bab 11 Buku 19: Volume Benda Ruang melalui Integral Lipat Tiga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 volume."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 volume dengan integral lipat tiga."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian volume benda ruang."

BAB = bab(
    "Volume Benda Ruang melalui Integral Lipat Tiga",
    "Bab ini menghitung volume ruang yang dibatasi permukaan melalui integral lipat tiga.",
    "Tanpa koordinat khusus; benda simetris radial dihitung lebih ringkas pada Buku 20.",
    s(
        "Volume sebagai integral fungsi tetap",
        "Pembaca mampu menghitung volume dengan integral fungsi tetap, lalu membandingkannya dengan hasil integral lipat dua.",
        [
            "Integran 1 pada benda ruang",
            "Perbandingan dengan integral lipat dua tinggi",
            "Contoh balok 2 × 3 × 4",
        ],
        "Volume benda ruang sama dengan integral lipat tiga fungsi tetap 1. Hasilnya harus sama dengan volume yang dihitung "
        "lewat integral lipat dua dari selisih permukaan atas dan bawah.",
        "Pertama tentukan batas ketiga arahnya, lalu integralkan fungsi 1, kemudian bandingkan dengan cara dua lapis, "
        "misalnya balok 2 × 3 × 4.",
        "Contoh: balok 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, 0 ≤ z ≤ 4 memiliki volume 24 baik lewat tiga lapis maupun dua lapis. Latihan: "
        "hitung volume balok 1 × 4 × 5 dengan kedua cara.",
        "Pembahasan tidak membahas benda berlubang; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai integral fungsi tetap Bab 7 dan Subbab A Bab 10.",
        "Memakai integran selain 1 lalu menyebut hasilnya volume, sehingga satuannya berubah.",
        S1,
    ),
    s(
        "Benda dengan batas atas berupa permukaan",
        "Pembaca mampu menentukan batas atas benda, lalu memilih urutan integrasi yang sesuai.",
        [
            "Batas z berupa fungsi x dan y",
            "Proyeksi benda pada bidang xy",
            "Contoh z dari 0 sampai 4 − x² − y²",
        ],
        "Benda dengan batas atas berupa permukaan memakai batas z yang bergantung x dan y. Proyeksinya pada bidang xy "
        "ditentukan oleh tempat batas atas itu menyentuh bidang z = 0.",
        "Pertama cari proyeksi bendanya, lalu tuliskan batas z, kemudian susun batas x dan y, misalnya z dari 0 sampai "
        "4 − x² − y² dengan proyeksi x² + y² ≤ 4.",
        "Contoh: benda di bawah z = 4 − x² − y² dan di atas bidang z = 0 memiliki volume 8π. Latihan: hitung volume benda di "
        "bawah z = 9 − x² − y².",
        "Pembahasan tidak membahas permukaan atas yang terlipat; bentuk itu dipecah menjadi beberapa bagian.",
        "Subbab ini memakai Subbab A dan permukaan grafik Buku 15 Bab 5.",
        "Memakai batas z konstan padahal permukaan atasnya melengkung, sehingga volumenya kelebihan.",
        S2,
    ),
    s(
        "Benda antara dua permukaan",
        "Pembaca mampu menghitung volume benda antara dua permukaan, lalu menentukan batas z dari selisihnya.",
        [
            "Batas bawah dan atas berupa permukaan",
            "Titik potong kedua permukaan sebagai proyeksi",
            "Contoh z = x² + y² dan z = 4",
        ],
        "Volume benda antara dua permukaan dihitung dengan batas z dari permukaan bawah ke permukaan atas. Proyeksinya "
        "adalah wilayah tempat kedua permukaan bertemu.",
        "Pertama cari titik potong kedua permukaan, lalu tentukan batas z-nya, kemudian susun batas x dan y, misalnya "
        "z dari x² + y² sampai 4.",
        "Contoh: benda antara z = x² + y² dan z = 4 memiliki volume 8π. Latihan: hitung volume antara z = x² + y² dan "
        "z = 9.",
        "Pembahasan tidak membahas permukaan yang bertemu di lebih dari satu kurva; bentuk itu dipecah.",
        "Subbab ini memakai Subbab B dan volume antara dua permukaan Bab 7.",
        "Menuliskan batas z dari 0 ke permukaan atas saja, sehingga bagian bawah bendanya terlewat.",
        S3,
    ),
    s(
        "Benda dengan batas samping miring",
        "Pembaca mampu menangani batas samping miring, lalu menyusun batas yang mengikuti kemiringannya.",
        [
            "Sisi miring pada bidang xz atau yz",
            "Batas yang berubah sepanjang satu arah",
            "Contoh limas dengan puncak di (1, 1, 1)",
        ],
        "Benda dengan sisi miring memiliki batas yang berubah sepanjang satu arah. Batas miring itu dituliskan sebagai fungsi "
        "peubah di luarnya, bukan sebagai konstanta.",
        "Pertama gambar sisi miringnya, lalu tentukan bidang yang memuatnya, kemudian susun batasnya, misalnya limas dengan "
        "puncak (1, 1, 1) dan alas persegi satuan.",
        "Contoh: limas berpuncak (1, 1, 1) dan beralas persegi 0 ≤ x, y ≤ 1 memiliki volume 1/3. Latihan: hitung volume limas "
        "berpuncak (2, 2, 2) dengan alas 0 ≤ x, y ≤ 2.",
        "Pembahasan tidak membahas benda dengan lebih dari satu sisi miring yang saling memotong; bentuk itu dipecah.",
        "Subbab ini memakai bidang Buku 15 Bab 12 dan Subbab B.",
        "Memakai batas tegak untuk semua sisi, sehingga bendanya berubah menjadi balok.",
        S1,
    ),
    s(
        "Pemeriksaan volume dengan rumus bangun ruang",
        "Pembaca mampu memeriksa volume dengan rumus bangun ruang, lalu menjelaskan selisih yang muncul.",
        [
            "Pembandingan dengan limas dan kerucut",
            "Pemeriksaan pada kasus khusus",
            "Contoh kerucut berjari-jari 1 dan tinggi 3",
        ],
        "Volume hasil integral diperiksa dengan rumus bangun ruang yang sudah dikenal. Bila bendanya bukan bangun dasar, "
        "pemeriksaan dilakukan pada kasus khusus yang menyerupai bangun dasar.",
        "Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya kerucut "
        "berjari-jari 1 dan tinggi 3.",
        "Contoh: kerucut berjari-jari 1 dan tinggi 3 memiliki volume π, sama dengan hasil integral lipat tiganya. Latihan: "
        "periksa volume limas beralas 2 × 2 dan tinggi 3.",
        "Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.",
        "Subbab ini memakai volume kerucut Buku 13 Bab 2 dan Subbab A sampai D.",
        "Menerima hasil integral tanpa pembanding, sehingga kekeliruan batas tidak terdeteksi.",
        S2,
    ),
    s(
        "Kasus batas: benda yang terbelah dua bidang",
        "Pembaca mampu memecah benda yang terbelah dua bidang, lalu menjumlahkan volume tiap bagian.",
        [
            "Bidang pemecah di tengah benda",
            "Penjumlahan dua integral lipat tiga",
            "Contoh bola yang dipotong bidang z = 0,5",
        ],
        "Benda yang terbelah dua bidang dihitung bagian demi bagian. Batas z pada tiap bagian berbeda, sehingga integralnya "
        "dijumlahkan, bukan digabung dalam satu batas.",
        "Pertama tentukan bidang pemecahnya, lalu susun batas tiap bagian, kemudian jumlahkan volumenya, misalnya bola satuan "
        "yang dipotong bidang z = 0,5.",
        "Contoh: bola satuan yang dipotong bidang z = 0,5 terbagi menjadi tutup bola dan bagian bawah yang dihitung "
        "terpisah. Latihan: tentukan batas z pada bagian bawah potongan itu.",
        "Pembahasan tidak membahas bidang pemecah miring; bentuk itu memerlukan penggantian peubah pada Bab 8.",
        "Subbab ini memakai Subbab B sampai E dan menutup rangkaian volume benda ruang.",
        "Menggabungkan dua bagian bervolume berbeda dalam satu batas z, sehingga salah satu bagiannya salah hitung.",
        S3,
    ),
)
