# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 8 − Teorema nilai antara dan keberadaan akar.

Judul bab dan kelima judul subbab disalin dari INDEKS_B03_PENETAPAN_ULANG_2.md baris
124-133, yaitu blok yang sha256-nya sudah diverifikasi cocok dengan penetapan Auditor
(3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30).

ANGKA: seluruh nilai pada berkas ini dihitung ulang dengan python3 pada 2026-10-16
sebelum ditulis, bukan diturunkan dari ingatan dan bukan disalin dari Bab 1 sampai 7.
Masukan yang dipakai sengaja berbeda dari bab sebelumnya agar tidak ada klausul yang
bertabrakan pada uji Q8h. Nilai yang dipakai:
f(x) = x² − 2 memberi f(1) = −1; f(2) = 2; f(1,5) = 0,25; f(1,25) = −0,4375;
f(1,375) = −0,109375; f(1,4375) = 0,06640625; f(1,40625) = −0,02246094; akarnya
1,41421356; lebar selang sesudah empat langkah bagi dua 0,0625.
p(x) = x³ + 2x + 1 memberi p(−1) = −2; p(0) = 1; p(−0,5) = −0,125; p(−0,4) = 0,136.
q(x) = x³ − 3x + 1 memberi q(−2) = −1; q(0) = 1; q(0,5) = −0,375; q(1) = −1; q(2) = 3.
g(x) = 1/x memberi g(−1) = −1 dan g(1) = 1 dengan g(0) tak terdefinisi.
h(x) = (x − 1)² memberi h(0) = 1; h(0,5) = 0,25; h(1) = 0; h(1,5) = 0,25; h(2) = 1.

ANGGARAN R1 (dihitung mesin oleh periksa_indeks_b03.py, bukan diingat): baris BATAS
Bab 8 pada indeks sudah memuat satu rujukan maju, yaitu ke Bab 9 dengan frasa
"didefinisikan pada", sehingga terpakai 1 dari 3 slot. Berkas ini memakai NOL rujukan
maju: seluruh rujukan internalnya meninggal, yaitu ke Bab 1, Bab 3, dan Bab 4, atau
berupa rujukan subbab di dalam bab sendiri, yaitu Subbab A dan Subbab B. Rujukan lintas
buku tidak dihitung oleh R1. Dengan begitu kuota Bab 8 tetap 1 dari 3 dan dua slot
sisanya utuh untuk amar susulan.

