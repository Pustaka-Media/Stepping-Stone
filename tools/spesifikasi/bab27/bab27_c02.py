# -*- coding: utf-8 -*-
"""bab27_c02.py — Bab 2 Buku 27: Hubungan Batas dan Orientasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 orientasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 orientasi batas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Orienting Boundary and Surface*."

BAB = bab(
    "Hubungan Batas Permukaan dan Orientasi",
    "Bab ini menetapkan kaitan arah lintasan batas dengan normal permukaan melalui aturan tangan kanan.",
    "Tanpa orientasi permukaan tertutup; aturan untuk permukaan tertutup ada pada Buku 28 Bab 2.",
    s(
        "Aturan tangan kanan",
        "Pembaca mampu menerapkan aturan, lalu menentukan arah batas dari normal permukaan.",
        ["Ibu jari sebagai normal", "Putaran jari sebagai arah batas", "Contoh cakram mendatar"],
        "Aturan tangan kanan menetapkan arah batas: bila ibu jari menunjuk arah normal, lipatan jari menunjukkan arah lintasannya. "
        "Aturan itu menjaga agar orientasi kedua sisi teorema konsisten.",
        "Pertama tentukan normalnya, lalu terapkan aturan tangan kanan, kemudian tetapkan arah batasnya, misalnya cakram mendatar.",
        "Contoh: normal ke atas pada cakram mendatar memberi batas berlawanan jarum jam bila dilihat dari atas. Latihan: tentukan "
        "arah batas untuk normal ke bawah.",
        "Pembahasan tidak membahas aturan tangan kiri sebagai pembanding; hanya aturan tangan kanan yang dipakai.",
        "Subbab ini memakai Subbab A Bab 1 dan orientasi Buku 26 Bab 8.",
        "Memakai aturan tangan kiri sehingga arah batasnya terbalik.",
        S1,
    ),
    s(
        "Normal permukaan sebagai penentu tanda",
        "Pembaca mampu menjelaskan peran normal, lalu menyesuaikan tanda hasilnya.",
        ["Dua pilihan arah normal", "Tanda hasil yang berlawanan", "Contoh bidang miring dua normal"],
        "Setiap permukaan memiliki dua arah normal yang berlawanan, dan pemilihan arah itu membalik tanda hasil teorema. Pemilihan "
        "normal harus konsisten dengan arah batasnya.",
        "Pertama pilih salah satu normal, lalu sesuaikan arah batasnya, kemudian periksa tanda hasilnya, misalnya bidang miring dua "
        "normal.",
        "Contoh: normal ⟨1, 1, 1⟩/√3 dan normal sebaliknya memberi hasil berlawanan tanda. Latihan: tentukan tanda hasil untuk normal "
        "⟨0, 0, −1⟩ pada cakram mendatar.",
        "Pembahasan tidak membahas permukaan tanpa normal yang kontinu; bentuk itu dipecah lebih dulu.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 3.",
        "Memilih normal tanpa menyesuaikan arah batasnya.",
        S2,
    ),
    s(
        "Batas berbentuk beberapa kurva",
        "Pembaca mampu menyusun batas gabungan, lalu menerapkan aturan pada tiap bagiannya.",
        ["Batas dengan beberapa komponen", "Arah tiap komponen", "Contoh segitiga ruang"],
        "Batas permukaan dapat terdiri atas beberapa kurva, dan arah tiap komponennya ditetapkan agar permukaan tetap di sebelah kiri "
        "normal. Susunan itu menjaga hasil tetap konsisten.",
        "Pertama daftar komponen batasnya, lalu tetapkan arah masing-masing, kemudian hitung integralnya, misalnya segitiga ruang.",
        "Contoh: batas segitiga pada bidang miring terdiri atas tiga segmen berarah. Latihan: tentukan arah batas persegi pada bidang "
        "miring.",
        "Pembahasan tidak membahas batas dengan lebih dari empat komponen; contoh dibatasi tiga segmen.",
        "Subbab ini memakai Subbab A dan batas bersegmen Buku 26 Bab 4.",
        "Menetapkan arah komponen batas secara terpisah tanpa aturan yang sama.",
        S3,
    ),
    s(
        "Pengaruh orientasi pada hasil hitung",
        "Pembaca mampu menghitung kedua orientasi, lalu membandingkan hasilnya.",
        ["Hasil berlawanan tanda", "Pemeriksaan dengan dua orientasi", "Contoh medan putar pada cakram"],
        "Membalik orientasi permukaan sekaligus membalik arah batasnya akan mengubah tanda kedua sisi teorema. Perbandingan kedua "
        "orientasi menjadi pemeriksaan yang kuat.",
        "Pertama hitung dengan orientasi pertama, lalu dengan orientasi sebaliknya, kemudian bandingkan hasilnya, misalnya medan putar "
        "pada cakram.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π untuk normal ke atas dan −2π untuk normal ke bawah. Latihan: hitung "
        "untuk normal ⟨0, −1, 0⟩ pada cakram pada bidang xz.",
        "Pembahasan tidak membahas orientasi campuran pada permukaan terpecah; bentuk itu dibahas pada Subbab E.",
        "Subbab ini memakai Subbab B dan Subbab C Bab 3.",
        "Membalik satu sisi orientasi tanpa membalik sisi lainnya.",
        S1,
    ),
    s(
        "Kasus batas: permukaan terpecah dengan orientasi berbeda",
        "Pembaca mampu menyeragamkan orientasi, lalu menghitung permukaan terpecah.",
        ["Permukaan yang dipecah dua", "Penyeragaman arah normal", "Contoh setengah bola terpecah"],
        "Permukaan yang dipecah dua harus memakai arah normal yang seragam agar hasilnya dapat dijumlahkan. Orientasi yang tidak "
        "seragam membuat sebagian hasil meniadakan bagian lain.",
        "Pertama tentukan arah normal yang disepakati, lalu sesuaikan tiap bagian, kemudian jumlahkan hasilnya, misalnya setengah bola "
        "terpecah.",
        "Contoh: setengah bola yang dipecah menjadi dua bagian dijumlahkan dengan normal yang sama-sama mengarah keluar. Latihan: "
        "seragamkan orientasi pada permukaan pelana terpecah.",
        "Pembahasan tidak membahas permukaan dengan arah normal yang berbalik di tengah; bentuk itu tidak muncul pada contoh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi.",
        "Menjumlahkan hasil bagian permukaan dengan arah normal yang berlawanan.",
        S2,
    ),
)
