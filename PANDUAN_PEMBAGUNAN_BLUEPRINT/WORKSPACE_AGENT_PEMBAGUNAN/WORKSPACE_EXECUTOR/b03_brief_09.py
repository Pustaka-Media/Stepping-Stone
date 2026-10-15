# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 9 − Kekontinuan satu titik dan klasifikasi diskontinuitas.

Judul bab dan kelima judul subbab disalin dari INDEKS_B03_PENETAPAN_ULANG_2.md baris
135-144, yaitu blok yang sha256-nya sudah diverifikasi cocok dengan penetapan Auditor
(3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30).

ANGKA: seluruh nilai pada berkas ini dihitung ulang dengan python3 pada 2026-10-16
sebelum ditulis, bukan diturunkan dari ingatan. Fungsi Thomae dihitung dengan
fractions.Fraction supaya pecahannya otomatis disederhanakan lebih dulu, karena nilai
fungsinya adalah 1 dibagi penyebut bentuk paling sederhana dan bukan p dibagi q.
Nilai yang dipakai:
f(x) = (x² − 1)/(x − 1) memberi f(0,9) = 1,9; f(1) tak terdefinisi; f(1,01) = 2,01;
f(1,1) = 2,1; limitnya 2.
g(x) = x² memberi g(2) = 4 dan limitnya 4.
h(x) = (x² − 4)/(x − 2) memberi h(1,9) = 3,9; h(2,1) = 4,1; lubang di (2; 4).
fungsi sepotong x² untuk x < 1 dan 3 − x untuk x ≥ 1 memberi f(0,9) = 0,81; f(1) = 2;
f(1,1) = 1,9; limit kiri 1 dan limit kanan 2.
fungsi lantai di 1 memberi limit kiri 0, limit kanan 1, dan f(1) = 1.
Thomae memberi f(1/2) = 0,5; f(2/4) = 0,5 sesudah disederhanakan; f(1/3) = 0,33333333;
f(3/4) = 0,25; f(1/5) = 0,2; f(7/12) = 0,08333333; f(9/3) = 1 karena penyebutnya 1;
dan 0 di setiap titik irasional, misalnya pada 1 dibagi √2 yang hampiran desimalnya
0,70710678.

ANGGARAN R1 (dihitung mesin oleh periksa_indeks_b03.py, bukan diingat): baris BATAS
Bab 9 pada indeks sudah memuat satu rujukan maju, yaitu ke Bab 13 dengan frasa
"didefinisikan pada", sehingga terpakai 1 dari 3 slot. Berkas ini memakai NOL rujukan
maju: seluruh rujukan internalnya meninggal, yaitu ke Bab 2, Bab 3, dan Bab 5, atau
berupa rujukan subbab di dalam bab sendiri, yaitu Subbab A dan Subbab C. Rujukan lintas
buku tidak dihitung oleh R1. Kuota Bab 9 karena itu tetap 1 dari 3.

