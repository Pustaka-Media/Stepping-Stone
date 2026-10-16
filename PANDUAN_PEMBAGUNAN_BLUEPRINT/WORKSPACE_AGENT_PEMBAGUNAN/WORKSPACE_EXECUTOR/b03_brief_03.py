# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 3 - Limit satu sisi dan syarat keterbatasan limit.

Angka diambil dari angka_acuan_b03.md tabel 1, 7, dan 12.
Dipulihkan dari konteks percakapan setelah sandbox di-re-clone 2026-10-15.
"""

BRIEF = {
3: {
"A": {
 "Tujuan": "Menegaskan bahwa pendekatan ke satu titik berlangsung di dalam selang buka yang tidak memuat titik itu sendiri, terpisah menjadi wilayah kiri dan wilayah kanan",
 "Cakupan": "Penulisan selang buka kiri dan kanan dari sebuah delta, penggabungan keduanya sebagai lingkungan titik yang berlubang, dan pembacaan domain fungsi pada tiap wilayah",
 "Kedalaman": "Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab ini",
 "Istilah dan definisi": "Selang buka kiri dari a adalah himpunan x dengan a − δ < x < a, selang buka kanannya adalah himpunan x dengan a < x < a + δ, dan gabungan keduanya disebut lingkungan berlubang dari a",
 "Notasi": "(a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa titik a untuk lingkungan berlubangnya",
 "Persamaan atau metode": "pertama tetapkan a = 2 dan δ = 0,1, lalu tulis selang kiri (1,9; 2) dan selang kanan (2; 2,1), kemudian perkecil δ menjadi 0,05 sehingga selangnya menyempit menjadi (1,95; 2) dan (2; 2,05), selanjutnya uji bahwa titik a = 2 sendiri tidak pernah termuat",
 "Asumsi dan batas": "Selang memakai pemisah titik koma agar koma desimal tetap terbaca, sedangkan penyelesaian bentuk |ax + b| < c tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak",
 "Contoh penerapan": "Contoh pertama memakai a = 2 dengan δ = 0,1 yang berlaku untuk setiap x pada (1,9; 2) dan (2; 2,1), sedangkan contoh kedua memakai a = 2 dengan δ = 0,05 yang berlaku untuk x pada (1,95; 2) dan (2; 2,05) sehingga lebar totalnya menyusut dari 0,2 menjadi 0,1",
 "Kesalahan umum": "menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan",
 "Keterkaitan": "Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda untuk menentukan wilayah positif dan negatif dikerjakan di Buku 01 Bab 3",
},
"B": {
 "Tujuan": "Memberikan definisi limit kiri dan limit kanan sebagai pembatasan definisi epsilon-delta pada satu wilayah saja, beserta notasi superskrip yang membedakannya",
 "Cakupan": "Bentuk x → a⁻ dan x → a⁺, syarat delta yang hanya berlaku pada satu sisi, serta contoh fungsi yang kedua sisinya ada tetapi berbeda nilainya",
 "Kedalaman": "Definisi dituliskan lengkap dengan kuantornya lalu dipakai pada fungsi lantai, sedangkan pembuktian sifat aljabar limit satu sisi tidak dikerjakan di subbab ini",
 "Istilah dan definisi": "Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a",
 "Notasi": "lim x → a⁻ f(x) = L⁻ untuk limit kiri dan lim x → a⁺ f(x) = L⁺ untuk limit kanan, dengan fungsi lantai ditulis ⌊x⌋",
 "Persamaan atau metode": "untuk ⌊x⌋ di a = 1 tulis pendekatan kiri x = 0,99 yang memberi ⌊0,99⌋ = 0, lalu pendekatan kanan x = 1,01 yang memberi ⌊1,01⌋ = 1, kemudian nyatakan L⁻ = 0 dan L⁺ = 1, selanjutnya simpulkan kedua limit satu sisinya ada walaupun nilainya berbeda",
 "Asumsi dan batas": "Fungsi yang diuji terdefinisi pada kedua sisi titik kecuali dinyatakan lain, sedangkan lukisan grafiknya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada fungsi lantai dan fungsi atap beserta grafiknya",
 "Contoh penerapan": "Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = 0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100",
 "Kesalahan umum": "menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu",
 "Keterkaitan": "Bab 2 buku ini memberikan definisi dua sisinya, sedangkan cara membaca syarat wilayah pada sebuah fungsi bertingkat dijelaskan di Buku 01 Bab 18",
},
"C": {
 "Tujuan": "Menetapkan bahwa limit dua sisi ada tepat ketika limit kiri dan limit kanan keduanya ada dan bernilai sama, lalu memakai syarat itu untuk menolak sebuah klaim limit",
 "Cakupan": "Pernyataan syarat kesamaan dua sisi, penolakan limit ketika kedua sisi berbeda, dan penolakan limit ketika salah satu sisi tidak tersedia sama sekali",
 "Kedalaman": "Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi jenis keterputusan yang muncul tidak diberikan di subbab ini",
 "Istilah dan definisi": "Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada sebagai bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, dan kegagalan syarat ini merupakan alasan sah untuk menyatakan limit tidak ada tanpa perlu mencari delta lagi",
 "Notasi": "L⁻ = lim x → a⁻ f(x) dan L⁺ = lim x → a⁺ f(x), dengan pernyataan akhir ditulis limit ada bila L⁻ = L⁺ serta tidak ada bila L⁻ ≠ L⁺",
 "Persamaan atau metode": "pertama hitung L⁻ dan L⁺ secara terpisah, lalu bandingkan keduanya, kemudian simpulkan; untuk ⌊x⌋ di a = 1 diperoleh L⁻ = 0 dan L⁺ = 1 sehingga L⁻ ≠ L⁺, sedangkan untuk 1/x di a = 0 dari kanan nilainya melampaui setiap batas yang kita tetapkan dan dari kiri nilainya berada di bawah setiap batas yang kita tetapkan sehingga kedua sisinya tidak menuju bilangan yang sama",
 "Asumsi dan batas": "Fungsi penguji terdefinisi pada kedua sisi titik kecuali di titik itu sendiri, sedangkan penamaan jenis keterputusannya tidak dibahas di sini karena tuntas di: bab klasifikasi diskontinuitas yang didefinisikan pada Bab 9 buku ini",
 "Contoh penerapan": "Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan L⁻ = 0 dan L⁺ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi 10 dan x = −0,1 memberi −10 sehingga kedua contoh menolak keberadaan limit dua sisi",
 "Kesalahan umum": "menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi padahal kedua sisinya bisa saja sama; memeriksa satu sisi lalu langsung menyimpulkan limit dua sisi; menuliskan L⁻ = L⁺ tanpa pernah menghitung keduanya secara terpisah",
 "Keterkaitan": "Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20",
},
"D": {
 "Tujuan": "Menangani titik yang hanya dapat didekati dari satu arah karena domain alami fungsi berhenti di sana, sehingga hanya satu limit satu sisi yang bermakna di titik itu",
 "Cakupan": "Domain alami dari akar dan logaritma, pendekatan dari arah yang tersedia, dan penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada",
 "Kedalaman": "Dua fungsi titik batas domain dikerjakan dengan tabel numerik, sedangkan cara sistematis menentukan domain alami dari sebuah rumus tidak diulang di subbab ini",
 "Istilah dan definisi": "Titik batas domain adalah tepi wilayah terdefinisi sebuah fungsi yang hanya dapat didekati dari satu arah, dan limit di titik batas domain adalah limit satu sisi pada arah yang tersedia itu",
 "Notasi": "akar x dengan domain x ≥ 0 didekati lewat x → 0⁺, dan ln x dengan domain x > 0 juga didekati lewat x → 0⁺",
 "Persamaan atau metode": "pertama tulis domainnya, lalu susun tabel dari arah yang tersedia, kemudian hitung nilainya; untuk akar x berlaku x = 0,01 memberi 0,1 dan x = 0,0001 memberi 0,01 serta x = 0,000001 memberi 0,001 sehingga limitnya 0, sedangkan untuk ln x berlaku x = 0,1 memberi −2,3026 dan x = 0,001 memberi −6,9078 sehingga nilainya berada di bawah setiap batas yang kita tetapkan",
 "Asumsi dan batas": "Fungsi yang dipakai adalah akar kuadrat dan logaritma natural dengan koefisien satuan, sedangkan penentuan domain alami dari penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada domain alami dari penyebut, akar, dan logaritma",
 "Contoh penerapan": "Contoh pertama memakai akar x yang berlaku untuk x ≥ 0 dengan x = 0,01 memberi 0,1 dan x = 0,000001 memberi 0,001, sedangkan contoh kedua memakai ln x yang berlaku untuk x > 0 dengan x = 0,01 memberi −4,6052 dan x = 0,001 memberi −6,9078",
 "Kesalahan umum": "menuntut limit kiri dari akar x di x = 0 padahal domainnya tidak memuat bilangan negatif; menulis limit ln x di x = 0 sebagai bilangan berhingga padahal nilainya berada di bawah setiap batas yang kita tetapkan; menyamakan titik batas domain dengan titik tempat fungsi tidak terdefinisi",
 "Keterkaitan": "Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17",
},
"E": {
 "Tujuan": "Menerapkan syarat dua sisi pada fungsi yang aturannya berganti tepat di titik percabangan, sehingga pembaca terbiasa memisahkan wilayah sebelum memutuskan limitnya",
 "Cakupan": "Satu fungsi sepotong dua aturan, perhitungan limit kiri dan kanan dari aturan yang benar, serta perbandingan keduanya dengan nilai fungsi di titik percabangan",
 "Kedalaman": "Seluruh nilai dihitung eksplisit dari kedua aturannya, sedangkan penggolongan keterputusan yang muncul dari selisih kedua sisi tidak dikerjakan di subbab ini",
 "Istilah dan definisi": "Titik percabangan adalah titik tempat aturan sebuah fungsi berganti, dan nilai fungsi di titik itu ditentukan oleh aturan yang secara eksplisit memuat titik tersebut",
 "Notasi": "f(x) = x + 1 untuk x < 2, f(2) = 4, dan f(x) = 2x untuk x > 2, dengan titik percabangannya a = 2",
 "Persamaan atau metode": "pertama ambil aturan kiri f(x) = x + 1 sehingga L⁻ = 2 + 1 = 3, lalu ambil aturan kanan f(x) = 2x sehingga L⁺ = 2 · 2 = 4, kemudian bandingkan dengan f(2) = 4, selanjutnya simpulkan L⁻ ≠ L⁺ sehingga limit dua sisi di a = 2 tidak ada walaupun f(2) terdefinisi",
 "Asumsi dan batas": "Kedua aturannya berupa fungsi linear dengan koefisien konstanta, sedangkan cara membaca notasi kurung kurawal tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal",
 "Contoh penerapan": "Contoh pertama memakai sisi kiri f(x) = x + 1 yang berlaku untuk x < 2 dengan f(1,9) = 2,9 dan f(1,99) = 2,99, sedangkan contoh kedua memakai sisi kanan f(x) = 2x yang berlaku untuk x > 2 dengan f(2,01) = 4,02 dan f(2,1) = 4,2",
 "Kesalahan umum": "memakai aturan x > 2 untuk menghitung limit kiri sehingga hasilnya keliru; menganggap f(2) = 4 otomatis menjadi nilai limit hanya karena fungsinya terdefinisi di sana; melupakan bahwa aturan di titik percabangan berdiri sendiri dan bukan kelanjutan salah satu sisi",
 "Keterkaitan": "Subbab C di bab ini menyediakan syarat keputusannya, sedangkan syarat keabsahan pemisahan cabang sebuah kurva dijelaskan di Buku 01 Bab 12",
},
},
}
