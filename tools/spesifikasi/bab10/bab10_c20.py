# -*- coding: utf-8 -*-
"""bab10_c20.py — Bab 20 Buku 10: Studi Kasus Menghitung Akumulasi Langkah demi Langkah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Menghitung Akumulasi Langkah demi Langkah",
    "Bab terakhir ini menyatukan seluruh isi buku pada enam kasus. Setiap kasus disusun dengan urutan tetap: "
    "memahami besaran, memilih alat, menghitung, memeriksa, lalu melaporkan.",
    s(
        "Kasus satu: akumulasi dari laju yang diketahui rumusnya",
        "Pembaca mampu menghitung akumulasi dari laju berbentuk rumus, lalu memeriksa hasilnya melalui satuan dan "
        "apitan.",
        [
            "Urutan: besaran, alat, hitung, periksa, laporkan",
            "Satuan hasil sebagai hasil kali satuan laju dan waktu",
            "Kasus laju 3t² liter per menit pada [0, 2]",
        ],
        "Laju yang diketahui rumusnya diintegrasikan pada selang yang diminta. Pemeriksaan satuan dan apitan memastikan "
        "hasilnya masuk akal sebelum dilaporkan.",
        "Pertama tentukan besarannya, lalu integrasikan lajunya, kemudian periksa satuan dan besarnya, misalnya laju 3t² "
        "pada [0, 2].",
        "Contoh: laju 3t² liter per menit pada [0, 2] menghasilkan akumulasi 8 liter. Latihan: hitung akumulasi laju 4t "
        "pada [0, 3].",
        "Pembahasan tidak menambah aturan baru; seluruh alat sudah dibahas pada Bab 7 sampai Bab 9.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi kasus pembuka.",
        "Mengalikan laju dengan waktu tanpa integrasi, sehingga laju yang berubah diperlakukan sebagai tetap.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 kasus akumulasi.",
    ),
    s(
        "Kasus dua: akumulasi dari data laju terukur",
        "Pembaca mampu menaksir akumulasi dari tabel laju, lalu menyatakan ketelitiannya melalui pengapit.",
        [
            "Penaksiran melalui jumlah kiri dan kanan",
            "Pengapit sebagai pernyataan ketelitian",
            "Kasus laju terukur setiap menit",
        ],
        "Data laju yang terukur pada beberapa waktu tidak memberi nilai tepat. Penaksiran jumlah kiri dan kanan "
        "mengapit akumulasi sebenarnya, dan pengapit itulah yang dilaporkan.",
        "Pertama susun data, lalu hitung jumlah kiri dan kanan, kemudian apit hasilnya, misalnya data setiap menit.",
        "Contoh: data 2, 3, 5, 4 pada t = 0, 1, 2, 3 memberi jumlah kiri 15 dan kanan 19, sehingga akumulasinya "
        "terapit di antaranya. Latihan: hitung pengapit untuk data empat titik lain.",
        "Pembahasan tidak membahas pencocokan kurva; metode itu menjadi bahan Buku 08 Bab 2.",
        "Subbab ini memakai Bab 9 Subbab C dan menjadi kasus kedua.",
        "Melaporkan satu angka tanpa pengapit, sehingga pembaca mengira hasilnya tepat.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.4 akumulasi dari data.",
    ),
    s(
        "Kasus tiga: perpindahan dan jarak pada gerak bolak-balik",
        "Pembaca mampu membedakan perpindahan dari jarak tempuh pada satu grafik kecepatan, lalu menghitung keduanya.",
        [
            "Perpindahan sebagai integral bertanda",
            "Jarak tempuh sebagai integral nilai mutlak",
            "Kasus kecepatan 4 lalu −2",
        ],
        "Gerak yang berbalik arah memberi perpindahan yang lebih kecil daripada jarak tempuh. Keduanya dihitung dari "
        "kecepatan yang sama dengan perlakuan tanda yang berbeda.",
        "Pertama tentukan titik balik, lalu hitung kedua besaran, kemudian bandingkan hasilnya, misalnya kecepatan 4 "
        "lalu −2.",
        "Contoh: kecepatan 4 m/det selama 2 detik lalu −2 m/det selama 3 detik memberi perpindahan 2 m dan jarak "
        "tempuh 14 m. Latihan: hitung keduanya untuk kecepatan 3 lalu −1.",
        "Pembahasan tidak membahas gerak dua dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 14 Subbab A dan B dan menjadi kasus ketiga.",
        "Menganggap perpindahan sama dengan jarak tempuh, sehingga gerak yang berbalik arah tidak terhitung.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 kasus gerak.",
    ),
    s(
        "Kasus empat: integran sepotong pada soal nyata",
        "Pembaca mampu menghitung akumulasi dari laju yang rumusnya berganti, lalu memeriksa sambungan dan hasilnya.",
        [
            "Titik ganti rumus sebagai batas pemecahan",
            "Pemeriksaan hasil per bagian",
            "Kasus laju 2t lalu 6",
        ],
        "Laju yang rumusnya berganti menuntut pemecahan integral di titik ganti. Pemeriksaan per bagian menjaga agar "
        "kedua rumus dipakai pada selang yang benar.",
        "Pertama tentukan titik ganti, lalu pecah integral, kemudian jumlahkan hasilnya, misalnya laju 2t pada [0, 1] "
        "lalu 6 pada [1, 3].",
        "Contoh: laju 2t pada [0, 1] lalu 6 pada [1, 3] memberi akumulasi 1 + 12 = 13. Latihan: hitung untuk laju 3t "
        "lalu 2.",
        "Pembahasan tidak membahas laju dengan lebih dari dua rumus; polanya sama dan diulang.",
        "Subbab ini memakai Bab 12 Subbab A dan menjadi kasus keempat.",
        "Memakai satu rumus untuk seluruh selang, sehingga bagian yang memakai rumus lain dihitung salah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.3 laju sepotong.",
    ),
    s(
        "Kasus lima: memilih antara penilaian dan numerik",
        "Pembaca mampu memilih alat yang tepat pada dua integral berbeda, lalu menjelaskan alasan pilihannya.",
        [
            "Penilaian untuk integran dengan antiturunan tersedia",
            "Numerik untuk integran tanpa antiturunan tertutup",
            "Kasus ∫₀¹ x² dx dan ∫₀¹ e^{−x²} dx",
        ],
        "Pemilihan alat bergantung pada ketersediaan antiturunan. Alat yang salah membuat pekerjaan tidak selesai atau "
        "ketelitiannya tidak diketahui.",
        "Pertama periksa antiturunannya, lalu pilih alat, kemudian hitung dan periksa, misalnya e^{−x²} memerlukan "
        "numerik.",
        "Contoh: ∫₀¹ x² dx dinilai tepat sebagai 1/3, sedangkan ∫₀¹ e^{−x²} dx dihampiri secara numerik. Latihan: pilih "
        "alat untuk ∫₀¹ e^{x} dx.",
        "Pembahasan tidak menghitung nilai hampiran e^{−x²}; nilai itu menjadi bahan Buku 08 Bab 11.",
        "Subbab ini memakai Bab 15 dan Bab 16 dan menjadi kasus kelima.",
        "Memaksakan penilaian pada integran yang antiturunannya tidak tertutup, sehingga pekerjaan tidak pernah selesai.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 pemilihan alat numerik.",
    ),
    s(
        "Kasus enam: laporan akumulasi dan daftar periksa",
        "Pembaca mampu menyusun laporan akumulasi yang lengkap, lalu memeriksanya dengan daftar periksa sebelum "
        "diserahkan.",
        [
            "Enam butir daftar periksa laporan akumulasi",
            "Susunan laporan: besaran, model, hitung, periksa, tafsir",
            "Kasus laporan lengkap untuk satu laju",
        ],
        "Laporan akumulasi yang lengkap memuat besaran yang dicari, model lajunya, perhitungan, pemeriksaan, dan "
        "tafsiran hasilnya. Daftar periksa menjaga agar tidak ada bagian yang tertinggal.",
        "Pertama tuliskan besarannya, lalu model dan perhitungannya, kemudian pemeriksaan dan tafsirannya, misalnya "
        "laporan untuk laju 3t².",
        "Contoh: laporan untuk laju 3t² pada [0, 2] memuat hasil 8 liter beserta pemeriksaan satuannya. Latihan: susun "
        "laporan lengkap untuk laju 4t pada [0, 3].",
        "Pembahasan tidak menetapkan format baku; susunan yang dianjurkan bersifat praktis dan dapat disesuaikan.",
        "Subbab ini menutup Bab 20 dan menutup Buku 10 secara keseluruhan.",
        "Menyerahkan laporan tanpa daftar periksa, sehingga satuan dan selang sering tertinggal.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.4 pedoman pelaporan akumulasi.",
    ),
    s(
        "Penutup: kesiapan menuju teknik integrasi",
        "Pembaca mampu menilai kesiapan dirinya untuk Buku 11 berdasarkan daftar kemampuan yang sudah dilatih.",
        [
            "Tujuh kemampuan hasil belajar Buku 10",
            "Tanda kesiapan sebelum masuk Buku 11",
            "Latihan mandiri sebagai penutup",
        ],
        "Buku ini melatih tiga hal: membaca integral, menilainya, dan menghampirinya. Pembaca yang menguasai ketiganya "
        "siap mempelajari teknik integrasi yang lebih rumit.",
        "Pertama periksa daftar kemampuan, lalu tandai yang belum mantap, kemudian kerjakan latihan tambahan pada topik "
        "itu, misalnya menilai integral dengan substitusi tanpa bantuan.",
        "Contoh: pembaca yang dapat menilai integral dengan substitusi dan memeriksa hasilnya melalui numerik sudah siap "
        "masuk Buku 11. Latihan: tandai satu topik yang perlu diulang.",
        "Pembahasan tidak memberi ujian akhir; penilaian dilakukan melalui latihan mandiri dan pemeriksaan diri.",
        "Subbab ini menutup Buku 10 dan menyerahkan pembaca ke Buku 11 sampai Buku 14.",
        "Merasa siap karena pernah membaca, padahal belum pernah menilai integral dengan substitusi tanpa contoh.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), penutup Bab 5.",
    ),
)
