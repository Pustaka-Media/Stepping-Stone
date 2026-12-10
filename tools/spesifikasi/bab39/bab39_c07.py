# -*- coding: utf-8 -*-
"""bab39_c07.py — Bab 7 Buku 39: Eksistensi Akar Real Polinomial dari Sifat Kelengkapan."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.3 penerapan teorema nilai antara."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §4.5 akar polinomial."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Roots of Polynomials*, keberadaan akar real."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan akar dan tanda fungsi."

BAB = bab(
    "Eksistensi Akar Real Polinomial dari Sifat Kelengkapan",
    "Bab ini membuktikan keberadaan akar real polinomial berderajat ganjil melalui analisis kelengkapan, lalu menaksir letak "
    "akarnya dengan pembagian selang.",
    "Pembahasan dibatasi pada keberadaan dan penaksiran letak akar. Rumus akar secara eksplisit tidak dicari kecuali pada kasus "
    "sederhana.",
    s(
        "Perilaku polinomial di kedua ujung",
        "Pembaca mampu menentukan perilaku polinomial berderajat ganjil di kedua ujungnya.",
        ["Suku berpangkat tertinggi", "Tanda berlawanan", "Batas nilai"],
        "Polinomial berderajat ganjil dengan koefisien terdepan positif bernilai negatif untuk bilangan sangat negatif dan positif "
        "untuk bilangan sangat positif. Karena itu tandanya berbeda di kedua ujung.",
        "Periksa derajat dan koefisien terdepannya, tentukan tanda di kedua ujung, lalu simpulkan perbedaan tandanya.",
        "Contoh: polinomial pangkat tiga dikurangi fungsi dikurangi satu bernilai negatif di satu dan positif di dua. Latihan: "
        "tentukan tanda di kedua ujung untuk polinomial pangkat tiga ditambah fungsi.",
        "Pembahasan tidak membahas polinomial berderajat genap yang tidak selalu berganti tanda; derajat ganjil dipakai.",
        "Subbab ini melanjutkan teorema nilai antara Bab 5 dan menjadi langkah pertama.",
        "Menyimpulkan perbedaan tanda dari derajat polinomial tanpa memeriksa koefisien terdepannya.",
        S1,
    ),
    s(
        "Keberadaan akar real",
        "Pembaca mampu membuktikan bahwa polinomial berderajat ganjil memiliki akar real.",
        ["Nilai berlawanan tanda", "Kekontinuan", "Teorema nilai antara"],
        "Karena tandanya berbeda di kedua ujung dan polinomialnya kontinu, teorema nilai antara menjamin adanya titik yang "
        "nilainya nol. Titik itu adalah akar real polinomialnya.",
        "Tunjukkan perbedaan tandanya, gunakan kekontinuan polinomial, lalu terapkan teorema nilai antara.",
        "Contoh: polinomial pangkat tiga dikurangi fungsi dikurangi satu memiliki akar di antara satu dan dua. Latihan: tunjukkan "
        "keberadaan akar untuk polinomial pangkat lima dikurangi fungsi.",
        "Pembahasan tidak membahas banyaknya akar real; keberadaan satu akar dibuktikan.",
        "Subbab ini melanjutkan Subbab A dan teorema nilai antara Bab 5.",
        "Menerapkan teorema nilai antara pada selang yang tidak memuat perubahan tanda sehingga kesimpulannya kosong.",
        S3,
    ),
    s(
        "Menaksir letak akar dengan bagi dua",
        "Pembaca mampu menaksir letak akar dengan pembagian selang berulang.",
        ["Selang awal", "Tanda di titik tengah", "Pelebaran ketelitian"],
        "Penaksiran dilakukan dengan membagi selang yang memuat akar menjadi dua dan memilih bagian yang tandanya masih "
        "berlawanan. Setiap pembagian memperkecil panjang selang menjadi separuhnya.",
        "Tentukan selang awal bertanda berlawanan, bagi dua, pilih bagian yang mempertahankan perbedaan tanda, lalu ulangi.",
        "Contoh: akar polinomial pangkat tiga dikurangi fungsi dikurangi satu terletak di antara 1,25 dan 1,375 setelah dua "
        "pembagian. Latihan: lanjutkan tiga pembagian berikutnya.",
        "Pembahasan tidak membahas laju konvergensi secara formal; panjang selang yang mengecil dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi cara penaksiran.",
        "Memilih bagian selang yang tandanya sama sehingga akarnya justru terlewat.",
        S2,
    ),
    s(
        "Ketelitian dan jumlah pembagian",
        "Pembaca mampu menghitung jumlah pembagian untuk mencapai ketelitian tertentu.",
        ["Panjang awal", "Setengah berpangkat", "Perbandingan dengan toleransi"],
        "Panjang selang setelah n pembagian adalah panjang awal dibagi dua pangkat n. Jumlah pembagian yang diperlukan ditentukan "
        "dengan membandingkan panjang itu terhadap toleransi.",
        "Hitung panjang awal, tentukan n yang membuat panjangnya di bawah toleransi, lalu periksa hasilnya.",
        "Contoh: selang awal berpanjang satu mencapai panjang di bawah seperseribu setelah sepuluh pembagian. Latihan: hitung n "
        "untuk toleransi satu per sejuta.",
        "Pembahasan tidak membahas metode berorde lebih tinggi; pembagian dua dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi perkiraan kerja.",
        "Menghitung n dari panjang selang tanpa memperhitungkan panjang awalnya.",
        S4,
    ),
    s(
        "Batas penaksiran ini",
        "Pembaca mampu menyebutkan batas penaksiran yang dipakai.",
        ["Satu akar", "Tanpa rumus eksak", "Akar kompleks"],
        "Penaksiran ini hanya memberi letak satu akar real tanpa rumus eksaknya, dan tidak memberi informasi tentang akar kompleks. "
        "Untuk keperluan lain, metode lain diperlukan.",
        "Catat hasil yang diperoleh, tandai yang tidak diperoleh, lalu hubungkan dengan kebutuhan lain.",
        "Contoh: penaksiran memberi letak akar tetapi tidak memberi nilai eksaknya dalam bentuk akar. Latihan: sebutkan dua hal "
        "yang tidak diberikan oleh penaksiran ini.",
        "Pembahasan tidak membahas akar kompleks; akar real dipakai.",
        "Subbab ini menutup Bab 7 dan menyambung ke teorema limit Bab 8.",
        "Menyajikan letak akar sebagai nilai akar eksak.",
        S1,
    ),
)
