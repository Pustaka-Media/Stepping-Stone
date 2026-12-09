# -*- coding: utf-8 -*-
"""bab03_c03.py — Bab 3 Buku 03: Limit satu sisi dan syarat keterbatasan limit."""

from _umum import bab, s

BAB = bab(
    "Limit satu sisi dan syarat keterbatasan limit",
    "Pendekatan ke sebuah titik dibelah menjadi wilayah kiri dan wilayah kanan pada selang buka "
    "yang tidak memuat titik itu sendiri, lalu syarat bahwa kedua sisi harus tersedia dan "
    "bernilai sama ditetapkan sebagai penentu keberadaan limit, dan pembaca dapat menuliskan "
    "limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari "
    "keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah, dan "
    "titik ujung diperlakukan sebagai batas wilayah dan bukan sebagai kasus khusus limit. Titik "
    "ujung domain diperlakukan sebagai batas wilayah; penggolongan kecacatan kurva didefinisikan "
    "pada Bab 9 buku ini, dan fungsi bertingkat milik Buku 01 Bab 18.",
    s(
        "Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah",
        "Menegaskan bahwa pendekatan ke satu titik berlangsung di dalam selang buka yang tidak memuat "
        "titik itu sendiri, terpisah menjadi wilayah kiri dan wilayah kanan",
        [
            "Penulisan selang buka kiri dan kanan dari sebuah delta",
            "Penggabungan keduanya sebagai lingkungan titik yang berlubang",
            "Pembacaan domain fungsi pada tiap wilayah",
        ],
        "Selang buka kiri dari a adalah himpunan x dengan a − δ < x < a, selang buka kanannya adalah "
        "himpunan x dengan a < x < a + δ, dan gabungan keduanya disebut lingkungan berlubang dari a. "
        "(a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa "
        "titik a untuk lingkungan berlubangnya.",
        "Pertama tetapkan a = 2 dan δ = 0,1, lalu tulis selang kiri (1,9; 2) dan selang kanan (2; "
        "2,1), kemudian perkecil δ menjadi 0,05 sehingga selangnya menyempit menjadi (1,95; 2) dan "
        "(2; 2,05), selanjutnya uji bahwa titik a = 2 sendiri tidak pernah termuat",
        "Contoh: Contoh pertama memakai a = 2 dengan δ = 0,1 yang berlaku untuk setiap x pada (1,9; "
        "2) dan (2; 2,1), sedangkan contoh kedua memakai a = 2 dengan δ = 0,05 yang berlaku untuk x "
        "pada (1,95; 2) dan (2; 2,05) sehingga lebar totalnya menyusut dari 0,2 menjadi 0,1. Latihan: "
        "tentukan lim x→2⁻ dan lim x→2⁺ dari f(x) = x + 1 untuk x < 2 dan f(x) = 3x − 3 untuk x ≥ 2.",
        "Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, "
        "sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab "
        "ini. Selang memakai pemisah titik koma agar koma desimal tetap terbaca, sedangkan "
        "penyelesaian bentuk |ax + b| < c tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada "
        "pertidaksamaan nilai mutlak.",
        "Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda "
        "untuk menentukan wilayah positif dan negatif dikerjakan di Buku 01 Bab 3",
        "Menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota "
        "wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu "
        "sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit "
        "satu sisi.",
    ),
    s(
        "Definisi limit kiri dan limit kanan beserta notasinya",
        "Memberikan definisi limit kiri dan limit kanan sebagai pembatasan definisi epsilon-delta "
        "pada satu wilayah saja, beserta notasi superskrip yang membedakannya",
        [
            "Bentuk x → a⁻ dan x → a⁺",
            "Syarat delta yang hanya berlaku pada satu sisi",
            "Contoh fungsi yang kedua sisinya ada tetapi berbeda nilainya",
        ],
        "Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit "
        "kanan adalah nilai yang didekati ketika x menuju a dari arah x > a. lim x → a⁻ f(x) = L⁻ "
        "untuk limit kiri dan lim x → a⁺ f(x) = L⁺ untuk limit kanan, dengan fungsi lantai ditulis "
        "⌊x⌋.",
        "Untuk ⌊x⌋ di a = 1 tulis pendekatan kiri x = 0,99 yang memberi ⌊0,99⌋ = 0, lalu pendekatan "
        "kanan x = 1,01 yang memberi ⌊1,01⌋ = 1, kemudian nyatakan L⁻ = 0 dan L⁺ = 1, selanjutnya "
        "simpulkan kedua limit satu sisinya ada walaupun nilainya berbeda",
        "Contoh: Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = "
        "0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 "
        "dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100. Latihan: tentukan limit kiri dan "
        "kanan f(x) = |x − 3|/(x − 3) di x = 3.",
        "Definisi dituliskan lengkap dengan kuantornya lalu dipakai pada fungsi lantai, sedangkan "
        "pembuktian sifat aljabar limit satu sisi tidak dikerjakan di subbab ini. Fungsi yang diuji "
        "terdefinisi pada kedua sisi titik kecuali dinyatakan lain, sedangkan lukisan grafiknya tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 18 pada fungsi lantai dan fungsi atap beserta "
        "grafiknya.",
        "Bab 2 buku ini memberikan definisi dua sisinya, sedangkan cara membaca syarat wilayah pada "
        "sebuah fungsi bertingkat dijelaskan di Buku 01 Bab 18",
        "Menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya "
        "hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di "
        "sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit "
        "satu sisi.",
    ),
    s(
        "Syarat kesamaan dua sisi bagi keberadaan limit",
        "Menetapkan bahwa limit dua sisi ada tepat ketika limit kiri dan limit kanan keduanya ada dan "
        "bernilai sama, lalu memakai syarat itu untuk menolak sebuah klaim limit",
        [
            "Pernyataan syarat kesamaan dua sisi",
            "Penolakan limit ketika kedua sisi berbeda",
            "Penolakan limit ketika salah satu sisi tidak tersedia sama sekali",
        ],
        "Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada sebagai "
        "bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, dan kegagalan "
        "syarat ini merupakan alasan sah untuk menyatakan limit tidak ada tanpa perlu mencari delta "
        "lagi. L⁻ = lim x → a⁻ f(x) dan L⁺ = lim x → a⁺ f(x), dengan pernyataan akhir ditulis limit "
        "ada bila L⁻ = L⁺ serta tidak ada bila L⁻ ≠ L⁺.",
        "Pertama hitung L⁻ dan L⁺ secara terpisah, lalu bandingkan keduanya, kemudian simpulkan; "
        "untuk ⌊x⌋ di a = 1 diperoleh L⁻ = 0 dan L⁺ = 1 sehingga L⁻ ≠ L⁺, sedangkan untuk 1/x di a = "
        "0 dari kanan nilainya melampaui setiap batas yang kita tetapkan dan dari kiri nilainya "
        "berada di bawah setiap batas yang kita tetapkan sehingga kedua sisinya tidak menuju bilangan "
        "yang sama",
        "Contoh: Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan L⁻ = 0 "
        "dan L⁺ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = "
        "0,1 memberi 10 dan x = −0,1 memberi −10 sehingga kedua contoh menolak keberadaan limit dua "
        "sisi. Latihan: tentukan limit kiri dan kanan fungsi lantai ⌊x⌋ di x = 2.",
        "Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi "
        "jenis keterputusan yang muncul tidak diberikan di subbab ini. Fungsi penguji terdefinisi "
        "pada kedua sisi titik kecuali di titik itu sendiri, sedangkan penamaan jenis keterputusannya "
        "tidak dibahas di sini karena tuntas di: bab klasifikasi diskontinuitas yang didefinisikan "
        "pada Bab 9 buku ini.",
        "Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung "
        "kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20",
        "Menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi padahal kedua sisinya bisa "
        "saja sama; memeriksa satu sisi lalu langsung menyimpulkan limit dua sisi; menuliskan L⁻ = L⁺ "
        "tanpa pernah menghitung keduanya secara terpisah",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit "
        "satu sisi.",
    ),
    s(
        "Titik ujung domain yang hanya memiliki satu arah pendekatan",
        "Menangani titik yang hanya dapat didekati dari satu arah karena domain alami fungsi berhenti "
        "di sana, sehingga hanya satu limit satu sisi yang bermakna di titik itu",
        [
            "Domain alami dari akar dan logaritma",
            "Pendekatan dari arah yang tersedia",
            "Penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada",
        ],
        "Titik batas domain adalah tepi wilayah terdefinisi sebuah fungsi yang hanya dapat didekati "
        "dari satu arah, dan limit di titik batas domain adalah limit satu sisi pada arah yang "
        "tersedia itu. akar x dengan domain x ≥ 0 didekati lewat x → 0⁺, dan ln x dengan domain x > 0 "
        "juga didekati lewat x → 0⁺.",
        "Pertama tulis domainnya, lalu susun tabel dari arah yang tersedia, kemudian hitung nilainya; "
        "untuk akar x berlaku x = 0,01 memberi 0,1 dan x = 0,0001 memberi 0,01 serta x = 0,000001 "
        "memberi 0,001 sehingga limitnya 0, sedangkan untuk ln x berlaku x = 0,1 memberi −2,3026 dan "
        "x = 0,001 memberi −6,9078 sehingga nilainya berada di bawah setiap batas yang kita tetapkan",
        "Contoh: Contoh pertama memakai akar x yang berlaku untuk x ≥ 0 dengan x = 0,01 memberi 0,1 "
        "dan x = 0,000001 memberi 0,001, sedangkan contoh kedua memakai ln x yang berlaku untuk x > 0 "
        "dengan x = 0,01 memberi −4,6052 dan x = 0,001 memberi −6,9078. Latihan: tentukan syarat pada "
        "a dan b agar f(x) = ax + 1 untuk x < 1 dan f(x) = bx² + 2 untuk x ≥ 1 mempunyai limit di x = "
        "1.",
        "Dua fungsi titik batas domain dikerjakan dengan tabel numerik, sedangkan cara sistematis "
        "menentukan domain alami dari sebuah rumus tidak diulang di subbab ini. Fungsi yang dipakai "
        "adalah akar kuadrat dan logaritma natural dengan koefisien satuan, sedangkan penentuan "
        "domain alami dari penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada "
        "domain alami dari penyebut, akar, dan logaritma.",
        "Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range "
        "dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17",
        "Menuntut limit kiri dari akar x di x = 0 padahal domainnya tidak memuat bilangan negatif; "
        "menulis limit ln x di x = 0 sebagai bilangan berhingga padahal nilainya berada di bawah "
        "setiap batas yang kita tetapkan; menyamakan titik batas domain dengan titik tempat fungsi "
        "tidak terdefinisi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit "
        "satu sisi.",
    ),
    s(
        "Kasus batas: dua aturan yang bertemu di titik percabangan",
        "Menerapkan syarat dua sisi pada fungsi yang aturannya berganti tepat di titik percabangan, "
        "sehingga pembaca terbiasa memisahkan wilayah sebelum memutuskan limitnya",
        [
            "Satu fungsi sepotong dua aturan",
            "Perhitungan limit kiri dan kanan dari aturan yang benar",
            "Perbandingan keduanya dengan nilai fungsi di titik percabangan",
        ],
        "Titik percabangan adalah titik tempat aturan sebuah fungsi berganti, dan nilai fungsi di "
        "titik itu ditentukan oleh aturan yang secara eksplisit memuat titik tersebut. f(x) = x + 1 "
        "untuk x < 2, f(2) = 4, dan f(x) = 2x untuk x > 2, dengan titik percabangannya a = 2.",
        "Pertama ambil aturan kiri f(x) = x + 1 sehingga L⁻ = 2 + 1 = 3, lalu ambil aturan kanan f(x) "
        "= 2x sehingga L⁺ = 2 · 2 = 4, kemudian bandingkan dengan f(2) = 4, selanjutnya simpulkan L⁻ "
        "≠ L⁺ sehingga limit dua sisi di a = 2 tidak ada walaupun f(2) terdefinisi",
        "Contoh: Contoh pertama memakai sisi kiri f(x) = x + 1 yang berlaku untuk x < 2 dengan f(1,9) "
        "= 2,9 dan f(1,99) = 2,99, sedangkan contoh kedua memakai sisi kanan f(x) = 2x yang berlaku "
        "untuk x > 2 dengan f(2,01) = 4,02 dan f(2,1) = 4,2. Latihan: tentukan lim x→0 f(x) bila f(x) "
        "= x untuk x < 0 dan f(x) = x + 1 untuk x ≥ 0, lalu jelaskan sebab limitnya tidak ada.",
        "Seluruh nilai dihitung eksplisit dari kedua aturannya, sedangkan penggolongan keterputusan "
        "yang muncul dari selisih kedua sisi tidak dikerjakan di subbab ini. Kedua aturannya berupa "
        "fungsi linear dengan koefisien konstanta, sedangkan cara membaca notasi kurung kurawal tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal.",
        "Subbab C di bab ini menyediakan syarat keputusannya, sedangkan syarat keabsahan pemisahan "
        "cabang sebuah kurva dijelaskan di Buku 01 Bab 12",
        "Memakai aturan x > 2 untuk menghitung limit kiri sehingga hasilnya keliru; menganggap f(2) = "
        "4 otomatis menjadi nilai limit hanya karena fungsinya terdefinisi di sana; melupakan bahwa "
        "aturan di titik percabangan berdiri sendiri dan bukan kelanjutan salah satu sisi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit "
        "satu sisi.",
    ),
    s(
        "Menyusun ulang bentuk sebelum menghitung nilai",
        "Pembaca mampu menyusun ulang sebuah bentuk aljabar sebelum menghitung nilainya, lalu "
        "menyatakan alasan penyusunan ulang itu.",
        [
            "Pemilihan bentuk yang lebih ringkas sebelum substitusi",
            "Penyusunan ulang yang menghindari bentuk tak tentu",
            "Contoh (x² − 1)/(x − 1) di sekitar x = 1",
        ],
        "Menyusun ulang bentuk berarti mengubah penulisannya tanpa mengubah nilainya pada daerah "
        "asalnya. Bentuk yang lebih ringkas memudahkan hitungan, tetapi syarat daerah asalnya tetap "
        "melekat.",
        "Pertama periksa bentuk aslinya, lalu pilih penyusunan ulang yang menghilangkan bentuk tak "
        "tentu, kemudian hitung pada bentuk barunya dan periksa hasilnya pada bentuk asli, misalnya "
        "(x² − 1)/(x − 1) = x + 1 untuk x ≠ 1.",
        "Contoh: (x² − 1)/(x − 1) bernilai 2,1 pada x = 1,1 baik sebelum maupun sesudah disusun "
        "ulang, sedangkan pada x = 1 bentuk aslinya tidak terdefinisi. Latihan: tentukan limit (x² − "
        "9)/(x − 3) dengan menyusun ulang bentuknya lebih dahulu.",
        "Penyusunan ulang dibatasi pada bentuk aljabar yang pembilang dan penyebutnya polinomial; "
        "bentuk trigonometri dan logaritma diserahkan pada Bab 15 sampai Bab 17.",
        "Subbab ini memakai Bab 7 dan Bab 8 Subbab A serta menutup rangkaian geometri.",
        "Menyusun ulang bentuk lalu menyimpulkan nilainya berlaku juga di titik yang dikecualikan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "penyusunan ulang bentuk.",
    ),
)
