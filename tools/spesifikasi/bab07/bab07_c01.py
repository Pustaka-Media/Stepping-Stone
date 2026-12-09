# -*- coding: utf-8 -*-
"""bab07_c01.py — Bab 1 Buku 07: Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx."""

from _umum import bab, s

BAB = bab(
    "Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx",
    "Bab ini menetapkan cara menurunkan persamaan yang mengikat x dan y tanpa memisalkan y lebih "
    "dahulu, beserta notasi turunan hasil implisit. Aturan turunan yang dipakai sudah dibangun pada "
    "Buku 04, sehingga bab ini memusatkan perhatian pada penandaan peubah terikat dan pembacaan hasil.",
    s(
        "Membedakan peubah bebas dan peubah terikat pada persamaan",
        "Pembaca mampu menandai peubah bebas dan peubah terikat pada sebuah persamaan, lalu menjelaskan "
        "mengapa penandaan itu menentukan bentuk turunannya.",
        [
            "Pengertian peubah terikat sebagai peubah yang nilainya ditentukan persamaan",
            "Penulisan y = y(x) sebagai penanda bahwa y bergantung pada x",
            "Contoh x² + y² = 25 yang menetapkan y secara tersirat",
        ],
        "Peubah bebas adalah peubah yang nilainya dipilih, biasanya x. Peubah terikat adalah peubah yang "
        "nilainya ditentukan oleh persamaan, biasanya y. Diferensiasi implisit adalah penurunan kedua "
        "ruas persamaan terhadap peubah bebas dengan memperlakukan peubah terikat sebagai fungsi dari "
        "peubah itu.",
        "Pertama tandai peubah bebas dan terikat, lalu turunkan kedua ruas terhadap peubah bebas dengan "
        "aturan rantai pada setiap suku yang memuat peubah terikat, kemudian kumpulkan suku ber-dy/dx, "
        "misalnya x² + y² = 25 memberi 2x + 2y·dy/dx = 0.",
        "Contoh: dari x² + y² = 25 diperoleh dy/dx = −x/y, sehingga di titik (3, 4) kemiringannya "
        "−3/4 = −0,75. Latihan: tentukan dy/dx dari x² + xy = 6.",
        "Bab ini hanya memakai aturan turunan yang sudah ada; penurunan aturan rantai itu sendiri tidak "
        "diulang karena sudah dibahas pada Buku 04 Bab 3, dan penurunan rumus umum berbasis turunan "
        "parsial ditunda ke Bab 16.",
        "Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan aturan rantai Buku 04 Bab 3, lalu menjadi "
        "dasar Subbab B sampai E.",
        "Menurunkan y sebagai tetapan sehingga sukunya hilang, padahal y bergantung pada x dan harus "
        "diturunkan dengan aturan rantai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 "
        "diferensiasi implisit dan notasi dy/dx.",
    ),
    s(
        "Menerapkan aturan rantai pada suku yang memuat y",
        "Pembaca mampu menurunkan suku berbentuk y^n, sin y, dan e^y terhadap x dengan menyertakan faktor "
        "dy/dx pada setiap hasilnya.",
        [
            "Hasil turunan y^n terhadap x sebesar n y^{n−1} dy/dx",
            "Hasil turunan sin y sebesar cos y · dy/dx dan e^y sebesar e^y · dy/dx",
            "Contoh x³ + y³ = 9 yang memberi 3x² + 3y² dy/dx = 0",
        ],
        "Faktor dy/dx adalah penanda bahwa peubah terikat diturunkan terhadap peubah bebas. Setiap "
        "turunan fungsi yang memuat y menghasilkan faktor itu sebagai akibat aturan rantai.",
        "Pertama turunkan bagian luarnya terhadap y, lalu kalikan hasilnya dengan dy/dx, kemudian "
        "kumpulkan semua suku yang memuat faktor itu, misalnya y³ menjadi 3y² dy/dx dan sin y menjadi "
        "cos y dy/dx.",
        "Contoh: x³ + y³ = 9 memberi dy/dx = −x²/y², sehingga di titik (2, 1) kemiringannya −4. Latihan: "
        "tentukan dy/dx dari x² + sin y = 4.",
        "Pembahasan berbatas pada fungsi elementer yang turunannya sudah dikenal; turunan fungsi yang "
        "lebih rumit dikerjakan dengan pola yang sama dan tidak ditambah di sini.",
        "Subbab ini melanjutkan Subbab A dan menjadi bahan Subbab C serta D.",
        "Menuliskan turunan y³ sebagai 3y² tanpa faktor dy/dx, sehingga persamaan hasilnya tidak dapat "
        "diselesaikan untuk kemiringan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 aturan rantai pada diferensiasi "
        "implisit.",
    ),
    s(
        "Notasi dan pembacaan hasil turunan implisit",
        "Pembaca mampu menuliskan hasil turunan implisit dalam notasi dy/dx dan y′, lalu menjelaskan "
        "mengapa hasilnya masih memuat kedua peubah.",
        [
            "Dua notasi yang setara: dy/dx dan y′(x)",
            "Hasil implisit yang memuat x dan y sekaligus, berbeda dari hasil eksplisit",
            "Contoh dy/dx = −x/y yang memerlukan nilai x dan y untuk menghitung kemiringan",
        ],
        "Notasi dy/dx menandakan turunan y terhadap x, sedangkan y′ menandakan hal yang sama dengan "
        "penulisan lebih ringkas. Hasil turunan implisit disebut bentuk campuran karena masih memuat "
        "kedua peubah.",
        "Pertama tuliskan hasilnya dengan satu notasi secara konsisten, lalu sederhanakan bentuk "
        "pecahannya, kemudian hitung nilainya dengan memasukkan pasangan (x, y) yang diketahui, misalnya "
        "dy/dx = −x/y di (3, 4) bernilai −0,75.",
        "Contoh: dari x² + xy = 6 diperoleh dy/dx = −(2x + y)/x, sehingga di titik (2, 2) kemiringannya "
        "−3. Latihan: hitung kemiringan x² + y² = 25 di titik (4, 3).",
        "Pembacaan notasi ini tidak membahas notasi turunan orde tinggi secara rinci; penulisannya "
        "dibahas pada Bab 4.",
        "Subbab ini memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan pemeriksaan Subbab D.",
        "Mengganti dy/dx dengan y′ lalu mencampur keduanya dalam satu persamaan, sehingga penyelesaian "
        "menjadi kacau tanpa alasan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 notasi "
        "turunan implisit.",
    ),
    s(
        "Memeriksa hasil dengan penurunan eksplisit",
        "Pembaca mampu memeriksa hasil turunan implisit dengan menyelesaikan y secara eksplisit pada "
        "contoh yang mengizinkannya, lalu membandingkan kedua hasil.",
        [
            "Penyelesaian y secara eksplisit pada persamaan yang dapat diselesaikan",
            "Perbandingan hasil implisit dan hasil eksplisit pada titik yang sama",
            "Contoh x² + y² = 25 yang dapat diselesaikan menjadi dua cabang",
        ],
        "Pemeriksaan eksplisit adalah cara memastikan hasil implisit dengan menyelesaikan peubah terikat "
        "lebih dahulu. Cara ini hanya dapat dipakai bila persamaannya memang dapat diselesaikan, dan "
        "hasilnya harus sama pada cabang yang sesuai.",
        "Pertama selesaikan y sebagai fungsi x, lalu turunkan hasilnya dengan aturan biasa, kemudian "
        "bandingkan nilainya di satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi "
        "y′ = −x/√(25 − x²) yang sama dengan −x/y.",
        "Contoh: pada x² + y² = 25 cabang atas memberi y′ = −x/√(25 − x²); di titik (3, 4) hasilnya "
        "−0,75, sama dengan hasil implisit. Latihan: periksa hasil implisit x² + xy = 6 dengan cara "
        "eksplisit.",
        "Pemeriksaan ini hanya berlaku bila peubah terikat dapat dinyatakan eksplisit; pada persamaan "
        "seperti x³ + y³ = 9 pemeriksaan dilakukan dengan titik uji, bukan dengan penyelesaian penuh.",
        "Subbab ini memakai penyelesaian persamaan Buku 01 Bab 9 dan menjadi bahan pemeriksaan Bab 21.",
        "Membandingkan hasil implisit dengan cabang yang salah, sehingga selisih tanda dikira kesalahan "
        "hitungan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan hasil implisit "
        "dengan bentuk eksplisit.",
    ),
    s(
        "Kasus batas: persamaan yang tidak dapat diselesaikan secara eksplisit",
        "Pembaca mampu menunjukkan persamaan yang tidak dapat diselesaikan menjadi y = f(x), lalu "
        "menjelaskan mengapa diferensiasi implisit tetap berfungsi pada persamaan semacam itu.",
        [
            "Contoh x³ + y³ = 6xy yang tidak memberi satu rumus y tunggal",
            "Contoh sin(xy) = x yang mengikat kedua peubah secara campuran",
            "Alasan diferensiasi implisit tidak memerlukan bentuk eksplisit",
        ],
        "Persamaan tak terselesaikan adalah persamaan yang tidak dapat diubah menjadi satu rumus y = f(x) "
        "yang tunggal. Diferensiasi implisit tidak memerlukan bentuk itu, karena hanya memakai kenyataan "
        "bahwa y bergantung pada x.",
        "Pertama pastikan persamaan tidak dapat diselesaikan dengan mudah, lalu turunkan kedua ruas apa "
        "adanya, kemudian selesaikan untuk dy/dx dengan mengumpulkan sukunya, misalnya sin(xy) = x "
        "memberi cos(xy)·(y + x y′) = 1.",
        "Contoh: sin(xy) = x memberi y′ = (1 − y cos(xy))/(x cos(xy)), yang tetap berlaku walaupun y tidak "
        "dapat dinyatakan eksplisit. Latihan: tentukan y′ dari x³ + y³ = 6xy.",
        "Pembahasan tidak membahas keberadaan cabang secara formal; pemilihan cabang melalui titik uji "
        "menjadi isi Bab 7, dan bentuk geometri kurvanya pada Bab 6.",
        "Subbab ini menutup Bab 1 dan menyiapkan pembahasan cabang pada Bab 2 serta Bab 7.",
        "Menyimpulkan diferensiasi implisit tidak sah karena y tidak dapat dinyatakan eksplisit, "
        "padahal justru di situlah kegunaannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 contoh "
        "persamaan yang tidak dapat diselesaikan eksplisit.",
    ),
)
