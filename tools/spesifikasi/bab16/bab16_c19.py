# -*- coding: utf-8 -*-
"""bab16_c19.py — Bab 19 Buku 16: Membaca Laju Parsial dari Persamaan Model."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Membaca Laju Parsial dari Persamaan Model",
    "Bab ini melatih menafsirkan besaran turunan parsial sebagai laju nyata dalam model yang diberikan. Setiap model "
    "dibaca sebagai rumus, diturunkan pada arah yang diminta, lalu tafsirnya diperiksa dengan satuannya.",
    "Tanpa pembahasan model dinamik dan tanpa peramalan; tafsir dibatasi pada laju sesaat di satu titik model.",
    s(
        "Membaca lambang turunan pada model",
        "Pembaca mampu membaca lambang turunan parsial pada model, lalu menyebutkan besaran dan satuannya.",
        [
            "Lambang ∂P/∂x pada model pendapatan",
            "Satuan sebagai perbandingan satuan keluaran dan masukan",
            "Contoh pendapatan per satuan barang",
        ],
        "Lambang ∂P/∂x pada model menyatakan laju perubahan P terhadap x dengan peubah lain tetap. Satuannya adalah "
        "satuan P per satuan x.",
        "Pertama kenali besaran P dan x, lalu tentukan satuannya, kemudian tafsirkan lambangnya, misalnya pendapatan per "
        "satuan barang.",
        "Contoh: bila P bersatuan juta rupiah dan x bersatuan unit, maka ∂P/∂x bersatuan juta rupiah per unit. Latihan: "
        "tentukan satuan ∂C/∂y bila C bersatuan ribu rupiah dan y bersatuan kilogram.",
        "Pembahasan tidak membahas konversi satuan; seluruh model memakai satuan yang sudah seragam.",
        "Subbab ini memakai tafsir laju Bab 2 dan notasi turunan Bab 5.",
        "Menuliskan satuan turunan sama dengan satuan fungsi, padahal turunan adalah perbandingan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 tafsir satuan laju.",
    ),
    s(
        "Menghitung laju parsial pada titik model",
        "Pembaca mampu menghitung laju parsial pada satu titik model, lalu menyatakannya dalam kalimat model.",
        [
            "Substitusi titik setelah penurunan",
            "Kalimat tafsir dengan besaran nyata",
            "Contoh produksi P(x, y) = 20x + 15y + 2xy",
        ],
        "Laju parsial pada satu titik dihitung dengan menurunkan lalu memasukkan titik model. Hasilnya dinyatakan dalam "
        "kalimat yang menyebut besaran nyata dan satuannya.",
        "Pertama turunkan terhadap peubah yang diminta, lalu substitusikan titiknya, kemudian susun kalimat tafsirnya, "
        "misalnya P = 20x + 15y + 2xy memberi 20 + 2y.",
        "Contoh: P(x, y) = 20x + 15y + 2xy di (10, 5) memberi ∂P/∂x = 30, artinya setiap tambahan satu unit x menaikkan "
        "produksi 30 satuan. Latihan: hitung dan tafsirkan ∂P/∂y di titik yang sama.",
        "Pembahasan tidak membahas laju rata-rata pada selang lebar; tafsir dibatasi pada laju sesaat di satu titik.",
        "Subbab ini memakai Subbab A dan aturan dasar Bab 3.",
        "Menyusun kalimat tafsir tanpa menyebut peubah yang dikunci, sehingga artinya kabur.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 laju parsial pada model.",
    ),
    s(
        "Membandingkan dua laju parsial",
        "Pembaca mampu membandingkan dua laju parsial pada titik yang sama, lalu menyimpulkan peubah mana yang lebih "
        "berpengaruh.",
        [
            "Perbandingan nilai kedua turunan parsial",
            "Kesimpulan pengaruh relatif",
            "Contoh produksi dengan dua masukan",
        ],
        "Perbandingan dua laju parsial pada titik yang sama menunjukkan peubah mana yang lebih berpengaruh di titik itu. "
        "Perbandingan itu berlaku lokal, bukan untuk seluruh domain.",
        "Pertama hitung kedua turunan parsial di titik itu, lalu bandingkan nilainya, kemudian simpulkan pengaruh "
        "relatifnya, misalnya ∂P/∂x = 30 dan ∂P/∂y = 35.",
        "Contoh: pada P(x, y) = 20x + 15y + 2xy di (10, 5), ∂P/∂y = 35 lebih besar daripada ∂P/∂x = 30 sehingga y lebih "
        "berpengaruh di titik itu. Latihan: bandingkan kedua laju pada C(x, y) = 4x + 6y + 0,5xy di (20, 10).",
        "Pembahasan tidak membahas perbandingan secara menyeluruh; kesimpulan hanya berlaku di titik yang diperiksa.",
        "Subbab ini memakai Subbab B dan model ekonomi Bab 14.",
        "Menyimpulkan pengaruh untuk seluruh domain dari perbandingan di satu titik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 perbandingan laju parsial.",
    ),
    s(
        "Memeriksa tafsir dengan satuan dan tanda",
        "Pembaca mampu memeriksa tafsir laju parsial dengan satuan dan tandanya, lalu memperbaiki kalimat yang keliru.",
        [
            "Pemeriksaan satuan hasil",
            "Tafsir tanda positif dan negatif",
            "Contoh biaya yang turun terhadap satu bahan",
        ],
        "Tafsir laju diperiksa dengan mencocokkan satuannya dan menjelaskan tandanya. Tanda positif berarti besaran naik, "
        "dan tanda negatif berarti besaran turun.",
        "Pertama periksa satuannya, lalu periksa tandanya, kemudian susun kalimat yang sesuai, misalnya ∂C/∂y = −3 berarti "
        "biaya turun 3 satuan per satuan y.",
        "Contoh: bila ∂C/∂y = −3, maka setiap tambahan satu satuan y menurunkan biaya 3 satuan. Latihan: tafsirkan "
        "∂P/∂x = −5 pada sebuah model pendapatan.",
        "Pembahasan tidak membahas tanda yang berubah di titik lain; tafsir dibatasi pada tanda di titik yang diperiksa.",
        "Subbab ini memakai Subbab B dan tafsir tanda Bab 2.",
        "Menuliskan tanda negatif sebagai penurunan nilai mutlak, padahal artinya besaran turun.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.3 tafsir tanda laju.",
    ),
    s(
        "Kasus batas: laju nol dan laju yang tidak bermakna",
        "Pembaca mampu menjelaskan arti laju parsial nol dan mengenali laju yang tidak bermakna pada model, lalu "
        "menyatakan kesimpulan yang tepat.",
        [
            "Laju nol sebagai ketidakpekaan pada titik itu",
            "Laju yang melampaui batas model",
            "Contoh pendapatan yang tidak berubah terhadap satu barang",
        ],
        "Laju parsial nol berarti besaran tidak berubah di titik itu ketika peubahnya bergerak. Laju yang dihitung di luar "
        "batas model tidak bermakna dan tidak boleh ditafsirkan.",
        "Pertama periksa nilainya, lalu periksa apakah titiknya masih di dalam batas model, kemudian simpulkan, misalnya "
        "laju nol berarti tidak peka.",
        "Contoh: bila ∂P/∂x = 0 di (5, 2), maka di titik itu perubahan x tidak mengubah pendapatan. Latihan: tafsirkan "
        "∂C/∂y = 0 pada model biaya.",
        "Pembahasan tidak membahas model dengan batas tak jelas; seluruh model memiliki batas yang dinyatakan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir laju.",
        "Menafsirkan laju nol sebagai kekeliruan hitung, padahal nilainya sah dan memberi informasi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 laju nol pada model.",
    ),
)
