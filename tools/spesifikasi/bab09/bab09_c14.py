# -*- coding: utf-8 -*-
"""bab09_c14.py — Bab 14 Buku 09: Penyederhanaan Aljabar Sebelum Integrasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Penyederhanaan Aljabar Sebelum Integrasi",
    "Bab ini menempatkan aljabar di depan integrasi. Sebagian besar integran yang tampak sulit berubah menjadi "
    "jumlah suku sederhana setelah ditulis ulang, difaktorkan, atau dipecah.",
    s(
        "Membagi suku per suku pada pembilang",
        "Pembaca mampu memecah hasil bagi menjadi suku-suku ketika pembilangnya berupa jumlah, lalu mengintegrasikan "
        "setiap suku.",
        [
            "Pembagian sah hanya pada pembilang jumlah",
            "Penyederhanaan pangkat setelah pembagian",
            "Contoh ∫(x³ + x)/x dx",
        ],
        "Hasil bagi yang pembilangnya berupa jumlah dapat dipecah menjadi beberapa suku. Setelah dipecah, setiap suku "
        "menjadi bentuk pangkat yang mudah diintegrasikan.",
        "Pertama periksa apakah pembilangnya jumlah, lalu bagi setiap suku, kemudian integrasikan, misalnya "
        "(x³ + x)/x menjadi x² + 1.",
        "Contoh: ∫(x³ + x)/x dx = x³/3 + x + C. Latihan: hitung ∫(x⁴ − 3x²)/x² dx.",
        "Pembahasan tidak membahas penyebut yang berupa jumlah; bentuk semacam itu memerlukan pecahan parsial pada "
        "Buku 11 Bab 6.",
        "Subbab ini memakai linearitas Bab 3 Subbab A dan menjadi pola bagi seluruh bab.",
        "Membagi penyebut jumlah secara terpisah, sehingga integran berubah menjadi bentuk yang nilainya berbeda.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 penyederhanaan "
        "aljabar sebelum integrasi.",
    ),
    s(
        "Mengalikan keluar hasil kali polinomial",
        "Pembaca mampu mengalikan hasil kali polinomial menjadi penjumlahan suku, lalu mengintegrasikan hasilnya "
        "tanpa aturan hasil kali.",
        [
            "Pengalian keluar sebagai cara menghindari teknik lanjut",
            "Batas praktis: pangkat tinggi lebih baik memakai cara lain",
            "Contoh ∫x²(x + 3) dx",
        ],
        "Hasil kali polinomial dapat diuraikan menjadi jumlah suku, sehingga integrasinya hanya memerlukan aturan "
        "pangkat. Cara ini praktis selama derajatnya masih rendah.",
        "Pertama kalikan keluar, lalu integrasikan suku demi suku, kemudian periksa hasil dengan penurunan, misalnya "
        "x²(x + 3) menjadi x³ + 3x².",
        "Contoh: ∫x²(x + 3) dx = x⁴/4 + x³ + C. Latihan: hitung ∫(x + 1)(x − 2) dx.",
        "Pembahasan tidak membahas pengalian pangkat tinggi; bentuk seperti (x + 1)^{20} lebih baik memakai aturan "
        "rantai terbalik pada Bab 15.",
        "Subbab ini memakai Subbab A dan menjadi pilihan pertama pada Bab 15 Subbab D.",
        "Mengalikan keluar pangkat tinggi sehingga pekerjaan menjadi sangat panjang tanpa manfaat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 pengalian keluar sebelum integrasi.",
    ),
    s(
        "Menyatukan pangkat dan akar menjadi satu pangkat",
        "Pembaca mampu menyatukan hasil kali pangkat dan akar menjadi satu pangkat, lalu mengintegrasikannya dengan "
        "aturan pangkat.",
        [
            "Penjumlahan pangkat pada hasil kali bentuk sejenis",
            "Penulisan hasil dalam akar atau pangkat",
            "Contoh ∫x√x dx dan ∫x²/√x dx",
        ],
        "Hasil kali pangkat dan akar dengan basis sama dapat disatukan menjadi satu pangkat. Penyatuan itu mengurangi "
        "integran menjadi satu suku sederhana.",
        "Pertama ubah akar menjadi pangkat, lalu jumlahkan pangkatnya, kemudian integrasikan, misalnya x√x menjadi "
        "x^{3/2}.",
        "Contoh: ∫x√x dx = (2/5)x^{5/2} + C, dan ∫x²/√x dx = (2/5)x^{5/2} + C. Latihan: hitung ∫√x/x dx.",
        "Pembahasan tidak membahas basis berbeda; bentuk seperti 2^x x² tidak dapat disatukan dengan cara ini.",
        "Subbab ini memakai Bab 4 Subbab D dan menjadi bekal Bab 15.",
        "Menjumlahkan pangkat pada penjumlahan suku, padahal aturan itu hanya berlaku pada hasil kali.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 penyatuan pangkat.",
    ),
    s(
        "Memfaktorkan dan membatalkan faktor sekutu",
        "Pembaca mampu memfaktorkan pembilang dan penyebut, membatalkan faktor sekutu, lalu mencatat titik yang hilang.",
        [
            "Pembatalan faktor sekutu pada hasil bagi",
            "Pencatatan titik yang hilang setelah pembatalan",
            "Contoh ∫(x² − 1)/(x − 1) dx",
        ],
        "Pembatalan faktor sekutu mengubah hasil bagi menjadi bentuk sederhana. Titik yang hilang akibat pembatalan "
        "tetap harus dicatat karena domain aslinya tidak berubah.",
        "Pertama faktorkan kedua bagian, lalu batalkan faktor yang sama, kemudian catat titik yang hilang, misalnya "
        "(x² − 1)/(x − 1) menjadi x + 1 untuk x ≠ 1.",
        "Contoh: ∫(x² − 1)/(x − 1) dx = x²/2 + x + C dengan catatan x ≠ 1. Latihan: hitung ∫(x² − 9)/(x + 3) dx.",
        "Pembahasan tidak membahas penggolongan titik lubang; hal itu ada pada Buku 04 Bab 11.",
        "Subbab ini memakai pemfaktoran Buku 01 dan menjadi peringatan bagi Bab 18.",
        "Membatalkan faktor tanpa mencatat titik yang hilang, sehingga antiturunan dilaporkan berlaku di luar domain.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.4 penyederhanaan sebelum integrasi.",
    ),
    s(
        "Substitusi bentuk aljabar sederhana",
        "Pembaca mampu menuliskan ulang integran dengan peubah bantu sederhana, lalu mengintegrasikan bentuk hasilnya.",
        [
            "Peubah bantu untuk menyederhanakan bentuk",
            "Batas: hanya bentuk yang dapat dikembalikan ke x",
            "Contoh penulisan ulang u = x + 1 pada x(x + 1)",
        ],
        "Peubah bantu sederhana mengubah integran menjadi bentuk yang lebih mudah dibaca. Pada bab ini peubah bantu "
        "hanya dipakai bila hasilnya mudah dikembalikan ke x.",
        "Pertama pilih peubah bantu, lalu tuliskan integran dalam peubah itu, kemudian kembalikan ke x, misalnya "
        "u = x + 1 pada x(x + 1) memberi (u − 1)u.",
        "Contoh: x(x + 1) ditulis sebagai u² − u dengan u = x + 1 sehingga hasilnya x³/3 + x²/2. Latihan: tuliskan "
        "x(x − 2) dengan peubah bantu u = x − 2.",
        "Pembahasan tidak membahas penggantian diferensial; langkah itu menjadi inti Buku 11 Bab 1.",
        "Subbab ini memakai Subbab B dan menjadi pratinjau Bab 15.",
        "Mengganti peubah tetapi lupa mengembalikan hasil ke peubah asal, sehingga jawaban tidak memakai x.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 peubah bantu sederhana.",
    ),
    s(
        "Kasus batas: penyederhanaan yang mengubah domain",
        "Pembaca mampu menemukan penyederhanaan yang mengubah domain integran, lalu memutuskan apakah tetap dipakai.",
        [
            "Contoh √(x²) yang sama dengan |x|, bukan x",
            "Perubahan domain pada pembatalan faktor",
            "Keputusan: catat batas atau hindari penyederhanaan",
        ],
        "Penyederhanaan yang mengubah domain adalah penyederhanaan yang sah pada sebagian domain saja. Karena itu "
        "hasilnya harus disertai catatan batas agar tidak dipakai di luar daerah sahnya.",
        "Pertama tentukan domain bentuk asli, lalu tentukan domain hasil penyederhanaan, kemudian bandingkan keduanya, "
        "misalnya √(x²) hanya sama dengan x untuk x ≥ 0.",
        "Contoh: √(x²) tidak boleh diganti x pada x negatif, sehingga hasil antiturunannya harus ditulis per selang. "
        "Latihan: periksa penyederhanaan x²/x menjadi x.",
        "Pembahasan tidak membahas domain bentuk trigonometri; hal itu sudah dibahas pada Bab 7 Subbab E.",
        "Subbab ini menutup Bab 14 dan menjadi peringatan bagi Bab 18.",
        "Menyederhanakan tanpa memeriksa domain, sehingga antiturunan dilaporkan berlaku di titik yang tidak termasuk "
        "domain.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 penyederhanaan yang "
        "mengubah domain.",
    ),
)
