# -*- coding: utf-8 -*-
"""bab16_c05.py — Bab 5 Buku 16: Turunan Parsial Orde Tinggi dan Kekomutan Turunan Campuran."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Turunan Parsial Orde Tinggi dan Kekomutan Turunan Campuran",
    "Bab ini menghitung turunan parsial orde dua dan menunjukkan kapan urutan turunan campuran boleh ditukar. "
    "Kekomutan itu tidak berlaku untuk semua fungsi, sehingga pemeriksaan syaratnya penting.",
    "Tanpa pembahasan turunan orde tiga dan tanpa uji turunan kedua untuk optimasi; uji itu menjadi bahan Buku 18.",
    s(
        "Notasi turunan parsial orde dua",
        "Pembaca mampu menuliskan dan membaca notasi turunan parsial orde dua, lalu menyebutkan arti setiap lambangnya.",
        [
            "Lambang f_xx, f_yy, dan f_xy",
            "Arti urutan penurunan pada f_xy",
            "Contoh f(x, y) = x²y³",
        ],
        "Turunan orde dua diperoleh dengan menurunkan turunan orde satu sekali lagi. Lambang f_xy berarti turunan "
        "terhadap x lebih dahulu, lalu terhadap y.",
        "Pertama turunkan terhadap peubah pertama, lalu turunkan hasilnya terhadap peubah kedua, kemudian tulis "
        "lambangnya, misalnya x²y³ memberi f_xy = 6xy².",
        "Contoh: f(x, y) = x²y³ memberi f_xx = 2y³, f_yy = 6x²y, dan f_xy = 6xy². Latihan: tuliskan f_xx dan f_yy dari "
        "x³ + y³.",
        "Pembahasan tidak membahas notasi turunan orde tiga; seluruh pembahasan dibatasi pada orde dua.",
        "Subbab ini memakai turunan parsial orde satu Bab 3.",
        "Membaca f_xy sebagai turunan terhadap y lebih dahulu, padahal urutannya dari kiri ke kanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan orde dua.",
    ),
    s(
        "Menghitung turunan campuran dari dua arah",
        "Pembaca mampu menghitung turunan campuran dari dua urutan, lalu membandingkan hasilnya.",
        [
            "Penurunan x lalu y sebagai f_xy",
            "Penurunan y lalu x sebagai f_yx",
            "Contoh f(x, y) = x²y³",
        ],
        "Turunan campuran dapat dihitung dengan dua urutan: x lebih dahulu atau y lebih dahulu. Perbandingan kedua hasil "
        "menunjukkan apakah urutannya berpengaruh.",
        "Pertama hitung f_xy dengan urutan x lalu y, lalu hitung f_yx dengan urutan sebaliknya, kemudian bandingkan, "
        "misalnya x²y³ memberi 6xy² pada kedua urutan.",
        "Contoh: f(x, y) = x²y³ memberi f_xy = 6xy² dan f_yx = 6xy², sehingga kedua urutan memberi hasil sama. Latihan: "
        "hitung f_xy dan f_yx dari x³y².",
        "Pembahasan tidak membahas fungsi dengan turunan campuran yang berbeda nilainya; contoh seperti itu dibahas pada "
        "Subbab E.",
        "Subbab ini memakai Subbab A dan aturan hasil kali Bab 3.",
        "Menghitung kedua urutan sebagai satu perhitungan yang sama, sehingga perbandingannya tidak bermakna.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan campuran.",
    ),
    s(
        "Kekomutan turunan campuran dan syaratnya",
        "Pembaca mampu menyatakan syarat kekomutan turunan campuran, lalu memeriksanya pada satu fungsi.",
        [
            "Syarat kekontinuan turunan campuran",
            "Kesamaan f_xy dan f_yx pada fungsi mulus",
            "Contoh f(x, y) = x²y³",
        ],
        "Turunan campuran boleh ditukar urutannya bila keduanya kontinu di sekitar titik yang diperiksa. Syarat itu "
        "dipenuhi oleh fungsi polinomial dan fungsi elementer pada domainnya.",
        "Pertama periksa apakah fungsinya elementer dan domainnya tidak memuat titik bermasalah, lalu hitung kedua urutan, "
        "kemudian bandingkan, misalnya x²y³ kontinu sehingga f_xy = f_yx.",
        "Contoh: f(x, y) = x²y³ kontinu di seluruh bidang sehingga f_xy = f_yx = 6xy² di setiap titik. Latihan: periksa "
        "kekomutan pada f(x, y) = x³y + xy².",
        "Pembahasan tidak membuktikan teorema kekomutan; syaratnya dipakai sebagai pemeriksa praktis.",
        "Subbab ini memakai Subbab B dan kekontinuan Bab 1.",
        "Menganggap kekomutan selalu berlaku, padahal fungsi tertentu memberi hasil berbeda.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 teorema Clairaut.",
    ),
    s(
        "Membaca turunan kedua sebagai bentuk permukaan",
        "Pembaca mampu menafsirkan tanda turunan kedua pada satu arah, lalu menghubungkannya dengan bentuk permukaan di "
        "sekitar titik.",
        [
            "Turunan kedua positif sebagai cekung ke atas",
            "Turunan kedua negatif sebagai cekung ke bawah",
            "Contoh f(x, y) = x² − y² di titik asal",
        ],
        "Turunan kedua terhadap satu peubah menyatakan kecekungan permukaan pada arah peubah itu. Nilai positif berarti "
        "cekung ke atas, dan nilai negatif berarti cekung ke bawah.",
        "Pertama hitung turunan keduanya pada arah yang diminta, lalu periksa tandanya, kemudian simpulkan "
        "kecekungannya, misalnya x² − y² memberi f_xx = 2 dan f_yy = −2.",
        "Contoh: f(x, y) = x² − y² memiliki f_xx = 2 dan f_yy = −2, sehingga cekung ke atas pada arah x dan cekung ke "
        "bawah pada arah y. Latihan: tentukan kecekungan x² + 4y² pada kedua arah.",
        "Pembahasan tidak memakai uji turunan kedua untuk menentukan jenis titik kritis; uji itu menjadi bahan Buku 18.",
        "Subbab ini memakai Subbab A dan bentuk permukaan Bab 5 Buku 15.",
        "Menyimpulkan bentuk permukaan dari satu arah saja, padahal arah lain dapat memberi kecekungan berlawanan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.3 turunan kedua dan kecekungan.",
    ),
    s(
        "Kasus batas: turunan campuran yang tidak sama",
        "Pembaca mampu menunjukkan fungsi yang turunan campurannya berbeda menurut urutan, lalu menjelaskan sebabnya.",
        [
            "Fungsi yang tidak kontinu turunan campurannya di titik asal",
            "Perbandingan nilai f_xy dan f_yx di titik itu",
            "Contoh xy(x² − y²)/(x² + y²)",
        ],
        "Turunan campuran dapat berbeda bila turunannya tidak kontinu di titik yang diperiksa. Fungsi seperti itu "
        "menunjukkan bahwa syarat kekomutan memang diperlukan.",
        "Pertama hitung kedua urutan di luar titik asal, lalu hitung nilainya di titik asal, kemudian bandingkan, "
        "misalnya xy(x² − y²)/(x² + y²) memberi 1 dan −1 di titik asal.",
        "Contoh: f(x, y) = xy(x² − y²)/(x² + y²) memberi f_xy(0, 0) = 1 dan f_yx(0, 0) = −1, sehingga urutannya "
        "berpengaruh. Latihan: jelaskan mengapa fungsi itu tidak memenuhi syarat kekomutan.",
        "Pembahasan tidak menurunkan fungsi itu secara penuh; cukup dinyatakan hasil kedua urutannya di titik asal.",
        "Subbab ini memakai Subbab C dan menutup rangkaian orde tinggi.",
        "Menyimpulkan kekomutan gagal hanya karena hasilnya berbeda, tanpa memeriksa kekontinuan turunannya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 contoh turunan campuran berbeda.",
    ),
)
