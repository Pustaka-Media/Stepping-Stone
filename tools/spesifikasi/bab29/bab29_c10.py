# -*- coding: utf-8 -*-
"""bab29_c10.py — Bab 10 Buku 29: Kaitan Limit Barisan dengan Limit Fungsi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema kaitan limit fungsi dan barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, Teorema 1 limit fungsi memberi limit barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penggunaan L'Hôpital pada barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh perhitungan limit lewat fungsi bersambung."

BAB = bab(
    "Kaitan Limit Barisan dengan Limit Fungsi",
    "Bab ini menghubungkan limit barisan dengan limit fungsi bersambung sehingga aturan dari kalkulus diferensial dapat dipakai.",
    "Kaitan hanya berlaku satu arah: bila limit fungsi ada maka limit barisan mengikutinya, tetapi limit barisan dapat "
    "ada tanpa limit fungsinya. Syarat kesamaan ini ditegaskan pada Subbab E.",
    s(
        "Teorema jembatan barisan dan fungsi",
        "Pembaca mampu memakai limit fungsi untuk menyimpulkan limit barisan yang bersesuaian.",
        ["Fungsi f dengan f(n) = a_n", "Limit di tak hingga", "Arah kesimpulan"],
        "Bila f terdefinisi untuk x ≥ 1 dan f(n) = a_n, maka limit f(x) untuk x menuju tak hingga sama dengan limit "
        "barisannya. Dengan demikian aturan limit fungsi dapat dipinjam.",
        "Cari fungsi yang cocok, hitung limit fungsinya, lalu pindahkan hasilnya ke barisan.",
        "Contoh: untuk a_n = (3n² − 1)/(5n² + 10), fungsi f(x) = (3x² − 1)/(5x² + 10) memberi limit 3/5. Latihan: "
        "tentukan limit (1 + 4/n)^n lewat fungsi (1 + 4/x)^x.",
        "Pembahasan tidak membuktikan teoremanya; teorema dipakai sebagai jembatan kerja.",
        "Subbab ini melanjutkan uji dasar Bab 2 dan membuka pemakaian alat diferensial pada Subbab B sampai D.",
        "Memakai fungsi yang tidak memenuhi f(n) = a_n sehingga hasilnya tidak berlaku bagi barisan.",
        S2,
    ),
    s(
        "Aturan L'Hôpital untuk barisan",
        "Pembaca mampu memakai aturan L'Hôpital pada barisan bentuk 0/0 dan ∞/∞ setelah diubah menjadi limit fungsi.",
        ["Syarat bentuk tak tentu", "Turunan pembilang dan penyebut", "Pengulangan bila perlu"],
        "Aturan L'Hôpital menyatakan limit nisbah dua fungsi sama dengan limit nisbah turunannya bila bentuknya 0/0 "
        "atau ∞/∞. Aturan ini hanya dipakai pada limit fungsi, bukan langsung pada barisan.",
        "Ubah barisan menjadi fungsi, pastikan bentuknya tak tentu, turunkan pembilang dan penyebut, lalu hitung limitnya.",
        "Contoh: limit (ln n)/n adalah 0 karena turunan 1/x dibagi 1 menuju 0. Latihan: tentukan limit n²/e^n lewat "
        "dua kali L'Hôpital.",
        "Pembahasan tidak memakai L'Hôpital pada barisan faktorial; bentuk itu lebih tepat lewat uji rasio.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada Subbab C serta uji integral di Buku 30 Bab 6.",
        "Menerapkan L'Hôpital pada bentuk yang bukan 0/0 atau ∞/∞ sehingga hasilnya tidak sah.",
        S3,
    ),
    s(
        "Logaritma sebagai alat bantu",
        "Pembaca mampu menangani barisan berbentuk pangkat berpangkat dengan mengambil logaritmanya lebih dahulu.",
        ["Ambil ln a_n", "Limit logaritma", "Kembali lewat eksponensial"],
        "Untuk barisan berbentuk a_n = b_n^{c_n}, ambil logaritmanya sehingga menjadi c_n ln b_n. Setelah limit "
        "logaritmanya diperoleh, nilai limit aslinya adalah eksponensial dari hasil itu.",
        "Ambil logaritma, sederhanakan, hitung limitnya, lalu kembalikan dengan e^{hasil}.",
        "Contoh: a_n = (1 + 1/n)^n memberi ln a_n = n ln(1 + 1/n) → 1 sehingga a_n → e. Latihan: tentukan limit "
        "(1 + 2/n)^{3n} dengan cara yang sama.",
        "Pembahasan memakai kesinambungan fungsi eksponen tanpa membuktikannya; sifat itu diterima sebagai baku.",
        "Subbab ini melanjutkan Subbab B dan menyambung ke bentuk 1^∞ pada Bab 14 serta uji akar di Buku 30 Bab 11.",
        "Mengembalikan hasil logaritma tanpa eksponensial sehingga nilainya salah skala.",
        S1,
    ),
    s(
        "Barisan yang limitnya ada meski limit fungsinya tidak",
        "Pembaca mampu menunjukkan bahwa arah sebaliknya tidak berlaku dan memberi contoh pembandingnya.",
        ["Fungsi berayun", "Barisan pada titik teratur", "Kesimpulan satu arah"],
        "Barisan sin(nπ) bernilai 0 untuk semua n sehingga konvergen ke 0, sedangkan fungsi sin(πx) tidak memiliki "
        "limit untuk x menuju tak hingga. Jadi limit fungsi yang tidak ada tidak menghalangi limit barisan.",
        "Tentukan nilai barisan pada indeks bilangan asli, periksa perilaku fungsinya, lalu bandingkan kedua hasilnya.",
        "Contoh: a_n = cos(2πn) = 1 untuk semua n, sedangkan cos(2πx) berayun. Latihan: berikan contoh serupa dengan "
        "fungsi sinus dan jelaskan bedanya.",
        "Pembahasan tidak memakai contoh yang melibatkan fungsi tak kontinu; cukup fungsi trigonometri baku.",
        "Subbab ini menyeimbangkan Subbab A dan menjadi peringatan pada Bab 17 tentang kesalahan menyimpulkan terlalu cepat.",
        "Menyimpulkan barisan divergen hanya karena fungsi bersambungnya tidak punya limit.",
        S4,
    ),
    s(
        "Menyusun jembatan yang sah",
        "Pembaca mampu memilih fungsi yang tepat dan memeriksa syaratnya sebelum memindahkan hasil limit.",
        ["Pemilihan fungsi", "Pemeriksaan domain", "Kesamaan nilai pada bilangan asli"],
        "Jembatan hanya sah bila fungsi terdefinisi pada seluruh x yang dibutuhkan dan nilainya pada bilangan asli "
        "sama dengan suku barisan. Fungsi yang hanya cocok pada beberapa titik tidak memenuhi syarat.",
        "Tentukan fungsi, periksa domainnya untuk x ≥ 1, periksa kesamaan f(n) = a_n, lalu hitung limit fungsinya.",
        "Contoh: untuk a_n = n^{1/n} dipakai f(x) = x^{1/x} yang terdefinisi untuk x ≥ 1. Latihan: pilih fungsi untuk "
        "b_n = (1 + 3/n)^n dan periksa syaratnya.",
        "Pembahasan tidak masuk ke kasus fungsi yang terdefinisi hanya pada bilangan bulat; kasus itu dihindari.",
        "Subbab ini merangkum Bab 10 dan menyiapkan pemilihan alat pada Bab 14 serta bukti pada Bab 15.",
        "Memilih fungsi yang pada bilangan asli tidak sama dengan suku barisan sehingga hasilnya tidak dapat dipindahkan.",
        S2,
    ),
)
