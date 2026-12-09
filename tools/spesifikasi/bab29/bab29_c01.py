# -*- coding: utf-8 -*-
"""bab29_c01.py — Bab 1 Buku 29: Pengantar Barisan dan Notasi Indeks."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan dan notasi suku ke-n."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 pengantar barisan tak hingga."
S3 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian notasi dan daftar suku."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, definisi barisan sebagai fungsi pada bilangan asli."

BAB = bab(
    "Pengantar Barisan dan Notasi Indeks",
    "Bab ini memperkenalkan barisan sebagai fungsi berdomain bilangan asli beserta notasi umumnya, "
    "sebelum limit barisan dibahas pada bab berikutnya.",
    "Hanya notasi dan penulisan; kekonvergenan diperkenalkan sebagai gagasan, bukan diuji di sini. "
    "Deret dan penjumlahannya dibahas pada Buku 30.",
    s(
        "Barisan sebagai fungsi berdomain bilangan asli",
        "Pembaca mampu menyatakan barisan sebagai fungsi a: N → R dan menjelaskan akibatnya pada bentuk grafiknya.",
        ["Definisi barisan", "Domain bilangan asli", "Grafik berupa titik terpisah"],
        "Barisan adalah fungsi yang memetakan setiap bilangan asli n ke sebuah bilangan real a_n. Karena domainnya "
        "terpisah-pisah, grafiknya berupa titik, bukan kurva bersambung.",
        "Tuliskan rumus suku ke-n, tentukan domain indeksnya, lalu gambarkan beberapa titik pertama pada bidang n-a_n.",
        "Contoh: a_n = 1/n memberi titik (1,1), (2,0,5), (3,0,33), dan seterusnya. Latihan: gambarkan lima titik "
        "pertama a_n = n/(n+1).",
        "Tidak membahas barisan bernilai kompleks; seluruh contoh bernilai real.",
        "Subbab ini menjadi dasar notasi bagi Subbab B dan seluruh Buku 29, serta menopang pembahasan deret pada Buku 30.",
        "Menggambar barisan sebagai kurva bersambung sehingga ciri titik terpisah hilang.",
        S1,
    ),
    s(
        "Suku umum, indeks awal, dan penulisan a_n",
        "Pembaca mampu menuliskan suku umum suatu barisan dan memilih indeks awal yang sesuai tanpa mengubah isinya.",
        ["Notasi a_n", "Indeks awal n = 0 atau n = 1", "Penulisan himpunan suku"],
        "Suku umum ditulis a_n, sedangkan barisan seluruhnya ditulis {a_n} atau (a_n). Indeks awal boleh n = 1, "
        "n = 0, atau bilangan lain asalkan rumus suku umumnya menyesuaikan.",
        "Tetapkan aturan pembentukan suku, pilih indeks awal, lalu tuliskan rumusnya dan periksa dua suku pertama.",
        "Contoh: barisan 1/2, 2/3, 3/4, ... dapat ditulis a_n = n/(n+1) dengan n mulai 1, atau b_k = (k+1)/(k+2) "
        "dengan k mulai 0. Latihan: tulis 2, 4, 8, 16, ... dengan dua indeks awal berbeda.",
        "Pergeseran indeks hanya mengubah penamaan, tidak mengubah himpunan nilai; hal ini dipakai lagi pada Buku 31.",
        "Subbab ini melanjutkan notasi Subbab A dan menjadi bekal pergeseran indeks pada deret pangkat di Buku 31.",
        "Mengganti indeks awal tanpa menyesuaikan rumus sehingga suku pertamanya bergeser.",
        S2,
    ),
    s(
        "Menebak rumus dari pola suku",
        "Pembaca mampu menebak suku umum dari beberapa suku awal dan menguji tebakan itu pada suku berikutnya.",
        ["Pola beda tetap", "Pola rasio tetap", "Pola pecahan bersusun"],
        "Menebak suku umum berarti mencari bentuk tertutup yang menghasilkan suku-suku awal yang diberikan. "
        "Tebakan wajib diuji, sebab satu pola awal dapat dilanjutkan dengan banyak rumus berbeda.",
        "Hitung beda atau rasio antar suku, kenali pembilang dan penyebutnya, susun rumus, lalu uji pada suku ke-5.",
        "Contoh: 3, 7, 11, 15, ... memiliki beda 4 sehingga a_n = 4n − 1. Contoh lain: 1/2, 2/5, 3/10, 4/17, ... "
        "memberi a_n = n/(n² + 1). Latihan: tebak suku umum 1, 4, 9, 16, ... dan 2, 6, 12, 20, ...",
        "Pembahasan tidak menjamin keunikan rumus; yang dituntut hanya tebakan yang lolos uji suku berikutnya.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan bahan latihan pada Bab 19 serta pola rekursif pada Bab 9.",
        "Menyimpulkan suku umum dari dua suku saja lalu mengabaikan uji pada suku keempat.",
        S3,
    ),
    s(
        "Barisan hingga dan barisan tak hingga",
        "Pembaca mampu membedakan barisan hingga dan tak hingga serta menyebutkan akibatnya pada penulisan.",
        ["Banyak suku berhingga", "Banyak suku tak berhingga", "Penulisan elipsis"],
        "Barisan hingga hanya memiliki suku 1 sampai N, sedangkan barisan tak hingga memiliki suku untuk setiap "
        "bilangan asli. Elipsis pada penulisan hanya boleh dipakai bila rumus suku umumnya sudah jelas.",
        "Hitung atau sebutkan batas indeksnya, tentukan apakah ada suku terakhir, lalu pilih penulisan yang tepat.",
        "Contoh: 2, 4, 6, 8, 10 adalah barisan hingga dengan lima suku, sedangkan 2, 4, 6, 8, ... adalah barisan tak "
        "hingga. Latihan: tentukan banyak suku barisan a_n = 3n − 1 untuk 1 ≤ n ≤ 40.",
        "Pembahasan tidak masuk ke kardinalitas himpunan indeks; cukup dibedakan secara operasional.",
        "Subbab ini melanjutkan Subbab A dan menjadi prasyarat gagasan limit pada Bab 2 serta jumlah parsial pada Buku 30.",
        "Menulis elipsis pada barisan yang rumusnya belum jelas sehingga pembaca menebak pola berbeda.",
        S4,
    ),
    s(
        "Membaca barisan dari tabel dan rumus",
        "Pembaca mampu berpindah antara rumus suku umum dan tabel nilai tanpa kehilangan ketelitian.",
        ["Tabel n dan a_n", "Substitusi langsung", "Pemeriksaan konsistensi"],
        "Tabel nilai dan rumus suku umum adalah dua wujud data yang sama. Konsistensi keduanya diperiksa dengan "
        "substitusi beberapa nilai n yang berbeda.",
        "Susun kolom n dan a_n, hitung tiap entri dari rumus, lalu periksa apakah selisih antar entri masuk akal.",
        "Contoh: a_n = (2n + 1)/(n + 3) memberi a_1 = 0,75; a_2 = 1; a_3 = 7/6 ≈ 1,167. Latihan: lengkapi tabel "
        "untuk n = 4 dan n = 5 lalu bandingkan dengan rumus.",
        "Pembahasan tidak memakai perangkat lunak; tabel dihitung manual dengan pecahan atau desimal tiga angka.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan pembacaan grafik pada Bab 22 serta aproksimasi numerik pada Bab 18.",
        "Membulatkan terlalu awal sehingga selisih kecil antar suku tampak seperti pola yang keliru.",
        S1,
    ),
)
