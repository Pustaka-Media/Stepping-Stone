# -*- coding: utf-8 -*-
"""bab20_c15.py — Bab 15 Buku 20: Latihan Terpadu Koordinat Kutub."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3 dan §15.4 latihan kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3 dan §5.3 latihan kutub."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Polar Coordinates*, latihan campuran."

BAB = bab(
    "Latihan Terpadu Koordinat Kutub",
    "Bab ini menggabungkan konversi kurva, luas, dan integral lipat kutub dalam satu rangkaian latihan.",
    "Tanpa koordinat silinder dan bola; latihan ruang ada pada Bab 16.",
    s(
        "Latihan konversi titik dan persamaan",
        "Pembaca mampu menyelesaikan latihan konversi, lalu memeriksanya dengan titik pada sumbu.",
        [
            "Konversi titik dua arah",
            "Konversi persamaan garis dan lingkaran",
            "Contoh titik (−1, √3)",
        ],
        "Latihan konversi mencakup titik dan persamaan sekaligus. Hasilnya diperiksa dengan titik pada sumbu yang nilainya "
        "sudah jelas.",
        "Pertama ubah titiknya, lalu ubah persamaannya, kemudian periksa pada titik sumbu, misalnya titik (−1, √3).",
        "Contoh: titik (−1, √3) memiliki r = 2 dan θ = 2π/3 sehingga pasangan kutubnya (2, 2π/3). Latihan: ubah titik "
        "(2, −2) ke koordinat kutub.",
        "Pembahasan tidak membahas pemilihan wakil sudut di luar selang utama; satu wakil dipakai pada setiap jawaban.",
        "Subbab ini memakai konversi Bab 1 dan sudut istimewa Buku 02 Bab 6.",
        "Membaca kuadran dari tanda x dan y secara terbalik, sehingga sudutnya bercermin.",
        S1,
    ),
    s(
        "Latihan luas daerah kutub",
        "Pembaca mampu menyelesaikan latihan luas daerah kutub, lalu memeriksanya dengan taksiran bangun pembanding.",
        [
            "Luas satu kurva dan luas antara dua kurva",
            "Pemeriksaan dengan luas lingkaran pembanding",
            "Contoh daerah di dalam r = 2 sin θ",
        ],
        "Latihan luas ditutup dengan pemeriksaan terhadap luas bangun pembanding. Hasil yang melebihi lingkaran pemuatnya "
        "pasti keliru.",
        "Pertama tentukan batas sudutnya, lalu integralkan setengah r², kemudian bandingkan dengan bangun pembanding, misalnya "
        "r = 2 sin θ.",
        "Contoh: daerah di dalam r = 2 sin θ memiliki luas π, sama dengan lingkaran berjari-jari 1. Latihan: hitung luas daerah "
        "di dalam r = 4 sin θ.",
        "Pembahasan tidak membahas daerah yang batasnya berganti kurva; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai luas daerah Bab 2 dan Subbab A.",
        "Mengintegralkan r² tanpa faktor setengah, sehingga luasnya dua kali lipat.",
        S2,
    ),
    s(
        "Latihan integral lipat kutub",
        "Pembaca mampu menyelesaikan latihan integral lipat kutub, lalu memilih urutan batas yang tepat.",
        [
            "Batas r yang bergantung sudut",
            "Integran radial dan sudut",
            "Contoh integran r² cos θ pada setengah cakram",
        ],
        "Latihan integral lipat menuntut penulisan batas dan konversi integran sekaligus. Urutan baku dr dθ dipakai bila batas "
        "r bergantung sudut.",
        "Pertama ubah integrannya, lalu susun batasnya, kemudian evaluasi berurutan, misalnya r² cos θ pada setengah cakram.",
        "Contoh: integran r² cos θ pada setengah cakram y ≥ 0 berjari-jari 1 bernilai 1/2. Latihan: hitung integran r³ pada "
        "cakram yang sama.",
        "Pembahasan tidak membahas integran yang memerlukan substitusi sudut; bentuknya jarang muncul pada latihan kutub.",
        "Subbab ini memakai integral lipat kutub Bab 3 dan Subbab B.",
        "Mengurutkan batas θ lebih dahulu padahal batas r bergantung sudut, sehingga integralnya tidak dapat dievaluasi.",
        S3,
    ),
    s(
        "Latihan kurva kutub dan konik",
        "Pembaca mampu menyelesaikan latihan kurva kutub, lalu mengenali jenis koniknya dari eksentrisitas.",
        [
            "Pengenalan jenis konik",
            "Penentuan titik puncak",
            "Contoh r = 8/(2 + 2 cos θ)",
        ],
        "Latihan kurva kutub mencakup pengenalan jenis konik dan penentuan titik puncaknya. Jenis konik dibaca setelah penyebut "
        "dijadikan berkonstanta 1.",
        "Pertama jadikan penyebutnya berkonstanta 1, lalu baca eksentrisitasnya, kemudian tentukan jenis dan titik puncaknya, "
        "misalnya r = 8/(2 + 2 cos θ).",
        "Contoh: r = 8/(2 + 2 cos θ) menjadi r = 4/(1 + cos θ) yang berupa parabola dengan e = 1. Latihan: tentukan jenis konik "
        "r = 6/(3 − cos θ).",
        "Pembahasan tidak membahas konik yang berpusat di luar sumbu utama; bentuknya tidak muncul pada latihan ini.",
        "Subbab ini memakai konik kutub Bab 4 dan Subbab A.",
        "Membaca eksentrisitas langsung dari penyebut yang belum berkonstanta 1.",
        S1,
    ),
    s(
        "Latihan pemeriksaan hasil",
        "Pembaca mampu memeriksa hasil latihan kutub, lalu menolak jawaban yang gagal diperiksa.",
        [
            "Pemeriksaan tanda dan satuan",
            "Perbandingan dengan taksiran bangun",
            "Contoh luas π untuk r = 2 sin θ",
        ],
        "Setiap jawaban latihan kutub diperiksa tandanya, satuannya, dan taksirannya. Jawaban yang gagal salah satu "
        "pemeriksaan diperbaiki, bukan dipertahankan.",
        "Pertama periksa tandanya, lalu periksa satuannya, kemudian bandingkan dengan taksiran, misalnya luas π untuk "
        "r = 2 sin θ.",
        "Contoh: luas π masuk akal karena kurvanya berupa lingkaran berjari-jari 1. Latihan: periksa hasil 2π untuk kurva yang "
        "sama.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan kutub.",
        "Menerima luas negatif sebagai hasil akhir karena langkah integralnya dianggap benar.",
        S2,
    ),
)
