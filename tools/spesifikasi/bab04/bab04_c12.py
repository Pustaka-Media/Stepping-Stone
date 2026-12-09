# -*- coding: utf-8 -*-
"""bab04_c12.py — Bab 12 Buku 04: Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Turunan Fungsi Sepotong dan Fungsi Nilai Mutlak",
    "Bab ini menerapkan aturan turunan pada fungsi yang rumusnya berganti di beberapa titik. Pekerjaannya terdiri "
    "atas dua bagian: menurunkan setiap cabang secara terpisah, lalu memeriksa titik sambungnya dengan turunan "
    "sepihak.",
    s(
        "Turunan fungsi sepotong pada tiap cabang",
        "Pembaca mampu menurunkan setiap cabang fungsi sepotong, lalu menyatakan hasilnya sebagai fungsi sepotong "
        "pula.",
        [
            "Penurunan cabang dilakukan di dalam selangnya masing-masing",
            "Penulisan hasil sebagai fungsi sepotong dengan titik sambung terbuka",
            "Contoh fungsi bernilai x² untuk x < 1 dan 2x untuk x ≥ 1",
        ],
        "Fungsi sepotong adalah fungsi yang rumusnya berbeda pada selang berbeda. Turunannya diperoleh dengan "
        "menurunkan setiap cabang di dalam selangnya sendiri.",
        "Pertama turunkan cabang pertama pada selangnya, lalu cabang kedua, kemudian tuliskan hasilnya sebagai fungsi "
        "sepotong, misalnya x² menjadi 2x untuk x < 1 dan 2x menjadi 2 untuk x ≥ 1.",
        "Contoh: f(x) = x² untuk x < 1 dan 2x untuk x ≥ 1 mempunyai f′(x) = 2x untuk x < 1 dan 2 untuk x > 1. "
        "Latihan: turunkan f(x) = x + 1 untuk x < 0 dan x² untuk x ≥ 0.",
        "Pembahasan tidak membahas fungsi sepotong dengan tak hingga cabang; pola umumnya sama dan tidak ditambah di "
        "sini.",
        "Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E.",
        "Menurunkan cabang di luar selangnya, sehingga hasilnya berlaku di tempat yang salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 turunan fungsi "
        "sepotong.",
    ),
    s(
        "Syarat turunan di titik sambung dua cabang",
        "Pembaca mampu memeriksa keberadaan turunan di titik sambung dengan membandingkan turunan sepihak, lalu "
        "menetapkan nilai turunan di titik itu.",
        [
            "Dua syarat: kesamaan nilai fungsi dan kesamaan turunan sepihak",
            "Penetapan nilai turunan di titik sambung bila kedua syarat terpenuhi",
            "Contoh sambungan halus dan sambungan bersudut",
        ],
        "Titik sambung adalah titik tempat rumus fungsi berganti. Turunan di titik itu ada bila fungsinya kontinu dan "
        "kedua turunan sepihaknya bernilai sama.",
        "Pertama periksa kesamaan nilai fungsi, lalu hitung turunan sepihak dari kedua cabang, kemudian bandingkan "
        "hasilnya, misalnya x² dan 2x bertemu di x = 1 dengan turunan 2 dari kedua sisi.",
        "Contoh: f(x) = x² untuk x < 1 dan 2x − 1 untuk x ≥ 1 terturunkan di x = 1 karena kedua turunan sepihaknya 2. "
        "Latihan: periksa f(x) = x² untuk x < 2 dan 4x − 3 untuk x ≥ 2.",
        "Pembahasan memakai turunan sepihak yang sudah dibangun pada Bab 10 Subbab B dan tidak mengulang definisinya.",
        "Subbab ini memakai Bab 10 dan menjadi bahan Subbab C.",
        "Memeriksa kesamaan nilai fungsi tetapi tidak memeriksa turunan sepihak, sehingga sambungan bersudut dikira "
        "halus.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 turunan di titik sambung.",
    ),
    s(
        "Turunan fungsi nilai mutlak berdasarkan daerah tandanya",
        "Pembaca mampu menurunkan fungsi nilai mutlak dengan memecah daerah tandanya, lalu menuliskan hasilnya sebagai "
        "fungsi tanda.",
        [
            "Penulisan |x| sebagai x dan −x pada dua daerah tanda",
            "Turunan |x| yang sama dengan x/|x| untuk x ≠ 0",
            "Contoh |x − 3| dan |x² − 4|",
        ],
        "Turunan nilai mutlak adalah fungsi tanda, yaitu 1 pada daerah positif dan −1 pada daerah negatif. Di titik "
        "tempat isinya nol, turunannya tidak ada.",
        "Pertama tentukan titik nol isi nilai mutlak, lalu pecah daerah tandanya, kemudian turunkan setiap daerah, "
        "misalnya |x| memberi 1 untuk x > 0 dan −1 untuk x < 0.",
        "Contoh: f(x) = |x − 3| mempunyai turunan 1 untuk x > 3 dan −1 untuk x < 3, sedangkan f(x) = |x² − 4| berganti "
        "tanda di x = ±2. Latihan: turunkan f(x) = |2x − 6| pada kedua daerah tandanya.",
        "Pembahasan tidak membahas nilai mutlak berlapis; keadaan itu dikerjakan dengan pola yang sama dan tidak "
        "ditambah di sini.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 18.",
        "Menurunkan |x| sebagai 1 di semua titik, sehingga titik nol yang bermasalah tidak pernah tercatat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.4 turunan nilai mutlak.",
    ),
    s(
        "Turunan fungsi tangga dan fungsi lantai",
        "Pembaca mampu menjelaskan mengapa turunan fungsi tangga dan fungsi lantai bernilai nol hampir di mana-mana, "
        "lalu menyebutkan titik tempat turunannya tidak ada.",
        [
            "Fungsi tangga yang bernilai tetap pada setiap selang",
            "Fungsi lantai yang meloncat di setiap bilangan bulat",
            "Kesimpulan: turunan nol di antara loncatan, tidak ada di titik loncatan",
        ],
        "Fungsi tangga adalah fungsi yang bernilai tetap pada setiap selang dan berubah nilai di titik-titik tertentu. "
        "Fungsi lantai adalah contohnya, dengan loncatan di setiap bilangan bulat.",
        "Pertama tandai titik loncatannya, lalu periksa nilai fungsi di antara loncatan, kemudian simpulkan turunannya, "
        "misalnya fungsi lantai mempunyai turunan 0 di antara dua bilangan bulat.",
        "Contoh: fungsi lantai ⌊x⌋ mempunyai turunan 0 pada (0, 1) dan tidak terturunkan di setiap bilangan bulat. "
        "Latihan: tentukan turunan fungsi tangga yang bernilai 2 pada [0, 1) dan 5 pada [1, 3).",
        "Pembahasan hanya menyebut sifat itu sebagai contoh; penerapannya pada soal terapan tidak dibahas karena di "
        "luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan menjadi bahan pemeriksaan Bab 18.",
        "Menyimpulkan fungsi tangga terturunkan di titik loncatan karena turunannya nol di antara loncatan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 fungsi tangga.",
    ),
    s(
        "Kasus batas: titik sambung yang kontinu tetapi turunannya meloncat",
        "Pembaca mampu menunjukkan titik sambung yang kontinu dengan turunan yang meloncat, lalu menjelaskan akibatnya "
        "pada alat yang menuntut turunan kedua.",
        [
            "Contoh sambungan yang halus pada orde nol tetapi tidak pada orde satu",
            "Perbedaan sambungan halus dan sambungan bersudut",
            "Akibat pada uji kecekungan di sekitar titik sambung",
        ],
        "Turunan yang meloncat adalah keadaan ketika fungsi kontinu dan terturunkan di titik sambung, tetapi "
        "turunannya sendiri tidak kontinu di sana. Keadaan itu sering muncul pada fungsi sepotong yang dirancang "
        "menyamakan kemiringan.",
        "Pertama periksa kesamaan nilai fungsi, lalu kesamaan turunan sepihak, kemudian periksa kekontinuan turunannya, "
        "misalnya sambungan yang menyamakan kemiringan tetapi tidak menyamakan turunan keduanya.",
        "Contoh: fungsi bernilai x² untuk x < 1 dan 2x − 1 untuk x ≥ 1 terturunkan di x = 1 dengan f′(1) = 2, tetapi "
        "f″ meloncat dari 2 menjadi 0 di sana. Latihan: periksa kekontinuan turunan pada sambungan x³ dan 3x − 2 di "
        "x = 1.",
        "Pembahasan berhenti pada pemeriksaan kekontinuan turunan; akibatnya pada kecekungan dibahas pada Buku 06 Bab "
        "4 dan tidak diulang.",
        "Subbab ini menutup Bab 12 dan menegaskan bahwa keterturunan tidak menjamin turunan yang kontinu.",
        "Memakai uji turunan kedua di sekitar titik sambung tanpa memeriksa kekontinuan turunannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 turunan yang meloncat di titik sambung.",
    ),
)
