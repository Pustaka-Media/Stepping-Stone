# -*- coding: utf-8 -*-
"""bab19_c15.py — Bab 15 Buku 19: Kesalahan Umum Penulisan Batas Integral Lipat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 kesalahan batas."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 pemeriksaan batas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian kesalahan yang sering terjadi."

BAB = bab(
    "Kesalahan Umum Penulisan Batas Integral Lipat",
    "Bab ini menghimpun kesalahan seperti batas yang tertukar, peubah terlewat, dan wilayah yang salah digambar.",
    "Tanpa pembahasan galat pembulatan; bab ini dibatasi pada kekeliruan penulisan batas dan tafsirnya.",
    s(
        "Batas yang tertukar",
        "Pembaca mampu mengenali batas tertukar, lalu memperbaikinya dengan memeriksa hasilnya.",
        [
            "Gejala batas tertukar berupa hasil negatif",
            "Pemeriksaan dengan titik uji",
            "Contoh y dari x sampai x² pada x dari 0 sampai 1",
        ],
        "Batas tertukar menghasilkan integral dengan tanda berlawanan pada integran tetap positif. Gejalanya mudah dikenali "
        "dari hasil negatif pada besaran yang seharusnya positif.",
        "Pertama periksa tanda hasilnya, lalu periksa titik uji di dalam wilayah, kemudian tukar batas yang salah, misalnya "
        "y dari x sampai x² pada 0 ≤ x ≤ 1.",
        "Contoh: batas y dari x sampai x² pada 0 ≤ x ≤ 1 memberi luas −1/6, sedangkan urutan yang benar memberi 1/6. Latihan: "
        "perbaiki batas y dari 2x sampai 0 pada 0 ≤ x ≤ 1.",
        "Pembahasan tidak membahas integran yang memang bertanda negatif; pemeriksaan dilakukan pada integran positif.",
        "Subbab ini memakai Subbab A Bab 3 dan pemeriksaan tanda Bab 7.",
        "Menerima hasil negatif sebagai luas karena langkah integralnya sudah benar.",
        S1,
    ),
    s(
        "Peubah yang terlewat pada batas",
        "Pembaca mampu mengenali batas yang kehilangan peubah, lalu menuliskannya kembali dengan lengkap.",
        [
            "Batas yang seharusnya memuat peubah luar",
            "Gejala batas berbentuk konstanta yang salah",
            "Contoh batas y dari 0 sampai x²",
        ],
        "Batas dalam yang seharusnya memuat peubah luar tetapi ditulis tetap membuat wilayahnya berubah menjadi persegi. "
        "Kekeliruan itu dikenali dengan memeriksa apakah batas dalam masih memuat peubah luarnya.",
        "Pertama periksa batas dalamnya, lalu cocokkan dengan persamaan sisi wilayahnya, kemudian tuliskan kembali batasnya, "
        "misalnya y dari 0 sampai x².",
        "Contoh: batas y dari 0 sampai 1 pada wilayah di bawah y = x² hanya benar pada x = 1. Latihan: perbaiki batas y dari 0 "
        "sampai 4 pada wilayah di bawah y = x² dengan x dari 0 sampai 2.",
        "Pembahasan tidak membahas batas yang memang konstan; bentuk itu sah pada persegi panjang.",
        "Subbab ini memakai batas berganda Bab 3 dan Subbab A.",
        "Memakai batas konstan pada wilayah bersisi lengkung, sehingga sebagian wilayahnya hilang.",
        S2,
    ),
    s(
        "Wilayah yang salah digambar",
        "Pembaca mampu memeriksa gambar wilayah, lalu mencocokkannya dengan ketaksamaan batasnya.",
        [
            "Pemeriksaan titik sudut wilayah",
            "Pemeriksaan arah pembukaan kurva",
            "Contoh y = x² dan y = 2 − x",
        ],
        "Gambar wilayah yang keliru menghasilkan batas yang keliru pula. Pemeriksaan dilakukan dengan mencocokkan titik sudut "
        "dan arah pembukaan kurvanya dengan ketaksamaan yang dipakai.",
        "Pertama gambar wilayahnya, lalu periksa titik sudutnya, kemudian cocokkan dengan ketaksamaan batasnya, misalnya "
        "wilayah antara y = x² dan y = 2 − x.",
        "Contoh: wilayah antara y = x² dan y = 2 − x berpotongan di (−2, 4) dan (1, 1). Latihan: tentukan titik potong "
        "y = x² dan y = 3 − 2x.",
        "Pembahasan tidak membahas gambar berskala; pemeriksaan dilakukan lewat titik potong dan tanda ketaksamaan.",
        "Subbab ini memakai Subbab B dan grafik fungsi Buku 02 Bab 3.",
        "Menggambar parabola terbuka ke arah yang salah, sehingga batas atas dan bawahnya tertukar.",
        S3,
    ),
    s(
        "Lupa faktor Jacobian",
        "Pembaca mampu memeriksa keberadaan faktor Jacobian, lalu menjelaskan akibat kelalaiannya.",
        [
            "Faktor r pada koordinat kutub",
            "Akibat kelalaian pada nilai akhir",
            "Contoh cakram satuan dengan integran 1",
        ],
        "Setiap penggantian peubah menuntut faktor Jacobian pada unsur luas atau volumenya. Kelalaian faktor itu membuat "
        "hasilnya menyimpang, biasanya terlalu kecil.",
        "Pertama periksa apakah peubahnya diganti, lalu periksa faktor Jacobiannya, kemudian kalikan unsur luasnya, misalnya "
        "faktor r pada koordinat kutub.",
        "Contoh: cakram satuan dengan integran 1 bernilai π dengan faktor r, tetapi hanya 1 tanpa faktor itu. Latihan: hitung "
        "cakram berjari-jari 2 dengan dan tanpa faktor r.",
        "Pembahasan tidak membahas penurunan faktor Jacobian; penurunannya ada pada Bab 8 dan Buku 20.",
        "Subbab ini memakai faktor Jacobian Bab 8 dan Subbab C Bab 2.",
        "Mengganti peubah tanpa menambahkan faktor Jacobian, sehingga hasilnya bukan luas yang dicari.",
        S1,
    ),
    s(
        "Batas luar yang masih memuat peubah",
        "Pembaca mampu mengenali batas luar yang belum selesai, lalu menyusun ulang integralnya.",
        [
            "Batas terluar harus konstan",
            "Penyusunan ulang urutan",
            "Contoh x dari 0 sampai y dengan y dari 0 sampai 2",
        ],
        "Batas terluar suatu integral lipat harus konstan, karena hasil akhirnya berupa bilangan. Batas luar yang masih "
        "memuat peubah menandakan urutannya belum disusun dengan benar.",
        "Pertama periksa batas terluarnya, lalu pilih peubah luar yang tepat, kemudian susun ulang batasnya, misalnya x dari "
        "0 sampai y dengan y dari 0 sampai 2.",
        "Contoh: batas x dari 0 sampai y dan y dari 0 sampai 2 sudah benar karena batas luarnya konstan. Latihan: susun ulang "
        "batas y dari 0 sampai 2x dengan x dari 0 sampai 1.",
        "Pembahasan tidak membahas wilayah yang tidak dapat ditulis dengan batas luar konstan; bentuk itu dipecah.",
        "Subbab ini memakai Subbab A Bab 3 dan pertukaran urutan Bab 5.",
        "Melaporkan hasil yang masih memuat peubah sebagai jawaban akhir.",
        S2,
    ),
    s(
        "Menukar urutan tanpa mengubah batas",
        "Pembaca mampu memperbaiki pertukaran urutan yang salah, lalu menyesuaikan batasnya.",
        [
            "Penyesuaian batas setelah pertukaran",
            "Pemeriksaan nilai akhir",
            "Contoh segitiga 0 ≤ y ≤ x ≤ 1",
        ],
        "Menukar lambang diferensial tanpa mengubah batas akan mengubah wilayahnya. Batas baru harus dibaca ulang dari "
        "wilayah yang sama.",
        "Pertama gambar wilayahnya, lalu baca batas dengan arah baru, kemudian periksa nilai akhirnya, misalnya segitiga "
        "0 ≤ y ≤ x ≤ 1.",
        "Contoh: segitiga 0 ≤ y ≤ x ≤ 1 berubah menjadi x dari y sampai 1 setelah urutan ditukar. Latihan: tukar urutan pada "
        "wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.",
        "Pembahasan tidak membahas wilayah yang terbelah setelah ditukar; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai Subbab B Bab 5 dan Subbab A.",
        "Menukar urutan dengan batas yang tetap, sehingga nilai integralnya berubah.",
        S3,
    ),
    s(
        "Menyimpulkan hasil tanpa taksiran",
        "Pembaca mampu memeriksa hasil dengan taksiran, lalu menolak hasil yang berada di luar selangnya.",
        [
            "Taksiran bawah dan atas",
            "Pemeriksaan satuan hasil",
            "Contoh luas 32/3 pada wilayah antara y = x² dan y = 4",
        ],
        "Hasil integral lipat sebaiknya diperiksa dengan taksiran bawah dan atasnya serta satuannya. Hasil di luar selang "
        "taksiran atau bersatuan salah pasti keliru.",
        "Pertama tentukan selang taksirannya, lalu periksa satuannya, kemudian bandingkan hasilnya, misalnya luas 32/3 pada "
        "wilayah antara y = x² dan y = 4.",
        "Contoh: luas 32/3 terletak antara luas persegi 4 × 4 = 16 dan setengahnya, sehingga masuk akal. Latihan: periksa "
        "hasil 40 untuk luas wilayah yang sama.",
        "Pembahasan tidak membahas taksiran yang lebih tajam; taksiran dipakai hanya sebagai penyaring kekeliruan besar.",
        "Subbab ini memakai Subbab A sampai F dan menutup rangkaian kesalahan penulisan batas.",
        "Menerima jawaban akhir tanpa pemeriksaan taksiran maupun satuan.",
        S1,
    ),
)
