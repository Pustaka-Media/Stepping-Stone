# -*- coding: utf-8 -*-
"""bab06_c14.py — Bab 14 Buku 06: Analisis Lengkap Fungsi Rasional."""

from _umum import bab, s

BAB = bab(
    "Analisis Lengkap Fungsi Rasional",
    "Bab ini menjalankan seluruh langkah analisis kualitatif pada satu keluarga fungsi, yaitu fungsi "
    "rasional. Seluruh alat dari Bab 2 sampai Bab 13 dipakai bersama, dan hasil akhirnya satu sketsa "
    "yang setiap cirinya dapat diperiksa terhadap limit atau turunan.",
    s(
        "Urutan lengkap analisis fungsi rasional",
        "Pembaca mampu menyusun daftar periksa baku untuk analisis lengkap fungsi rasional, lalu "
        "menjalankannya secara berurutan.",
        [
            "Enam langkah baku: domain, pembuat nol, asimtot tegak, asimtot datar atau miring, turunan pertama, turunan kedua",
            "Alasan urutan itu dipakai, yaitu asimtot memecah domain sebelum arah kurva ditentukan",
            "Contoh f(x) = (x² − 1)/(x² − 4) yang dijalankan langkah demi langkah",
        ],
        "Daftar periksa baku adalah urutan pemeriksaan yang tetap untuk setiap fungsi rasional. "
        "Urutannya disusun supaya penggal domain sudah tersedia sebelum arah kurva ditetapkan.",
        "Pertama tetapkan domain dan titik terlarang, lalu cari pembuat nol dan asimtot, kemudian "
        "turunkan sekali dan dua kali, lalu susun tabel tanda gabungan, misalnya "
        "f(x) = (x² − 1)/(x² − 4) berdomain tanpa ±2 dengan pembuat nol di ±1.",
        "Contoh: f(x) = (x² − 1)/(x² − 4) mempunyai asimtot tegak x = ±2 dan asimtot datar y = 1, "
        "dengan pembuat nol di x = ±1. Latihan: jalankan enam langkah itu pada f(x) = x/(x² − 9).",
        "Daftar periksa ini khusus fungsi rasional dengan pembilang dan penyebut polinomial; fungsi "
        "transenden memakai urutan yang sama dengan tambahan pemeriksaan hierarki pertumbuhan Bab 13.",
        "Subbab ini merangkum Bab 2 sampai Bab 13 dalam satu urutan kerja yang dipakai sampai Bab 20.",
        "Menurunkan fungsi sebelum memecah domain pada asimtot tegak, sehingga tanda turunan dibaca "
        "pada selang yang sebenarnya terpotong.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "langkah-langkah menggambar kurva.",
    ),
    s(
        "Menyusun tabel tanda gabungan lengkap",
        "Pembaca mampu menyusun satu tabel tanda yang memuat tanda f, f′, dan f″, lalu membacanya "
        "sebagai bentuk kurva pada setiap selang.",
        [
            "Kolom tabel untuk selang, tanda f, tanda f′, tanda f″, dan bentuk ruas",
            "Pembacaan gabungan: naik-cekung ke atas, naik-cekung ke bawah, dan seterusnya",
            "Contoh tabel untuk f(x) = (x + 1)/(x − 1)",
        ],
        "Tabel tanda gabungan adalah tabel yang menampung tanda fungsi, turunan pertama, dan turunan "
        "kedua pada setiap selang. Satu baris tabel langsung memberi bentuk ruas kurva pada selang itu.",
        "Pertama susun titik pemecah selang dari semua hasil sebelumnya, lalu isi tanda tiap baris pada "
        "setiap selang, kemudian terjemahkan gabungan tandanya menjadi kata, misalnya f(x) = (x + 1)/(x "
        "− 1) turun dan cekung ke bawah di seluruh penggalnya.",
        "Contoh: f(x) = (x + 1)/(x − 1) memberi f′ = −2/(x − 1)² yang selalu negatif dan f″ = 4/(x − 1)³ "
        "yang negatif untuk x < 1 dan positif untuk x > 1. Latihan: susun tabel tanda "
        "f(x) = (x² + 1)/(x − 1).",
        "Tabel ini hanya menampung tanda, bukan nilai; nilai di titik penanda tetap dihitung terpisah "
        "seperti pada Bab 5 Subbab A.",
        "Subbab ini memakai tabel tanda Bab 5 Subbab D dan melengkapinya dengan kolom turunan kedua.",
        "Mengisi tabel dengan nilai fungsi, bukan tanda, sehingga pembacaan bentuk ruas menjadi tidak "
        "mungkin.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 tabel tanda gabungan fungsi "
        "rasional.",
    ),
    s(
        "Contoh lengkap: fungsi rasional dengan titik lubang",
        "Pembaca mampu menganalisis fungsi rasional yang memuat faktor sekutu, lalu membedakan titik "
        "lubang dari asimtot tegak pada sketsa akhirnya.",
        [
            "Penyederhanaan fungsi dengan faktor sekutu sebelum analisis",
            "Penandaan titik lubang sebagai bulatan kosong pada sketsa",
            "Contoh f(x) = (x² − 1)/(x − 1) yang hanya titik lubang di x = 1",
        ],
        "Titik lubang adalah titik yang hilang dari domain karena faktor sekutu, tetapi nilainya "
        "berhingga dan dapat dihitung dari bentuk sederhananya. Titik lubang digambar sebagai bulatan "
        "kosong, bukan garis asimtot.",
        "Pertama faktorkan dan sederhanakan, lalu catat titik yang hilang dari domain, kemudian hitung "
        "nilai batas di titik itu, misalnya f(x) = (x² − 1)/(x − 1) sama dengan x + 1 kecuali di x = 1 "
        "yang bernilai batas 2.",
        "Contoh: f(x) = (x² − 1)/(x − 1) berbentuk garis y = x + 1 dengan lubang di (1; 2), sedangkan "
        "f(x) = (x² − 1)/(x − 1)² mempunyai asimtot tegak di x = 1. Latihan: analisis "
        "f(x) = (x² − 4)/(x² − 4x + 4).",
        "Pembahasan titik lubang sudah disinggung pada Bab 8 Subbab A; di sini titik itu ditempatkan "
        "dalam analisis lengkap dan sketsa akhirnya.",
        "Subbab ini memakai Bab 8 Subbab A dan melengkapi Subbab A serta B.",
        "Menggambar garis asimtot tegak pada titik lubang, sehingga sketsa memuat garis yang seharusnya "
        "tidak ada.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 titik lubang pada grafik "
        "fungsi rasional.",
    ),
    s(
        "Sketsa akhir yang dapat diperiksa",
        "Pembaca mampu menghasilkan sketsa akhir fungsi rasional beserta daftar ciri yang dapat "
        "diperiksa satu per satu terhadap hasil hitungan.",
        [
            "Penempatan semua garis bantu sebelum menggambar ruas",
            "Pemeriksaan setiap ruas terhadap tabel tanda Subbab B",
            "Contoh sketsa f(x) = (x² + 1)/(x − 1) beserta daftar cirinya",
        ],
        "Sketsa akhir yang dapat diperiksa adalah gambar yang setiap cirinya, yaitu asimtot, titik "
        "potong, arah, dan kecekungan, dapat dicocokkan kembali dengan hasil hitungan. Gambar semacam "
        "itu memuat daftar ciri di sampingnya.",
        "Pertama gambar semua garis bantu, lalu gambar ruas sesuai tabel tanda, kemudian periksa setiap "
        "ruas terhadap tabel dan tulis daftar cirinya, misalnya f(x) = (x² + 1)/(x − 1) mempunyai "
        "asimtot miring y = x + 1 dan asimtot tegak x = 1.",
        "Contoh: f(x) = (x² + 1)/(x − 1) turun pada (−1, 1) dan naik di luar selang itu dengan maksimum "
        "lokal di x = −1, serta tidak mempunyai titik belok karena f″ = 4/(x − 1)³ tidak pernah nol. "
        "Latihan: buat sketsa akhir f(x) = (x² − 4)/x beserta daftar cirinya.",
        "Sketsa ini hanya menuntut ciri yang sudah dihitung, bukan ketepatan posisi setiap titik; "
        "penggambaran dengan bantuan perangkat lunak dibahas pada Bab 17.",
        "Subbab ini memakai Bab 5 Subbab A sampai D dan Bab 7 Subbab D untuk menghasilkan satu gambar "
        "yang dapat diperiksa.",
        "Menambahkan ciri yang tidak berasal dari hitungan, misalnya titik belok yang ditambahkan tanpa dasar hitungan supaya "
        "gambar tampak lebih lengkung.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 sketsa "
        "akhir beserta daftar ciri.",
    ),
    s(
        "Kasus batas: fungsi rasional berderajat tinggi",
        "Pembaca mampu menganalisis fungsi rasional dengan pembilang dan penyebut berderajat tinggi "
        "tanpa memfaktorkan seluruhnya, dengan memanfaatkan pengaruh suku berderajat tertinggi.",
        [
            "Pembacaan asimtot dari suku berderajat tertinggi saja",
            "Pemeriksaan tanda melalui uji titik ketika akar tidak dapat dihitung tepat",
            "Contoh f(x) = (x³ + 1)/(x² − 1) yang mempunyai asimtot miring",
        ],
        "Fungsi rasional berderajat tinggi adalah fungsi dengan pembilang atau penyebut berderajat tiga "
        "atau lebih. Asimtot dan perilaku ujungnya masih dapat dibaca dari suku berderajat tertinggi, "
        "walaupun akarnya sukar dihitung tepat.",
        "Pertama bandingkan derajat pembilang dan penyebut untuk menetapkan jenis asimtotnya, lalu uji "
        "beberapa titik untuk menetapkan tanda, kemudian susun tabel tanda secara perkiraan, misalnya "
        "f(x) = (x³ + 1)/(x² − 1) berasimtot miring y = x.",
        "Contoh: f(x) = (x³ + 1)/(x² − 1) berasimtot tegak x = ±1 dan asimtot miring y = x, dengan "
        "pembuat nol di x = −1. Latihan: tentukan jenis asimtot f(x) = (x⁴ + 1)/(x³ − x).",
        "Pembahasan berhenti pada penentuan asimtot dan tanda; akar berderajat tinggi yang tidak dapat "
        "dihitung tepat hanya ditandai secara perkiraan, dan pemakaian alat hitung untuk itu dibahas "
        "pada Bab 17.",
        "Subbab ini menutup Bab 14 dan menyiapkan Bab 15 yang membahas kurva yang tidak berbentuk y = f(x).",
        "Memfaktorkan seluruh polinomial berderajat tinggi secara paksa, sehingga waktunya habis pada "
        "hal yang tidak diperlukan untuk menetapkan asimtot.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 pembacaan perilaku ujung "
        "dari suku berderajat tertinggi.",
    ),
)
