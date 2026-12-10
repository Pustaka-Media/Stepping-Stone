# -*- coding: utf-8 -*-
"""bab18_c03.py — Bab 3 Buku 18: Kondisi Kritis dan Uji Gradien Nol."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 titik kritis."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat kritis."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji gradien nol."

BAB = bab(
    "Kondisi Kritis dan Uji Gradien Nol",
    "Bab ini mencari titik kritis melalui turunan parsial nol lalu memeriksanya secara geometris.",
    "Tanpa uji turunan kedua secara penuh; uji itu dibangun pada Bab 4, sedangkan bab ini memakai pemeriksaan geometris "
    "sederhana.",
    s(
        "Mencari titik kritis dengan gradien nol",
        "Pembaca mampu mencari titik kritis sebuah fungsi dua peubah, lalu menyusun daftar kandidatnya.",
        [
            "Penyelesaian f_x = 0 dan f_y = 0 sekaligus",
            "Daftar kandidat dari sistem dua persamaan",
            "Contoh f(x, y) = x² + y² − 4x + 2y",
        ],
        "Titik kritis adalah titik yang membuat kedua turunan parsial orde satu bernilai nol. Pencariannya berarti "
        "menyelesaikan sistem dua persamaan secara bersamaan.",
        "Pertama susun kedua persamaan turunan parsialnya, lalu selesaikan sistemnya, kemudian tuliskan titik kandidatnya, "
        "misalnya x² + y² − 4x + 2y memberi (2, −1).",
        "Contoh: f(x, y) = x² + y² − 4x + 2y memiliki titik kritis (2, −1) yang diperoleh dari 2x − 4 = 0 dan 2y + 2 = 0. "
        "Latihan: cari titik kritis f(x, y) = x² + 4y² − 2x.",
        "Pembahasan tidak membahas titik kritis di tepi domain; titik tepi dibahas pada Bab 6.",
        "Subbab ini memakai gradien Bab 1 Buku 17 dan kondisi stasioner Bab 4 Buku 17.",
        "Menyelesaikan kedua persamaan secara terpisah tanpa memeriksa kesesuaiannya, sehingga titiknya bukan kandidat.",
        S1,
    ),
    s(
        "Titik kritis pada fungsi dengan suku hasil kali",
        "Pembaca mampu mencari titik kritis fungsi yang memuat suku hasil kali, lalu menangani sistemnya dengan substitusi.",
        [
            "Sistem yang memuat suku xy",
            "Penyelesaian dengan substitusi",
            "Contoh f(x, y) = x² + y² + xy − 3x",
        ],
        "Fungsi dengan suku hasil kali memberi sistem yang saling terkait, sehingga penyelesaiannya memerlukan substitusi. "
        "Hasilnya dapat berupa satu titik atau beberapa titik kandidat.",
        "Pertama susun kedua persamaannya, lalu nyatakan satu peubah dari persamaan pertama, kemudian substitusikan ke "
        "persamaan kedua, misalnya x² + y² + xy − 3x memberi (2, −1).",
        "Contoh: f(x, y) = x² + y² + xy − 3x memiliki titik kritis (2, −1) dari sistem 2x + y = 3 dan 2y + x = 0. Latihan: "
        "cari titik kritis f(x, y) = x² + y² − xy.",
        "Pembahasan tidak membahas sistem yang menghasilkan lebih dari tiga titik kandidat; seluruh contoh dibatasi pada "
        "satu atau dua titik.",
        "Subbab ini memakai Subbab A dan sistem persamaan linear Buku 01 Bab 6.",
        "Mengabaikan suku hasil kali saat menurunkan, sehingga sistemnya menjadi tidak lengkap.",
        S2,
    ),
    s(
        "Pemeriksaan geometris titik kritis",
        "Pembaca mampu memeriksa titik kritis secara geometris, lalu menyimpulkan bentuk permukaan di sekitarnya.",
        [
            "Pemeriksaan dengan penampang pada dua arah",
            "Bentuk lembah, puncak, atau pelana",
            "Contoh f(x, y) = x² + y² dan x² − y²",
        ],
        "Pemeriksaan geometris dilakukan dengan memotong permukaan pada dua arah melalui titik kritis. Bentuk potongannya "
        "menunjukkan apakah titik itu lembah, puncak, atau pelana.",
        "Pertama potong pada arah x, lalu pada arah y, kemudian simpulkan jenisnya, misalnya x² + y² memberi dua parabola "
        "terbuka ke atas.",
        "Contoh: f(x, y) = x² + y² di titik kritis asal memberi dua penampang terbuka ke atas sehingga lembah, sedangkan "
        "x² − y² memberi satu terbuka ke atas dan satu ke bawah. Latihan: periksa titik kritis f(x, y) = −x² − y².",
        "Pembahasan tidak membahas titik kritis dengan penampang yang berubah bentuk; uji penuh dibahas pada Bab 4.",
        "Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15.",
        "Memakai satu penampang saja, sehingga pelana tampak sebagai lembah.",
        S3,
    ),
    s(
        "Titik kritis yang bukan ekstrem",
        "Pembaca mampu menunjukkan titik kritis yang bukan ekstrem, lalu menjelaskan sebabnya dari bentuk permukaan.",
        [
            "Titik pelana sebagai lawan contoh",
            "Nilai yang naik dan turun di sekitar titik",
            "Contoh f(x, y) = x y di titik asal",
        ],
        "Titik kritis dapat berupa titik pelana, yaitu titik yang nilainya naik pada satu arah dan turun pada arah lain. "
        "Titik seperti itu bukan ekstrem lokal.",
        "Pertama periksa nilai fungsi pada dua arah, lalu bandingkan tandanya, kemudian simpulkan bahwa titik itu pelana, "
        "misalnya xy memberi 0,25 dan −0,25.",
        "Contoh: f(x, y) = x y memiliki titik kritis di titik asal, tetapi f(0,5; 0,5) = 0,25 dan f(0,5; −0,5) = −0,25 "
        "sehingga titik asal berupa pelana. Latihan: periksa titik asal pada f(x, y) = x² − 4y².",
        "Pembahasan tidak membahas titik kritis dengan garis pelana; seluruh contoh memiliki satu titik pelana terisolasi.",
        "Subbab ini memakai Subbab C dan permukaan pelana Bab 9 Buku 15.",
        "Menyimpulkan titik kritis sebagai ekstrem karena kedua turunannya nol.",
        S1,
    ),
    s(
        "Kasus batas: titik kritis di sepanjang garis",
        "Pembaca mampu mengenali titik kritis di sepanjang garis, lalu menjelaskan akibatnya bagi kesimpulan ekstrem.",
        [
            "Gradien nol pada seluruh garis",
            "Kesimpulan ekstrem yang tidak tunggal",
            "Contoh f(x, y) = y²",
        ],
        "Sebagian fungsi memiliki titik kritis di sepanjang garis, bukan hanya di satu titik. Dalam keadaan itu "
        "kesimpulan ekstremnya tidak tunggal dan perlu diperiksa sebagai daerah.",
        "Pertama cari himpunan gradien nol, lalu periksa bentuk himpunannya, kemudian simpulkan, misalnya y² memberi garis "
        "y = 0.",
        "Contoh: f(x, y) = y² memiliki titik kritis di sepanjang garis y = 0, dan setiap titik pada garis itu menjadi nilai "
        "terendah pada arah y. Latihan: cari himpunan titik kritis f(x, y) = x².",
        "Pembahasan tidak mengklasifikasikan himpunan kritis yang lebih rumit; pembahasan dibatasi pada titik dan garis.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kondisi kritis.",
        "Menganggap himpunan titik kritis selalu satu titik, sehingga garis kritis terlewat.",
        S2,
    ),
)
