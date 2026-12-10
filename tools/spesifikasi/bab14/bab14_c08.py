# -*- coding: utf-8 -*-
"""bab14_c08.py — Bab 8 Buku 14: Nilai Rata-Rata Fungsi pada Selang Tertutup."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Nilai Rata-Rata Fungsi pada Selang Tertutup",
    "Bab ini memindahkan gagasan rata-rata dari daftar angka ke fungsi. Pada fungsi kontinu, rata-rata dihitung dari "
    "integral dan dibagi panjang selangnya.",
    s(
        "Gagasan rata-rata pada fungsi kontinu",
        "Pembaca mampu menjelaskan gagasan rata-rata fungsi, lalu membedakannya dari rata-rata daftar angka.",
        [
            "Rata-rata sebagai hasil bagi integral dan panjang selang",
            "Perbedaan dengan rata-rata aritmetika biasa",
            "Contoh rata-rata y = x pada [0, 2]",
        ],
        "Rata-rata fungsi adalah tinggi rata-rata kurvanya pada selang tertentu. Nilai itu diperoleh dari integral dibagi "
        "panjang selang, bukan dari penjumlahan sejumlah nilai terbatas.",
        "Pertama hitung integralnya, lalu bagi dengan panjang selangnya, kemudian tafsirkan hasilnya, misalnya y = x pada "
        "[0, 2].",
        "Contoh: rata-rata y = x pada [0, 2] adalah 1. Latihan: hitung rata-rata y = x pada [0, 4].",
        "Pembahasan tidak membahas rata-rata berbobot; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Buku 10 Bab 17 dan menjadi dasar bab ini.",
        "Membagi integral dengan banyaknya titik sampel, padahal pembaginya adalah panjang selang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 nilai rata-rata.",
    ),
    s(
        "Rumus nilai rata-rata dan penerapannya",
        "Pembaca mampu menerapkan rumus nilai rata-rata, lalu menghitungnya untuk beberapa fungsi sederhana.",
        [
            "f̄ = (1/(b − a))∫f(x) dx",
            "Panjang selang sebagai pembagi",
            "Contoh y = x² pada [0, 3]",
        ],
        "Nilai rata-rata fungsi dihitung dengan membagi integralnya oleh panjang selang. Pembagi itu harus positif, dan "
        "arah batasnya disusun menaik.",
        "Pertama tentukan selangnya, lalu integralkan fungsinya, kemudian bagi dengan panjangnya, misalnya y = x² pada "
        "[0, 3].",
        "Contoh: rata-rata y = x² pada [0, 3] adalah 3. Latihan: hitung rata-rata y = x² pada [0, 6].",
        "Pembahasan tidak membahas selang yang batasnya tak berhingga; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Memakai panjang selang yang salah, sehingga hasilnya keliru sebanding kekeliruan panjangnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 rumus rata-rata.",
    ),
    s(
        "Rata-rata fungsi trigonometri",
        "Pembaca mampu menghitung rata-rata fungsi trigonometri pada satu periode, lalu menafsirkan hasilnya.",
        [
            "Rata-rata sinus pada satu periode",
            "Peran simetri pada hasil",
            "Contoh sin x pada [0, π]",
        ],
        "Rata-rata fungsi trigonometri pada satu periode penuh sering nol karena simetri di atas dan di bawah sumbu. Pada "
        "setengah periode, rata-ratanya tidak nol dan perlu dihitung.",
        "Pertama periksa panjang periodenya, lalu hitung integralnya, kemudian bagi, misalnya sin x pada [0, π].",
        "Contoh: rata-rata sin x pada [0, π] adalah 2/π, sekitar 0,6366, sedangkan pada [0, 2π] rata-ratanya nol. Latihan: "
        "hitung rata-rata cos x pada [0, π/2].",
        "Pembahasan tidak membahas rata-rata fungsi trigonometri bersumbu geser; bentuk itu dihitung dengan cara yang sama.",
        "Subbab ini memakai Subbab B dan menjadi penerapan trigonometri.",
        "Menyimpulkan rata-rata nol pada sembarang selang karena fungsinya trigonometri.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 rata-rata trigonometri.",
    ),
    s(
        "Rata-rata sebagai laju tetap yang setara",
        "Pembaca mampu menafsirkan rata-rata fungsi sebagai laju tetap yang setara, lalu memakainya pada soal laju.",
        [
            "Laju tetap setara memberi total yang sama",
            "Contoh laju 2t + 6 pada [0, 2]",
            "Pemeriksaan melalui total",
        ],
        "Rata-rata fungsi laju adalah laju tetap yang menghasilkan total sama pada selang itu. Tafsiran ini memberi "
        "pemeriksaan langsung terhadap hasil integralnya.",
        "Pertama hitung totalnya, lalu bagi dengan panjang waktunya, kemudian periksa dengan laju tetapnya, misalnya "
        "2t + 6.",
        "Contoh: laju 2t + 6 pada [0, 2] memiliki rata-rata 8, dan laju tetap 8 memberi total 16. Latihan: hitung rata-rata "
        "laju 3t + 4 pada [0, 4].",
        "Pembahasan tidak membahas laju yang berubah secara acak; bentuk itu memerlukan model statistik.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 9.",
        "Mengambil laju pada awal selang sebagai rata-ratanya, sehingga totalnya tidak sesuai.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 laju tetap setara.",
    ),
    s(
        "Kasus batas: fungsi yang tidak kontinu pada selang",
        "Pembaca mampu menangani fungsi yang tidak kontinu pada selang, lalu memecah integralnya sebelum merata-ratakan.",
        [
            "Titik lompat di dalam selang",
            "Pemecahan selang sebagai perbaikan",
            "Contoh fungsi sepotong",
        ],
        "Fungsi yang tidak kontinu pada selang masih dapat dirata-ratakan bila integralnya ada. Integralnya dipecah di titik "
        "lompat, lalu hasilnya dibagi panjang selang seluruhnya.",
        "Pertama cari titik lompatnya, lalu pecah integralnya, kemudian bagi dengan panjang seluruh selang, misalnya fungsi "
        "sepotong.",
        "Contoh: fungsi yang bernilai 1 pada [0, 1] dan 3 pada [1, 2] memiliki rata-rata 2 pada [0, 2]. Latihan: hitung "
        "rata-rata fungsi bernilai 0 pada [0, 1] dan 4 pada [1, 2].",
        "Pembahasan tidak membahas fungsi dengan lompatan tak terhingga banyaknya; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 12.",
        "Membagi integral hanya pada satu bagian selang, sehingga rata-ratanya terlalu besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 fungsi tak kontinu.",
    ),
)
