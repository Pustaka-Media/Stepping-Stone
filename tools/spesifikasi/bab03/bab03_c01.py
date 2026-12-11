# -*- coding: utf-8 -*-
"""bab03_c01.py — Bab 1 Buku 03: Pengertian limit sebagai pendekatan terukur."""

from _umum import bab, s

BAB = bab(
    "Pengertian limit sebagai pendekatan terukur",
    "Gagasan limit dimasuki lewat angka dan gambar lebih dulu, yaitu kemiringan sekan, tabel "
    "nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik, "
    "sebelum notasi epsilon-delta dipakai, dan pembaca dapat menuliskan dugaan limit sebuah "
    "fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai "
    "yang didekati di sekitarnya, dan memperkirakan nilai itu pada titik yang tidak termasuk "
    "domain, dan Definisi epsilon-delta dan urutan kuantor belum dipakai di bab ini. Tanpa "
    "definisi epsilon-delta dan urutan kuantor; ketelitian gagasan ini didefinisikan pada Bab 2 "
    "buku ini, dan domain alami bentuk aljabar milik Buku 01 Bab 11.",
    s(
        "Kemiringan sekan sebagai sumber angka gagasan limit",
        "Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di "
        "titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu",
        [
            "Kemiringan sekan antara dua titik pada kurva",
            "Penyederhanaan hasil bagi selisihnya",
            "Pembacaan kecenderungan nilai saat titik kedua bergeser menuju titik pertama",
        ],
        "Garis sekan adalah garis yang memotong kurva di dua titik berbeda, dan kemiringan garis "
        "singgung di satu titik adalah nilai yang didekati kemiringan sekan ketika titik kedua "
        "bergerak menuju titik pertama tanpa pernah berimpit. m(x) menyatakan kemiringan sekan dari "
        "(2; 4) ke (x; x²), h menyatakan selisih x − 2, dan tanda x → 2 dibaca x mendekati 2 serta "
        "bukan x sama dengan 2.",
        "M(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 selama x ≠ 2, lalu substitusikan "
        "x = 1,9 yang memberi m = 3,9, kemudian x = 1,99 yang memberi m = 3,99, selanjutnya x = 1,999 "
        "yang memberi m = 3,999 sehingga m mendekati 4 = 2 + 2",
        "Contoh: Contoh pertama memakai sekan dari (2; 4) ke (1,9; 3,61) yang memberi kemiringan 3,9 "
        "dan berlaku untuk setiap x ≠ 2, sedangkan contoh kedua memakai sekan ke (2,01; 4,0401) yang "
        "memberi kemiringan 4,01 lalu ke (2,1; 4,41) yang memberi 4,1. Latihan: tentukan kemiringan "
        "sekan y = x² dari (2, 4) ke titik x = 2,5 dan ke titik x = 2,1.",
        "Subbab ini berhenti pada kecenderungan numerik dari tabel kemiringan sekan, sedangkan uji "
        "keabsahannya memakai definisi formal yang didefinisikan pada Bab 2 buku ini. Kurva yang "
        "dipakai adalah y = x² dengan domain seluruh bilangan real, sedangkan kemiringan garis "
        "singgung sebagai objek turunan tidak dibahas di sini karena tuntas di: Buku 01 Bab 23 pada "
        "penyederhanaan hasil bagi beda hingga.",
        "Subbab B di bab ini memisahkan nilai di titik dari nilai di sekitar titik, sedangkan "
        "penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di Buku 01 Bab 23",
        "Menyederhanakan (x² − 4)/(x − 2) menjadi x + 2 lalu menyebut kedua fungsi identik padahal "
        "domainnya berbeda; membagi dengan x − 2 tanpa menuliskan syarat x ≠ 2; membaca kemiringan "
        "sekan tepat di x = 2 sebagai nilai yang terdefinisi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "gagasan limit.",
    ),
    s(
        "Nilai fungsi di titik dan nilai yang didekati di sekitar titik",
        "Membedakan tiga keadaan yang sering tercampur, yaitu nilai f(a), nilai yang didekati f(x) "
        "ketika x menuju a, dan ada tidaknya hubungan wajib antara keduanya",
        [
            "Evaluasi tepat di titik",
            "Evaluasi di titik sekitar dari dua arah",
            "Kesimpulan bahwa keberadaan limit tidak menuntut fungsi terdefinisi di titik tersebut",
        ],
        "Nilai di titik adalah f(a), yaitu keluaran fungsi ketika masukannya tepat a, sedangkan nilai "
        "di sekitar titik adalah kumpulan keluaran f(x) untuk x yang dekat ke a tetapi x ≠ a. f(a) "
        "dipakai untuk nilai di titik, f(x) dengan x → a untuk nilai sekitar, dan g(x) = (x² − 4)/(x "
        "− 2) sebagai contoh fungsi yang tidak memiliki g(2).",
        "F(x) = 2x + 3 memberi f(1) = 5 dan f(1,04) = 5,08 dengan selisih 0,08, sedangkan g(x) = (x² "
        "− 4)/(x − 2) tidak memuat g(2) tetapi g(1,99) = 3,99 dan g(2,01) = 4,01, lalu bandingkan "
        "keduanya dan simpulkan nilai sekitar g mendekati 4 = 2 + 2",
        "Contoh: Contoh pertama memakai f(x) = 2x + 3 yang berlaku untuk setiap x real dengan f(0,96) "
        "= 4,92 dan f(1,04) = 5,08, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang "
        "berlaku untuk x ≠ 2 dengan g(1,9) = 3,9 dan g(2,1) = 4,1. Latihan: tentukan nilai f(2) dan "
        "nilai yang didekati f(x) di sekitar 2 bila f(x) = (x² − 4)/(x − 2).",
        "Pembahasan memakai dua fungsi pembanding yang seluruh angkanya dihitung langsung dari tabel, "
        "sedangkan penamaan resmi keadaan ketika nilai di titik berbeda dari nilai sekitar tidak "
        "diberikan di subbab ini. Kedua fungsi pembanding dipakai pada domain alaminya masing-masing, "
        "sedangkan cara menentukan domain alami dari penyebut dan akar tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 11 pada pemetaan dan domain alami.",
        "Subbab A di bab ini menyiapkan objek sekan sebagai sumber angkanya, sedangkan perbedaan "
        "notasi f(a) dari peubah bebas x dijelaskan di Buku 01 Bab 11",
        "Menyamakan limit dengan nilai fungsi tanpa memeriksa lebih dulu apakah f(a) benar-benar ada; "
        "menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi; memakai nilai dari satu sisi "
        "saja lalu menyebutnya nilai sekitar titik",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "gagasan limit.",
    ),
    s(
        "Dugaan limit dari tabel dua arah dan dari bacaan kurva",
        "Melatih pembacaan kecenderungan nilai fungsi dari tabel angka dua arah dan dari bentuk "
        "kurva, lalu menuliskan dugaan limit beserta alasan numerik yang mendukungnya",
        [
            "Penyusunan tabel nilai dari kiri dan kanan",
            "Pemilihan titik uji yang makin rapat",
            "Pembacaan kurva di sekitar titik",
            "Pengenalan dugaan keliru akibat tabel yang terlalu jarang",
        ],
        "Tabel dua arah adalah daftar nilai f(x) untuk x yang jaraknya mengecil ke a dari kiri dan "
        "dari kanan, sedangkan dugaan limit adalah nilai yang tampak dituju oleh kedua lajur tabel "
        "itu. Lajur kiri ditulis x → a⁻ dengan x < a, lajur kanan ditulis x → a⁺ dengan x > a, dan "
        "nilai dugaan ditulis L ≈ angka yang terbaca pada tabel.",
        "Pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk "
        "sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 "
        "memberi 0,99999983 sehingga dugaannya L = 1",
        "Contoh: Contoh pertama memakai sin x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = "
        "0,1 memberi 0,99833417 dan x = 0,0001 memberi 1,00000000, sedangkan contoh kedua memakai 1/x "
        "yang berlaku untuk x > 0 dengan x = 10 memberi 0,1 dan x = 1000 memberi 0,001. Latihan: "
        "susun tabel nilai f(x) = x/(x + 1) pada x = 0,9; 0,99; 1,01; dan 1,1 lalu sebut dugaan "
        "limitnya di x = 1.",
        "Dugaan dari tabel diperlakukan sebagai dugaan dan bukan kesimpulan akhir, sehingga setiap "
        "angka yang muncul diminta untuk ditandai agar dapat diuji ulang pada bagian lain buku ini. "
        "Seluruh sudut dihitung dalam radian dan bukan derajat, sedangkan pengujian dugaan sketsa "
        "kurva memakai nilai uji tidak dibahas di sini karena tuntas di: Buku 01 Bab 20 pada perilaku "
        "grafik.",
        "Subbab B di bab ini menyediakan pemisahan nilai di titik dan nilai sekitar, sedangkan "
        "lukisan kurva dari akar dan perilaku ujungnya dibahas di Buku 01 Bab 20",
        "Memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; "
        "membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual "
        "semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "gagasan limit.",
    ),
    s(
        "Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan",
        "Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, "
        "sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan",
        [
            "Bentuk pecahan dengan faktor sekutu",
            "Pembatalan faktor yang menuntut syarat tambahan",
            "Penulisan ulang fungsi sederhana beserta domain barunya",
        ],
        "Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut, dan titik yang membuat "
        "faktor sekutu bernilai nol adalah titik tempat fungsi asal tidak terdefinisi walaupun bentuk "
        "sederhananya terdefinisi. g(x) = (x² − x − 6)/(x − 3) dengan syarat x ≠ 3, bentuk "
        "sederhananya ditulis g*(x) = x + 2, dan tanda ≠ dipakai agar syarat domain tetap terlihat.",
        "Faktorkan pembilang menjadi (x − 3)(x + 2), lalu batalkan faktor (x − 3) dengan syarat x ≠ "
        "3, kemudian tulis g*(x) = x + 2, selanjutnya substitusikan x = 2,9 yang memberi 4,9 dan x = "
        "3,1 yang memberi 5,1 sehingga nilai sekitarnya menuju 5 = 3 + 2",
        "Contoh: Contoh pertama memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan "
        "g(2,9) = 4,9 dan g(3,1) = 5,1, sedangkan contoh kedua memakai h(x) = (x² − 4)/(x − 2) yang "
        "berlaku untuk x ≠ 2 dengan h(1,999) = 3,999 dan h(2,001) = 4,001. Latihan: tentukan dugaan "
        "limit f(x) = (√x − 2)/(x − 4) di x = 4 memakai tabel dari kiri dan kanan.",
        "Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, "
        "sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan "
        "di subbab ini. Fungsi yang dipakai berbentuk pecahan polinomial dengan koefisien konstanta, "
        "sedangkan koordinat lubang dan bedanya dari penyebut nol tanpa faktor sekutu tidak dibahas "
        "di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional.",
        "Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan "
        "sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7",
        "Membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; "
        "menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan "
        "bentuk sederhananya sebagai dua objek yang identik",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "gagasan limit.",
    ),
    s(
        "Kasus batas: dua fungsi berbeda rumus dengan limit yang sama",
        "Menguji pemahaman bahwa limit hanya merekam perilaku sekitar titik dengan membandingkan dua "
        "fungsi yang berbeda rumus dan berbeda nilai di titik tetapi berbagi limit yang sama",
        [
            "Dua fungsi pembanding di sekitar x = 2",
            "Perhitungan nilai keduanya tepat di titik itu",
            "Tabel nilai sekitar yang memperlihatkan kesamaan nilai limit dua fungsi",
        ],
        "Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik "
        "yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di "
        "titik. f(x) = x + 2 dengan domain seluruh bilangan real, g(x) = (x² − 4)/(x − 2) dengan "
        "domain x ≠ 2, dan keduanya dibandingkan di sekitar a = 2.",
        "Pertama hitung f(2) = 4, lalu perhatikan bahwa g(2) tidak ada, kemudian bandingkan nilai "
        "sekitarnya yaitu g(1,9) = 3,9 sama dengan f(1,9) = 3,9 dan g(2,1) = 4,1 sama dengan f(2,1) = "
        "4,1, selanjutnya perkirakan kedua fungsi menuju 4 = f(2)",
        "Contoh: Contoh pertama memakai f(x) = x + 2 yang berlaku untuk semua x real dengan f(2) = 4 "
        "dan f(1,99) = 3,99, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku "
        "untuk x ≠ 2 dengan g(1,99) = 3,99 lalu g(2,01) = 4,01. Latihan: tentukan tabel nilai f(x) = "
        "x² di x = 1,9; 1,99; 2,1; dan 2,01, lalu jelaskan mengapa tabel itu tidak menunjukkan "
        "perilaku dekat 2.",
        "Perbandingan dilakukan pada tingkat nilai dan tabel dan bukan pada tingkat pembuktian, "
        "sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi limit "
        "yang sama. Kedua fungsi dibandingkan hanya di sekitar x = 2, sedangkan fungsi sepotong yang "
        "nilainya diatur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: Buku 01 "
        "Bab 18 pada notasi kurung kurawal.",
        "Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat "
        "di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18",
        "Menyimpulkan dua fungsi identik hanya karena limit keduanya sama di satu titik; memasukkan "
        "g(2) ke dalam tabel padahal nilai itu tidak terdefinisi; memakai kesamaan limit sebagai "
        "bukti kesamaan nilai di titik",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "gagasan limit.",
    ),
)
