# -*- coding: utf-8 -*-
"""bab15_c05.py — Bab 5 Buku 15: Grafik Fungsi Dua Peubah sebagai Permukaan Grafik."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Grafik Fungsi Dua Peubah sebagai Permukaan Grafik",
    "Bab ini menafsirkan himpunan titik (x, y, z) sebagai permukaan yang menjulang di atas bidang domainnya. Pembaca "
    "melatih membaca ketinggian permukaan dari rumusnya, bukan dari gambar yang sudah tersedia.",
    "Tanpa pembahasan bidang singgung dan turunan parsial; kemiringan permukaan di satu arah baru dihitung pada "
    "Buku 16.",
    s(
        "Dari rumus ke himpunan titik ruang",
        "Pembaca mampu menyusun himpunan titik ruang dari rumus fungsi dua peubah, lalu menyebutkan ketinggian "
        "permukaan pada beberapa titik domain.",
        [
            "Pasangan (x, y) sebagai masukan dan z = f(x, y) sebagai ketinggian",
            "Tabel ketinggian pada beberapa titik domain",
            "Contoh f(x, y) = x² + y² pada (0, 0), (1, 0), dan (1, 1)",
        ],
        "Grafik fungsi dua peubah adalah himpunan titik (x, y, f(x, y)) di ruang. Setiap pasangan pada domain memberi "
        "tepat satu ketinggian, sehingga permukaannya tidak pernah tegak.",
        "Pertama pilih beberapa pasangan (x, y), lalu hitung ketinggiannya, kemudian susun titik ruangnya, misalnya "
        "x² + y² memberi 0, 1, dan 2 pada tiga titik contoh.",
        "Contoh: f(x, y) = x² + y² bernilai 0 di (0, 0), 1 di (1, 0), dan 2 di (1, 1) sehingga titik ruangnya "
        "(0, 0, 0), (1, 0, 1), dan (1, 1, 2). Latihan: hitung f(x, y) = x + 2y pada (0, 0), (1, 0), dan (1, 1).",
        "Pembahasan tidak membahas permukaan yang diberikan sebagai persamaan implisit; bentuk itu dibaca dengan "
        "penampang potong pada Bab 6.",
        "Subbab ini memakai domain Bab 4 dan koordinat ruang Bab 1.",
        "Menukar peran z dengan salah satu peubah bebas, sehingga permukaannya digambar pada arah yang salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 grafik fungsi dua "
        "peubah.",
    ),
    s(
        "Membaca ketinggian dan lembah dari rumus",
        "Pembaca mampu menentukan titik terendah atau tertinggi sebuah permukaan dengan membaca bentuk rumusnya, lalu "
        "memeriksanya pada beberapa titik.",
        [
            "Bentuk kuadrat yang selalu tak negatif",
            "Titik nol sebagai titik terendah",
            "Contoh z = (x − 1)² + (y + 2)²",
        ],
        "Rumus yang berbentuk jumlah kuadrat selalu bernilai tak negatif dan mencapai nol hanya di satu titik. Titik "
        "itu menjadi titik terendah permukaan, dan ketinggian di sekitarnya naik ke segala arah.",
        "Pertama cari titik yang membuat semua kuadrat nol, lalu hitung ketinggian di titik itu, kemudian periksa satu "
        "titik di sekitarnya, misalnya (x − 1)² + (y + 2)² bernilai nol di (1, −2).",
        "Contoh: z = (x − 1)² + (y + 2)² mencapai 0 di (1, −2) dan bernilai 1 di (2, −2) serta 4 di (3, −2). "
        "Latihan: tentukan titik terendah z = (x + 3)² + (y − 1)² + 4.",
        "Pembahasan tidak memakai uji turunan untuk memastikan jenis titik ekstrem; uji itu baru muncul pada Buku 18.",
        "Subbab ini memakai Subbab A dan pelengkapan kuadrat Bab 2.",
        "Menyimpulkan titik terendah dari koefisien tanpa membalik tandanya, sehingga titiknya bergeser arah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 membaca ketinggian permukaan.",
    ),
    s(
        "Penampang sejajar bidang koordinat",
        "Pembaca mampu memotong permukaan dengan bidang sejajar bidang koordinat, lalu membaca bentuk potongannya.",
        [
            "Potongan dengan bidang y = c yang menghasilkan kurva pada arah x",
            "Potongan dengan bidang x = c yang menghasilkan kurva pada arah y",
            "Contoh z = x² + y² yang dipotong y = 1",
        ],
        "Memotong permukaan dengan bidang sejajar koordinat menghasilkan kurva bidang yang lebih mudah dibaca. "
        "Potongan pada arah x dan arah y bersama-sama memberi gambaran bentuk permukaannya.",
        "Pertama tetapkan nilai salah satu peubah, lalu susun rumus kurva potongannya, kemudian gambar kurva itu pada "
        "bidang potong, misalnya z = x² + y² dengan y = 1 memberi z = x² + 1.",
        "Contoh: z = x² + y² dipotong y = 1 memberi parabola z = x² + 1, sedangkan dipotong x = 0 memberi parabola "
        "z = y². Latihan: potong z = x² + y² dengan y = 2 dan sebutkan bentuk kurvanya.",
        "Pembahasan tidak membahas potongan dengan bidang miring; bentuk itu memerlukan perubahan koordinat pada "
        "Buku 20.",
        "Subbab ini memakai Subbab A dan parabola Buku 01 Bab 9.",
        "Memotong dengan bidang tegak lalu menganggap hasilnya garis lurus, padahal potongannya dapat melengkung.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 penampang potong.",
    ),
    s(
        "Permukaan yang tidak dapat digambar penuh",
        "Pembaca mampu mengenali fungsi dua peubah yang grafiknya tidak dapat digambar penuh, lalu memilih alat baca "
        "pengganti.",
        [
            "Permukaan dengan domain tak terbatas",
            "Pemakaian kurva level sebagai pengganti gambar",
            "Contoh z = x² − y² yang membuka ke dua arah",
        ],
        "Sebagian permukaan tidak dapat digambar penuh karena domainnya tak terbatas atau bentuknya berpelana. Untuk "
        "permukaan seperti itu, kurva level dan potongan dipakai sebagai alat baca pengganti.",
        "Pertama periksa apakah domainnya terbatas, lalu pilih potongan atau kurva level yang paling informatif, "
        "kemudian gambar bagian yang mewakili, misalnya z = x² − y² dibaca dari potongan x = 0 dan y = 0.",
        "Contoh: z = x² − y² naik pada arah x dan turun pada arah y, sehingga bentuknya seperti pelana dengan titik "
        "pelana di (0, 0, 0). Latihan: sebutkan dua potongan yang paling menjelaskan bentuk z = x² − y².",
        "Pembahasan tidak membahas klasifikasi titik pelana secara formal; klasifikasi itu memerlukan turunan kedua "
        "pada Buku 18.",
        "Subbab ini memakai Subbab B dan C serta kurva level Bab 4.",
        "Menggambar potongan pada dua arah lalu menyimpulkan bentuk permukaan tanpa memeriksa arah ketiga.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 permukaan yang sukar digambar.",
    ),
    s(
        "Nilai terbesar dan terkecil pada domain terbatas",
        "Pembaca mampu menentukan nilai terbesar dan terkecil sebuah permukaan pada domain terbatas dengan memeriksa "
        "batas dan titik dalamnya.",
        [
            "Pemeriksaan titik dalam domain",
            "Pemeriksaan batas domain sebagai kurva",
            "Contoh z = x + y pada cakram x² + y² ≤ 1",
        ],
        "Nilai terbesar dan terkecil pada domain terbatas dapat muncul di titik dalam maupun di batas domain. Kedua "
        "tempat itu harus diperiksa sebelum kesimpulan diambil.",
        "Pertama periksa titik-titik dalam yang mencurigakan, lalu periksa batasnya sebagai kurva satu peubah, kemudian "
        "bandingkan nilainya, misalnya x + y pada cakram satuan bernilai 0 di (0, 0) dan mencapai √2 di batasnya.",
        "Contoh: z = x + y pada cakram x² + y² ≤ 1 bernilai 0 di titik asal dan mencapai √2 ≈ 1,41 di batas. Latihan: "
        "tentukan nilai terbesar z = x pada cakram x² + y² ≤ 4.",
        "Pembahasan tidak memakai pengali Lagrange; kendala pada bab ini dibatasi pada batas yang dapat ditulis "
        "sebagai satu peubah.",
        "Subbab ini memakai Subbab A dan B serta menyiapkan Buku 18.",
        "Memeriksa titik dalam saja lalu menyimpulkan nilai terbesar, padahal nilai terbesar dapat muncul di batas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 nilai ekstrem pada "
        "domain terbatas.",
    ),
    s(
        "Kasus batas: permukaan dengan titik terisolasi dan permukaan datar",
        "Pembaca mampu membedakan permukaan yang memiliki titik terisolasi dari permukaan datar, lalu menyatakan ciri "
        "rumusnya.",
        [
            "Permukaan datar sebagai fungsi linear dua peubah",
            "Titik terisolasi pada permukaan yang hanya terdefinisi di satu titik",
            "Contoh z = 2x + 3y dan z = √(1 − x² − y²)",
        ],
        "Fungsi linear dua peubah menghasilkan permukaan datar, sedangkan fungsi yang domainnya terbatas menghasilkan "
        "permukaan terpotong. Permukaan dengan satu titik saja muncul bila domainnya hanya berisi satu titik.",
        "Pertama periksa derajat rumusnya, lalu periksa domainnya, kemudian tentukan ciri permukaannya, misalnya "
        "2x + 3y datar dan √(1 − x² − y²) berupa belahan bola.",
        "Contoh: z = 2x + 3y adalah bidang datar, sedangkan z = √(1 − x² − y²) adalah belahan atas bola berjari-jari "
        "1. Latihan: sebutkan bentuk permukaan z = 4 − x² − y² pada domain x² + y² ≤ 4.",
        "Pembahasan tidak membahas permukaan dengan tepi tajam sebagai akibat fungsi sepotong; bentuk itu dibaca "
        "dengan penampang dan tidak diklasifikasikan di sini.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian grafik permukaan.",
        "Menganggap setiap grafik fungsi dua peubah sebagai bidang datar karena hanya melihat dua potongan lurus.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 permukaan datar dan terpotong.",
    ),
)
