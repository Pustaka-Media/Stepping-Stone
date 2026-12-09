# -*- coding: utf-8 -*-
"""bab05_c03.py — Bab 3 Buku 05: Uji Turunan Kedua dan Kekonkavan."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C3
from bab05.bab05_c03_extra import S6

BAB = bab(
    "Uji Turunan Kedua dan Kekonkavan",
    "Bab ini memakai f″ untuk memutuskan jenis titik kritis tanpa harus menghitung tanda f′ "
    "di dua selang, sekaligus menetapkan kecekungan di sekitar titik itu. Uji di sini "
    "dipakai sebagai alat penyelesaian optimasi; klasifikasi bentuk kurva secara lengkap "
    "beserta daftar titik belok sebagai bahan sketsa menjadi milik Buku 06 Bab 4.",
    s(
        "Turunan kedua sebagai laju perubahan kemiringan",
        "Pembaca mampu menghitung turunan kedua sebuah fungsi dan menafsirkan tandanya "
        "sebagai perubahan kemiringan, bukan sebagai kecuraman kurva itu sendiri.",
        [
            "Notasi f″(x) dan d²y/dx² beserta cara membacanya",
            "Perhitungan turunan kedua polinomial, hasil kali, dan fungsi rasional sederhana",
            "Tafsir tanda f″: kemiringan bertambah atau berkurang ketika x bertambah",
        ],
        "Turunan kedua f″ adalah turunan dari f′. Bila f′ menyatakan kemiringan garis "
        "singgung, f″ menyatakan laju perubahan kemiringan itu terhadap x. Notasi "
        "Leibniznya d²y/dx², notasi aksennya f″(x).",
        "Pertama turunkan f untuk memperoleh f′, lalu turunkan f′ sekali lagi, kemudian "
        "sederhanakan hasilnya, misalnya f(x) = x³ − 3x memberi f′(x) = 3x² − 3 dan "
        "f″(x) = 6x sehingga f″(1) = 6 dan f″(−1) = −6.",
        "Contoh: f(x) = x + 4/x pada x > 0 memberi f′(x) = 1 − 4/x² dan f″(x) = 8/x³, "
        "sehingga f″(2) = 1. Latihan: hitung f″(x) untuk f(x) = x² e^x dan nilai f″(0), "
        "yang memberi f″(x) = e^x(x² + 4x + 2) dan f″(0) = 2.",
        "Perhitungan berhenti pada bentuk f″ dan nilainya; penafsiran tanda sebagai "
        "kecekungan dibahas pada Subbab B, sedangkan turunan tingkat tiga dan seterusnya "
        "menjadi isi Buku 04 Bab 8.",
        "Subbab ini menyiapkan bahan uji turunan kedua pada Subbab C dan D, dan aturan "
        "turunan hasil kali yang dipakai sudah tuntas di Buku 04 Bab 3.",
        "Mengira f″ besar berarti kurva curam, padahal kecuraman diukur oleh f′ sedangkan "
        "f″ mengukur perubahan kecuraman.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.3 hubungan turunan kedua dengan kecekungan.",
    ),
    s(
        "Kecekungan dari tanda turunan kedua",
        "Pembaca mampu menetapkan selang cekung ke atas dan cekung ke bawah dari tanda f″ "
        "dan menjelaskan arti geometrisnya terhadap letak kurva terhadap garis singgungnya.",
        [
            "Definisi cekung ke atas dan cekung ke bawah melalui letak kurva terhadap garis "
            "singgung",
            "Kaitan tanda f″ dengan kedua jenis kecekungan, termasuk syarat fungsi "
            "terturunkan dua kali",
            "Penentuan selang cekung dari tanda f″ yang sudah difaktorkan",
        ],
        "Kurva cekung ke atas pada selang bila kurvanya terletak di atas setiap garis "
        "singgungnya di selang itu, dan f″ > 0 di sana. Kurva cekung ke bawah bila terletak "
        "di bawah setiap garis singgungnya, dan f″ < 0 di sana.",
        "Pertama hitung f″ dan faktorkan, lalu tentukan titik tempat f″ = 0 atau tidak ada "
        "sebagai batas selang, kemudian hitung tanda f″ di tiap selang, misalnya "
        "f(x) = x³ − 3x memberi f″(x) = 6x sehingga cekung ke bawah pada x < 0 dan cekung ke "
        "atas pada x > 0.",
        "Contoh: f(x) = x² cekung ke atas di seluruh garis bilangan karena f″(x) = 2 positif, "
        "sedangkan f(x) = −x² cekung ke bawah karena f″(x) = −2. Latihan: tentukan selang "
        "kecekungan f(x) = x⁴ − 6x², yang memberi f″(x) = 12x² − 12 sehingga cekung ke atas "
        "pada |x| > 1 dan cekung ke bawah pada |x| < 1.",
        "Penetapan selang kecekungan di sini dipakai hanya untuk keperluan uji ekstrem; "
        "penyajian kecekungan bersama kemonotonan dalam tabel sketsa dan penentuan titik "
        "belok secara lengkap menjadi milik Buku 06 Bab 4 dan Bab 12.",
        "Hasil kecekungan dipakai Subbab C untuk menetapkan jenis ekstrem dan dipinjamkan ke "
        "Buku 06 Bab 4, sementara bahan garis singgung yang dipakai sebagai pembanding sudah "
        "dibangun pada Buku 04 Bab 4.",
        "Menukar arti kedua kecekungan, sehingga kurva yang membuka ke atas disebut cekung "
        "ke bawah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 definisi kecekungan.",
    ),
    s(
        "Uji turunan kedua pada titik kritis",
        "Pembaca mampu menetapkan jenis titik kritis memakai tanda f″ di titik itu, dan "
        "menyatakan dengan tepat kapan uji ini tidak memberi keputusan.",
        [
            "Aturan uji: f′(c) = 0 dan f″(c) > 0 berarti minimum lokal, f″(c) < 0 berarti "
            "maksimum lokal",
            "Kasus f″(c) = 0 yang membuat uji gagal dan harus dikembalikan ke uji turunan "
            "pertama",
            "Perbandingan biaya hitung antara uji turunan pertama dan uji turunan kedua",
        ],
        "Uji turunan kedua menyatakan bahwa bila f′(c) = 0 dan f″(c) > 0, maka f(c) adalah "
        "minimum lokal; bila f″(c) < 0, maka f(c) adalah maksimum lokal; bila f″(c) = 0, uji "
        "ini tidak menentukan apa pun.",
        "Pertama cari titik kritis c dari f′(c) = 0, lalu hitung f″(c), kemudian terapkan "
        "aturan tanda dan hitung f(c), misalnya f(x) = x³ − 3x memberi f″(−1) = −6 sehingga "
        "x = −1 adalah maksimum lokal bernilai 2.",
        "Contoh: f(x) = x + 4/x pada x > 0 memberi f′(2) = 0 dan f″(2) = 1 > 0 sehingga "
        "x = 2 adalah minimum lokal bernilai 4. Latihan: tetapkan jenis titik kritis "
        "f(x) = x³ − 6x² + 9x, yang memberi f′(x) = 3(x − 1)(x − 3) dengan f″(1) = −6 "
        "sehingga x = 1 maksimum lokal dan f″(3) = 6 sehingga x = 3 minimum lokal.",
        "Uji ini hanya berlaku pada titik kritis yang membuat f″ terdefinisi dan tidak nol; "
        "bila f″(c) = 0 atau f″ tidak ada, penyelesaian wajib memakai uji turunan pertama "
        "Bab 2 buku ini, sedangkan penamaan titik belok tetap milik Buku 06 Bab 4.",
        "Uji ini menggantikan uji turunan pertama sebagai jalan pintas pada Bab 2 Subbab C, "
        "dan hasilnya dipakai pada penyelesaian masalah optimasi Bab 7 sampai Bab 13.",
        "Menerapkan uji ketika f″(c) = 0 lalu menyimpulkan titik itu bukan ekstrem, padahal "
        "uji tersebut hanya tidak memberi keputusan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 uji turunan "
        "kedua.",
    ),
    s(
        "Membandingkan kedua uji dan memilih yang murah",
        "Pembaca mampu memilih uji turunan pertama atau uji turunan kedua berdasarkan bentuk "
        "fungsi, jumlah titik kritis, dan kemudahan menghitung f″, serta mempertanggungjawabkan "
        "pilihannya.",
        [
            "Kriteria pemilihan: jumlah titik kritis, kerumitan f″, dan keberadaan titik kritis "
            "tanpa turunan",
            "Contoh fungsi yang lebih murah diselesaikan uji turunan pertama karena f″ rumit",
            "Contoh fungsi yang lebih murah diselesaikan uji turunan kedua karena f′ sulit "
            "difaktorkan",
        ],
        "Uji turunan pertama memerlukan tanda f′ di dua selang, sedangkan uji turunan kedua "
        "memerlukan satu nilai f″ di titik kritis. Pemilihan uji disebut murah bila jumlah "
        "langkah hitung dan peluang salahnya lebih kecil.",
        "Pertama hitung daftar titik kritis, lalu perkirakan biaya menghitung f″ di tiap "
        "titik, kemudian pilih uji turunan kedua bila f″ sederhana dan pilih uji turunan "
        "pertama bila ada titik kritis tanpa turunan, misalnya f(x) = |x|(x − 2) wajib memakai "
        "uji turunan pertama karena f″ tidak ada di x = 0.",
        "Contoh: f(x) = x³ e^x lebih murah diuji dengan turunan pertama karena f″ memuat tiga "
        "suku, sedangkan f(x) = x² e^{−x} lebih murah dengan turunan kedua karena f′(x) = "
        "e^{−x}(2x − x²) dan f″(2) = −2e^{−2} < 0 langsung menetapkan maksimum. Latihan: "
        "tentukan uji mana yang dipakai untuk f(x) = x^{2/3}(x − 5) dan sebutkan alasannya.",
        "Perbandingan ini berhenti pada dua uji klasik; uji berbasis turunan tingkat lebih "
        "tinggi untuk kasus f″(c) = 0 diserahkan ke Buku 04 Bab 8, dan analisis bentuk kurva "
        "menjadi milik Buku 06 Bab 4.",
        "Subbab ini merangkum Bab 2 dan Bab 3 sebagai dua alat setara, lalu menyerahkan "
        "pemakaiannya kepada prosedur selang tertutup pada Bab 4 dan masalah terapan pada "
        "Bab 7 sampai Bab 13.",
        "Memakai uji turunan kedua pada titik kritis yang lahir dari ketiadaan f′, sehingga "
        "f″(c) dihitung padahal tidak terdefinisi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.3 ringkasan uji turunan pertama dan kedua.",
    ),
    s(
        "Kasus batas: titik kritis dengan f″ nol yang tetap ekstrem",
        "Pembaca mampu menunjukkan bahwa f″(c) = 0 tidak berarti titik kritis bukan ekstrem, "
        "dengan membedah f(x) = x⁴ dan f(x) = −x⁴ yang keduanya ekstrem di x = 0.",
        [
            "Contoh f(x) = x⁴ dengan f′(0) = 0 dan f″(0) = 0 tetapi x = 0 minimum global",
            "Pembedaan kasus f″(0) = 0 yang ekstrem dari kasus f″(0) = 0 yang bukan ekstrem, "
            "yaitu f(x) = x³",
            "Kesimpulan bahwa f″(c) = 0 menuntut pemeriksaan tanda f′",
        ],
        "Titik kritis dengan f″(c) = 0 disebut titik kritis merosot. Pada titik semacam itu "
        "sifat fungsi ditentukan oleh turunan pertama: tanda f′ di kiri dan kanan c.",
        "Pertama hitung f′ dan f″ di titik kritis, lalu bila f″(c) = 0 periksa tanda f′ di "
        "kedua sisi c, kemudian tetapkan jenisnya melalui perubahan tanda, misalnya "
        "f(x) = x⁴ memberi f′(−0,1) < 0 dan f′(0,1) > 0 sehingga x = 0 minimum.",
        "Contoh: f(x) = x⁴ mempunyai minimum global di x = 0 walaupun f″(0) = 0, sedangkan "
        "g(x) = x³ hanya mempunyai titik belok datar di x = 0. Latihan: periksa x = 0 pada "
        "f(x) = x⁶ dan pada f(x) = x⁷, lalu sebutkan jenis titiknya.",
        "Pembedahan berhenti pada dua contoh polinomial berpangkat; penggolongan umum titik "
        "kritis merosot dan kaitannya dengan titik belok berderajat tinggi menjadi milik "
        "Buku 06 Bab 12.",
        "Subbab ini menutup Bab 3 dengan menunjukkan batas uji turunan kedua, lalu "
        "menyerahkan kasus sisa itu kepada uji turunan pertama Bab 2.",
        "Menyimpulkan bukan ekstrem hanya karena f″(c) = 0, sehingga minimum pada x⁴ "
        "terlewat.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 kasus uji turunan "
        "kedua yang gagal.",
    ),
    A3_C3,
    S6,
)
