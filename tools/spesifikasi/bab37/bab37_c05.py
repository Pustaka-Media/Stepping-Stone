# -*- coding: utf-8 -*-
"""bab37_c05.py — Bab 5 Buku 37: Bidang Arah dan Trajektori Sistem Dua Peubah."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Phase Plane*, bidang fase dan pembacaan lintasan."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan bidang fase."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kualitatif sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Phase Portraits*, sketsa medan arah dan trajektori."

BAB = bab(
    "Bidang Arah dan Trajektori Sistem Dua Peubah",
    "Bab ini menggambar medan arah sistem dua peubah dan membaca lintasan solusi pada bidang fase tanpa menyelesaikan "
    "persamaannya.",
    "Pembahasan dibatasi pada sketsa tangan dan pembacaan kualitatif. Penggambaran dengan perangkat lunak dan analisis numerik "
    "tidak dibahas.",
    s(
        "Bidang fase dan medan arah",
        "Pembaca mampu menjelaskan arti bidang fase dan medan arahnya.",
        ["Sumbu peubah keadaan", "Vektor laju", "Kemiringan lintasan"],
        "Bidang fase adalah bidang dengan sumbu berupa peubah keadaan. Pada setiap titik bidang itu, sistem memberi vektor laju "
        "yang menunjukkan arah gerak solusi.",
        "Tetapkan sumbunya, hitung vektor laju di beberapa titik, lalu gambar panah-panahnya.",
        "Contoh: sistem x' = −y dan y' = x memberi vektor laju yang berputar berlawanan arah jarum jam di sekitar titik asal. "
        "Latihan: hitung vektor laju di titik (1, 0) dan (0, 1).",
        "Pembahasan tidak membahas perangkat lunak penggambar medan; sketsa tangan dipakai.",
        "Subbab ini melanjutkan notasi vektor Bab 1 dan menjadi dasar pembacaan.",
        "Menukar sumbu peubah sehingga arah putarannya terbalik dari seharusnya.",
        S4,
    ),
    s(
        "Menggambar medan arah secara sistematis",
        "Pembaca mampu menggambar medan arah secara sistematis pada beberapa titik.",
        ["Kisi titik", "Kemiringan dy/dx", "Arah panah"],
        "Medan arah digambar dengan memilih kisi titik, menghitung kemiringan lintasan di tiap titik, lalu menggambar panah "
        "sesuai kemiringan itu. Kemiringan lintasan adalah y' dibagi x'.",
        "Pilih kisi titik, hitung kemiringannya, gambar panahnya, lalu periksa kesimetriannya.",
        "Contoh: pada sistem x' = y dan y' = −x kemiringan di (1, 0) adalah nol karena x' = 0. Latihan: hitung kemiringan di "
        "(0, 1).",
        "Pembahasan tidak membahas kisi tak seragam; kisi seragam dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan menggambar.",
        "Menghitung kemiringan sebagai x' dibagi y' sehingga arah panahnya terbalik.",
        S1,
    ),
    s(
        "Trajektori dan sifatnya",
        "Pembaca mampu menggambar trajektori dan menjelaskan sifat-sifatnya.",
        ["Kurva solusi", "Tidak berpotongan", "Arah waktu"],
        "Trajektori adalah kurva yang dilalui satu solusi pada bidang fase. Trajektori tidak saling berpotongan, kecuali di titik "
        "keseimbangan, dan arahnya mengikuti waktu yang makin besar.",
        "Mulai dari satu titik awal, ikuti arah panah medan, lalu gambar kurvanya dan tandai arah waktunya.",
        "Contoh: sistem x' = −y dan y' = x memberi trajektori berupa lingkaran berarah berlawanan jarum jam. Latihan: gambar "
        "trajektori dari titik (2, 0).",
        "Pembahasan tidak membahas trajektori untuk sistem tiga peubah; bidang dua peubah dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti pembacaan.",
        "Menggambar trajektori yang berpotongan sehingga sistemnya tampak tidak tunggal.",
        S3,
    ),
    s(
        "Membaca perilaku jangka panjang dari medan",
        "Pembaca mampu membaca perilaku jangka panjang dari medan arahnya.",
        ["Menuju titik", "Menjauhi titik", "Melingkar"],
        "Perilaku jangka panjang dibaca dari arah panah: trajektori dapat menuju suatu titik, menjauhi titik, atau melingkari "
        "titik tanpa mendekat.",
        "Ikuti panah dari beberapa titik awal, catat tujuannya, lalu simpulkan perilaku jangka panjangnya.",
        "Contoh: medan yang panahnya menuju titik asal menandakan kestabilan menarik. Latihan: simpulkan perilaku medan sistem "
        "x' = x dan y' = y.",
        "Pembahasan tidak membahas pembuktian kestabilan; pembacaan visual yang dilatih.",
        "Subbab ini melanjutkan Subbab C dan menyiapkan klasifikasi Bab 6.",
        "Menyimpulkan perilaku dari satu trajektori saja tanpa memeriksa beberapa titik awal.",
        S2,
    ),
    s(
        "Keterbatasan pembacaan visual",
        "Pembaca mampu menyebutkan keterbatasan pembacaan visual medan arah.",
        ["Ketelitian sketsa", "Daerah yang belum digambar", "Perlu dukungan hitungan"],
        "Sketsa tangan hanya memberi gambaran kasar sehingga kesimpulan yang halus perlu didukung hitungan. Daerah yang tidak "
        "digambar juga tidak boleh disimpulkan.",
        "Tandai daerah yang sudah digambar, catat kesimpulan kasarnya, lalu dukung dengan hitungan bila kesimpulannya halus.",
        "Dua trajektori yang tampak berdekatan dapat berperilaku berbeda sehingga perlu hitungan tambahan. Latihan: sebutkan "
        "dua hal yang tidak dapat disimpulkan dari sketsa kasar.",
        "Pembahasan tidak membahas galat penggambaran secara kuantitatif; batas kualitatif ditandai.",
        "Subbab ini menutup Bab 5 dan menyambung ke titik keseimbangan Bab 6.",
        "Menyimpulkan keseluruhan bidang dari sketsa di sekitar titik asal saja.",
        S1,
    ),
)
