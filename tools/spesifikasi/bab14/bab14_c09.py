# -*- coding: utf-8 -*-
"""bab14_c09.py — Bab 9 Buku 14: Sifat Nilai Rata-Rata dan Teorema Nilai Rata-Rata Integral."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Sifat Nilai Rata-Rata dan Teorema Nilai Rata-Rata Integral",
    "Bab ini menetapkan jaminan atas nilai rata-rata: pada fungsi kontinu, ada titik yang nilainya sama dengan rata-rata. "
    "Jaminan itu dipakai untuk menaksir dan untuk memeriksa hasil.",
    s(
        "Pernyataan teorema nilai rata-rata integral",
        "Pembaca mampu menyatakan teorema nilai rata-rata integral, lalu menjelaskan syaratnya.",
        [
            "Fungsi kontinu pada selang tertutup",
            "Titik c dengan f(c) sama dengan rata-ratanya",
            "Contoh y = x² pada [0, 3]",
        ],
        "Teorema nilai rata-rata integral menjamin adanya titik di dalam selang yang nilai fungsinya sama dengan rata-rata. "
        "Syaratnya fungsi kontinu pada selang tertutup.",
        "Pertama periksa kekontinuannya, lalu hitung rata-ratanya, kemudian cari titik c yang memenuhinya, misalnya y = x².",
        "Contoh: rata-rata y = x² pada [0, 3] adalah 3, dan f(c) = 3 dipenuhi oleh c = √3. Latihan: cari c untuk "
        "y = x² pada [0, 6].",
        "Pembahasan tidak membahas bukti teorema; bukti itu memakai sifat kekontinuan pada selang tertutup.",
        "Subbab ini memakai Bab 8 Subbab B dan menjadi pernyataan utama.",
        "Mencari titik c di luar selang, sehingga hasilnya tidak memenuhi teorema.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 teorema nilai rata-rata.",
    ),
    s(
        "Menentukan titik yang mencapai rata-rata",
        "Pembaca mampu menentukan titik yang mencapai nilai rata-rata, lalu memeriksa hasilnya pada grafik fungsi.",
        [
            "Penyelesaian f(c) sama dengan rata-rata",
            "Kemungkinan lebih dari satu titik",
            "Contoh fungsi kuadrat",
        ],
        "Titik yang mencapai rata-rata dicari dengan menyelesaikan persamaan nilai fungsi sama dengan rata-ratanya. Pada "
        "fungsi yang tidak monoton, titik semacam itu bisa lebih dari satu.",
        "Pertama hitung rata-ratanya, lalu selesaikan persamaannya, kemudian periksa letaknya di dalam selang, misalnya "
        "fungsi kuadrat.",
        "Contoh: y = x² pada [−1, 1] memiliki rata-rata 1/3 dan titik c = ±1/√3. Latihan: cari c untuk y = x² pada "
        "[1, 3].",
        "Pembahasan tidak membahas penyelesaian numerik untuk persamaan yang tidak tertutup; bentuk itu ditaksir.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Melaporkan hanya satu titik padahal ada dua, sehingga gambarannya tidak lengkap.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 titik rata-rata.",
    ),
    s(
        "Rata-rata fungsi yang terbatas antara dua nilai",
        "Pembaca mampu menunjukkan bahwa rata-rata fungsi kontinu terletak di antara nilai terkecil dan terbesarnya, lalu "
        "memakainya untuk menaksir.",
        [
            "Batas rata-rata dari nilai minimum dan maksimum",
            "Taksiran tanpa menghitung integral",
            "Contoh fungsi yang nilainya antara 2 dan 5",
        ],
        "Rata-rata fungsi kontinu selalu terletak di antara nilai terkecil dan terbesarnya. Batas itu memberi taksiran "
        "cepat dan pemeriksaan hasil integral.",
        "Pertama tentukan nilai terkecil dan terbesarnya, lalu taksir rata-ratanya, kemudian bandingkan dengan hasil, "
        "misalnya fungsi bernilai antara 2 dan 5.",
        "Contoh: fungsi yang nilainya antara 2 dan 5 memiliki rata-rata di antara 2 dan 5. Latihan: taksir rata-rata "
        "y = x² + 1 pada [0, 3].",
        "Pembahasan tidak membahas batas yang lebih tajam melalui turunan; bentuk itu menjadi bahan Buku 05.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan cepat.",
        "Menerima rata-rata di luar batas nilai fungsinya tanpa memeriksa kembali.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 batas rata-rata.",
    ),
    s(
        "Rata-rata dan nilai yang dijamin muncul",
        "Pembaca mampu menghubungkan rata-rata dengan nilai yang dijamin muncul pada fungsi kontinu, lalu menjelaskan "
        "kegunaannya pada penaksiran.",
        [
            "Jaminan keberadaan tanpa menunjukkan letaknya",
            "Kegunaan pada penaksiran dan pembuktian",
            "Contoh fungsi yang nilainya tidak pernah nol",
        ],
        "Teorema menjamin keberadaan titik, tetapi tidak menunjukkan letaknya. Jaminan itu berguna untuk pembuktian dan "
        "penaksiran, bukan untuk perhitungan langsung.",
        "Pertama periksa syarat teoremanya, lalu gunakan jaminannya, kemudian cari letaknya bila diperlukan, misalnya fungsi "
        "tanpa nilai nol.",
        "Contoh: fungsi kontinu yang rata-ratanya positif pasti bernilai positif di suatu titik. Latihan: jelaskan jaminan "
        "untuk fungsi dengan rata-rata nol.",
        "Pembahasan tidak membahas teorema nilai antara; kaitannya dipakai sebagai perbandingan.",
        "Subbab ini memakai Subbab A sampai C dan menjadi tafsiran teorema.",
        "Menganggap teorema menunjukkan letak titiknya, sehingga pencariannya dilewati.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 jaminan keberadaan.",
    ),
    s(
        "Kasus batas: fungsi yang tidak kontinu",
        "Pembaca mampu menunjukkan teorema yang gagal pada fungsi tidak kontinu, lalu menjelaskan penyebabnya.",
        [
            "Contoh fungsi bernilai 1 dan 3",
            "Kegagalan mencapai rata-rata",
            "Peran syarat kekontinuan",
        ],
        "Pada fungsi yang tidak kontinu, rata-rata tetap dapat dihitung, tetapi nilainya mungkin tidak pernah dicapai. "
        "Kegagalan itu memperlihatkan bahwa syarat kekontinuan pada teorema bukan hiasan.",
        "Pertama hitung rata-ratanya, lalu periksa nilainya pada fungsi, kemudian simpulkan, misalnya fungsi bernilai 1 dan "
        "3.",
        "Contoh: fungsi yang bernilai 1 pada [0, 1] dan 3 pada [1, 2] memiliki rata-rata 2, yang tidak pernah dicapai. "
        "Latihan: periksa fungsi bernilai 0 dan 4.",
        "Pembahasan tidak membahas fungsi dengan lompatan yang dapat diisi; bentuk itu menjadi fungsi kontinu setelah "
        "didefinisikan ulang.",
        "Subbab ini menutup Bab 9 dan menjadi peringatan syarat teorema.",
        "Memakai teorema pada fungsi tidak kontinu, sehingga jaminan yang dikutip tidak berlaku.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 kegagalan teorema.",
    ),
)
