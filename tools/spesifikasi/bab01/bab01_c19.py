# -*- coding: utf-8 -*-
"""bab01_c19.py — Bab 19 Buku 01: Fungsi invers: sifat satu-ke-satu (injektivitas), restriksi domain, dan grafik cermin."""

from _umum import bab, s

BAB = bab(
    "Fungsi invers: sifat satu-ke-satu (injektivitas), restriksi domain, dan grafik cermin",
    "Syarat sifat satu-ke-satu (injektivitas) sebuah fungsi ditetapkan lebih dulu, lalu invers "
    "diperoleh dengan algoritma menukar peubah dan restriksi domain dipakai agar fungsi kuadratik "
    "maupun fungsi akar memiliki invers, sehingga pembaca dapat menguji injektivitas secara "
    "aljabar, menentukan invers beserta domain dan range barunya, serta menjelaskan hubungan "
    "grafik sebuah fungsi dengan grafik inversnya, sedangkan rumus turunan fungsi invers tidak "
    "diturunkan dan cabang utama invers trigonometri hanya disiapkan tanpa penurunan "
    "sifat-sifatnya. Tanpa rumus turunan fungsi invers yang milik Buku 07 Bab 9 dan tanpa grafik "
    "invers sebagai bahasan utama; cabang utama invers trigonometri hanya disiapkan.",
    s(
        "Fungsi satu-ke-satu sebagai syarat keterbalikan",
        "Pembaca dapat menguji apakah sebuah fungsi satu-ke-satu secara aljabar serta menjelaskan "
        "mengapa sifat itu menjadi syarat bagi keberadaan invers yang berupa fungsi.",
        [
            "Definisi satu-ke-satu lewat implikasi f(a) = f(b) mengakibatkan a = b",
            "Pengujian pada fungsi linear dan kuadrat",
            "Fungsi yang gagal karena bersifat genap",
            "Hubungan sifat satu-ke-satu dengan keterbalikan",
        ],
        "Fungsi satu-ke-satu adalah fungsi yang tidak pernah memberikan nilai keluaran sama untuk dua "
        "masukan berbeda. Sifat ini menjamin inversnya juga berupa fungsi, bukan relasi. Implikasi "
        "f(a) = f(b) ⇒ a = b sebagai uji aljabar; lambang f⁻¹ untuk invers; syarat verifikasi "
        "f⁻¹(f(x)) = x pada domain f.",
        "Andaikan f(a) = f(b), sederhanakan persamaan itu, lalu periksa apakah kesimpulannya pasti a "
        "= b; bila masih terbuka kemungkinan a ≠ b, fungsi tidak satu-ke-satu.",
        "Contoh: Uji f(x) = 2x + 3: dari 2a + 3 = 2b + 3 diperoleh 2a = 2b sehingga a = b dan fungsi "
        "ini satu-ke-satu, sedangkan f(x) = x² gagal karena f(2) = f(−2) = 4. Latihan: uji apakah "
        "f(x) = 3x − 7 satu-ke-satu.",
        "Pengujian aljabar pada empat fungsi dengan kesimpulan keberadaan inversnya, tanpa menjadikan "
        "uji garis mendatar sebagai kriteria utama. Pengujian berlaku pada seluruh domain; fungsi "
        "yang tidak konek pada domain penuh masih dapat memiliki invers setelah domainnya dibatasi "
        "pada subbab C.",
        "Bab 11 buku ini menetapkan pengertian pemetaan yang menjadi dasar uji tersebut, dan "
        "pencerminan grafik sebagai operasi pelukisan dibaca di Bab 14 buku ini, sedangkan kriteria "
        "injektivitas menjadi milik Aljabar Buku 06.",
        "Menguji sifat satu-ke-satu hanya pada dua nilai yang kebetulan berbeda; menganggap setiap "
        "fungsi yang grafiknya naik pasti satu-ke-satu tanpa memeriksa seluruh domainnya; menyamakan "
        "satu-ke-satu dengan sifat genap.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "sekawan pangkat tiga.",
    ),
    s(
        "Algoritma menukar x dan y beserta domain dan range invers",
        "Pembaca dapat memperoleh rumus invers dengan menukar peubah lalu menyelesaikan persamaan, "
        "serta menetapkan domain dan range invers dari fungsi asalnya.",
        [
            "Langkah menulis y = f(x)",
            "Penukaran menjadi x = f(y)",
            "Penyelesaian terhadap y",
            "Penulisan hasil sebagai f⁻¹(x)",
            "Penentuan domain invers dari range asal dan range invers dari domain asal",
        ],
        "Invers fungsi adalah aturan yang mengembalikan setiap keluaran f ke masukannya semula. "
        "Domain invers sama dengan range fungsi asal dan range invers sama dengan domain fungsi asal. "
        "f⁻¹(x) sebagai lambang invers; verifikasi f⁻¹(f(x)) = x dan f(f⁻¹(x)) = x; domain serta "
        "range dinyatakan dalam notasi interval.",
        "Tulis y = f(x), tukar kedudukan x dan y, selesaikan persamaan terhadap y, lalu ganti y "
        "dengan f⁻¹(x) dan nyatakan domainnya dari range fungsi asal.",
        "Contoh: Untuk f(x) = (3x − 1)/2, penukaran memberi x = (3y − 1)/2 sehingga y = (2x + 1)/3 "
        "dan f⁻¹(x) = (2x + 1)/3; periksa f(5) = 7 lalu f⁻¹(7) = 5. Latihan: tentukan invers f(x) = "
        "(2x + 5)/3.",
        "Algoritma empat langkah pada tiga fungsi berbeda, masing-masing ditutup verifikasi komposisi "
        "dua arah. Algoritma hanya menghasilkan fungsi bila f satu-ke-satu; bila tidak, hasil "
        "penukaran berupa relasi yang memerlukan restriksi domain lebih dulu.",
        "Bab 13 buku ini menyediakan keterampilan komposisi yang dipakai pada verifikasi invers, dan "
        "turunan fungsi invers lewat aturan rantai dibahas di Buku 07 Bab 9.",
        "Menyelesaikan y = f(x) terhadap y tanpa menukar peubah sehingga memperoleh fungsi asal "
        "kembali; menulis domain invers sama dengan domain asal; lupa memverifikasi komposisi dua "
        "arah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "sekawan pangkat tiga.",
    ),
    s(
        "Restriksi domain pada fungsi kuadratik dan fungsi akar",
        "Pembaca dapat membatasi domain fungsi yang tidak konek sehingga inversnya ada, lalu memilih "
        "restriksi yang paling lazim beserta alasan pemilihannya.",
        [
            "Restriksi f(x) = x² pada [0, ∞) sehingga inversnya √x",
            "Restriksi pada (−∞, 0] yang memberi invers −√x",
            "Pemilihan cabang baku",
            "Akibat restriksi terhadap range invers",
        ],
        "Restriksi domain adalah pembatasan fungsi pada himpunan bagian domainnya agar sifat "
        "satu-ke-satu terpenuhi. Cabang baku adalah pilihan restriksi yang lazim dipakai agar "
        "hasilnya konsisten antarsoal. f: [0, ∞) → [0, ∞) dengan f(x) = x² sehingga f⁻¹(x) = √x; "
        "cabang lain f: (−∞, 0] → [0, ∞) memberi f⁻¹(x) = −√x.",
        "Pilih interval tempat fungsi bernilai tunggal arahnya, nyatakan fungsi beserta domain "
        "barunya, lalu terapkan algoritma invers dan sesuaikan range hasilnya dengan domain "
        "restriksi.",
        "Contoh: Fungsi f(x) = x² dengan domain [0, ∞) memiliki invers f⁻¹(x) = √x, sedangkan dengan "
        "domain (−∞, 0] inversnya −√x sehingga f⁻¹(9) = −3 pada cabang kedua. Latihan: tentukan "
        "invers f(x) = x² pada domain [0, ∞).",
        "Dua pilihan restriksi pada fungsi kuadrat dibandingkan hasil inversnya, disertai penjelasan "
        "mengapa cabang nonnegatif menjadi pilihan baku. Restriksi harus dinyatakan secara eksplisit "
        "setiap kali invers dipakai; tanpa pernyataan itu lambang √x hanya berarti cabang nonnegatif.",
        "Bab 12 buku ini memperkenalkan pemisahan cabang sebagai syarat keabsahan fungsi, dan cabang "
        "utama invers trigonometri dipilih dengan logika yang sama di Buku 07 Bab 8.",
        "Menulis invers x² sebagai ±√x; memakai √x tanpa menyatakan cabang yang dipilih; mengira "
        "restriksi domain sekaligus mengubah range fungsi asal.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "sekawan pangkat tiga.",
    ),
    s(
        "Persiapan cabang utama invers trigonometri",
        "Pembaca memahami mengapa invers trigonometri memerlukan pemilihan interval serta dapat "
        "menyebutkan cabang utama arcsin, arccos, dan arctan beserta domainnya.",
        [
            "Alasan periodisitas membuat fungsi trigonometri tidak konek",
            "Cabang utama arcsin pada [−π/2, π/2]",
            "Cabang arccos pada [0, π]",
            "Cabang arctan pada (−π/2, π/2)",
            "Domain tiap invers",
        ],
        "Cabang utama invers trigonometri adalah restriksi domain fungsi trigonometri yang lazim "
        "dipakai agar inversnya bernilai tunggal, dan nilainya disebut arcsin, arccos, atau arctan. "
        "arcsin memetakan [−1, 1] ke [−π/2, π/2]; arccos memetakan [−1, 1] ke [0, π]; arctan "
        "memetakan ℝ ke (−π/2, π/2); penulisan sin⁻¹ x sebagai sinonim arcsin x.",
        "Tetapkan interval cabang utama lebih dulu, lalu selesaikan persamaan trigonometrinya dan "
        "ambil solusi yang terletak di dalam interval itu sebagai nilai inversnya.",
        "Contoh: Karena sin(π/6) = 1/2 dan π/6 terletak di [−π/2, π/2], maka arcsin(1/2) = π/6; "
        "walaupun sin(5π/6) juga 1/2, nilai 5π/6 bukan arcsin(1/2). Latihan: tentukan arcsin(1/2) "
        "beserta alasan pemilihan cabang utamanya.",
        "Pernyataan interval cabang utama disertai alasan pemilihannya, lalu evaluasi tiga nilai "
        "eksak; penurunan sifat invers tidak dikerjakan di sini. Nilai invers selalu berada di dalam "
        "interval cabang utama; solusi lain dari persamaan trigonometri yang sama bukan nilai arcsin "
        "dan harus dinyatakan secara terpisah.",
        "Bab 15 buku ini menetapkan radian sebagai satuan interval cabang utama, Bab 17 membahas "
        "invers fungsi eksponensial sebagai pembanding, dan pemakaian invers trigonometri pada "
        "persamaan dibahas di Buku 07 Bab 8.",
        "Menyebut arcsin(1/2) = 5π/6 karena sinusnya sama; mengira arccos(−1) = −π padahal nilainya "
        "π; menyamakan sin⁻¹ x dengan 1/sin x pada notasi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "sekawan pangkat tiga.",
    ),
    s(
        "Kasus batas: menukar f⁻¹(x) dengan 1/f(x)",
        "Pembaca dapat membedakan invers fungsi dari resiprokalnya, menunjukkan akibat galat pada "
        "nilai dan domain, serta membiasakan notasi yang tegas.",
        [
            "Makna f⁻¹(x) sebagai invers dan 1/f(x) sebagai resiprokal",
            "Contoh pada f(x) = 2x",
            "Kasus kebetulan berimpit pada f(x) = 1/x",
            "Penulisan notasi yang menghindari ambiguitas",
        ],
        "Invers fungsi f⁻¹ membatalkan efek f melalui komposisi. Resiprokal 1/f adalah hasil bagi "
        "satu oleh nilai fungsi dan membatalkan efek f melalui perkalian. f⁻¹(x) untuk invers "
        "sedangkan 1/f(x) untuk resiprokal; pada trigonometri arcsin x dipakai untuk invers dan csc x "
        "untuk resiprokal agar tidak rancu.",
        "Periksa jenis pembatalan yang diminta: bila yang dimaksud f⁻¹(f(x)) = x gunakan invers, dan "
        "bila yang dimaksud f(x) · g(x) = 1 gunakan resiprokal.",
        "Contoh: Untuk f(x) = 2x diperoleh invers f⁻¹(x) = x/2 sedangkan resiprokalnya 1/(2x); pada x "
        "= 4 nilainya 2 berbanding 1/8 sehingga keduanya jelas berbeda. Latihan: bandingkan f⁻¹(4) "
        "dengan 1/f(4) untuk f(x) = 2x.",
        "Dua contoh numerik yang memperlihatkan perbedaan hasil, ditambah satu kasus khusus ketika "
        "keduanya kebetulan berimpit. Keduanya berimpit hanya untuk fungsi yang memenuhi f(f(x)) = "
        "1/x seperti f(x) = 1/x; di luar kasus itu notasi pangkat −1 wajib diberi keterangan.",
        "Bab 15 buku ini memakai csc x sebagai resiprokal sinus sehingga ambiguitas notasi menjadi "
        "nyata, Bab 17 menunjukkan invers eksponensial yang tidak memakai notasi pangkat, dan turunan "
        "invers dibahas di Buku 07 Bab 9.",
        "Menghitung sin⁻¹ x sebagai 1/sin x; menulis invers x² sebagai x⁻²; menganggap setiap fungsi "
        "otomatis memiliki resiprokal sekaligus invers tanpa syarat domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "sekawan pangkat tiga.",
    ),
)
