# -*- coding: utf-8 -*-
"""bab38_c11.py — Bab 11 Buku 38: Fungsi dengan Turunan Orde Dua: F(x, y, y', y'')."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Higher Order Variations*, pembobot yang memuat turunan kedua."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan persamaan orde empat."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan orde empat."
S4 = "Paul's Online Math Notes, *Differential Equations — Higher Order*, penyelesaian persamaan orde empat sederhana."

BAB = bab(
    "Fungsi dengan Turunan Orde Dua: F(x, y, y', y'')",
    "Bab ini memperluas persamaan Euler ke pembobot yang memuat turunan kedua fungsi, beserta syarat batas tambahan yang "
    "diperlukan.",
    "Pembahasan dibatasi pada pembobot yang memuat turunan kedua dengan syarat batas di kedua ujung. Pembobot yang memuat "
    "turunan lebih tinggi tidak dibahas.",
    s(
        "Bentuk pembobot dengan turunan kedua",
        "Pembaca mampu mengenali pembobot yang memuat turunan kedua dan menyebut contohnya.",
        ["Kelengkungan", "Turunan kedua", "Contoh baku"],
        "Pembobot yang memuat turunan kedua muncul ketika ukuran yang dinilai bergantung pada kelengkungan, seperti energi "
        "lentur batang. Pembobotnya memuat fungsi, turunan pertama, dan turunan kedua sekaligus.",
        "Periksa ketergantungan pembobotnya, tandai suku turunan keduanya, lalu tentukan contoh yang sesuai.",
        "Contoh: energi lentur batang sebanding dengan integral kuadrat kelengkungannya. Latihan: periksa apakah pembobot yang "
        "hanya memuat turunan pertama tercakup bab ini.",
        "Pembahasan tidak membahas pembobot dengan turunan ketiga; kasus orde dua dipakai.",
        "Subbab ini melanjutkan pembobot orde satu Bab 4 dan membuka kasus baru.",
        "Menganggap pembobot dengan turunan kedua sama penanganannya dengan pembobot orde satu.",
        S1,
    ),
    s(
        "Persamaan Euler orde empat",
        "Pembaca mampu menuliskan bentuk persamaan Euler untuk pembobot dengan turunan kedua.",
        ["Turunan kedua pembobot", "Turunan total dua kali", "Orde empat"],
        "Persamaan Euler untuk pembobot semacam ini memuat turunan total kedua dari turunan parsial pembobot terhadap turunan "
        "keduanya. Persamaannya berorde empat sehingga menuntut empat syarat batas.",
        "Susun suku-sukunya, tulis turunan totalnya, lalu tentukan orde persamaannya dan jumlah syarat yang diperlukan.",
        "Contoh: pembobot kuadrat turunan kedua memberi persamaan dengan turunan keempat fungsi sama dengan nol. Latihan: tentukan "
        "orde persamaan untuk pembobot yang memuat kuadrat turunan kedua.",
        "Pembahasan tidak membahas penurunan secara rinci; bentuk hasilnya yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab.",
        "Melewatkan suku turunan total kedua sehingga orde persamaannya kurang.",
        S2,
    ),
    s(
        "Syarat batas tambahan",
        "Pembaca mampu menetapkan empat syarat batas yang diperlukan.",
        ["Dua syarat per ujung", "Nilai dan turunan", "Kasus ujung bebas"],
        "Persamaan orde empat menuntut dua syarat di setiap ujung, biasanya nilai fungsi dan turunannya. Pada ujung bebas, syarat "
        "itu digantikan syarat alami yang menyangkut turunan yang lebih tinggi.",
        "Tentukan status tiap ujungnya, tetapkan dua syaratnya, lalu periksa jumlah seluruhnya.",
        "Contoh: balok terjepit di kedua ujung menuntut lendutan dan kemiringan nol di kedua ujung. Latihan: tentukan syarat untuk "
        "ujung bebas pada masalah yang sama.",
        "Pembahasan tidak membahas syarat campuran yang rumit; kasus baku dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi kelengkapan masalah.",
        "Memberi dua syarat saja pada persamaan orde empat sehingga jawabannya belum tertentu.",
        S3,
    ),
    s(
        "Contoh lentur batang",
        "Pembaca mampu menyelesaikan contoh lentur batang secara sederhana.",
        ["Persamaan orde empat", "Beban terbagi", "Lendutan"],
        "Contoh lentur batang menuntut penyelesaian persamaan orde empat dengan beban terbagi. Penyelesaiannya memuat empat "
        "konstanta yang ditentukan oleh syarat batasnya.",
        "Tulis persamaannya, integrasikan empat kali, lalu tentukan keempat konstantanya dari syarat batas.",
        "Contoh: batang dengan beban seragam dan kedua ujung ditumpu memberi lendutan simetris yang puncaknya di tengah. Latihan: "
        "tentukan bentuk lendutan untuk beban yang berbeda.",
        "Pembahasan tidak membahas bahan tak homogen; batang seragam dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi contoh terapan.",
        "Mengintegrasikan tiga kali sehingga jumlah konstantanya kurang satu.",
        S4,
    ),
    s(
        "Batas kasus turunan kedua",
        "Pembaca mampu menyebutkan batas kasus pembobot dengan turunan kedua.",
        ["Syarat batas lebih banyak", "Penyelesaian lebih sulit", "Pilihan pendekatan"],
        "Pembobot dengan turunan kedua menuntut syarat batas lebih banyak dan penyelesaian yang lebih sulit. Untuk masalah yang "
        "rumit, pendekatan numerik lebih praktis daripada penyelesaian analitis.",
        "Hitung jumlah syaratnya, nilai kesulitan penyelesaiannya, lalu putuskan pendekatan yang dipakai.",
        "Contoh: masalah lentur dengan beban tak seragam lebih praktis diselesaikan dengan pendekatan diskrit. Latihan: sebutkan "
        "dua keadaan yang menuntut pendekatan numerik.",
        "Pembahasan tidak membahas metode numerik secara rinci; arah pemilihannya yang ditandai.",
        "Subbab ini menutup Bab 11 dan menyambung ke pemeriksaan minimum Bab 12.",
        "Memaksakan penyelesaian analitis pada masalah yang syarat batasnya tidak dapat dipenuhi bentuk sederhana.",
        S1,
    ),
)
