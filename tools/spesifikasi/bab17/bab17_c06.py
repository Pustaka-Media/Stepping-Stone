# -*- coding: utf-8 -*-
"""bab17_c06.py — Bab 6 Buku 17: Bidang Singgung pada Permukaan Implisit."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung implisit."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 permukaan implisit."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 bidang singgung F = 0."

BAB = bab(
    "Bidang Singgung pada Permukaan Implisit",
    "Bab ini memperoleh bidang singgung permukaan F(x, y, z) = 0 memakai tiga turunan parsialnya. Rumus gradien ruang "
    "hanya menjamin bidang singgung bila gradiennya tidak nol, karena pada titik itu permukaan dapat singular.",
    "Tanpa pembahasan klasifikasi titik singular dan tanpa bidang singgung orde dua; keduanya di luar cakupan bab ini.",
    s(
        "Gradien ruang dari permukaan implisit",
        "Pembaca mampu menyusun gradien ruang dari permukaan implisit, lalu menghitungnya di satu titik.",
        [
            "Tiga komponen turunan parsial F",
            "Penulisan F sebagai selisih fungsi dan konstanta",
            "Contoh bola x² + y² + z² = 9",
        ],
        "Gradien ruang permukaan implisit berkomponen F_x, F_y, dan F_z. Permukaan ditulis lebih dahulu sebagai F = 0 agar "
        "ketiga komponennya terbaca.",
        "Pertama tulis F = 0, lalu hitung ketiga turunan parsialnya, kemudian susun vektornya, misalnya bola memberi "
        "(2x, 2y, 2z).",
        "Contoh: permukaan x² + y² + z² = 9 memiliki gradien ruang (2x, 2y, 2z), sehingga di (1, 2, 2) nilainya (2, 4, 4). "
        "Latihan: susun gradien ruang permukaan x y z = 6.",
        "Pembahasan tidak membahas permukaan yang tidak dapat ditulis sebagai F = 0 di sekitar titik; bentuk itu dibahas "
        "pada Subbab E.",
        "Subbab ini memakai turunan parsial Buku 16 Bab 12 dan bola Bab 2 Buku 15.",
        "Memakai konstanta ruas kanan sebagai komponen gradien, padahal konstanta tidak menurunkan apa pun.",
        S1,
    ),
    s(
        "Persamaan bidang singgung dari gradien ruang",
        "Pembaca mampu menyusun persamaan bidang singgung implisit, lalu memeriksanya dengan tiga titik koordinat.",
        [
            "Bentuk F_x (x − a) + F_y (y − b) + F_z (z − c) = 0",
            "Pemeriksaan dengan tiga titik potong",
            "Contoh bola x² + y² + z² = 9 di (1, 2, 2)",
        ],
        "Bidang singgung permukaan implisit memakai gradien ruang sebagai koefisien dan selisih koordinat titik singgung. "
        "Pemeriksaannya dilakukan dengan titik potong sumbu yang mudah dihitung.",
        "Pertama hitung gradien ruangnya di titik singgung, lalu susun persamaannya, kemudian periksa titik potongnya, "
        "misalnya bola di (1, 2, 2) memberi x + 2y + 2z = 9.",
        "Contoh: permukaan x² + y² + z² = 9 di titik (1, 2, 2) memiliki bidang singgung x + 2y + 2z = 9. Latihan: susun "
        "bidang singgung permukaan yang sama di (3, 0, 0).",
        "Pembahasan tidak membahas bidang singgung di titik dengan gradien nol; titik itu dibahas pada Subbab E.",
        "Subbab ini memakai Subbab A dan bidang datar Bab 13 Buku 15.",
        "Menuliskan persamaan dengan tanda sama dengan nilai fungsi, padahal bidang singgung implisit memakai nol.",
        S2,
    ),
    s(
        "Bidang singgung bola dan pemeriksaan jari-jari",
        "Pembaca mampu menyusun bidang singgung bola, lalu memeriksa jarak pusat ke bidang itu sama dengan jari-jarinya.",
        [
            "Bidang singgung bola di satu titik",
            "Jarak pusat ke bidang singgung sama dengan jari-jari",
            "Contoh bola berjari-jari 3 di (1, 2, 2)",
        ],
        "Bidang singgung bola berjarak sama dengan jari-jari dari pusat bola. Sifat itu menjadi pemeriksa kuat atas hasil "
        "bidang singgung yang disusun.",
        "Pertama susun bidang singgungnya, lalu hitung jarak pusat ke bidang itu, kemudian bandingkan dengan jari-jarinya, "
        "misalnya x + 2y + 2z = 9 berjarak 3 dari titik asal.",
        "Contoh: bidang singgung x + 2y + 2z = 9 pada bola x² + y² + z² = 9 berjarak 3 dari pusat, sama dengan jari-jari "
        "bolanya. Latihan: periksa bidang singgung bola berjari-jari 5 di titik (3, 4, 0).",
        "Pembahasan tidak membahas bidang singgung pada elipsoid selain sebagai contoh rumus; pemeriksaan jari-jari hanya "
        "berlaku pada bola.",
        "Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15.",
        "Menyimpulkan bidang singgung benar tanpa memeriksa jaraknya, sehingga kekeliruan tanda tidak terdeteksi.",
        S3,
    ),
    s(
        "Bidang singgung silinder dan kerucut",
        "Pembaca mampu menyusun bidang singgung silinder dan kerucut, lalu membedakan bentuknya dari bidang singgung "
        "bola.",
        [
            "Bidang singgung silinder yang sejajar sumbunya",
            "Bidang singgung kerucut yang miring",
            "Contoh x² + z² = 9 dan z² = x² + y²",
        ],
        "Bidang singgung silinder memuat arah panjang silindernya, sedangkan bidang singgung kerucut miring mengikuti "
        "kemiringan permukaannya. Keduanya disusun dengan rumus gradien ruang yang sama.",
        "Pertama tulis permukaannya sebagai F = 0, lalu hitung gradien ruangnya di titik itu, kemudian susun bidangnya, "
        "misalnya silinder x² + z² = 9 di (3, 0, 0) memberi x = 3.",
        "Contoh: silinder x² + z² = 9 di titik (3, 0, 0) memiliki bidang singgung x = 3 yang sejajar sumbu y. Latihan: "
        "susun bidang singgung kerucut z² = x² + y² di (0, 3, 3).",
        "Pembahasan tidak membahas bidang singgung di puncak kerucut; di puncak itu gradien ruangnya nol.",
        "Subbab ini memakai silinder Bab 7 dan kerucut Bab 8 Buku 15.",
        "Menyusun bidang singgung silinder sebagai bidang miring, padahal bidangnya sejajar sumbu panjang silinder.",
        S1,
    ),
    s(
        "Kasus batas: gradien ruang nol dan permukaan singular",
        "Pembaca mampu menentukan titik dengan gradien ruang nol, lalu menjelaskan mengapa bidang singgungnya tidak "
        "terjamin.",
        [
            "Gradien ruang nol pada titik singular",
            "Bidang singgung yang tidak dapat ditentukan",
            "Contoh kerucut di puncaknya",
        ],
        "Pada titik dengan gradien ruang nol, rumus bidang singgung tidak memberi bidang yang terjamin. Titik seperti itu "
        "disebut singular, dan bentuk permukaan di sekitarnya perlu diperiksa terpisah.",
        "Pertama hitung gradien ruangnya, lalu cari titik yang membuatnya nol, kemudian periksa bentuk permukaannya, "
        "misalnya kerucut memberi puncak di titik asal.",
        "Contoh: kerucut z² = x² + y² memiliki gradien ruang nol di titik asal, sehingga bidang singgungnya tidak terjamin "
        "di sana. Latihan: periksa gradien ruang silinder x² + z² = 9 di (0, 0, 0).",
        "Pembahasan tidak mengklasifikasikan jenis singularitas; klasifikasi itu memerlukan turunan orde dua ruang.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung implisit.",
        "Menerapkan rumus bidang singgung pada titik singular, sehingga diperoleh persamaan yang tidak bermakna.",
        S2,
    ),
)
