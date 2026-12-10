# -*- coding: utf-8 -*-
"""bab36_c03.py — Bab 3 Buku 36: Akar Kompleks Orde Dua: Solusi Berosilasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 akar kompleks persamaan karakteristik."
S2 = "Paul's Online Math Notes, *Differential Equations — Complex Roots*, penurunan solusi dari akar kompleks."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 akar kompleks dan solusi berosilasi."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, bentuk amplitudo-fase pada solusi berosilasi."

BAB = bab(
    "Akar Kompleks Orde Dua: Solusi Berosilasi",
    "Bab ini membahas akar karakteristik berbentuk kompleks, yang menghasilkan solusi berosilasi dengan amplitudo yang "
    "meluruh atau tumbuh.",
    "Pembahasan dibatasi pada persamaan homogen berkoefisien tetap. Gaya luar dan resonansi dibahas pada Bab 11.",
    s(
        "Akar kompleks dan bentuk eksponensial kompleks",
        "Pembaca mampu menentukan akar kompleks persamaan karakteristik dan menuliskan solusinya.",
        ["Bagian nyata", "Bagian imajiner", "Rumus Euler"],
        "Akar berbentuk −p ± qi memberi solusi eksponensial kompleks. Dengan rumus Euler, solusi itu diubah menjadi pasangan "
        "kosinus dan sinus yang dikalikan e^{−pt}.",
        "Tentukan akar kompleksnya, tulis eksponensialnya, terapkan rumus Euler, lalu susun solusi realnya.",
        "Contoh: r² + 2r + 5 = 0 memberi akar −1 ± 2i sehingga solusinya e^{−t}(c₁ cos 2t + c₂ sin 2t). Latihan: selesaikan "
        "y'' + 4y' + 13y = 0.",
        "Pembahasan tidak membahas bilangan kompleks dari awal; pembaca dianggap sudah mengenalnya.",
        "Subbab ini melanjutkan akar real Bab 2 dan menjadi dasar solusi berosilasi.",
        "Membuang bagian imajiner akar sehingga solusi sinus dan kosinusnya hilang.",
        S2,
    ),
    s(
        "Frekuensi dan laju peluruhan",
        "Pembaca mampu membaca frekuensi osilasi dan laju peluruhan dari akar kompleks.",
        ["Bagian imajiner sebagai frekuensi", "Bagian nyata sebagai peluruhan", "Tetapan waktu"],
        "Bagian imajiner akar menentukan frekuensi osilasi, sedangkan bagian nyata menentukan laju peluruhan amplitudo. Bagian "
        "nyata negatif memberi osilasi yang mengecil.",
        "Baca bagian imajiner dan nyata, tafsirkan sebagai frekuensi dan peluruhan, lalu hitung tetapan waktunya.",
        "Contoh: akar −1 ± 2i memberi frekuensi 2 dan peluruhan e^{−t} dengan tetapan waktu 1. Latihan: tafsirkan akar −0,5 ± 3i.",
        "Pembahasan tidak membahas hubungan frekuensi dengan satuan sudut; frekuensi sudut dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi tafsiran praktis.",
        "Menukar peran bagian nyata dan imajiner sehingga frekuensinya salah.",
        S4,
    ),
    s(
        "Bentuk amplitudo dan fase",
        "Pembaca mampu menuliskan solusi berosilasi dalam bentuk amplitudo dan fase.",
        ["Amplitudo gabungan", "Sudut fase", "Penulisan ringkas"],
        "Kombinasi kosinus dan sinus dengan frekuensi sama dapat ditulis sebagai satu kosinus dengan amplitudo dan sudut fase. "
        "Bentuk itu lebih mudah ditafsirkan secara fisis.",
        "Hitung amplitudo dari akar jumlah kuadrat koefisien, hitung fasenya, lalu tulis bentuk ringkasnya.",
        "Contoh: cos 2t + sin 2t dapat ditulis sebagai √2 cos(2t − π/4). Latihan: tulis 3 cos t + 4 sin t dalam bentuk "
        "amplitudo-fase.",
        "Pembahasan tidak membahas penentuan kuadran fase secara rinci; contoh dipilih pada kuadran pertama.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk yang dipakai pada getaran.",
        "Menghitung amplitudo dengan menjumlahkan koefisien, bukan akar jumlah kuadratnya.",
        S3,
    ),
    s(
        "Syarat awal pada solusi berosilasi",
        "Pembaca mampu menerapkan syarat awal pada solusi berosilasi.",
        ["Nilai awal", "Kecepatan awal", "Penyelesaian konstanta"],
        "Syarat awal pada solusi berosilasi menentukan amplitudo dan fase osilasinya. Nilai awal menentukan posisi, sedangkan "
        "turunan pada titik awal menentukan kecepatan.",
        "Substitusikan nilai awal, turunkan untuk kecepatan awal, lalu selesaikan kedua konstantanya.",
        "Contoh: pada y = c₁ cos 2t + c₂ sin 2t dengan y(0) = 1 dan y'(0) = 0 diperoleh c₁ = 1 dan c₂ = 0. Latihan: tentukan "
        "konstanta untuk y(0) = 0 dan y'(0) = 4.",
        "Pembahasan tidak membahas syarat awal yang memberi osilasi nol; kasus itu tetap ditangani rumus yang sama.",
        "Subbab ini melanjutkan Subbab A dan C serta menjadi penerapan syarat awal.",
        "Mengabaikan kecepatan awal sehingga fasenya keliru.",
        S1,
    ),
    s(
        "Membaca grafik solusi berosilasi",
        "Pembaca mampu membaca grafik solusi berosilasi beserta selubungnya.",
        ["Selubung eksponensial", "Periode osilasi", "Jumlah osilasi sebelum meredam"],
        "Grafik solusi berosilasi terkurung dalam selubung eksponensial yang meluruh. Periodenya ditentukan frekuensi, sedangkan "
        "banyaknya osilasi sebelum amplitudonya kecil ditentukan laju peluruhan.",
        "Gambar selubungnya, tentukan periodenya, lalu hitung berapa osilasi yang terjadi sebelum amplitudonya tinggal "
        "sepersepuluh.",
        "Contoh: pada akar −1 ± 2i, amplitudo tinggal sepersepuluh setelah sekitar 2,3 satuan waktu, yaitu kira-kira 0,73 "
        "periode. Latihan: hitung untuk akar −0,5 ± 2i.",
        "Pembahasan tidak membahas penggambaran dengan perangkat lunak; gambar tangan pada beberapa titik dipakai.",
        "Subbab ini menutup Bab 3 dan menyambung ke karakteristik orde tiga Bab 4.",
        "Menganggap amplitudo osilasi tetap karena hanya melihat satu puncak.",
        S2,
    ),
)
