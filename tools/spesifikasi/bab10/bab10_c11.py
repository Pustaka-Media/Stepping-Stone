# -*- coding: utf-8 -*-
"""bab10_c11.py — Bab 11 Buku 10: Simetri, Fungsi Ganjil-Genap, dan Integran Bernilai Mutlak."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Simetri, Fungsi Ganjil-Genap, dan Integran Bernilai Mutlak",
    "Bab ini memakai simetri untuk memotong pekerjaan, lalu menangani nilai mutlak yang menghapus sifat simetri. "
    "Keduanya menuntut pembacaan bentuk integran lebih dahulu.",
    s(
        "Fungsi ganjil pada selang simetris",
        "Pembaca mampu mengenali integran ganjil dan selang simetris, lalu menyimpulkan integralnya nol tanpa "
        "menghitung antiturunannya.",
        [
            "Ciri fungsi ganjil: f(−x) = −f(x)",
            "Selang simetris terhadap nol",
            "Contoh ∫₋₂² x³ dx dan ∫₋π^π sin x dx",
        ],
        "Fungsi ganjil memiliki nilai berlawanan tanda pada titik yang berseberangan terhadap nol. Pada selang "
        "simetris, bagian positif dan negatifnya saling menghapus sehingga integralnya nol.",
        "Pertama periksa paritas fungsinya, lalu periksa keseimbangan selangnya, kemudian simpulkan hasilnya, misalnya "
        "x³ pada [−2, 2].",
        "Contoh: ∫₋₂² x³ dx = 0 dan ∫₋π^π sin x dx = 0. Latihan: hitung ∫₋₃³ x⁵ dx tanpa antiturunan.",
        "Pembahasan tidak membahas fungsi yang ganjil hanya pada sebagian selang; fungsi semacam itu tidak memenuhi "
        "syarat simetri.",
        "Subbab ini memakai Bab 4 Subbab C dan menjadi pola bagi Subbab B.",
        "Memakai sifat ganjil pada selang tidak simetris, sehingga hasil nolnya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 integran ganjil.",
    ),
    s(
        "Fungsi genap dan penggandaan separuh selang",
        "Pembaca mampu memakai sifat fungsi genap untuk menghitung integral pada selang simetris sebagai dua kali "
        "integral pada separuh selang.",
        [
            "Ciri fungsi genap: f(−x) = f(x)",
            "Penggandaan integral pada [0, a]",
            "Contoh ∫₋₁¹ x² dx dan ∫₋₂² cos x dx",
        ],
        "Fungsi genap memiliki nilai sama pada titik yang berseberangan, sehingga kedua separuh selang memberi "
        "sumbangan sama. Integralnya cukup dihitung pada separuh selang lalu digandakan.",
        "Pertama periksa paritasnya, lalu hitung integral pada separuh selang, kemudian gandakan hasilnya, misalnya x² "
        "pada [−1, 1].",
        "Contoh: ∫₋₁¹ x² dx = 2∫₀¹ x² dx = 2/3. Latihan: hitung ∫₋₂² x⁴ dx dengan cara ini.",
        "Pembahasan tidak membahas fungsi yang bukan ganjil maupun genap; fungsi semacam itu dihitung langsung.",
        "Subbab ini memakai Subbab A dan menjadi pola penghematan kerja.",
        "Menggandakan integral pada selang sembarang, padahal sifat itu hanya berlaku pada selang simetris.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 integran genap.",
    ),
    s(
        "Nilai mutlak yang menghapus simetri",
        "Pembaca mampu menentukan kapan nilai mutlak membatalkan sifat ganjil, lalu memilih cara penanganan yang "
        "tepat.",
        [
            "|f| menjadi genap bila f ganjil",
            "Akibat: integral |f| pada selang simetris tidak nol",
            "Contoh |x³| dan |sin x|",
        ],
        "Nilai mutlak mengubah tanda negatif menjadi positif, sehingga fungsi ganjil yang diberi nilai mutlak menjadi "
        "genap. Sifat ganjil tidak lagi dapat dipakai.",
        "Pertama buka nilai mutlaknya, lalu tentukan paritas bentuk hasilnya, kemudian hitung integralnya, misalnya "
        "|x³| pada [−1, 1].",
        "Contoh: ∫₋₁¹ x³ dx = 0, tetapi ∫₋₁¹ |x³| dx = 1/2. Latihan: hitung ∫₋π^π |sin x| dx.",
        "Pembahasan tidak membahas nilai mutlak yang membungkus fungsi bertanda campuran; fungsi semacam itu dipecah "
        "lebih dahulu.",
        "Subbab ini memakai Subbab A dan Buku 09 Bab 12.",
        "Menyimpulkan integral nol karena integrannya ganjil, padahal nilai mutlaknya membuatnya genap.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.3 nilai mutlak pada integral tentu.",
    ),
    s(
        "Memakai simetri untuk memeriksa hasil",
        "Pembaca mampu memeriksa hasil integral dengan membandingkan nilai pada dua selang simetris, lalu menunjukkan "
        "ketidaksesuaian bila ada.",
        [
            "Pemeriksaan tanda hasil pada selang simetris",
            "Kesalahan yang tertangkap oleh pemeriksaan simetri",
            "Contoh pemeriksaan pada integran genap",
        ],
        "Simetri memberi pemeriksaan murah: integran genap harus memberi hasil positif pada selang simetris, sedangkan "
        "integran ganjil harus memberi nol. Hasil yang menyimpang menandakan kekeliruan.",
        "Pertama tentukan paritas integran, lalu tentukan nilai yang seharusnya, kemudian bandingkan dengan hasil "
        "hitung, misalnya x² harus positif.",
        "Contoh: hasil negatif untuk ∫₋₂² x² dx pasti salah karena integrannya genap dan positif. Latihan: periksa "
        "hasil ∫₋₁¹ (x³ + x) dx yang dilaporkan 1.",
        "Pembahasan tidak membahas pemeriksaan pada integran yang tidak simetris; integran semacam itu diperiksa "
        "melalui apitan pada Bab 5.",
        "Subbab ini memakai Subbab A sampai C dan menjadi pemeriksaan cepat.",
        "Melewatkan pemeriksaan tanda, sehingga hasil yang mustahil tetap dilaporkan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 pemeriksaan melalui simetri.",
    ),
    s(
        "Kasus batas: simetri terhadap titik selain nol",
        "Pembaca mampu menggeser peubah agar simetri terhadap titik lain dapat dipakai, lalu menghitung integralnya.",
        [
            "Penggeseran untuk memusatkan selang di nol",
            "Syarat simetri setelah penggeseran",
            "Contoh selang [2, 4] yang dipusatkan di x = 3",
        ],
        "Simetri dapat dipakai pada selang yang tidak berpusat di nol setelah peubahnya digeser. Setelah penggeseran, "
        "sifat ganjil dan genap berlaku seperti biasa.",
        "Pertama tentukan titik pusat selang, lalu geser peubahnya, kemudian periksa paritas bentuk hasilnya, misalnya "
        "selang [2, 4] dipusatkan di 3.",
        "Contoh: pada selang [2, 4], peubah u = x − 3 memusatkan selang menjadi [−1, 1]. Latihan: pusatkan selang "
        "[5, 9] dan tentukan peubah barunya.",
        "Pembahasan tidak membahas penggeseran yang mengubah bentuk integran secara rumit; bentuk semacam itu dihitung "
        "langsung.",
        "Subbab ini menutup Bab 11 dan menjadi latihan penggeseran.",
        "Memakai sifat simetri pada selang yang belum dipusatkan, sehingga kesimpulannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 simetri setelah "
        "penggeseran.",
    ),
)
