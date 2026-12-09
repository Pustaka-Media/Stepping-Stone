# -*- coding: utf-8 -*-
"""bab07_c04.py — Bab 4 Buku 07: Turunan Orde Tinggi secara Implisit."""

from _umum import bab, s

BAB = bab(
    "Turunan Orde Tinggi secara Implisit",
    "Bab ini menghitung turunan kedua dan seterusnya dari persamaan implisit dengan tetap mengganti "
    "turunan orde sebelumnya yang sudah diketahui. Pekerjaannya menuntut disiplin notasi, karena setiap "
    "penurunan menambah satu lapis turunan yang harus ditulis dan diganti dengan benar.",
    s(
        "Notasi turunan kedua dan ketiga pada persamaan implisit",
        "Pembaca mampu menuliskan turunan kedua dan ketiga hasil implisit dalam notasi yang konsisten, "
        "lalu menjelaskan arti setiap lambangnya.",
        [
            "Dua notasi turunan kedua: d²y/dx² dan y″",
            "Penulisan turunan ketiga dan seterusnya beserta batas pemakaiannya",
            "Contoh penulisan d²y/dx² dari x² + y² = 25",
        ],
        "Turunan kedua adalah turunan dari turunan pertama, ditulis d²y/dx² atau y″. Turunan ketiga "
        "ditulis d³y/dx³ atau y‴, dan seterusnya, walaupun dalam prakteknya jarang melewati orde ketiga.",
        "Pertama tulis hasil turunan pertama dengan rapi, lalu turunkan hasil itu terhadap x sambil "
        "memperlakukan y sebagai fungsi, kemudian sederhanakan dan ganti dy/dx dengan hasil sebelumnya, "
        "misalnya x² + y² = 25 memberi y′ = −x/y.",
        "Contoh: dari x² + y² = 25 diperoleh y″ = −(y − x y′)/y², yang setelah penggantian y′ = −x/y "
        "menjadi −(x² + y²)/y³ = −25/y³. Latihan: tuliskan y″ dari x² + xy = 6.",
        "Pembahasan hanya sampai orde ketiga; penurunan orde tinggi untuk keperluan deret tidak termasuk "
        "cakupan buku ini dan dibahas pada Buku 08.",
        "Subbab ini memakai notasi turunan Bab 1 Subbab C dan menjadi dasar Subbab B sampai E.",
        "Menuliskan d²y/dx² sebagai (dy/dx)², sehingga arti lambangnya berubah sama sekali.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 notasi "
        "turunan orde tinggi.",
    ),
    s(
        "Mengganti turunan pertama yang sudah diketahui",
        "Pembaca mampu menghilangkan dy/dx dari hasil turunan kedua dengan menggantinya memakai hasil "
        "turunan pertama, lalu menyederhanakan bentuk akhirnya.",
        [
            "Penggantian dy/dx pada hasil turunan kedua sebagai langkah wajib",
            "Penyederhanaan bentuk akhir agar hanya memuat x dan y",
            "Contoh penggantian pada x² + y² = 25 yang memberi y″ = −25/y³",
        ],
        "Penggantian adalah langkah memasukkan hasil turunan pertama ke dalam hasil turunan kedua. Tanpa "
        "langkah ini, jawaban masih memuat dy/dx dan belum dinyatakan dalam peubah aslinya.",
        "Pertama turunkan hasil pertama untuk memperoleh bentuk yang masih memuat y′, lalu ganti setiap y′ "
        "dengan hasil turunan pertama, kemudian sederhanakan, misalnya y″ = −(y − x(−x/y))/y² menjadi "
        "−25/y³.",
        "Contoh: pada x² + y² = 25 hasil akhirnya y″ = −25/y³, sehingga di titik (3, 4) nilainya "
        "−25/64 ≈ −0,391. Latihan: tentukan y″ dari x² + y² = 16 di titik (2, 2√3).",
        "Pembahasan berbatas pada penggantian satu kali; bila hasilnya masih memuat y′, penggantian "
        "diulang sampai bersih dan tidak ditambah aturan baru.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Membiarkan dy/dx di dalam jawaban akhir, sehingga hasilnya tidak dapat dihitung pada titik "
        "tertentu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 penurunan kedua secara implisit.",
    ),
    s(
        "Turunan kedua tanpa menyelesaikan dy/dx terlebih dahulu",
        "Pembaca mampu menurunkan persamaan dua kali secara langsung, lalu menyelesaikan dy/dx dan d²y/dx² "
        "dari sistem yang muncul.",
        [
            "Penurunan langsung persamaan asal dua kali berturut-turut",
            "Penyelesaian dua persamaan: satu untuk dy/dx dan satu untuk d²y/dx²",
            "Contoh x³ + y³ = 9 yang diturunkan dua kali",
        ],
        "Penurunan langsung adalah cara menurunkan persamaan asal dua kali tanpa memisahkan dy/dx lebih "
        "dahulu. Cara ini menghasilkan dua persamaan yang diselesaikan bertahap.",
        "Pertama turunkan persamaan asal sekali dan tulis hasilnya, lalu turunkan sekali lagi, kemudian "
        "selesaikan d²y/dx² setelah dy/dx diketahui, misalnya x³ + y³ = 9 memberi 3x² + 3y²y′ = 0 dan "
        "6x + 6y(y′)² + 3y²y″ = 0.",
        "Contoh: dari x³ + y³ = 9 diperoleh y′ = −x²/y² dan y″ = −2x/y² + 2x⁴/y⁵, sehingga di titik (2, 1) "
        "nilainya −4. Latihan: tentukan y″ dari x³ + y³ = 16 di titik (2, 2) dengan cara langsung.",
        "Pembahasan tidak membandingkan efisiensi kedua cara secara panjang; keduanya sah, dan pilihan "
        "caranya diserahkan pada pembaca sesuai bentuk persamaannya.",
        "Subbab ini memberi jalan alternatif terhadap Subbab B dan menjadi bahan pemeriksaan Subbab D.",
        "Menurunkan persamaan dua kali tetapi lupa menurunkan faktor y′ pada suku hasil kali, sehingga "
        "suku y″ hilang dari persamaan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penurunan berulang persamaan "
        "implisit.",
    ),
    s(
        "Pemeriksaan hasil turunan kedua melalui bentuk eksplisit",
        "Pembaca mampu memeriksa hasil turunan kedua implisit dengan menurunkannya dari bentuk eksplisit "
        "pada persamaan yang mengizinkannya.",
        [
            "Penurunan kedua bentuk eksplisit y = √(25 − x²)",
            "Perbandingan hasil dengan bentuk implisit −25/y³",
            "Contoh pemeriksaan pada titik (3, 4)",
        ],
        "Pemeriksaan eksplisit orde kedua adalah cara memastikan hasil implisit orde kedua dengan "
        "menurunkan dua kali bentuk eksplisitnya. Hasilnya harus sama dengan bentuk implisit pada cabang "
        "yang sesuai.",
        "Pertama selesaikan y secara eksplisit, lalu turunkan dua kali, kemudian bandingkan nilainya di "
        "satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi y″ = −25/(25 − x²)^{3/2}.",
        "Contoh: pada x² + y² = 25 di titik (3, 4) bentuk implisit memberi −25/64 ≈ −0,391 dan bentuk "
        "eksplisit memberi −25/64 pula. Latihan: periksa hasil turunan kedua x² + y² = 16 di titik (2, "
        "2√3).",
        "Pemeriksaan ini hanya untuk persamaan yang dapat diselesaikan; pada persamaan lain pemeriksaan "
        "dilakukan dengan titik uji pada grafik, seperti pada Bab 21.",
        "Subbab ini memakai pemeriksaan Bab 1 Subbab D dan menjadi bekal verifikasi Bab 21.",
        "Menurunkan bentuk eksplisit satu kali saja, sehingga hasil yang dibandingkan bukan turunan "
        "kedua.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 "
        "pemeriksaan turunan kedua implisit.",
    ),
    s(
        "Kasus batas: turunan kedua yang tidak terdefinisi di titik tertentu",
        "Pembaca mampu menunjukkan titik tempat turunan kedua implisit tidak terdefinisi, lalu menjelaskan "
        "hubungannya dengan garis singgung tegak dan titik singular.",
        [
            "Penyebut hasil turunan kedua yang nol di titik tertentu",
            "Contoh x² + y² = 25 di titik (0, ±5) yang turunan keduanya tidak terdefinisi",
            "Pembedaan keadaan tak terdefinisi karena garis singgung tegak dan karena titik singular",
        ],
        "Turunan kedua tidak terdefinisi di titik tempat bentuk hasilnya memuat pembagian oleh nol. Pada "
        "kurva implisit keadaan itu biasanya berimpit dengan garis singgung tegak atau dengan titik "
        "singular.",
        "Pertama periksa penyebut hasil turunan kedua, lalu cari titik pada kurva yang membuat penyebut itu "
        "nol, kemudian simpulkan sifat titik itu berdasarkan Bab 3, misalnya −25/y³ tidak terdefinisi di "
        "y = 0.",
        "Contoh: pada x² + y² = 25 turunan keduanya tidak terdefinisi di (0, 5) dan (0, −5) karena di sana "
        "garis singgungnya tegak, bukan karena titik singular. Latihan: periksa titik mana pada y² = x³ "
        "yang membuat turunan keduanya tidak terdefinisi.",
        "Pembahasan berhenti pada pengenalan hubungan itu; penggolongan bentuk titik singular menjadi isi "
        "Bab 6, dan kecekungan kurva implisit dibahas pada Bab 15.",
        "Subbab ini menutup Bab 4 dan menyambung Bab 3 Subbab E dengan Bab 6.",
        "Menyimpulkan kurva tidak mempunyai turunan kedua di mana pun karena penyebutnya nol di satu "
        "titik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 keterbatasan turunan orde tinggi "
        "pada kurva implisit.",
    ),
)
