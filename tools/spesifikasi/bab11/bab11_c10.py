# -*- coding: utf-8 -*-
"""bab11_c10.py — Bab 10 Buku 11: Pecahan Parsial Pembagian Polinomial dan Derajat Pembilang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pecahan Parsial: Pembagian Polinomial dan Derajat Pembilang",
    "Bab ini menuntaskan keluarga integran rasional. Pembagian polinomial lebih dahulu, baru penguraian, dan setiap "
    "langkahnya diperiksa melalui derajat.",
    s(
        "Pembagian panjang polinomial sebagai langkah pertama",
        "Pembaca mampu membagi pembilang oleh penyebut sampai derajat sisanya lebih kecil, lalu menuliskan hasilnya "
        "sebagai jumlah polinomial dan sisa.",
        [
            "Hasil bagi dan sisa pada pembagian polinomial",
            "Penulisan sebagai polinomial ditambah pecahan sisa",
            "Contoh (x³ + 1)/(x² + 1)",
        ],
        "Pembagian polinomial memisahkan bagian yang dapat diintegrasikan langsung dari bagian yang memerlukan "
        "penguraian. Syarat akhirnya adalah derajat sisa lebih kecil daripada derajat penyebut.",
        "Pertama bagi pembilang oleh penyebut, lalu tuliskan hasil sebagai polinomial ditambah sisa, kemudian uraikan "
        "sisanya, misalnya (x³ + 1)/(x² + 1).",
        "Contoh: (x³ + 1)/(x² + 1) = x + (1 − x)/(x² + 1). Latihan: bagi (x³ + x² + 1)/(x + 1).",
        "Pembahasan tidak membahas pembagian sintetik; cara itu hanya berlaku untuk pembagi linear.",
        "Subbab ini memakai Bab 8 Subbab A dan menjadi langkah wajib.",
        "Menguraikan tanpa membagi lebih dahulu, sehingga derajat pembilang masih terlalu besar dan sistemnya tidak "
        "konsisten.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 pembagian panjang.",
    ),
    s(
        "Mengintegrasikan bagian polinomial dan sisa",
        "Pembaca mampu mengintegrasikan kedua bagian hasil pembagian, lalu menyusun hasil akhirnya.",
        [
            "Bagian polinomial diintegrasikan dengan aturan pangkat",
            "Sisa diintegrasikan setelah penguraian",
            "Contoh integrasi hasil Subbab A",
        ],
        "Bagian polinomial hasil pembagian diintegrasikan langsung, sedangkan bagian sisa memerlukan penguraian. "
        "Hasilnya adalah gabungan kedua cara itu.",
        "Pertama integrasikan polinomialnya, lalu uraikan sisanya, kemudian gabungkan hasilnya, misalnya x + (1 − x)/"
        "(x² + 1).",
        "Contoh: ∫(x³ + 1)/(x² + 1) dx = x²/2 + arctan x − ½ ln(x² + 1) + C. Latihan: kerjakan "
        "∫(x³ + x² + 1)/(x + 1) dx.",
        "Pembahasan tidak membahas istilah yang muncul dari sisa berderajat nol; bentuk itu sudah termasuk bentuk dasar.",
        "Subbab ini memakai Subbab A dan Bab 9 Subbab C.",
        "Melupakan bagian polinomial setelah menguraikan sisanya, sehingga hasilnya kehilangan sebagian suku.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.4 integrasi hasil pembagian.",
    ),
    s(
        "Pemeriksaan derajat pada setiap tahap",
        "Pembaca mampu memeriksa derajat pada setiap tahap penguraian, lalu menunjukkan kesalahan yang tertangkap oleh "
        "pemeriksaan itu.",
        [
            "Derajat sisa harus lebih kecil daripada penyebut",
            "Jumlah konstanta harus sama dengan derajat penyebut",
            "Contoh pemeriksaan pada penyebut berderajat tiga",
        ],
        "Pemeriksaan derajat menangkap banyak kekeliruan pada pecahan parsial. Jumlah konstanta yang diperoleh harus "
        "sama dengan derajat penyebutnya.",
        "Pertama hitung derajat penyebut, lalu hitung jumlah konstanta, kemudian bandingkan keduanya, misalnya penyebut "
        "berderajat tiga memerlukan tiga konstanta.",
        "Contoh: penyebut berderajat tiga yang penguraiannya hanya memuat dua konstanta pasti salah. Latihan: periksa "
        "jumlah konstanta pada penguraian berpenyebut derajat empat.",
        "Pembahasan tidak membahas pemeriksaan melalui nilai uji; cara itu sudah dipakai pada Bab 8 Subbab D.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan cepat.",
        "Melewatkan satu konstanta sehingga sistemnya memiliki lebih sedikit persamaan daripada peubah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.4 pemeriksaan derajat.",
    ),
    s(
        "Bentuk yang memerlukan dua kali pembagian",
        "Pembaca mampu menangani integran yang memerlukan pembagian lebih dari sekali karena penyebutnya berderajat "
        "jauh lebih rendah.",
        [
            "Pembagian berulang sampai derajat sisa memadai",
            "Pemeriksaan hasil bagi setiap tahap",
            "Contoh (x⁴ + 1)/(x² + 1)",
        ],
        "Penyebut berderajat jauh lebih rendah menuntut pembagian berulang. Setiap tahap menurunkan derajat sebesar "
        "derajat penyebutnya.",
        "Pertama bagi sekali, lalu periksa derajat sisanya, kemudian ulangi bila perlu, misalnya (x⁴ + 1)/(x² + 1).",
        "Contoh: (x⁴ + 1)/(x² + 1) = x² − 1 + 2/(x² + 1). Latihan: bagi (x⁴ + x)/(x² + 2).",
        "Pembahasan tidak membahas penyebut berderajat satu dengan pembilang berderajat sangat tinggi; polanya sama.",
        "Subbab ini memakai Subbab A dan menjadi perluasan.",
        "Berhenti setelah satu kali pembagian, padahal derajat sisanya masih terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 pembagian berulang.",
    ),
    s(
        "Kasus batas: penyebut yang tidak dapat difaktorkan atas bilangan real",
        "Pembaca mampu mengenali penyebut yang tidak dapat difaktorkan, lalu menyatakan bentuk hasil yang tepat.",
        [
            "Penyebut kuadrat dengan diskriminan negatif",
            "Hasil berupa logaritma dan arctangen",
            "Contoh x⁴ + 1",
        ],
        "Sebagian penyebut tidak dapat difaktorkan atas bilangan real sama sekali. Pada keadaan itu, hasilnya dinyatakan "
        "melalui logaritma dan arctangen, atau diakui di luar jangkauan buku ini.",
        "Pertama periksa kemampuan pemfaktoran, lalu pilih bentuk hasil, kemudian nyatakan batasnya, misalnya x⁴ + 1.",
        "Contoh: x⁴ + 1 tidak dapat difaktorkan atas bilangan real menjadi faktor linear, sehingga penguraiannya di luar "
        "cakupan buku ini. Latihan: tentukan kemampuan pemfaktoran x⁴ + 4.",
        "Pembahasan tidak membahas pemfaktoran atas bilangan kompleks; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 10 dan menjadi batas jujur keluarga pecahan parsial.",
        "Memaksakan penguraian pada penyebut yang tidak dapat difaktorkan, sehingga hasilnya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 penyebut tak "
        "terfaktorkan.",
    ),
)