CATATAN CAKUPAN: angka_acuan_b03.md adalah hasil ekstraksi, maka berkas ini menambah
field tanpa menyentuh berkas acuan itu; pembangunan ulangnya dilakukan sesudahnya.
"""

BRIEF = {
9: {
"A": {
 "Tujuan": "Menetapkan kekontinuan di satu titik sebagai kesamaan antara limit fungsi dan nilai fungsinya di titik itu, lalu memberi urutan pengujian tiga syarat yang dapat dijalankan pada rumus apa pun",
 "Cakupan": "Ketiga syarat itu satu per satu, urutan pemeriksaannya yang paling hemat, contoh kegagalan tiap syarat, dan penegasan bahwa kekontinuan selalu bersifat setempat pada satu titik",
 "Kedalaman": "Pengujian dikerjakan sampai keputusan kontinu atau tidak kontinu diperoleh beserta syarat yang gagal, sedangkan pembuktian kekontinuan langsung dari definisi epsilon-delta tidak diulang",
 "Istilah dan definisi": "Kontinu di titik a berarti ketiga syarat terpenuhi; nilai fungsi di a ditulis f(a); limit dua sisinya adalah nilai yang didekati dari kiri dan dari kanan; kecacatan adalah kegagalan salah satu syarat",
 "Notasi": "ketiga syaratnya ditulis f(a) terdefinisi, lalu limit dua sisinya ada dan bernilai L, kemudian L = f(a); kegagalan syarat terakhirnya ditulis limit dua sisi ≠ f(a)",
 "Persamaan atau metode": "pertama periksa apakah f(a) terdefinisi, lalu hitung limit dua sisinya dengan mendekati a dari kiri dan dari kanan, kemudian bandingkan keduanya yaitu apakah limit itu = f(a), selanjutnya uji tiap syarat satu per satu bila hasilnya tidak sama, dan simpulkan syarat mana yang gagal dipenuhi",
 "Asumsi dan batas": "Fungsi yang diuji adalah fungsi satu peubah real bernilai real, dan penentuan domain keabsahan tempat fungsi semacam itu terdefinisi tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama menguji f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1,1) = 2,1 dan f(0,9) = 1,9 sehingga limitnya 2 tetapi f(1) tidak terdefinisi dan syarat pertama gagal; contoh kedua menguji g(x) = x² di a = 2 untuk fungsi yang memenuhi ketiganya karena g(2) = 4 dan limitnya juga 4",
 "Kesalahan umum": "menghitung limitnya lebih dulu tanpa memeriksa apakah nilai fungsinya di titik itu terdefinisi; menganggap kekontinuan di satu titik sebagai kekontinuan pada seluruh selang; menyamakan keberadaan limit dengan kekontinuan padahal syarat ketiganya bisa gagal",
 "Keterkaitan": "Limit dua sisi yang menjadi bahan syarat kedua diperoleh dari limit kiri dan limit kanan yang ditetapkan pada Bab 3 buku ini, sedangkan penentuan domain alami sebuah fungsi dari penyebut dan akarnya dijelaskan di Buku 01 Bab 11",
},
"B": {
 "Tujuan": "Mengenali kecacatan yang masih dapat diperbaiki, yaitu lubang pada kurva yang timbul dari faktor sekutu, lalu menunjukkan cara mengisinya agar fungsinya menjadi kontinu di titik itu",
 "Cakupan": "Ciri aljabar lubang pada fungsi pecahan, koordinat titik yang hilang, pengisian nilai fungsi agar syarat terakhir terpenuhi, dan perubahan bentuk kurva sesudah pengisian itu",
 "Kedalaman": "Pengisian lubang dikerjakan sampai fungsi barunya kontinu di titik itu, sedangkan pembahasan apakah fungsi baru tersebut sama dengan fungsi asalnya di luar titik itu tidak dikerjakan",
 "Istilah dan definisi": "Diskontinuitas terhapuskan adalah kecacatan yang hilang begitu nilai fungsi di satu titik ditentukan ulang; lubang adalah titik yang koordinatnya muncul pada bentuk tersederhana tetapi tidak pada fungsi asal",
 "Notasi": "lubang di x = a ditulis sebagai titik (a; L) dengan L adalah limit f(x) ketika x menuju a; fungsi hasil pengisian dinyatakan dengan syarat tambahan f(a) = L",
 "Persamaan atau metode": "pertama sederhanakan fungsinya dengan membatalkan faktor sekutu, lalu hitung limit bentuk tersederhana itu di titik lubangnya, kemudian tetapkan nilai baru f(a) = L, selanjutnya uji ketiga syarat kekontinuan pada fungsi yang sudah diisi, dan simpulkan bahwa kecacatannya terhapus",
 "Asumsi dan batas": "Pembatalan faktor sekutu hanya sah bila disertai syarat domain yang dicatat, dan pola faktorisasi yang dipakai untuk menemukan faktor sekutu itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 6",
 "Contoh penerapan": "Contoh pertama mengisi lubang f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1) = 2 sehingga fungsi barunya kontinu dan cocok dengan f(1,01) = 2,01 serta f(0,9) = 1,9; contoh kedua memakai h(x) = (x² − 4)/(x − 2) untuk lubang di x = 2 yang koordinatnya (2; 4) karena h(2,1) = 4,1 dan h(1,9) = 3,9",
 "Kesalahan umum": "mengisi lubang dengan nilai sembarang yang tidak sama dengan limitnya sehingga kecacatannya berpindah jenis; menyatakan fungsi hasil pengisian sama dengan fungsi asal di seluruh domain; membatalkan faktor sekutu tanpa menuliskan syarat domain yang menyertainya",
 "Keterkaitan": "Bentuk 0/0 yang menjadi sumber lubang ini diselesaikan dengan teknik yang dibangun pada Bab 5 buku ini, sedangkan titik lubang terhapuskan pada fungsi rasional dibahas tersendiri di Buku 01 Bab 21",
},
"C": {
 "Tujuan": "Memisahkan kekontinuan menjadi dua arah sehingga pembaca dapat memutuskan fungsi yang hanya kontinu dari kiri atau hanya dari kanan pada sebuah titik, terutama di ujung domain",
 "Cakupan": "Pengertian kontinu kiri dan kontinu kanan, hubungan keduanya dengan kekontinuan dua sisi, penerapannya pada titik ujung domain, dan contoh fungsi yang memenuhi satu arah saja",
 "Kedalaman": "Kedua arah diuji sampai keputusan diperoleh untuk satu titik, sedangkan penggabungan hasilnya menjadi domain kekontinuan sebuah fungsi tidak dikerjakan pada subbab ini",
 "Istilah dan definisi": "Kontinu dari kiri di a berarti limit kiri sama dengan f(a); kontinu dari kanan berarti limit kanan sama dengan f(a); titik ujung domain hanya dapat didekati dari satu arah",
 "Notasi": "limit kiri dan limit kanan ditulis terpisah sebagai dua nilai; syarat kontinu kiri ditulis limit kiri = f(a); syarat kontinu dua sisi ditulis limit kiri = limit kanan = f(a)",
 "Persamaan atau metode": "pertama tentukan arah pendekatan yang tersedia di titik itu, lalu hitung limit dari arah kiri dan dari arah kanan secara terpisah, kemudian bandingkan masing-masing dengan f(a), selanjutnya uji apakah kedua kesamaan itu terpenuhi sekaligus, dan simpulkan fungsi itu kontinu kiri, kontinu kanan, atau kontinu dua sisi",
 "Asumsi dan batas": "Nilai mutlak dan selang dipakai sebagai bahasa wilayah pendekatan, dan penafsiran nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2",
 "Contoh penerapan": "Contoh pertama memakai fungsi yang bernilai x² untuk x < 1 dan 3 − x untuk x ≥ 1 di titik a = 1 dengan limit kiri 1, limit kanan 2, dan f(1) = 2 sehingga fungsi itu kontinu dari kanan saja; contoh kedua memeriksa f(0,9) = 0,81 dan f(1,1) = 1,9 untuk menunjukkan kedua sisinya mendekati nilai yang berbeda",
 "Kesalahan umum": "menyebut sebuah fungsi kontinu di titik ujung domain tanpa memeriksa arah pendekatan yang tersedia; memakai limit dua sisi pada titik yang hanya dapat didekati dari satu arah; menganggap kecocokan satu sisi saja sudah cukup untuk menyatakan kekontinuan",
 "Keterkaitan": "Ketiga syarat yang dipecah menjadi dua arah ini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan evaluasi fungsi sepotong tepat di titik percabangannya dijelaskan di Buku 01 Bab 18",
},
"D": {
 "Tujuan": "Memberi penggolongan yang dapat dipakai atas kecacatan sebuah fungsi yang aturannya berubah di satu titik, sehingga pembaca dapat menyebut jenisnya dan bukan hanya menyatakan tidak kontinu",
 "Cakupan": "Dua keluarga besar kecacatan yaitu yang dapat dihapus dan yang tidak dapat dihapus, ciri pembedanya pada limit satu sisi, contoh dari fungsi bercabang, dan cara melaporkan jenisnya",
 "Kedalaman": "Penggolongan dikerjakan pada fungsi yang aturannya berubah di satu titik saja, tanpa pendaftaran seluruh jenis kecacatan yang mungkin muncul pada fungsi sembarang",
 "Istilah dan definisi": "Kecacatan yang dapat dihapus adalah kegagalan syarat pertama atau ketiga ketika limitnya tetap ada; kecacatan yang tidak dapat dihapus adalah kegagalan syarat kedua karena kedua limit satu sisinya berbeda",
 "Notasi": "jenis kecacatannya diputuskan dari pasangan limit satu sisi; keduanya ada dan sama menandakan lubang, keduanya ada dan berbeda menandakan loncatan, dan salah satunya tidak ada menandakan perilaku tanpa batas",
 "Persamaan atau metode": "pertama tulis aturan tiap wilayah beserta syaratnya, lalu hitung limit kiri dan limit kanan di titik pergantian, kemudian bandingkan keduanya dengan nilai f(a), selanjutnya uji apakah limit dua sisinya ada, dan simpulkan jenis kecacatannya menurut hasil perbandingan itu",
 "Asumsi dan batas": "Notasi kurung kurawal dan aturan per wilayah diterima sebagai bahan baca yang sudah dikenal, dan cara membaca notasi itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 18",
 "Contoh penerapan": "Contoh pertama menggolongkan f(x) = (x² − 4)/(x − 2) di a = 2 sebagai kecacatan yang dapat dihapus karena limitnya 4 sesuai f(2,1) = 4,1 dan f(1,9) = 3,9 tetapi f(2) tidak ada karena domain fungsinya mengecualikan x = 2; contoh kedua menggolongkan fungsi lantai di a = 1 sebagai loncatan karena limit kirinya 0, limit kanannya 1, dan f(1) = 1",
 "Kesalahan umum": "menyatakan sebuah fungsi tidak kontinu tanpa menyebut jenis kecacatannya sehingga informasinya tidak dapat dipakai; menggolongkan lubang sebagai loncatan karena keduanya sama-sama tampak terputus pada gambar; memeriksa nilai fungsi saja tanpa menghitung kedua limit satu sisinya",
 "Keterkaitan": "Pemisahan kekontinuan menjadi dua arah yang menjadi alat penggolongan ini dibangun di Subbab C di bab ini, sedangkan perbedaan antara lubang dan penyebut yang nol tanpa faktor sekutu dijelaskan di Buku 01 Bab 21",
},
"E": {
 "Tujuan": "Menguji seluruh pengertian kekontinuan pada satu fungsi yang perilakunya berlawanan dengan intuisi, yaitu kontinu di setiap titik irasional dan terputus di setiap titik rasional",
 "Cakupan": "Aturan fungsi Thomae pada pecahan bentuk paling sederhana, nilainya di titik rasional dan di titik irasional, alasan kekontinuannya di titik irasional, dan sebab kegagalannya di titik rasional",
 "Kedalaman": "Kasus ini dikerjakan sampai pembaca dapat menjelaskan alasan kedua perilaku itu dengan bahasa lingkungan dan epsilon, tanpa penulisan bukti epsilon-delta yang lengkap",
 "Istilah dan definisi": "Fungsi Thomae bernilai satu dibagi q pada x = p/q yang sudah paling sederhana dan bernilai 0 pada x irasional; bentuk paling sederhana berarti p dan q tidak punya faktor sekutu",
 "Notasi": "aturannya ditulis f(x) = 1/q untuk x = p/q paling sederhana dan f(x) = 0 untuk x irasional; nilai di bilangan bulat ditulis f(n) = 1 karena penyebutnya tinggal q = 1",
 "Persamaan atau metode": "pertama sederhanakan pecahan yang menjadi masukan, lalu tetapkan penyebut q dari bentuk paling sederhananya, kemudian hitung f(x) = 1/q untuk masukan rasional dan f(x) = 0 untuk masukan irasional, selanjutnya uji nilai di sekitar titik yang diperiksa, dan simpulkan perilakunya dari mengecilnya nilai yang mungkin",
 "Asumsi dan batas": "Penyederhanaan pecahan ke bentuk paling sederhana dianggap sudah dapat dilakukan, dan teknik penyederhanaannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama menghitung f(3/4) = 0,25 dan f(7/12) = 0,08333333 untuk masukan rasional, lalu f(2/4) = 0,5 karena pecahan itu wajib disederhanakan lebih dulu menjadi 1/2; contoh kedua membandingkan f(9/3) = 1 karena penyebutnya tinggal satu dengan nilai 0 yang berlaku untuk masukan irasional misalnya pada 1 dibagi √2 yang hampiran desimalnya 0,70710678",
 "Kesalahan umum": "menghitung nilai fungsi Thomae dari pecahan yang belum disederhanakan sehingga penyebutnya keliru; mengira fungsi yang terputus di banyak titik tidak mungkin kontinu di titik mana pun; menyamakan nilai 0 di titik irasional dengan ketiadaan nilai fungsi di titik itu",
 "Keterkaitan": "Bahasa lingkungan dan epsilon yang dipakai untuk menjelaskan perilaku fungsi ini adalah bahasa yang ditetapkan pada Bab 2 buku ini, sedangkan kerapatan bilangan rasional di antara bilangan real dijelaskan di Buku 35 Bab 1",
},
},
}
