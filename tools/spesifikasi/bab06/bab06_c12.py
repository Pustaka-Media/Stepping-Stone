# -*- coding: utf-8 -*-
"""bab06_c12.py — Bab 12 Buku 06: Kekonkavan Fungsi Aljabar dan Transenden serta Titik Belok Lanjutan."""

from _umum import bab, s

BAB = bab(
    "Kekonkavan Fungsi Aljabar dan Transenden serta Titik Belok Lanjutan",
    "Bab ini memperluas pemeriksaan kecekungan ke fungsi yang turunan keduanya jauh lebih rumit: "
    "fungsi rasional, fungsi eksponensial, dan fungsi logaritma. Alatnya tetap tanda f″, tetapi "
    "titik beloknya dapat muncul di tempat yang tidak terlihat dari rumus sederhana, sehingga "
    "pemeriksaan perpindahan tanda menjadi wajib.",
    s(
        "Kecekungan fungsi rasional dan titik beloknya",
        "Pembaca mampu menentukan selang kecekungan dan titik belok fungsi rasional dengan memeriksa "
        "pembilang turunan keduanya.",
        [
            "Penurunan kedua fungsi rasional dan penulisan pembilangnya sebagai penentu tanda",
            "Penyebut berpangkat genap yang tidak memengaruhi tanda",
            "Contoh f(x) = 1/(1 + x²) yang titik beloknya di x = ±1/√3",
        ],
        "Kecekungan fungsi rasional ditentukan oleh tanda pembilang turunan keduanya, karena penyebut "
        "berpangkat genap selalu positif pada domain. Titik beloknya adalah titik tempat pembilang itu "
        "berganti tanda.",
        "Pertama turunkan dua kali dengan aturan hasil bagi, lalu sederhanakan dan tulis pembilang f″, "
        "kemudian tentukan tanda pembilang itu per selang, misalnya f(x) = x/(x² + 1) memberi "
        "f″(x) = 2x(x² − 3)/(x² + 1)³ sehingga titik beloknya di x = 0 dan x = ±√3.",
        "Contoh: f(x) = x/(x² + 1) cekung ke bawah pada (−∞, −√3), cekung ke atas pada (−√3, 0), "
        "cekung ke bawah pada (0, √3), dan cekung ke atas sesudahnya. Latihan: tentukan titik belok "
        "f(x) = 1/(x² + 1).",
        "Pembahasan berbatas pada fungsi rasional dengan penyebut tak pernah nol dalam bentuk kuadrat "
        "tunggal; fungsi rasional lengkap beserta semua penandanya dibahas pada Bab 14.",
        "Subbab ini memakai aturan hasil bagi Buku 04 Bab 5 dan melengkapi Bab 4 Subbab B.",
        "Menyimpulkan titik belok dari penyebut turunan kedua yang nol, padahal penyebut nol justru "
        "titik terlarang, bukan titik belok.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "kecekungan fungsi rasional.",
    ),
    s(
        "Kecekungan fungsi eksponensial dan logaritma",
        "Pembaca mampu menentukan kecekungan fungsi eksponensial dan logaritma, lalu menjelaskan "
        "mengapa salah satunya hampir selalu cekung ke arah yang sama.",
        [
            "e^x yang selalu cekung ke atas karena turunan keduanya sama dengan fungsinya",
            "ln x yang selalu cekung ke bawah pada domainnya",
            "Contoh x e^{−x} yang kecekungannya berganti di x = 2",
        ],
        "Kecekungan fungsi eksponensial murni tetap di seluruh domain karena turunan keduanya sama "
        "dengan fungsinya. Pergantian kecekungan baru muncul ketika fungsi itu dikalikan polinomial.",
        "Pertama hitung f″, lalu faktorkan dan tentukan tandanya per selang, kemudian simpulkan "
        "kecekungan dan titik beloknya, misalnya f(x) = x e^{−x} memberi f″(x) = e^{−x}(x − 2) sehingga "
        "kecekungan berganti di x = 2.",
        "Contoh: f(x) = x e^{−x} cekung ke bawah untuk x < 2 dan cekung ke atas untuk x > 2, dengan "
        "titik belok di (2; 0,271). Latihan: tentukan titik belok f(x) = x² ln x untuk x > 0.",
        "Pembahasan berbatas pada fungsi dengan satu titik belok; fungsi transenden yang lebih rumit "
        "dianalisis dengan pola yang sama, dan pemakaian alat hitung untuk memeriksanya dibahas pada "
        "Bab 17.",
        "Subbab ini memakai turunan eksponensial dan logaritma Buku 04 Bab 6 dan melengkapi Bab 11.",
        "Menganggap e^x selalu mempunyai titik belok di nol karena grafiknya tampak berbelok di sana, "
        "padahal kecekungannya tidak pernah berganti.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 kecekungan fungsi transenden.",
    ),
    s(
        "Titik belok berderajat tinggi dan perpindahan tanda yang halus",
        "Pembaca mampu menentukan titik belok fungsi yang turunan keduanya memuat faktor berpangkat "
        "tinggi, dengan memeriksa pangkat faktor itu satu per satu.",
        [
            "Faktor berpangkat ganjil pada f″ yang menghasilkan titik belok",
            "Faktor berpangkat genap pada f″ yang tidak menghasilkan titik belok",
            "Contoh f(x) = x⁵ yang titik beloknya di nol dan f(x) = x⁶ yang tidak punya titik belok",
        ],
        "Titik belok berderajat tinggi adalah titik belok yang berasal dari faktor berpangkat ganjil "
        "pada f″. Faktor berpangkat genap tidak mengubah tanda f″, sehingga titik itu bukan titik belok.",
        "Pertama faktorkan f″ selengkap mungkin, lalu catat pangkat setiap faktor, kemudian tetapkan "
        "titik belok hanya dari faktor berpangkat ganjil, misalnya f(x) = x⁵ memberi f″(x) = 20x³ "
        "sehingga x = 0 titik belok.",
        "Contoh: f(x) = x⁵ mempunyai titik belok di (0, 0) karena f″ = 20x³ berganti tanda, sedangkan "
        "f(x) = x⁶ tidak mempunyai titik belok karena f″ = 30x⁴ tidak berganti tanda. Latihan: tentukan "
        "titik belok f(x) = x⁷ − 3x.",
        "Pembacaan pangkat faktor ini sudah diperkenalkan pada Buku 05 Bab 2 Subbab E untuk titik "
        "kritis; di sini diterapkan pada turunan kedua, dan penggolongan umum fungsi berderajat tinggi "
        "tidak dibahas lebih jauh.",
        "Subbab ini memperluas Bab 4 Subbab B ke pangkat tinggi dan menjadi bahan pemeriksaan Bab 18.",
        "Menyimpulkan titik belok hanya karena f″ = 0, sehingga fungsi seperti x⁶ dilaporkan mempunyai "
        "titik belok di nol.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pangkat faktor pada "
        "turunan kedua.",
    ),
    s(
        "Kecekungan fungsi komposisi dan pengaruh fungsi dalam",
        "Pembaca mampu menentukan kecekungan fungsi komposisi seperti e^{−x²} dan ln(x² + 1) dengan "
        "memeriksa turunan keduanya, lalu menghubungkannya dengan bentuk fungsi dalam.",
        [
            "Penurunan kedua e^{−x²} beserta letak dua titik beloknya",
            "Penurunan kedua ln(x² + 1) beserta perubahan kecekungannya",
            "Kesimpulan bahwa lengkung fungsi luar dapat dibalik oleh fungsi dalam",
        ],
        "Kecekungan fungsi komposisi ditentukan bersama oleh fungsi luar dan fungsi dalam. Fungsi luar "
        "yang selalu cekung ke atas dapat menghasilkan kurva cekung ke bawah ketika fungsi dalamnya "
        "melengkung ke arah berlawanan.",
        "Pertama hitung f′ dengan aturan rantai, lalu hitung f″ dan faktorkan, kemudian tentukan "
        "tandanya per selang, misalnya f(x) = e^{−x²} memberi f″(x) = e^{−x²}(4x² − 2) sehingga titik "
        "beloknya di x = ±1/√2.",
        "Contoh: f(x) = e^{−x²} cekung ke atas untuk |x| > 1/√2 dan cekung ke bawah di antaranya, "
        "sedangkan f(x) = ln(x² + 1) cekung ke atas untuk |x| < 1 dan ke bawah di luarnya. Latihan: "
        "tentukan titik belok f(x) = e^{−x²/2}.",
        "Pembahasan berbatas pada komposisi dua lapis; komposisi lebih dalam dianalisis dengan pola yang "
        "sama, sedangkan pembacaan bentuk kurvanya memakai sketsa Bab 5.",
        "Subbab ini melanjutkan Subbab B dan memakai aturan rantai Buku 04 Bab 3.",
        "Menyimpulkan kecekungan fungsi komposisi sama dengan kecekungan fungsi luarnya, sehingga "
        "e^{−x²} dikira selalu cekung ke atas seperti e^x.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 peran turunan kedua "
        "pada bentuk permukaan fungsi komposisi.",
    ),
    s(
        "Kasus batas: titik belok pada fungsi yang tidak terturunkan dua kali di seluruh domain",
        "Pembaca mampu menangani fungsi yang f″-nya tidak terdefinisi di sebagian domain, lalu "
        "menetapkan titik belok dengan membandingkan kecekungan di penggal yang sah.",
        [
            "Contoh f(x) = x^{2/3} yang f″ tidak terdefinisi di nol",
            "Pemeriksaan kecekungan pada penggal yang sah di kedua sisi titik itu",
            "Kesimpulan bahwa titik itu titik belok walaupun f″ tidak ada",
        ],
        "Titik belok pada fungsi yang tidak terturunkan dua kali terjadi ketika kecekungan berganti "
        "tanpa nilai f″ di titik itu. Pemeriksaannya dilakukan dengan membandingkan kecekungan pada "
        "penggal di kedua sisi.",
        "Pertama tetapkan penggal domain yang f″-nya terdefinisi, lalu tentukan kecekungan pada tiap "
        "penggal, kemudian simpulkan titik belok bila kecekungannya berbeda, misalnya f(x) = x^{2/3} "
        "memberi f″ = −(2/9)x^{−4/3} yang selalu negatif di kedua penggal.",
        "Contoh: f(x) = x^{2/3} cekung ke bawah di kedua penggalnya sehingga titik nol bukan titik "
        "belok, sedangkan f(x) = x^{5/3} mempunyai kecekungan berbeda di kedua sisi nol sehingga titik "
        "itu titik belok. Latihan: periksa apakah x = 0 pada f(x) = x^{4/3} merupakan titik belok.",
        "Pembahasan berhenti pada keluarga fungsi berpangkat pecah; penggolongan tuntas titik tak "
        "terturunkan sudah dibahas pada Buku 04 Bab 12, dan bentuk grafiknya pada Bab 9.",
        "Subbab ini menutup Bab 12 dan menyatukan tiga jenis titik belok, yaitu dari f″ = 0, dari "
        "pangkat faktor, dan dari f″ yang tidak terdefinisi.",
        "Menghapus titik yang f″-nya tidak terdefinisi dari daftar calon titik belok, sehingga titik "
        "belok pada pangkat pecah terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 titik "
        "belok pada fungsi dengan turunan kedua tak terdefinisi.",
    ),
)
