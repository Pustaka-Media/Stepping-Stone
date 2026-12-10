# -*- coding: utf-8 -*-
"""bab15_c03.py — Bab 3 Buku 15: Jarak, Titik Tengah, dan Bentuk Akar dalam Geometri Ruang."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Jarak, Titik Tengah, dan Bentuk Akar dalam Geometri Ruang",
    "Bab ini menghitung jarak dua titik dan titik tengah ruang yang melibatkan akar jumlah kuadrat tiga komponen. "
    "Tekanan utamanya adalah kebiasaan memeriksa hasil akar dan memilih bentuk jawaban yang paling ringkas.",
    "Tanpa rumus jarak titik ke garis dalam ruang dan tanpa jarak dua garis bersilangan; keduanya memerlukan "
    "perkalian silang yang dibangun pada Buku 22.",
    s(
        "Jarak dua titik dan penyederhanaan akarnya",
        "Pembaca mampu menghitung jarak dua titik ruang, lalu menyederhanakan akarnya ke bentuk paling ringkas.",
        [
            "Kuadrat selisih tiga koordinat sebagai satu jumlah",
            "Penyederhanaan akar dengan memisahkan faktor kuadrat",
            "Contoh jarak (1, 1, 1) ke (3, 4, 5) yang bernilai √29",
        ],
        "Jarak dua titik adalah akar jumlah kuadrat selisih ketiga koordinatnya. Akar itu disederhanakan dengan "
        "memisahkan faktor kuadrat sempurna, sama seperti penyederhanaan akar pada Buku 01 Bab 4.",
        "Pertama hitung selisih ketiga koordinat, lalu kuadratkan dan jumlahkan, kemudian tarik akarnya dan "
        "sederhanakan, misalnya selisih (2, 3, 4) memberi √29 yang tidak dapat disederhanakan lagi.",
        "Contoh: jarak (1, 1, 1) ke (3, 4, 5) adalah √(4 + 9 + 16) = √29 ≈ 5,39, sedangkan jarak (0, 0, 0) ke "
        "(1, 2, 2) adalah √9 = 3. Latihan: hitung jarak (2, 1, 0) ke (4, 4, 4) dan sederhanakan hasilnya.",
        "Pembahasan tidak membahas jarak titik ke kurva dalam ruang; bentuk itu memerlukan optimasi berkendala pada "
        "Buku 18.",
        "Subbab ini memakai rumus jarak Bab 1 Subbab C dan penyederhanaan akar Buku 01 Bab 4.",
        "Menjumlahkan selisih koordinat lalu mengkuadratkan jumlahnya, sehingga hasilnya berbeda dari jumlah kuadrat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 jarak ruang.",
    ),
    s(
        "Titik tengah dan pemeriksaan dengan jarak",
        "Pembaca mampu menentukan titik tengah ruas garis ruang, lalu memeriksa hasilnya dengan membandingkan dua "
        "jarak bagian.",
        [
            "Rata-rata tiga pasang koordinat",
            "Pemeriksaan kesamaan dua jarak bagian",
            "Contoh titik tengah (2, 0, 4) dan (6, 2, 8) yang bernilai (4, 1, 6)",
        ],
        "Titik tengah ruas garis ruang adalah rata-rata koordinat kedua ujungnya. Pemeriksaannya dilakukan dengan "
        "menghitung dua jarak bagian yang seharusnya sama.",
        "Pertama jumlahkan koordinat sejenis, lalu bagi dua, kemudian periksa dua jarak bagiannya, misalnya "
        "(2, 0, 4) dan (6, 2, 8) memberi (4, 1, 6) dengan dua jarak bagian √9 = 3.",
        "Contoh: titik tengah (2, 0, 4) dan (6, 2, 8) adalah (4, 1, 6) dengan jarak bagian √9 = 3 pada kedua sisi. "
        "Latihan: tentukan titik tengah (0, 0, 0) dan (4, 6, 8) beserta panjang ruasnya.",
        "Pembahasan tidak membahas titik pembagi dengan perbandingan m : n; bentuk itu hanya disebut sebagai "
        "perluasan dan tidak dilatih.",
        "Subbab ini memakai Subbab A dan titik tengah Bab 1 Subbab D.",
        "Membagi dengan tiga karena ada tiga koordinat, padahal pembaginya tetap dua untuk titik tengah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.1 titik tengah dan pemeriksaan jarak.",
    ),
    s(
        "Jarak titik ke titik asal dan permukaan bola",
        "Pembaca mampu menafsirkan jarak ke titik asal sebagai jari-jari bola, lalu menyusun persamaan permukaan "
        "berjarak tetap.",
        [
            "Jarak ke titik asal sebagai √(x² + y² + z²)",
            "Himpunan titik berjarak tetap dari titik asal sebagai bola",
            "Contoh permukaan berjarak 7 dari titik asal",
        ],
        "Jarak sembarang titik ke titik asal adalah √(x² + y² + z²). Himpunan titik yang jaraknya tetap terhadap titik "
        "asal membentuk bola berpusat di titik asal dengan jari-jari sebesar jarak itu.",
        "Pertama tulis jarak ke titik asal, lalu samakan dengan jari-jari, kemudian kuadratkan, misalnya jarak 7 "
        "memberi x² + y² + z² = 49.",
        "Contoh: himpunan titik berjarak 7 dari titik asal adalah x² + y² + z² = 49 dan memuat titik (2, 3, 6). "
        "Latihan: tuliskan persamaan permukaan berjarak 5 dari titik asal dan periksa titik (3, 4, 0).",
        "Pembahasan tidak membahas permukaan berjarak tetap dari dua titik berbeda; bentuk itu menjadi bidang bagi "
        "yang dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A dan persamaan bola Bab 1 Subbab E.",
        "Menuliskan jari-jari pada ruas kanan tanpa dikuadratkan, sehingga permukaannya bukan bola berjari-jari yang "
        "dimaksud.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 jarak ke titik asal.",
    ),
    s(
        "Bentuk akar pada jarak dan penaksiran hasilnya",
        "Pembaca mampu menaksir nilai jarak berbentuk akar sebelum menghitung tepat, lalu memakai taksiran itu "
        "memeriksa hasil.",
        [
            "Pengapitan akar oleh dua bilangan bulat berurutan",
            "Taksiran desimal satu tempat sebagai pemeriksa",
            "Contoh √29 yang terletak di antara 5 dan 6",
        ],
        "Nilai jarak berbentuk akar dapat ditaksir dengan mengapitnya di antara dua bilangan bulat berurutan. "
        "Taksiran itu dipakai memeriksa hasil hitung yang terlalu jauh dari pengapitnya.",
        "Pertama cari dua kuadrat sempurna yang mengapit bilangan di dalam akar, lalu tentukan pengapit akarnya, "
        "kemudian taksir desimalnya, misalnya 25 < 29 < 36 memberi 5 < √29 < 6.",
        "Contoh: √29 terletak di antara 5 dan 6 dengan taksiran 5,39, sedangkan √9 tepat 3 karena 9 kuadrat "
        "sempurna. Latihan: taksir jarak (1, 2, 2) ke (4, 6, 2) lalu hitung tepatnya.",
        "Pembahasan tidak memakai kalkulator sebagai alat utama; taksiran tangan dipakai lebih dahulu agar hasil "
        "kalkulator dapat diperiksa.",
        "Subbab ini memakai Subbab A dan penaksiran akar Buku 01 Bab 4.",
        "Menerima hasil akar yang berada di luar pengapitnya karena tidak memeriksa kisaran nilainya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 taksiran bentuk akar.",
    ),
    s(
        "Jarak pada bidang koordinat sebagai kasus khusus",
        "Pembaca mampu memperlakukan jarak bidang sebagai kasus khusus jarak ruang, lalu menjelaskan mengapa satu "
        "sukunya hilang.",
        [
            "Koordinat ketiga yang bernilai nol pada bidang xy",
            "Rumus jarak bidang sebagai pemendekan rumus ruang",
            "Contoh jarak (1, 2, 0) ke (4, 6, 0) yang bernilai 5",
        ],
        "Titik pada bidang xy memiliki koordinat z bernilai nol, sehingga suku ketiga pada rumus jarak ruang hilang. "
        "Rumus jarak bidang karena itu merupakan kasus khusus rumus ruang.",
        "Pertama pastikan kedua titik berada pada bidang yang sama, lalu pakai rumus ruang dengan satu suku nol, "
        "kemudian periksa hasilnya dengan rumus bidang, misalnya (1, 2, 0) dan (4, 6, 0) memberi 5.",
        "Contoh: jarak (1, 2, 0) ke (4, 6, 0) adalah √(9 + 16) = 5, sama dengan jarak bidangnya. Latihan: hitung "
        "jarak (2, 3, 5) ke (2, 6, 5) dan sebutkan bidang yang memuat kedua titik itu.",
        "Pembahasan tidak membahas jarak pada bidang miring seperti x + y + z = 1; bentuk itu memerlukan persamaan "
        "bidang dari Bab 13.",
        "Subbab ini memakai Subbab A dan jarak bidang Buku 01 Bab 8.",
        "Memakai rumus bidang dua suku untuk titik yang tidak sebidang, sehingga salah satu selisih koordinat "
        "terlewat.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.1 jarak bidang sebagai kasus khusus.",
    ),
    s(
        "Kasus batas: jarak nol dan jarak dengan akar tak sederhana",
        "Pembaca mampu menangani jarak nol dan jarak berbentuk akar yang tidak dapat disederhanakan, lalu menyatakan "
        "bentuk jawaban yang benar.",
        [
            "Jarak nol hanya terjadi bila kedua titik berimpit",
            "Bentuk akar tak sederhana ditulis sebagai akar tunggal",
            "Contoh jarak (1, 2, 3) ke titik yang sama",
        ],
        "Jarak dua titik bernilai nol hanya bila kedua titik berimpit. Akar yang tidak memuat faktor kuadrat "
        "sempurna dibiarkan dalam bentuk akar, dan bentuk desimalnya hanya ditulis sebagai taksiran.",
        "Pertama periksa apakah kedua titik berimpit, lalu sederhanakan akarnya, kemudian tuliskan hasil akhirnya, "
        "misalnya jarak titik dengan dirinya sendiri 0 dan jarak (1, 1, 1) ke (2, 3, 5) adalah √21.",
        "Contoh: jarak (1, 2, 3) ke titik yang sama adalah 0, sedangkan jarak (1, 1, 1) ke (2, 3, 5) adalah "
        "√(1 + 4 + 16) = √21 ≈ 4,58. Latihan: hitung jarak (1, 1, 1) ke (2, 2, 2) dan sederhanakan hasilnya.",
        "Pembahasan tidak membahas jarak bernilai negatif karena jarak selalu tak negatif; kemunculan nilai negatif "
        "pada hasil hitung selalu menandakan kekeliruan.",
        "Subbab ini memakai Subbab A dan D serta menutup rangkaian jarak.",
        "Membulatkan akar terlalu awal sehingga selisih hasil akhir melebihi ketelitian yang diminta.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 bentuk jawaban "
        "jarak.",
    ),
)
