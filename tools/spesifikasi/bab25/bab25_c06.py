# -*- coding: utf-8 -*-
"""bab25_c06.py — Bab 6 Buku 25: Langkah Menemukan Potensial Skalar."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 mencari potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 prosedur potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Finding Potential Functions*."

BAB = bab(
    "Langkah Menemukan Potensial Skalar",
    "Bab ini menurunkan potensial melalui integrasi terhadap satu peubah lebih dulu, lalu menentukan fungsi sisanya.",
    "Tanpa pencarian potensial melalui integral garis dari titik acuan; cara itu dibahas sebagai pembanding di Bab 14.",
    s(
        "Integrasi komponen pertama",
        "Pembaca mampu mengintegralkan komponen pertama, lalu menambahkan fungsi sisa.",
        ["Integrasi P terhadap x", "Fungsi sisa h(y)", "Contoh F = ⟨2x y, x²⟩"],
        "Langkah pertama pencarian potensial adalah mengintegralkan komponen pertama terhadap peubahnya. Hasilnya memuat fungsi sisa "
        "yang hanya bergantung peubah lain.",
        "Pertama integralkan P terhadap x, lalu tuliskan fungsi sisanya, kemudian lanjutkan ke komponen berikutnya, misalnya "
        "F = ⟨2x y, x²⟩.",
        "Contoh: F = ⟨2x y, x²⟩ memberi φ = x² y + h(y) dari integrasi komponen pertamanya. Latihan: integralkan komponen pertama "
        "medan ⟨3x², 2y⟩.",
        "Pembahasan tidak membahas urutan integrasi lain; urutannya dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A Bab 2 dan aturan pangkat Buku 04 Bab 4.",
        "Menuliskan potensial tanpa fungsi sisa sehingga jawabannya terlalu sempit.",
        S1,
    ),
    s(
        "Menentukan fungsi sisa",
        "Pembaca mampu menentukan fungsi sisa, lalu memastikan hasilnya bebas peubah lain.",
        ["Turunan hasil terhadap peubah sisa", "Penyamaan dengan komponen kedua", "Contoh lanjutan F = ⟨2x y, x²⟩"],
        "Fungsi sisa ditentukan dengan menurunkan hasil sementara terhadap peubah sisa lalu menyamakannya dengan komponen kedua. "
        "Hasil fungsi sisa harus bebas peubah yang sudah dipakai.",
        "Pertama turunkan hasil sementara terhadap y, lalu samakan dengan Q, kemudian tentukan h(y), misalnya lanjutan "
        "F = ⟨2x y, x²⟩.",
        "Contoh: untuk F = ⟨2x y, x²⟩ turunannya x² sehingga h′(y) = 0 dan φ = x² y. Latihan: tentukan fungsi sisa untuk "
        "F = ⟨2x, 2y⟩.",
        "Pembahasan tidak membahas fungsi sisa yang memuat dua peubah; bentuk itu menandakan medan tidak konservatif.",
        "Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1.",
        "Menuliskan h(y) sebagai fungsi x sehingga hasilnya salah.",
        S2,
    ),
    s(
        "Verifikasi potensial hasil pencarian",
        "Pembaca mampu memverifikasi, lalu menolak potensial yang tidak cocok.",
        ["Gradien potensial harus sama dengan medan", "Pemeriksaan kedua komponen", "Contoh φ = x² y"],
        "Potensial hasil pencarian diverifikasi dengan menghitung gradiennya dan membandingkan dengan medan semula. Kedua komponen "
        "harus cocok, bukan hanya komponen yang dipakai saat integrasi.",
        "Pertama hitung gradien potensialnya, lalu bandingkan dengan medan, kemudian pastikan keduanya cocok, misalnya φ = x² y.",
        "Contoh: gradien x² y adalah ⟨2x y, x²⟩ sehingga cocok dengan medan semula. Latihan: verifikasi potensial x² + y² untuk "
        "medan ⟨2x, 2y⟩.",
        "Pembahasan tidak membahas verifikasi dengan nilai numerik; verifikasi memakai gradien.",
        "Subbab ini memakai Subbab B dan Subbab D Bab 2.",
        "Memeriksa hanya komponen pertama sehingga kekeliruan fungsi sisa lolos.",
        S3,
    ),
    s(
        "Urutan integrasi yang berbeda",
        "Pembaca mampu memilih urutan integrasi, lalu menjelaskan kesamaan hasilnya.",
        ["Integrasi mulai dari Q", "Kesamaan potensial hingga tetapan", "Contoh F = ⟨y², 2x y⟩"],
        "Pencarian potensial dapat dimulai dari komponen kedua, dan hasilnya sama hingga tetapan. Pilihan urutan ditentukan oleh "
        "komponen yang lebih mudah diintegralkan.",
        "Pertama pilih komponen yang lebih mudah, lalu integralkan, kemudian tentukan fungsi sisanya, misalnya F = ⟨y², 2x y⟩.",
        "Contoh: F = ⟨y², 2x y⟩ memberi φ = x y² baik dari komponen pertama maupun kedua. Latihan: kerjakan medan ⟨2x y², 2x² y⟩ "
        "dengan kedua urutan.",
        "Pembahasan tidak membahas pemilihan urutan untuk medan tiga komponen; urutannya dibahas pada latihan Bab 12.",
        "Subbab ini memakai Subbab A dan Subbab B.",
        "Menganggap kedua urutan memberi potensial yang berbeda fungsi, bukan hanya berbeda tetapan.",
        S1,
    ),
    s(
        "Kasus batas: medan yang gagal pada langkah fungsi sisa",
        "Pembaca mampu mengenali kegagalan, lalu menyimpulkan medan tidak konservatif.",
        ["Fungsi sisa yang memuat dua peubah", "Kesimpulan medan tidak konservatif", "Contoh F = ⟨x² − y x, y² − x y⟩"],
        "Bila fungsi sisa yang diperoleh memuat peubah yang seharusnya sudah hilang, medan itu tidak konservatif. Kegagalan pada "
        "langkah ini setara dengan gagal uji turunan silang.",
        "Pertama jalankan langkah integrasi, lalu periksa bentuk fungsi sisanya, kemudian simpulkan sifat medannya, misalnya medan "
        "bergagal uji.",
        "Contoh: pada F = ⟨x² − y x, y² − x y⟩ fungsi sisa memuat x sehingga tidak ada potensial. Latihan: periksa medan "
        "⟨x y, x y⟩.",
        "Pembahasan tidak membahas kegagalan pada medan tiga komponen; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pencarian potensial.",
        "Memaksakan potensial pada medan tidak konservatif dengan mengabaikan peubah sisa.",
        S2,
    ),
)
