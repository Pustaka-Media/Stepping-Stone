# -*- coding: utf-8 -*-
"""bab21_c22.py — Bab 22 Buku 21: Studi Kasus: Besaran pada Kurva dan Permukaan Campuran."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 studi kasus gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Mixed Case Study*."

BAB = bab(
    "Studi Kasus: Menghitung Besaran pada Kurva dan Permukaan Campuran",
    "Bab ini menuntun satu masalah yang menuntut integral garis dan permukaan dalam satu alur. Spesifikasi kasus: "
    "satu acuan analitik untuk verifikasi hasil integrasi kurva dan permukaan campuran.",
    "Kasus dibatasi pada rangka kawat berbentuk heliks dengan selimut silinder yang ditutup setengah bola, dengan acuan "
    "analitik berupa nilai baku kedua bangun itu.",
    s(
        "Membaca kasus campuran",
        "Pembaca mampu membaca kasus campuran, lalu menyebutkan bagian kurva dan bagian permukaannya.",
        [
            "Rangka kawat dan selimut penutup",
            "Besaran yang dicari pada tiap bagian",
            "Contoh heliks dengan selimut silinder",
        ],
        "Kasus campuran memuat bagian kurva dan bagian permukaan dengan besaran yang berbeda. Kedua bagian itu dibaca terpisah "
        "sebelum dihitung.",
        "Pertama tandai bagian kurvanya, lalu bagian permukaannya, kemudian sebutkan besarannya, misalnya heliks dengan selimut "
        "silinder.",
        "Contoh: kasus memuat heliks satu putaran berjari-jari 1 dan selimut silinder berjari-jari 1 setinggi 2. Latihan: "
        "sebutkan besaran yang dicari pada masing-masing bagian.",
        "Pembahasan tidak membahas kasus dengan tiga bagian; bentuk itu dipecah berulang.",
        "Subbab ini memakai kurva ruang Bab 1 dan permukaan parametrik Bab 8.",
        "Mencampur besaran kurva dan permukaan dalam satu integral, sehingga unsurnya tidak sesuai.",
        S1,
    ),
    s(
        "Perhitungan pada bagian kurva",
        "Pembaca mampu menghitung besaran pada bagian kurva, lalu memeriksanya dengan panjang heliksnya.",
        [
            "Parameterisasi heliks satu putaran",
            "Unsur ds = √2 dt",
            "Contoh massa kawat heliks berkepadatan z",
        ],
        "Bagian kurva dihitung dengan parameterisasi heliks dan unsur ds yang konstan. Pemeriksaannya memakai panjang heliks yang "
        "sudah diketahui.",
        "Pertama parameterisasi heliksnya, lalu susun unsurnya, kemudian integralkan kepadatannya, misalnya kepadatan z.",
        "Contoh: kawat heliks berjari-jari 1 satu putaran dengan 0 ≤ z ≤ 2π berkepadatan z bermassa √2·2π² ≈ 27,9. Latihan: "
        "hitung massa kawat itu bila kepadatan 1.",
        "Pembahasan tidak membahas heliks dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.",
        "Subbab ini memakai Subbab D Bab 18 dan massa kawat Bab 6.",
        "Memakai unsur dt sebagai panjang busur, sehingga massanya terlalu kecil.",
        S2,
    ),
    s(
        "Perhitungan pada bagian permukaan",
        "Pembaca mampu menghitung besaran pada bagian permukaan, lalu memeriksanya dengan luas bakunya.",
        [
            "Selimut silinder dengan faktor a",
            "Tutup setengah bola dengan faktor ρ² sin φ",
            "Contoh massa selimut berkepadatan tetap",
        ],
        "Bagian permukaan dihitung dengan parameterisasi masing-masing bagian. Setiap bagian memiliki faktor unsur sendiri "
        "sehingga hasilnya dijumlahkan setelah keduanya selesai.",
        "Pertama parameterisasi tiap bagian, lalu hitung unsurnya, kemudian jumlahkan massanya, misalnya selimut dan tutup "
        "setengah bola.",
        "Contoh: selimut silinder berjari-jari 1 setinggi 2 berkepadatan 1 bermassa 4π, dan tutup setengah bola berjari-jari 1 "
        "bermassa 2π. Latihan: hitung total massa bila kepadatan 2.",
        "Pembahasan tidak membahas sambungan antara selimut dan tutup; sambungan itu hanya berupa lingkaran tanpa luas.",
        "Subbab ini memakai Subbab B Bab 11 dan Subbab A Bab 14.",
        "Menjumlahkan luas proyeksi kedua bagian, sehingga lekuk permukaannya terlewat.",
        S3,
    ),
    s(
        "Penggabungan hasil dan satuannya",
        "Pembaca mampu menggabungkan hasil, lalu memastikan satuannya seragam.",
        [
            "Penjumlahan besaran sejenis",
            "Pemeriksaan satuan tiap bagian",
            "Contoh massa total kasus",
        ],
        "Hasil kedua bagian hanya dapat digabungkan bila besarannya sejenis. Satuan tiap bagian diperiksa lebih dahulu agar "
        "penjumlahannya bermakna.",
        "Pertama periksa kesamaan besarannya, lalu periksa satuannya, kemudian jumlahkan, misalnya massa total kasus.",
        "Contoh: massa kawat 27,9 satuan ditambah massa selimut 6π ≈ 18,85 memberi massa total ≈ 46,75 satuan. Latihan: hitung "
        "total massa bila kepadatan selimut 2.",
        "Pembahasan tidak membahas penggabungan besaran berbeda jenis; bentuk itu hanya dilaporkan terpisah.",
        "Subbab ini memakai Subbab B dan C serta satuan Bab 20.",
        "Menjumlahkan massa dengan luas karena keduanya bilangan, sehingga hasilnya tidak bermakna.",
        S1,
    ),
    s(
        "Verifikasi dengan acuan analitik",
        "Pembaca mampu memverifikasi hasil kasus, lalu memakai acuan analitik yang disediakan.",
        [
            "Nilai baku panjang heliks dan luas bola",
            "Perbandingan hasil dengan acuan",
            "Contoh panjang heliks 2√2π",
        ],
        "Acuan analitik pada kasus ini adalah panjang heliks dan luas permukaan bola yang sudah diketahui. Hasil perhitungan "
        "dibandingkan dengan acuan itu sebelum laporan ditutup.",
        "Pertama hitung acuannya, lalu bandingkan hasilnya, kemudian tandai selisihnya, misalnya panjang heliks 2√2π.",
        "Contoh: panjang heliks satu putaran berjari-jari 1 adalah 2√2π ≈ 8,89, sesuai hasil integral unsur ds-nya. Latihan: "
        "verifikasi luas tutup setengah bola berjari-jari 1.",
        "Pembahasan tidak membahas acuan untuk bentuk yang tidak baku; kasus memakai bentuk baku.",
        "Subbab ini memakai Subbab C dan D serta verifikasi Bab 21.",
        "Membandingkan hasil dengan acuan yang satuannya berbeda, sehingga selisihnya tidak bermakna.",
        S2,
    ),
    s(
        "Kasus batas: bagian yang berimpit",
        "Pembaca mampu mengenali bagian yang berimpit, lalu menghindari perhitungan ganda.",
        [
            "Selimut dan tutup yang bersambung pada lingkaran",
            "Luas sambungan yang nol",
            "Contoh sambungan pada z = 2",
        ],
        "Bagian yang bersambung pada sebuah lingkaran tidak menambah luas karena sambungannya hanya berupa kurva. Perhitungan "
        "ganda muncul bila bagian itu dihitung dua kali.",
        "Pertama periksa sambungannya, lalu pastikan tidak ada bagian yang dihitung dua kali, kemudian jumlahkan hasilnya, "
        "misalnya sambungan pada z = 2.",
        "Contoh: sambungan selimut dan tutup pada z = 2 berupa lingkaran berjari-jari 1 sehingga luasnya nol. Latihan: periksa "
        "sambungan pada kasus tabung dengan dua tutup.",
        "Pembahasan tidak membahas sambungan yang memiliki luas bukan nol; bentuk itu justru dihitung sebagai bagian tersendiri.",
        "Subbab ini memakai Subbab A sampai E dan menutup studi kasus.",
        "Menghitung sambungan sebagai bagian berluas, sehingga hasilnya kelebihan.",
        S3,
    ),
)
