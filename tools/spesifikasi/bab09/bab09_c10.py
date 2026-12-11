# -*- coding: utf-8 -*-
"""bab09_c10.py — Bab 10 Buku 09: Pemeriksaan Balik dan Verifikasi Hasil Integral."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pemeriksaan Balik dan Verifikasi Hasil Integral",
    "Bab ini menjadikan pemeriksaan sebagai langkah wajib, bukan tambahan. Setiap antiturunan yang ditulis "
    "diperiksa dengan menurunkannya kembali, sehingga kesalahan tertangkap sebelum hasilnya dipakai.",
    s(
        "Pemeriksaan dasar: turunkan hasil dan bandingkan dengan integran",
        "Pembaca mampu menjalankan pemeriksaan balik pada setiap antiturunan, lalu menyatakan lulus atau gagal "
        "beserta alasannya.",
        [
            "Langkah tunggal: turunkan hasil, bandingkan dengan integran",
            "Pemeriksaan konstanta yang harus hilang",
            "Contoh pemeriksaan x³/3 + C untuk integran x²",
        ],
        "Pemeriksaan balik memakai definisi antiturunan itu sendiri. Bila turunan hasil sama dengan integran di "
        "seluruh selang, hasilnya sah; bila tidak, hasilnya salah tanpa perlu diperdebatkan.",
        "Pertama turunkan hasil antiturunan, lalu sederhanakan, kemudian bandingkan dengan integran awal, misalnya "
        "x³/3 diturunkan menjadi x².",
        "Contoh: x³/3 + C lulus pemeriksaan untuk x², sedangkan x³/2 + C gagal karena turunannya 3x²/2. Latihan: "
        "periksa hasil ∫6x dx = 3x² + C.",
        "Pembahasan tidak membahas pemeriksaan melalui grafik; cara itu sudah dipakai pada Bab 1 Subbab D.",
        "Subbab ini memakai definisi Bab 1 dan menjadi patokan seluruh bab berikutnya.",
        "Memeriksa dengan mengintegrasikan ulang hasilnya, sehingga kesalahan yang sama dapat terulang tanpa "
        "terdeteksi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan "
        "antiturunan melalui penurunan.",
    ),
    s(
        "Pemeriksaan pada beberapa titik dan selang berbeda",
        "Pembaca mampu memilih titik uji yang mewakili setiap selang, lalu menjalankan pemeriksaan numerik yang "
        "murah.",
        [
            "Pemilihan titik uji: nol, satu, dan titik negatif",
            "Pemeriksaan pada selang berbeda untuk fungsi bernilai mutlak",
            "Contoh pemeriksaan antiturunan 1/x pada x = 1 dan x = −1",
        ],
        "Pemeriksaan simbolik mungkin panjang, sedangkan pemeriksaan numerik pada dua atau tiga titik jauh lebih "
        "cepat. Titik uji dipilih yang mewakili setiap selang tanda.",
        "Pertama pilih titik uji dari setiap selang, lalu hitung turunan hasil di titik itu, kemudian bandingkan "
        "dengan nilai integran, misalnya 1/x diuji pada x = 1 dan x = −1.",
        "Contoh: antiturunan ln|x| diuji pada x = 1 memberi 1 dan pada x = −1 memberi −1, sesuai nilai 1/x di "
        "kedua titik. Latihan: uji antiturunan tan x pada x = 0,5 dan x = 2.",
        "Pembahasan tidak membahas pemeriksaan otomatis dengan perangkat lunak; hal itu menjadi bahan Bab 19.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan wajib pada Bab 12.",
        "Menguji hanya pada x = 0, tempat banyak kesalahan tidak terlihat karena nilai integran atau hasilnya nol.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 pemeriksaan numerik antiturunan.",
    ),
    s(
        "Membedakan kesalahan koefisien dari kesalahan tanda",
        "Pembaca mampu mengenali gejala kedua jenis kesalahan, lalu memilih perbaikan yang sesuai tanpa mengulang "
        "seluruh pekerjaan.",
        [
            "Gejala kesalahan koefisien: turunan kelipatan integran",
            "Gejala kesalahan tanda: turunan berlawanan tanda",
            "Contoh perbaikan cepat pada kedua kasus",
        ],
        "Kesalahan koefisien membuat turunan hasil menjadi kelipatan tetap integran, sedangkan kesalahan tanda "
        "membuatnya berlawanan tanda. Keduanya dapat diperbaiki dengan satu faktor pengali.",
        "Pertama bandingkan turunan hasil dengan integran, lalu tentukan jenis selisihnya, kemudian perbaiki dengan "
        "faktor tetap, misalnya 3x²/2 diperbaiki menjadi x³/3.",
        "Contoh: hasil 3x²/2 untuk integran x² cukup dikali 2/3, sedangkan hasil cos x untuk integran sin x cukup "
        "diberi tanda negatif. Latihan: perbaiki hasil −ln|cos x| untuk integran tan x.",
        "Pembahasan tidak membahas kesalahan yang berasal dari salah membaca soal; jenis itu dibahas pada Bab 18.",
        "Subbab ini memakai Subbab A dan menjadi bekal Bab 18.",
        "Mengulang seluruh perhitungan padahal kesalahannya hanya satu faktor tetap yang mudah diperbaiki.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 perbaikan faktor tetap.",
    ),
    s(
        "Pemeriksaan hasil yang memuat logaritma dan nilai mutlak",
        "Pembaca mampu memeriksa hasil yang memuat logaritma nilai mutlak pada kedua selang, lalu memastikan "
        "tanda mutlaknya diperlukan.",
        [
            "Turunan ln|u| sebagai u′/u",
            "Pemeriksaan pada x negatif",
            "Contoh pemeriksaan 3 ln|x| untuk integran 3/x",
        ],
        "Hasil yang memuat logaritma nilai mutlak hanya dapat diperiksa dengan benar bila kedua selang diuji. "
        "Pemeriksaan pada satu selang saja sering meloloskan kesalahan tanda mutlak.",
        "Pertama turunkan hasil pada x positif, lalu ulangi pada x negatif, kemudian bandingkan keduanya dengan "
        "integran, misalnya 3 ln|x| memberi 3/x di kedua selang.",
        "Contoh: 3 ln|x| lulus pemeriksaan untuk 3/x pada x = 1 dan x = −2. Latihan: periksa hasil ½ ln|2x + 1| "
        "untuk integran 1/(2x + 1).",
        "Pembahasan tidak membahas penurunan ln|u| secara formal; penurunannya ada pada Buku 04 Bab 6.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi pemeriksaan wajib bagi Bab 12.",
        "Melepas nilai mutlak pada hasil lalu menganggapnya tetap sah, sehingga pemeriksaan pada x negatif gagal.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan hasil "
        "logaritma.",
    ),
    s(
        "Kasus batas: pemeriksaan yang lolos pada satu selang tetapi gagal pada selang lain",
        "Pembaca mampu menemukan antiturunan yang hanya sah pada sebagian domain, lalu memperbaikinya dengan "
        "konstanta terpisah.",
        [
            "Contoh antiturunan yang gagal di satu sisi nol",
            "Perbaikan dengan konstanta berbeda per selang",
            "Contoh antiturunan x^{−1} pada domain terputus",
        ],
        "Pemeriksaan yang hanya dijalankan pada satu selang dapat meloloskan hasil yang sebenarnya tidak sah di "
        "selang lain. Antiturunan pada domain terputus memerlukan konstanta terpisah untuk setiap selang.",
        "Pertama periksa seluruh domain, lalu tentukan selang yang gagal, kemudian tuliskan konstanta terpisah, "
        "misalnya x^{−1} pada (−∞, 0) dan (0, ∞).",
        "Contoh: antiturunan 1/x yang ditulis ln x gagal pada x < 0, sedangkan ln|x| lulus di kedua selang. "
        "Latihan: periksa antiturunan 1/x² pada x = −1.",
        "Pembahasan tidak membahas fungsi sepotong yang menyusun dua cabang; bentuk itu menjadi bahan Bab 12.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 18.",
        "Menyimpulkan hasil sudah benar setelah satu pemeriksaan pada satu titik, padahal titik itu berada di "
        "selang yang paling mudah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 pemeriksaan pada domain terputus.",
    ),
)
