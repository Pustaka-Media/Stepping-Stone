# -*- coding: utf-8 -*-
"""bab33_c14.py — Bab 14 Buku 33: Propagasi Galat dalam Rangkaian Perhitungan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 diferensial dan taksiran galat."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 taksiran galat melalui diferensial."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, penjalaran galat pada operasi aritmetika."
S4 = "Paul's Online Math Notes, *Calculus I — Differentials*, contoh taksiran galat luas dan volume."

BAB = bab(
    "Propagasi Galat dalam Rangkaian Perhitungan",
    "Bab ini membahas bagaimana galat pada besaran masukan menjalar ke hasil akhir, dan operasi mana yang paling memperbesar "
    "galat itu.",
    "Perhitungan galat memakai pendekatan diferensial orde pertama. Penjalaran galat pada rangkaian panjang dengan korelasi "
    "antar masukan tidak dibahas.",
    s(
        "Diferensial sebagai alat taksir galat",
        "Pembaca mampu memakai diferensial untuk menaksir galat hasil perhitungan.",
        ["Hubungan dy = f'(x) dx", "Tafsiran galat masukan", "Batas galat hasil"],
        "Diferensial menghubungkan perubahan kecil masukan dengan perubahan hasil melalui turunan. Karena itu galat hasil "
        "ditaksir dari galat masukan dikali turunannya.",
        "Tentukan fungsi hasil, hitung turunannya, kalikan dengan galat masukan, lalu nyatakan batas galatnya.",
        "Contoh: luas lingkaran dengan r = 10 ± 0,05 memberi galat luas sekitar 3,14, sedangkan luasnya 314,159. Latihan: "
        "hitung galat luas untuk r = 20 ± 0,05.",
        "Pembahasan tidak membahas sebaran galat secara statistik; galat diperlakukan sebagai batas.",
        "Subbab ini melanjutkan klasifikasi galat Bab 1 dan menjadi dasar propagasi.",
        "Mengalikan galat masukan dengan turunan yang salah tanda sehingga batasnya kurang.",
        S4,
    ),
    s(
        "Penjalaran pada penjumlahan dan perkalian",
        "Pembaca mampu menghitung galat hasil penjumlahan dan perkalian dari galat masukannya.",
        ["Galat mutlak pada penjumlahan", "Galat relatif pada perkalian", "Penambahan batas"],
        "Pada penjumlahan, galat mutlak masukannya dijumlahkan. Pada perkalian, galat relatif masukannya yang dijumlahkan, "
        "sehingga hasilnya memiliki galat relatif sebesar jumlah galat relatif masukan.",
        "Tentukan jenis operasinya, jumlahkan galat yang sesuai jenisnya, lalu ubah ke bentuk yang diminta.",
        "Contoh: hasil kali 2,0 ± 0,01 dengan 3,0 ± 0,01 memberi galat mutlak 0,05 dan galat relatif 0,00833. Latihan: "
        "hitung galat hasil kali 4,0 ± 0,02 dengan 5,0 ± 0,02.",
        "Pembahasan tidak membahas kemungkinan galat saling meniadakan; batas diambil dari penjumlahan.",
        "Subbab ini melanjutkan Subbab A dan menjadi aturan dasar propagasi.",
        "Menjumlahkan galat relatif pada penjumlahan, padahal yang dijumlahkan galat mutlaknya.",
        S3,
    ),
    s(
        "Penjalaran pada pembagian dan pemangkatan",
        "Pembaca mampu menghitung galat hasil pembagian dan pemangkatan.",
        ["Galat relatif pembagian", "Pengaruh pangkat", "Contoh hitung"],
        "Pada pembagian, galat relatif masukannya juga dijumlahkan. Pada pemangkatan, galat relatif hasil adalah pangkat "
        "dikali galat relatif dasarnya, sehingga pangkat besar memperbesar galat.",
        "Ubah ke galat relatif, terapkan aturan sesuai operasi, lalu kembalikan ke galat mutlak bila perlu.",
        "Contoh: 2,0 ± 0,01 dibagi 0,5 ± 0,01 memberi galat relatif 0,025 dan galat mutlak 0,1 pada hasil 4. Latihan: "
        "hitung galat pada pangkat tiga dari 2,0 ± 0,01.",
        "Pembahasan tidak membahas pembagian oleh bilangan yang mendekati nol secara khusus; batasnya disebut sebagai bahaya.",
        "Subbab ini melanjutkan Subbab B dan melengkapi aturan propagasi.",
        "Mengabaikan galat relatif pada pembilang karena hanya memeriksa penyebut.",
        S1,
    ),
    s(
        "Bahaya pengurangan bilangan hampir sama",
        "Pembaca mampu menjelaskan mengapa pengurangan dapat merusak ketelitian.",
        ["Kehilangan angka berarti", "Pembesaran galat relatif", "Contoh hitung"],
        "Mengurangkan dua bilangan yang hampir sama menghasilkan bilangan kecil dengan galat relatif besar, karena galat "
        "mutlaknya tetap. Peristiwa ini disebut kehilangan angka berarti.",
        "Periksa selisih relatif kedua bilangan, bila sangat kecil susun ulang rumusnya, lalu hitung kembali.",
        "Contoh: 1,234 − 1,233 = 0,001 dengan galat mutlak 0,0005 di tiap masukan memberi galat relatif 1. Latihan: "
        "susun ulang rumus yang memuat selisih semacam itu.",
        "Pembahasan tidak membahas penataan ulang aljabar secara panjang; prinsipnya yang ditekankan.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi peringatan utama propagasi.",
        "Menganggap pengurangan selalu aman karena bilangannya kecil.",
        S3,
    ),
    s(
        "Menjaga ketelitian pada rangkaian perhitungan",
        "Pembaca mampu menyusun rangkaian perhitungan yang tidak memperbesar galat secara berlebihan.",
        ["Urutan operasi", "Penataan rumus", "Pemeriksaan akhir"],
        "Urutan operasi mempengaruhi besarnya galat akhir. Mengalikan sebelum mengurangi, atau menata ulang rumus agar tidak "
        "memuat selisih bilangan hampir sama, dapat menjaga ketelitian.",
        "Telusuri rangkaian operasi, tandai titik rawan pengurangan, tata ulang bila perlu, lalu periksa hasil akhirnya.",
        "Contoh: menaksir √(1 + x) − 1 untuk x kecil lebih baik ditata lewat deret daripada dikurangkan langsung. Latihan: "
        "tata ulang satu rumus pilihan.",
        "Pembahasan tidak membahas galat pembulatan tiap operasi secara rinci; prinsip penataan yang ditekankan.",
        "Subbab ini menutup Bab 14 dan menyambung ke pemilihan metode Bab 15.",
        "Menata ulang rumus tanpa memeriksa apakah hasil akhirnya masih memenuhi ketelitian yang diminta.",
        S2,
    ),
    s(
        "Menaksir galat hasil bagi dua besaran terukur",
        "Pembaca mampu menaksir galat hasil bagi dua besaran terukur dan menafsirkan artinya.",
        ["Galat relatif pembilang dan penyebut", "Pembesaran oleh penyebut kecil", "Penyajian hasil"],
        "Hasil bagi dua besaran terukur memuat galat relatif dari kedua besaran itu. Penyebut yang kecil memperbesar galat "
        "relatif hasil, sehingga hasil bagi oleh bilangan kecil paling rawan.",
        "Hitung galat relatif masing-masing besaran, jumlahkan, kalikan dengan nilai hasil, lalu sajikan bersama batasnya.",
        "Contoh: massa 12,0 ± 0,1 gram dibagi volume 4,0 ± 0,1 mL memberi massa jenis 3,0 dengan galat relatif 0,0333. "
        "Latihan: hitung galat relatif bila volumenya 1,0 ± 0,1 mL.",
        "Pembahasan tidak membahas korelasi antara pembilang dan penyebut; keduanya dianggap bebas.",
        "Subbab ini melanjutkan Subbab B dan C pada soal terapan.",
        "Menjumlahkan galat mutlak pada pembagian, padahal yang dijumlahkan galat relatifnya.",
        S2,
    ),
)
