# -*- coding: utf-8 -*-
"""bab18_c19.py — Bab 19 Buku 18: Tinjauan: Dari Gradien Nol sampai Kendala."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 ringkasan."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 ringkasan strategi."

BAB = bab(
    "Tinjauan: Dari Gradien Nol sampai Kendala",
    "Bab ini merangkum alur optimasi multivariabel dari kondisi kritis sampai pengali Lagrange.",
    "Tanpa pembahasan materi baru; setiap subbab hanya merangkum gagasan yang sudah dibahas pada Bab 1 sampai Bab 18.",
    s(
        "Rangkaian gagasan dari ekstrem lokal ke global",
        "Pembaca mampu menjelaskan rangkaian gagasan dari ekstrem lokal ke ekstrem global, lalu menempatkannya pada "
        "contoh.",
        [
            "Ekstrem lokal sebagai pembanding di sekitar titik",
            "Ekstrem global sebagai pembanding di seluruh daerah",
            "Contoh f(x, y) = x² + y² pada cakram",
        ],
        "Ekstrem lokal membandingkan nilai fungsi di sekitar titik, sedangkan ekstrem global membandingkannya di seluruh "
        "daerah. Pada daerah tertutup, ekstrem global dapat muncul di batas.",
        "Pertama tentukan kandidat lokalnya, lalu periksa batasnya, kemudian bandingkan nilainya, misalnya x² + y² pada "
        "cakram satuan.",
        "Contoh: f(x, y) = x² + y² pada cakram x² + y² ≤ 1 memiliki minimum global 0 di pusat dan maksimum global 1 di "
        "batas. Latihan: tentukan kedua nilai itu untuk f = x² + y² pada cakram berjari-jari 2.",
        "Pembahasan tidak mengulang bukti keberadaan ekstrem; tinjauan dibatasi pada penggunaan praktis.",
        "Subbab ini meninjau ekstrem global Bab 1 dan domain tertutup Bab 6.",
        "Menganggap ekstrem lokal selalu menjadi ekstrem global pada daerah tertutup.",
        S1,
    ),
    s(
        "Peran gradien dan Hessian",
        "Pembaca mampu menjelaskan peran gradien dan Hessian, lalu memakainya berurutan pada satu contoh.",
        [
            "Gradien nol sebagai syarat kandidat",
            "Hessian sebagai penentu jenis",
            "Contoh f(x, y) = x² + 4y² − 2x",
        ],
        "Gradien nol hanya menghasilkan kandidat, sedangkan jenisnya ditentukan matriks Hessian. Kedua alat itu dipakai "
        "berurutan dan tidak dapat saling menggantikan.",
        "Pertama cari titik gradien nolnya, lalu hitung Hessiannya, kemudian simpulkan jenisnya, misalnya x² + 4y² − 2x "
        "memberi titik (1, 0).",
        "Contoh: f(x, y) = x² + 4y² − 2x memiliki titik kritis (1, 0) dengan determinan Hessian 16 sehingga minimum dengan "
        "nilai −1. Latihan: kerjakan f = x² + y² − 4y.",
        "Pembahasan tidak membahas Hessian untuk fungsi tiga peubah; tinjauan dibatasi pada dua peubah.",
        "Subbab ini meninjau kondisi kritis Bab 3 dan matriks Hessian Bab 4.",
        "Menyimpulkan jenis titik kritis dari tanda turunan parsial saja tanpa Hessian.",
        S2,
    ),
    s(
        "Peran kendala dan pengali",
        "Pembaca mampu menjelaskan peran kendala dan pengali, lalu membedakan kandidat berkendala dari kandidat bebas.",
        [
            "Kendala yang mengurangi kebebasan gerak",
            "Pengali sebagai penyeimbang gradien",
            "Contoh f(x, y) = x + y dengan x² + y² = 2",
        ],
        "Kendala mengurangi arah gerak yang tersedia, sehingga syarat optimum berubah dari gradien nol menjadi gradien "
        "yang sejajar dengan gradien kendala.",
        "Pertama periksa ada tidaknya kendala, lalu susun sistem pengalinya, kemudian periksa kandidatnya, misalnya "
        "x + y pada lingkaran jari-jari √2.",
        "Contoh: f(x, y) = x + y dengan kendala x² + y² = 2 memiliki kandidat (1, 1) dan (−1, −1) dengan nilai 2 dan −2. "
        "Latihan: tentukan kandidat f = x − y pada kendala yang sama.",
        "Pembahasan tidak mengulang penurunan metode pengali; tinjauan dibatasi pada penempatan gagasannya.",
        "Subbab ini meninjau pengali satu kendala Bab 8 dan tafsir geometrisnya Bab 10.",
        "Memakai syarat gradien nol pada masalah berkendala, sehingga kandidat yang dilaporkan tidak memenuhi kendala.",
        S3,
    ),
    s(
        "Pertanyaan pemeriksa sebelum menutup jawaban",
        "Pembaca mampu menjalankan pertanyaan pemeriksa sebelum menutup jawaban, lalu memperbaiki jawaban yang gagal.",
        [
            "Pemeriksaan kendala dan jenis titik",
            "Pemeriksaan batas daerah",
            "Pemeriksaan tafsir hasil",
        ],
        "Sebelum jawaban ditutup, tiga pertanyaan diperiksa: apakah kandidat memenuhi kendala, apakah jenisnya sudah diuji, "
        "dan apakah batas daerah sudah diperiksa.",
        "Pertama periksa kendalanya, lalu periksa jenisnya, kemudian periksa batasnya, misalnya jawaban (2, 2) diperiksa "
        "pada x + y = 4.",
        "Contoh: jawaban (2, 2) pada f = x² + y² dengan kendala x + y = 4 lolos ketiga pemeriksaan dengan nilai 8. Latihan: "
        "periksa jawaban (1, 3) pada kendala yang sama.",
        "Pembahasan tidak menyusun daftar periksa baku untuk semua jenis masalah; pertanyaannya disesuaikan dengan bentuk "
        "kendalanya.",
        "Subbab ini meninjau kesalahan umum Bab 16 dan latihan terpadu Bab 18.",
        "Menutup jawaban setelah satu pemeriksaan, sehingga kekeliruan pada pemeriksaan lain tidak terlihat.",
        S1,
    ),
    s(
        "Peta ringkas seluruh buku",
        "Pembaca mampu menyusun peta ringkas seluruh buku, lalu menunjukkan hubungan antarbabnya.",
        [
            "Alur dari ekstrem tanpa kendala ke ekstrem berkendala",
            "Tempat tiap alat dalam alur itu",
            "Contoh penempatan tiga masalah pada peta",
        ],
        "Peta ringkas buku ini bergerak dari ekstrem tanpa kendala, ke ekstrem pada daerah tertutup, lalu ke ekstrem "
        "berkendala, dan berakhir pada penerapan serta kesalahan umum.",
        "Pertama letakkan masalahnya pada alur itu, lalu pilih alat yang sesuai, kemudian periksa hasilnya, misalnya "
        "masalah berkendala dua persamaan berada di ujung alur.",
        "Contoh: masalah tanpa kendala berada di awal alur, masalah daerah tertutup di tengah, dan masalah dua kendala di "
        "ujung. Latihan: letakkan masalah anggaran Bab 12 pada peta itu.",
        "Pembahasan tidak membahas kaitan dengan buku lain selain penunjukan batasnya; peta dibatasi pada isi buku ini.",
        "Subbab ini meninjau Bab 17 dan menutup rangkaian tinjauan.",
        "Menempatkan masalah berkendala di awal alur, sehingga alat yang dipilih tidak sesuai.",
        S2,
    ),
)
