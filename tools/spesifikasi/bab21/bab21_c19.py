# -*- coding: utf-8 -*-
"""bab21_c19.py — Bab 19 Buku 21: Latihan Terpadu Integral Permukaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.6 dan §16.7 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 latihan permukaan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Surface Integrals*."

BAB = bab(
    "Latihan Terpadu Integral Permukaan",
    "Bab ini melatih penilaian integral permukaan pada grafik, parametrik, dan permukaan implisit sederhana.",
    "Tanpa integral medan vektor; seluruh latihan memakai integran skalar.",
    s(
        "Latihan pada bidang datar",
        "Pembaca mampu menyelesaikan latihan bidang datar, lalu memakai faktor kemiringannya.",
        [
            "Faktor kemiringan yang konstan",
            "Batas persegi pada proyeksi",
            "Contoh f(x, y, z) = x pada bidang z = x + y",
        ],
        "Pada bidang datar, faktor kemiringannya konstan sehingga dapat dikeluarkan. Latihan ini melatih pemakaian unsur luas "
        "sebelum masuk ke permukaan melengkung.",
        "Pertama hitung faktor kemiringannya, lalu keluarkan, kemudian integralkan pada proyeksinya, misalnya f = x pada bidang "
        "z = x + y.",
        "Contoh: integral x pada bidang z = x + y di atas persegi satuan bernilai √3/2 ≈ 0,87. Latihan: hitung integral y pada "
        "bidang yang sama.",
        "Pembahasan tidak membahas bidang tegak; bentuk itu memakai proyeksi yang berbeda.",
        "Subbab ini memakai Subbab A Bab 10 dan Subbab B Bab 13.",
        "Mengeluarkan faktor kemiringan yang sebenarnya bergantung posisi pada permukaan melengkung.",
        S1,
    ),
    s(
        "Latihan pada silinder",
        "Pembaca mampu menyelesaikan latihan silinder, lalu memakai faktor jari-jarinya.",
        [
            "Parameterisasi sudut dan tinggi",
            "Faktor a yang konstan",
            "Contoh f(x, y, z) = z pada silinder berjari-jari 3",
        ],
        "Pada silinder, unsurnya konstan sebesar a du dv sehingga perhitungannya ringkas. Integran yang memuat z bergantung pada "
        "tingginya saja.",
        "Pertama parameterisasi silindernya, lalu keluarkan faktor a, kemudian integralkan, misalnya f = z pada silinder "
        "berjari-jari 3.",
        "Contoh: integral z pada silinder berjari-jari 3 dengan 0 ≤ z ≤ 2 bernilai 12π. Latihan: hitung integral x² pada "
        "silinder yang sama.",
        "Pembahasan tidak membahas silinder dengan sumbu lain; bentuk itu memakai parameterisasi bergeser.",
        "Subbab ini memakai Subbab C Bab 11 dan Subbab C Bab 9.",
        "Menggunakan keliling tanpa jari-jari, sehingga hasilnya terlalu kecil.",
        S2,
    ),
    s(
        "Latihan pada bola",
        "Pembaca mampu menyelesaikan latihan bola, lalu memakai parameterisasi sudut yang baku.",
        [
            "Parameterisasi dengan kolatitud",
            "Faktor ρ² sin φ",
            "Contoh f(x, y, z) = x² pada bola berjari-jari 2",
        ],
        "Pada bola, parameterisasi sudut memberi faktor ρ² sin φ dan integran berubah menjadi bentuk sudut. Simetri sering "
        "memperpendek perhitungan.",
        "Pertama parameterisasi bolanya, lalu ubah integrannya, kemudian integralkan pada batas sudutnya, misalnya f = x² pada "
        "bola berjari-jari 2.",
        "Contoh: integral x² pada bola berjari-jari 2 bernilai 64π/3. Latihan: hitung integral z² pada bola yang sama.",
        "Pembahasan tidak membahas bola yang hanya sebagian; bentuk itu memakai batas sudut terbatas.",
        "Subbab ini memakai Subbab B Bab 11 dan parameterisasi bola Buku 20 Bab 8.",
        "Memakai faktor ρ² sebagai pengganti ρ² sin φ, sehingga hasilnya terlalu besar.",
        S3,
    ),
    s(
        "Latihan pada permukaan implisit",
        "Pembaca mampu menyelesaikan latihan permukaan implisit, lalu memilih cabang yang tepat.",
        [
            "Penyelesaian satu peubah dari persamaan implisit",
            "Dua cabang dengan tanda berlawanan",
            "Contoh z² + x² = 1",
        ],
        "Permukaan implisit sederhana diselesaikan menjadi cabang eksplisit sebelum diintegralkan. Cabang yang dipakai ditentukan "
        "oleh batas soal.",
        "Pertama selesaikan persamaannya, lalu pilih cabangnya, kemudian integralkan pada proyeksinya, misalnya z² + x² = 1.",
        "Contoh: bidang x = 1 ditulis sebagai grafik x = f(y, z) sehingga dihitung pada proyeksi bidang yz. "
        "Latihan: tuliskan bidang y = 2 dengan cara yang sama.",
        "Pembahasan tidak membahas permukaan implisit yang tidak dapat diselesaikan; bentuk itu memakai Bab 11.",
        "Subbab ini memakai Subbab D Bab 13 dan Subbab A Bab 11.",
        "Mengambil satu cabang saja pada permukaan dua cabang, sehingga hasilnya setengah.",
        S1,
    ),
    s(
        "Latihan dengan pemotongan permukaan",
        "Pembaca mampu menyelesaikan latihan dengan pemotongan, lalu memeriksa jumlah luas setiap bagiannya.",
        [
            "Permukaan yang dipotong bidang datar",
            "Batas irisan pada proyeksi",
            "Contoh bola yang dipotong z = 1",
        ],
        "Permukaan yang dipotong bidang datar dihitung per bagian dengan batas irisan. Pemeriksaan luas totalnya memastikan "
        "bagian yang terpotong tidak terlewat.",
        "Pertama cari irisan pemotongnya, lalu tentukan batas tiap bagian, kemudian jumlahkan hasilnya, misalnya bola yang "
        "dipotong z = 1.",
        "Contoh: tutup bola berjari-jari 2 di atas z = 1 memiliki luas 4π. Latihan: hitung luas tutup bola berjari-jari 3 di atas "
        "z = 1.",
        "Pembahasan tidak membahas potongan miring; bentuk itu memerlukan batas yang lebih rumit.",
        "Subbab ini memakai Subbab B Bab 13 dan Subbab B Bab 9.",
        "Memakai luas bola penuh untuk tutup yang terpotong, sehingga hasilnya terlalu besar.",
        S2,
    ),
    s(
        "Laporan hasil latihan permukaan",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        [
            "Parameterisasi, unsur, integrannya, batas, dan hasil",
            "Pemeriksaan dengan luas permukaan",
            "Contoh laporan pada silinder",
        ],
        "Laporan latihan permukaan memuat parameterisasi, unsur luas, integrannya, batasnya, dan hasil akhirnya. Kelima bagian "
        "itu diperiksa satu per satu sebelum laporan ditutup.",
        "Pertama tuliskan parameterisasinya, lalu unsurnya, kemudian integrannya, lalu batasnya, dan terakhir hasilnya, misalnya "
        "laporan pada silinder.",
        "Contoh: laporan pada silinder memuat parameterisasi sudut, unsur a du dv, integrannya, batasnya, dan hasil 12π. Latihan: "
        "susun laporan untuk latihan pada bola.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan permukaan.",
        "Melaporkan hasil akhir tanpa menyertakan unsur luas yang dipakai.",
        S3,
    ),
)
