# -*- coding: utf-8 -*-
"""bab10_c06.py — Bab 6 Buku 10: Teorema Dasar Kalkulus Bagian Pertama Fungsi Akumulasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Teorema Dasar Kalkulus Bagian Pertama: Fungsi Akumulasi",
    "Bab ini memperkenalkan fungsi yang nilainya berupa integral dengan batas atas berubah. Sifat turunannya "
    "menjadi jembatan antara integral dan turunan.",
    s(
        "Fungsi akumulasi dan penulisannya",
        "Pembaca mampu menuliskan fungsi akumulasi dari sebuah integran, lalu menghitung nilainya di beberapa titik.",
        [
            "Bentuk F(x) = ∫ₐˣ f(t) dt",
            "Peubah boneka t dan batas bawah tetap a",
            "Contoh F(x) = ∫₀ˣ t² dt",
        ],
        "Fungsi akumulasi mengukur banyaknya kuantitas yang terkumpul dari batas bawah sampai titik berjalan. "
        "Peubah di dalam integral hanya boneka, sehingga hasilnya bergantung pada batas atasnya saja.",
        "Pertama tetapkan batas bawah dan integran, lalu hitung nilai di beberapa titik, kemudian gambarkan "
        "pertumbuhannya, misalnya ∫₀ˣ t² dt.",
        "Contoh: F(x) = ∫₀ˣ t² dt memberi F(0) = 0, F(1) = 1/3, dan F(2) = 8/3. Latihan: hitung F(3) untuk integran "
        "yang sama.",
        "Pembahasan tidak membahas fungsi akumulasi yang batas bawahnya berubah; bentuk itu dibahas pada Bab 8.",
        "Subbab ini memakai Bab 3 Subbab A dan menjadi dasar seluruh bab.",
        "Memakai x sebagai peubah boneka di dalam integral, sehingga batas dan integran bercampur dan hasilnya tidak "
        "jelas.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 fungsi akumulasi.",
    ),
    s(
        "Turunan fungsi akumulasi sama dengan integrannya",
        "Pembaca mampu menurunkan fungsi akumulasi, lalu menjelaskan mengapa hasilnya adalah integran itu sendiri.",
        [
            "Pernyataan teorema dasar bagian pertama",
            "Peran kekontinuan integran",
            "Contoh turunan ∫₀ˣ t² dt",
        ],
        "Turunan fungsi akumulasi terhadap batas atasnya sama dengan nilai integran di titik itu. Sifat ini berlaku "
        "bila integrannya kontinu pada selang yang dibicarakan.",
        "Pertama tuliskan fungsi akumulasinya, lalu turunkan terhadap batas atasnya, kemudian periksa hasilnya, "
        "misalnya ∫₀ˣ t² dt berturunan x².",
        "Contoh: bila F(x) = ∫₀ˣ t² dt, maka F′(x) = x², sehingga F naik di semua x ≠ 0. Latihan: turunkan "
        "G(x) = ∫₁ˣ √t dt.",
        "Pembahasan tidak membuktikan teorema secara formal; bukti lengkap menjadi bahan Buku 39.",
        "Subbab ini memakai Subbab A dan menjadi inti teorema dasar bagian pertama.",
        "Menurunkan integran terhadap x alih-alih menurunkan fungsi akumulasi, sehingga hasilnya tidak berkaitan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.3 teorema dasar bagian pertama.",
    ),
    s(
        "Membaca grafik fungsi akumulasi dari grafik integran",
        "Pembaca mampu menggambarkan bentuk grafik fungsi akumulasi dari grafik integrannya, lalu menandai titik "
        "stasionernya.",
        [
            "Tinggi integran sebagai kemiringan fungsi akumulasi",
            "Titik nol integran sebagai titik stasioner",
            "Contoh fungsi akumulasi dari integran yang berganti tanda",
        ],
        "Kemiringan grafik fungsi akumulasi sama dengan tinggi grafik integran. Karena itu, titik tempat integran "
        "bernilai nol menjadi titik stasioner fungsi akumulasi.",
        "Pertama baca tanda integran, lalu tentukan arah fungsi akumulasi, kemudian tandai titik nolnya, misalnya "
        "integran yang positif lalu negatif.",
        "Contoh: bila integran positif di awal dan negatif setelah x = 2, fungsi akumulasi naik sampai x = 2 lalu "
        "turun. Latihan: gambarkan bentuk fungsi akumulasi dari integran yang bernilai tetap negatif.",
        "Pembahasan tidak membahas kecekungan fungsi akumulasi; sifat itu muncul dari turunan kedua pada Buku 04.",
        "Subbab ini memakai Subbab B dan tafsiran kemiringan Buku 04 Bab 1.",
        "Membaca tinggi grafik fungsi akumulasi sama dengan tinggi integran, padahal yang sama adalah kemiringannya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.4 grafik fungsi akumulasi.",
    ),
    s(
        "Fungsi akumulasi dengan integran yang tidak kontinu",
        "Pembaca mampu menentukan titik tempat teorema dasar tidak berlaku, lalu menjelaskan akibatnya pada grafik "
        "fungsi akumulasi.",
        [
            "Syarat kekontinuan integran",
            "Titik loncatan sebagai titik yang perlu diperiksa terpisah",
            "Contoh integran fungsi tangga",
        ],
        "Teorema dasar bagian pertama menuntut integran kontinu. Pada titik loncatan, fungsi akumulasi tetap terdefinisi "
        "dan kontinu, tetapi tidak terturunkan di titik itu.",
        "Pertama periksa kekontinuan integran, lalu tandai titik loncatan, kemudian periksa turunan fungsi akumulasi "
        "di titik itu, misalnya integran fungsi tangga.",
        "Contoh: fungsi akumulasi dari integran tangga tetap kontinu tetapi memiliki sudut di titik loncatan. Latihan: "
        "tentukan titik tidak terturunkan fungsi akumulasi dari integran yang meloncat di x = 1.",
        "Pembahasan tidak membahas penggolongan titik tak terturunkan; hal itu ada pada Buku 04 Bab 11.",
        "Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 12.",
        "Menerapkan teorema pada titik loncatan, sehingga fungsi akumulasi dilaporkan memiliki turunan di titik itu.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.4 fungsi akumulasi dan kekontinuan.",
    ),
    s(
        "Kasus batas: fungsi akumulasi yang tidak dapat dihitung tertutup",
        "Pembaca mampu menyatakan bahwa fungsi akumulasi tetap sah walaupun nilainya tidak dapat dihitung dengan "
        "fungsi dasar, lalu memakai teorema untuk menurunkannya.",
        [
            "Fungsi akumulasi dari integran tanpa antiturunan elementer",
            "Penurunan tetap dapat dilakukan",
            "Contoh ∫₀ˣ e^{−t²} dt",
        ],
        "Fungsi akumulasi dapat didefinisikan untuk integran yang antiturunannya tidak tertutup. Penurunannya tetap "
        "dapat dilakukan karena teorema dasar hanya menuntut kekontinuan.",
        "Pertama tuliskan fungsi akumulasinya, lalu turunkan dengan teorema dasar, kemudian tafsirkan hasilnya, "
        "misalnya e^{−t²}.",
        "Contoh: F(x) = ∫₀ˣ e^{−t²} dt mempunyai F′(x) = e^{−x²} walaupun F tidak memiliki bentuk tertutup. Latihan: "
        "turunkan ∫₀ˣ sin(t²) dt.",
        "Pembahasan tidak membahas pendekatan numerik fungsi semacam itu; bentuk itu menjadi bahan Bab 15 dan Buku 32.",
        "Subbab ini menutup Bab 6 dan menegaskan kekuatan teorema dasar.",
        "Menyimpulkan fungsi akumulasi tidak ada karena antiturunannya tidak tertutup, sehingga teorema tidak dipakai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 fungsi akumulasi "
        "tanpa bentuk tertutup.",
    ),
)
