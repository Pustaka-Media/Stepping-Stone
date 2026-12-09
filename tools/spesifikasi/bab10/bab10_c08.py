# -*- coding: utf-8 -*-
"""bab10_c08.py — Bab 8 Buku 10: Turunan Integral dengan Batas Bervariabel."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Turunan Integral dengan Batas Bervariabel",
    "Bab ini memperluas teorema dasar bagian pertama ke batas yang berupa fungsi. Aturan rantai masuk ke dalam "
    "integral, dan hasilnya menjadi alat penting pada penurunan fungsi akumulasi yang rumit.",
    s(
        "Batas atas berupa fungsi dan aturan rantai",
        "Pembaca mampu menurunkan integral dengan batas atas fungsi, lalu menuliskan hasilnya secara lengkap.",
        [
            "Rumus turunan ∫ₐ^{g(x)} f(t) dt",
            "Faktor turunan batas g′(x)",
            "Contoh turunan ∫₀^{x²} t³ dt",
        ],
        "Bila batas atasnya berupa fungsi, turunan integral sama dengan nilai integran di batas itu dikali turunan "
        "batasnya. Faktor kedua berasal dari aturan rantai.",
        "Pertama tuliskan integran di titik batas, lalu kalikan dengan turunan batasnya, kemudian sederhanakan, "
        "misalnya ∫₀^{x²} t³ dt berturunan 2x(x²)³.",
        "Contoh: turunan ∫₀^{x²} t³ dt adalah 2x⁷. Latihan: turunkan ∫₁^{x³} √t dt.",
        "Pembahasan tidak membahas bukti aturan ini; bukti menjadi bahan Buku 39.",
        "Subbab ini memakai Bab 6 Subbab B dan aturan rantai Buku 04 Bab 3.",
        "Menurunkan integran terhadap x alih-alih mengevaluasinya di batas, sehingga hasilnya tidak berkaitan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 turunan integral "
        "dengan batas bervariabel.",
    ),
    s(
        "Batas bawah yang juga bervariabel",
        "Pembaca mampu menurunkan integral dengan kedua batas bervariabel, lalu menjelaskan asal tanda negatif pada "
        "suku kedua.",
        [
            "Rumus dua batas bervariabel",
            "Tanda negatif dari sifat batas terbalik",
            "Contoh turunan ∫_{x}^{x²} t² dt",
        ],
        "Bila kedua batas bervariabel, turunannya adalah nilai integran di batas atas dikali turunan batas atas "
        "dikurangi nilai integran di batas bawah dikali turunan batas bawah.",
        "Pertama pecah menjadi dua suku, lalu beri tanda negatif pada suku batas bawah, kemudian sederhanakan, "
        "misalnya ∫_{x}^{x²} t² dt.",
        "Contoh: turunan ∫_{x}^{x²} t² dt adalah 2x(x²)² − x² = 2x⁵ − x². Latihan: turunkan ∫_{2x}^{3x} t dt.",
        "Pembahasan tidak membahas batas yang berupa hasil kali fungsi; pola yang sama berlaku dengan aturan rantai.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab B.",
        "Menjumlahkan kedua suku tanpa tanda negatif, sehingga hasilnya terlalu besar pada suku batas bawah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.4 dua batas bervariabel.",
    ),
    s(
        "Menggabungkan turunan integral dengan persamaan",
        "Pembaca mampu menyusun persamaan yang memuat turunan integral, lalu menyelesaikannya untuk besaran yang "
        "dicari.",
        [
            "Turunan integral sebagai salah satu suku persamaan",
            "Penyelesaian untuk titik yang memenuhi",
            "Contoh F′(x) = 0 dengan F berupa fungsi akumulasi",
        ],
        "Turunan integral sering muncul di dalam persamaan yang harus diselesaikan. Setelah diturunkan, persamaan itu "
        "menjadi persamaan aljabar biasa.",
        "Pertama turunkan integralnya, lalu susun persamaannya, kemudian selesaikan, misalnya F′(x) = 0 pada "
        "∫₁ˣ (t − 2) dt.",
        "Contoh: bila F(x) = ∫₁ˣ (t − 2) dt, maka F′(x) = x − 2 sehingga titik stasionernya x = 2. Latihan: cari titik "
        "stasioner ∫₀ˣ (t² − 4) dt.",
        "Pembahasan tidak membahas penggolongan titik stasioner; hal itu menjadi bahan Buku 05 Bab 2.",
        "Subbab ini memakai Subbab A dan menjadi penerapan pertama bab ini.",
        "Menyelesaikan persamaan sebelum menurunkan integralnya, sehingga peubahnya tercampur di dalam integral.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.4 persamaan dengan fungsi akumulasi.",
    ),
    s(
        "Sifat kemonotonan fungsi akumulasi",
        "Pembaca mampu menentukan selang naik dan turun fungsi akumulasi dari tanda integrannya, lalu memeriksanya "
        "pada contoh.",
        [
            "Tanda integran menentukan arah fungsi akumulasi",
            "Titik nol integran sebagai titik balik",
            "Contoh fungsi akumulasi dari integran kuadrat",
        ],
        "Fungsi akumulasi naik ketika integrannya positif dan turun ketika integrannya negatif. Sifat ini dibaca "
        "langsung dari tanda integran tanpa menghitung antiturunannya.",
        "Pertama tentukan tanda integran, lalu tentukan arah fungsi akumulasi, kemudian tandai titik baliknya, "
        "misalnya integran t² − 4 berganti tanda di ±2.",
        "Contoh: fungsi akumulasi dari t² − 4 naik di luar selang (−2, 2) dan turun di dalamnya. Latihan: tentukan "
        "selang naik fungsi akumulasi dari t − 3.",
        "Pembahasan tidak membahas kecekungan fungsi akumulasi; sifat itu mengikuti turunan kedua integran.",
        "Subbab ini memakai Subbab B dan menjadi bekal pemetaan grafik.",
        "Menganggap fungsi akumulasi selalu naik karena integral dianggap luas, sehingga tanda integran diabaikan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 kemonotonan fungsi "
        "akumulasi.",
    ),
    s(
        "Kasus batas: batas yang memuat titik tak kontinu integran",
        "Pembaca mampu menentukan integral dengan batas yang melewati titik tak kontinu integrannya, lalu menyatakan "
        "batas keberlakuan teorema.",
        [
            "Batas yang melintasi titik loncatan",
            "Fungsi akumulasi tetap kontinu tetapi tidak terturunkan",
            "Contoh integran fungsi tangga",
        ],
        "Batas yang melintasi titik loncatan membuat fungsi akumulasi memiliki sudut. Turunannya tidak ada di titik "
        "itu, sehingga rumus turunan integral hanya berlaku di luar titik tersebut.",
        "Pertama cari titik tak kontinu integrannya, lalu periksa letaknya terhadap batas, kemudian nyatakan batas "
        "keberlakuan hasilnya, misalnya integran tangga.",
        "Contoh: turunan fungsi akumulasi integran tangga sama dengan nilai integran di semua titik kecuali titik "
        "loncatan. Latihan: tentukan titik tempat turunan itu tidak ada.",
        "Pembahasan tidak membahas penggolongan titik tak terturunkan; hal itu ada pada Buku 04 Bab 11 dan Bab 12.",
        "Subbab ini menutup Bab 8 dan menjadi peringatan bagi Bab 12.",
        "Menerapkan rumus turunan di titik loncatan, sehingga fungsi akumulasi dilaporkan terturunkan di titik itu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.3 batas keberlakuan turunan integral.",
    ),
)
