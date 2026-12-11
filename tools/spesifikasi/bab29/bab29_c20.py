# -*- coding: utf-8 -*-
"""bab29_c20.py — Bab 20 Buku 29: Aplikasi Limit Barisan dalam Pertumbuhan dan Pendekatan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 penerapan limit barisan pada model pertumbuhan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penerapan barisan pada bunga majemuk dan populasi."
S3 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh penerapan barisan pada pertumbuhan populasi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, penerapan pada nilai akhir dan pendekatan berulang."

BAB = bab(
    "Aplikasi Limit Barisan dalam Pertumbuhan dan Pendekatan",
    "Bab ini memakai limit barisan untuk menetapkan nilai akhir proses berulang, seperti bunga majemuk, populasi "
    "terbatas, dan pendekatan berulang.",
    "Model yang dipakai adalah model diskret sederhana. Persamaan diferensial dan model kontinu menjadi isi Buku 35 "
    "sampai Buku 37.",
    s(
        "Bunga majemuk berulang dan batas e",
        "Pembaca mampu menghitung nilai akhir bunga majemuk untuk banyak periode dan menetapkan batas kontinunya.",
        ["Rumus A(1 + r/m)^{mt}", "Periode m bertambah", "Batas e^{rt}"],
        "Nilai akhir tabungan dengan modal A, bunga r, dan m periode per tahun adalah A(1 + r/m)^{mt}. Bila m "
        "diperbesar tanpa batas, nilainya menuju A e^{rt}.",
        "Tetapkan modal, bunga, dan banyak periode, hitung nilainya, lalu ambil limit untuk m menuju tak hingga.",
        "Contoh: modal 1000 dengan bunga 6% selama 1 tahun memberi 1060 pada m = 1; 1061,36 pada m = 4; dan 1061,84 "
        "pada batas kontinunya. Latihan: hitung untuk bunga 5% dan modal 2000.",
        "Pembahasan tidak membahas inflasi atau risiko; model hanya menyangkut perhitungan bunga.",
        "Subbab ini memakai barisan e pada Bab 4 dan menjadi contoh penerapan pertama limit barisan di luar matematika murni.",
        "Menganggap penambahan periode majemuk menaikkan nilai tanpa batas.",
        S2,
    ),
    s(
        "Pertumbuhan populasi dengan daya dukung",
        "Pembaca mampu membaca limit barisan populasi model diskret dan menafsirkan daya dukungnya.",
        ["Model rekursif populasi", "Titik tetap sebagai daya dukung", "Kestabilan sederhana"],
        "Model populasi diskret seperti p_{n+1} = p_n + k p_n(1 − p_n/M) memiliki titik tetap di 0 dan M. Populasi "
        "yang berawal di antara keduanya menuju M, yang disebut daya dukung lingkungan.",
        "Tulis modelnya, cari titik tetapnya, hitung beberapa langkah awal, lalu simpulkan arah populasinya.",
        "Contoh: p_{n+1} = p_n + 0,5 p_n(1 − p_n/100) dengan p_1 = 10 memberi 14,5; 20,7; 28,9; 39,1 sehingga menuju "
        "100. Latihan: hitung tiga langkah berikutnya.",
        "Pembahasan tidak membahas osilasi atau kekacauan pada konstanta besar; hanya kestabilan sederhana.",
        "Subbab ini memakai titik tetap Bab 9 dan menjadi bekal kestabilan iterasi di Buku 33 Bab 13.",
        "Menyimpulkan populasi tumbuh tanpa batas karena kenaikan awalnya besar.",
        S3,
    ),
    s(
        "Nilai sekarang dan deret pendekatan",
        "Pembaca mampu menaksir nilai sekarang pembayaran berulang lewat pendekatan jumlah parsial.",
        ["Diskonto tiap periode", "Jumlah parsial", "Batas jumlah"],
        "Nilai sekarang pembayaran tetap tiap periode adalah jumlah dari pembayaran yang didiskon. Taksirannya "
        "diperoleh dari jumlah parsial, sedangkan nilai lengkapnya dari limit jumlah parsial itu.",
        "Diskon setiap pembayaran, susun jumlah parsialnya, hitung beberapa suku, lalu taksir batasnya.",
        "Contoh: pembayaran 1000 tiap tahun dengan diskonto 10% memberi 909,09 + 826,45 + 751,31 = 2486,85 untuk tiga "
        "tahun. Latihan: hitung nilai sekarang untuk empat tahun.",
        "Pembahasan tidak memakai rumus anuitas jadi; rumus itu diturunkan dari jumlah parsial di Buku 30 Bab 2.",
        "Subbab ini memakai jumlah parsial Bab 16 dan menjadi contoh nyata bagi deret geometri di Buku 30.",
        "Menjumlahkan pembayaran nominal tanpa mendiskon tiap periode.",
        S1,
    ),
    s(
        "Pendekatan akar dengan iterasi",
        "Pembaca mampu memakai iterasi sederhana untuk menghampiri nilai akar dan menetapkan batas ketelitiannya.",
        ["Rumus iterasi", "Pemeriksaan selisih", "Penghentian iterasi"],
        "Pendekatan akar dilakukan dengan rumus berulang, misalnya rata-rata antara tebakan dan hasil bagi. Iterasi "
        "dihentikan ketika selisih dua tebakan berurutan lebih kecil dari toleransi.",
        "Pilih tebakan awal, jalankan rumus, hitung selisih antar tebakan, lalu hentikan saat toleransi tercapai.",
        "Contoh: untuk √2 dengan t_1 = 1 dan t_{n+1} = (t_n + 2/t_n)/2 diperoleh 1,5; 1,4167; 1,41422; 1,4142136. "
        "Latihan: hampiri √10 dengan cara yang sama.",
        "Pembahasan tidak menganalisis kecepatan konvergensi secara formal; analisis itu ada pada Buku 33 Bab 5.",
        "Subbab ini memakai iterasi Bab 9 dan menjadi bekal metode numerik di Buku 33.",
        "Menghentikan iterasi setelah dua langkah tanpa memeriksa toleransi yang ditetapkan.",
        S4,
    ),
    s(
        "Menafsirkan hasil limit dalam konteks",
        "Pembaca mampu menafsirkan nilai limit sebagai keadaan mantap dan menjelaskan batas keberlakuan modelnya.",
        ["Nilai mantap", "Batas keberlakuan", "Penafsiran angka"],
        "Limit barisan pada model pertumbuhan biasanya ditafsirkan sebagai keadaan mantap jangka panjang. Penafsiran "
        "ini hanya sah selama model dan konstantanya masih menggambarkan keadaan nyata.",
        "Hitung limit, tafsirkan sebagai keadaan akhir, lalu sebutkan asumsi yang mendasarinya.",
        "Contoh: pada model populasi dengan daya dukung 100, nilai 100 berarti populasi berhenti tumbuh. Latihan: "
        "tafsirkan limit 1061,84 pada contoh bunga majemuk.",
        "Pembahasan tidak membahas keabsahan statistik model; hanya penafsiran matematis yang dijelaskan.",
        "Subbab ini menutup Bab 20 dan menyambung ke barisan fungsi pada Bab 21.",
        "Menafsirkan hasil limit sebagai ramalan pasti tanpa menyebut asumsi modelnya.",
        S2,
    ),
)
