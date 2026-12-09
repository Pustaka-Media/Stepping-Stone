# -*- coding: utf-8 -*-
"""bab18_c13.py — Bab 13 Buku 18: Aplikasi Pengali Lagrange dalam Geometri dan Fisika."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi geometri."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 aplikasi fisika Lagrange."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 aplikasi geometri."

BAB = bab(
    "Aplikasi Pengali Lagrange dalam Geometri dan Fisika",
    "Bab ini menerapkan metode pada jarak terdekat, volume terbesar, dan sistem fisika berbatasan.",
    "Tanpa pembahasan momen inersia dan tegangan bahan; aplikasi fisika dibatasi pada jarak dan volume.",
    s(
        "Jarak terdekat dari titik ke kurva",
        "Pembaca mampu menentukan jarak terdekat dari sebuah titik ke kurva, lalu menyatakan hasilnya sebagai jarak.",
        [
            "Kuadrat jarak sebagai fungsi sasaran",
            "Kurva sebagai kendala",
            "Contoh titik (0, 0) ke garis x + y = 4",
        ],
        "Jarak terdekat dicari dengan meminimumkan kuadrat jarak ke titik itu pada kendala kurvanya. Kuadrat dipakai agar "
        "turunannya lebih sederhana tanpa mengubah titik optimumnya.",
        "Pertama susun kuadrat jaraknya, lalu susun kendalanya, kemudian selesaikan sistem Lagrangenya, misalnya titik "
        "(0, 0) ke garis x + y = 4 memberi jarak 2√2.",
        "Contoh: jarak titik (0, 0) ke garis x + y = 4 adalah 2√2 ≈ 2,83, dicapai di titik (2, 2). Latihan: tentukan jarak "
        "titik (1, 1) ke garis yang sama.",
        "Pembahasan tidak membahas jarak ke kurva yang memiliki beberapa cabang; seluruh contoh memakai garis dan "
        "lingkaran.",
        "Subbab ini memakai pengali Lagrange Bab 8 dan jarak titik ke bidang Bab 14 Buku 15.",
        "Meminimumkan jarak tanpa dikuadratkan pada rumus akar, sehingga turunannya lebih rumit dan rawan keliru.",
        S1,
    ),
    s(
        "Volume terbesar pada kendala luas permukaan",
        "Pembaca mampu menentukan volume terbesar balok pada luas permukaan tetap, lalu memeriksa keseimbangan sisinya.",
        [
            "Volume sebagai fungsi sasaran tiga peubah",
            "Luas permukaan sebagai kendala",
            "Contoh balok dengan luas permukaan 24",
        ],
        "Volume terbesar balok dengan luas permukaan tetap dicapai ketika ketiga sisinya sama, yaitu bentuk kubus. Hasil "
        "itu diperoleh dari sistem Lagrange tiga peubah.",
        "Pertama susun volume dan luas permukaannya, lalu selesaikan sistemnya, kemudian periksa kesamaannya, misalnya luas "
        "24 memberi sisi 2 dan volume 8.",
        "Contoh: balok dengan luas permukaan 24 memiliki volume terbesar 8 pada kubus bersisi 2. Latihan: tentukan volume "
        "terbesar balok dengan luas permukaan 54.",
        "Pembahasan tidak membahas balok terbuka tanpa tutup; bentuk itu hanya disinggung sebagai variasi kendala.",
        "Subbab ini memakai Subbab A dan pengali dua kendala Bab 9.",
        "Menganggap satu sisi bebas ditetapkan lebih dahulu, sehingga kesimpulan kubusnya hilang.",
        S2,
    ),
    s(
        "Jarak terdekat ke permukaan bola",
        "Pembaca mampu menentukan jarak terdekat dari sebuah titik ke permukaan bola, lalu memeriksanya dengan jari-jari.",
        [
            "Kuadrat jarak sebagai sasaran",
            "Persamaan bola sebagai kendala",
            "Contoh titik (0, 0, 4) ke bola berjari-jari 2",
        ],
        "Jarak terdekat dari titik di luar bola ke permukaannya sama dengan jarak titik ke pusat dikurangi jari-jari. "
        "Hasil itu dapat diperoleh dengan metode Lagrange dan sekaligus sebagai pemeriksa.",
        "Pertama tentukan jarak ke pusat, lalu kurangkan jari-jarinya, kemudian periksa dengan sistem Lagrangenya, "
        "misalnya titik berjarak 4 dengan jari-jari 2 memberi jarak 2.",
        "Contoh: jarak titik (0, 0, 4) ke bola x² + y² + z² = 4 adalah 2, dicapai di titik (0, 0, 2). Latihan: tentukan "
        "jarak titik (0, 0, 5) ke bola yang sama.",
        "Pembahasan tidak membahas jarak titik di dalam bola; jarak itu bernilai jari-jari dikurangi jarak ke pusat.",
        "Subbab ini memakai Subbab A dan bola Bab 2 Buku 15.",
        "Mengabaikan jari-jari bola, sehingga jaraknya dianggap sama dengan jarak ke pusat.",
        S3,
    ),
    s(
        "Keseimbangan sistem berbatasan sederhana",
        "Pembaca mampu menentukan titik keseimbangan sederhana pada sistem berbatasan, lalu menafsirkan hasilnya.",
        [
            "Energi sebagai fungsi sasaran",
            "Batas geometri sebagai kendala",
            "Contoh dua pegas dengan panjang total tetap",
        ],
        "Sistem berbatasan sederhana dioptimalkan dengan meminimumkan energi pada kendala geometrinya. Titik "
        "keseimbangannya memberi pembagian yang seimbang antara kedua bagian.",
        "Pertama susun energi totalnya, lalu susun kendala panjangnya, kemudian selesaikan sistemnya, misalnya dua pegas "
        "serupa membagi panjang sama besar.",
        "Contoh: dua pegas serupa dengan panjang total 10 mencapai energi minimum saat masing-masing 5 satuan. Latihan: "
        "tentukan pembagian panjang total 12 untuk dua pegas serupa.",
        "Pembahasan tidak membahas pegas dengan tetapan berbeda; bentuk itu hanya disinggung sebagai variasi.",
        "Subbab ini memakai Subbab A dan laju terbatas Buku 16 Bab 11.",
        "Menganggap pembagian selalu sama meskipun tetapan pegasnya berbeda.",
        S1,
    ),
    s(
        "Kasus batas: kendala yang tidak membatasi",
        "Pembaca mampu menentukan kendala yang tidak membatasi, lalu menjelaskan akibatnya bagi nilai pengali.",
        [
            "Optimum bebas yang sudah memenuhi kendala",
            "Pengali yang bernilai nol",
            "Contoh f(x, y) = x² + y² dengan x + y = 0",
        ],
        "Kendala tidak membatasi bila optimum bebasnya sudah memenuhi kendala itu. Dalam keadaan tersebut pengali bernilai "
        "nol dan hasilnya sama dengan optimum bebas.",
        "Pertama cari optimum bebasnya, lalu periksa apakah memenuhi kendala, kemudian hitung pengalinya, misalnya "
        "x² + y² dengan x + y = 0 memberi pengali nol.",
        "Contoh: f(x, y) = x² + y² dengan kendala x + y = 0 mencapai optimum di titik asal dengan nilai 0 dan pengali 0. "
        "Latihan: periksa pengali f(x, y) = x² + y² pada kendala x = 0.",
        "Pembahasan tidak membahas kendala pertidaksamaan secara penuh; bentuk itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi geometri.",
        "Menyimpulkan kendala tidak membatasi tanpa memeriksa apakah optimum bebasnya memenuhi kendala.",
        S2,
    ),
)
