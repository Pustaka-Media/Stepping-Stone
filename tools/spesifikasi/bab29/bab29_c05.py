# -*- coding: utf-8 -*-
"""bab29_c05.py — Bab 5 Buku 29: Ketaksamaan dan Metode Sandwich untuk Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema apit untuk barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian squeeze theorem pada barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penggunaan teorema apit."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh apitan dengan nilai mutlak."

BAB = bab(
    "Ketaksamaan dan Metode Sandwich untuk Barisan",
    "Bab ini melatih penyusunan ketaksamaan yang mengapit barisan sulit di antara dua barisan yang limitnya sudah diketahui.",
    "Teorema apit dipakai untuk menetapkan nilai limit, bukan sekadar menaksir. Batas pengapit wajib sah untuk semua "
    "indeks besar, bukan hanya beberapa suku awal.",
    s(
        "Gagasan mengapit di antara dua barisan",
        "Pembaca mampu menjelaskan mengapa barisan yang terjepit oleh dua barisan menuju nilai sama harus menuju nilai itu juga.",
        ["Barisan bawah", "Barisan atas", "Titik temu kedua pengapit"],
        "Bila b_n ≤ a_n ≤ c_n untuk semua n besar dan kedua pengapit menuju L, maka a_n juga menuju L. Barisan yang "
        "diapit tidak punya pilihan lain selain mengikuti pengapitnya.",
        "Cari batas bawah dan batas atas, periksa keduanya menuju nilai sama, lalu simpulkan limit barisan di tengah.",
        "Contoh: −1/n ≤ (−1)^n/n ≤ 1/n dengan kedua pengapit menuju 0 sehingga (−1)^n/n → 0. Latihan: apit barisan "
        "sin(n)/n dengan cara yang sama.",
        "Pembahasan tidak menuntut pengapit terketat; yang penting sah dan limitnya sama.",
        "Subbab ini melanjutkan gagasan ketaksamaan Bab 3 dan menjadi alat utama Subbab B sampai E.",
        "Memakai pengapit yang hanya berlaku untuk beberapa suku awal lalu menyimpulkan untuk semua n.",
        S1,
    ),
    s(
        "Menyusun pengapit dari nilai mutlak",
        "Pembaca mampu mengubah barisan berayun menjadi barisan yang mudah diapit dengan bantuan nilai mutlak.",
        ["Ketaksamaan |sin n| ≤ 1", "Ketaksamaan |(−1)^n| = 1", "Pembagian dengan penyebut positif"],
        "Barisan yang berayun karena faktor (−1)^n atau trigonometri dapat diapit dengan mengganti faktor itu oleh "
        "batas nilainya. Penyebut positif menjaga arah ketaksamaan.",
        "Pisahkan faktor yang berayun, ganti dengan batas nilainya, susun pengapit, lalu hitung limit kedua pengapit.",
        "Contoh: |cos(n)/n²| ≤ 1/n² sehingga cos(n)/n² → 0. Latihan: tentukan limit (−1)^n · n/(n² + 3).",
        "Pembahasan tidak memakai deret untuk menyimpulkan limit; seluruhnya lewat ketaksamaan langsung.",
        "Subbab ini melanjutkan Subbab A dan menopang penanganan barisan berayun pada Bab 2 Subbab D serta Bab 11.",
        "Membalik arah ketaksamaan karena penyebut yang dipakai negatif untuk sebagian indeks.",
        S2,
    ),
    s(
        "Mengapit bentuk akar dan selisih akar",
        "Pembaca mampu menangani limit berbentuk √(n + a) − √n lewat rasionalisasi dan pengapitan.",
        ["Rasionalisasi selisih akar", "Ketaksamaan untuk akar", "Hasil limit nol"],
        "Selisih akar √(n + a) − √n dapat dirasionalkan menjadi a/(√(n + a) + √n) yang jelas menuju 0. Pengapitan "
        "dipakai bila rasionalisasi belum cukup sederhana.",
        "Kalikan dengan bentuk sekawan, sederhanakan penyebutnya, lalu apit dengan barisan yang limitnya diketahui.",
        "Contoh: √(n + 1) − √n = 1/(√(n + 1) + √n) < 1/(2√n) sehingga menuju 0. Latihan: tentukan limit "
        "√(n² + n) − n.",
        "Pembahasan tidak memakai ekspansi deret untuk aproksimasi akar; cara itu masuk Buku 32 Bab 5.",
        "Subbab ini melanjutkan Subbab B dan menjadi bekal bentuk tak tentu ∞ − ∞ pada Bab 14.",
        "Menghapus akar dengan menjumlahkan langsung sehingga hasilnya salah secara aljabar.",
        S3,
    ),
    s(
        "Mengapit jumlah dan bentuk pecahan bersusun",
        "Pembaca mampu mengapit barisan yang berbentuk jumlah banyak suku atau pecahan bersusun.",
        ["Batas jumlah suku", "Penggantian penyebut terbesar", "Pecahan bersusun"],
        "Jumlah yang banyak sukunya dapat diapit dengan mengganti setiap suku oleh suku terbesar atau terkecilnya. "
        "Pecahan bersusun dapat disederhanakan lebih dahulu agar bentuknya setara.",
        "Tentukan suku terbesar dalam jumlah, ganti semua suku dengan batas itu, hitung batas jumlah, lalu apit.",
        "Contoh: barisan a_n = (1 + 2 + ... + n)/n² = (n+1)/(2n) menuju 1/2. Latihan: tentukan limit "
        "(1² + 2² + ... + n²)/n³ dengan rumus jumlah yang sesuai.",
        "Pembahasan memakai rumus jumlah baku seperlunya; penurunannya tidak diulang di sini.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada perhitungan jumlah Riemann di Buku 12 serta Bab 20.",
        "Mengganti penyebut sebagian saja sehingga arah ketaksamaannya tidak lagi sah.",
        S4,
    ),
    s(
        "Batas kemampuan metode apit",
        "Pembaca mampu mengenali barisan yang tidak dapat diselesaikan dengan apitan dan memilih alat lain.",
        ["Pengapit menuju nilai berbeda", "Barisan tanpa pengapit rapat", "Pilihan alat lain"],
        "Metode apit gagal bila kedua pengapit menuju nilai berbeda atau bila batas bawah dan atasnya tidak dapat "
        "dibuat rapat. Pada kasus itu perlu aritmetika limit, uji rasio, atau kaitan dengan limit fungsi.",
        "Periksa nilai limit kedua pengapit, bila berbeda hentikan apitan, lalu pilih alat lain yang sesuai bentuk barisan.",
        "Contoh: barisan (−1)^n · (1 + 1/n) tidak dapat diapit rapat karena nilai tujuannya dua. Latihan: jelaskan "
        "mengapa n²/(n² + (−1)^n) lebih baik diselesaikan dengan aritmetika limit.",
        "Pembahasan tidak memaksa apitan pada semua barisan; pemilihan alat menjadi bagian penilaian.",
        "Subbab ini menutup Bab 5 dan menyambung ke aritmetika limit Bab 6 serta pemilihan alat pada Bab 17.",
        "Memakai pengapit yang limitnya berbeda lalu tetap menyimpulkan satu nilai limit.",
        S2,
    ),
)
