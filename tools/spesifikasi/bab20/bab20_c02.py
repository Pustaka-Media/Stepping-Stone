# -*- coding: utf-8 -*-
"""bab20_c02.py — Bab 2 Buku 20: Grafik Kurva Kutub, Luas Daerah, dan Integrasi Dasar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4 luas koordinat kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3 grafik kurva kutub."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus II*, bagian *Area with Polar Coordinates*."

BAB = bab(
    "Grafik Kurva Kutub, Luas Daerah, dan Integrasi Dasar",
    "Bab ini melukis kurva kutub termasuk pada r negatif, menghitung luas daerah sektor, dan menjalankan integrasi "
    "dasar.",
    "Tanpa integral lipat kutub; bentuk itu dibahas pada Bab 3.",
    s(
        "Melukis kurva kutub dari tabel sudut",
        "Pembaca mampu melukis kurva kutub dari tabel sudut, lalu menjelaskan pengaruh r negatif pada gambarnya.",
        [
            "Tabel sudut dan jari-jari",
            "Titik dengan r negatif digambar berlawanan arah",
            "Contoh r = 1 + cos θ",
        ],
        "Kurva kutub dilukis dengan menghitung jari-jarinya pada beberapa sudut, lalu menempatkan titiknya pada arah sudut "
        "itu. Titik dengan jari-jari negatif ditempatkan pada arah yang berlawanan.",
        "Pertama susun tabel sudut dan jari-jarinya, lalu tempatkan titiknya, kemudian hubungkan dengan halus, misalnya "
        "r = 1 + cos θ.",
        "Contoh: kurva r = 1 + cos θ bernilai 2 di θ = 0, 1 di θ = π/2, dan 0 di θ = π sehingga membentuk kardioid. Latihan: "
        "lukis r = 2 + 2 cos θ dengan tabel yang sama.",
        "Pembahasan tidak membahas penggambaran dengan perangkat lunak; lukisan dibuat dari tabel sudut istimewa.",
        "Subbab ini memakai Subbab A Bab 1 dan grafik trigonometri Buku 02 Bab 6.",
        "Membuang titik berjari-jari negatif, sehingga sebagian lengkungnya hilang.",
        S1,
    ),
    s(
        "Luas sektor dan asal rumus setengah r²",
        "Pembaca mampu menurunkan rumus luas sektor, lalu menjelaskannya lewat potongan juring kecil.",
        [
            "Juring kecil berluas ½ r² Δθ",
            "Penjumlahan juring menjadi integral",
            "Contoh luas sektor r = 2 pada 0 ≤ θ ≤ π/2",
        ],
        "Luas juring kecil sama dengan setengah jari-jari kuadrat dikali lebar sudutnya. Penjumlahan seluruh juring "
        "menghasilkan integral setengah r² terhadap sudut.",
        "Pertama potong daerahnya menjadi juring kecil, lalu jumlahkan luasnya, kemudian ambil limitnya menjadi integral, "
        "misalnya r = 2 pada 0 ≤ θ ≤ π/2.",
        "Contoh: luas sektor r = 2 pada 0 ≤ θ ≤ π/2 sama dengan ½·4·(π/2) = π, yaitu seperempat lingkaran berjari-jari 2. "
        "Latihan: hitung luas sektor r = 3 pada 0 ≤ θ ≤ π.",
        "Pembahasan tidak membahas luas daerah yang dibatasi dua kurva kutub; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai luas juring Buku 01 Bab 10 dan Subbab A.",
        "Memakai rumus r² Δθ tanpa faktor setengah, sehingga luasnya dua kali lipat.",
        S2,
    ),
    s(
        "Luas daerah yang dibatasi satu kurva",
        "Pembaca mampu menghitung luas daerah satu kurva kutub, lalu menentukan batas sudutnya.",
        [
            "Batas sudut dari satu putaran kurva",
            "Pemeriksaan dengan luas bangun pembanding",
            "Contoh kardioid r = 1 + cos θ",
        ],
        "Luas daerah satu kurva kutub dihitung dengan mengintegralkan setengah r² sepanjang selang sudut yang menyapu "
        "seluruh daerahnya. Batas sudutnya ditentukan dari satu putaran penuh atau dari simetri kurvanya.",
        "Pertama tentukan selang sudutnya, lalu integralkan setengah r², kemudian periksa hasilnya dengan taksiran, misalnya "
        "kardioid r = 1 + cos θ.",
        "Contoh: kardioid r = 1 + cos θ memiliki luas 3π/2 ≈ 4,71 satuan luas. Latihan: hitung luas r = 1 + sin θ.",
        "Pembahasan tidak membahas kurva yang menyapu daerahnya dua kali; batas sudutnya disesuaikan lebih dahulu.",
        "Subbab ini memakai Subbab B dan identitas sudut Buku 02 Bab 6.",
        "Mengintegralkan sepanjang 2π pada kurva yang sudah menutup pada π, sehingga luasnya dua kali lipat.",
        S3,
    ),
    s(
        "Luas daerah antara dua kurva kutub",
        "Pembaca mampu menghitung luas antara dua kurva kutub, lalu menentukan titik potong sudutnya.",
        [
            "Selisih kuadrat kedua jari-jari",
            "Titik potong dalam bentuk sudut",
            "Contoh r = 1 dan r = 2 cos θ",
        ],
        "Luas antara dua kurva kutub sama dengan integral setengah selisih kuadrat kedua jari-jarinya. Batas sudutnya "
        "ditentukan oleh titik potong kedua kurva.",
        "Pertama cari titik potongnya, lalu susun selisih kuadratnya, kemudian integralkan pada selang itu, misalnya r = 1 dan "
        "r = 2 cos θ.",
        "Contoh: daerah di antara r = 1 dan r = 2 cos θ pada selang π/3 ≤ θ ≤ π/2 memiliki luas √3/4 − π/12 ≈ 0,17. Latihan: "
        "tentukan titik potong r = 2 dan r = 2 cos θ.",
        "Pembahasan tidak membahas daerah yang batasnya berganti kurva di tengah selang; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab C dan titik potong Buku 01 Bab 9.",
        "Mengurangkan jari-jarinya lebih dahulu lalu menguadratkan, sehingga luasnya terlalu kecil.",
        S1,
    ),
    s(
        "Integrasi dasar fungsi sudut",
        "Pembaca mampu mengintegralkan fungsi sudut yang muncul pada kurva kutub, lalu memakai identitas sudut ganda.",
        [
            "Integral cos² θ dan sin² θ",
            "Identitas sudut ganda sebagai penolong",
            "Contoh luas r = cos 2θ",
        ],
        "Integran kutub umumnya memuat kuadrat sinus atau kosinus. Identitas sudut ganda mengubahnya menjadi bentuk yang "
        "mudah diintegralkan.",
        "Pertama jabarkan kuadratnya, lalu pakai identitas setengah sudut, kemudian integralkan, misalnya luas kurva "
        "r = cos 2θ.",
        "Contoh: kurva r = cos 2θ berdaun empat memiliki luas total π/2. Latihan: hitung luas satu daun kurva r = cos 2θ.",
        "Pembahasan tidak membahas integral yang memerlukan substitusi sudut; bentuknya jarang muncul pada kurva kutub dasar.",
        "Subbab ini memakai identitas sudut ganda Buku 02 Bab 6 dan Subbab C.",
        "Mengintegralkan cos² θ sebagai cos³ θ/3, sehingga hasilnya menyimpang jauh.",
        S2,
    ),
    s(
        "Kasus batas: kurva yang menyapu daerah dua kali",
        "Pembaca mampu mengenali kurva yang menyapu daerahnya dua kali, lalu menyesuaikan batas sudutnya.",
        [
            "Kurva dengan periode lebih pendek dari 2π",
            "Batas sudut yang diperkecil",
            "Contoh r = cos θ pada 0 ≤ θ ≤ π",
        ],
        "Sebagian kurva kutub sudah menutup daerahnya sebelum sudut mencapai 2π. Mengintegralkan sampai 2π menghitung "
        "daerah yang sama dua kali.",
        "Pertama periksa kapan kurvanya menutup, lalu perkecil batas sudutnya, kemudian hitung luasnya, misalnya r = cos θ "
        "pada 0 ≤ θ ≤ π.",
        "Contoh: lingkaran r = cos θ berluas π/4 dan hanya perlu diintegralkan pada 0 ≤ θ ≤ π. Latihan: tentukan batas sudut "
        "untuk kurva r = sin 2θ.",
        "Pembahasan tidak membahas kurva yang menyapu tiga kali; bentuknya tidak muncul pada contoh buku ini.",
        "Subbab ini memakai Subbab C dan menutup rangkaian luas daerah kutub.",
        "Mengintegralkan sampai 2π pada lingkaran r = cos θ, sehingga luasnya menjadi dua kali lipat.",
        S3,
    ),
)
