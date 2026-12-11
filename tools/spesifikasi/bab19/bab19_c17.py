# -*- coding: utf-8 -*-
"""bab19_c17.py — Bab 17 Buku 19: Latihan Terpadu Integral Lipat Dua."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.5 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 dan §5.2 latihan campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, latihan campuran integral lipat dua."

BAB = bab(
    "Latihan Terpadu Integral Lipat Dua",
    "Bab ini menggabungkan penulisan batas, pertukaran urutan, dan aplikasi dalam satu rangkaian latihan.",
    "Tanpa koordinat kutub; seluruh latihan memakai koordinat kartesius agar pemeriksaannya ringkas.",
    s(
        "Penulisan batas dari gambar",
        "Pembaca mampu menuliskan batas dari gambar wilayah, lalu menyebutkan tipe wilayahnya.",
        [
            "Pembacaan wilayah tipe I dan tipe II",
            "Penulisan integral tanpa menghitung",
            "Contoh wilayah antara y = x² dan y = 2x",
        ],
        "Latihan penulisan batas menuntut pembacaan gambar wilayah dan penulisan integral yang sesuai. Hasilnya diperiksa "
        "dengan memastikan titik sudut wilayahnya terpenuhi.",
        "Pertama gambar wilayahnya, lalu tentukan tipenya, kemudian tuliskan batasnya, misalnya wilayah antara y = x² dan "
        "y = 2x.",
        "Contoh: wilayah antara y = x² dan y = 2x pada 0 ≤ x ≤ 2 memakai batas y dari x² sampai 2x dengan luas 4/3. Latihan: "
        "tuliskan batas wilayah antara y = x² dan y = 4.",
        "Pembahasan tidak membahas wilayah dengan lebih dari dua batas atas; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan luas wilayah Bab 7.",
        "Menuliskan batas dalam dengan fungsi yang salah arah, sehingga luasnya menjadi negatif.",
        S1,
    ),
    s(
        "Pertukaran urutan untuk mempermudah",
        "Pembaca mampu memilih urutan yang mempermudah, lalu menuliskan batas barunya.",
        [
            "Pemeriksaan antiturunan yang tersedia",
            "Penulisan ulang batas",
            "Contoh ∫₀¹∫₀ʸ x² dx dy",
        ],
        "Latihan pertukaran urutan memilih urutan yang membuat integralnya dapat diselesaikan. Batas barunya dibaca dari "
        "wilayah yang sama, bukan dari urutan semula.",
        "Pertama periksa antiturunannya, lalu pilih urutan yang sesuai, kemudian tuliskan batas barunya, misalnya ∫₀¹∫₀ʸ x² "
        "dx dy.",
        "Contoh: ∫₀¹∫₀ʸ x² dx dy sama dengan ∫₀¹∫ₓ¹ x² dy dx dan bernilai 1/3. Latihan: tukar urutan ∫₀¹∫₀ˣ y² dy dx.",
        "Pembahasan tidak membahas integran yang tetap tanpa antiturunan setelah ditukar; kasus itu memakai hampiran Bab 16.",
        "Subbab ini memakai pertukaran urutan Bab 5.",
        "Menukar urutan tanpa menyesuaikan batas, sehingga wilayahnya berubah menjadi segitiga lain.",
        S2,
    ),
    s(
        "Volume benda di bawah permukaan",
        "Pembaca mampu menghitung volume di bawah permukaan, lalu memeriksanya dengan taksiran.",
        [
            "Integran berupa tinggi permukaan",
            "Wilayah proyeksi pada bidang xy",
            "Contoh z = 2x + y di atas segitiga",
        ],
        "Latihan volume memakai tinggi permukaan sebagai integran dengan wilayah proyeksinya sebagai batas. Hasilnya "
        "diperiksa dengan taksiran tinggi rata-rata dikali luas wilayah.",
        "Pertama tentukan proyeksinya, lalu tuliskan tingginya, kemudian integralkan pada wilayah itu, misalnya z = 2x + y "
        "di atas segitiga 0 ≤ y ≤ 1 − x/2.",
        "Contoh: volume di bawah z = 2x + y di atas segitiga tersebut bernilai 5/3. Latihan: hitung volume di bawah z = x + 2y "
        "pada segitiga yang sama.",
        "Pembahasan tidak membahas permukaan yang memotong bidang xy di tengah wilayah; bentuk itu dipecah.",
        "Subbab ini memakai volume Bab 7 dan Subbab A.",
        "Memakai luas wilayah sebagai volume, sehingga tinggi permukaannya terabaikan.",
        S3,
    ),
    s(
        "Massa dan pusat massa pelat",
        "Pembaca mampu menghitung massa dan pusat massa pelat, lalu memeriksa letaknya di dalam wilayah.",
        [
            "Kepadatan sebagai integran massa",
            "Momen terhadap kedua sumbu",
            "Contoh kepadatan 1 + x pada persegi satuan",
        ],
        "Latihan pusat massa menuntut massa dan kedua momennya. Letak pusat massanya diperiksa agar berada di dalam wilayah "
        "pelatnya.",
        "Pertama hitung massanya, lalu hitung kedua momennya, kemudian bagi keduanya dengan massa, misalnya kepadatan 1 + x "
        "pada persegi satuan.",
        "Contoh: kepadatan 1 + x pada persegi satuan memberi massa 3/2 dan pusat massa (5/9; 1/2). Latihan: tentukan pusat "
        "massa kepadatan 1 + y pada persegi yang sama.",
        "Pembahasan tidak membahas pelat berkepadatan negatif; kepadatan selalu positif.",
        "Subbab ini memakai massa dan pusat massa Bab 9.",
        "Membagi momen dengan luas wilayah, sehingga koordinat pusat massanya terlalu kecil.",
        S1,
    ),
    s(
        "Wilayah yang perlu dipecah",
        "Pembaca mampu memecah wilayah, lalu menjumlahkan hasil tiap bagiannya.",
        [
            "Titik pergantian batas",
            "Penjumlahan dua integral",
            "Contoh wilayah antara y = x dan y = 4 − x² pada x ≥ 0",
        ],
        "Latihan pemecahan wilayah menuntut penentuan titik pergantian lebih dahulu. Setelah itu tiap bagian dihitung dan "
        "hasilnya dijumlahkan.",
        "Pertama cari titik pergantiannya, lalu pecah wilayahnya, kemudian jumlahkan hasilnya, misalnya wilayah antara y = x "
        "dan y = 4 − x².",
        "Contoh: wilayah antara y = x dan y = 4 − x² berpotongan di x = 1,64 sehingga perlu dua bagian bila dibatasi x ≥ 0. "
        "Latihan: tentukan titik potong y = x dan y = 4 − x² secara eksak.",
        "Pembahasan tidak membahas wilayah yang memerlukan lebih dari dua bagian; latihan dibatasi pada dua bagian.",
        "Subbab ini memakai pemecahan wilayah Bab 14.",
        "Menjumlahkan dua bagian yang beririsan, sehingga sebagian wilayahnya terhitung dua kali.",
        S2,
    ),
    s(
        "Verifikasi hasil latihan",
        "Pembaca mampu memverifikasi hasil latihannya, lalu menolak jawaban yang tidak lolos pemeriksaan.",
        [
            "Pemeriksaan pada wilayah dan satuan",
            "Perbandingan dengan taksiran selang",
            "Contoh massa 3/2 pada persegi satuan",
        ],
        "Setiap jawaban latihan diperiksa pada wilayahnya, satuannya, dan taksiran selangnya. Jawaban yang tidak lolos salah "
        "satu pemeriksaan diperbaiki, bukan dipertahankan.",
        "Pertama periksa wilayahnya, lalu periksa satuannya, kemudian bandingkan dengan taksiran, misalnya massa 3/2 pada "
        "persegi satuan berkepadatan 1 sampai 2.",
        "Contoh: massa 3/2 masuk akal karena kepadatan 1 + x pada persegi satuan terletak antara 1 dan 2. Latihan: periksa "
        "hasil 4 untuk massa kepadatan 1 + x pada persegi yang sama.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan dua dimensi.",
        "Menerima jawaban karena langkahnya rapi, tanpa memeriksa wilayah dan satuannya.",
        S3,
    ),
)
