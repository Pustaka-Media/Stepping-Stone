# -*- coding: utf-8 -*-
"""bab16_c21.py — Bab 21 Buku 16: Studi Kasus: Menghitung Perubahan Sistem dari Data Model."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Studi Kasus: Menghitung Perubahan Sistem dari Data Model",
    "Bab ini menuntun analisis perubahan sistem dari persamaan model sampai kesimpulan berbasis turunan. Setiap kasus "
    "dikerjakan dengan urutan yang sama: baca model, pilih alat, hitung, tafsirkan, lalu periksa.",
    "Tanpa peramalan jangka panjang dan tanpa optimasi; seluruh kasus dibatasi pada perubahan kecil di satu titik model.",
    s(
        "Kasus permintaan dua barang yang saling memengaruhi",
        "Pembaca mampu menganalisis perubahan permintaan dua barang yang saling memengaruhi, lalu menyimpulkan barang "
        "mana yang lebih peka.",
        [
            "Rumus permintaan bersama sebagai fungsi dua harga",
            "Perbandingan laju permintaan terhadap dua harga",
            "Contoh permintaan Q(p, q) = 100 − 2p + q",
        ],
        "Permintaan dua barang yang saling memengaruhi ditulis sebagai fungsi dua harga. Turunan parsial terhadap tiap "
        "harga menunjukkan kepekaan permintaan pada harga itu.",
        "Pertama susun rumus permintaannya, lalu hitung kedua turunan parsialnya, kemudian bandingkan kepekaannya, "
        "misalnya Q = 100 − 2p + q memberi −2 terhadap p dan 1 terhadap q.",
        "Contoh: Q(p, q) = 100 − 2p + q di (10, 12) bernilai 92, dengan ∂Q/∂p = −2 dan ∂Q/∂q = 1. Latihan: hitung kedua "
        "turunan parsial dari Q(p, q) = 120 − 3p + 2q.",
        "Pembahasan tidak membahas kesetimbangan pasar; kesetimbangan itu memerlukan sistem persamaan dan menjadi bahan "
        "Buku 18.",
        "Subbab ini memakai tafsir laju Bab 19 dan aturan dasar Bab 3.",
        "Menafsirkan tanda positif pada ∂Q/∂q sebagai kenaikan permintaan barang pertama, padahal itu permintaan barang "
        "kedua.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 studi kasus permintaan.",
    ),
    s(
        "Kasus biaya produksi dengan dua masukan terikat",
        "Pembaca mampu menganalisis perubahan biaya pada sistem dengan dua masukan terikat, lalu memakai laju total "
        "sebagai kesimpulan.",
        [
            "Batasan bahan sebagai pengikat masukan",
            "Laju total biaya terhadap satu masukan",
            "Contoh C(x, y) = 3x + 5y dengan x + y = 40",
        ],
        "Biaya dua masukan terikat dihitung laju totalnya setelah batasan disubstitusikan. Laju total menunjukkan "
        "perubahan biaya ketika satu masukan digeser sambil batasan tetap dipenuhi.",
        "Pertama substitusikan batasannya, lalu turunkan terhadap masukan yang bergerak, kemudian tafsirkan hasilnya, "
        "misalnya C = 3x + 5(40 − x) memberi laju −2.",
        "Contoh: C(x, y) = 3x + 5y dengan x + y = 40 menjadi 200 − 2x, sehingga laju totalnya −2. Latihan: hitung laju "
        "total C(x, y) = 4x + 7y dengan x + y = 30.",
        "Pembahasan tidak membahas pilihan masukan yang optimum; pilihan itu menjadi bahan Buku 18.",
        "Subbab ini memakai laju terbatas Bab 11.",
        "Memakai turunan parsial sebagai laju total, sehingga pengaruh batasan hilang.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 studi kasus biaya terbatas.",
    ),
    s(
        "Kasus galat pengukuran pada hasil hitung",
        "Pembaca mampu menganalisis galat hasil hitung dari galat pengukuran, lalu menyimpulkan apakah hasilnya masih "
        "layak dipakai.",
        [
            "Batas galat tiap pengukuran",
            "Perambatan galat ke hasil akhir",
            "Contoh luas lahan 20 × 30 dengan galat 0,2",
        ],
        "Galat pengukuran merambat ke hasil hitung melalui turunan parsial. Batas galat hasil dipakai memutuskan apakah "
        "ketelitiannya memadai untuk keperluan yang diminta.",
        "Pertama kumpulkan batas galat tiap pengukuran, lalu rambatkan dengan diferensial total, kemudian nilai "
        "kelayakannya, misalnya luas 20 × 30 dengan galat 0,2 memberi batas 10.",
        "Contoh: luas lahan 20 ± 0,2 kali 30 ± 0,2 adalah 600 dengan batas galat 30 · 0,2 + 20 · 0,2 = 10. Latihan: "
        "taksir batas galat volume 5 × 4 × 3 dengan galat 0,1.",
        "Pembahasan tidak membahas selang kepercayaan; seluruh galat dibaca sebagai batas terburuk.",
        "Subbab ini memakai propagasi galat Bab 8 dan pemeriksaan Bab 14.",
        "Menjumlahkan galat relatif pada luas, padahal jumlah galat relatif berlaku pada perkalian.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 studi kasus galat.",
    ),
    s(
        "Kasus suhu pada pelat dan laju pada satu arah",
        "Pembaca mampu menganalisis laju perubahan suhu pada pelat, lalu menyimpulkan arah dengan perubahan lebih cepat.",
        [
            "Suhu sebagai fungsi dua posisi",
            "Perbandingan laju pada dua arah",
            "Contoh T(x, y) = 100 − 2x² − 5y²",
        ],
        "Suhu pada pelat ditulis sebagai fungsi dua posisi. Turunan parsialnya menunjukkan laju perubahan suhu pada arah "
        "masing-masing, dan perbandingannya menunjukkan arah yang lebih cepat berubah.",
        "Pertama susun rumus suhunya, lalu hitung kedua turunan parsial, kemudian bandingkan nilainya, misalnya "
        "T = 100 − 2x² − 5y² memberi −4x dan −10y.",
        "Contoh: T(x, y) = 100 − 2x² − 5y² di (1, 2) memiliki ∂T/∂x = −4 dan ∂T/∂y = −20, sehingga suhu lebih cepat turun "
        "pada arah y. Latihan: tentukan laju pada arah x dan y di titik (2, 1).",
        "Pembahasan tidak membahas arah perubahan tercepat secara umum; arah itu memerlukan gradien pada Buku 17.",
        "Subbab ini memakai tafsir laju Bab 19 dan turunan parsial Bab 3.",
        "Membandingkan besar laju tanpa memperhatikan titiknya, sehingga kesimpulannya berlaku di tempat lain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 studi kasus suhu.",
    ),
    s(
        "Menyusun laporan singkat hasil analisis",
        "Pembaca mampu menyusun laporan singkat hasil analisis model, lalu memeriksa kelengkapan bagiannya.",
        [
            "Bagian model, perhitungan, tafsir, dan pemeriksaan",
            "Pemeriksaan kelengkapan laporan",
            "Contoh laporan analisis biaya terbatas",
        ],
        "Laporan singkat memuat empat bagian: model, perhitungan, tafsir, dan pemeriksaan. Laporan yang lengkap dapat "
        "dibaca ulang tanpa membuka catatan perhitungan.",
        "Pertama tulis modelnya, lalu catat perhitungannya, kemudian susun tafsir dan pemeriksaannya, misalnya laporan "
        "biaya terbatas memuat laju total −2 beserta pemeriksaannya.",
        "Contoh: laporan biaya C(x, y) = 3x + 5y dengan x + y = 40 mencatat laju total −2 dan pemeriksaan pada x = 10. "
        "Latihan: susun laporan singkat untuk kasus luas lahan 20 × 30.",
        "Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.",
        "Subbab ini memakai Subbab A sampai D dan menutup Buku 16.",
        "Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak pernah tertangkap.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.4 laporan analisis model.",
    ),
)
