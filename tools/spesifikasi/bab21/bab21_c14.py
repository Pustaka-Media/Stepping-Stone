# -*- coding: utf-8 -*-
"""bab21_c14.py — Bab 14 Buku 21: Aplikasi Integral Permukaan: Massa Selimut dan Kepadatan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 massa selimut."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 aplikasi massa lapisan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Mass of a Thin Shell*."

BAB = bab(
    "Aplikasi Integral Permukaan: Massa Selimut dan Kepadatan Permukaan",
    "Bab ini menghitung massa lapisan tipis dengan kepadatan yang bervariasi di permukaan.",
    "Tanpa momen inersia dan tanpa pusat massa selimut; kedua besaran itu tidak ditagih pada buku ini.",
    s(
        "Massa selimut sebagai integral kepadatan permukaan",
        "Pembaca mampu menghitung massa selimut, lalu menafsirkan satuan kepadatan permukaannya.",
        [
            "Kepadatan bersatuan massa per luas",
            "Integral kepadatan terhadap unsur luas",
            "Contoh selimut silinder berkepadatan tetap",
        ],
        "Massa selimut sama dengan integral permukaan kepadatan permukaannya. Kepadatan bersatuan massa per luas sehingga "
        "hasilnya bersatuan massa.",
        "Pertama parameterisasi selimutnya, lalu tuliskan kepadatannya, kemudian integralkan terhadap unsur luasnya, misalnya "
        "selimut silinder berkepadatan tetap.",
        "Contoh: selimut silinder berjari-jari 2 dan tinggi 3 berkepadatan tetap 4 memiliki massa 4·12π = 48π. Latihan: hitung "
        "massa selimut silinder berjari-jari 1 dan tinggi 4 berkepadatan 2.",
        "Pembahasan tidak membahas selimut dengan ketebalan berubah; selimut selalu dianggap tipis seragam.",
        "Subbab ini memakai integral permukaan Bab 11 dan kepadatan Buku 16 Bab 14.",
        "Mengalikan kepadatan dengan volume silinder, padahal yang dipakai luas selimutnya.",
        S1,
    ),
    s(
        "Kepadatan yang berubah pada selimut",
        "Pembaca mampu menangani kepadatan yang berubah, lalu menghitungnya lewat parameter permukaan.",
        [
            "Kepadatan sebagai fungsi posisi pada permukaan",
            "Penggantian posisi oleh parameternya",
            "Contoh kepadatan z pada silinder",
        ],
        "Kepadatan yang berubah dinyatakan sebagai fungsi posisi lalu diubah ke parameter permukaannya. Setelah itu integralnya "
        "diselesaikan seperti biasa.",
        "Pertama tuliskan kepadatannya, lalu ganti posisinya dengan parameter, kemudian integralkan pada batasnya, misalnya "
        "kepadatan z pada silinder.",
        "Contoh: selimut silinder berjari-jari 2 dengan 0 ≤ z ≤ 3 berkepadatan z memiliki massa 18π. Latihan: hitung massa "
        "selimut itu bila kepadatan z².",
        "Pembahasan tidak membahas kepadatan yang bergantung pada bahan selimut; kepadatan hanya bergantung posisi.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 11.",
        "Memakai rata-rata kepadatan di kedua ujung selimut, sehingga bagian tengahnya terlewat.",
        S2,
    ),
    s(
        "Massa selimut bola",
        "Pembaca mampu menghitung massa selimut bola, lalu memakai simetri untuk memeriksa hasilnya.",
        [
            "Parameterisasi bola dengan sudut",
            "Faktor ρ² sin φ",
            "Contoh kepadatan z² pada bola satuan",
        ],
        "Selimut bola memakai parameterisasi sudut dengan faktor ρ² sin φ. Kepadatan yang memuat z berubah menjadi bentuk "
        "kosinus kolatitud.",
        "Pertama parameterisasi bolanya, lalu ubah kepadatannya, kemudian integralkan pada batas sudutnya, misalnya kepadatan z² "
        "pada bola satuan.",
        "Contoh: selimut bola satuan berkepadatan z² memiliki massa 4π/3. Latihan: hitung massa selimut itu bila kepadatan x².",
        "Pembahasan tidak membahas selimut bola yang hanya sebagian; bentuk itu memakai batas sudut terbatas.",
        "Subbab ini memakai Subbab B dan Subbab B Bab 11.",
        "Menghilangkan faktor sin φ, sehingga massa di dekat kutub terlalu besar.",
        S3,
    ),
    s(
        "Massa selimut pada grafik",
        "Pembaca mampu menghitung massa selimut pada permukaan grafik, lalu memakai unsur akar kemiringannya.",
        [
            "Unsur √(1 + f_x² + f_y²)",
            "Kepadatan sebagai fungsi tiga peubah",
            "Contoh selimut bidang z = x + y",
        ],
        "Selimut pada permukaan grafik memakai unsur akar kemiringannya. Kepadatannya boleh bergantung pada ketiga peubah, "
        "termasuk z yang diganti oleh f(x, y).",
        "Pertama susun unsur akarnya, lalu ganti z pada kepadatannya, kemudian integralkan pada proyeksinya, misalnya bidang "
        "z = x + y.",
        "Contoh: selimut bidang z = x + y di atas persegi satuan berkepadatan 1 memiliki massa √3 ≈ 1,73. Latihan: hitung massa "
        "selimut itu bila kepadatan z.",
        "Pembahasan tidak membahas selimut grafik yang terpotong bagian lain; bentuk itu memakai batas tambahan.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Memakai luas proyeksi sebagai luas selimut, sehingga massa kemiringan terlewat.",
        S1,
    ),
    s(
        "Pemeriksaan massa selimut dengan taksiran",
        "Pembaca mampu memeriksa massa selimut dengan taksiran, lalu menolak hasil di luar selangnya.",
        [
            "Taksiran dari kepadatan terkecil dan terbesar",
            "Perkalian dengan luas selimut",
            "Contoh kepadatan 2 sampai 5 pada selimut luas 12π",
        ],
        "Massa selimut terletak di antara kepadatan terkecil dan terbesarnya dikali luas selimutnya. Hasil di luar selang itu "
        "pasti keliru.",
        "Pertama hitung luas selimutnya, lalu tentukan selang kepadatannya, kemudian apit hasilnya, misalnya kepadatan 2 sampai "
        "5.",
        "Contoh: selimut seluas 12π berkepadatan antara 2 dan 5 bermassa antara 24π dan 60π. Latihan: apit massa selimut seluas "
        "4π berkepadatan antara 1 dan 3.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.",
        "Subbab ini memakai Subbab A sampai D dan taksiran Bab 10.",
        "Membandingkan massa dengan luas proyeksi, padahal pembandingnya luas selimut.",
        S2,
    ),
    s(
        "Kasus batas: selimut yang melipat menutupi dirinya",
        "Pembaca mampu mengenali selimut yang melipat, lalu menghindari luas yang terhitung dua kali.",
        [
            "Permukaan yang melipat kembali ke proyeksinya",
            "Parameterisasi yang hanya menutupi satu sisi",
            "Contoh selimut z = x² pada −1 ≤ x ≤ 1",
        ],
        "Selimut yang melipat menutupi sebagian proyeksinya dua kali sehingga luasnya mudah terhitung ganda. Keadaan itu "
        "dikenali dari arah normal yang berbalik pada lipatannya.",
        "Pertama cari lipatan permukaannya, lalu pecah parameternya, kemudian jumlahkan hasil tiap bagian, misalnya selimut "
        "z = x².",
        "Contoh: selimut z = x² pada −1 ≤ x ≤ 1 dan 0 ≤ y ≤ 1 memiliki luas ≈ 2·1,479 = 2,96. Latihan: hitung luas selimut itu "
        "bila batasnya 0 ≤ x ≤ 1.",
        "Pembahasan tidak membahas lipatan yang berimpit tepat pada satu kurva; kurva itu tidak menambah luas.",
        "Subbab ini memakai Subbab A sampai E dan Subbab D Bab 10.",
        "Mengintegralkan sekali pada lipatan yang menutupi proyeksi dua kali, sehingga luasnya setengah.",
        S3,
    ),
)
