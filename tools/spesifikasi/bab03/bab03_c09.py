# -*- coding: utf-8 -*-
"""bab03_c09.py — Bab 9 Buku 03: Kekontinuan satu titik dan klasifikasi diskontinuitas."""

from _umum import bab, s

BAB = bab(
    "Kekontinuan satu titik dan klasifikasi diskontinuitas",
    "Kekontinuan di sebuah titik ditegaskan sebagai kesamaan antara limit dan nilai fungsi, lalu "
    "kecacatan digolongkan menurut syarat mana dari tiga syarat itu yang gagal dipenuhi, dan "
    "pembaca mampu menguji tiga syarat kekontinuan pada titik yang diberikan, memisahkan "
    "kecacatan yang dapat dihapus dari yang tidak dapat dihapus, serta membaca keduanya pada "
    "kurva maupun pada rumus, dan kekontinuan per operasi fungsi dan kekontinuan keluarga fungsi "
    "elementer belum dikerjakan di bab ini.",
    s(
        "Tiga syarat kekontinuan di satu titik dan cara mengujinya",
        "Menetapkan kekontinuan di satu titik sebagai kesamaan antara limit fungsi dan nilai "
        "fungsinya di titik itu, lalu memberi urutan pengujian tiga syarat yang dapat dijalankan pada "
        "rumus apa pun",
        [
            "Ketiga syarat itu satu per satu",
            "Urutan pemeriksaannya yang paling hemat",
            "Contoh kegagalan tiap syarat",
            "Penegasan bahwa kekontinuan selalu bersifat setempat pada satu titik",
        ],
        "Kontinu di titik a berarti ketiga syarat terpenuhi; nilai fungsi di a ditulis f(a); limit "
        "dua sisinya adalah nilai yang didekati dari kiri dan dari kanan; kecacatan adalah kegagalan "
        "salah satu syarat. ketiga syaratnya ditulis f(a) terdefinisi, lalu limit dua sisinya ada dan "
        "bernilai L, kemudian L = f(a); kegagalan syarat terakhirnya ditulis limit dua sisi ≠ f(a).",
        "Pertama periksa apakah f(a) terdefinisi, lalu hitung limit dua sisinya dengan mendekati a "
        "dari kiri dan dari kanan, kemudian bandingkan keduanya yaitu apakah limit itu = f(a), "
        "selanjutnya uji tiap syarat satu per satu bila hasilnya tidak sama, dan simpulkan syarat "
        "mana yang gagal dipenuhi",
        "Contoh: Contoh pertama menguji f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1,1) = 2,1 dan "
        "f(0,9) = 1,9 sehingga limitnya 2 tetapi f(1) tidak terdefinisi dan syarat pertama gagal; "
        "contoh kedua menguji g(x) = x² di a = 2 untuk fungsi yang memenuhi ketiganya karena g(2) = 4 "
        "dan limitnya juga 4. Latihan: tentukan titik ketakkontinuan f(x) = (x² − 1)/(x − 1) dan "
        "jenisnya.",
        "Pengujian dikerjakan sampai keputusan kontinu atau tidak kontinu diperoleh beserta syarat "
        "yang gagal, sedangkan pembuktian kekontinuan langsung dari definisi epsilon-delta tidak "
        "diulang. Fungsi yang diuji adalah fungsi satu peubah real bernilai real, dan penentuan "
        "domain keabsahan tempat fungsi semacam itu terdefinisi tidak dibahas di sini karena tuntas "
        "di: Buku 01 Bab 7.",
        "Limit dua sisi yang menjadi bahan syarat kedua diperoleh dari limit kiri dan limit kanan "
        "yang ditetapkan pada Bab 3 buku ini, sedangkan penentuan domain alami sebuah fungsi dari "
        "penyebut dan akarnya dijelaskan di Buku 01 Bab 11",
        "Menghitung limitnya lebih dulu tanpa memeriksa apakah nilai fungsinya di titik itu "
        "terdefinisi; menganggap kekontinuan di satu titik sebagai kekontinuan pada seluruh selang; "
        "menyamakan keberadaan limit dengan kekontinuan padahal syarat ketiganya bisa gagal",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan.",
    ),
    s(
        "Diskontinuitas terhapuskan dan pengisian lubang pada kurva",
        "Mengenali kecacatan yang masih dapat diperbaiki, yaitu lubang pada kurva yang timbul dari "
        "faktor sekutu, lalu menunjukkan cara mengisinya agar fungsinya menjadi kontinu di titik itu",
        [
            "Ciri aljabar lubang pada fungsi pecahan",
            "Koordinat titik yang hilang",
            "Pengisian nilai fungsi agar syarat terakhir terpenuhi",
            "Perubahan bentuk kurva sesudah pengisian itu",
        ],
        "Diskontinuitas terhapuskan adalah kecacatan yang hilang begitu nilai fungsi di satu titik "
        "ditentukan ulang; lubang adalah titik yang koordinatnya muncul pada bentuk tersederhana "
        "tetapi tidak pada fungsi asal. lubang di x = a ditulis sebagai titik (a; L) dengan L adalah "
        "limit f(x) ketika x menuju a; fungsi hasil pengisian dinyatakan dengan syarat tambahan f(a) "
        "= L.",
        "Pertama sederhanakan fungsinya dengan membatalkan faktor sekutu, lalu hitung limit bentuk "
        "tersederhana itu di titik lubangnya, kemudian tetapkan nilai baru f(a) = L, selanjutnya uji "
        "ketiga syarat kekontinuan pada fungsi yang sudah diisi, dan simpulkan bahwa kecacatannya "
        "terhapus",
        "Contoh: Contoh pertama mengisi lubang f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1) = 2 "
        "sehingga fungsi barunya kontinu dan cocok dengan f(1,01) = 2,01 serta f(0,9) = 1,9; contoh "
        "kedua memakai h(x) = (x² − 4)/(x − 2) untuk lubang di x = 2 yang koordinatnya (2; 4) karena "
        "h(2,1) = 4,1 dan h(1,9) = 3,9. Latihan: tentukan nilai k agar f(x) = (x² − 4)/(x − 2) untuk "
        "x ≠ 2 dan f(2) = k kontinu di x = 2.",
        "Pengisian lubang dikerjakan sampai fungsi barunya kontinu di titik itu, sedangkan pembahasan "
        "apakah fungsi baru tersebut sama dengan fungsi asalnya di luar titik itu tidak dikerjakan. "
        "Pembatalan faktor sekutu hanya sah bila disertai syarat domain yang dicatat, dan pola "
        "faktorisasi yang dipakai untuk menemukan faktor sekutu itu tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 6.",
        "Bentuk 0/0 yang menjadi sumber lubang ini diselesaikan dengan teknik yang dibangun pada Bab "
        "5 buku ini, sedangkan titik lubang terhapuskan pada fungsi rasional dibahas tersendiri di "
        "Buku 01 Bab 21",
        "Mengisi lubang dengan nilai sembarang yang tidak sama dengan limitnya sehingga kecacatannya "
        "berpindah jenis; menyatakan fungsi hasil pengisian sama dengan fungsi asal di seluruh "
        "domain; membatalkan faktor sekutu tanpa menuliskan syarat domain yang menyertainya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan.",
    ),
    s(
        "Kekontinuan dari kiri dan dari kanan sebagai syarat terpisah",
        "Memisahkan kekontinuan menjadi dua arah sehingga pembaca dapat memutuskan fungsi yang hanya "
        "kontinu dari kiri atau hanya dari kanan pada sebuah titik, terutama di ujung domain",
        [
            "Pengertian kontinu kiri dan kontinu kanan",
            "Hubungan keduanya dengan kekontinuan dua sisi",
            "Penerapannya pada titik ujung domain",
            "Contoh fungsi yang memenuhi satu arah saja",
        ],
        "Kontinu dari kiri di a berarti limit kiri sama dengan f(a); kontinu dari kanan berarti limit "
        "kanan sama dengan f(a); titik ujung domain hanya dapat didekati dari satu arah. limit kiri "
        "dan limit kanan ditulis terpisah sebagai dua nilai; syarat kontinu kiri ditulis limit kiri = "
        "f(a); syarat kontinu dua sisi ditulis limit kiri = limit kanan = f(a).",
        "Pertama tentukan arah pendekatan yang tersedia di titik itu, lalu hitung limit dari arah "
        "kiri dan dari arah kanan secara terpisah, kemudian bandingkan masing-masing dengan f(a), "
        "selanjutnya uji apakah kedua kesamaan itu terpenuhi sekaligus, dan simpulkan fungsi itu "
        "kontinu kiri, kontinu kanan, atau kontinu dua sisi",
        "Contoh: Contoh pertama memakai fungsi yang bernilai x² untuk x < 1 dan 3 − x untuk x ≥ 1 di "
        "titik a = 1 dengan limit kiri 1, limit kanan 2, dan f(1) = 2 sehingga fungsi itu kontinu "
        "dari kanan saja; contoh kedua memeriksa f(0,9) = 0,81 dan f(1,1) = 1,9 untuk menunjukkan "
        "kedua sisinya mendekati nilai yang berbeda. Latihan: tentukan apakah f(x) = |x| kontinu di x "
        "= 0 beserta alasannya.",
        "Kedua arah diuji sampai keputusan diperoleh untuk satu titik, sedangkan penggabungan "
        "hasilnya menjadi domain kekontinuan sebuah fungsi tidak dikerjakan pada subbab ini. Nilai "
        "mutlak dan selang dipakai sebagai bahasa wilayah pendekatan, dan penafsiran nilai mutlak "
        "sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.",
        "Ketiga syarat yang dipecah menjadi dua arah ini adalah syarat yang sama dengan Subbab A di "
        "bab ini, sedangkan evaluasi fungsi sepotong tepat di titik percabangannya dijelaskan di Buku "
        "01 Bab 18",
        "Menyebut sebuah fungsi kontinu di titik ujung domain tanpa memeriksa arah pendekatan yang "
        "tersedia; memakai limit dua sisi pada titik yang hanya dapat didekati dari satu arah; "
        "menganggap kecocokan satu sisi saja sudah cukup untuk menyatakan kekontinuan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan.",
    ),
    s(
        "Klasifikasi kecacatan pada fungsi yang aturannya berubah",
        "Memberi penggolongan yang dapat dipakai atas kecacatan sebuah fungsi yang aturannya berubah "
        "di satu titik, sehingga pembaca dapat menyebut jenisnya dan bukan hanya menyatakan tidak "
        "kontinu",
        [
            "Dua keluarga besar kecacatan yaitu yang dapat dihapus dan yang tidak dapat dihapus",
            "Ciri pembedanya pada limit satu sisi",
            "Contoh dari fungsi bercabang",
            "Cara melaporkan jenisnya",
        ],
        "Kecacatan yang dapat dihapus adalah kegagalan syarat pertama atau ketiga ketika limitnya "
        "tetap ada; kecacatan yang tidak dapat dihapus adalah kegagalan syarat kedua karena kedua "
        "limit satu sisinya berbeda. jenis kecacatannya diputuskan dari pasangan limit satu sisi; "
        "keduanya ada dan sama menandakan lubang, keduanya ada dan berbeda menandakan loncatan, dan "
        "salah satunya tidak ada menandakan perilaku tanpa batas.",
        "Pertama tulis aturan tiap wilayah beserta syaratnya, lalu hitung limit kiri dan limit kanan "
        "di titik pergantian, kemudian bandingkan keduanya dengan nilai f(a), selanjutnya uji apakah "
        "limit dua sisinya ada, dan simpulkan jenis kecacatannya menurut hasil perbandingan itu",
        "Contoh: Contoh pertama menggolongkan f(x) = (x² − 4)/(x − 2) di a = 2 sebagai kecacatan yang "
        "dapat dihapus karena limitnya 4 sesuai f(2,1) = 4,1 dan f(1,9) = 3,9 tetapi f(2) tidak ada "
        "karena domain fungsinya mengecualikan x = 2; contoh kedua menggolongkan fungsi lantai di a = "
        "1 sebagai loncatan karena limit kirinya 0, limit kanannya 1, dan f(1) = 1. Latihan: tentukan "
        "titik ketakkontinuan f(x) = 1/(x² − 9).",
        "Penggolongan dikerjakan pada fungsi yang aturannya berubah di satu titik saja, tanpa "
        "pendaftaran seluruh jenis kecacatan yang mungkin muncul pada fungsi sembarang. Notasi kurung "
        "kurawal dan aturan per wilayah diterima sebagai bahan baca yang sudah dikenal, dan cara "
        "membaca notasi itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 18.",
        "Pemisahan kekontinuan menjadi dua arah yang menjadi alat penggolongan ini dibangun di Subbab "
        "C di bab ini, sedangkan perbedaan antara lubang dan penyebut yang nol tanpa faktor sekutu "
        "dijelaskan di Buku 01 Bab 21",
        "Menyatakan sebuah fungsi tidak kontinu tanpa menyebut jenis kecacatannya sehingga "
        "informasinya tidak dapat dipakai; menggolongkan lubang sebagai loncatan karena keduanya "
        "sama-sama tampak terputus pada gambar; memeriksa nilai fungsi saja tanpa menghitung kedua "
        "limit satu sisinya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan.",
    ),
    s(
        "Kasus batas: fungsi Thomae dan kekontinuan di titik irasional",
        "Menguji seluruh pengertian kekontinuan pada satu fungsi yang perilakunya berlawanan dengan "
        "intuisi, yaitu kontinu di setiap titik irasional dan terputus di setiap titik rasional",
        [
            "Aturan fungsi Thomae pada pecahan bentuk paling sederhana",
            "Nilainya di titik rasional dan di titik irasional",
            "Alasan kekontinuannya di titik irasional",
            "Sebab kegagalannya di titik rasional",
        ],
        "Fungsi Thomae bernilai satu dibagi q pada x = p/q yang sudah paling sederhana dan bernilai 0 "
        "pada x irasional; bentuk paling sederhana berarti p dan q tidak punya faktor sekutu. "
        "aturannya ditulis f(x) = 1/q untuk x = p/q paling sederhana dan f(x) = 0 untuk x irasional; "
        "nilai di bilangan bulat ditulis f(n) = 1 karena penyebutnya tinggal q = 1.",
        "Pertama sederhanakan pecahan yang menjadi masukan, lalu tetapkan penyebut q dari bentuk "
        "paling sederhananya, kemudian hitung f(x) = 1/q untuk masukan rasional dan f(x) = 0 untuk "
        "masukan irasional, selanjutnya uji nilai di sekitar titik yang diperiksa, dan simpulkan "
        "perilakunya dari mengecilnya nilai yang mungkin",
        "Contoh: Contoh pertama menghitung f(3/4) = 0,25 dan f(7/12) = 0,08333333 untuk masukan "
        "rasional, lalu f(2/4) = 0,5 karena pecahan itu wajib disederhanakan lebih dulu menjadi 1/2; "
        "contoh kedua membandingkan f(9/3) = 1 karena penyebutnya tinggal satu dengan nilai 0 yang "
        "berlaku untuk masukan irasional misalnya pada 1 dibagi √2 yang hampiran desimalnya "
        "0,70710678. Latihan: jelaskan mengapa f(x) = 1/(x − 1) tidak dapat dibuat kontinu di x = 1 "
        "dengan menetapkan satu nilai.",
        "Kasus ini dikerjakan sampai pembaca dapat menjelaskan alasan kedua perilaku itu dengan "
        "bahasa lingkungan dan epsilon, tanpa penulisan bukti epsilon-delta yang lengkap. "
        "Penyederhanaan pecahan ke bentuk paling sederhana dianggap sudah dapat dilakukan, dan teknik "
        "penyederhanaannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.",
        "Bahasa lingkungan dan epsilon yang dipakai untuk menjelaskan perilaku fungsi ini adalah "
        "bahasa yang ditetapkan pada Bab 2 buku ini, sedangkan kerapatan bilangan rasional di antara "
        "bilangan real dijelaskan di Buku 39 Bab 2",
        "Menghitung nilai fungsi Thomae dari pecahan yang belum disederhanakan sehingga penyebutnya "
        "keliru; mengira fungsi yang terputus di banyak titik tidak mungkin kontinu di titik mana "
        "pun; menyamakan nilai 0 di titik irasional dengan ketiadaan nilai fungsi di titik itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan.",
    ),
)
