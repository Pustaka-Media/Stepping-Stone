# -*- coding: utf-8 -*-
"""bab06_c20.py — Bab 20 Buku 06: Studi Kasus Terpadu dan Verifikasi Sketsa."""

from _umum import bab, s

BAB = bab(
    "Studi Kasus Terpadu dan Verifikasi Sketsa",
    "Bab ini menutup buku dengan tiga studi kasus yang menuntut seluruh alat dari Bab 1 sampai Bab 19 "
    "dipakai bersama, yaitu satu fungsi rasional, satu fungsi transenden gabungan, dan satu model "
    "terapan. Setiap kasus diakhiri verifikasi yang menyatakan asal setiap ciri pada gambar.",
    s(
        "Kasus satu: fungsi rasional dengan titik lubang",
        "Pembaca mampu menganalisis f(x) = (x² − 4)/(x² − x − 2) secara lengkap, lalu melaporkan seluruh "
        "cirinya beserta asalnya.",
        [
            "Penyederhanaan yang menyisakan satu titik lubang dan satu asimtot tegak",
            "Penetapan asimtot datar dan titik potong dari bentuk sederhananya",
            "Pemeriksaan arah dan kecekungan pada dua penggal yang sah",
        ],
        "Studi kasus terpadu adalah satu soal yang menuntut semua langkah analisis dijalankan berurutan. "
        "Pada kasus ini bentuk sederhananya adalah (x + 2)/(x + 1) dengan titik terlarang x = 2 dan "
        "x = −1.",
        "Pertama faktorkan pembilang dan penyebut, lalu sederhanakan sambil mencatat titik terlarang, "
        "kemudian jalankan enam langkah Bab 14 pada bentuk sederhananya, misalnya f(x) = (x² − 4)/(x² − x "
        "− 2) menjadi (x + 2)/(x + 1) untuk x ≠ 2.",
        "Contoh: bentuk sederhananya (x + 2)/(x + 1) mempunyai asimtot tegak x = −1, asimtot datar y = 1, "
        "dan titik potong sumbu x di (−2, 0), sedangkan x = 2 menjadi titik lubang bernilai 4/3. Latihan: "
        "analisis f(x) = (x² − 9)/(x² − 2x − 3) dengan cara yang sama.",
        "Pembahasan hanya pada satu fungsi; kasus dengan dua titik lubang dikerjakan dengan pola yang "
        "sama dan tidak ditambah di sini.",
        "Subbab ini memakai Bab 2 Subbab B, Bab 8 Subbab A, dan Bab 14 Subbab C.",
        "Menghapus titik terlarang x = 2 setelah penyederhanaan, sehingga titik lubangnya hilang dari "
        "laporan ciri.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 studi "
        "kasus fungsi rasional.",
    ),
    s(
        "Kasus dua: fungsi transenden gabungan",
        "Pembaca mampu menganalisis f(x) = x e^{−x²} secara lengkap, lalu menjelaskan letak puncak, titik "
        "belok, dan asimtot datarnya.",
        [
            "Penentuan titik stasioner di x = ±1/√2 dan titik potong di titik asal",
            "Penentuan dua titik belok dari turunan kedua",
            "Asimtot datar y = 0 yang berlaku di kedua arah",
        ],
        "Kasus transenden gabungan adalah fungsi yang memuat eksponensial dengan pangkat berupa "
        "polinomial. Bentuknya naik tajam, memuncak, lalu turun menuju nol dengan dua titik belok di "
        "kedua sisi puncak.",
        "Pertama turunkan sekali untuk menetapkan titik stasioner, lalu turunkan lagi untuk menetapkan "
        "titik belok, kemudian periksa limit ujungnya, misalnya f(x) = x e^{−x²} memberi f′(x) = e^{−x²}"
        "(1 − 2x²) sehingga titik stasionernya x = ±1/√2.",
        "Contoh: f(x) = x e^{−x²} mempunyai maksimum 1/√(2e) ≈ 0,429 di x = 1/√2, minimum −0,429 di "
        "x = −1/√2, dan titik belok di x = 0 serta x = ±√(3/2). Latihan: analisis f(x) = x² e^{−x²} "
        "dengan cara yang sama.",
        "Pembahasan tidak menuntut penggambaran presisi; yang dinilai hanya kesesuaian setiap ciri "
        "dengan hitungannya.",
        "Subbab ini memakai Bab 11 Subbab C, Bab 12 Subbab D, dan Bab 13 Subbab C.",
        "Menyebut dua titik stasioner tanpa memeriksa tanda f″ di keduanya, sehingga maksimum dan minimum "
        "tertukar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 studi kasus fungsi transenden.",
    ),
    s(
        "Kasus tiga: model terapan dengan tafsiran",
        "Pembaca mampu menganalisis model C(t) = 40 t e^{−0,4t} sebagai kadar obat, lalu menafsirkan "
        "setiap ciri kurvanya dalam bahasa bidang asalnya.",
        [
            "Waktu puncak t = 2,5 jam dan tinggi puncak sebagai kadar tertinggi",
            "Titik belok sebagai perubahan laju penurunan kadar",
            "Ekor kurva sebagai waktu yang dibutuhkan kadar untuk mendekati nol",
        ],
        "Studi kasus terapan menuntut setiap ciri matematis diterjemahkan menjadi pernyataan bidang. "
        "Puncak menjadi kadar tertinggi, arah turun menjadi kadar yang menurun, dan asimtot menjadi "
        "keadaan kadar yang habis.",
        "Pertama jalankan analisis bentuk seperti pada kasus dua, lalu terjemahkan setiap ciri ke bahasa "
        "bidang, kemudian periksa apakah terjemahannya masuk akal, misalnya puncak di t = 1/k berarti "
        "waktu puncak tidak bergantung pada besarnya dosis.",
        "Contoh: C(t) = 40 t e^{−0,4t} memuncak di t = 2,5 jam dengan kadar 100 e^{−1} ≈ 36,8 satuan dan "
        "mendekati nol ketika t membesar. Latihan: tafsirkan model C(t) = 25 t e^{−0,25t} dengan cara "
        "yang sama.",
        "Pembahasan tidak menaksir parameter dari data dan tidak menghitung luas di bawah kurva; kedua "
        "hal itu berada di luar cakupan buku ini.",
        "Subbab ini memakai Bab 19 Subbab A dan menjadi jembatan ke verifikasi Subbab D.",
        "Melaporkan waktu puncak sebagai waktu kadar habis, sehingga tafsiran terapannya terbalik.",
        "Rowland dan Tozer, *Clinical Pharmacokinetics and Pharmacodynamics* 4e, Lippincott (2011), Bab 2 "
        "tafsiran puncak dan ekor kurva kadar.",
    ),
    s(
        "Verifikasi empat langkah setiap ciri",
        "Pembaca mampu memverifikasi setiap ciri pada sketsa akhir melalui empat langkah, yaitu asal "
        "hitungan, pemeriksaan tanda, pemeriksaan nilai, dan pemeriksaan batas.",
        [
            "Langkah asal: menyebut bab dan rumus yang menghasilkan ciri itu",
            "Langkah tanda: memeriksa ulang tanda f′ dan f″ pada selang yang bersangkutan",
            "Contoh verifikasi ciri pada kasus dua dan kasus tiga",
        ],
        "Verifikasi empat langkah adalah pemeriksaan yang menuntut setiap ciri pada gambar memiliki asal "
        "hitungan, tanda yang konsisten, nilai yang benar di titik penanda, dan batas yang sesuai di "
        "kejauhan.",
        "Pertama tandai setiap ciri pada gambar, lalu cari asal hitungannya, kemudian periksa tanda, "
        "nilai, dan batasnya satu per satu, misalnya puncak x e^{−x²} di x = 1/√2 diperiksa dari "
        "f′(x) = 0, tanda f′ di kedua sisinya, nilainya 0,429, dan batas nol jauh di kanan.",
        "Contoh: ciri titik belok x e^{−x²} di x = √(3/2) lolos verifikasi karena f″ berganti tanda di "
        "sana, sedangkan ciri titik belok di x = 1 gagal karena f″ tidak berganti tanda. Latihan: "
        "verifikasi tiga ciri pada sketsa kasus satu.",
        "Verifikasi ini tidak membuktikan kebenaran analisis secara formal; jaminannya hanya bahwa "
        "setiap ciri dapat dilacak ke hitungan, seperti pada Bab 18 Subbab F.",
        "Subbab ini memakai daftar periksa Bab 18 Subbab G dan menjadi penutup rangkaian studi kasus.",
        "Memverifikasi gambar hanya dengan memandanginya, sehingga ciri yang asalnya keliru tetap lolos "
        "karena tampak wajar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 verifikasi ciri grafik "
        "terhadap hasil turunan.",
    ),
    s(
        "Menyusun laporan analisis satu halaman",
        "Pembaca mampu menyusun laporan analisis satu halaman yang memuat daftar ciri, tabel tanda, "
        "sketsa, dan verifikasi dalam urutan tetap.",
        [
            "Empat bagian laporan: identitas fungsi, tabel tanda, sketsa, dan verifikasi",
            "Aturan penulisan ciri yang menyebut rumus pendukungnya",
            "Contoh laporan ringkas untuk kasus dua",
        ],
        "Laporan analisis adalah dokumen ringkas yang memuat seluruh hasil kerja analisis kualitatif pada "
        "satu fungsi. Panjangnya satu halaman dengan empat bagian tetap, sehingga dapat diperiksa orang "
        "lain tanpa bertanya.",
        "Pertama tulis identitas fungsi beserta domainnya, lalu susun tabel tanda, kemudian gambar sketsa "
        "dan tutup dengan verifikasi, misalnya laporan untuk x e^{−x²} memuat dua titik stasioner, tiga "
        "titik belok, dan satu asimtot datar.",
        "Contoh: laporan x e^{−x²} memuat domain seluruh bilangan, titik potong di (0, 0), maksimum di "
        "x = 1/√2, minimum di x = −1/√2, titik belok di 0 dan ±√(3/2), serta asimtot y = 0. Latihan: "
        "susun laporan satu halaman untuk kasus satu.",
        "Pembahasan tidak mengatur format tipografi; yang ditetapkan hanya empat bagian dan aturan "
        "penyebutan rumus pendukung.",
        "Subbab ini menutup Bab 20 dan menjadi bentuk akhir seluruh pekerjaan analisis kualitatif.",
        "Menulis daftar ciri tanpa menyebut rumus pendukungnya, sehingga pembaca tidak dapat memeriksa "
        "asal ciri itu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 penyajian "
        "hasil penggambaran kurva.",
    ),
    s(
        "Kasus batas: sketsa yang gagal verifikasi dan perbaikannya",
        "Pembaca mampu menemukan kegagalan verifikasi pada satu sketsa, lalu memperbaikinya dengan "
        "mengulang hanya langkah yang salah.",
        [
            "Tiga kegagalan lazim: tanda terbalik, ciri tanpa asal, dan batas ujung yang keliru",
            "Perbaikan terarah tanpa mengulang seluruh analisis",
            "Contoh perbaikan sketsa f(x) = (x² − 4)/(x² − x − 2)",
        ],
        "Kegagalan verifikasi adalah keadaan ketika satu ciri pada sketsa tidak dapat dilacak ke hitungan "
        "atau bertentangan dengan hasil hitungan. Perbaikannya terarah, yaitu mengulang hanya langkah "
        "yang menghasilkan ciri itu.",
        "Pertama catat ciri yang gagal, lalu lacak ke langkah penghasilnya, kemudian ulangi langkah itu "
        "saja dan periksa kembali, misalnya tanda f′ yang terbalik diperbaiki dengan uji titik tanpa "
        "mengulang penentuan asimtot.",
        "Contoh: sketsa (x² − 4)/(x² − x − 2) yang menggambar asimtot tegak di x = 2 gagal verifikasi "
        "karena titik itu hanya lubang, dan perbaikannya cukup mengganti garis itu dengan bulatan kosong. "
        "Latihan: perbaiki sketsa yang menempatkan maksimum x e^{−x²} di x = −1/√2.",
        "Pembahasan berhenti pada tiga jenis kegagalan; kegagalan yang berasal dari kesalahan aturan "
        "diferensiasi sudah dibahas pada Buku 04 Bab 19.",
        "Subbab ini menutup buku dengan menegaskan bahwa verifikasi adalah bagian pekerjaan, bukan "
        "tambahan di akhir.",
        "Mengulang seluruh analisis setiap kali menemukan satu kegagalan, sehingga waktunya habis dan "
        "kesalahan yang sama dapat muncul lagi.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 pemeriksaan hasil "
        "terhadap asal hitungannya.",
    ),
)
