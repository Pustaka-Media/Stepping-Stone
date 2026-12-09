# -*- coding: utf-8 -*-
"""bab15_c11.py — Bab 11 Buku 15: Perpotongan Dua Permukaan dan Kurva Batasnya."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 perpotongan permukaan."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kurva perpotongan."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 kurva dalam ruang."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 substitusi dua persamaan permukaan."
S_05 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 membaca kurva perpotongan."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 perpotongan tanpa titik."

BAB = bab(
    "Perpotongan Dua Permukaan dan Kurva Batasnya",
    "Bab ini menentukan himpunan titik yang terletak pada dua permukaan sekaligus. Hasilnya berupa kurva ruang atau "
    "kumpulan titik, dan pembaca berlatih membacanya dari dua persamaan yang digabungkan.",
    "Tanpa pembahasan panjang busur dan kelengkungan kurva ruang; keduanya memerlukan turunan dan menjadi bahan "
    "Buku 16 serta Buku 22.",
    s(
        "Perpotongan sebagai himpunan titik bersama",
        "Pembaca mampu menjelaskan perpotongan dua permukaan sebagai himpunan titik yang memenuhi kedua persamaan, lalu "
        "menyebutkan bentuk hasilnya.",
        [
            "Titik bersama sebagai penyelesaian dua persamaan",
            "Hasil berupa kurva, titik, atau himpunan kosong",
            "Contoh bola x² + y² + z² = 9 dan bidang z = 1",
        ],
        "Perpotongan dua permukaan adalah himpunan titik yang memenuhi kedua persamaannya sekaligus. Hasilnya dapat "
        "berupa kurva ruang, beberapa titik, atau himpunan kosong.",
        "Pertama tulis kedua persamaan, lalu gabungkan dengan substitusi, kemudian tentukan bentuk hasilnya, misalnya "
        "bola dan bidang datar berpotongan pada satu lingkaran.",
        "Contoh: bola x² + y² + z² = 9 dan bidang z = 1 berpotongan pada lingkaran x² + y² = 8. Latihan: sebutkan bentuk "
        "perpotongan bola x² + y² + z² = 4 dan bidang z = 3.",
        "Pembahasan tidak membahas perpotongan tiga permukaan; tiga persamaan menghasilkan titik dan dibahas pada "
        "Buku 22.",
        "Subbab ini memakai persamaan bola Bab 2 dan penampang potong Bab 6.",
        "Menyebut perpotongan dua permukaan sebagai bidang, padahal hasilnya umumnya kurva ruang.",
        S_01,
    ),
    s(
        "Perpotongan bola dengan bidang datar",
        "Pembaca mampu menentukan jari-jari lingkaran perpotongan bola dengan bidang datar, lalu memeriksanya dengan "
        "jarak pusat ke bidang.",
        [
            "Jari-jari lingkaran potong sebagai akar selisih kuadrat",
            "Hubungan jari-jari potong dengan jarak pusat",
            "Contoh bola berjari-jari 5 dipotong bidang berjarak 3 dari pusat",
        ],
        "Bola berjari-jari R yang dipotong bidang berjarak d dari pusatnya memberi lingkaran berjari-jari √(R² − d²). "
        "Jari-jari itu mengecil saat bidang mendekati tepi bola.",
        "Pertama tentukan jarak pusat ke bidang, lalu hitung akar selisih kuadratnya, kemudian tuliskan lingkarannya, "
        "misalnya R = 5 dan d = 3 memberi jari-jari 4.",
        "Contoh: bola berjari-jari 5 yang dipotong bidang berjarak 3 dari pusatnya memberi lingkaran berjari-jari 4. "
        "Latihan: tentukan jari-jari potong bola berjari-jari 5 oleh bidang berjarak 4 dari pusat.",
        "Pembahasan tidak membahas luas permukaan bagian bola yang terpotong; luas itu memerlukan integral permukaan.",
        "Subbab ini memakai Subbab A dan jarak titik ke bidang Bab 14.",
        "Mengurangkan jarak dari jari-jari secara langsung, padahal hubungannya melalui kuadrat.",
        S_02,
    ),
    s(
        "Perpotongan dua silinder",
        "Pembaca mampu menentukan perpotongan dua silinder tegak lurus, lalu menyebutkan bentuk kurvanya.",
        [
            "Dua persamaan silinder tanpa peubah yang sama",
            "Kurva perpotongan sebagai himpunan titik",
            "Contoh x² + y² = 1 dan x² + z² = 1",
        ],
        "Perpotongan dua silinder menghasilkan kurva ruang yang memenuhi kedua persamaan silinder itu. Kurva tersebut "
        "umumnya tidak terletak pada satu bidang.",
        "Pertama tulis kedua persamaan silinder, lalu gabungkan keduanya, kemudian tentukan titik-titik bersamanya, "
        "misalnya x² + y² = 1 dan x² + z² = 1 memberi y² = z².",
        "Contoh: x² + y² = 1 dan x² + z² = 1 berpotongan pada kurva dengan y = ±z dan x² + y² = 1, yang memuat titik "
        "(1, 0, 0) dan (0, 1, 1). Latihan: periksa apakah (0, 1, −1) terletak pada kedua silinder itu.",
        "Pembahasan tidak menghitung panjang kurva perpotongan; panjang busur memerlukan integral yang dibahas pada "
        "Buku 22.",
        "Subbab ini memakai silinder Bab 7 dan Subbab A.",
        "Menganggap perpotongan dua silinder berupa elips datar, padahal kurvanya melengkung di ruang.",
        S_03,
    ),
    s(
        "Substitusi dua persamaan menjadi satu kurva",
        "Pembaca mampu menyusun satu persamaan kurva perpotongan dengan substitusi, lalu menyatakan peubah bebasnya.",
        [
            "Pemilihan peubah bebas",
            "Penyusunan dua persamaan yang menyatakan kurva",
            "Contoh paraboloid z = x² + y² dan bidang z = 4",
        ],
        "Substitusi satu persamaan ke persamaan lain menghasilkan satu persamaan pada bidang potong. Persamaan itu "
        "bersama bidang asalnya menyatakan kurva perpotongan.",
        "Pertama pilih peubah yang paling mudah dieliminasi, lalu substitusikan, kemudian tulis pasangan persamaannya, "
        "misalnya z = 4 pada z = x² + y² memberi x² + y² = 4.",
        "Contoh: paraboloid z = x² + y² dan bidang z = 4 berpotongan pada lingkaran x² + y² = 4 di bidang z = 4. "
        "Latihan: tentukan kurva perpotongan z = x² + y² dan z = 9.",
        "Pembahasan tidak membahas parameterisasi kurva ruang; parameterisasi menjadi bahan Buku 22.",
        "Subbab ini memakai Subbab A sampai C dan substitusi Buku 01 Bab 6.",
        "Menuliskan hasil substitusi sebagai satu persamaan saja tanpa menyebut bidang tempatnya, sehingga kurvanya "
        "tidak jelas.",
        S_04,
    ),
    s(
        "Membaca perpotongan pada gambar",
        "Pembaca mampu membaca gambar perpotongan dua permukaan sebagai kurva bersama, lalu memeriksa apakah satu titik "
        "pada gambar benar terletak di kurva itu.",
        [
            "Kurva gambar sebagai himpunan titik bersama",
            "Pemeriksaan titik pada kurva dengan dua persamaan",
            "Contoh titik (1, 0, 1) pada dua silinder",
        ],
        "Pada gambar, kurva perpotongan tampak sebagai garis tempat kedua permukaan bertemu. Pemeriksaan titik "
        "dilakukan dengan memasukkan titik itu ke kedua persamaan asalnya.",
        "Pertama pilih satu titik pada kurva gambar, lalu masukkan ke kedua persamaan, kemudian periksa apakah keduanya "
        "dipenuhi, misalnya (1, 0, 1) memenuhi x² + y² = 1 dan x² + z² = 1.",
        "Contoh: titik (1, 0, 1) terletak pada kurva perpotongan x² + y² = 1 dan x² + z² = 1, sedangkan (1, 1, 1) tidak. "
        "Latihan: periksa apakah (0, 1, 1) terletak pada kurva itu.",
        "Pembahasan tidak membahas gambar tiga dimensi yang diproyeksikan; seluruh pembacaan memakai pemeriksaan "
        "persamaan.",
        "Subbab ini memakai Subbab A dan C serta pemeriksaan titik Bab 7.",
        "Membaca gambar proyeksi lalu menyimpulkan letak titik tanpa memeriksa persamaannya.",
        S_05,
    ),
    s(
        "Kasus batas: permukaan yang tidak berpotongan",
        "Pembaca mampu menentukan bahwa dua permukaan tidak berpotongan, lalu menjelaskan sebabnya dari persamaan "
        "hasil substitusi.",
        [
            "Persamaan hasil substitusi yang tidak berpenyelesaian",
            "Contoh dua bola berjarak lebih besar daripada jumlah jari-jarinya",
            "Contoh bidang di luar jangkauan bola",
        ],
        "Dua permukaan tidak berpotongan bila persamaan hasil substitusinya tidak berpenyelesaian pada bilangan real. "
        "Penyebabnya dibaca dari tanda ruas kanan atau dari nilai mutlak yang terlalu besar.",
        "Pertama substitusikan satu persamaan ke persamaan lain, lalu periksa tandanya, kemudian simpulkan, misalnya "
        "bidang z = 4 pada bola berjari-jari 3 memberi ruas kanan negatif.",
        "Contoh: bola x² + y² + z² = 9 dan bidang z = 4 tidak berpotongan karena memberi x² + y² = −7. Latihan: tentukan "
        "apakah x² + y² + z² = 1 dan z = 2 berpotongan.",
        "Pembahasan tidak membahas perpotongan pada bilangan kompleks; seluruh permukaan dibaca pada ruang real.",
        "Subbab ini memakai Subbab A dan kasus batas bola Bab 2.",
        "Menuliskan lingkaran berjari-jari imaginer sebagai hasil perpotongan, padahal himpunannya kosong.",
        S_06,
    ),
)
