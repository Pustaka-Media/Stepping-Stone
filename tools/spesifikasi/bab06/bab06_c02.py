# -*- coding: utf-8 -*-
"""bab06_c02.py — Bab 2 Buku 06: Pembuat Nol, Akar Polinomial, dan Interval Tanda."""

from _umum import bab, s

BAB = bab(
    "Pembuat Nol, Akar Polinomial, dan Interval Tanda",
    "Bab ini menyiapkan bahan pertama sketsa, yaitu letak titik potong sumbu dan tanda fungsi di "
    "antara titik potong itu. Alatnya pemfaktoran dan tabel tanda, bukan rumus akar umum yang "
    "tidak ada untuk pangkat lima ke atas. Pembahasan pembagian polinomial dan teorema sisa yang "
    "menopangnya sudah tuntas di Buku 01 Bab 5 dan tidak diulang.",
    s(
        "Pembuat nol fungsi dan titik potong sumbu",
        "Pembaca mampu menentukan seluruh pembuat nol sebuah fungsi pada domainnya dan menyatakannya "
        "sebagai titik potong sumbu x.",
        [
            "Definisi pembuat nol sebagai penyelesaian f(x) = 0",
            "Pembedaan pembuat nol dari titik potong sumbu y, yaitu f(0)",
            "Penyelesaian f(x) = 0 pada fungsi terfaktor, fungsi rasional, dan fungsi berakar",
        ],
        "Pembuat nol fungsi f adalah bilangan c di domain dengan f(c) = 0. Titik potong sumbu x "
        "adalah pasangan (c, 0), sedangkan titik potong sumbu y adalah (0, f(0)).",
        "Pertama faktorkan f selengkap mungkin, lalu selesaikan setiap faktor sama dengan nol, "
        "kemudian saring akar yang tidak termasuk domain, misalnya f(x) = (x − 2)(x + 3) memberi "
        "pembuat nol x = 2 dan x = −3.",
        "Contoh: f(x) = x³ − 3x = x(x − √3)(x + √3) memberi tiga pembuat nol, yaitu 0, √3, dan −√3. "
        "Latihan: tentukan seluruh pembuat nol f(x) = x⁴ − 4x² dan tuliskan titik potong sumbu x-nya.",
        "Pembahasan berhenti pada pembuat nol yang dapat dicari dengan pemfaktoran; akar yang tidak "
        "dapat difaktorkan dicari secara berulang dengan metode Bab 17 Buku 05, dan pembagian "
        "polinomial yang menopang pemfaktoran sudah tuntas di Buku 01 Bab 5.",
        "Subbab ini memakai pemfaktoran dari Buku 01 Bab 6 dan menjadi bahan pertama tabel tanda "
        "pada Subbab C.",
        "Menyebut f(0) sebagai pembuat nol, padahal f(0) adalah titik potong sumbu y yang "
        "nilainya jarang nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "titik potong sebagai penanda sketsa.",
    ),
    s(
        "Multiplisitas akar dan bentuk kurva di titik potong",
        "Pembaca mampu menetapkan perilaku kurva di sebuah titik potong dari pangkat faktornya, "
        "yaitu memotong, menyinggung, atau menyinggung sambil berbelok.",
        [
            "Akar berpangkat ganjil satu yang membuat kurva memotong sumbu",
            "Akar berpangkat genap yang membuat kurva menyinggung sumbu tanpa melewatinya",
            "Akar berpangkat ganjil tiga atau lebih yang membuat kurva mendatar sesaat lalu memotong",
        ],
        "Multiplisitas akar adalah pangkat faktor (x − c) pada bentuk terfaktor f. Akar berpangkat "
        "ganjil membuat kurva memotong sumbu, akar berpangkat genap membuat kurva menyinggung sumbu.",
        "Pertama faktorkan f selengkap mungkin, lalu catat pangkat setiap faktor, kemudian tetapkan "
        "perilaku kurva di titik itu dan tanda fungsi di kedua sisinya, misalnya f(x) = (x − 1)²(x + "
        "2) menyinggung sumbu di x = 1 dan memotongnya di x = −2.",
        "Contoh: f(x) = (x − 1)²(x + 2) menyinggung sumbu x di x = 1 karena pangkatnya genap, dan "
        "memotong sumbu di x = −2 karena pangkatnya ganjil. Latihan: tentukan perilaku kurva di "
        "setiap titik potong f(x) = x³(x − 2)².",
        "Penetapan perilaku di sini hanya pada titik potong sumbu; analisis bentuk kurva di titik "
        "kritis berpangkat serupa menjadi isi Bab 4 Subbab D.",
        "Subbab ini memakai pengertian pangkat faktor dari Buku 01 Bab 20 dan menjadi bahan penting "
        "bagi gambar Bab 5.",
        "Menganggap semua titik potong dilewati kurva, sehingga akar berpangkat genap digambar "
        "seperti akar biasa.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 pengaruh multiplisitas "
        "akar pada bentuk grafik.",
    ),
    s(
        "Interval tanda dan penyusunan garis bilangan",
        "Pembaca mampu menetapkan tanda fungsi pada setiap selang di antara pembuat nolnya dengan "
        "satu titik uji per selang, lalu menuliskannya pada garis bilangan.",
        [
            "Pembagian domain oleh pembuat nol dan titik terlarang menjadi selang-selang",
            "Pemilihan titik uji dan pembacaan tanda dari faktor berpangkat",
            "Penulisan hasil sebagai daerah positif dan daerah negatif",
        ],
        "Interval tanda adalah selang di antara dua titik penanda tempat tanda fungsi tetap. Karena "
        "fungsi kontinu hanya dapat berganti tanda dengan melewati nol atau titik terlarang, tanda "
        "cukup ditetapkan sekali pada tiap selang.",
        "Pertama susun seluruh pembuat nol dan titik terlarang secara menaik, lalu bentuk selang di "
        "antaranya, kemudian hitung tanda f di satu titik uji tiap selang, misalnya f(x) = x² − 4 "
        "bertanda positif di luar [−2, 2] dan negatif di dalamnya.",
        "Contoh: f(x) = x³ − 3x bertanda negatif pada (−∞, −√3), positif pada (−√3, 0), negatif "
        "pada (0, √3), dan positif pada (√3, ∞). Latihan: tentukan interval tanda f(x) = x⁴ − 4x².",
        "Penentuan interval tanda ini dipakai sebagai bahan gambar; penyelesaian pertidaksamaan "
        "dengan cara yang sama sudah dilatih pada Buku 01 Bab 3 dan tidak dibahas ulang.",
        "Subbab ini menyiapkan tabel tanda gabungan pada Bab 1 Subbab D dan memakai titik uji yang "
        "sama seperti garis bilangan Bab 2 Buku 05.",
        "Menyimpulkan tanda seluruh selang dari tanda di satu titik kritis, sehingga selang yang "
        "tandanya berbeda ikut salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 tabel tanda fungsi.",
    ),
    s(
        "Pemfaktoran bertahap untuk polinomial berderajat tinggi",
        "Pembaca mampu memfaktorkan polinomial berderajat tiga dan empat secara bertahap dengan "
        "mengeluarkan faktor bersama, memakai pengelompokan, dan menebak akar rasional.",
        [
            "Pengeluaran faktor bersama dan faktor x berpangkat terkecil",
            "Pemakaian teorema akar rasional untuk menebak akar bulat atau pecahan sederhana",
            "Penurunan derajat dengan pembagian setelah satu akar ditemukan",
        ],
        "Pemfaktoran bertahap adalah urutan langkah yang menurunkan derajat polinomial satu demi "
        "satu: keluarkan faktor bersama, coba akar rasional, bagi, lalu ulangi pada hasil bagi.",
        "Pertama keluarkan faktor bersama, lalu coba akar rasional yang mungkin, kemudian bagi "
        "polinomial dengan faktor yang berhasil dan ulangi, misalnya x³ − 2x² − 5x + 6 memberi akar "
        "x = 1 sehingga terbagi menjadi (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2).",
        "Contoh: x³ − 2x² − 5x + 6 terfaktor menjadi (x − 1)(x − 3)(x + 2) dengan akar 1, 3, dan "
        "−2. Latihan: faktorkan x⁴ − 5x² + 4 selengkap mungkin.",
        "Pembahasan berbatas pada polinomial dengan akar rasional sederhana; akar irasional atau "
        "kompleks hanya disebut dan landasan formalnya menjadi bahan Buku 01 Bab 6 serta Buku 39.",
        "Subbab ini menjadi alat kerja Subbab A dan B, dan memakai pembagian polinomial Buku 01 "
        "Bab 5.",
        "Berhenti setelah menemukan satu akar lalu menganggap polinomialnya selesai difaktorkan, "
        "sehingga titik potong lainnya hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "pemfaktoran polinomial pada sketsa kurva.",
    ),
    s(
        "Kasus batas: pembuat nol yang berimpit dan tidak terlihat pada gambar",
        "Pembaca mampu menunjukkan bahwa dua pembuat nol yang berdekatan dapat tampak seperti satu "
        "titik pada sketsa berskala kasar, lalu menjelaskan cara memeriksanya.",
        [
            "Contoh akar berdekatan, yaitu x = 1 dan x = 1,01 pada polinomial berderajat dua",
            "Penandaan akar berganda yang berimpit pada satu titik gambar",
            "Pemeriksaan melalui pemfaktoran, bukan melalui gambar",
        ],
        "Pembuat nol berimpit adalah dua akar yang letaknya sangat berdekatan sehingga pada skala "
        "gambar tertentu tampak sebagai satu titik. Keberadaannya hanya dapat dipastikan melalui "
        "pemfaktoran atau perhitungan, bukan melalui gambar.",
        "Pertama faktorkan polinomial selengkap mungkin, lalu bandingkan jarak antar-akar dengan "
        "skala gambar, kemudian tandai keduanya sebagai dua titik terpisah bila jaraknya lebih "
        "kecil daripada ketelitian gambar, misalnya x² − 2,01x + 1,01 memberi akar 1 dan 1,01.",
        "Contoh: f(x) = x² − 2,01x + 1,01 = (x − 1)(x − 1,01) mempunyai dua titik potong yang pada "
        "skala 0 sampai 10 menyatu dalam satu piksel. Latihan: periksa apakah f(x) = x³ − 3,01x² + "
        "3,01x − 1 mempunyai satu atau beberapa akar yang berdekatan.",
        "Pembahasan berhenti pada pengenalan keadaan akar berdekatan; perlakuan formal akar berganda "
        "dan pengaruhnya pada turunan menjadi bahan Buku 01 Bab 20 dan Buku 04 Bab 8.",
        "Subbab ini menutup Bab 2 dengan peringatan yang sama seperti Bab 20 Buku 05 Subbab D, yaitu "
        "gambar bukan bukti.",
        "Menyimpulkan fungsi tidak memotong sumbu karena gambarnya tampak hanya menyinggung, "
        "padahal ada dua akar berdekatan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "catatan tentang keandalan gambar.",
    ),
)
