# -*- coding: utf-8 -*-
"""bab29_c06.py — Bab 6 Buku 29: Teorema Aritmetika Limit Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sifat limit barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian limit properties."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 operasi aljabar pada limit barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, aturan jumlah, kali, dan bagi limit."

BAB = bab(
    "Teorema Aritmetika Limit Barisan",
    "Bab ini merumuskan aturan penjumlahan, perkalian, pembagian, dan pemangkatan limit barisan beserta syarat berlakunya.",
    "Aturan hanya berlaku bila limit masing-masing barisan sudah ada dan penyebut tidak menuju nol. Bentuk yang gagal "
    "memenuhi syarat itu dibahas pada Bab 14.",
    s(
        "Limit jumlah dan selisih",
        "Pembaca mampu menghitung limit jumlah atau selisih dua barisan konvergen tanpa menguraikan definisi epsilon.",
        ["Aturan limit jumlah", "Aturan limit selisih", "Syarat kedua limit ada"],
        "Bila a_n → A dan b_n → B maka a_n + b_n → A + B dan a_n − b_n → A − B. Aturan ini berlaku untuk jumlah "
        "berhingga banyak barisan, bukan jumlah tak berhingga.",
        "Tentukan limit tiap barisan, pastikan keduanya ada, lalu jumlahkan atau kurangkan hasilnya.",
        "Contoh: (1/n + 3) → 0 + 3 = 3 dan (2 − 1/n²) → 2. Latihan: hitung limit (5/n + 7/n²).",
        "Pembahasan tidak memperluas aturan ke deret; penjumlahan tak berhingga menjadi milik Buku 30.",
        "Subbab ini melanjutkan uji dasar Bab 2 dan menjadi dasar perhitungan limit bentuk rasional pada Subbab C.",
        "Menjumlahkan limit padahal salah satu barisannya divergen sehingga aturan tidak berlaku.",
        S1,
    ),
    s(
        "Limit hasil kali, kelipatan, dan pangkat",
        "Pembaca mampu memakai aturan hasil kali dan pemangkatan untuk barisan berbentuk suku banyak dan rasional.",
        ["Aturan hasil kali", "Kelipatan konstanta", "Pangkat bilangan asli"],
        "Bila a_n → A dan b_n → B maka a_n b_n → AB, c a_n → cA, dan (a_n)^k → A^k untuk bilangan asli k. Aturan "
        "pangkat ini yang membuat polinomial dapat dihitung limitnya suku demi suku.",
        "Pecah bentuk menjadi hasil kali atau pangkat barisan sederhana, hitung limit masing-masing, lalu gabungkan.",
        "Contoh: (3 + 1/n)(2 − 1/n) → 3 · 2 = 6 dan (1 + 2/n)³ → 1. Latihan: hitung limit (n/(n+1))⁴ · (2 + 1/n).",
        "Pangkat yang dibahas hanya bilangan asli; pangkat real memerlukan kaitan dengan fungsi kontinu pada Bab 10.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada perhitungan limit bentuk rasional serta barisan e pada Bab 4.",
        "Menggunakan aturan pangkat pada pangkat yang bergantung pada n sehingga bentuknya menjadi tak tentu.",
        S2,
    ),
    s(
        "Limit hasil bagi dan syarat penyebut",
        "Pembaca mampu memeriksa syarat pembagian sebelum menghitung limit hasil bagi.",
        ["Aturan hasil bagi", "Syarat B ≠ 0", "Penanganan penyebut menuju nol"],
        "Bila a_n → A dan b_n → B dengan B ≠ 0 maka a_n/b_n → A/B. Bila B = 0, aturan ini tidak boleh dipakai dan "
        "bentuknya harus diperiksa ulang, misalnya lewat penyederhanaan.",
        "Hitung limit pembilang dan penyebut, periksa penyebutnya, bila nol sederhanakan dulu, lalu hitung ulang.",
        "Contoh: (2n + 1)/(n + 4) → 2/1 = 2 karena penyebut menuju 1. Latihan: hitung limit (n² − 1)/(n² + n) dengan "
        "menyederhanakan lebih dahulu.",
        "Bila penyebut menuju nol sedangkan pembilang tidak, barisannya divergen; kasus itu dibahas pada Bab 14.",
        "Subbab ini melanjutkan Subbab B dan menjadi alat utama perhitungan limit rasional di Bab 7 serta Bab 8.",
        "Membagi limit padahal penyebut menuju nol sehingga hasilnya tampak berhingga padahal tidak.",
        S3,
    ),
    s(
        "Aritmetika limit pada bentuk rasional",
        "Pembaca mampu menghitung limit barisan rasional dengan membagi pangkat tertinggi dan menafsirkan tiga kasusnya.",
        ["Pangkat pembilang lebih kecil", "Pangkat sama", "Pangkat pembilang lebih besar"],
        "Pada barisan rasional, bila pangkat penyebut lebih besar limitnya 0, bila sama limitnya rasio koefisien "
        "terdepan, dan bila pangkat pembilang lebih besar barisannya divergen menuju tak hingga.",
        "Bagi pembilang dan penyebut dengan pangkat tertinggi, hitung limit setiap suku, lalu simpulkan menurut kasusnya.",
        "Contoh: (4n³ + n)/(2n³ − 5) → 2; (n + 1)/(n² + 3) → 0; (n² + 1)/(n + 1) → ∞. Latihan: tentukan limit "
        "(7n² − 3n)/(2n² + n + 1).",
        "Pembahasan tidak memakai aturan L'Hôpital; cara itu baru dibuka pada Bab 10 setelah kaitan limit fungsi.",
        "Subbab ini merangkum Subbab A sampai C dan dipakai pada perbandingan laju pertumbuhan di Bab 8.",
        "Menyimpulkan limit nol hanya karena penyebutnya panjang tanpa memeriksa pangkat sebenarnya.",
        S1,
    ),
    s(
        "Aritmetika limit yang sah dan yang tidak",
        "Pembaca mampu menilai apakah suatu perhitungan limit sah menurut syarat teorema.",
        ["Pemeriksaan prasyarat", "Kasus ∞ − ∞", "Kasus 0 · ∞"],
        "Setiap pemakaian aturan aritmetika menuntut limit bagian-bagiannya sudah ada dan berhingga. Bila muncul "
        "bentuk ∞ − ∞ atau 0 · ∞, aturan tidak berlaku dan barisan harus ditulis ulang lebih dahulu.",
        "Periksa limit setiap bagian, tandai bentuk yang tidak sah, tulis ulang bentuknya, lalu hitung kembali.",
        "Contoh: (n + 1) − n → 1, bukan ∞ − ∞ = 0. Latihan: jelaskan mengapa (√n)(1/√n − 1/n) harus disederhanakan "
        "lebih dahulu.",
        "Pembahasan hanya menyiapkan pengenalan; daftar lengkap bentuk tak tentu dan penyelesaiannya ada pada Bab 14.",
        "Subbab ini menutup Bab 6 dan menyambung ke bentuk tak tentu Bab 14 serta latihan bukti Bab 15.",
        "Menuliskan ∞ − ∞ = 0 lalu melanjutkan perhitungan dengan aturan aritmetika biasa.",
        S4,
    ),
)
