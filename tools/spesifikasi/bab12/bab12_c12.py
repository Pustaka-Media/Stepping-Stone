# -*- coding: utf-8 -*-
"""bab12_c12.py — Bab 12 Buku 12: Integral Tak Wajar yang Bernilai Berhingga meski Integrannya Meledak."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integral Tak Wajar yang Bernilai Berhingga meski Integrannya Meledak",
    "Bab ini menelaah kasus yang paling sering disalahpahami: integran yang menuju tak berhingga, tetapi luas daerahnya "
    "tetap berhingga. Nilai berhingga itu tidak datang dari keajaiban, melainkan dari peluruhan yang cukup cepat.",
    s(
        "Luas berhingga di bawah kurva yang meledak",
        "Pembaca mampu menjelaskan bagaimana luas daerah berhingga terbentuk di bawah kurva yang tingginya menuju tak "
        "berhingga.",
        [
            "Pelebaran daerah yang menyempit dengan cepat",
            "Contoh 1/√x pada (0, 1]",
            "Peran lebar terhadap tinggi",
        ],
        "Tinggi kurva yang menuju tak berhingga tidak dengan sendirinya membuat luasnya tak berhingga. Bila lebarnya "
        "menyempit lebih cepat daripada pertambahan tingginya, luasnya tetap berhingga.",
        "Pertama perhatikan perilaku tinggi dan lebarnya, lalu taksir luas bagian dekat kejanggalan, kemudian bandingkan "
        "dengan hasil hitung, misalnya 1/√x.",
        "Contoh: ∫₀¹ dx/√x = 2 walaupun tinggi kurvanya menuju tak berhingga di x = 0. Latihan: taksir luas di bawah "
        "1/x^{0,9} pada (0, 1].",
        "Pembahasan tidak membahas bukti formal pertukaran limit dan integral; bukti itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 3 Subbab C dan menjadi gagasan pokok bab ini.",
        "Menyimpulkan luas tak berhingga hanya karena tingginya menuju tak berhingga.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 luas berhingga.",
    ),
    s(
        "Kasus batas tak berhingga yang bernilai berhingga",
        "Pembaca mampu menunjukkan integral pada selang tak berhingga yang bernilai berhingga, lalu menjelaskan "
        "syaratnya.",
        [
            "Contoh ∫₁^∞ dx/x²",
            "Peluruhan yang cukup cepat",
            "Perbandingan dengan 1/x",
        ],
        "Selang tak berhingga juga dapat menghasilkan luas berhingga bila integrannya meluruh cukup cepat. Peluruhan itu "
        "diukur dengan patokan pangkat pada Bab 4.",
        "Pertama periksa orde peluruhannya, lalu bandingkan dengan patokan, kemudian hitung nilainya, misalnya dx/x².",
        "Contoh: ∫₁^∞ dx/x² = 1, sedangkan ∫₁^∞ dx/x divergen. Latihan: hitung ∫₂^∞ dx/x².",
        "Pembahasan tidak membahas penerapan pada peluang; bentuk itu menjadi bahan cabang Probabilitas.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab A.",
        "Menyimpulkan divergen karena selangnya tak berhingga, tanpa memeriksa peluruhan integrannya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 selang tak berhingga berhingga.",
    ),
    s(
        "Bentuk yang meledak di kedua ujung",
        "Pembaca mampu menilai integran yang meledak di kedua ujung selang, lalu memastikan kedua ujungnya ditangani "
        "sebagai limit.",
        [
            "Contoh 1/√(x(1 − x)) pada (0, 1)",
            "Dua limit terpisah",
            "Nilai hasil sebagai jumlah kedua bagian",
        ],
        "Integran yang meledak di kedua ujung menuntut dua limit terpisah. Nilai integralnya adalah jumlah kedua bagian "
        "bila keduanya berhingga.",
        "Pertama pecah di titik tengah, lalu tuliskan limit di setiap ujung, kemudian jumlahkan hasilnya, misalnya "
        "1/√(x(1 − x)).",
        "Contoh: ∫₀¹ dx/√(x(1 − x)) = π, yaitu jumlah dua bagian yang masing-masing bernilai π/2. Latihan: periksa "
        "∫₀¹ dx/√(x³(1 − x)).",
        "Pembahasan tidak membahas fungsi beta; bentuk umumnya di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Bab 8 Subbab B.",
        "Menuliskan satu limit untuk dua ujung, sehingga salah satu ujung tidak pernah diperiksa.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 kejanggalan dua ujung.",
    ),
    s(
        "Tafsiran nilai berhingga pada model",
        "Pembaca mampu menafsirkan nilai berhingga integral tak wajar pada model sederhana, lalu memeriksa kewajaran "
        "satuannya.",
        [
            "Contoh laju yang meluruh secara eksponen",
            "Tafsiran jumlah total sepanjang waktu",
            "Pemeriksaan satuan hasil",
        ],
        "Integral tak wajar yang berhingga sering muncul sebagai jumlah total sepanjang waktu tak berhingga. Tafsiran itu "
        "memberi makna praktis pada hasil dan memudahkan pemeriksaan satuannya.",
        "Pertama tafsirkan integrannya sebagai laju, lalu hitung jumlah totalnya, kemudian periksa satuannya, misalnya "
        "laju peluruhan.",
        "Contoh: laju 3e^{−0,5t} liter per tahun menghasilkan total 6 liter sepanjang waktu. Latihan: hitung total laju "
        "5e^{−0,2t}.",
        "Pembahasan tidak membahas model stokastik; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 9.",
        "Menafsirkan hasil tanpa memeriksa satuan, sehingga nilainya tidak bermakna pada model.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 tafsiran model.",
    ),
    s(
        "Kasus batas: ledakan yang terlalu cepat",
        "Pembaca mampu mengenali ledakan yang terlalu cepat sehingga luasnya tak berhingga, lalu menyatakan statusnya.",
        [
            "Contoh 1/x dan 1/x² di dekat nol",
            "Orde ledakan menentukan hasil",
            "Batas antara berhingga dan tak berhingga",
        ],
        "Bila ledakannya terlalu cepat, luasnya menjadi tak berhingga. Batas antara kedua keadaan ditentukan oleh orde "
        "ledakannya, dan batas itu sudah ditetapkan pada Bab 4.",
        "Pertama tentukan orde ledakannya, lalu bandingkan dengan batas, kemudian simpulkan, misalnya 1/x dan 1/x².",
        "Contoh: ∫₀¹ dx/x divergen, sedangkan ∫₀¹ dx/√x konvergen. Latihan: tentukan status ∫₀¹ dx/x^{0,99}.",
        "Pembahasan tidak membahas orde yang berimpit dengan batas; kasus p = 1 sudah dibahas pada Bab 4.",
        "Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 18.",
        "Menganggap setiap ledakan menghasilkan luas tak berhingga tanpa memeriksa ordenya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 batas orde ledakan.",
    ),
)
