# -*- coding: utf-8 -*-
"""bab12_c02.py — Bab 2 Buku 12: Integral dengan Batas Tak Hingga di Satu dan Dua Arah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integral dengan Batas Tak Hingga di Satu dan Dua Arah",
    "Bab ini mengerjakan integral dengan batas tak berhingga secara utuh: penulisan limit, pencarian antiturunan, "
    "penilaian, dan pembacaan hasilnya.",
    s(
        "Batas tak hingga pada ujung atas",
        "Pembaca mampu menilai integral dengan batas tak berhingga di ujung atas, lalu menyimpulkan statusnya.",
        [
            "Penggantian batas atas dengan peubah lalu limit",
            "Penilaian antiturunan pada kedua batas",
            "Contoh ∫₁^∞ dx/x²",
        ],
        "Batas tak berhingga di ujung atas ditangani dengan menggantinya oleh peubah lalu mengambil limit. Penilaian "
        "dilakukan pada batas bawah dan limit batas atas.",
        "Pertama tuliskan limitnya, lalu cari antiturunannya, kemudian nilai dan simpulkan, misalnya dx/x² pada "
        "[1, ∞).",
        "Contoh: ∫₁^∞ dx/x² = 1. Latihan: hitung ∫₁^∞ dx/x³.",
        "Pembahasan tidak membahas integral dengan batas bawah tak berhingga; bentuk itu dibahas pada Subbab B.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi pola dasar bab ini.",
        "Menuliskan hasil dengan mengganti batas tak berhingga langsung menjadi nol tanpa melalui limit.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 batas atas tak hingga.",
    ),
    s(
        "Batas tak hingga pada ujung bawah",
        "Pembaca mampu menilai integral dengan batas tak berhingga di ujung bawah, lalu memeriksa tanda hasilnya.",
        [
            "Penggantian batas bawah dengan peubah lalu limit",
            "Arah penilaian yang terbalik",
            "Contoh ∫_{−∞}^0 eˣ dx",
        ],
        "Batas tak berhingga di ujung bawah ditangani dengan cara yang sama, tetapi arah penilaiannya terbalik. Kesalahan "
        "tanda paling sering muncul pada keadaan ini.",
        "Pertama tuliskan limit untuk batas bawah, lalu cari antiturunannya, kemudian nilai dengan arah yang benar, "
        "misalnya eˣ pada (−∞, 0].",
        "Contoh: ∫_{−∞}^0 eˣ dx = 1. Latihan: hitung ∫_{−∞}^0 e^{2x} dx.",
        "Pembahasan tidak membahas integral dengan kedua batas tak berhingga; bentuk itu dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A dan Buku 10 Bab 4.",
        "Membalik arah penilaian, sehingga hasilnya menjadi negatif dari nilai yang seharusnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 batas bawah tak hingga.",
    ),
    s(
        "Kedua batas tak berhingga dan pemecahan di satu titik",
        "Pembaca mampu memecah integral dengan dua batas tak berhingga menjadi dua bagian, lalu menyimpulkan "
        "kekonvergenannya secara terpisah.",
        [
            "Pemecahan di titik sembarang yang aman",
            "Kedua bagian harus konvergen",
            "Contoh ∫_{−∞}^∞ dx/(1 + x²)",
        ],
        "Integral dengan dua batas tak berhingga dipecah di satu titik menjadi dua integral. Keduanya harus konvergen "
        "sendiri-sendiri agar integral aslinya konvergen.",
        "Pertama pecah di titik aman, lalu nilai kedua bagian, kemudian simpulkan, misalnya dx/(1 + x²) pada seluruh "
        "garis.",
        "Contoh: ∫_{−∞}^∞ dx/(1 + x²) = π, dengan kedua bagian bernilai π/2. Latihan: hitung "
        "∫_{−∞}^∞ dx/(4 + x²).",
        "Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan B dan menjadi pola dua arah.",
        "Menjumlahkan dua bagian yang divergen menjadi nol, seolah-olah hasilnya konvergen karena simetrinya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 dua batas tak hingga.",
    ),
    s(
        "Menilai hasil melalui tafsiran luas",
        "Pembaca mampu menafsirkan hasil integral tak wajar melalui luas daerah, lalu memeriksa kewajarannya.",
        [
            "Luas daerah berhingga di bawah kurva",
            "Pemeriksaan kewajaran hasil",
            "Contoh dx/(1 + x²) dan e^{−x}",
        ],
        "Sebagian integral tak wajar yang konvergen memiliki tafsiran luas yang berhingga. Tafsiran itu memberi "
        "pemeriksaan kewajaran atas nilai yang diperoleh.",
        "Pertama tafsirkan integrannya sebagai tinggi daerah, lalu perkirakan luasnya, kemudian bandingkan dengan hasil, "
        "misalnya 1/(1 + x²).",
        "Contoh: ∫₀^∞ dx/(1 + x²) = π/2 sesuai dengan luas daerah yang mengecil cepat. Latihan: taksir luas di bawah "
        "e^{−x} pada [0, ∞).",
        "Pembahasan tidak membahas tafsiran luas secara rinci; tafsiran itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Subbab C dan Buku 10 Bab 1.",
        "Menerima hasil yang jauh dari perkiraan luas tanpa memeriksa kembali penilaian batasnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 tafsiran luas.",
    ),
    s(
        "Kasus batas: batas tak hingga yang menghasilkan limit berayun",
        "Pembaca mampu menangani batas tak berhingga yang limitnya berayun, lalu menyimpulkan statusnya dengan benar.",
        [
            "Contoh ∫₀^∞ cos x dx",
            "Limit yang tidak ada",
            "Bedanya dengan limit yang menuju tak hingga",
        ],
        "Sebagian integral tak wajar divergen karena limitnya tidak ada, bukan karena menuju tak hingga. Ayunan pada "
        "ujung atas membuat limitnya tidak memiliki nilai.",
        "Pertama cari antiturunannya, lalu periksa perilaku limitnya, kemudian simpulkan statusnya, misalnya cos x pada "
        "[0, ∞).",
        "Contoh: ∫₀^∞ cos x dx divergen karena limit sin R tidak ada ketika R menuju tak hingga. Latihan: tentukan status "
        "∫₀^∞ sin 2x dx.",
        "Pembahasan tidak membahas pengertian divergen melalui nilai utama; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 4.",
        "Menyimpulkan konvergen karena antiturunannya terbatas, padahal limitnya tidak memiliki nilai.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 limit berayun.",
    ),
)
