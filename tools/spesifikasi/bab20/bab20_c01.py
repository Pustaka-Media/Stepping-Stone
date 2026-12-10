# -*- coding: utf-8 -*-
"""bab20_c01.py — Bab 1 Buku 20: Koordinat Kutub: Konversi dan Persamaan Dasar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 koordinat kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3 koordinat kutub."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Polar Coordinates*, bagian konversi dasar."

BAB = bab(
    "Koordinat Kutub: Konversi dan Persamaan Dasar",
    "Bab ini membangun hubungan x, y, r, dan t serta konversi persamaan dasar antara kedua sistem.",
    "Tanpa grafik kurva kutub dan tanpa luas daerah; keduanya dibahas pada Bab 2.",
    s(
        "Hubungan x, y, r, dan θ",
        "Pembaca mampu menuliskan hubungan kedua sistem koordinat, lalu menggunakannya pada satu titik.",
        [
            "Rumus x = r cos θ dan y = r sin θ",
            "Rumus balik r² = x² + y² dan tan θ = y/x",
            "Contoh titik (1, 1) menjadi (√2, π/4)",
        ],
        "Koordinat kutub menyatakan titik dengan jarak r dari kutub dan sudut θ dari sumbu kutub. Hubungannya dengan "
        "koordinat kartesius ditulis lewat sinus dan kosinus sudut itu.",
        "Pertama tentukan jaraknya dari titik asal, lalu tentukan sudutnya, kemudian tuliskan pasangannya, misalnya titik "
        "(1, 1) menjadi (√2, π/4).",
        "Contoh: titik (1, 1) memiliki r = √2 dan θ = π/4 sehingga pasangan kutubnya (√2, π/4). Latihan: ubah titik (0, 2) ke "
        "koordinat kutub.",
        "Pembahasan tidak membahas pemilihan wakil sudut yang tak berhingga banyaknya; satu wakil utama dipakai pada setiap "
        "contoh.",
        "Subbab ini memakai trigonometri Buku 02 Bab 6 dan jarak titik Buku 01 Bab 9.",
        "Menukar sinus dan kosinus pada kedua rumus, sehingga sudutnya bercermin terhadap garis y = x.",
        S1,
    ),
    s(
        "Jari-jari negatif dan sudut setara",
        "Pembaca mampu menafsirkan jari-jari negatif dan sudut setara, lalu menyebutkan titik yang sama.",
        [
            "Titik (r, θ) sama dengan (−r, θ + π)",
            "Sudut setara karena selisih 2π",
            "Contoh (2, π/3) sama dengan (−2, 4π/3)",
        ],
        "Jari-jari negatif tidak menyatakan jarak negatif, melainkan arah yang berlawanan. Karena itu pasangan (r, θ) dan "
        "(−r, θ + π) menunjuk titik yang sama.",
        "Pertama periksa tanda jari-jarinya, lalu tambahkan atau kurangkan π pada sudutnya, kemudian tuliskan pasangan "
        "setaranya, misalnya (2, π/3) dan (−2, 4π/3).",
        "Contoh: pasangan (2, π/3) dan (−2, 4π/3) menunjuk titik yang sama, yaitu (1, √3). Latihan: tuliskan pasangan setara "
        "untuk (−3, π/6).",
        "Pembahasan tidak membahas pembatasan daerah asal r; jari-jari negatif tetap diizinkan pada bab ini.",
        "Subbab ini memakai sudut setara Buku 02 Bab 6 dan Subbab A.",
        "Membuang tanda negatif pada jari-jari tanpa menggeser sudutnya, sehingga titiknya berpindah.",
        S2,
    ),
    s(
        "Konversi persamaan: lingkaran dan garis",
        "Pembaca mampu mengubah persamaan lingkaran dan garis ke bentuk kutub, lalu mengenali bentuknya.",
        [
            "Lingkaran berpusat di kutub: r = a",
            "Garis melalui kutub: θ = α",
            "Contoh x² + y² = 4 dan y = x",
        ],
        "Persamaan lingkaran berpusat di kutub berubah menjadi jari-jari tetap, sedangkan garis melalui kutub berubah menjadi "
        "sudut tetap. Kedua bentuk itu paling sederhana dalam koordinat kutub.",
        "Pertama ganti x dan y dengan bentuk kutubnya, lalu sederhanakan memakai r² = x² + y², kemudian kenali bentuknya, "
        "misalnya x² + y² = 4.",
        "Contoh: x² + y² = 4 menjadi r = 2, sedangkan y = x menjadi θ = π/4. Latihan: ubah x² + y² = 9 dan y = −x ke bentuk "
        "kutub.",
        "Pembahasan tidak membahas lingkaran yang pusatnya bukan di kutub; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai persamaan lingkaran Buku 01 Bab 10 dan Subbab A.",
        "Mengganti r² dengan 4 lalu menulis r = 4, padahal akarnya 2.",
        S3,
    ),
    s(
        "Lingkaran yang berpusat di luar kutub",
        "Pembaca mampu mengubah persamaan lingkaran berpusat di luar kutub, lalu memeriksa bentuknya di kedua titik sumbu.",
        [
            "Bentuk r = 2a cos θ dan r = 2a sin θ",
            "Pemeriksaan di θ = 0 dan θ = π",
            "Contoh (x − 1)² + y² = 1",
        ],
        "Lingkaran yang berpusat pada sumbu x berjarak a dari kutub memiliki persamaan r = 2a cos θ. Lingkaran yang "
        "berpusat pada sumbu y memiliki bentuk sinus yang serupa.",
        "Pertama jabarkan persamaan lingkarannya, lalu ganti dengan bentuk kutub, kemudian sederhanakan menjadi bentuk "
        "r = 2a cos θ, misalnya (x − 1)² + y² = 1.",
        "Contoh: (x − 1)² + y² = 1 menjadi r = 2 cos θ dan bernilai 2 di θ = 0 serta 0 di θ = π/2. Latihan: ubah "
        "x² + (y − 2)² = 4 ke bentuk kutub.",
        "Pembahasan tidak membahas lingkaran yang pusatnya tidak berada pada sumbu koordinat; bentuknya memuat suku sinus dan "
        "kosinus sekaligus.",
        "Subbab ini memakai Subbab C dan bentuk kuadrat lengkap Buku 01 Bab 9.",
        "Menuliskan r = a cos θ tanpa faktor 2, sehingga lingkarannya mengecil separuh.",
        S1,
    ),
    s(
        "Pemeriksaan konversi dua arah",
        "Pembaca mampu memeriksa konversi dua arah, lalu memastikan titiknya kembali ke pasangan semula.",
        [
            "Konversi kutub ke kartesius lalu kembali",
            "Pemeriksaan pada titik dengan sudut istimewa",
            "Contoh (3, π/2) menjadi (0, 3)",
        ],
        "Konversi diperiksa dengan mengubah titik ke sistem lain lalu mengembalikannya. Bila hasilnya tidak kembali ke "
        "pasangan semula, salah satu rumusnya tertukar.",
        "Pertama ubah ke sistem lain, lalu ubah kembali, kemudian bandingkan hasilnya, misalnya (3, π/2) menjadi (0, 3).",
        "Contoh: pasangan (3, π/2) berubah menjadi (0, 3) dan kembali menjadi (3, π/2) setelah dikonversi ulang. Latihan: "
        "periksa bolak-balik titik (2√3, 2).",
        "Pembahasan tidak membahas ketelitian pembulatan sudut; pemeriksaan memakai sudut istimewa.",
        "Subbab ini memakai Subbab A sampai D dan sudut istimewa Buku 02 Bab 6.",
        "Memeriksa konversi hanya satu arah, sehingga rumus balik yang salah tidak terdeteksi.",
        S2,
    ),
    s(
        "Kasus batas: titik di kutub",
        "Pembaca mampu menangani titik di kutub, lalu menjelaskan mengapa sudutnya tidak tunggal.",
        [
            "Titik dengan r = 0",
            "Sudut yang bebas pada titik itu",
            "Contoh (0, 0) dan sudut π/3",
        ],
        "Titik di kutub memiliki jari-jari nol sehingga sudutnya tidak menentukan letak. Semua pasangan (0, θ) menunjuk titik "
        "yang sama.",
        "Pertama periksa jari-jarinya, lalu simpulkan sudutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya (0, 0) "
        "dengan sudut π/3.",
        "Contoh: pasangan (0, 0) dan (0, π/3) menunjuk titik yang sama karena jari-jarinya nol. Latihan: periksa apakah "
        "r = 2 cos θ melewati kutub.",
        "Pembahasan tidak membahas titik yang berimpit dengan kutub setelah pergeseran; bentuk itu jarang muncul pada kurva "
        "kutub.",
        "Subbab ini memakai Subbab A dan B serta menutup rangkaian konversi dasar.",
        "Menyimpulkan titiknya berbeda karena sudutnya berbeda, padahal jari-jarinya nol.",
        S3,
    ),
)
