# -*- coding: utf-8 -*-
"""bab18_c09.py — Bab 9 Buku 18: Pengali Lagrange: Dua atau Lebih Kendala."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 dua kendala."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala ganda."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 Lagrange dua kendala."

BAB = bab(
    "Pengali Lagrange: Dua atau Lebih Kendala",
    "Bab ini memperluas metode pengali ke sistem dengan beberapa persamaan kendala sekaligus. Sistem majemuk juga "
    "menghasilkan kandidat dengan prasyarat gradien kendala independen.",
    "Tanpa pembahasan aljabar linear kebebasan linear secara formal; independensi gradien kendala hanya diperiksa dengan "
    "membandingkan vektornya.",
    s(
        "Bentuk persamaan dengan dua pengali",
        "Pembaca mampu menyusun persamaan gradien bersamaan untuk dua kendala, lalu menyebutkan banyaknya persamaan "
        "sistemnya.",
        [
            "Bentuk ∇f = λ ∇g + μ ∇h",
            "Lima persamaan dengan lima bilangan tak diketahui pada tiga peubah",
            "Contoh f(x, y, z) = x y z dengan x + y = 2 dan z = 1",
        ],
        "Untuk dua kendala, persamaan gradiennya memuat dua pengali, yaitu ∇f = λ ∇g + μ ∇h. Sistemnya berisi persamaan "
        "komponen ditambah kedua persamaan kendala, sehingga banyaknya persamaan sama dengan banyaknya bilangan tak "
        "diketahui.",
        "Pertama susun ketiga gradiennya, lalu tuliskan persamaan komponen dan kedua kendalanya, kemudian selesaikan "
        "sistemnya, misalnya x y z dengan x + y = 2 dan z = 1.",
        "Contoh: f(x, y, z) = x y z dengan kendala x + y = 2 dan z = 1 memberi persamaan y = λ, x = λ, dan x y = μ, "
        "sehingga kandidatnya (1, 1, 1). Latihan: susun sistem untuk f = x + y z dengan x + y = 2 dan z = 1.",
        "Pembahasan tidak membahas tiga kendala sekaligus secara rinci; polanya hanya disebut sebagai perluasan.",
        "Subbab ini memakai satu kendala Bab 8 dan gradien ruang Buku 17 Bab 9.",
        "Memakai satu pengali untuk dua kendala, sehingga sistemnya kehilangan satu persamaan.",
        S1,
    ),
    s(
        "Menyelesaikan sistem dua kendala",
        "Pembaca mampu menyelesaikan sistem dua kendala, lalu memeriksa kedua kendalanya terpenuhi.",
        [
            "Eliminasi dua pengali",
            "Pemeriksaan pada kedua persamaan kendala",
            "Contoh f(x, y, z) = x² + y² + z² dengan dua kendala",
        ],
        "Sistem dua kendala diselesaikan dengan mengeliminasi kedua pengalinya lebih dahulu. Hasilnya diperiksa pada kedua "
        "persamaan kendala sekaligus.",
        "Pertama eliminasi pengali pertama, lalu pengali kedua, kemudian selesaikan sisa peubahnya, misalnya "
        "x² + y² + z² dengan x + y = 1 dan y + z = 1.",
        "Contoh: f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1 memiliki kandidat (1/3, 2/3, 1/3) dengan nilai "
        "2/3. Latihan: periksa kandidat itu pada kedua kendalanya.",
        "Pembahasan tidak membahas sistem yang memiliki banyak kandidat; seluruh contoh memiliki satu kandidat simetris.",
        "Subbab ini memakai Subbab A dan eliminasi Buku 01 Bab 6.",
        "Memeriksa hanya satu kendala, sehingga kandidat yang melanggar kendala lain tetap dilaporkan.",
        S2,
    ),
    s(
        "Pemeriksaan independensi gradien kendala",
        "Pembaca mampu memeriksa independensi gradien kendala, lalu menjelaskan akibatnya bila syarat itu gagal.",
        [
            "Perbandingan dua vektor gradien kendala",
            "Kegagalan syarat pada kendala yang sejajar",
            "Contoh x + y = 1 dan 2x + 2y = 2",
        ],
        "Metode dua kendala mensyaratkan gradien kedua kendala tidak sejajar. Bila gradiennya sejajar, kendalanya saling "
        "bergantung dan sistemnya tidak memberi informasi baru.",
        "Pertama hitung kedua gradien kendalanya, lalu periksa apakah sejajar, kemudian simpulkan, misalnya x + y = 1 dan "
        "2x + 2y = 2 memiliki gradien sejajar.",
        "Contoh: kendala x + y = 1 dan 2x + 2y = 2 memiliki gradien sejajar sehingga syarat independensinya gagal. Latihan: "
        "periksa independensi kendala x + y = 1 dan x − y = 0.",
        "Pembahasan tidak membahas independensi untuk tiga kendala; pemeriksaan dibatasi pada dua kendala.",
        "Subbab ini memakai Subbab A dan vektor sejajar Buku 17 Bab 1.",
        "Menerapkan metode dua kendala pada kendala yang sebenarnya sama, sehingga sistemnya tidak dapat diselesaikan.",
        S3,
    ),
    s(
        "Menafsirkan dua pengali pada satu masalah",
        "Pembaca mampu menafsirkan dua pengali sekaligus, lalu membandingkan kepekaan nilai optimum pada kedua kendala.",
        [
            "Tafsir tiap pengali terhadap kendalanya",
            "Perbandingan kepekaan dua kendala",
            "Contoh dua pengali 3 dan 5",
        ],
        "Setiap pengali menyatakan kepekaan nilai optimum terhadap kendala yang bersangkutan. Perbandingan keduanya "
        "menunjukkan kendala mana yang lebih membatasi.",
        "Pertama baca nilai tiap pengali, lalu bandingkan besarnya, kemudian simpulkan kendala yang lebih membatasi, "
        "misalnya pengali 5 lebih membatasi daripada 3.",
        "Contoh: bila pengali kendala pertama 3 dan kendala kedua 5, maka kendala kedua lebih membatasi nilai optimum. "
        "Latihan: tafsirkan pengali 2 dan 8 pada sebuah masalah dua kendala.",
        "Pembahasan tidak membahas tafsir ekonomi dua kendala secara rinci; tafsir dibatasi pada kepekaan nilai optimum.",
        "Subbab ini memakai Subbab A dan tafsir pengali Bab 8.",
        "Menjumlahkan kedua pengali sebagai satu angka, sehingga tafsirnya hilang.",
        S1,
    ),
    s(
        "Kasus batas: kendala yang tidak berpotongan",
        "Pembaca mampu menentukan bahwa dua kendala tidak berpotongan, lalu menjelaskan akibatnya bagi metode Lagrange.",
        [
            "Dua kendala tanpa titik bersama",
            "Ketiadaan kandidat yang sah",
            "Contoh x + y = 1 dan x + y = 3",
        ],
        "Dua kendala yang tidak berpotongan tidak memiliki titik bersama, sehingga metode Lagrange tidak menghasilkan "
        "kandidat. Keadaan itu dikenali dari persamaan kendalanya sebelum sistem diselesaikan.",
        "Pertama bandingkan kedua kendalanya, lalu periksa apakah ada titik bersama, kemudian simpulkan, misalnya x + y = 1 "
        "dan x + y = 3 sejajar tanpa titik bersama.",
        "Contoh: kendala x + y = 1 dan x + y = 3 tidak berpotongan, sehingga masalahnya tidak memiliki kandidat. Latihan: "
        "periksa kendala x + y = 2 dan 2x + 2y = 6.",
        "Pembahasan tidak membahas kendala yang bersentuhan di satu titik; bentuk itu tetap diperiksa sebagai kandidat "
        "tunggal.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian dua kendala.",
        "Menyelesaikan sistem yang tidak memiliki penyelesaian lalu melaporkan kandidat palsu.",
        S2,
    ),
)
