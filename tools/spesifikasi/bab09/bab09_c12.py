# -*- coding: utf-8 -*-
"""bab09_c12.py — Bab 12 Buku 09: Integran Bernilai Mutlak dan Fungsi Sepotong."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integran Bernilai Mutlak dan Fungsi Sepotong",
    "Bab ini menggarap integran yang rumusnya berganti pada titik tertentu. Antiturunannya disusun per selang, "
    "lalu disatukan dengan pemeriksaan pada titik sambung.",
    s(
        "Membuka nilai mutlak menjadi rumus per selang",
        "Pembaca mampu menuliskan integran bernilai mutlak sebagai fungsi sepotong, lalu menyusun antiturunannya "
        "per selang.",
        [
            "Pembukaan |x| menjadi −x dan x",
            "Antiturunan per selang dengan konstanta terpisah",
            "Contoh ∫|x| dx",
        ],
        "Nilai mutlak bukan fungsi elementer tunggal, melainkan gabungan dua rumus. Antiturunannya disusun pada "
        "setiap selang, lalu konstanta disesuaikan bila hasilnya harus bersambung.",
        "Pertama buka nilai mutlaknya menjadi selang, lalu integrasikan setiap cabang, kemudian periksa sambungannya, "
        "misalnya |x| menjadi −x²/2 dan x²/2.",
        "Contoh: ∫|x| dx = x|x|/2 + C, yang sama dengan −x²/2 pada x < 0 dan x²/2 pada x ≥ 0. Latihan: hitung "
        "∫|x − 2| dx pada [0, 4].",
        "Pembahasan tidak membahas perhitungan nilai tertentu pada selang; integral tentu dibahas pada Buku 10.",
        "Subbab ini memakai Bab 4 Subbab A dan menjadi pola bagi Subbab B sampai E.",
        "Mengintegrasikan |x| sebagai x²/2 di seluruh garis bilangan, sehingga hasilnya negatif di x negatif.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 integran bernilai "
        "mutlak.",
    ),
    s(
        "Menyambung cabang antiturunan pada titik ganti",
        "Pembaca mampu menetapkan konstanta pada setiap cabang agar antiturunan bernilai sama di titik sambung, lalu "
        "memeriksa hasilnya.",
        [
            "Syarat sambung: kedua cabang bernilai sama di titik ganti",
            "Penetapan satu konstanta bebas dan satu konstanta terikat",
            "Contoh penyambungan antiturunan |x − 1|",
        ],
        "Antiturunan fungsi kontinu sebaiknya juga kontinu. Syarat sambung menetapkan hubungan antara konstanta "
        "cabang kiri dan kanan, sehingga hanya satu konstanta yang bebas.",
        "Pertama hitung nilai kedua cabang di titik ganti, lalu samakan, kemudian selesaikan hubungan konstantanya, "
        "misalnya cabang kiri dan kanan |x − 1| bertemu di x = 1.",
        "Contoh: antiturunan |x − 1| bersambung bila konstanta kanan sama dengan konstanta kiri ditambah ½. Latihan: "
        "sambungkan antiturunan |x + 2| di x = −2.",
        "Pembahasan tidak membahas antiturunan yang sengaja tidak kontinu; pilihan itu hanya sah bila dinyatakan "
        "secara eksplisit.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan wajib pada Subbab C.",
        "Memakai dua konstanta bebas yang berbeda, sehingga antiturunan meloncat di titik sambung tanpa alasan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.2 antiturunan fungsi sepotong kontinu.",
    ),
    s(
        "Fungsi tangga dan antiturunan yang berupa garis",
        "Pembaca mampu mengintegrasikan fungsi tangga dengan menyusun antiturunan berupa garis pada setiap selang, "
        "lalu menyambungkannya.",
        [
            "Fungsi tangga sebagai integran konstan per selang",
            "Antiturunan linear per selang",
            "Contoh fungsi tangga dua nilai",
        ],
        "Fungsi tangga bernilai konstan pada setiap selang, sehingga antiturunannya berupa garis lurus pada selang "
        "itu. Penyambungan garis-garis itu menghasilkan antiturunan yang patah di titik ganti.",
        "Pertama bagi selang menurut nilainya, lalu integrasikan konstanta pada setiap selang, kemudian sambungkan "
        "hasilnya, misalnya fungsi bernilai 1 lalu 2 menghasilkan dua garis.",
        "Contoh: integran bernilai 1 pada [0, 1) dan 2 pada [1, 2] menghasilkan antiturunan x lalu 2x − 1. Latihan: "
        "susun antiturunan fungsi bernilai 3 lalu 5.",
        "Pembahasan tidak membahas fungsi tangga dengan tak hingga banyak loncatan; bentuk itu di luar cakupan buku "
        "ini.",
        "Subbab ini memakai Subbab B dan menjadi latihan penyambungan.",
        "Menganggap antiturunan fungsi tangga juga fungsi tangga, padahal hasilnya berupa garis yang bersambung.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.3 integran fungsi sepotong.",
    ),
    s(
        "Pemeriksaan antiturunan sepotong melalui penurunan per cabang",
        "Pembaca mampu memeriksa antiturunan sepotong dengan menurunkan setiap cabang, lalu memeriksa perilaku di "
        "titik sambung.",
        [
            "Penurunan per cabang dengan aturan yang berlaku di selang itu",
            "Titik sambung sebagai titik yang tidak diperiksa melalui turunan",
            "Contoh pemeriksaan antiturunan |x|",
        ],
        "Pemeriksaan antiturunan sepotong dilakukan per cabang, karena aturan turunan di titik sambung belum tentu "
        "berlaku. Titik sambung diperiksa melalui nilai dan kecerunan sepihak.",
        "Pertama turunkan setiap cabang pada selangnya, lalu periksa nilai di titik sambung, kemudian periksa "
        "kelandaiannya, misalnya x|x|/2 diturunkan menjadi x di kedua cabang.",
        "Contoh: x|x|/2 diturunkan menjadi x untuk x < 0 dan x > 0, dengan nilai 0 di titik sambung. Latihan: periksa "
        "antiturunan |x − 1| per cabang.",
        "Pembahasan tidak membahas keterdiferensialan antiturunan di titik sambung secara formal; hal itu ada pada "
        "Buku 04 Bab 10.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bekal Bab 18 Subbab D.",
        "Memeriksa hanya cabang kanan lalu menyimpulkan seluruh antiturunan benar, padahal cabang kiri belum diuji.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan "
        "antiturunan sepotong.",
    ),
    s(
        "Nilai mutlak di dalam fungsi lain",
        "Pembaca mampu mengintegrasikan bentuk seperti |sin x| atau |x² − 4| dengan membuka nilai mutlaknya lebih "
        "dahulu.",
        [
            "Titik ganti yang berasal dari nol fungsi dalam",
            "Pembukaan nilai mutlak pada beberapa selang",
            "Contoh |x² − 4| dan |sin x| pada satu periode",
        ],
        "Nilai mutlak yang membungkus fungsi lain berganti tanda di titik nol fungsi dalamnya. Titik-titik itu "
        "menentukan pembagian selang.",
        "Pertama cari titik nol fungsi dalamnya, lalu buka nilai mutlak pada setiap selang, kemudian integrasikan "
        "per cabang, misalnya x² − 4 berganti tanda di x = ±2.",
        "Contoh: |x² − 4| terbagi menjadi tiga selang dengan tanda bergantian, dan |sin x| berganti di setiap "
        "kelipatan π. Latihan: tentukan titik ganti |x² − 9|.",
        "Pembahasan tidak membahas nilai mutlak bertingkat; bentuk semacam itu dibuka dari dalam ke luar.",
        "Subbab ini memakai Subbab A dan menjadi latihan pencarian titik ganti.",
        "Menganggap |x² − 4| hanya berganti tanda di satu titik, sehingga satu selang terlewat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 nilai mutlak fungsi majemuk.",
    ),
    s(
        "Kasus batas: antiturunan sepotong yang tidak dapat disatukan",
        "Pembaca mampu mengenali antiturunan sepotong yang tidak memiliki bentuk tunggal sederhana, lalu memilih "
        "penulisan yang jujur.",
        [
            "Bentuk yang tidak dapat disatukan menjadi satu rumus",
            "Penulisan per selang sebagai pilihan yang sah",
            "Contoh antiturunan fungsi tanda",
        ],
        "Tidak setiap antiturunan sepotong dapat ditulis sebagai satu rumus tunggal. Penulisan per selang tetap sah "
        "dan justru lebih jelas daripada memaksakan bentuk tunggal yang menyesatkan.",
        "Pertama coba penyatuan dengan bentuk nilai mutlak, lalu periksa kesahihannya di semua selang, kemudian "
        "pertahankan penulisan per selang bila gagal, misalnya antiturunan fungsi tanda.",
        "Contoh: antiturunan fungsi tanda lebih jelas ditulis sebagai −x lalu x daripada dipaksakan menjadi |x| "
        "dengan catatan tambahan. Latihan: tentukan penulisan terbaik bagi antiturunan fungsi yang bernilai 0 lalu 1.",
        "Pembahasan tidak membahas fungsi yang tidak terintegralkan; seluruh integran di sini kontinu kecuali di "
        "titik ganti.",
        "Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 20.",
        "Memaksakan satu rumus tunggal untuk antiturunan sepotong, sehingga hasilnya salah pada salah satu selang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.2 penulisan antiturunan per selang.",
    ),
)
