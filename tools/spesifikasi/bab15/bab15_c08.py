# -*- coding: utf-8 -*-
"""bab15_c08.py — Bab 8 Buku 15: Kerucut dan Irisan Koniknya."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 kerucut."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 penampang kerucut."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 luas penampang."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 irisan konik."
S_05 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 kerucut elips."
S_06 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kerucut tergeser."

BAB = bab(
    "Kerucut dan Irisan Koniknya",
    "Bab ini membaca kerucut sebagai permukaan yang penampang mendatarnya berupa lingkaran dengan jari-jari yang "
    "membesar sebanding ketinggian. Pembaca berlatih menghitung jari-jari dan luas penampang pada ketinggian tertentu.",
    "Tanpa pembahasan kerucut terpancung oleh bidang miring dan tanpa perhitungan volume kerucut; volume menjadi "
    "bahan Buku 20.",
    s(
        "Persamaan kerucut dan titik puncaknya",
        "Pembaca mampu mengenali persamaan kerucut, lalu menentukan titik puncaknya pada ruang.",
        [
            "Bentuk z² = x² + y² sebagai kerucut",
            "Titik puncak pada tempat ketiga kuadrat nol",
            "Contoh z² = x² + y² dengan puncak di titik asal",
        ],
        "Persamaan kerucut memuat satu kuadrat yang sama dengan jumlah dua kuadrat lainnya. Titik puncaknya adalah "
        "titik tempat seluruh kuadrat bernilai nol.",
        "Pertama periksa bentuk persamaannya, lalu cari titik yang membuat semua kuadrat nol, kemudian tentukan arah "
        "bukanya, misalnya z² = x² + y² berpuncak di (0, 0, 0) dan membuka ke dua arah sumbu z.",
        "Contoh: z² = x² + y² berpuncak di titik asal dan membuka ke atas serta ke bawah. Latihan: tentukan puncak "
        "kerucut (z − 2)² = x² + y².",
        "Pembahasan tidak membahas kerucut dengan sumbu miring; sumbu seluruh kerucut di sini sejajar sumbu koordinat.",
        "Subbab ini memakai silinder Bab 7 dan penampang potong Bab 6.",
        "Menganggap kerucut hanya memiliki satu arah bukaan, padahal persamaan kuadrat memberi dua arah.",
        S_01,
    ),
    s(
        "Penampang mendatar dan jari-jari pada ketinggian tertentu",
        "Pembaca mampu menentukan jari-jari penampang mendatar kerucut pada ketinggian tertentu, lalu memeriksanya "
        "dengan titik pada kerucut.",
        [
            "Potongan z = c yang memberi x² + y² = c²",
            "Jari-jari sebagai nilai mutlak ketinggian",
            "Contoh z² = x² + y² pada z = 4 dengan jari-jari 4",
        ],
        "Memotong kerucut dengan bidang z = c memberi lingkaran berjari-jari |c|. Jari-jari itu membesar sebanding "
        "ketinggian, sehingga bentuk kerucutnya melebar ke atas dan ke bawah.",
        "Pertama tetapkan ketinggian c, lalu susun persamaan lingkaran potongnya, kemudian tarik akarnya, misalnya "
        "z = 4 memberi x² + y² = 16 dengan jari-jari 4.",
        "Contoh: z² = x² + y² pada z = 4 memberi lingkaran x² + y² = 16 berjari-jari 4, sedangkan pada z = −2 memberi "
        "jari-jari 2. Latihan: tentukan jari-jari penampang z² = x² + y² pada z = 5.",
        "Pembahasan tidak membahas luas daerah di antara dua penampang; luas seperti itu memerlukan integral lipat pada "
        "Buku 19.",
        "Subbab ini memakai Subbab A dan penampang mendatar Bab 6.",
        "Menuliskan jari-jari sebagai c² karena lupa menarik akar setelah memotong.",
        S_02,
    ),
    s(
        "Menghitung luas penampang kerucut",
        "Pembaca mampu menghitung luas penampang mendatar kerucut pada ketinggian tertentu, lalu menyatakan hasilnya "
        "dalam satuan luas.",
        [
            "Luas lingkaran sebagai πr²",
            "Hubungan luas terhadap ketinggian",
            "Contoh luas penampang z = 4 pada z² = x² + y²",
        ],
        "Luas penampang mendatar kerucut adalah luas lingkaran berjari-jari |c|, yaitu πc². Luas itu membesar sebanding "
        "kuadrat ketinggian.",
        "Pertama tentukan jari-jari penampang, lalu terapkan rumus luas lingkaran, kemudian tuliskan hasilnya, misalnya "
        "jari-jari 4 memberi luas 16π.",
        "Contoh: penampang z² = x² + y² pada z = 4 berjari-jari 4 sehingga luasnya 16π ≈ 50,27, sedangkan pada z = 3 "
        "luasnya 9π. Latihan: hitung luas penampang kerucut yang sama pada z = 6.",
        "Pembahasan tidak membahas luas permukaan kerucut; luas selimut memerlukan integral permukaan pada Buku 20.",
        "Subbab ini memakai Subbab B dan luas lingkaran Buku 01 Bab 9.",
        "Memakai jari-jari kuadrat pada rumus luas, sehingga hasilnya menjadi pangkat empat.",
        S_03,
    ),
    s(
        "Irisan konik: lingkaran, elips, parabola, dan hiperbola",
        "Pembaca mampu menyebutkan jenis irisan konik yang mungkin muncul dari pemotongan kerucut, lalu mengaitkannya "
        "dengan persamaan potongnya.",
        [
            "Potongan mendatar yang memberi lingkaran",
            "Potongan miring yang memberi elips atau parabola",
            "Potongan tegak yang memberi hiperbola",
        ],
        "Irisan kerucut oleh bidang dapat berupa lingkaran, elips, parabola, atau hiperbola, bergantung pada sudut "
        "bidang pemotongnya. Keempat bentuk itu disebut irisan konik.",
        "Pertama perhatikan arah bidang pemotong, lalu susun persamaan potongnya, kemudian cocokkan dengan bentuk "
        "koniknya, misalnya potongan mendatar memberi lingkaran dan potongan tegak memberi hiperbola.",
        "Contoh: z² = x² + y² dipotong z = 3 memberi lingkaran, dipotong x = 0 memberi dua garis z = ±y, dan dipotong "
        "z = x + 1 memberi hiperbola. Latihan: sebutkan bentuk potongan z² = x² + y² oleh bidang y = 0.",
        "Pembahasan tidak menurunkan persamaan umum irisan konik dengan rotasi sumbu; pembahasan dibatasi pada "
        "potongan sejajar dan miring sederhana.",
        "Subbab ini memakai Subbab B dan elips serta hiperbola Buku 01 Bab 9.",
        "Menyimpulkan jenis konik dari gambar potongan tanpa memeriksa persamaannya.",
        S_04,
    ),
    s(
        "Kerucut elips dan perbandingan jari-jari",
        "Pembaca mampu membedakan kerucut lingkaran dari kerucut elips, lalu membandingkan jari-jari penampangnya pada "
        "dua arah.",
        [
            "Koefisien berbeda pada kerucut elips",
            "Dua jari-jari berbeda pada satu penampang",
            "Contoh z² = x² + 4y²",
        ],
        "Kerucut elips muncul bila koefisien dua kuadrat pada ruas kanan berbeda. Penampang mendatarnya berupa elips "
        "dengan dua jari-jari berbeda, sehingga bentuk kerucutnya memipih pada satu arah.",
        "Pertama bandingkan koefisien ruas kanan, lalu tentukan kedua jari-jari penampangnya, kemudian bandingkan, "
        "misalnya z² = x² + 4y² pada z = 4 memberi setengah sumbu 4 dan 2.",
        "Contoh: z² = x² + 4y² dipotong z = 4 memberi elips dengan setengah sumbu 4 pada arah x dan 2 pada arah y. "
        "Latihan: tentukan kedua setengah sumbu penampang z² = 9x² + y² pada z = 3.",
        "Pembahasan tidak membahas kerucut dengan penampang yang berputar; rotasi sumbu dibahas pada Buku 22.",
        "Subbab ini memakai Subbab B dan silinder elips Bab 7.",
        "Menganggap kedua jari-jari penampang sama karena persamaannya masih tampak simetris.",
        S_05,
    ),
    s(
        "Kasus batas: kerucut dengan puncak tergeser",
        "Pembaca mampu menangani kerucut yang puncaknya tidak di titik asal, lalu menentukan persamaan penampangnya.",
        [
            "Pergeseran puncak pada bentuk kuadrat lengkap",
            "Pelengkapan kuadrat sebelum membaca puncak",
            "Contoh (z − 2)² = x² + y²",
        ],
        "Kerucut yang puncaknya tergeser tetap berbentuk kuadrat, tetapi titik puncaknya dibaca dari bentuk kuadrat "
        "lengkap. Pelengkapan kuadrat dipakai lebih dahulu sebelum penampang dihitung.",
        "Pertama lengkapkan kuadrat pada peubah yang tergeser, lalu baca titik puncaknya, kemudian potong pada "
        "ketinggian tertentu, misalnya (z − 2)² = x² + y² berpuncak di (0, 0, 2).",
        "Contoh: (z − 2)² = x² + y² berpuncak di (0, 0, 2) dan pada z = 5 memberi lingkaran berjari-jari 3. Latihan: "
        "tentukan puncak kerucut (z + 1)² = x² + y².",
        "Pembahasan tidak membahas kerucut yang diputar terhadap sumbu miring; bentuk itu memerlukan matriks rotasi.",
        "Subbab ini memakai Subbab A sampai E dan pelengkapan kuadrat Bab 2.",
        "Membaca puncak dari tanda di dalam kurung tanpa membalik tandanya.",
        S_06,
    ),
)
