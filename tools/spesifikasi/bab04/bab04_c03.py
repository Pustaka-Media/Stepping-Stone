# -*- coding: utf-8 -*-
"""bab04_c03.py — Bab 3 Buku 04: Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai."""

from _umum import bab, s

BAB = bab(
    "Aturan Penjumlahan, Aturan Hasil Kali, dan Aturan Rantai",
    "Bab ini memasang tiga aturan yang mengubah pekerjaan menurunkan dari pengerjaan limit menjadi pengerjaan "
    "aljabar. Ketiganya dipakai berulang pada seluruh buku lain, sehingga kesalahan kecil di sini akan menjalar "
    "ke banyak tempat.",
    s(
        "Aturan jumlah, selisih, dan kelipatan konstan",
        "Pembaca mampu menurunkan penjumlahan, selisih, dan kelipatan konstan fungsi dengan memakai aturan "
        "linearitas, lalu menjelaskan mengapa aturan itu berlaku.",
        [
            "Aturan (f + g)′ = f′ + g′ dan (c f)′ = c f′",
            "Alasan: limit jumlah sama dengan jumlah limit",
            "Contoh y = 3x² − 5x + 7 yang memberi 6x − 5",
        ],
        "Aturan linearitas menyatakan bahwa turunan penjumlahan adalah penjumlahan turunan, dan turunan kelipatan "
        "konstan adalah kelipatan turunannya. Suku tetapan turunannya nol.",
        "Pertama turunkan setiap suku secara terpisah, lalu jumlahkan hasilnya, kemudian periksa suku tetapan, "
        "misalnya 3x² − 5x + 7 memberi 6x − 5 + 0.",
        "Contoh: y = 3x² − 5x + 7 mempunyai y′ = 6x − 5 sehingga di x = 2 nilainya 7. Latihan: turunkan "
        "y = 4x³ + 2x − 9.",
        "Pembahasan memakai aturan ini sebagai alat; pembuktiannya melalui hukum limit sudah dibahas pada Buku 03 "
        "Bab 11 dan tidak diulang.",
        "Subbab ini memakai aturan pangkat Bab 2 Subbab A dan menjadi dasar Subbab B sampai E.",
        "Menurunkan suku tetapan sebagai bilangan yang tetap ada, sehingga hasilnya memuat tetapan yang "
        "seharusnya hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 aturan jumlah "
        "dan kelipatan konstan.",
    ),
    s(
        "Aturan hasil kali dua fungsi",
        "Pembaca mampu menurunkan hasil kali dua fungsi dengan aturan hasil kali, lalu memeriksa hasilnya pada "
        "satu titik.",
        [
            "Bentuk (f g)′ = f′ g + f g′",
            "Pemeriksaan hasil melalui nilai di satu titik",
            "Contoh y = x² sin x yang memberi 2x sin x + x² cos x",
        ],
        "Aturan hasil kali menyatakan bahwa turunan hasil kali dua fungsi memuat dua suku, yaitu turunan fungsi "
        "pertama dikali fungsi kedua ditambah fungsi pertama dikali turunan fungsi kedua.",
        "Pertama tandai kedua faktornya, lalu turunkan masing-masing secara bergantian, kemudian jumlahkan kedua "
        "hasilnya, misalnya x² sin x memberi 2x sin x + x² cos x.",
        "Contoh: y = x² sin x mempunyai y′(π/2) = 2(π/2)(1) + (π²/4)(0) = π ≈ 3,1416. Latihan: turunkan "
        "y = (x + 1)(x² + 3).",
        "Pembahasan memakai aturan hasil kali sebagai aturan yang harus dihafal; pembuktiannya melalui definisi "
        "limit tidak dituntut di sini, dan asal-usulnya menjadi bahan Buku 39.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menurunkan hasil kali sebagai hasil kali turunan, sehingga dua suku silang hilang seluruhnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.3 aturan hasil kali.",
    ),
    s(
        "Mengapa aturan hasil kali memuat dua suku",
        "Pembaca mampu menjelaskan asal dua suku pada aturan hasil kali melalui pembacaan perubahan, lalu memakai "
        "penjelasan itu untuk mengingat aturannya.",
        [
            "Pembacaan perubahan luas persegi panjang sebagai penjelas dua suku",
            "Suku silang yang menjadi sangat kecil sehingga terbuang",
            "Contoh luas A(x) = x · x yang memberi 2x",
        ],
        "Dua suku pada aturan hasil kali berasal dari dua cara sebuah perkalian dapat berubah: faktor pertama "
        "berubah, atau faktor kedua berubah. Kedua perubahan itu terjadi bersama dan masing-masing menyumbang satu "
        "suku.",
        "Pertama bayangkan hasil kali sebagai luas, lalu periksa perubahan akibat tiap faktor, kemudian jumlahkan "
        "kedua sumbangan itu, misalnya x · x memberi x + x = 2x.",
        "Contoh: pada A = x · x perubahan akibat faktor pertama adalah dx · x dan akibat faktor kedua x · dx, "
        "sehingga jumlahnya 2x dx. Latihan: jelaskan dua suku pada turunan x³ sin x dengan cara yang sama.",
        "Pembahasan hanya memberi penjelasan pengingat; pembuktian formal melalui limit tidak dituntut di sini.",
        "Subbab ini memakai Subbab B dan menjadi penguat hafalan aturan.",
        "Menghafal aturan tanpa memahami asalnya, sehingga salah satu suku sering tertukar urutannya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.4 penjelasan aturan hasil kali.",
    ),
    s(
        "Aturan rantai untuk fungsi komposisi",
        "Pembaca mampu menurunkan fungsi komposisi dengan aturan rantai, lalu menunjukkan lapisan yang diturunkan "
        "secara berurutan.",
        [
            "Bentuk (f ∘ g)′ = f′(g(x)) · g′(x)",
            "Penurunan lapisan luar yang masih memuat fungsi dalam",
            "Contoh y = (3x² + 1)^5 yang memberi 30x(3x² + 1)^4",
        ],
        "Aturan rantai menyatakan bahwa turunan komposisi adalah turunan lapisan luar yang dihitung pada lapisan "
        "dalam, dikalikan turunan lapisan dalamnya. Banyaknya faktor sama dengan banyaknya lapisan.",
        "Pertama tandai lapisan luar dan dalamnya, lalu turunkan lapisan luar sambil menahan isinya, kemudian "
        "kalikan dengan turunan lapisan dalam, misalnya (3x² + 1)^5 memberi 5(3x² + 1)^4 · 6x.",
        "Contoh: y = (3x² + 1)^5 mempunyai y′(1) = 30 · 4⁴ = 7680. Latihan: turunkan y = (x³ − 2x)^4.",
        "Pembahasan tidak menurunkan bukti aturan rantai; bukti itu memerlukan kehati-hatian pada pembagian oleh "
        "nol dan menjadi bahan Buku 39, sedangkan di sini aturan dipakai sebagai alat.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 15.",
        "Menurunkan lapisan luar tanpa mengalikannya dengan turunan lapisan dalam, sehingga hasilnya kehilangan "
        "faktor terpenting.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.4 aturan rantai.",
    ),
    s(
        "Kasus batas: komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya",
        "Pembaca mampu menunjukkan komposisi yang aturan rantainya gagal karena lapisan luarnya tidak terturunkan "
        "di titik yang dipakai, lalu menjelaskan sebabnya.",
        [
            "Contoh komposisi dengan lapisan luar berupa nilai mutlak",
            "Titik bayangan tempat lapisan luar tidak terturunkan",
            "Perbandingan dengan komposisi yang lapisan luarnya terturunkan di semua titik",
        ],
        "Titik bayangan adalah nilai yang masuk ke lapisan luar setelah lapisan dalam dihitung. Bila lapisan luar "
        "tidak terturunkan di titik itu, aturan rantai tidak dapat dipakai di sana walaupun lapisan dalamnya "
        "terturunkan.",
        "Pertama tentukan lapisan luarnya, lalu periksa titik tempat lapisan itu tidak terturunkan, kemudian "
        "periksa apakah lapisan dalam menghasilkan titik itu, misalnya |x² − 1| gagal di x = ±1.",
        "Contoh: y = |x² − 1| tidak terturunkan di x = ±1 karena lapisan luar |u| tidak terturunkan di u = 0. "
        "Latihan: periksa titik tempat y = √(x² − 4) tidak terturunkan.",
        "Pembahasan berhenti pada penunjukan titik; penggolongan tuntas titik tak terturunkan dibahas pada Bab 11.",
        "Subbab ini menutup Bab 3 dan menyiapkan Bab 15.",
        "Memakai aturan rantai tanpa memeriksa lapisan luar, sehingga turunan dihitung di titik yang sebenarnya "
        "tidak ada.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.4 keterbatasan aturan rantai.",
    ),
)
