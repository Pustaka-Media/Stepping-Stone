# -*- coding: utf-8 -*-
"""bab06_c06.py — Bab 6 Buku 06: Asimtot Datar dan Analisis Limit di Titik."""

from _umum import bab, s

BAB = bab(
    "Asimtot Datar dan Analisis Limit di Titik",
    "Bab ini menetapkan garis yang didekati kurva ketika x menjauh tanpa batas, yaitu asimtot "
    "datar, dan membaca perilaku kurva pada jarak yang cukup jauh. Alatnya limit di tak hingga, "
    "bukan turunan; turunan dipakai hanya untuk menentukan dari sisi mana kurva mendekati garis itu.",
    s(
        "Limit fungsi di tak hingga dan arti asimtot datar",
        "Pembaca mampu menghitung limit fungsi di tak hingga dan menyimpulkan letak asimtot datarnya "
        "dari hasil limit itu.",
        [
            "Pengertian limit di tak hingga sebagai nilai yang didekati, bukan nilai yang dicapai",
            "Aturan pembagian dengan pangkat tertinggi penyebut untuk fungsi rasional",
            "Penerjemahan hasil limit menjadi persamaan garis y = L",
        ],
        "Asimtot datar adalah garis y = L yang didekati kurva ketika x menuju ∞ atau −∞, yaitu bila "
        "limit f(x) sama dengan L. Nilai L tidak pernah harus dicapai fungsi.",
        "Pertama bandingkan derajat pembilang dan penyebut, lalu bagi seluruh suku dengan pangkat "
        "tertinggi penyebut, kemudian hitung limitnya dan tuliskan y = L, misalnya "
        "f(x) = (3x² + 1)/(x² − 4) memberi limit 3 sehingga asimtotnya y = 3.",
        "Contoh: f(x) = (2x + 1)/(x − 3) mempunyai asimtot datar y = 2 karena limitnya di kedua ujung "
        "bernilai 2. Latihan: tentukan asimtot datar f(x) = (5x² − 2)/(2x² + x).",
        "Pembahasan berbatas pada fungsi rasional dan fungsi yang limitnya dapat dihitung langsung; "
        "aturan L'Hopital untuk bentuk tak tentu tidak dipakai di sini dan pembacaannya sebagai "
        "hampiran menjadi bahan Buku 08.",
        "Limit di tak hingga sudah dibangun pada Buku 03 Bab 12, dan subbab ini menerjemahkannya "
        "menjadi garis bantu pada sketsa Bab 5.",
        "Menyebut asimtot sebagai garis yang tidak boleh dipotong kurva, padahal kurva dapat "
        "memotongnya di dekat titik asal dan hanya mendekatinya di kejauhan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 "
        "asimtot datar.",
    ),
    s(
        "Tiga kemungkinan derajat pada fungsi rasional",
        "Pembaca mampu menetapkan ada tidaknya asimtot datar fungsi rasional dari perbandingan "
        "derajat pembilang dan penyebut, lalu menyimpulkan bentuk ujung kurvanya.",
        [
            "Derajat pembilang lebih kecil daripada penyebut sehingga asimtotnya y = 0",
            "Derajat sama sehingga asimtotnya hasil bagi koefisien terdepan",
            "Derajat pembilang lebih besar sehingga tidak ada asimtot datar",
        ],
        "Derajat polinomial adalah pangkat tertinggi peubahnya. Pada fungsi rasional, ketiga "
        "kemungkinan perbandingan derajat menentukan ada tidaknya asimtot datar dan nilainya.",
        "Pertama tentukan derajat pembilang dan penyebut, lalu terapkan aturan sesuai kemungkinannya, "
        "kemudian tuliskan hasilnya, misalnya f(x) = 1/x² memberi y = 0, f(x) = (3x²+1)/(x²−4) "
        "memberi y = 3, dan f(x) = x²/(x−1) tidak mempunyai asimtot datar.",
        "Contoh: f(x) = (x + 1)/(x² + 3) mempunyai asimtot datar y = 0, sedangkan f(x) = x³/(x² + 1) "
        "tidak mempunyai asimtot datar dan ujungnya menyerupai garis miring. Latihan: tentukan "
        "asimtot datar f(x) = (2x³ + 1)/(4x³ − x).",
        "Ketiga kemungkinan ini hanya untuk fungsi rasional; fungsi transenden seperti eksponensial "
        "dan logaritma memerlukan pemeriksaan limit tersendiri yang dibahas pada Bab 11 serta Bab 13.",
        "Subbab ini memperluas Subbab A dan menyiapkan kasus derajat lebih besar yang menjadi asimtot "
        "miring pada Bab 7.",
        "Menganggap setiap fungsi rasional pasti mempunyai asimtot datar, sehingga fungsi seperti "
        "x²/(x − 1) digambar dengan ujung mendatar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 perbandingan derajat pada "
        "fungsi rasional.",
    ),
    s(
        "Dari sisi mana kurva mendekati asimtot datar",
        "Pembaca mampu menentukan apakah kurva mendekati asimtot datarnya dari atas atau dari bawah, "
        "dengan memeriksa tanda selisih f(x) − L.",
        [
            "Pemeriksaan tanda selisih f(x) − L untuk x yang sangat besar dan sangat kecil",
            "Penentuan sisi pendekatan tanpa menggambar kurva",
            "Contoh f(x) = (2x + 1)/(x − 3) yang mendekati y = 2 dari atas di kanan dan dari bawah di kiri",
        ],
        "Sisi pendekatan adalah arah datangnya kurva menuju garis asimtot, yaitu dari atas bila "
        "f(x) > L atau dari bawah bila f(x) < L pada jarak yang cukup jauh. Tandanya dibaca dari "
        "selisih f(x) − L.",
        "Pertama hitung L dari limit, lalu susun selisih f(x) − L sebagai satu pecahan, kemudian "
        "periksa tandanya untuk x besar positif dan x besar negatif, misalnya pada "
        "f(x) = (2x + 1)/(x − 3) selisihnya 7/(x − 3) sehingga positif di kanan dan negatif di kiri.",
        "Contoh: f(x) = (2x + 1)/(x − 3) mendekati y = 2 dari atas ketika x → ∞ dan dari bawah ketika "
        "x → −∞, karena selisihnya 7/(x − 3). Latihan: tentukan sisi pendekatan f(x) = (3x² + 1)/(x² "
        "− 4) terhadap y = 3.",
        "Penentuan sisi ini hanya melengkapi gambar; pemeriksaan keberadaan asimtot miring dan tegak "
        "dibahas pada Bab 7 serta Bab 8.",
        "Subbab ini memakai pembacaan tanda yang sama seperti Bab 2 Subbab C dan melengkapi Bab 5.",
        "Menganggap kurva selalu mendekati asimtot dari bawah, sehingga gambar ujung kanan dan kiri "
        "menjadi simetris padahal tidak.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 perilaku ujung fungsi "
        "rasional pada sketsa.",
    ),
    s(
        "Asimtot datar fungsi transenden",
        "Pembaca mampu menentukan asimtot datar fungsi eksponensial dan fungsi berpangkat negatif "
        "dengan memeriksa limitnya, lalu membedakannya dari fungsi yang tidak mempunyai asimtot.",
        [
            "Asimtot y = 0 pada fungsi e^{−x} ketika x menuju tak hingga",
            "Perilaku fungsi logaritma yang tidak mempunyai asimtot datar",
            "Pemeriksaan limit satu arah untuk fungsi yang hanya berasimtot di satu sisi",
        ],
        "Fungsi transenden adalah fungsi trigonometri, eksponensial, dan logaritma. Asimtot datarnya "
        "hanya ada bila limit di tak hingga bernilai hingga, sehingga fungsi seperti e^x hanya "
        "berasimtot di satu arah.",
        "Pertama hitung limit fungsi di ∞ dan −∞ secara terpisah, lalu tentukan sisi yang memberi "
        "nilai hingga, kemudian tuliskan asimtotnya beserta sisi berlakunya, misalnya e^{−x} menuju 0 "
        "ketika x → ∞ sehingga y = 0 asimtot di kanan saja.",
        "Contoh: f(x) = e^{−x} mempunyai asimtot datar y = 0 untuk x → ∞, tetapi di kiri nilainya "
        "membesar tanpa batas sehingga tidak ada asimtot di sana. Latihan: tentukan asimtot datar "
        "f(x) = 2 + 3e^{−2x} dan f(x) = ln x.",
        "Pembahasan berbatas pada fungsi yang limitnya dapat dibaca langsung; bentuk tak tentu dan "
        "penyelesaiannya dengan aturan L'Hopital menjadi bahan Buku 08 Bab 17, sedangkan bentuk "
        "kurva transenden dibahas pada Bab 11.",
        "Subbab ini memakai limit fungsi transenden dari Buku 03 Bab 13 dan menjadi bahan Bab 11 "
        "serta Bab 13.",
        "Menyimpulkan fungsi eksponensial selalu mempunyai asimtot datar di kedua arah, padahal e^x "
        "membesar tanpa batas di kanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 "
        "asimtot datar fungsi transenden.",
    ),
    s(
        "Kasus batas: asimtot datar yang dipotong kurva",
        "Pembaca mampu menunjukkan bahwa kurva dapat memotong asimtot datarnya, lalu menjelaskan "
        "mengapa hal itu tidak membatalkan status asimtotnya.",
        [
            "Contoh f(x) = (x² + 1)/(x² − 1) yang memotong asimtotnya sendiri",
            "Penyelesaian f(x) = L untuk mencari titik potong itu",
            "Pembedaan asimtot datar dari asimtot tegak yang tidak pernah dipotong",
        ],
        "Titik potong asimtot adalah titik dengan f(x) = L pada jarak berhingga. Asimtot datar hanya "
        "mensyaratkan nilai yang didekati di kejauhan, sehingga pemotongan di dekat titik asal tidak "
        "membatalkan statusnya.",
        "Pertama tentukan L dari limit, lalu selesaikan f(x) = L, kemudian periksa apakah "
        "penyelesaiannya berhingga dan termasuk domain, misalnya (x² + 1)/(x² − 1) = 1 tidak "
        "mempunyai penyelesaian sehingga kurvanya tidak memotong asimtotnya.",
        "Contoh: f(x) = (2x² + 1)/(x² + 1) mempunyai asimtot y = 2 dan nilai fungsinya selalu di "
        "bawah 2, sehingga tidak memotong; sebaliknya f(x) = (x² − 1)/(x² − 4) dengan asimtot y = 1 "
        "memotong garis itu di x = 0. Latihan: periksa apakah f(x) = (x³ + 1)/(x³ − 1) memotong "
        "asimtotnya.",
        "Pembahasan berhenti pada pemeriksaan titik potong; asimtot tegak yang tidak pernah dipotong "
        "dibahas pada Bab 8, dan asimtot miring diperiksa dengan cara serupa pada Bab 7.",
        "Subbab ini menutup Bab 6 dan mengoreksi anggapan bahwa asimtot adalah garis larangan yang "
        "dipakai lagi pada Bab 7 serta Bab 8.",
        "Menolak hasil limit sebagai asimtot karena kurvanya memotong garis itu, padahal pemotongan "
        "di dekat titik asal tidak mengubah perilaku di kejauhan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 catatan tentang perpotongan "
        "kurva dengan asimtot datar.",
    ),
)
