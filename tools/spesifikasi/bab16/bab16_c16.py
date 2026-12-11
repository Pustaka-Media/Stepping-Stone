# -*- coding: utf-8 -*-
"""bab16_c16.py — Bab 16 Buku 16: Peta Alat: Parsial, Total, Implisit, dan Rantai."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Peta Alat: Parsial, Total, Implisit, dan Rantai",
    "Bab ini menyusun keputusan pemilihan alat turunan berdasarkan bentuk masalahnya. Empat alat utama dipetakan: "
    "turunan parsial, diferensial total, turunan implisit, dan aturan rantai.",
    "Tanpa rumus baru pada bab ini; seluruh perhitungan memakai alat yang sudah dibangun pada Bab 2 sampai Bab 14.",
    s(
        "Ciri masalah yang memerlukan turunan parsial",
        "Pembaca mampu mengenali ciri masalah yang cukup diselesaikan dengan turunan parsial, lalu memilihnya sebagai "
        "alat.",
        [
            "Pertanyaan tentang satu arah saja",
            "Peubah lain benar-benar dikunci",
            "Contoh laju biaya terhadap satu bahan",
        ],
        "Turunan parsial dipilih bila pertanyaannya hanya menyangkut satu arah dan peubah lainnya memang tetap. Alat ini "
        "paling sederhana sehingga dipilih lebih dahulu.",
        "Pertama baca pertanyaannya, lalu periksa apakah hanya satu peubah bergerak, kemudian pakai turunan parsial, "
        "misalnya laju biaya terhadap satu bahan.",
        "Contoh: pertanyaan tentang perubahan biaya terhadap bahan pertama saja diselesaikan dengan ∂C/∂x. Latihan: "
        "tentukan alat untuk pertanyaan tentang perubahan hasil terhadap tenaga kerja saja.",
        "Pembahasan tidak memakai notasi operator; seluruh pemilihan alat dijelaskan lewat ciri masalah.",
        "Subbab ini memakai turunan parsial Bab 2 dan tafsir laju Bab 2.",
        "Memakai diferensial total untuk pertanyaan satu arah, sehingga jawabannya berlebih.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pemilihan alat.",
    ),
    s(
        "Ciri masalah yang memerlukan diferensial total",
        "Pembaca mampu mengenali ciri masalah yang memerlukan diferensial total, lalu menyusun perhitungannya.",
        [
            "Beberapa peubah berubah bersamaan",
            "Pertanyaan tentang perubahan gabungan",
            "Contoh taksiran perubahan volume",
        ],
        "Diferensial total dipilih bila beberapa peubah berubah bersamaan dan yang ditanyakan perubahan gabungannya. "
        "Alat ini menjumlahkan sumbangan tiap peubah.",
        "Pertama periksa berapa peubah yang berubah, lalu susun diferensial totalnya, kemudian hitung taksirannya, "
        "misalnya volume dengan tiga sisi berubah.",
        "Contoh: taksiran perubahan volume balok ketika ketiga sisinya berubah memerlukan diferensial total. Latihan: "
        "tentukan alat untuk taksiran perubahan pendapatan ketika dua harga berubah.",
        "Pembahasan tidak membahas diferensial orde dua; taksiran dibatasi pada orde satu.",
        "Subbab ini memakai diferensial total Bab 7 dan aplikasi Bab 14.",
        "Memakai turunan parsial pada masalah perubahan gabungan, sehingga sumbangan peubah lain hilang.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 pemilihan diferensial.",
    ),
    s(
        "Ciri masalah yang memerlukan turunan implisit",
        "Pembaca mampu mengenali ciri masalah yang memerlukan turunan implisit, lalu menerapkannya pada satu contoh.",
        [
            "Persamaan yang tidak dapat dipisahkan",
            "Pertanyaan tentang kemiringan kurva",
            "Contoh lingkaran x² + y² = 25",
        ],
        "Turunan implisit dipilih bila peubah terikatnya tidak dapat atau tidak perlu dipisahkan. Alat ini juga dipakai "
        "saat yang ditanyakan hanya kemiringan di satu titik.",
        "Pertama periksa apakah pemisahan peubah mudah, lalu pilih turunan implisit bila tidak, kemudian hitung di titik "
        "yang diminta, misalnya lingkaran memberi −x/y.",
        "Contoh: kemiringan lingkaran x² + y² = 25 di titik (3, 4) adalah −3/4 yang diperoleh secara implisit. Latihan: "
        "tentukan kemiringan x² + xy = 4 di titik (2, 0).",
        "Pembahasan tidak membahas pemilihan cabang pada persamaan yang bercabang; pemilihan diserahkan pada titik yang "
        "diperiksa.",
        "Subbab ini memakai turunan implisit Bab 10.",
        "Memisahkan peubah pada persamaan yang bercabang lalu memakai cabang yang salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 pemilihan implisit.",
    ),
    s(
        "Ciri masalah yang memerlukan aturan rantai",
        "Pembaca mampu mengenali ciri masalah yang memerlukan aturan rantai, lalu menyusun suku tiap jalur.",
        [
            "Peubah perantara yang bergantung peubah lain",
            "Jumlah suku mengikuti jumlah jalur",
            "Contoh biaya dengan dua bahan bergantung waktu",
        ],
        "Aturan rantai dipilih bila peubah fungsi sendiri bergantung pada peubah lain. Jumlah sukunya mengikuti jumlah "
        "jalur ketergantungan.",
        "Pertama petakan jalur ketergantungannya, lalu susun suku tiap jalur, kemudian jumlahkan, misalnya biaya dengan "
        "dua bahan bergantung waktu memberi dua suku.",
        "Contoh: biaya C(x, y) dengan x dan y bergantung waktu diturunkan dengan aturan rantai menjadi C_x x' + C_y y'. "
        "Latihan: susun suku aturan rantai untuk hasil P(x, y) dengan x dan y bergantung waktu.",
        "Pembahasan tidak membahas aturan rantai pada fungsi bernilai vektor; bentuk itu menjadi bahan Buku 21.",
        "Subbab ini memakai aturan rantai Bab 9 dan laju terbatas Bab 11.",
        "Mengabaikan ketergantungan peubah perantara, sehingga satu suku hilang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.5 pemilihan aturan rantai.",
    ),
    s(
        "Peta keputusan dan pemeriksaan silang",
        "Pembaca mampu memakai peta keputusan pemilihan alat, lalu memeriksa hasilnya dengan alat kedua bila mungkin.",
        [
            "Urutan pertanyaan pemilihan alat",
            "Pemeriksaan silang dengan substitusi langsung",
            "Contoh soal gabungan dua alat",
        ],
        "Peta keputusan memilih alat lewat tiga pertanyaan berurutan: berapa peubah berubah, apakah peubah terikat, dan "
        "apakah ada peubah perantara. Pemeriksaan silang memakai alat kedua bila hasilnya dapat dihitung dua cara.",
        "Pertama tanyakan jumlah peubah yang berubah, lalu periksa ketergantungannya, kemudian pilih alat dan periksa "
        "dengan cara kedua, misalnya aturan rantai diperiksa dengan substitusi.",
        "Contoh: laju biaya dengan dua bahan bergantung waktu dihitung dengan aturan rantai dan diperiksa dengan "
        "substitusi langsung sebelum diturunkan. Latihan: pilih alat dan pemeriksa untuk laju volume dengan jari-jari "
        "bergantung tinggi.",
        "Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat sekaligus; soal seperti itu dipecah menjadi "
        "dua bagian.",
        "Subbab ini memakai Subbab A sampai D dan pemeriksaan Bab 17 Buku 15.",
        "Memilih alat tanpa memeriksa silang, sehingga kekeliruan pemilihan alat tidak terdeteksi.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 peta keputusan turunan.",
    ),
)
