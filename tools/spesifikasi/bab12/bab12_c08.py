# -*- coding: utf-8 -*-
"""bab12_c08.py — Bab 8 Buku 12: Singularitas di Tengah Selang dan Pemecahan Selang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Singularitas di Tengah Selang dan Pemecahan Selang",
    "Bab ini menangani integran yang meledak di dalam selang. Integral semacam itu harus dipecah di titik kejanggalan, "
    "dan setiap bagian dinilai sebagai integral tak wajar tersendiri.",
    s(
        "Menemukan letak titik kejanggalan",
        "Pembaca mampu menemukan titik kejanggalan yang berada di dalam selang, lalu memastikan letaknya terhadap batas "
        "integrasi.",
        [
            "Pencarian titik nol penyebut di dalam selang",
            "Pembedaan titik di dalam dan titik di luar selang",
            "Contoh 1/x pada [−1, 1]",
        ],
        "Titik kejanggalan di dalam selang tidak boleh dilewati, karena integralnya tidak terdefinisi di titik itu. "
        "Titik tersebut harus ditemukan dan dijadikan titik pemecah.",
        "Pertama cari titik nol penyebutnya, lalu periksa letaknya, kemudian tetapkan titik pemecah, misalnya 1/x pada "
        "[−1, 1].",
        "Contoh: 1/x meledak di x = 0 yang berada di dalam selang [−1, 1]. Latihan: periksa titik kejanggalan "
        "1/(x² − 4) pada [−1, 5].",
        "Pembahasan tidak membahas titik kejanggalan yang tak terhingga jumlahnya di dalam selang; bentuk itu di luar "
        "cakupan buku ini.",
        "Subbab ini memakai Bab 3 Subbab A dan menjadi langkah pertama bab ini.",
        "Mengabaikan titik nol penyebut di dalam selang, sehingga integralnya dinilai seolah-olah terdefinisi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 kejanggalan di tengah.",
    ),
    s(
        "Pemecahan selang di titik kejanggalan",
        "Pembaca mampu memecah integral di titik kejanggalan menjadi dua bagian, lalu menuliskan setiap bagian sebagai "
        "limit.",
        [
            "Dua bagian dengan limit masing-masing",
            "Arah pendekatan dari dalam setiap bagian",
            "Contoh ∫₀² dx/(x − 1)²",
        ],
        "Pemecahan di titik kejanggalan menghasilkan dua integral dengan limit masing-masing. Keduanya harus konvergen "
        "sendiri-sendiri agar integral aslinya konvergen.",
        "Pertama pecah di titik kejanggalan, lalu tuliskan limit setiap bagian, kemudian nilai keduanya, misalnya "
        "1/(x − 1)² pada [0, 2].",
        "Contoh: ∫₀² dx/(x − 1)² divergen karena kedua bagiannya menuju tak hingga. Latihan: pecah "
        "∫₀² dx/∛x di titik x = 0.",
        "Pembahasan tidak membahas pemecahan di beberapa titik sekaligus; prinsipnya sama dan diulang.",
        "Subbab ini memakai Subbab A dan Bab 3 Subbab B.",
        "Menuliskan satu limit untuk dua bagian, sehingga bagian yang divergen dapat saling menutupi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 pemecahan selang.",
    ),
    s(
        "Bahaya saling menutupi antara dua bagian",
        "Pembaca mampu menunjukkan bagaimana dua bagian divergen dapat tampak saling menghapus, lalu menjelaskan mengapa "
        "tidak sah.",
        [
            "Contoh 1/x pada [−1, 1]",
            "Penghapusan simetris yang tidak sah",
            "Kewajiban menilai setiap bagian",
        ],
        "Dua bagian yang divergen tidak boleh dijumlahkan menjadi nol walaupun tampak simetris. Setiap bagian harus "
        "dinilai sendiri, dan bila salah satunya divergen, integral aslinya divergen.",
        "Pertama nilai setiap bagian, lalu periksa keberhinggaannya, kemudian simpulkan tanpa menjumlahkan yang divergen, "
        "misalnya 1/x.",
        "Contoh: ∫_{−1}¹ dx/x divergen walaupun luas di kedua sisi tampak saling menghapus. Latihan: tentukan status "
        "∫_{−1}¹ dx/x³.",
        "Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan menjadi peringatan utama bab ini.",
        "Menjumlahkan dua bagian divergen menjadi nol karena simetri, sehingga integral divergen dinyatakan konvergen.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 penghapusan tidak sah.",
    ),
    s(
        "Singularitas yang tetap konvergen setelah dipecah",
        "Pembaca mampu menunjukkan integral dengan kejanggalan di tengah yang tetap konvergen, lalu menghitung nilainya.",
        [
            "Contoh 1/∛x pada [−1, 1]",
            "Peluruhan yang cukup cepat di kedua sisi",
            "Penjumlahan dua bagian yang berhingga",
        ],
        "Kejanggalan di tengah tidak selalu membuat integral divergen. Bila kedua bagiannya berhingga, integralnya "
        "konvergen dan nilainya adalah jumlah kedua bagian itu.",
        "Pertama pecah di titik kejanggalan, lalu nilai setiap bagian, kemudian jumlahkan bila keduanya berhingga, "
        "misalnya 1/∛x.",
        "Contoh: ∫_{−1}¹ dx/∛x = 0 karena kedua bagiannya berhingga dan saling berlawanan tanda. Latihan: hitung "
        "∫_{−1}¹ dx/∛(x²).",
        "Pembahasan tidak membahas kejanggalan berorde tepat satu di tengah; bentuk itu selalu divergen.",
        "Subbab ini memakai Subbab C dan menjadi pasangan sahnya.",
        "Menjumlahkan dua bagian tanpa memeriksa keberhinggaannya lebih dahulu.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 kejanggalan tengah yang konvergen.",
    ),
    s(
        "Kasus batas: lebih dari satu titik kejanggalan",
        "Pembaca mampu memecah integral dengan lebih dari satu titik kejanggalan, lalu menilai setiap bagian secara "
        "terpisah.",
        [
            "Contoh 1/(x² − 1) pada [0, 2]",
            "Pemecahan berurutan di setiap titik",
            "Kesimpulan divergen bila satu bagian divergen",
        ],
        "Integran dengan beberapa titik kejanggalan dipecah di setiap titik itu. Keseluruhan integral konvergen hanya bila "
        "semua bagiannya konvergen.",
        "Pertama cari semua titik kejanggalannya, lalu pecah di setiap titik, kemudian nilai semua bagiannya, misalnya "
        "1/(x² − 1).",
        "Contoh: 1/(x² − 1) meledak di x = 1 pada selang [0, 2], sehingga integralnya divergen. Latihan: pecah "
        "∫₀³ dx/(x² − 4).",
        "Pembahasan tidak membahas titik kejanggalan yang berimpit dengan batas integral; bentuk itu sudah dibahas pada "
        "Bab 3.",
        "Subbab ini menutup Bab 8 dan menjadi peringatan bagi Bab 18.",
        "Memecah hanya di satu titik padahal ada titik lain, sehingga sebagian selang dinilai tanpa limit.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 beberapa kejanggalan.",
    ),
)
