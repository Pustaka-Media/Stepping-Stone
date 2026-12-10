# -*- coding: utf-8 -*-
"""bab10_c17.py — Bab 17 Buku 10: Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral",
    "Bab ini memberi arti pada rata-rata sebuah fungsi, lalu menjamin bahwa nilai rata-rata itu benar-benar dicapai "
    "di suatu titik. Kedua gagasan itu dipakai pada banyak tafsiran terapan.",
    s(
        "Nilai rata-rata fungsi dan penulisannya",
        "Pembaca mampu menghitung nilai rata-rata fungsi pada sebuah selang, lalu menafsirkan hasilnya.",
        [
            "Rumus rata-rata: (1/(b − a))∫ₐᵇ f(x) dx",
            "Rata-rata sebagai tinggi persegi panjang setara luas",
            "Contoh rata-rata x² pada [0, 3]",
        ],
        "Nilai rata-rata fungsi adalah luas daerahnya dibagi panjang selangnya. Secara geometris, nilai itu adalah "
        "tinggi persegi panjang yang luasnya sama dengan daerah di bawah kurva.",
        "Pertama hitung integralnya, lalu bagi dengan panjang selang, kemudian tafsirkan hasilnya, misalnya x² pada "
        "[0, 3].",
        "Contoh: rata-rata x² pada [0, 3] adalah 3, dan rata-rata sin x pada [0, π] adalah 2/π ≈ 0,6366. Latihan: "
        "hitung rata-rata x pada [0, 4].",
        "Pembahasan tidak membahas rata-rata berbobot; bentuk itu menjadi bahan Buku 14 Bab 12.",
        "Subbab ini memakai Bab 7 Subbab A dan menjadi definisi pokok bab ini.",
        "Membagi integral dengan panjang selang yang salah, sehingga rata-ratanya menjadi terlalu besar atau kecil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 nilai rata-rata "
        "fungsi.",
    ),
    s(
        "Teorema nilai rata-rata integral",
        "Pembaca mampu menyatakan jaminan keberadaan titik dengan nilai fungsi sama dengan rata-ratanya, lalu "
        "menemukan titik itu pada contoh.",
        [
            "Pernyataan teorema untuk fungsi kontinu",
            "Pencarian titik yang memenuhi f(c) = rata-rata",
            "Contoh pada x² di [0, 3]",
        ],
        "Pada fungsi kontinu, selalu ada titik di dalam selang yang nilai fungsinya sama dengan nilai rata-ratanya. "
        "Teorema ini menjamin keberadaannya tanpa memberi cara mencarinya.",
        "Pertama hitung rata-ratanya, lalu selesaikan persamaan f(c) = rata-rata, kemudian periksa letak c di dalam "
        "selang, misalnya x² di [0, 3].",
        "Contoh: rata-rata x² pada [0, 3] adalah 3, dan titik c = √3 memenuhi f(c) = 3. Latihan: cari c untuk x pada "
        "[0, 4].",
        "Pembahasan tidak membuktikan teorema; buktinya memerlukan teorema nilai ekstrem dan menjadi bahan Buku 39.",
        "Subbab ini memakai Subbab A dan menjadi inti bab ini.",
        "Menyimpulkan titik c berada di luar selang tanpa memeriksa, padahal jaminan teorema menuntut c di dalam.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 teorema nilai rata-rata integral.",
    ),
    s(
        "Nilai rata-rata pada laju dan tafsirannya",
        "Pembaca mampu menafsirkan rata-rata laju sebagai laju tetap yang memberi akumulasi sama, lalu memakainya pada "
        "contoh nyata.",
        [
            "Rata-rata laju sebagai laju tetap setara",
            "Hubungan dengan perubahan total",
            "Contoh laju 4t pada [0, 3]",
        ],
        "Rata-rata laju adalah laju tetap yang, bila dipakai sepanjang selang, memberi perubahan total yang sama. "
        "Tafsiran ini memudahkan pembandingan antarselang.",
        "Pertama hitung perubahan totalnya, lalu bagi dengan panjang waktu, kemudian tafsirkan hasilnya, misalnya laju "
        "4t pada [0, 3].",
        "Contoh: laju 4t pada [0, 3] memberi perubahan total 18, sehingga rata-ratanya 6 satuan per waktu. Latihan: "
        "hitung rata-rata laju 6t pada [0, 2].",
        "Pembahasan tidak membahas rata-rata laju yang berganti tanda; bentuk itu memerlukan pemisahan selang.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi tafsiran terapan.",
        "Membagi perubahan total dengan panjang waktu yang salah, sehingga rata-ratanya tidak sesuai selang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 rata-rata laju.",
    ),
    s(
        "Rata-rata fungsi sepotong dan bernilai mutlak",
        "Pembaca mampu menghitung rata-rata fungsi sepotong atau bernilai mutlak dengan memecah integralnya lebih "
        "dahulu.",
        [
            "Pemecahan integral sebelum pembagian",
            "Pengaruh nilai mutlak pada rata-rata",
            "Contoh rata-rata |x| pada [−1, 1]",
        ],
        "Rata-rata fungsi sepotong dihitung dari integral yang sudah dipecah. Nilai mutlak membuat semua sumbangan "
        "positif, sehingga rata-ratanya tidak dapat nol kecuali fungsinya nol.",
        "Pertama pecah integralnya, lalu jumlahkan hasilnya, kemudian bagi dengan panjang selang, misalnya |x| pada "
        "[−1, 1].",
        "Contoh: rata-rata |x| pada [−1, 1] adalah ½, sedangkan rata-rata x pada selang itu 0. Latihan: hitung rata-rata "
        "|x − 1| pada [0, 3].",
        "Pembahasan tidak membahas fungsi dengan banyak titik ganti; polanya sama dan diulang.",
        "Subbab ini memakai Bab 12 Subbab A dan B.",
        "Menghitung rata-rata tanpa memecah integral, sehingga bagian yang memakai rumus lain terlewat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §2.2 rata-rata fungsi sepotong.",
    ),
    s(
        "Kasus batas: rata-rata yang tidak dicapai pada fungsi tak kontinu",
        "Pembaca mampu menunjukkan bahwa jaminan teorema nilai rata-rata integral gagal pada fungsi tak kontinu, lalu "
        "memberi contohnya.",
        [
            "Syarat kekontinuan pada teorema",
            "Contoh fungsi tangga yang tidak mencapai rata-ratanya",
            "Akibat: teorema tidak boleh dipakai tanpa syarat",
        ],
        "Teorema nilai rata-rata integral menuntut kekontinuan. Pada fungsi yang meloncat, nilai rata-ratanya dapat "
        "berada di antara dua nilai yang diambil fungsi tanpa pernah dicapai.",
        "Pertama periksa kekontinuan, lalu hitung rata-ratanya, kemudian periksa apakah nilai itu dicapai, misalnya "
        "fungsi tangga bernilai 0 lalu 1.",
        "Contoh: fungsi bernilai 0 pada [0, 1] dan 1 pada (1, 2] memiliki rata-rata ½ yang tidak pernah dicapai. "
        "Latihan: periksa fungsi bernilai 1 lalu 3.",
        "Pembahasan tidak membahas versi teorema yang lebih longgar; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 17 dan menjadi peringatan bagi pemakaian teorema.",
        "Menerapkan teorema pada fungsi tak kontinu, sehingga titik c yang diklaim ada sebenarnya tidak ada.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 syarat teorema nilai "
        "rata-rata integral.",
    ),
)
