# -*- coding: utf-8 -*-
"""bab21_c18.py — Bab 18 Buku 21: Latihan Terpadu Integral Garis Skalar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 latihan garis."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Scalar Line Integrals*."

BAB = bab(
    "Latihan Terpadu Integral Garis Skalar",
    "Bab ini menggabungkan berbagai bentuk kurva dan integrand dalam satu rangkaian latihan integral garis.",
    "Tanpa medan vektor dan tanpa aplikasi momen; keduanya berada di luar batas buku ini.",
    s(
        "Latihan pada ruas garis",
        "Pembaca mampu menyelesaikan latihan ruas garis, lalu memeriksa hasilnya dengan panjang ruasnya.",
        [
            "Ruas dengan parameter sederhana",
            "Integran linear pada ruas",
            "Contoh f(x, y) = x y pada ruas (0, 0) ke (2, 1)",
        ],
        "Pada ruas garis, panjang turunannya konstan sehingga perhitungannya paling ringkas. Latihan ini menjadi pemanasan "
        "sebelum kurva melengkung.",
        "Pertama parameterisasi ruasnya, lalu ubah integrannya, kemudian kalikan dengan panjang ruasnya, misalnya f = x y.",
        "Contoh: integral x y pada ruas (0, 0) ke (2, 1) bernilai 2√5/3 ≈ 1,49. Latihan: hitung integral x + y pada ruas yang "
        "sama.",
        "Pembahasan tidak membahas ruas dengan arah berlawanan; arah tidak memengaruhi integral skalar.",
        "Subbab ini memakai Subbab B Bab 3 dan Subbab A Bab 4.",
        "Mengalikan integrannya dengan panjang proyeksi pada sumbu x, sehingga nilainya terlalu kecil.",
        S1,
    ),
    s(
        "Latihan pada lingkaran",
        "Pembaca mampu menyelesaikan latihan lingkaran, lalu memakai identitas sudut ganda.",
        [
            "Parameterisasi sudut pada lingkaran",
            "Integran kuadrat dan pangkat tiga",
            "Contoh f(x, y) = x² + y² pada lingkaran satuan",
        ],
        "Pada lingkaran satuan, jumlah kuadrat koordinatnya selalu satu sehingga integrannya menyederhana. Integran pangkat "
        "tinggi memerlukan identitas sudut bertingkat.",
        "Pertama parameterisasi lingkarannya, lalu sederhanakan integrannya, kemudian integralkan pada 0 sampai 2π, misalnya "
        "f = x² + y².",
        "Contoh: integral x² + y² pada lingkaran satuan bernilai 2π karena integrannya tetap 1. Latihan: hitung integral x³ pada "
        "lingkaran yang sama.",
        "Pembahasan tidak membahas lingkaran yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.",
        "Subbab ini memakai Subbab C Bab 3 dan identitas sudut Buku 02 Bab 6.",
        "Menganggap integral x³ pada lingkaran penuh bernilai bukan nol karena fungsinya ganjil.",
        S2,
    ),
    s(
        "Latihan pada kurva parabola",
        "Pembaca mampu menyelesaikan latihan parabola, lalu memakai substitusi pada unsurnya.",
        [
            "Parameterisasi x = t dan y = t²",
            "Unsur akar dari turunan parameternya",
            "Contoh f(x, y) = y pada parabola 0 ≤ x ≤ 1",
        ],
        "Pada parabola, unsur akarnya memuat bentuk satu ditambah empat kuadrat parameter. Substitusi sering diperlukan untuk "
        "menyelesaikan integralnya.",
        "Pertama parameterisasi parabolanya, lalu susun unsurnya, kemudian integralkan dengan substitusi, misalnya f = y pada "
        "0 ≤ x ≤ 1.",
        "Contoh: panjang parabola y = x² dari x = 0 sampai x = 1 adalah ≈ 1,479. Latihan: susun integral f = x pada parabola "
        "yang sama.",
        "Pembahasan tidak membahas parabola yang tidak dapat ditulis sebagai fungsi x; bentuk itu memakai parameter lain.",
        "Subbab ini memakai Subbab D Bab 1 dan substitusi Buku 11 Bab 2.",
        "Menganggap panjang parabola sama dengan panjang talibusurnya, sehingga hasilnya terlalu besar.",
        S3,
    ),
    s(
        "Latihan pada kurva ruang",
        "Pembaca mampu menyelesaikan latihan kurva ruang, lalu memeriksa unsur ds pada tiga komponen.",
        [
            "Heliks dan garis ruang",
            "Integran yang memuat z",
            "Contoh f(x, y, z) = x + z pada heliks",
        ],
        "Kurva ruang memakai parameter dengan tiga komponen sehingga unsurnya memuat ketiga turunannya. Integran yang memuat z "
        "berubah menjadi parameter tingginya.",
        "Pertama parameterisasi kurvanya, lalu susun unsurnya, kemudian integralkan pada batas parameternya, misalnya f = x + z "
        "pada heliks.",
        "Contoh: integral x + z pada heliks r(t) = (cos t, sin t, t) dengan 0 ≤ t ≤ 2π bernilai 2√2π² ≈ 27,9. Latihan: hitung "
        "integral z² pada heliks yang sama.",
        "Pembahasan tidak membahas heliks dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.",
        "Subbab ini memakai Subbab C Bab 2 dan kurva ruang Buku 15 Bab 3.",
        "Menghitung unsur ds dari dua komponen saja, sehingga hasilnya terlalu kecil.",
        S1,
    ),
    s(
        "Latihan dengan pemotongan lintasan",
        "Pembaca mampu menyelesaikan latihan dengan pemotongan, lalu memeriksa jumlah panjang setiap ruasnya.",
        [
            "Lintasan bersegmen dan bersudut",
            "Parameterisasi terpisah tiap ruas",
            "Contoh segitiga satuan",
        ],
        "Lintasan bersudut dipotong di titik sudutnya lalu dijumlahkan. Pemeriksaan panjang totalnya memastikan tidak ada ruas "
        "yang terlewat.",
        "Pertama potong lintasannya, lalu parameterisasi tiap ruas, kemudian jumlahkan hasilnya, misalnya segitiga satuan.",
        "Contoh: integral f = 1 pada segitiga (0, 0), (1, 0), (0, 1) bernilai 2 + √2 ≈ 3,41, sebesar kelilingnya. Latihan: "
        "hitung integral x pada segitiga yang sama.",
        "Pembahasan tidak membahas lintasan yang berpotongan di tengah; bentuk itu dipecah pada titik potongnya.",
        "Subbab ini memakai Subbab C Bab 4 dan Subbab A.",
        "Menjumlahkan panjang kedua ruas tanpa memeriksa ruas ketiga pada lintasan bersudut.",
        S2,
    ),
    s(
        "Latihan dengan integran yang memerlukan identitas",
        "Pembaca mampu menyelesaikan latihan beridentitas, lalu memilih identitas yang tepat.",
        [
            "Identitas sudut ganda dan setengah sudut",
            "Integran hasil kali sinus dan kosinus",
            "Contoh f(x, y) = x² y² pada lingkaran satuan",
        ],
        "Sebagian integran pada lingkaran memerlukan identitas sudut untuk diselesaikan. Pemilihan identitas yang tepat "
        "memperpendek perhitungan.",
        "Pertama ubah integrannya ke bentuk sudut, lalu pilih identitasnya, kemudian integralkan, misalnya f = x² y² pada "
        "lingkaran satuan.",
        "Contoh: integral x² y² pada lingkaran satuan bernilai π/4. Latihan: hitung integral x⁴ pada lingkaran yang sama.",
        "Pembahasan tidak membahas identitas sudut lipat tiga; bentuk itu jarang muncul pada latihan.",
        "Subbab ini memakai Subbab B dan identitas sudut Buku 02 Bab 6.",
        "Mengintegralkan hasil kali sinus dan kosinus pada satu putaran sebagai nilai bukan nol.",
        S3,
    ),
    s(
        "Latihan menemukan kesalahan pada penyelesaian",
        "Pembaca mampu menemukan kesalahan pada penyelesaian yang disediakan, lalu menuliskan perbaikannya.",
        [
            "Penyelesaian yang memuat satu kesalahan",
            "Penelusuran kesalahan sampai ke unsur ds",
            "Contoh kesalahan pada integral sepanjang lingkaran",
        ],
        "Sebagian penyelesaian latihan memuat satu kesalahan tersembunyi pada parameterisasi atau unsurnya. Penelusuran "
        "dilakukan dari hasil akhir mundur ke langkah yang keliru.",
        "Pertama periksa hasil akhirnya, lalu telusuri unsurnya, kemudian perbaiki langkah yang keliru, misalnya kesalahan pada "
        "integral sepanjang lingkaran.",
        "Contoh: penyelesaian yang memakai ds = dθ pada lingkaran berjari-jari 2 terlalu kecil faktor duanya. Latihan: perbaiki "
        "penyelesaian yang memakai batas 0 sampai π untuk lingkaran penuh.",
        "Pembahasan tidak membahas penyelesaian dengan dua kesalahan sekaligus; setiap contoh memuat satu kesalahan.",
        "Subbab ini memakai Subbab A sampai F dan kesalahan umum Bab 16.",
        "Mempercayai penyelesaian yang disediakan tanpa menelusuri unsurnya.",
        S1,
    ),
)
