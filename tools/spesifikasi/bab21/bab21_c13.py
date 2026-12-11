# -*- coding: utf-8 -*-
"""bab21_c13.py — Bab 13 Buku 21: Proyeksi Permukaan pada Bidang Koordinat dan Batasnya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 proyeksi permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 proyeksi dan batas."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Projecting Surfaces*."

BAB = bab(
    "Proyeksi Permukaan pada Bidang Koordinat dan Batasnya",
    "Bab ini melatih memilih bidang proyeksi yang membuat batas integrasi paling sederhana.",
    "Tanpa penggantian peubah umum; proyeksi dipakai untuk menyusun batas integral permukaan.",
    s(
        "Memilih bidang proyeksi",
        "Pembaca mampu memilih bidang proyeksi, lalu menjelaskan alasan pilihannya.",
        [
            "Proyeksi pada xy, yz, atau xz",
            "Pilihan yang menghindari proyeksi berupa garis",
            "Contoh bidang tegak x = 1",
        ],
        "Bidang proyeksi dipilih agar hasil proyeksinya berupa wilayah berdimensi dua, bukan garis. Bidang yang tegak terhadap "
        "suatu arah tidak boleh diproyeksikan pada bidang yang memuat arah itu.",
        "Pertama periksa kemiringan permukaannya, lalu pilih bidang proyeksinya, kemudian susun batasnya, misalnya bidang tegak "
        "x = 1.",
        "Contoh: bidang x = 1 diproyeksikan pada bidang yz, bukan pada bidang xy. Latihan: pilih bidang proyeksi untuk bidang "
        "y = 3.",
        "Pembahasan tidak membahas proyeksi miring; bidang proyeksi selalu bidang koordinat.",
        "Subbab ini memakai Subbab F Bab 10 serta bidang koordinat pada Buku 15 Bab 1.",
        "Memproyeksikan bidang tegak pada bidang yang memuat arahnya, sehingga proyeksinya menjadi garis.",
        S1,
    ),
    s(
        "Batas proyeksi pada bidang koordinat",
        "Pembaca mampu menyusun batas proyeksi, lalu memeriksa bentuknya pada bidang yang dipilih.",
        [
            "Batas dari persamaan permukaan lain",
            "Irisan dua permukaan sebagai batas",
            "Contoh bola dan bidang z = 1",
        ],
        "Batas proyeksi berasal dari irisan permukaan yang dihitung dengan permukaan pembatas lainnya. Irisan itu diproyeksikan "
        "pada bidang yang dipilih.",
        "Pertama cari irisan permukaannya, lalu proyeksikan irisannya, kemudian susun batasnya, misalnya bola dan bidang z = 1.",
        "Contoh: bola berjari-jari 2 yang dipotong bidang z = 1 memproyeksikan cakram berjari-jari √3. Latihan: tentukan batas "
        "proyeksi bola itu yang dipotong bidang z = 0.",
        "Pembahasan tidak membahas irisan yang menghasilkan dua kurva terpisah; bentuk itu dipecah.",
        "Subbab ini memakai Subbab A serta irisan permukaan pada Buku 20 Bab 10.",
        "Memakai jari-jari bola sebagai batas proyeksi, sehingga bagian yang terpotong ikut terhitung.",
        S2,
    ),
    s(
        "Unsur luas pada proyeksi miring",
        "Pembaca mampu menghitung unsur luas pada proyeksi miring, lalu menjelaskan faktor pembesarnya.",
        [
            "Faktor akar dari kemiringan",
            "Perbandingan luas proyeksi dan luas permukaan",
            "Contoh bidang miring di atas persegi",
        ],
        "Unsur luas pada proyeksi miring lebih besar daripada unsur luas proyeksinya. Faktor pembesarnya adalah akar dari satu "
        "ditambah kuadrat turunan parsialnya.",
        "Pertama hitung faktor kemiringannya, lalu kalikan dengan unsur proyeksi, kemudian integralkan, misalnya bidang miring.",
        "Contoh: bidang z = 2x + 3y di atas persegi satuan memiliki luas √14 kali luas proyeksinya. Latihan: hitung faktor itu "
        "untuk bidang z = x − y.",
        "Pembahasan tidak membahas permukaan yang menutupi proyeksinya lebih dari sekali; bentuk itu dipecah.",
        "Subbab ini memakai Subbab A serta unsur luas pada Bab 10.",
        "Memakai unsur proyeksi tanpa faktor kemiringan, sehingga luasnya terlalu kecil.",
        S3,
    ),
    s(
        "Proyeksi untuk permukaan implisit sederhana",
        "Pembaca mampu memproyeksikan permukaan implisit sederhana, lalu menyusun integralnya.",
        [
            "Bentuk implisit F(x, y, z) = 0",
            "Penyelesaian z secara eksplisit",
            "Contoh z² + x² = 1",
        ],
        "Permukaan implisit sederhana dapat diselesaikan menjadi bentuk eksplisit pada satu peubah. Penyelesaian itu memilih "
        "bidang proyeksi yang sesuai.",
        "Pertama selesaikan persamaannya, lalu tentukan cabang yang dipakai, kemudian susun integralnya, misalnya z² + x² = 1.",
        "Contoh: permukaan z² + x² = 1 memberi dua cabang z = ±√(1 − x²) pada proyeksi bidang xy. Latihan: tentukan cabang "
        "untuk y² + z² = 4.",
        "Pembahasan tidak membahas permukaan implisit yang tidak dapat diselesaikan; bentuk itu memakai parameterisasi Bab 11.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 10.",
        "Mengambil satu cabang saja pada permukaan yang memiliki dua cabang, sehingga luasnya setengah.",
        S1,
    ),
    s(
        "Pemeriksaan batas proyeksi",
        "Pembaca mampu memeriksa batas proyeksi, lalu mencocokkannya dengan ukuran geometrinya.",
        [
            "Pemeriksaan dengan irisan mendatar",
            "Pemeriksaan dengan gambar potongan",
            "Contoh kerucut terpotong",
        ],
        "Batas proyeksi diperiksa dengan membandingkannya pada beberapa ketinggian. Batas yang mengecil sesuai potongan "
        "geometrinya menandakan susunannya benar.",
        "Pertama ambil beberapa ketinggian, lalu periksa jari-jari irisannya, kemudian cocokkan dengan batas proyeksinya, "
        "misalnya kerucut terpotong.",
        "Contoh: kerucut terpotong antara z = 1 dan z = 2 memiliki batas proyeksi berupa cincin berjari-jari 1 dan 2. Latihan: "
        "periksa batas proyeksi kerucut antara z = 0 dan z = 3.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan dengan potongan mendatar.",
        "Subbab ini memakai Subbab B dan geometri kerucut Buku 20 Bab 9.",
        "Menerima batas proyeksi yang tidak berubah terhadap ketinggian pada bangun yang mengecil.",
        S2,
    ),
    s(
        "Kasus batas: proyeksi yang bertumpuk",
        "Pembaca mampu mengenali proyeksi yang bertumpuk, lalu memecah permukaannya per bagian.",
        [
            "Dua cabang yang menutupi proyeksi yang sama",
            "Pemecahan per cabang",
            "Contoh bola penuh",
        ],
        "Permukaan yang menutupi proyeksinya dua kali harus dipecah menjadi dua bagian. Pada bola penuh, bagian atas dan bawah "
        "menutupi cakram yang sama.",
        "Pertama kenali bagian yang bertumpuk, lalu pecah permukaannya, kemudian jumlahkan hasilnya, misalnya bola penuh.",
        "Contoh: bola penuh diproyeksikan pada cakram yang sama oleh bagian atas dan bawahnya sehingga dipecah dua. Latihan: "
        "periksa proyeksi permukaan z² = x² + y² dengan z ≥ 0.",
        "Pembahasan tidak membahas proyeksi yang bertumpuk lebih dari dua kali; bentuk itu dipecah berulang.",
        "Subbab ini memakai Subbab A sampai E serta menutup rangkaian proyeksi.",
        "Mengintegralkan sekali pada proyeksi yang ditutupi dua kali, sehingga hasilnya setengah.",
        S3,
    ),
)
