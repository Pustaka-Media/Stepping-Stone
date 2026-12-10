# -*- coding: utf-8 -*-
"""bab10_c14.py — Bab 14 Buku 10: Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat",
    "Bab ini membedakan tiga besaran yang sering tertukar pada gerak: perpindahan, jarak tempuh, dan kecepatan. "
    "Integral memberi cara menghitung ketiganya tanpa mengulang definisi.",
    s(
        "Perpindahan sebagai integral kecepatan bertanda",
        "Pembaca mampu menghitung perpindahan melalui integral kecepatan bertanda, lalu membedakannya dari jarak "
        "tempuh.",
        [
            "Perpindahan sebagai integral kecepatan",
            "Tanda kecepatan menentukan arah gerak",
            "Contoh kecepatan 3 lalu −3 pada dua selang",
        ],
        "Perpindahan adalah perubahan posisi bersih, sehingga kecepatan yang berlawanan arah saling mengurangi. "
        "Integralnya memakai tanda kecepatan.",
        "Pertama tentukan tanda kecepatan, lalu integrasikan pada setiap selang, kemudian jumlahkan hasilnya, misalnya "
        "kecepatan 3 lalu −3 dengan lebar sama.",
        "Contoh: kecepatan 3 m/det selama 2 detik lalu −3 m/det selama 2 detik memberi perpindahan 0. Latihan: "
        "hitung perpindahan untuk kecepatan 2 lalu −1 dengan lebar sama.",
        "Pembahasan tidak membahas gerak dengan percepatan berubah; bentuk itu memerlukan fungsi kecepatan yang lebih "
        "rumit.",
        "Subbab ini memakai Bab 9 Subbab B dan menjadi pembeda utama bab ini.",
        "Menjumlahkan kecepatan tanpa memperhatikan tandanya, sehingga perpindahan yang seharusnya nol menjadi besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 perpindahan dan "
        "kecepatan.",
    ),
    s(
        "Jarak tempuh sebagai integral laju",
        "Pembaca mampu menghitung jarak tempuh melalui integral nilai mutlak kecepatan, lalu membandingkannya dengan "
        "perpindahan.",
        [
            "Jarak tempuh sebagai integral |v(t)|",
            "Pemisahan selang sesuai tanda kecepatan",
            "Contoh yang sama dengan Subbab A",
        ],
        "Jarak tempuh menghitung semua gerak sebagai positif, sehingga tidak ada bagian yang saling mengurangi. "
        "Integralnya memakai nilai mutlak kecepatan.",
        "Pertama tentukan titik perubahan tanda kecepatan, lalu pecah selangnya, kemudian jumlahkan nilai mutlak "
        "setiap bagian, misalnya kecepatan 3 lalu −3.",
        "Contoh: kecepatan 3 m/det selama 2 detik lalu −3 m/det selama 2 detik memberi jarak tempuh 12 m dengan "
        "perpindahan 0. Latihan: hitung jarak tempuh untuk kecepatan 2 lalu −1 pada lebar yang sama.",
        "Pembahasan tidak membahas gerak pada dua dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab A dan menjadi pasangan pembandingnya.",
        "Menganggap jarak tempuh sama dengan perpindahan, sehingga gerak yang berbalik arah tidak terhitung.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.4 jarak dan perpindahan.",
    ),
    s(
        "Kecepatan rata-rata dan laju rata-rata",
        "Pembaca mampu menghitung kecepatan rata-rata dan laju rata-rata, lalu menjelaskan mengapa keduanya berbeda "
        "pada gerak yang berbalik arah.",
        [
            "Kecepatan rata-rata sebagai perpindahan dibagi waktu",
            "Laju rata-rata sebagai jarak tempuh dibagi waktu",
            "Contoh pada gerak bolak-balik",
        ],
        "Kecepatan rata-rata memakai perpindahan bersih, sedangkan laju rata-rata memakai jarak tempuh. Pada gerak "
        "yang berbalik arah, keduanya memberi angka berbeda.",
        "Pertama hitung perpindahan dan jarak tempuh, lalu bagi masing-masing dengan panjang waktu, kemudian bandingkan "
        "keduanya, misalnya gerak 3 lalu −3.",
        "Contoh: pada contoh Subbab B, kecepatan rata-rata 0 m/det sedangkan laju rata-rata 3 m/det. Latihan: hitung "
        "keduanya untuk gerak 2 lalu −1 pada empat detik.",
        "Pembahasan tidak membahas rata-rata berbobot; bentuk itu muncul pada Bab 17.",
        "Subbab ini memakai Subbab A dan B dan menjadi latihan tafsiran.",
        "Memakai satu istilah untuk kedua besaran, sehingga hasil yang dilaporkan ambigu.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 kecepatan rata-rata.",
    ),
    s(
        "Hubungan kecepatan sesaat dengan nilai rata-rata",
        "Pembaca mampu menunjukkan bahwa kecepatan sesaat sama dengan laju rata-rata pada suatu titik, lalu "
        "menjelaskan syaratnya.",
        [
            "Kecepatan sesaat sebagai turunan posisi",
            "Kesamaan dengan laju rata-rata pada satu titik",
            "Contoh gerak dengan kecepatan linear",
        ],
        "Pada gerak kontinu, ada saat ketika kecepatan sesaat sama dengan kecepatan rata-rata seluruh perjalanan. "
        "Sifat ini adalah bentuk teorema nilai rata-rata pada konteks gerak.",
        "Pertama hitung kecepatan rata-rata, lalu bandingkan dengan kecepatan sesaat pada beberapa saat, kemudian "
        "tentukan saat keduanya sama, misalnya kecepatan linear.",
        "Contoh: pada v(t) = 2t dengan t dari 0 sampai 2, kecepatan rata-rata 2 m/det tercapai pada t = 1. Latihan: "
        "tentukan saat kecepatan sesaat sama dengan rata-rata untuk v(t) = 3t.",
        "Pembahasan tidak membahas bukti teorema nilai rata-rata; buktinya ada pada Buku 08 Bab 6.",
        "Subbab ini memakai Subbab C dan teorema nilai rata-rata Buku 08.",
        "Menganggap kesamaan itu berlaku di setiap saat, padahal hanya berlaku pada satu saat tertentu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 kecepatan sesaat dan rata-rata.",
    ),
    s(
        "Kasus batas: gerak dengan kecepatan tak kontinu",
        "Pembaca mampu menangani gerak yang kecepatannya meloncat, lalu menjelaskan batas keberlakuan hasilnya.",
        [
            "Loncatan kecepatan sebagai perubahan mendadak",
            "Perpindahan tetap terdefinisi, tetapi kecepatan sesaat tidak",
            "Contoh kecepatan yang berubah mendadak",
        ],
        "Kecepatan yang meloncat membuat kecepatan sesaat tidak ada di titik loncatan. Perpindahan dan jarak tempuh "
        "tetap dapat dihitung karena keduanya hanya memerlukan integral.",
        "Pertama tentukan titik loncatan, lalu hitung integral setiap bagian, kemudian nyatakan bahwa kecepatan sesaat "
        "tidak ada di titik itu, misalnya kecepatan yang berubah mendadak.",
        "Contoh: kecepatan 2 m/det lalu tiba-tiba 5 m/det pada t = 3 tidak memiliki nilai sesaat di t = 3. Latihan: "
        "tentukan perpindahan untuk kecepatan 1 lalu 4 pada dua selang sama.",
        "Pembahasan tidak membahas model tumbukan; bentuk itu memerlukan impuls dan menjadi bahan fisika.",
        "Subbab ini menutup Bab 14 dan menjadi peringatan bagi soal terapan.",
        "Melaporkan kecepatan sesaat pada titik loncatan, padahal nilainya tidak ada di titik itu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 kecepatan tak "
        "kontinu.",
    ),
)
