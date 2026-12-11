# -*- coding: utf-8 -*-
"""bab20_c11.py — Bab 11 Buku 20: Peta Pemilihan Koordinat: Kartesius, Kutub, Silinder, dan Bola."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 pemilihan koordinat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 pemilihan sistem koordinat."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Choosing Coordinates*, bagian strategi."

BAB = bab(
    "Peta Pemilihan Koordinat: Kartesius, Kutub, Silinder, dan Bola",
    "Bab ini membandingkan kelebihan tiap sistem terhadap bentuk integrand dan simetri wilayahnya. Bab ini menyusun "
    "kriteria pemilihan sistem koordinat berdasarkan simetri soal sebelum perhitungan dimulai. Bab ini merangkum "
    "empat sistem koordinat dalam satu tabel konversi dan penggunaan. Tinjauan perbandingan sistem koordinat "
    "dipadatkan menjadi ringkasan singkat di sini, bukan bab dengan capaian sama.",
    "Tanpa penurunan Jacobian; asal faktor pengali dibahas pada Bab 12.",
    s(
        "Kartesius: kapan tetap dipakai",
        "Pembaca mampu menentukan keadaan yang membuat kartesius tetap dipakai, lalu menjelaskan alasannya.",
        [
            "Wilayah berbentuk persegi dan balok",
            "Integran tanpa simetri radial",
            "Contoh balok dengan batas bidang datar",
        ],
        "Kartesius tetap dipakai bila wilayahnya berbentuk persegi atau balok dan integrannya tidak bersimetri radial. Pada "
        "keadaan itu koordinat lain justru menambah kerumitan batas.",
        "Pertama periksa bentuk wilayahnya, lalu periksa integrannya, kemudian pilih kartesius bila keduanya tanpa simetri "
        "radial, misalnya balok dengan batas bidang datar.",
        "Contoh: balok dengan batas bidang datar dan integran x y z paling ringkas dihitung dalam kartesius. Latihan: tentukan "
        "sistem untuk wilayah persegi dengan integran x² + y².",
        "Pembahasan tidak membahas wilayah persegi yang integrannya bersimetri radial; bentuk itu justru diuntungkan oleh "
        "koordinat lain.",
        "Subbab ini memakai Subbab A Bab 19 Buku 19 dan Subbab A Bab 1.",
        "Memakai koordinat kutub pada wilayah persegi, sehingga batasnya menjadi rumit tanpa manfaat.",
        S1,
    ),
    s(
        "Kutub: lingkaran dan simetri radial bidang",
        "Pembaca mampu memilih koordinat kutub, lalu menjelaskan tandanya pada bentuk integran.",
        [
            "Wilayah cakram dan cincin",
            "Integran yang memuat x² + y²",
            "Contoh cakram dengan integran e^(−x²−y²)",
        ],
        "Koordinat kutub dipilih bila wilayahnya berupa cakram atau cincin, atau bila integrannya memuat x² + y². Kedua tanda "
        "itu membuat batas dan integran menjadi sederhana.",
        "Pertama periksa bentuk wilayahnya, lalu periksa integrannya, kemudian pilih kutub bila salah satunya bersimetri "
        "radial, misalnya cakram dengan integran e^(−x²−y²).",
        "Contoh: integran e^(−x²−y²) pada cakram satuan menjadi e^(−r²) dengan unsur luas r dr dθ. Latihan: pilih sistem untuk "
        "cincin 1 ≤ x² + y² ≤ 4.",
        "Pembahasan tidak membahas wilayah yang hanya sebagian bersimetri radial; bentuk itu tetap dapat memakai kutub dengan "
        "selang sudut terbatas.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab B Bab 1.",
        "Memilih kutub padahal wilayahnya persegi panjang, sehingga batas sudutnya menjadi fungsi yang rumit.",
        S2,
    ),
    s(
        "Silinder: simetri terhadap sumbu z",
        "Pembaca mampu memilih koordinat silinder, lalu menjelaskan tanda simetrinya.",
        [
            "Wilayah tabung dan paraboloid",
            "Simetri putar terhadap sumbu z",
            "Contoh paraboloid z = r²",
        ],
        "Koordinat silinder dipilih bila wilayahnya bersimetri putar terhadap sumbu z tetapi tidak berbentuk bola. Bentuk "
        "tabung, kerucut, dan paraboloid termasuk keadaan itu.",
        "Pertama periksa simetri putarnya, lalu periksa bentuk permukaan atasnya, kemudian pilih silinder, misalnya paraboloid "
        "z = r².",
        "Contoh: paraboloid z = r² dengan sumbu z paling ringkas dihitung dalam koordinat silinder. Latihan: pilih sistem untuk "
        "kerucut z = 2r.",
        "Pembahasan tidak membahas benda yang sumbunya bukan sumbu z; bentuk itu memerlukan pergeseran koordinat.",
        "Subbab ini memakai Subbab C Bab 6 dan Subbab C Bab 5.",
        "Memilih bola untuk tabung, sehingga batas ρ dan φ saling bergantung tanpa manfaat.",
        S3,
    ),
    s(
        "Bola: simetri terhadap titik asal",
        "Pembaca mampu memilih koordinat bola, lalu menjelaskan tandanya pada bentuk permukaan.",
        [
            "Wilayah bola dan irisan kerucut bola",
            "Integran yang memuat x² + y² + z²",
            "Contoh bola dengan integran ρ²",
        ],
        "Koordinat bola dipilih bila wilayahnya berpusat di titik asal atau integrannya memuat x² + y² + z². Bola, belahan "
        "bola, dan irisan kerucut bola termasuk keadaan itu.",
        "Pertama periksa pusat simetrinya, lalu periksa integrannya, kemudian pilih bola, misalnya bola dengan integran "
        "x² + y² + z².",
        "Contoh: bola berjari-jari 2 dengan integran x² + y² + z² menjadi ρ² dengan unsur volume ρ² sin φ. Latihan: pilih "
        "sistem untuk belahan bola dengan integran z.",
        "Pembahasan tidak membahas bola yang pusatnya bergeser dari titik asal; bentuknya memerlukan pergeseran.",
        "Subbab ini memakai Subbab D Bab 8 dan Subbab C Bab 7.",
        "Memakai bola pada benda yang hanya bersimetri putar, sehingga muncul batas ρ yang bergantung sudut.",
        S1,
    ),
    s(
        "Tabel perbandingan empat sistem",
        "Pembaca mampu menyusun tabel perbandingan empat sistem, lalu memakainya untuk memilih dengan cepat.",
        [
            "Kolom wilayah khas, unsur, dan faktor pengali",
            "Pemeriksaan cepat melalui dua pertanyaan",
            "Contoh tiga soal dengan sistem berbeda",
        ],
        "Tabel perbandingan memuat wilayah khas, unsur luas atau volume, dan faktor pengali setiap sistem. Dengan tabel itu "
        "pemilihan sistem dapat dilakukan lewat dua pertanyaan singkat.",
        "Pertama tanyakan bentuk wilayahnya, lalu tanyakan bentuk integrannya, kemudian bacalah sistem yang sesuai pada tabel, "
        "misalnya tiga soal dengan sistem berbeda.",
        "Contoh: wilayah persegi, cakram, dan bola berturut-turut memilih kartesius, kutub, dan bola. Latihan: letakkan kerucut "
        "pada tabel itu.",
        "Pembahasan tidak membahas kasus yang sama kuat pada dua sistem; pilihan jatuh pada sistem dengan batas lebih "
        "sederhana.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 19 Bab 20.",
        "Memilih sistem dari kebiasaan tanpa memeriksa bentuk wilayah dan integrannya.",
        S2,
    ),
    s(
        "Kasus batas: soal yang sama kuat pada dua sistem",
        "Pembaca mampu menangani soal yang sama kuat pada dua sistem, lalu memilih berdasarkan batasnya.",
        [
            "Perbandingan jumlah batas bergantung",
            "Pemeriksaan pada satu contoh",
            "Contoh tabung berjari-jari 1 dan tinggi 2",
        ],
        "Sebagian soal dapat diselesaikan hampir sama mudah pada dua sistem. Pilihan akhir ditentukan oleh jumlah batas yang "
        "masih memuat peubah.",
        "Pertama susun batas pada kedua sistem, lalu hitung batas bergantungnya, kemudian pilih yang lebih sedikit, misalnya "
        "tabung berjari-jari 1 dan tinggi 2.",
        "Contoh: tabung berjari-jari 1 dan tinggi 2 memakai tiga batas konstan di silinder, tetapi batas bergantung di bola. "
        "Latihan: bandingkan kedua sistem untuk kerucut z = r dengan z sampai 2.",
        "Pembahasan tidak membahas perbandingan waktu hitung; pilihan didasarkan pada bentuk batasnya.",
        "Subbab ini memakai Subbab A sampai E dan menutup peta pemilihan koordinat.",
        "Memilih sistem yang batasnya lebih rumit hanya karena unsurnya tampak lebih sederhana.",
        S3,
    ),
)
