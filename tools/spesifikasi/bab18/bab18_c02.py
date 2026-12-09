# -*- coding: utf-8 -*-
"""bab18_c02.py — Bab 2 Buku 18: Kurva Tingkat dan Interpretasinya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 kurva tingkat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 peta ketinggian."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 kurva tingkat."

BAB = bab(
    "Kurva Tingkat dan Interpretasinya",
    "Bab ini membaca himpunan nilai setara seperti kurva tingkat berbentuk elips sebagai peta ketinggian permukaan.",
    "Tanpa pembahasan gradien sebagai vektor tegak lurus secara formal; sifat itu hanya dipakai sebagai pemeriksa gambar.",
    s(
        "Menyusun kurva tingkat dari rumus",
        "Pembaca mampu menyusun persamaan kurva tingkat sebuah fungsi, lalu menggambarnya untuk beberapa nilai.",
        [
            "Kurva tingkat f(x, y) = k",
            "Beberapa nilai k berurutan",
            "Contoh f(x, y) = x² + 4y²",
        ],
        "Kurva tingkat adalah himpunan titik bidang tempat fungsi bernilai tetap k. Persamaannya diperoleh dengan menetapkan "
        "nilai fungsi itu.",
        "Pertama tetapkan nilai k, lalu susun persamaannya, kemudian gambar untuk beberapa k, misalnya x² + 4y² = k memberi "
        "elips.",
        "Contoh: f(x, y) = x² + 4y² memiliki kurva tingkat berupa elips dengan setengah sumbu √k dan √k/2. Latihan: gambar "
        "kurva tingkat x² + 4y² = 16.",
        "Pembahasan tidak membahas kurva tingkat untuk nilai k negatif bila tidak terdefinisi; bentuk itu ditandai sebagai "
        "himpunan kosong.",
        "Subbab ini memakai kurva level Bab 4 Buku 15 dan permukaan grafik Bab 5 Buku 15.",
        "Menetapkan nilai x sebagai ganti nilai fungsi, sehingga kurvanya bukan kurva tingkat.",
        S1,
    ),
    s(
        "Membaca ketinggian dari kerapatan kurva",
        "Pembaca mampu membaca ketinggian permukaan dari kerapatan kurva tingkat, lalu menentukan arah pendakiannya.",
        [
            "Kurva rapat sebagai pendakian curam",
            "Kurva renggang sebagai pendakian landai",
            "Contoh f(x, y) = x² + y² di sekitar titik asal",
        ],
        "Kurva tingkat yang rapat menandakan pendakian curam, sedangkan yang renggang menandakan pendakian landai. Arah "
        "pendakian selalu menuju kurva dengan nilai lebih besar.",
        "Pertama gambar beberapa kurva tingkat, lalu periksa jaraknya, kemudian tentukan arah pendakiannya, misalnya "
        "x² + y² makin rapat di dekat tepi luar.",
        "Contoh: kurva tingkat x² + y² = 1, 4, dan 9 berjarak 1, 1, dan 1 sepanjang sumbu x, tetapi makin rapat di dekat "
        "titik asal pada arah lain. Latihan: bandingkan kerapatan kurva tingkat x² + y² = 1 dan 4.",
        "Pembahasan tidak membahas skala gambar; kerapatan hanya dibandingkan pada gambar dengan skala seragam.",
        "Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15.",
        "Menyimpulkan arah pendakian dari satu kurva saja, padahal arahnya dibaca dari perbandingan dua kurva.",
        S2,
    ),
    s(
        "Kurva tingkat elips dan letak ekstrem",
        "Pembaca mampu menentukan letak ekstrem dari bentuk kurva tingkat elips, lalu menjelaskannya secara geometris.",
        [
            "Elips yang mengecil menuju puncak",
            "Elips yang membesar menuju lembah",
            "Contoh f(x, y) = 9 − x² − 4y²",
        ],
        "Kurva tingkat berbentuk elips yang mengecil ke satu titik menandakan puncak, sedangkan yang membesar dari satu "
        "titik menandakan lembah. Titik penyusutan atau asal pembesaran itu adalah calon ekstrem.",
        "Pertama gambar beberapa kurva tingkat, lalu periksa arah penyusutannya, kemudian tentukan calon ekstremnya, "
        "misalnya 9 − x² − 4y² mengecil menuju titik asal.",
        "Contoh: f(x, y) = 9 − x² − 4y² memiliki kurva tingkat elips yang mengecil menuju titik asal, sehingga titik asal "
        "menjadi calon puncak. Latihan: tentukan calon ekstrem f(x, y) = x² + 4y² − 4.",
        "Pembahasan tidak membuktikan bahwa calon itu benar-benar ekstrem; pembuktian dilakukan dengan uji turunan kedua "
        "pada Bab 4.",
        "Subbab ini memakai Subbab A dan elips Buku 01 Bab 9.",
        "Menyimpulkan titik penyusutan sebagai puncak tanpa memeriksa kurva tingkat di sekitarnya.",
        S3,
    ),
    s(
        "Peta ketinggian dan bentuk permukaan",
        "Pembaca mampu menyusun peta ketinggian sederhana, lalu menebak bentuk permukaannya dalam kalimat.",
        [
            "Peta ketinggian dari beberapa kurva",
            "Tebakan bentuk: lembah, puncak, atau pelana",
            "Contoh f(x, y) = x² − y²",
        ],
        "Peta ketinggian memuat beberapa kurva tingkat sekaligus, dan polanya menunjukkan bentuk permukaan. Pola elips "
        "terpusat menandakan lembah atau puncak, sedangkan pola hiperbola menandakan pelana.",
        "Pertama gambar beberapa kurva tingkat, lalu periksa polanya, kemudian tebak bentuk permukaannya, misalnya "
        "x² − y² memberi hiperbola.",
        "Contoh: f(x, y) = x² − y² memiliki kurva tingkat berupa hiperbola, sehingga permukaannya berbentuk pelana di titik "
        "asal. Latihan: tebak bentuk permukaan dari kurva tingkat x² + y².",
        "Pembahasan tidak membahas pembacaan peta ketinggian dengan garis kontinu rapat; seluruh contoh memakai beberapa "
        "kurva terpisah.",
        "Subbab ini memakai Subbab A sampai C dan permukaan pelana Bab 9 Buku 15.",
        "Menyimpulkan bentuk permukaan dari satu kurva tingkat saja, padahal polanya yang menentukan.",
        S1,
    ),
    s(
        "Kasus batas: kurva tingkat kosong dan satu titik",
        "Pembaca mampu menentukan kurva tingkat yang kosong atau hanya satu titik, lalu menjelaskan artinya bagi nilai "
        "fungsi.",
        [
            "Kurva kosong di luar jangkauan nilai",
            "Kurva satu titik pada nilai ekstrem",
            "Contoh f(x, y) = x² + y² pada k = −1 dan k = 0",
        ],
        "Kurva tingkat kosong berarti nilai k berada di luar jangkauan fungsi, sedangkan kurva satu titik menandakan k "
        "tepat pada nilai ekstrem. Keduanya dipakai memeriksa jangkauan nilai.",
        "Pertama tentukan jangkauan nilainya, lalu bandingkan k dengan jangkauan itu, kemudian simpulkan bentuk kurvanya, "
        "misalnya x² + y² ≥ 0 sehingga k = −1 kosong.",
        "Contoh: f(x, y) = x² + y² memberi kurva tingkat kosong pada k = −1 dan kurva satu titik pada k = 0. Latihan: "
        "tentukan kurva tingkat x² + 4y² pada k = 0.",
        "Pembahasan tidak membahas kurva tingkat pada fungsi tak kontinu; seluruh fungsi pada bab ini kontinu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kurva tingkat.",
        "Menggambar kurva tingkat kosong sebagai titik asal, padahal himpunannya tidak berisi titik.",
        S2,
    ),
)
