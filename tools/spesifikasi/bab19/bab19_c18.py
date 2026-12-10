# -*- coding: utf-8 -*-
"""bab19_c18.py — Bab 18 Buku 19: Latihan Terpadu Integral Lipat Tiga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 latihan campuran tiga dimensi."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*."

BAB = bab(
    "Latihan Terpadu Integral Lipat Tiga",
    "Bab ini melatih memilih urutan integrasi dan memotong wilayah ruang yang tidak seragam.",
    "Tanpa koordinat silinder dan bola; seluruh latihan memakai koordinat kartesius.",
    s(
        "Memilih urutan integrasi",
        "Pembaca mampu memilih urutan integrasi, lalu menjelaskan alasan pilihannya.",
        [
            "Perbandingan batas pada tiap urutan",
            "Jumlah batas konstan sebagai patokan",
            "Contoh tetrahedron 0 ≤ z ≤ 1 − x − y",
        ],
        "Latihan pemilihan urutan menuntut perbandingan bentuk batas pada beberapa urutan. Urutan dengan batas paling "
        "sederhana dipilih lebih dahulu.",
        "Pertama daftar urutan yang mungkin, lalu bandingkan batasnya, kemudian pilih yang paling sederhana, misalnya "
        "tetrahedron 0 ≤ z ≤ 1 − x − y.",
        "Contoh: tetrahedron 0 ≤ z ≤ 1 − x − y memiliki volume 1/6 dan paling mudah dihitung pada urutan dz dy dx. Latihan: "
        "hitung volume tetrahedron 0 ≤ z ≤ 2 − x − y.",
        "Pembahasan tidak membahas enam urutan sekaligus untuk setiap soal; latihan dibatasi pada dua urutan pembanding.",
        "Subbab ini memakai Subbab A Bab 13 dan volume benda ruang Bab 11.",
        "Memilih urutan yang batas luarnya memuat peubah, sehingga hasilnya tidak selesai.",
        S1,
    ),
    s(
        "Volume benda bersisi miring",
        "Pembaca mampu menghitung volume benda bersisi miring, lalu memeriksanya dengan rumus limas.",
        [
            "Batas z bergantung dua peubah",
            "Pemeriksaan dengan rumus limas",
            "Contoh limas dengan alas 2 × 2 dan tinggi 2",
        ],
        "Latihan volume bersisi miring memakai batas z yang bergantung x dan y. Hasilnya diperiksa dengan rumus limas bila "
        "bendanya berbentuk limas.",
        "Pertama tentukan batas z-nya, lalu susun batas alasnya, kemudian hitung dan periksa dengan rumus limas, misalnya "
        "limas beralas 2 × 2 dan tinggi 2.",
        "Contoh: limas beralas 2 × 2 dan tinggi 2 memiliki volume 8/3, sama dengan hasil integral lipat tiganya. Latihan: "
        "hitung volume limas beralas 3 × 3 dan tinggi 3.",
        "Pembahasan tidak membahas benda dengan dua sisi miring berbeda; bentuk itu dipecah.",
        "Subbab ini memakai Subbab D Bab 11 dan volume limas Buku 13 Bab 2.",
        "Memakai batas z konstan, sehingga bendanya berubah menjadi prisma.",
        S2,
    ),
    s(
        "Massa benda berkepadatan ruang",
        "Pembaca mampu menghitung massa benda berkepadatan ruang, lalu memeriksanya dengan taksiran selang.",
        [
            "Kepadatan sebagai fungsi tiga peubah",
            "Taksiran massa dari kepadatan terkecil dan terbesar",
            "Contoh kepadatan z² pada kubus satuan",
        ],
        "Latihan massa benda ruang memakai kepadatan tiga peubah sebagai integran. Hasilnya diperiksa dengan mengalikan "
        "volume benda dengan kepadatan terkecil dan terbesarnya.",
        "Pertama hitung massanya, lalu tentukan kepadatan terkecil dan terbesarnya, kemudian apit hasilnya, misalnya "
        "kepadatan z² pada kubus satuan.",
        "Contoh: kepadatan z² pada kubus satuan memberi massa 1/3, terletak antara 0 dan 1 sesuai taksiran. Latihan: hitung "
        "massa kepadatan z³ pada kubus yang sama.",
        "Pembahasan tidak membahas benda berkepadatan tidak kontinu; kepadatan selalu kontinu.",
        "Subbab ini memakai massa benda ruang Bab 12 dan taksiran Bab 6.",
        "Mengalikan kepadatan rata-rata dengan volume tanpa memeriksa sebarannya, sehingga hasilnya menyimpang.",
        S3,
    ),
    s(
        "Pusat massa benda ruang",
        "Pembaca mampu menentukan pusat massa benda ruang, lalu memeriksa letaknya di dalam benda.",
        [
            "Tiga momen terhadap bidang koordinat",
            "Pusat massa pada benda simetris",
            "Contoh kepadatan z pada kubus satuan",
        ],
        "Latihan pusat massa benda ruang menuntut massa dan tiga momennya. Pada benda simetris, sebagian koordinatnya dapat "
        "disimpulkan tanpa perhitungan.",
        "Pertama manfaatkan simetri, lalu hitung massa dan momen yang diperlukan, kemudian bagi dengan massanya, misalnya "
        "kepadatan z pada kubus satuan.",
        "Contoh: kepadatan z pada kubus satuan memberi pusat massa (1/2; 1/2; 2/3) karena dua koordinatnya simetris. Latihan: "
        "tentukan pusat massa kepadatan z pada balok 1 × 1 × 2.",
        "Pembahasan tidak membahas benda tanpa simetri pada ketiga arah; latihan dibatasi pada benda simetris.",
        "Subbab ini memakai pusat massa Bab 12 dan simetri Bab 6.",
        "Mengabaikan simetri lalu salah menetapkan koordinat momen yang harusnya nol.",
        S1,
    ),
    s(
        "Memecah benda ruang",
        "Pembaca mampu memecah benda ruang, lalu menjumlahkan volume tiap bagiannya.",
        [
            "Bidang pemecah di dalam benda",
            "Dua integral lipat tiga yang dijumlahkan",
            "Contoh kerucut terpancung",
        ],
        "Latihan pemecahan benda ruang memecah benda pada bidang tertentu. Batas tiap bagian ditulis terpisah, lalu "
        "volumenya dijumlahkan.",
        "Pertama tentukan bidang pemecahnya, lalu susun batas tiap bagian, kemudian jumlahkan hasilnya, misalnya kerucut "
        "terpancung setinggi 2 dengan jari-jari 1 dan 2.",
        "Contoh: kerucut terpancung dengan jari-jari bawah 2, jari-jari atas 1, dan tinggi 2 memiliki volume 14π/3. Latihan: "
        "hitung volume kerucut terpancung dengan jari-jari 3 dan 1 serta tinggi 3.",
        "Pembahasan tidak membahas bidang pemecah miring; bentuk itu memerlukan penggantian peubah.",
        "Subbab ini memakai pemecahan wilayah Bab 14 dan volume Bab 11.",
        "Menuliskan satu batas z untuk benda yang batas atasnya berganti, sehingga sebagian bendanya hilang.",
        S2,
    ),
    s(
        "Verifikasi hasil latihan tiga dimensi",
        "Pembaca mampu memverifikasi hasil latihannya, lalu memperbaiki jawaban yang gagal diperiksa.",
        [
            "Pemeriksaan satuan dan volume",
            "Perbandingan dengan rumus bangun ruang",
            "Contoh volume tetrahedron 1/6",
        ],
        "Setiap jawaban tiga dimensi diperiksa satuannya, batas volumenya, dan rumus bangun pembandingnya. Jawaban yang gagal "
        "salah satu pemeriksaan diperbaiki.",
        "Pertama periksa satuannya, lalu bandingkan dengan rumus bangun pembanding, kemudian periksa batas volumenya, misalnya "
        "volume tetrahedron 1/6.",
        "Contoh: volume tetrahedron 1/6 lebih kecil daripada kotak satuan yang memuatnya, sehingga masuk akal. Latihan: "
        "periksa hasil 2 untuk volume tetrahedron pada kotak satuan.",
        "Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan tiga dimensi.",
        "Menerima volume yang lebih besar daripada bangun pemuatnya karena langkah integralnya rapi.",
        S3,
    ),
)
