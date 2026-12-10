# -*- coding: utf-8 -*-
"""bab37_c01.py — Bab 1 Buku 37: Pengantar Sistem PDB dan Notasinya."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of Differential Equations*, istilah dan bentuk sistem."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem terkait."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Introduction to Systems*, peubah keadaan dan penulisan vektor."

BAB = bab(
    "Pengantar Sistem Persamaan Diferensial dan Notasinya",
    "Bab ini memperkenalkan sistem persamaan diferensial sebagai beberapa persamaan yang harus dipenuhi bersama-sama, beserta "
    "notasi vektor yang dipakai sepanjang buku.",
    "Pembahasan dibatasi pada sistem orde satu dengan dua peubah. Sistem berpeubah banyak dan sistem orde tinggi hanya "
    "disinggung sebagai perluasan.",
    s(
        "Mengapa satu persamaan tidak cukup",
        "Pembaca mampu menjelaskan kapan suatu persoalan menuntut sistem, bukan satu persamaan.",
        ["Besaran yang saling memengaruhi", "Dua laju sekaligus", "Ketergantungan dua arah"],
        "Suatu persoalan menuntut sistem ketika dua besaran atau lebih saling memengaruhi sehingga laju masing-masing bergantung "
        "pada nilai besaran lainnya. Satu persamaan tidak dapat memuat ketergantungan dua arah semacam itu.",
        "Daftar besaran yang berubah, periksa apakah lajunya saling bergantung, lalu tetapkan perlunya sistem.",
        "Contoh: jumlah pemangsa menentukan laju perubahan mangsa dan sebaliknya sehingga diperlukan dua persamaan. Latihan: "
        "tentukan apakah pendinginan dua bejana yang bersentuhan menuntut sistem.",
        "Pembahasan tidak membahas sistem berpersamaan banyak; dua persamaan dipakai sebagai contoh utama.",
        "Subbab ini melanjutkan persamaan tunggal Buku 35 dan Buku 36 serta membuka cara pandang sistem.",
        "Menuliskan dua persamaan terpisah padahal keduanya saling bergantung sehingga penyelesaiannya tidak sah.",
        S1,
    ),
    s(
        "Notasi vektor dan peubah keadaan",
        "Pembaca mampu menuliskan sistem dalam notasi vektor dan menamai peubah keadaannya.",
        ["Vektor keadaan", "Turunan vektor", "Penulisan ringkas"],
        "Sistem ditulis ringkas dengan mengumpulkan peubahnya menjadi vektor keadaan x, sehingga sistem menjadi x' = F(x, t). "
        "Penulisan itu mempermudah pembacaan bidang fase pada bab-bab berikutnya.",
        "Tetapkan vektor keadaannya, tulis turunannya, susun fungsi F, lalu tuliskan sistem dalam bentuk vektor.",
        "Contoh: x₁' = x₁ + 2x₂ dan x₂' = 3x₁ + 2x₂ ditulis sebagai satu persamaan vektor. Latihan: tulis sistem x' = −y dan "
        "y' = x dalam notasi vektor.",
        "Pembahasan tidak membahas notasi matriks secara rinci; notasi vektor sudah cukup pada bab ini.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan notasi bab berikutnya.",
        "Menukar urutan komponen vektor keadaan sehingga tanda pada sistemnya berubah.",
        S4,
    ),
    s(
        "Sistem linear dan tak linear",
        "Pembaca mampu membedakan sistem linear dari sistem tak linear.",
        ["Pangkat satu", "Tidak ada hasil kali peubah", "Contoh pembanding"],
        "Sistem disebut linear bila setiap peubah dan turunannya muncul berpangkat satu dan tidak ada hasil kali antarpeubah. "
        "Kehadiran hasil kali seperti xy membuat sistemnya tak linear.",
        "Periksa pangkat tiap peubah, periksa hasil kali antarpeubah, lalu golongkan sistemnya.",
        "Contoh: x' = x + 2y linear, sedangkan x' = x(2 − y) tak linear karena memuat hasil kali xy. Latihan: golongkan "
        "x' = xy − 1 dan y' = x + y.",
        "Pembahasan tidak membahas sistem linear berkoefisien bergantung waktu; koefisien tetap yang dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi pembeda penting dua kelas sistem.",
        "Menganggap sistem linear karena tidak memuat pangkat, padahal memuat hasil kali peubah.",
        S2,
    ),
    s(
        "Solusi sistem dan tafsirannya",
        "Pembaca mampu menjelaskan arti solusi sistem dan menafsirkannya sebagai lintasan.",
        ["Pasangan fungsi", "Memenuhi kedua persamaan", "Lintasan pada bidang fase"],
        "Solusi sistem adalah pasangan fungsi yang memenuhi kedua persamaan sekaligus. Pasangan itu dapat dibaca sebagai "
        "lintasan pada bidang yang sumbunya adalah peubah keadaan.",
        "Substitusikan pasangan fungsi ke kedua persamaan, periksa pemenuhannya, lalu gambar lintasannya pada bidang fase.",
        "Contoh: x = cos t dan y = sin t memenuhi x' = −y dan y' = x, dengan lintasan berupa lingkaran. Latihan: periksa "
        "pasangan x = e^{t} dan y = e^{t} pada sistem yang sama.",
        "Pembahasan tidak membahas solusi yang hanya memenuhi satu persamaan; pemenuhan bersama yang ditekankan.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi arti penting solusi.",
        "Memeriksa satu persamaan saja sehingga pasangan yang salah tampak benar.",
        S3,
    ),
    s(
        "Masalah nilai awal pada sistem",
        "Pembaca mampu menyusun masalah nilai awal pada sistem dan menjelaskan peran syaratnya.",
        ["Syarat untuk tiap peubah", "Jumlah syarat", "Ketunggalan lintasan"],
        "Masalah nilai awal pada sistem memerlukan satu syarat untuk setiap peubah keadaan. Syarat itu menetapkan satu titik "
        "awal sehingga lintasan yang dipilih tunggal.",
        "Hitung jumlah peubah, tetapkan syarat untuk masing-masing, lalu tuliskan masalah nilai awalnya.",
        "Contoh: sistem dua peubah dengan x(0) = 1 dan y(0) = 0 menetapkan satu titik awal pada bidang fase. Latihan: susun "
        "masalah nilai awal untuk sistem tiga peubah.",
        "Pembahasan tidak membahas syarat batas pada sistem; syarat awal dipakai.",
        "Subbab ini menutup Bab 1 dan menyambung ke penulisan ulang orde tinggi Bab 2.",
        "Memberi satu syarat untuk sistem dua peubah sehingga lintasannya tidak tunggal.",
        S4,
    ),
)
