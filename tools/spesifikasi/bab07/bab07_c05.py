# -*- coding: utf-8 -*-
"""bab07_c05.py — Bab 5 Buku 07: Turunan Implisit pada Ekspresi Majemuk dan Campuran."""

from _umum import bab, s

BAB = bab(
    "Turunan Implisit pada Ekspresi Majemuk dan Campuran",
    "Bab ini menerapkan aturan rantai, hasil kali, dan hasil bagi pada ekspresi yang mengikat dua peubah "
    "tanpa bentuk eksplisit. Yang diuji bukan aturan barunya, melainkan ketepatan memilih aturan pada "
    "setiap suku dan kerapian mengumpulkan suku yang memuat dy/dx.",
    s(
        "Suku hasil kali yang memuat kedua peubah",
        "Pembaca mampu menurunkan suku berbentuk xy, x²y, dan xy³ dengan aturan hasil kali, lalu "
        "mengumpulkan sukunya dengan benar.",
        [
            "Hasil turunan xy sebesar y + x y′",
            "Hasil turunan x²y sebesar 2xy + x² y′",
            "Contoh x² + xy = 6 yang memberi y′ = −(2x + y)/x",
        ],
        "Suku hasil kali adalah suku yang memuat kedua peubah dalam bentuk perkalian. Turunannya memakai "
        "aturan hasil kali, dan salah satu bagiannya menyumbang faktor dy/dx.",
        "Pertama turunkan faktor pertama sambil menahan faktor kedua, lalu turunkan faktor kedua dengan "
        "menyertakan dy/dx, kemudian jumlahkan hasilnya, misalnya xy menjadi y + x y′.",
        "Contoh: dari x² + xy = 6 diperoleh 2x + y + x y′ = 0 sehingga y′ = −(2x + y)/x, dan di titik (2, 2) "
        "nilainya −3. Latihan: tentukan y′ dari x³y + x = 10.",
        "Pembahasan tidak mengulang pembuktian aturan hasil kali yang sudah dibahas pada Buku 04 Bab 5; "
        "yang dilatih di sini penerapannya pada suku campuran.",
        "Subbab ini memakai aturan hasil kali Buku 04 Bab 5 dan menjadi dasar Subbab B sampai D.",
        "Menurunkan xy sebagai y saja, sehingga suku x y′ hilang dan persamaan tidak dapat diselesaikan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 suku hasil "
        "kali pada diferensiasi implisit.",
    ),
    s(
        "Suku hasil bagi dan pangkat negatif",
        "Pembaca mampu menurunkan suku berbentuk y/x atau x/y dengan aturan hasil bagi, lalu menuliskan "
        "hasilnya dalam satu pecahan.",
        [
            "Hasil turunan y/x sebesar (x y′ − y)/x²",
            "Penulisan ulang sebagai pangkat negatif untuk memeriksa hasil",
            "Contoh x² + y/x = 3 yang memberi y′ setelah penyederhanaan",
        ],
        "Suku hasil bagi adalah suku berbentuk pembagian dua ekspresi yang memuat peubah. Turunannya "
        "memakai aturan hasil bagi, dan hasilnya paling rapi bila ditulis sebagai satu pecahan dengan "
        "penyebut dikuadratkan.",
        "Pertama tandai pembilang dan penyebut, lalu terapkan aturan hasil bagi dengan menyertakan dy/dx "
        "pada turunan pembilang, kemudian sederhanakan menjadi satu pecahan, misalnya y/x menjadi "
        "(x y′ − y)/x².",
        "Contoh: dari x² + y/x = 3 diperoleh 2x + (x y′ − y)/x² = 0 sehingga y′ = (y − 2x³)/x. Latihan: "
        "tentukan y′ dari x/y + y = 4.",
        "Pembahasan tidak mengulang aturan hasil bagi Buku 04 Bab 5; penulisan ulang sebagai pangkat "
        "negatif dipakai hanya sebagai pemeriksaan, bukan sebagai cara utama.",
        "Subbab ini melanjutkan Subbab A dengan aturan yang berbeda pada suku campuran.",
        "Menurunkan pembilang dan penyebut secara terpisah lalu membaginya, sehingga hasilnya kehilangan "
        "suku silang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 suku hasil bagi pada persamaan "
        "implisit.",
    ),
    s(
        "Suku campuran dengan fungsi transenden",
        "Pembaca mampu menurunkan suku seperti sin(xy), e^{xy}, dan ln(y/x) dengan menggabungkan aturan "
        "rantai, hasil kali, dan hasil bagi.",
        [
            "Hasil turunan sin(xy) sebesar cos(xy)·(y + x y′)",
            "Hasil turunan e^{xy} dan ln(y/x) beserta faktor dalamnya",
            "Contoh e^{xy} = x + y yang diturunkan sekali",
        ],
        "Suku transenden campuran adalah suku yang menggabungkan fungsi transenden dengan perkalian atau "
        "pembagian kedua peubah. Penurunannya menuntut aturan rantai pada lapisan luar dan aturan hasil "
        "kali atau bagi pada lapisan dalam.",
        "Pertama turunkan fungsi luarnya, lalu turunkan isi yang memuat kedua peubah dengan aturan yang "
        "sesuai, kemudian kumpulkan suku ber-dy/dx, misalnya sin(xy) menjadi cos(xy)·(y + x y′).",
        "Contoh: dari e^{xy} = x + y diperoleh e^{xy}(y + x y′) = 1 + y′ sehingga y′ = (1 − y e^{xy})/(x "
        "e^{xy} − 1). Latihan: tentukan y′ dari ln(xy) = x + 2.",
        "Pembahasan berbatas pada fungsi transenden yang turunannya sudah dikenal; penggabungan tiga "
        "lapis dikerjakan dengan pola yang sama dan tidak ditambah di sini.",
        "Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D.",
        "Menurunkan sin(xy) sebagai cos(xy) saja, sehingga faktor dalam (y + x y′) hilang seluruhnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 suku transenden pada diferensiasi "
        "implisit.",
    ),
    s(
        "Menyusun ulang persamaan untuk mengumpulkan dy/dx",
        "Pembaca mampu menyusun ulang persamaan hasil penurunan agar semua suku ber-dy/dx berada di satu "
        "ruas, lalu menyelesaikan bentuk akhirnya.",
        [
            "Pemindahan suku ber-dy/dx ke satu ruas sebagai langkah baku",
            "Pengeluaran faktor dy/dx dari beberapa suku sekaligus",
            "Contoh penyelesaian pada persamaan yang memuat tiga suku campuran",
        ],
        "Pengumpulan suku adalah langkah memindahkan semua suku yang memuat dy/dx ke satu ruas dan suku "
        "lain ke ruas lainnya. Setelah terkumpul, faktor dy/dx dapat dikeluarkan dan dibagi.",
        "Pertama tandai semua suku yang memuat dy/dx, lalu pindahkan ke satu ruas, kemudian keluarkan "
        "faktornya dan bagi, misalnya 2x + y + x y′ = 0 menjadi x y′ = −2x − y sehingga y′ = −(2x + y)/x.",
        "Contoh: dari x²y + y³ = 8 diperoleh 2xy + x² y′ + 3y² y′ = 0 sehingga y′ = −2xy/(x² + 3y²). "
        "Latihan: tentukan y′ dari x y² + sin y = 5.",
        "Pembahasan tidak menambah aturan baru; langkah ini murni penyusunan ulang aljabar yang sudah "
        "dibahas pada Buku 01 Bab 7.",
        "Subbab ini menyatukan Subbab A sampai C dan menyiapkan latihan campuran pada Bab 20.",
        "Membagi kedua ruas sebelum mengeluarkan faktor dy/dx, sehingga sebagian suku ber-dy/dx ikut "
        "terbuang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 penyelesaian "
        "dy/dx pada persamaan campuran.",
    ),
    s(
        "Kasus batas: suku yang membuat dy/dx tidak dapat diselesaikan",
        "Pembaca mampu menunjukkan keadaan ketika penyelesaian dy/dx mustahil, lalu menjelaskan arti "
        "geometrinya pada kurva.",
        [
            "Keadaan ketika koefisien dy/dx menjadi nol setelah pengumpulan",
            "Hubungan keadaan itu dengan garis singgung tegak",
            "Contoh x² + y² = 25 di titik (0, 5)",
        ],
        "dy/dx tidak dapat diselesaikan bila koefisiennya nol setelah pengumpulan. Secara geometri "
        "keadaan itu berarti garis singgung kurva tegak, sehingga kemiringannya memang tidak berhingga.",
        "Pertama kumpulkan suku ber-dy/dx, lalu periksa koefisiennya, kemudian bila koefisien itu nol "
        "tetapkan garis singgung tegak, misalnya pada x² + y² = 25 koefisien 2y menjadi nol di y = 0.",
        "Contoh: pada x² + y² = 25 di titik (0, 5) koefisien 2y = 10 bukan nol, tetapi pembilang dan "
        "penyebut menjadi nol setelah dibagi, sehingga bentuknya 0/0 dan memerlukan pemeriksaan Bab 6. "
        "Latihan: periksa titik mana pada x² − y² = 4 yang koefisien dy/dx-nya nol.",
        "Pembahasan berhenti pada pengenalan keadaan itu; penggolongan bentuk kurva di titik singular "
        "menjadi isi Bab 6, dan penanganan titiknya pada Bab 3 Subbab E.",
        "Subbab ini menutup Bab 5 dan menyiapkan Bab 6.",
        "Menyimpulkan dy/dx tidak ada di mana pun karena satu titik gagal diselesaikan, padahal hanya "
        "titik itu yang bermasalah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 keadaan ketika dy/dx tidak "
        "dapat diselesaikan.",
    ),
)
