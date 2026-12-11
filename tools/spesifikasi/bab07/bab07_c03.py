# -*- coding: utf-8 -*-
"""bab07_c03.py — Bab 3 Buku 07: Garis Singgung Tegak dan Uji Garis Vertikal."""

from _umum import bab, s

BAB = bab(
    "Garis Singgung Tegak dan Uji Garis Vertikal",
    "Bab ini menangani dua keadaan yang mudah tertukar: garis singgung tegak pada kurva implisit dan "
    "kegagalan uji garis vertikal. Keduanya membuat rumus dy/dx tidak dapat dipakai, tetapi sebabnya "
    "berbeda, sehingga cara memeriksanya pun berbeda.",
    s(
        "Garis singgung tegak dari penyebut nol pada dy/dx",
        "Pembaca mampu mengenali garis singgung tegak dari bentuk hasil turunan implisit, lalu membedakannya "
        "dari titik yang tidak terturunkan sama sekali.",
        [
            "Penyebut dy/dx yang nol sebagai penanda garis singgung tegak",
            "Contoh x² + y² = 25 di titik (0, ±5) yang bergaris singgung tegak",
            "Pembedaan garis singgung tegak dari titik singular",
        ],
        "Garis singgung tegak adalah garis singgung yang sejajar sumbu y, sehingga kemiringannya tidak "
        "berhingga. Pada kurva implisit keadaan itu muncul ketika penyebut hasil dy/dx bernilai nol "
        "sementara pembilangnya tidak.",
        "Pertama hitung dy/dx, lalu periksa titik tempat penyebutnya nol, kemudian periksa apakah "
        "pembilangnya juga nol di titik itu, misalnya x² + y² = 25 memberi dy/dx = −x/y yang penyebutnya "
        "nol di y = 0.",
        "Contoh: pada x² + y² = 25 titik (0, 5) dan (0, −5) bergaris singgung tegak x = 0, sedangkan di "
        "(3, 4) garis singgungnya miring dengan kemiringan −0,75. Latihan: tentukan titik bergaris "
        "singgung tegak pada x² + 4y² = 16.",
        "Pembahasan hanya menetapkan garis singgung tegak pada titik reguler; keadaan yang lebih rumit, "
        "yaitu pembilang dan penyebut sama-sama nol, dibahas pada Bab 6.",
        "Subbab ini memakai hasil dy/dx Bab 1 Subbab A dan menjadi bahan Subbab B serta C.",
        "Menyebut garis singgung tegak sebagai kemiringan nol, sehingga gambar garisnya menjadi mendatar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 garis "
        "singgung tegak pada kurva implisit.",
    ),
    s(
        "Uji garis vertikal dan maknanya",
        "Pembaca mampu memakai uji garis vertikal untuk memutuskan apakah sebuah kurva merupakan grafik "
        "fungsi, lalu menjelaskan akibatnya pada pemakaian dy/dx.",
        [
            "Aturan uji garis vertikal: setiap garis tegak memotong kurva paling banyak sekali",
            "Contoh lingkaran yang gagal uji garis vertikal sehingga bukan grafik fungsi",
            "Akibatnya: kurva semacam itu hanya dapat ditangani per cabang atau secara implisit",
        ],
        "Uji garis vertikal adalah pemeriksaan apakah setiap garis tegak memotong kurva paling banyak "
        "sekali. Kurva yang gagal uji itu bukan grafik fungsi, sehingga tidak dapat ditulis sebagai y = "
        "f(x) tunggal.",
        "Pertama gambar beberapa garis tegak pada kurva, lalu hitung jumlah perpotongannya, kemudian "
        "simpulkan apakah kurva itu grafik fungsi, misalnya lingkaran x² + y² = 25 dipotong dua kali oleh "
        "garis tegak di antara −5 dan 5.",
        "Contoh: lingkaran x² + y² = 25 gagal uji garis vertikal, sedangkan parabola y = x² lolos. Latihan: "
        "periksa apakah kurva y² = x + 1 merupakan grafik fungsi.",
        "Pembahasan tidak mengulang pengertian fungsi yang sudah dibahas pada Buku 01 Bab 15; uji garis "
        "vertikal dipakai di sini sebagai pemeriksaan sebelum menetapkan cabang.",
        "Subbab ini memakai pengertian fungsi Buku 01 Bab 15 dan menjadi bahan Subbab C.",
        "Menyimpulkan kurva bukan fungsi hanya karena bentuknya melingkar, padahal yang menentukan adalah "
        "jumlah perpotongan dengan garis tegak.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 uji garis vertikal.",
    ),
    s(
        "Kegagalan uji garis vertikal dan penanganan per cabang",
        "Pembaca mampu memecah kurva yang gagal uji garis vertikal menjadi cabang-cabang fungsi, lalu "
        "menetapkan dy/dx yang berlaku pada setiap cabang.",
        [
            "Pemecahan lingkaran menjadi cabang atas dan cabang bawah",
            "Penetapan dy/dx per cabang beserta tanda kemiringannya",
            "Contoh x² + y² = 25 pada cabang atas dan bawah",
        ],
        "Cabang fungsi adalah potongan kurva yang lolos uji garis vertikal. Setiap cabang dapat ditulis "
        "sebagai fungsi, sehingga turunannya dapat dihitung dengan dy/dx pada cabang itu.",
        "Pertama pecah kurva pada titik bergaris singgung tegak, lalu tulis setiap cabang sebagai fungsi, "
        "kemudian hitung turunannya, misalnya lingkaran terpecah menjadi y = √(25 − x²) dan y = "
        "−√(25 − x²).",
        "Contoh: pada x² + y² = 25 cabang atas memberi dy/dx = −x/√(25 − x²) dan cabang bawah memberi "
        "dy/dx = x/√(25 − x²), sehingga di x = 3 kemiringannya berlawanan tanda. Latihan: pecah "
        "y² = x + 1 menjadi cabang-cabangnya beserta turunannya.",
        "Pembahasan berbatas pada kurva dengan dua cabang; kurva dengan lebih banyak cabang ditangani "
        "dengan pola yang sama dan pemeriksaan cabangnya menjadi isi Bab 7.",
        "Subbab ini menggabungkan Subbab A dan B dan menjadi bahan pemeriksaan Bab 21.",
        "Menghitung dy/dx tanpa menyebut cabang, sehingga tanda kemiringan tidak dapat ditentukan pada "
        "titik tertentu.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penanganan kurva implisit per "
        "cabang.",
    ),
    s(
        "Persamaan garis singgung pada titik bergaris singgung tegak",
        "Pembaca mampu menuliskan persamaan garis singgung tegak maupun miring pada kurva implisit, lalu "
        "memeriksanya melalui titik singgungnya.",
        [
            "Penulisan x = a untuk garis singgung tegak di titik (a, b)",
            "Penulisan y − b = m(x − a) untuk garis singgung miring",
            "Contoh garis singgung lingkaran di (3, 4) dan di (0, 5)",
        ],
        "Persamaan garis singgung adalah persamaan garis yang menyentuh kurva di satu titik dan sejajar "
        "arah kurva di titik itu. Pada titik bergaris singgung tegak bentuknya x = a, sedangkan pada titik "
        "biasa bentuknya memakai kemiringan.",
        "Pertama hitung kemiringan di titik singgung, lalu pilih bentuk persamaan sesuai kemiringannya, "
        "kemudian periksa bahwa titik singgungnya memenuhi persamaan itu, misalnya di (3, 4) pada "
        "lingkaran diperoleh y − 4 = −0,75(x − 3).",
        "Contoh: pada x² + y² = 25 garis singgung di (3, 4) adalah y = −0,75x + 6,25, sedangkan di (0, 5) "
        "adalah x = 0. Latihan: tentukan persamaan garis singgung x² + 4y² = 16 di titik (0, 2).",
        "Pembahasan memakai bentuk persamaan garis yang sudah dibahas pada Buku 01 Bab 19 dan tidak "
        "mengulang penurunannya.",
        "Subbab ini memakai Subbab A untuk menentukan titik yang bergaris singgung tegak.",
        "Memakai bentuk y = mx + c untuk garis tegak, sehingga garisnya tidak dapat dituliskan sama "
        "sekali.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 persamaan garis singgung kurva "
        "implisit.",
    ),
    s(
        "Kasus batas: titik dengan pembilang dan penyebut sama-sama nol",
        "Pembaca mampu menunjukkan titik tempat dy/dx berbentuk 0/0, lalu menjelaskan bahwa kemiringan di "
        "titik itu belum dapat ditetapkan tanpa pemeriksaan tambahan.",
        [
            "Contoh kurva dengan titik 0/0 pada rumus turunannya",
            "Dua kemungkinan bentuk di titik itu: simpul atau titik teratur dengan arah khusus",
            "Perlunya pemeriksaan lanjutan melalui limit atau bentuk kurva",
        ],
        "Bentuk 0/0 pada dy/dx menandakan bahwa rumus turunan tidak memberi jawaban di titik itu. "
        "Keadaannya disebut titik singular, dan penetapan arah kurva di sana memerlukan pemeriksaan lain.",
        "Pertama cari titik tempat pembilang dan penyebut keduanya nol, lalu periksa apakah titik itu "
        "terletak pada kurva, kemudian tetapkan perlunya pemeriksaan lanjutan, misalnya kurva "
        "y² = x³ mempunyai dy/dx = 3x²/(2y) yang berbentuk 0/0 di titik asal.",
        "Contoh: pada y² = x³ titik asal memberi 0/0 dan kurvanya membentuk puncak tajam, sedangkan pada "
        "x² + y² = 25 tidak ada titik 0/0. Latihan: periksa apakah titik asal pada y² = x⁴ merupakan titik "
        "singular.",
        "Pembahasan berhenti pada pengenalan keadaan itu; penggolongan bentuk simpul dan puncak tajam "
        "menjadi isi Bab 6.",
        "Subbab ini menutup Bab 3 dan menjadi pintu masuk Bab 6.",
        "Menyimpulkan kemiringan di titik 0/0 sama dengan nol karena pembilangnya nol, padahal hasil bagi "
        "0/0 tidak menentukan apa pun.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 titik "
        "dengan turunan implisit berbentuk 0/0.",
    ),
)
