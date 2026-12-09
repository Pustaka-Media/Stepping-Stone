# -*- coding: utf-8 -*-
"""bab11_c02.py — Bab 2 Buku 11: Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi untuk Bentuk Berakar dan Berpangkat Pecahan",
    "Bab ini memakai substitusi untuk menghapus akar dari integran. Polanya sederhana tetapi sangat sering muncul, "
    "terutama pada bentuk akar yang membungkus fungsi linear.",
    s(
        "Substitusi untuk menghapus akar linear",
        "Pembaca mampu menetapkan substitusi u sama dengan bentuk berakar, lalu menyelesaikan sisa peubah dan "
        "mengintegrasikan hasilnya.",
        [
            "Penetapan u sebagai bentuk akar",
            "Penyelesaian x dalam u untuk menghapus sisa peubah",
            "Contoh ∫√(x + 4) dx dan ∫x√(x + 1) dx",
        ],
        "Mengganti bentuk akar dengan peubah bantu menghapus akar dari integran. Sisa peubah dinyatakan melalui u, "
        "sehingga integralnya menjadi bentuk pangkat biasa.",
        "Pertama tetapkan u sama dengan akar, lalu selesaikan x dalam u, kemudian ganti seluruh integran, misalnya "
        "u = √(x + 1).",
        "Contoh: ∫√(x + 4) dx = (2/3)(x + 4)^{3/2} + C. Latihan: kerjakan ∫x√(x + 1) dx dengan u = √(x + 1).",
        "Pembahasan tidak membahas akar yang membungkus bentuk kuadrat; bentuk itu memerlukan substitusi trigonometri "
        "pada Bab 11.",
        "Subbab ini memakai Bab 1 Subbab D dan menjadi pola dasar bab ini.",
        "Menetapkan u sama dengan isi akar, sehingga akarnya tetap tertinggal dan bentuknya tidak menjadi sederhana.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 substitusi bentuk "
        "berakar.",
    ),
    s(
        "Bentuk akar berpangkat dan pangkat pecahan",
        "Pembaca mampu menuliskan akar berpangkat sebagai pangkat pecahan, lalu memakai substitusi untuk menyederhanakan "
        "pangkatnya.",
        [
            "Penulisan ∛(x²) sebagai x^{2/3}",
            "Substitusi untuk menyatukan pangkat",
            "Contoh ∫x^{1/2}(1 + x^{1/3}) dx",
        ],
        "Bentuk yang memuat beberapa pangkat pecahan sering disederhanakan dengan substitusi yang menyatukan pangkatnya. "
        "Setelah itu integran menjadi polinomial dalam peubah bantu.",
        "Pertama tentukan kelipatan pangkat bersama, lalu tetapkan substitusinya, kemudian integrasikan sebagai "
        "polinomial, misalnya u = x^{1/6}.",
        "Contoh: substitusi u = x^{1/6} mengubah x^{1/2} dan x^{1/3} menjadi pangkat bulat dalam u. Latihan: tentukan "
        "substitusi untuk x^{1/2} dan x^{1/4}.",
        "Pembahasan tidak membahas pangkat irasional; bentuk itu di luar jangkauan teknik substitusi sederhana.",
        "Subbab ini memakai Bab 1 Subbab C dan Buku 09 Bab 4 Subbab D.",
        "Memakai substitusi yang menyatukan sebagian pangkat saja, sehingga sebagian akar masih tertinggal.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 pangkat pecahan.",
    ),
    s(
        "Akar di penyebut dan bentuk rasionalisasi",
        "Pembaca mampu menangani akar yang berada di penyebut melalui perkalian bentuk sekawan, lalu mengintegrasikan "
        "hasilnya.",
        [
            "Perkalian dengan bentuk sekawan",
            "Penghilangan akar dari penyebut",
            "Contoh ∫dx/(√x + 1)",
        ],
        "Akar di penyebut dapat dihilangkan dengan mengalikan pembilang dan penyebut dengan bentuk sekawannya. Setelah "
        "itu integran menjadi bentuk yang dapat disubstitusi.",
        "Pertama kalikan dengan sekawan penyebutnya, lalu sederhanakan, kemudian integrasikan, misalnya 1/(√x + 1).",
        "Contoh: ∫dx/(√x + 1) = 2√x − 2 ln(√x + 1) + C. Latihan: kerjakan ∫dx/(√x + 4).",
        "Pembahasan tidak membahas sekawan yang memuat akar pangkat tiga; bentuk itu dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A dan menjadi teknik pendahuluan.",
        "Mengalikan dengan sekawan pembilang, sehingga bentuknya tidak berubah menjadi lebih sederhana.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 bentuk sekawan.",
    ),
    s(
        "Substitusi dengan bentuk akar yang memuat kuadrat",
        "Pembaca mampu memilih antara substitusi biasa dan substitusi trigonometri untuk akar yang memuat kuadrat, lalu "
        "menjelaskan alasan pilihannya.",
        [
            "Akar linear memakai substitusi biasa",
            "Akar kuadrat memerlukan substitusi trigonometri",
            "Contoh √(1 − x²) dan √(x² + 4)",
        ],
        "Akar yang memuat bentuk kuadrat tidak dapat dihapus dengan substitusi linear. Bentuk itu menuntut identitas "
        "trigonometri, sehingga diserahkan ke Bab 11 dan Bab 12.",
        "Pertama periksa bentuk di dalam akar, lalu pilih tekniknya, kemudian integrasikan, misalnya √(1 − x²) memakai "
        "substitusi sinus.",
        "Contoh: √(1 − x²) memerlukan x = sin θ, sedangkan √(x + 1) cukup memakai u = √(x + 1). Latihan: tentukan "
        "teknik untuk √(9 − x²).",
        "Pembahasan tidak mengerjakan substitusi trigonometri di sini; tekniknya dibahas pada Bab 11 dan Bab 12.",
        "Subbab ini memakai Subbab A dan menjadi peta menuju Bab 11.",
        "Memakai substitusi linear pada akar kuadrat, sehingga akarnya tidak pernah hilang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 pengantar substitusi "
        "trigonometri.",
    ),
    s(
        "Kasus batas: substitusi yang menambah syarat domain",
        "Pembaca mampu menemukan syarat domain yang muncul akibat substitusi akar, lalu mencatatnya pada hasil.",
        [
            "Akar menuntut nilai tak negatif",
            "Syarat tambahan setelah pengembalian ke x",
            "Contoh substitusi u = √x",
        ],
        "Substitusi yang memuat akar menuntut isi akar tak negatif. Syarat itu harus dicatat karena mempersempit domain "
        "hasil antiturunannya.",
        "Pertama tentukan syarat isi akar, lalu integrasikan, kemudian catat syaratnya pada hasil, misalnya u = √x "
        "menuntut x ≥ 0.",
        "Contoh: hasil antiturunan yang diperoleh melalui u = √x hanya sah untuk x ≥ 0. Latihan: tentukan syarat pada "
        "substitusi u = √(x − 1).",
        "Pembahasan tidak membahas perluasan hasil ke x negatif; perluasan itu menuntut pemeriksaan terpisah.",
        "Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 19.",
        "Melupakan syarat akar, sehingga hasilnya dipakai di luar domain yang sah.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 syarat domain substitusi akar.",
    ),
)
