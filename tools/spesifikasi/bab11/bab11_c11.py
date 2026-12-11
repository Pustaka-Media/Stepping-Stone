# -*- coding: utf-8 -*-
"""bab11_c11.py — Bab 11 Buku 11: Substitusi Trigonometri untuk Bentuk a² − x²."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi Trigonometri untuk Bentuk a² − x²",
    "Bab ini membuka keluarga substitusi trigonometri dengan bentuk yang paling sering muncul. Identitas Pythagoras "
    "menghapus akar, dan segitiga bantu mengembalikan hasil ke peubah asal.",
    s(
        "Gagasan substitusi sinus dan penghapusan akar",
        "Pembaca mampu menjelaskan mengapa x = a sin θ menghapus akar a² − x², lalu menjalankan penggantiannya.",
        [
            "Identitas 1 − sin²θ = cos²θ",
            "Batas θ yang membuat kosinus tak negatif",
            "Contoh √(4 − x²) dengan x = 2 sin θ",
        ],
        "Substitusi sinus mengubah a² − x² menjadi a² cos²θ sehingga akarnya hilang. Batas θ dipilih agar kosinusnya tak "
        "negatif sehingga akarnya dapat dibuka tanpa nilai mutlak.",
        "Pertama tetapkan x = a sin θ, lalu ganti seluruh integran, kemudian sederhanakan akarnya, misalnya √(4 − x²) "
        "menjadi 2 cos θ.",
        "Contoh: dengan x = 2 sin θ, bentuk √(4 − x²) menjadi 2 cos θ. Latihan: ubah √(9 − x²) dengan substitusi yang "
        "sesuai.",
        "Pembahasan tidak membahas batas θ secara formal; batas itu dipilih agar substitusinya dapat dibalik.",
        "Subbab ini memakai Bab 6 Subbab C dan Buku 09 Bab 7 Subbab A.",
        "Memakai identitas dengan tanda yang salah, sehingga akarnya tidak hilang atau berubah tanda.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 substitusi sinus.",
    ),
    s(
        "Mengintegrasikan hasil substitusi",
        "Pembaca mampu mengintegrasikan integran trigonometri hasil substitusi, lalu menyusun hasil antara dalam θ.",
        [
            "Integran hasil substitusi berupa pangkat trigonometri",
            "Penggunaan identitas sudut ganda bila perlu",
            "Contoh ∫√(4 − x²) dx",
        ],
        "Setelah akar hilang, integran menjadi bentuk trigonometri yang diselesaikan dengan cara Bab 5. Hasil antara "
        "dinyatakan dalam θ sebelum dikembalikan.",
        "Pertama integrasikan dalam θ, lalu sederhanakan hasilnya, kemudian siapkan pengembalian ke x, misalnya "
        "∫√(4 − x²) dx.",
        "Contoh: ∫√(4 − x²) dx = 2θ + sin 2θ + C dalam bentuk antara. Latihan: kerjakan ∫√(9 − x²) dx.",
        "Pembahasan tidak membahas bentuk pangkat ganjil hasil substitusi; polanya sama dengan Bab 5 Subbab A.",
        "Subbab ini memakai Subbab A dan Bab 5 Subbab B.",
        "Mengintegrasikan dalam θ tetapi mencampur peubah x di tengah jalan, sehingga hasilnya tidak konsisten.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 integrasi hasil substitusi sinus.",
    ),
    s(
        "Mengembalikan hasil melalui segitiga bantu",
        "Pembaca mampu mengembalikan hasil dari θ ke x dengan segitiga bantu, lalu menuliskan hasil akhirnya.",
        [
            "Segitiga bantu dengan sisi a, x, dan akar",
            "Pengembalian sin θ, cos θ, dan θ sendiri",
            "Contoh pengembalian pada √(4 − x²)",
        ],
        "Segitiga bantu menampilkan hubungan antara θ dan x sehingga setiap fungsi trigonometri dapat ditulis ulang "
        "dalam x. Sudut θ sendiri dikembalikan melalui fungsi inversnya.",
        "Pertama gambar segitiga dengan sisi yang sesuai, lalu baca nilai setiap fungsi, kemudian ganti ke x, misalnya "
        "sin θ = x/2.",
        "Contoh: pada x = 2 sin θ, berlaku sin θ = x/2 dan cos θ = √(4 − x²)/2. Latihan: kembalikan hasil untuk "
        "substitusi x = 3 sin θ.",
        "Pembahasan tidak membahas pengembalian tanpa segitiga melalui identitas; kedua cara sah dan hasilnya sama.",
        "Subbab ini memakai Subbab B dan menjadi langkah penutup.",
        "Mengembalikan θ sebagai x tanpa fungsi invers, sehingga hasilnya tidak berdimensi sama.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 segitiga bantu.",
    ),
    s(
        "Bentuk dengan batas pada integral tentu",
        "Pembaca mampu mengganti batas ke θ pada integral tentu, lalu menilai hasilnya tanpa kembali ke x.",
        [
            "Penggantian batas ke nilai θ",
            "Penilaian langsung dalam θ",
            "Contoh ∫₀² √(4 − x²) dx",
        ],
        "Pada integral tentu, batas dapat diganti ke θ sehingga penilaian dilakukan tanpa pengembalian. Cara ini "
        "menghemat langkah dan mengurangi peluang keliru.",
        "Pertama tentukan batas θ dari batas x, lalu integrasikan dalam θ, kemudian nilai di batas θ itu, misalnya "
        "∫₀² √(4 − x²) dx.",
        "Contoh: ∫₀² √(4 − x²) dx = π, yaitu luas seperempat lingkaran berjari-jari 2. Latihan: hitung "
        "∫₀¹ √(1 − x²) dx.",
        "Pembahasan tidak membahas penafsiran geometri hasilnya; penafsiran itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Subbab C dan Bab 10 Bab 10.",
        "Menukar batas θ tanpa menghitungnya dari batas x, sehingga hasilnya tidak sesuai selang asli.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.3 batas pada substitusi trigonometri.",
    ),
    s(
        "Kasus batas: batas θ yang membuat substitusi tidak dapat dibalik",
        "Pembaca mampu menentukan batas θ yang sah, lalu menjelaskan akibat pemilihan batas yang salah.",
        [
            "Syarat sinus dapat dibalik pada selang terbatas",
            "Akibat tanda akar yang salah",
            "Contoh x = 2 sin θ pada selang luas",
        ],
        "Substitusi sinus hanya dapat dibalik pada selang tempat sinus monoton. Di luar selang itu, tanda akar dapat "
        "tertukar dan hasilnya menjadi keliru walaupun langkah aljabarnya benar.",
        "Pertama tetapkan batas θ yang membuat sinus monoton, lalu periksa tanda kosinusnya, kemudian integrasikan, "
        "misalnya θ pada selang tertutup yang sempit.",
        "Contoh: memilih θ di luar selang monoton membuat √(4 − x²) berubah tanda. Latihan: tentukan batas θ yang sah "
        "untuk x = 3 sin θ.",
        "Pembahasan tidak membahas pembalikan melalui fungsi invers pada selang lain; bentuk itu memerlukan pemecahan.",
        "Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 19.",
        "Mengabaikan batas θ, sehingga tanda akar menjadi salah pada sebagian hasil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 batas sah substitusi "
        "sinus.",
    ),
)
