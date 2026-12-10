# -*- coding: utf-8 -*-
"""bab18_c18.py — Bab 18 Buku 18: Latihan Terpadu Optimasi Dua Peubah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 latihan terjadi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 latihan campuran."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 latihan campuran."

BAB = bab(
    "Latihan Terpadu Optimasi Dua Peubah",
    "Bab ini menggabungkan optimasi bebas dan terkendala dalam satu kumpulan soal berjenjang.",
    "Tanpa pembahasan masalah tiga peubah; seluruh latihan dibatasi pada dua peubah agar pemeriksaannya ringkas.",
    s(
        "Latihan ekstrem tanpa kendala",
        "Pembaca mampu menyelesaikan latihan ekstrem tanpa kendala, lalu memeriksa jenis titik kritisnya.",
        [
            "Titik kritis dari gradien nol",
            "Uji turunan kedua untuk jenisnya",
            "Contoh f(x, y) = x² + y² − 6x + 4y",
        ],
        "Latihan tanpa kendala diselesaikan dengan mencari titik gradien nol, lalu menentukan jenisnya dengan uji turunan "
        "kedua. Kedua langkah itu wajib ditulis lengkap.",
        "Pertama cari titik kritisnya, lalu hitung determinan Hessiannya, kemudian simpulkan jenisnya, misalnya "
        "x² + y² − 6x + 4y memberi titik (3, −2).",
        "Contoh: f(x, y) = x² + y² − 6x + 4y memiliki titik kritis (3, −2) yang merupakan minimum dengan nilai −13. "
        "Latihan: tentukan jenis titik kritis f(x, y) = x² + 4y² − 2x.",
        "Pembahasan tidak membahas fungsi dengan titik kritis berderet; latihan dibatasi pada titik kritis terpisah.",
        "Subbab ini memakai kondisi kritis Bab 3 dan uji Hessian Bab 4.",
        "Menuliskan titik kritis tanpa uji turunan kedua, sehingga jenisnya tidak dapat dipastikan.",
        S1,
    ),
    s(
        "Latihan ekstrem pada daerah tertutup",
        "Pembaca mampu menyelesaikan latihan pada daerah tertutup, lalu membandingkan nilai kandidat dalam dan batas.",
        [
            "Kandidat dalam daerah",
            "Kandidat pada sisi batas",
            "Contoh f(x, y) = x y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 2",
        ],
        "Latihan pada daerah tertutup memerlukan kandidat dalam dan kandidat batas. Nilai terbesar dan terkecil dipilih "
        "dengan membandingkan seluruh nilai kandidat.",
        "Pertama cari kandidat dalamnya, lalu periksa setiap sisi batas, kemudian bandingkan nilainya, misalnya x y pada "
        "persegi 0 ≤ x, y ≤ 2.",
        "Contoh: f(x, y) = x y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 2 memiliki nilai terbesar 4 di (2, 2) dan terkecil 0 di tepi. "
        "Latihan: kerjakan fungsi yang sama pada 0 ≤ x ≤ 3 dan 0 ≤ y ≤ 1.",
        "Pembahasan tidak membahas daerah dengan batas lengkung; latihan dibatasi pada persegi dan segitiga.",
        "Subbab ini memakai domain tertutup Bab 6 dan Subbab A.",
        "Memeriksa titik dalam saja, sehingga nilai di sudut batasnya terlewat.",
        S2,
    ),
    s(
        "Latihan optimasi dengan substitusi",
        "Pembaca mampu menyelesaikan latihan optimasi dengan substitusi, lalu memeriksa hasilnya pada kendala.",
        [
            "Kendala linear yang disubstitusikan",
            "Optimasi satu peubah setelah substitusi",
            "Contoh f(x, y) = x y dengan x + y = 12",
        ],
        "Latihan substitusi diawali dengan menyatakan satu peubah dari kendalanya. Setelah itu fungsinya menjadi satu "
        "peubah, dan hasilnya diperiksa kembali pada kendala.",
        "Pertama nyatakan y dari kendalanya, lalu substitusikan, kemudian optimalkan, misalnya x y dengan x + y = 12 "
        "memberi x = 6.",
        "Contoh: f(x, y) = x y dengan kendala x + y = 12 memiliki nilai terbesar 36 di (6, 6). Latihan: kerjakan f = 2x y "
        "dengan kendala x + y = 12.",
        "Pembahasan tidak membahas kendala berbentuk akar; latihan dibatasi pada kendala linear.",
        "Subbab ini memakai metode substitusi Bab 7.",
        "Mensubstitusikan nilai kendala sebagai bilangan, sehingga fungsi sasarannya kehilangan satu peubah secara keliru.",
        S3,
    ),
    s(
        "Latihan optimasi dengan pengali Lagrange",
        "Pembaca mampu menyelesaikan latihan dengan pengali Lagrange, lalu memeriksa gradien yang sejajar.",
        [
            "Sistem Lagrange dengan satu kendala",
            "Pemeriksaan kesejajaran gradien",
            "Contoh f(x, y) = x² + y² dengan x y = 8",
        ],
        "Latihan Lagrange diselesaikan dengan menyamakan gradien fungsi sasaran dan gradien kendala. Pemeriksaan akhirnya "
        "adalah kesejajaran gradien di titik kandidat.",
        "Pertama susun sistem Lagrangenya, lalu selesaikan bersama kendalanya, kemudian periksa kesejajaran gradiennya, "
        "misalnya x² + y² dengan x y = 8 memberi (2√2, 2√2).",
        "Contoh: f(x, y) = x² + y² dengan kendala x y = 8 memiliki kandidat (2√2, 2√2) dengan nilai 16. Latihan: kerjakan "
        "f = x + y dengan kendala x y = 4.",
        "Pembahasan tidak membahas kandidat dengan koordinat negatif secara rinci; pemeriksaan tanda diserahkan pada "
        "latihan mandiri.",
        "Subbab ini memakai pengali satu kendala Bab 8.",
        "Menghitung nilai pengali tanpa memeriksa kedua komponen gradiennya, sehingga kandidat yang salah lolos.",
        S1,
    ),
    s(
        "Latihan campuran dan pemilihan metode",
        "Pembaca mampu memilih metode untuk latihan campuran, lalu menuliskan alasan pilihannya.",
        [
            "Pengenalan bentuk kendala lebih dahulu",
            "Alasan pemilihan metode",
            "Contoh tiga masalah dengan cara berbeda",
        ],
        "Latihan campuran menuntut pemilihan metode sebelum perhitungan dimulai. Alasannya ditulis singkat, misalnya "
        "kendala linear memilih substitusi.",
        "Pertama kenali bentuk kendalanya, lalu pilih metodenya, kemudian selesaikan dan periksa, misalnya kendala linear "
        "memilih substitusi.",
        "Contoh: f = x y pada x + y = 10 diselesaikan dengan substitusi, sedangkan f = x² + y² pada x y = 9 memakai "
        "Lagrange. Latihan: pilih metode untuk f = x + 2y pada x² + y² = 5.",
        "Pembahasan tidak membahas masalah yang lebih baik diselesaikan secara numerik; seluruh latihan dapat diselesaikan "
        "eksak.",
        "Subbab ini memakai peta keputusan Bab 17 dan Subbab B sampai D.",
        "Memilih metode tanpa menuliskan alasannya, sehingga kekeliruan pilihan tidak terlihat saat diperiksa.",
        S2,
    ),
    s(
        "Latihan pemeriksaan hasil",
        "Pembaca mampu memeriksa hasil latihannya sendiri, lalu memperbaiki jawaban yang tidak lolos pemeriksaan.",
        [
            "Pemeriksaan pada kendala aslinya",
            "Pemeriksaan jenis dengan determinan",
            "Contoh pemeriksaan pada tiga jawaban",
        ],
        "Setiap hasil latihan diperiksa pada kendala aslinya, lalu jenisnya diperiksa dengan determinan Hessian. Jawaban "
        "yang tidak lolos salah satu pemeriksaan diperbaiki, bukan dipertahankan.",
        "Pertama masukkan jawaban ke kendalanya, lalu periksa jenisnya, kemudian perbaiki bila perlu, misalnya jawaban "
        "(3, 3) memenuhi x + y = 6.",
        "Contoh: jawaban (3, 3) untuk f = x y pada x + y = 6 memenuhi kendala dan memberi nilai 9. Latihan: periksa "
        "jawaban (1, 4) pada kendala yang sama.",
        "Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat lunak; pemeriksaan dilakukan secara manual.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan terjadi.",
        "Menerima jawaban yang tidak memenuhi kendala karena perhitungan turunannya sudah benar.",
        S3,
    ),
)
