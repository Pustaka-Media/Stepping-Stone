# -*- coding: utf-8 -*-
"""bab16_c09.py — Bab 9 Buku 16: Aturan Rantai Multivariabel dan Peubah Terikat."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Aturan Rantai Multivariabel dan Peubah Terikat",
    "Bab ini menurunkan rantai komposisi fungsi yang peubahnya sendiri bergantung pada peubah lain. Setiap jalur "
    "ketergantungan disumbangkan satu suku, sehingga jumlah suku mengikuti jumlah jalur.",
    "Tanpa pembahasan turunan berarah dan gradien; kedua alat itu menjadi bahan Buku 17.",
    s(
        "Aturan rantai satu jalur",
        "Pembaca mampu menerapkan aturan rantai satu jalur pada fungsi dua peubah, lalu memeriksanya dengan substitusi "
        "langsung.",
        [
            "Bentuk z = f(x(t), y(t))",
            "Sumbangan dua suku turunan parsial",
            "Contoh z = x² + y² dengan x = t dan y = t²",
        ],
        "Bila x dan y keduanya bergantung pada t, turunan z terhadap t adalah jumlah f_x x'(t) dan f_y y'(t). Setiap "
        "peubah perantara menyumbang satu suku.",
        "Pertama turunkan terhadap tiap peubah perantara, lalu kalikan dengan turunannya terhadap t, kemudian jumlahkan, "
        "misalnya x² + y² dengan x = t dan y = t² memberi 2t + 4t³.",
        "Contoh: z = x² + y² dengan x = t dan y = t² memberi dz/dt = 2t + 4t³, yang sama dengan turunan 2t² + t⁴ secara "
        "langsung. Latihan: hitung dz/dt dari z = xy dengan x = t² dan y = t.",
        "Pembahasan tidak membahas jalur ketergantungan yang bercabang; bentuk itu dibahas pada Subbab B.",
        "Subbab ini memakai turunan parsial Bab 3 dan aturan rantai Buku 01 Bab 15.",
        "Menurunkan z terhadap t secara langsung tanpa menyusun jalur perantara, sehingga satu suku terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 aturan rantai satu "
        "jalur.",
    ),
    s(
        "Aturan rantai dua jalur dan peubah terikat",
        "Pembaca mampu menurunkan fungsi dengan dua peubah perantara, lalu menyebutkan jumlah suku yang dihasilkan.",
        [
            "Bentuk z = f(x(s, t), y(s, t))",
            "Turunan terhadap s dan terhadap t",
            "Contoh z = x²y dengan x = s + t dan y = s − t",
        ],
        "Bila peubah perantaranya bergantung pada dua peubah, turunan z terhadap setiap peubah itu memuat dua suku. "
        "Jumlah suku mengikuti jumlah jalur ketergantungan.",
        "Pertama petakan jalur ketergantungannya, lalu susun suku tiap jalur, kemudian jumlahkan, misalnya z = x²y dengan "
        "x = s + t dan y = s − t memberi dua suku untuk tiap arah.",
        "Contoh: z = x²y dengan x = s + t dan y = s − t memberi ∂z/∂s = 2xy + x² dan ∂z/∂t = 2xy − x². Latihan: hitung "
        "∂z/∂t dari z = xy dengan x = s t dan y = s + t.",
        "Pembahasan tidak memakai diagram pohon secara formal; jalur ketergantungan ditulis sebagai daftar suku.",
        "Subbab ini memakai Subbab A dan fungsi dua peubah Bab 4 Buku 15.",
        "Menjumlahkan suku dari jalur yang sama dua kali, sehingga hasilnya berlipat.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 aturan rantai dua jalur.",
    ),
    s(
        "Aturan rantai melalui substitusi langsung",
        "Pembaca mampu memeriksa hasil aturan rantai dengan substitusi langsung, lalu membandingkan kedua hasilnya.",
        [
            "Substitusi peubah perantara lebih dahulu",
            "Penurunan hasil substitusi terhadap peubah akhir",
            "Contoh z = x² + y² dengan x = t dan y = t²",
        ],
        "Substitusi langsung mengganti peubah perantara sehingga fungsi menjadi fungsi satu peubah. Hasil turunannya harus "
        "sama dengan hasil aturan rantai.",
        "Pertama substitusikan peubah perantaranya, lalu turunkan hasilnya, kemudian bandingkan dengan aturan rantai, "
        "misalnya z = 2t² + t⁴ menurun menjadi 2t + 4t³.",
        "Contoh: z = x² + y² dengan x = t dan y = t² menjadi 2t² + t⁴ yang turunannya 2t + 4t³, sama dengan hasil aturan "
        "rantai. Latihan: periksa hasil ∂z/∂t dari z = xy dengan x = s t dan y = s + t.",
        "Pembahasan tidak membahas fungsi yang tidak dapat disubstitusi secara eksplisit; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Subbab A dan B serta substitusi Bab 4 Buku 15.",
        "Membandingkan hasil yang belum disederhanakan, sehingga kesamaan keduanya tidak terlihat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.5 pemeriksaan aturan rantai.",
    ),
    s(
        "Membaca laju gabungan dari aturan rantai",
        "Pembaca mampu membaca laju gabungan dari hasil aturan rantai, lalu menafsirkannya dalam kalimat model.",
        [
            "Sumbangan laju tiap peubah perantara",
            "Tafsir tanda hasil gabungan",
            "Contoh biaya C(x, y) dengan x dan y bergantung waktu",
        ],
        "Hasil aturan rantai menyatakan laju gabungan sebagai jumlah sumbangan tiap peubah perantara. Tanda hasilnya "
        "menunjukkan arah perubahan keseluruhan.",
        "Pertama tafsirkan tiap suku, lalu jumlahkan, kemudian baca tandanya, misalnya biaya naik karena kedua peubahnya "
        "naik.",
        "Contoh: biaya C(x, y) = 3x + 5y dengan x dan y naik terhadap waktu memberi laju 3x' + 5y' yang positif. Latihan: "
        "tafsirkan laju C(x, y) = 4x − 2y bila x naik dan y turun.",
        "Pembahasan tidak membahas laju orde kedua; seluruh tafsir dibatasi pada laju orde satu.",
        "Subbab ini memakai Subbab A dan tafsir laju Bab 2.",
        "Menafsirkan satu suku saja sebagai laju gabungan, sehingga sumbangan peubah lain hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 tafsir laju gabungan.",
    ),
    s(
        "Kasus batas: peubah perantara yang berhenti berubah",
        "Pembaca mampu menangani kasus peubah perantara yang tidak berubah, lalu menjelaskan mengapa sukunya hilang.",
        [
            "Turunan peubah perantara yang bernilai nol",
            "Hilangnya satu suku pada aturan rantai",
            "Contoh y tetap terhadap t",
        ],
        "Bila salah satu peubah perantara tidak berubah terhadap peubah akhirnya, turunannya nol sehingga sukunya "
        "hilang. Hasil aturan rantai kembali menjadi turunan parsial biasa.",
        "Pertama periksa turunan tiap peubah perantara, lalu buang suku yang bernilai nol, kemudian tulis hasilnya, "
        "misalnya y tetap memberi dz/dt = f_x x'.",
        "Contoh: bila y tetap terhadap t, maka dz/dt = f_x x' saja, seperti pada x² + y² dengan x = t dan y = 3 yang "
        "memberi 2t. Latihan: hitung dz/dt dari z = xy dengan x = t dan y = 4.",
        "Pembahasan tidak membahas peubah perantara yang berhenti berubah hanya di satu titik; kasus itu diperiksa "
        "terpisah.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan rantai.",
        "Menuliskan suku yang seharusnya hilang karena lupa memeriksa turunan peubah perantaranya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 kasus tepi aturan rantai.",
    ),
)
