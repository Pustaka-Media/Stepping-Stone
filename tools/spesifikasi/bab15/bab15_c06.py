# -*- coding: utf-8 -*-
"""bab15_c06.py — Bab 6 Buku 15: Penampang Potong untuk Membaca Permukaan."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Penampang Potong untuk Membaca Permukaan",
    "Bab ini memakai penampang potong sebagai alat utama membaca bentuk permukaan. Dengan memotong pada arah yang "
    "tepat, bentuk yang tampak rumit dapat diterjemahkan menjadi kurva bidang yang sudah dikenal.",
    "Tanpa pembahasan permukaan yang memerlukan koordinat silinder atau bola; kedua sistem itu dibangun pada Buku 19.",
    s(
        "Membaca bentuk dari potongan pada sumbu utama",
        "Pembaca mampu memotong permukaan dengan bidang sejajar sumbu utama, lalu menyebutkan jenis kurva potongannya.",
        [
            "Potongan z = c yang menghasilkan kurva level",
            "Potongan x = 0 dan y = 0 yang menghasilkan kurva arah",
            "Contoh z = x² + y² yang dipotong pada tiga arah",
        ],
        "Penampang potong permukaan dengan bidang sejajar koordinat menghasilkan kurva yang lebih sederhana. Potongan "
        "pada ketiga arah bersama-sama menentukan bentuk permukaannya.",
        "Pertama pilih arah potongan yang paling sederhana, lalu susun persamaan kurvanya, kemudian tentukan jenisnya, "
        "misalnya z = x² + y² dipotong z = 4 memberi lingkaran x² + y² = 4.",
        "Contoh: z = x² + y² dipotong z = 4 memberi lingkaran berjari-jari 2, sedangkan dipotong x = 0 memberi "
        "parabola z = y². Latihan: potong z = 9 − x² − y² dengan z = 5 dan sebutkan kurvanya.",
        "Pembahasan tidak membahas potongan miring sebagai jalan pintas; potongan miring hanya dipakai bila arah "
        "utamanya sudah dipahami.",
        "Subbab ini memakai grafik permukaan Bab 5 dan lingkaran Buku 01 Bab 9.",
        "Menganggap setiap potongan datar sebagai garis lurus sehingga bentuk lengkungnya terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 penampang potong.",
    ),
    s(
        "Penampang mendatar dan urutan lingkaran",
        "Pembaca mampu menyusun urutan lingkaran penampang mendatar, lalu menentukan bentuk permukaan dari perubahan "
        "jari-jarinya.",
        [
            "Jari-jari lingkaran potong sebagai fungsi ketinggian",
            "Jari-jari yang membesar, mengecil, atau tetap",
            "Contoh z = x² + y² dengan jari-jari √z",
        ],
        "Penampang mendatar pada ketinggian z = c memberi lingkaran berjari-jari yang bergantung pada c. Perubahan "
        "jari-jari itu menentukan apakah permukaannya melebar, menyempit, atau berbentuk tabung.",
        "Pertama potong pada ketinggian umum z = c, lalu susun jari-jarinya sebagai fungsi c, kemudian bandingkan "
        "beberapa nilai c, misalnya z = x² + y² memberi jari-jari √c.",
        "Contoh: z = x² + y² memberi jari-jari 1 pada z = 1 dan 2 pada z = 4, sedangkan z = 9 − x² − y² memberi "
        "jari-jari 2 pada z = 5 dan 0 pada z = 9. Latihan: susun urutan jari-jari z = x² + y² untuk z = 1, 4, 9.",
        "Pembahasan tidak membahas permukaan yang penampang mendatarnya elips; bentuk itu baru dibaca pada Bab 8 dan 9.",
        "Subbab ini memakai Subbab A dan kurva level Bab 4.",
        "Menuliskan jari-jari sama dengan ketinggian tanpa menarik akar, sehingga urutannya keliru.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 penampang mendatar.",
    ),
    s(
        "Penampang tegak dan arah bukaan",
        "Pembaca mampu menentukan arah bukaan permukaan dari penampang tegaknya, lalu menyatakan arah itu dalam "
        "kalimat.",
        [
            "Parabola yang membuka ke atas atau ke bawah",
            "Arah bukaan dari tanda koefisien kuadrat",
            "Contoh z = 4 − x² yang membuka ke bawah",
        ],
        "Penampang tegak permukaan berbentuk parabola pada umumnya. Tanda koefisien kuadratnya menentukan arah bukaan, "
        "yaitu ke atas bila positif dan ke bawah bila negatif.",
        "Pertama potong dengan bidang tegak, lalu tulis koefisien kuadratnya, kemudian tentukan arah bukaannya, "
        "misalnya z = 4 − x² membuka ke bawah dengan puncak di (0, 0, 4).",
        "Contoh: z = 4 − x² membuka ke bawah dengan puncak (0, 0, 4), sedangkan z = x² + 1 membuka ke atas dengan "
        "puncak (0, 0, 1). Latihan: tentukan arah bukaan z = y² − 2.",
        "Pembahasan tidak membahas penampang berbentuk hiperbola; bentuk itu menjadi bahan Bab 9.",
        "Subbab ini memakai Subbab A dan parabola Buku 01 Bab 9.",
        "Menyimpulkan arah bukaan dari gambar potongan tanpa memeriksa tanda koefisiennya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 arah bukaan.",
    ),
    s(
        "Membedakan dua permukaan dari penampangnya",
        "Pembaca mampu membedakan dua permukaan yang mirip dengan membandingkan penampang pada arah yang sama.",
        [
            "Perbandingan penampang mendatar dua permukaan",
            "Perbedaan yang hanya tampak pada satu arah potongan",
            "Contoh z = x² + y² dan z = x² + 4y²",
        ],
        "Dua permukaan yang tampak mirip dapat dibedakan dari penampangnya pada arah yang sama. Perbedaan koefisien "
        "pada satu peubah membuat penampang mendatarnya berubah dari lingkaran menjadi elips.",
        "Pertama potong kedua permukaan pada ketinggian yang sama, lalu bandingkan bentuk kurvanya, kemudian simpulkan "
        "perbedaannya, misalnya x² + y² memberi lingkaran dan x² + 4y² memberi elips.",
        "Contoh: z = x² + y² memiliki penampang mendatar berupa lingkaran, sedangkan z = x² + 4y² memiliki penampang "
        "berupa elips dengan sumbu y lebih pendek. Latihan: bandingkan penampang z = x² + y² dan z = 4x² + 4y².",
        "Pembahasan tidak mengklasifikasikan permukaan secara formal; klasifikasi kuadrik menjadi bahan Bab 10.",
        "Subbab ini memakai Subbab A dan B serta elips Buku 01 Bab 9.",
        "Menyimpulkan dua permukaan sama karena penampang pada satu arah kebetulan berbentuk sama.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 membandingkan penampang.",
    ),
    s(
        "Penampang miring dan batas keberlakuannya",
        "Pembaca mampu memakai penampang miring secara terbatas, lalu menyebutkan kapan potongan itu justru "
        "mempersulit pembacaan.",
        [
            "Potongan dengan bidang x + y = c",
            "Kurva potong yang lebih rumit daripada potongan utama",
            "Contoh z = x² + y² yang dipotong x + y = 1",
        ],
        "Penampang miring kadang memperlihatkan ciri yang tidak tampak pada potongan utama, tetapi sering menghasilkan "
        "kurva yang lebih rumit. Potongan miring dipakai hanya bila potongan utama belum cukup.",
        "Pertama pilih bidang miring yang sederhana, lalu susun kurva potongnya dengan mengganti satu peubah, kemudian "
        "nilai apakah kurvanya lebih mudah dibaca, misalnya x + y = 1 memberi z = x² + (1 − x)².",
        "Contoh: z = x² + y² dipotong x + y = 1 memberi z = 2x² − 2x + 1 yang tetap parabola. Latihan: potong "
        "z = x² + y² dengan x + y = 0 dan sederhanakan hasilnya.",
        "Pembahasan tidak memakai penampang miring untuk menghitung luas irisan; luas irisan memerlukan integral lipat "
        "pada Buku 19.",
        "Subbab ini memakai Subbab A sampai D dan menjadi batas pemakaian penampang.",
        "Memakai penampang miring lebih dahulu sehingga kurvanya rumit dan kekeliruan hitung lebih sukar dilacak.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 penampang miring.",
    ),
    s(
        "Kasus batas: penampang kosong dan penampang satu titik",
        "Pembaca mampu menangani penampang yang kosong atau hanya berisi satu titik, lalu menjelaskan artinya bagi "
        "permukaan.",
        [
            "Penampang kosong di luar jangkauan ketinggian",
            "Penampang satu titik pada puncak atau dasar",
            "Contoh z = 9 − x² − y² pada z = 9 dan z = 12",
        ],
        "Penampang kosong berarti permukaan tidak mencapai ketinggian itu, sedangkan penampang satu titik menandakan "
        "puncak atau dasar permukaan. Kedua keadaan itu dipakai memeriksa jangkauan ketinggian permukaan.",
        "Pertama tentukan jangkauan ketinggian permukaan, lalu potong pada ketinggian di dalam dan di luar jangkauan, "
        "kemudian bandingkan hasilnya, misalnya 9 − x² − y² berjangkauan z ≤ 9.",
        "Contoh: z = 9 − x² − y² memberi satu titik pada z = 9 dan penampang kosong pada z = 12. Latihan: tentukan "
        "penampang z = x² + y² pada z = 0 dan z = −1.",
        "Pembahasan tidak membahas penampang pada ketinggian tak hingga; seluruh potongan diambil pada ketinggian "
        "berhingga.",
        "Subbab ini memakai Subbab B dan menutup rangkaian penampang potong.",
        "Menganggap penampang kosong sebagai kekeliruan hitung, padahal permukaannya memang tidak mencapai ketinggian "
        "itu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 penampang kosong.",
    ),
)