CATATAN CAKUPAN: angka_acuan_b03.md adalah hasil ekstraksi, maka berkas ini menambah
field tanpa menyentuh berkas acuan itu; pembangunan ulangnya dilakukan sesudahnya.
"""

BRIEF = {
8: {
"A": {
 "Tujuan": "Menyatakan teorema nilai antara sebagai jaminan keberadaan akar bagi fungsi kontinu yang berganti tanda di ujung selang tertutup, sekaligus menegaskan bahwa yang dijamin hanyalah keberadaan dan bukan jumlahnya",
 "Cakupan": "Bunyi teorema beserta ketiga syaratnya, peran selang tertutup dan kekontinuan di seluruh bagiannya, arti pergantian tanda pada kedua ujung, serta pernyataan tegas tentang apa yang tidak dijanjikan teorema",
 "Kedalaman": "Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan sebuah akar, sedangkan penurunannya dari sifat kelengkapan bilangan real tidak dikerjakan pada subbab ini",
 "Istilah dan definisi": "Akar adalah nilai c yang membuat f(c) = 0; selang tertutup memuat kedua ujungnya; pergantian tanda berarti nilai fungsi di kedua ujung berlainan tanda sehingga hasil kalinya negatif",
 "Notasi": "selang tertutup ditulis [a; b] dengan a < b; pergantian tanda ditulis f(a) × f(b) < 0; kesimpulan keberadaannya ditulis ada c di dalam (a; b) sehingga f(c) = 0",
 "Persamaan atau metode": "pertama periksa bahwa fungsinya kontinu pada [a; b], lalu hitung f(a) dan f(b), kemudian uji tanda hasil kalinya yaitu f(a) × f(b) < 0, selanjutnya simpulkan ada satu c di dalam (a; b) dengan f(c) = 0, dan terakhir catat bahwa teorema tidak memberi nilai c melainkan hanya keberadaannya",
 "Asumsi dan batas": "Kekontinuan pada seluruh selang diterima sebagai syarat yang sudah dipenuhi lebih dulu, dan penurunan teorema ini dari sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 2",
 "Contoh penerapan": "Contoh pertama memakai f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1) = −1 dan f(2) = 2 sehingga hasil kalinya −2 dan teorema menjamin satu akar di antara keduanya, yaitu 1,41421356; contoh kedua memakai g(x) = 1/x pada selang yang sama dan menunjukkan syaratnya gagal karena g tidak terdefinisi di x = 0",
 "Kesalahan umum": "menerapkan teorema pada selang buka sehingga jaminan keberadaannya hilang; menganggap pergantian tanda sebagai jaminan bahwa akarnya tunggal padahal teorema tidak mengatakan itu; memeriksa kekontinuan hanya pada kedua ujung selang lalu melewatkan seluruh bagian dalamnya",
 "Keterkaitan": "Lingkungan berlubang dan selang buka yang menjadi tempat pendekatan nilainya didefinisikan pada Bab 3 buku ini, sedangkan sifat kelengkapan yang menjamin kebenaran teorema ini dituntaskan di Buku 35 Bab 1",
},
"B": {
 "Tujuan": "Mengubah jaminan keberadaan akar menjadi perkiraan letak yang makin sempit dengan membagi selang berulang kali dan mempertahankan subselang yang kedua ujungnya masih berganti tanda",
 "Cakupan": "Pembagian selang pada titik tengahnya, penyusunan tabel tanda dari nilai kedua ujung, aturan pemilihan subselang yang dipertahankan, dan penghentian ketika lebarnya sudah cukup kecil",
 "Kedalaman": "Metode bagi dua dikerjakan sampai lebar selangnya berada di bawah batas yang ditetapkan pembaca, sedangkan jaminan konvergensinya sebagai proses tak berhingga tidak dibuktikan di sini",
 "Istilah dan definisi": "Titik tengah adalah rata-rata kedua ujung selang; tabel tanda adalah daftar nilai fungsi pada ujung tiap subselang beserta tandanya; lebar selang adalah selisih ujung kanan dan ujung kirinya",
 "Notasi": "titik tengah ditulis m = (a + b)/2; lebar selang sesudah n langkah adalah lebar awalnya dibagi 2 sebanyak n kali; syarat subselang yang dipertahankan ditulis f(a) × f(m) < 0 atau f(m) × f(b) < 0",
 "Persamaan atau metode": "pertama hitung titik tengah m = (a + b)/2, lalu evaluasi f(m), kemudian uji tanda hasil kali f(a) × f(m); bila negatif maka akarnya berada di [a; m], selanjutnya ganti ujung kanan dengan m dan ulangi langkah itu, lalu hentikan bila lebar selangnya sudah di bawah toleransi yang diminta",
 "Asumsi dan batas": "Fungsi yang dipisah letak akarnya diasumsikan kontinu pada seluruh selang yang dikerjakan, dan penyederhanaan bentuk pecahan yang sering diperlukan sebelum tabel tanda disusun tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama memisahkan akar f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1,5) = 0,25 sehingga hasil kali f(1) × f(1,5) = −0,25 dan akarnya pindah ke [1; 1,5], lalu f(1,25) = −0,4375 memindahkannya lagi ke [1,25; 1,5]; contoh kedua melanjutkan sampai f(1,4375) = 0,06640625 sehingga untuk toleransi 0,0625 selangnya tinggal [1,375; 1,4375]",
 "Kesalahan umum": "mengganti kedua ujung selang sekaligus sehingga akar yang sudah terkurung hilang; berhenti membagi sebelum lebar selangnya mencapai toleransi yang ditetapkan; memakai titik tengah yang nilai fungsinya tidak dievaluasi sehingga tabel tandanya kosong",
 "Keterkaitan": "Dugaan numerik dari tabel nilai dua arah yang menjadi pendahulu metode ini disusun pada Bab 1 buku ini, sedangkan pembacaan akar beserta multiplisitasnya dari bentuk kurva polinomial dijelaskan di Buku 01 Bab 20",
},
"C": {
 "Tujuan": "Menunjukkan bahwa setiap polinomial berderajat ganjil dengan koefisien real pasti memiliki sekurang-kurangnya satu akar real, karena tanda nilainya di kedua ujung yang jauh selalu berlawanan",
 "Cakupan": "Perilaku suku berderajat tertinggi di kedua arah, pemilihan selang yang cukup lebar agar tandanya berlawanan, penerapan teorema nilai antara pada selang itu, dan arti kesimpulannya bagi jumlah akar",
 "Kedalaman": "Argumen dikerjakan sampai jaminan satu akar real diperoleh, sedangkan penghitungan seluruh akar dan faktorisasi tuntas polinomialnya tidak dikerjakan pada subbab ini",
 "Istilah dan definisi": "Derajat polinomial adalah pangkat tertinggi di antara suku-sukunya; suku utama adalah suku berderajat tertinggi itu; akar real adalah bilangan real c yang membuat p(c) = 0",
 "Notasi": "polinomialnya ditulis p(x) berderajat n dengan n ganjil; pernyataan keberadaannya ditulis ada c ∈ ℝ sehingga p(c) = 0; tanda kedua ujungnya ditulis p(M) > 0 dan p(−M) < 0 untuk M yang cukup besar",
 "Persamaan atau metode": "pertama ambil polinomial p(x) berderajat ganjil, lalu pilih M yang cukup besar sehingga p(M) > 0 dan p(−M) < 0, kemudian uji tanda hasil kalinya yaitu p(−M) × p(M) < 0, selanjutnya terapkan teorema pada selang [−M; M], dan simpulkan ada c dengan p(c) = 0",
 "Asumsi dan batas": "Koefisien polinomialnya real dan derajatnya ganjil, sedangkan faktorisasi tuntas atas bilangan real beserta peran pasangan akar kompleks konjugat tidak dibahas di sini karena tuntas di: Buku 01 Bab 6",
 "Contoh penerapan": "Contoh pertama memakai p(x) = x³ + 2x + 1 dengan p(−1) = −2 dan p(0) = 1 sehingga akarnya ada di dalam selang tutup [−1; 0], lalu pengecilan memberi p(−0,5) = −0,125 dan p(−0,4) = 0,136 sehingga akarnya berada di [−0,5; −0,4]; contoh kedua memakai q(x) = x³ − 3x + 1 dengan q(0) = 1 dan q(1) = −1 untuk selang [0; 1]",
 "Kesalahan umum": "menyimpulkan bahwa akar realnya tepat satu padahal teorema hanya menjamin sekurang-kurangnya satu; memakai polinomial berderajat genap lalu mengharap tanda kedua ujungnya berlawanan; memilih selang yang terlalu sempit sehingga kedua ujungnya bertanda sama dan teoremanya tidak dapat dipakai",
 "Keterkaitan": "Syarat selang tertutup dan arti pergantian tanda yang dipakai di sini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan pengertian derajat, suku, dan koefisien polinomial dijelaskan di Buku 01 Bab 5",
},
"D": {
 "Tujuan": "Menunjukkan bahwa pergantian tanda saja tidak cukup, karena tanpa kekontinuan di dalam selang kesimpulan teorema dapat gagal total walaupun kedua ujungnya bertanda lawan",
 "Cakupan": "Dua contoh penyangkal berupa fungsi yang tidak terdefinisi di tengah selang dan fungsi yang aturannya meloncat, lalu penelusuran syarat mana yang gagal pada masing-masing contoh itu",
 "Kedalaman": "Kegagalan ditunjukkan dengan menghitung nilai kedua ujung dan memeriksa keabsahan fungsi di antara keduanya, tanpa penggolongan lengkap seluruh jenis kecacatan yang mungkin",
 "Istilah dan definisi": "Penyangkal adalah contoh yang memenuhi sebagian syarat tetapi tidak menghasilkan kesimpulan teorema; terputus di tengah selang berarti ada titik di dalam (a; b) tempat fungsi tidak kontinu atau tidak terdefinisi",
 "Notasi": "selang yang dipakai tetap [a; b] dengan a < b; kegagalannya ditandai oleh tidak adanya c di dalam (a; b) dengan f(c) = 0 walaupun f(a) × f(b) < 0 tetap terpenuhi",
 "Persamaan atau metode": "pertama tulis fungsi penyangkalnya beserta selangnya, lalu hitung f(a) dan f(b) dan pastikan hasil kalinya negatif, kemudian cari titik di dalam selang tempat fungsi itu tidak terdefinisi atau meloncat, selanjutnya uji apakah ada c dengan f(c) = 0, dan simpulkan syarat mana yang tidak dipenuhi",
 "Asumsi dan batas": "Kedua contoh penyangkalnya memakai fungsi yang sudah dikenal pembaca, dan kepastian selang bersarang yang menjadi landasan teorema ini tidak dibahas di sini karena tuntas di: Buku 35 Bab 3",
 "Contoh penerapan": "Contoh pertama memakai g(x) = 1/x pada selang tutup [−1; 1] dengan g(−1) = −1 dan g(1) = 1 sehingga hasil kalinya −1, tetapi g tidak terdefinisi di x = 0 dan karenanya tidak punya akar; contoh kedua memakai fungsi yang bernilai −1 untuk x < 0 dan bernilai 1 untuk x ≥ 0 pada selang yang sama",
 "Kesalahan umum": "memakai pergantian tanda sebagai satu-satunya pemeriksaan lalu menyimpulkan akarnya pasti ada; memilih contoh penyangkal yang ternyata kontinu sehingga kegagalannya tidak tampak; lupa memeriksa apakah fungsinya terdefinisi di setiap titik dalam selang yang diuji",
 "Keterkaitan": "Pola menolak sebuah klaim dengan menunjukkan syarat yang gagal dipenuhi mengikuti cara kerja Bab 4 buku ini, sedangkan notasi kurung kurawal untuk fungsi yang aturannya berganti dijelaskan di Buku 01 Bab 18",
},
"E": {
 "Tujuan": "Menyadarkan pembaca bahwa teorema nilai antara bekerja satu arah saja, sehingga tidak adanya pergantian tanda belum berarti tidak ada akar di dalam selang yang diperiksa",
 "Cakupan": "Akar bermultiplisitas genap sebagai sumber kegagalan pembacaan tanda, bentuk kurva yang menyinggung sumbu tanpa memotongnya, dan cara lain yang harus dipakai untuk menemukan akar semacam itu",
 "Kedalaman": "Kasus ini dikerjakan sampai pembaca mengenali tandanya pada tabel dan menyadari batas metode bagi dua, tanpa penurunan rumus umum multiplisitas sebuah akar polinomial",
 "Istilah dan definisi": "Akar ganda adalah akar yang faktornya muncul lebih dari sekali pada faktorisasi; multiplisitas genap membuat kurva menyinggung sumbu; tabel tanda yang tidak berubah berarti kedua ujung subselang bertanda sama",
 "Notasi": "akar ganda ditulis dari faktor (x − c)² sehingga fungsinya h(x) = (x − c)²; kedua ujung selangnya memberi h(a) > 0 dan h(b) > 0 walaupun di tengahnya h(c) = 0",
 "Persamaan atau metode": "pertama tulis fungsinya sebagai kuadrat sempurna h(x) = (x − c)², lalu hitung nilai kedua ujung selangnya, kemudian perhatikan bahwa keduanya positif sehingga hasil kalinya tidak negatif, selanjutnya uji titik di tengahnya yaitu h(c) = 0, dan simpulkan bahwa metode bagi dua tidak akan pernah menemukan akar itu",
 "Asumsi dan batas": "Fungsi yang dipakai tetap kontinu sehingga teoremanya tidak dilanggar sama sekali, dan uji akar rasional untuk menemukan akar semacam itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 5",
 "Contoh penerapan": "Contoh pertama memakai h(x) = (x − 1)² pada selang tutup [0; 2] dengan h(0) = 1 dan h(2) = 1 sehingga hasil kalinya 1 dan positif, padahal h(1) = 0 tepat di tengahnya; contoh kedua memeriksa h(0,5) = 0,25 dan h(1,5) = 0,25 untuk menunjukkan bahwa setiap subselang yang memuat akar ganda tetap bertanda sama",
 "Kesalahan umum": "menyimpulkan tidak ada akar hanya karena tabel tandanya tidak berubah; menghapus akar ganda dari daftar penyelesaian karena tidak terlihat pada pemisahan letak; mengira metode bagi dua selalu menemukan setiap akar yang benar-benar ada di dalam selang",
 "Keterkaitan": "Tabel tanda pada ujung subselang yang tidak berubah ini adalah tabel yang sama dengan yang disusun di Subbab B di bab ini, sedangkan arti multiplisitas genap terhadap bentuk kurva dijelaskan di Buku 01 Bab 20",
},
},
}
