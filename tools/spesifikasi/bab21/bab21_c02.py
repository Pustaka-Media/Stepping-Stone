# -*- coding: utf-8 -*-
"""bab21_c02.py — Bab 2 Buku 21: Integral Garis Fungsi Skalar sepanjang Kurva."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 integral garis skalar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 integral garis fungsi skalar."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Line Integrals*, bagian integral skalar."

BAB = bab(
    "Integral Garis Fungsi Skalar sepanjang Kurva",
    "Bab ini mendefinisikan integral garis skalar sebagai akumulasi nilai fungsi sepanjang lintasan.",
    "Tanpa medan vektor dan tanpa kerja; keduanya menjadi milik Buku 24.",
    s(
        "Definisi melalui jumlah potongan busur",
        "Pembaca mampu menjelaskan definisi integral garis skalar, lalu menyusun jumlah potongan busurnya.",
        [
            "Pembagian kurva menjadi potongan busur",
            "Titik contoh pada setiap potongan",
            "Contoh f(x, y) = x pada ruas garis satuan",
        ],
        "Integral garis skalar menjumlahkan nilai fungsi di setiap potongan busur dikali panjang potongannya. Karena itu "
        "satuannya adalah satuan fungsi dikali satuan panjang.",
        "Pertama bagi kurvanya menjadi potongan, lalu ambil titik contoh pada setiap potongan, kemudian jumlahkan nilai fungsi "
        "dikali panjang potongannya, misalnya f(x, y) = x.",
        "Contoh: integral f(x, y) = x sepanjang ruas dari (0, 0) ke (1, 0) bernilai 1/2. Latihan: hitung integral f(x, y) = y "
        "sepanjang ruas yang sama.",
        "Pembahasan tidak membahas kekonvergenan jumlah untuk fungsi tak kontinu; fungsi selalu dianggap kontinu.",
        "Subbab ini memakai panjang busur Bab 1 dan jumlah Riemann Buku 10 Bab 1.",
        "Menjumlahkan nilai fungsi tanpa mengalikan panjang potongan, sehingga satuannya salah.",
        S1,
    ),
    s(
        "Bentuk penilaian dengan parameter",
        "Pembaca mampu menilai integral garis skalar dengan parameter, lalu memakai unsur ds yang benar.",
        [
            "Penggantian x, y, dan z dengan parameternya",
            "Unsur ds = ‖r′(t)‖ dt",
            "Contoh f(x, y) = x + y pada r(t) = (t, t)",
        ],
        "Integral garis skalar dinilai dengan mengganti peubahnya menurut parameter kurva dan mengalikan dengan panjang "
        "turunannya. Unsur ds itu membuat hasilnya tidak bergantung pada cara parameterisasi.",
        "Pertama ganti peubahnya, lalu hitung ‖r′(t)‖, kemudian integralkan pada batas parameternya, misalnya f(x, y) = x + y "
        "pada r(t) = (t, t).",
        "Contoh: integral x + y pada r(t) = (t, t) dengan 0 ≤ t ≤ 1 bernilai √2. Latihan: hitung integral x − y pada kurva yang "
        "sama.",
        "Pembahasan tidak membahas parameterisasi yang tidak halus; kurva selalu dianggap halus.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 1.",
        "Memakai dt sebagai unsur panjang, sehingga hasilnya tidak bergantung pada kecepatan tempuh.",
        S2,
    ),
    s(
        "Integral garis pada kurva ruang",
        "Pembaca mampu menilai integral garis pada kurva ruang, lalu memeriksa panjang turunannya pada tiga komponen.",
        [
            "Tiga komponen turunan parameter",
            "Unsur ds pada ruang",
            "Contoh f(x, y, z) = z pada heliks",
        ],
        "Pada kurva ruang, unsur ds memuat panjang turunan ketiga komponennya. Penilaiannya sama dengan kasus bidang, hanya "
        "jumlah komponennya bertambah.",
        "Pertama tuliskan parameternya, lalu hitung panjang turunannya, kemudian integralkan, misalnya f(x, y, z) = z pada "
        "heliks.",
        "Contoh: integral z pada heliks r(t) = (cos t, sin t, t) dengan 0 ≤ t ≤ 2π bernilai 2√2π² ≈ 27,9. Latihan: hitung integral x pada "
        "heliks yang sama.",
        "Pembahasan tidak membahas heliks dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.",
        "Subbab ini memakai Subbab B dan kurva ruang Buku 15 Bab 3.",
        "Menghitung panjang turunan dari dua komponen saja, sehingga unsur ds-nya terlalu kecil.",
        S3,
    ),
    s(
        "Kelinearan dan penjumlahan lintasan",
        "Pembaca mampu memakai kelinearan dan penjumlahan lintasan, lalu menilai integral tanpa menghitung ulang.",
        [
            "Kelinearan terhadap penjumlahan fungsi",
            "Penjumlahan integral pada dua ruas",
            "Contoh f = 1 + x pada dua ruas",
        ],
        "Integral garis skalar bersifat linear dan dapat dijumlahkan antarlintasan yang bersambung. Kedua sifat itu mempermudah "
        "perhitungan pada kurva bersegmen.",
        "Pertama pisahkan integrannya, lalu pecah lintasannya bila perlu, kemudian jumlahkan hasilnya, misalnya f = 1 + x pada "
        "dua ruas.",
        "Contoh: integral 1 + x pada ruas (0, 0) ke (1, 0) lalu ke (1, 1) bernilai 3,5. Latihan: hitung integral 2 + y pada "
        "lintasan yang sama.",
        "Pembahasan tidak membahas lintasan yang bertumpang tindih; lintasan yang dipakai selalu bersambung.",
        "Subbab ini memakai kelinearan Buku 19 Bab 6 dan Subbab A.",
        "Menjumlahkan panjang kedua ruas tanpa menghitung kontribusi fungsi pada tiap ruas.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan panjang lintasan",
        "Pembaca mampu memeriksa hasil dengan panjang lintasan, lalu menolak hasil di luar selangnya.",
        [
            "Taksiran dari nilai fungsi terkecil dan terbesar",
            "Perkalian dengan panjang lintasan",
            "Contoh f(x, y) = 2 + x y pada ruas satuan",
        ],
        "Hasil integral garis skalar terletak di antara nilai fungsi terkecil dan terbesarnya dikali panjang lintasan. Hasil "
        "di luar selang itu pasti keliru.",
        "Pertama hitung panjang lintasannya, lalu tentukan nilai fungsi terkecil dan terbesarnya, kemudian apit hasilnya, "
        "misalnya f = 2 + x y.",
        "Contoh: integral 2 + x y pada ruas dari (0, 0) ke (1, 1) bernilai √2·(2 + 1/3) ≈ 3,30. Latihan: apit hasil integral "
        "x y pada ruas yang sama.",
        "Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.",
        "Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab A sampai D.",
        "Membandingkan hasil dengan panjang lintasan saja tanpa mengalikan nilai fungsinya.",
        S2,
    ),
    s(
        "Kasus batas: fungsi tetap pada kurva tertutup",
        "Pembaca mampu menangani fungsi tetap pada kurva tertutup, lalu memeriksa hasilnya dengan keliling.",
        [
            "Integral fungsi tetap sama dengan nilai dikali panjang",
            "Keliling lingkaran sebagai panjang kurva",
            "Contoh f = 3 pada lingkaran berjari-jari 2",
        ],
        "Integral fungsi tetap sepanjang kurva sama dengan nilai fungsi dikali panjang kurvanya. Pada kurva tertutup, panjang "
        "itu adalah kelilingnya.",
        "Pertama hitung panjang kurvanya, lalu kalikan dengan nilai fungsinya, kemudian periksa hasilnya, misalnya f = 3 pada "
        "lingkaran berjari-jari 2.",
        "Contoh: integral f = 3 pada lingkaran berjari-jari 2 bernilai 3·4π = 12π. Latihan: hitung integral f = 5 pada lingkaran "
        "berjari-jari 1.",
        "Pembahasan tidak membahas kurva tertutup dengan banyak lilitan; bentuk itu dihitung per lilitan.",
        "Subbab ini memakai Subbab A dan menutup rangkaian definisi integral garis skalar.",
        "Mengintegralkan fungsi tetap sebagai nol pada kurva tertutup karena titik awalnya berimpit dengan titik akhirnya.",
        S3,
    ),
)
