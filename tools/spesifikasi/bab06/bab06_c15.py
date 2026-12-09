# -*- coding: utf-8 -*-
"""bab06_c15.py — Bab 15 Buku 06: Keluarga Kurva dan Pengaruh Parameter."""

from _umum import bab, s

BAB = bab(
    "Keluarga Kurva dan Pengaruh Parameter",
    "Bab ini memandang satu rumus sebagai keluarga kurva, yaitu kumpulan kurva yang bentuknya berubah "
    "ketika satu bilangan tetap di dalam rumusnya diubah. Pertanyaannya bukan lagi \u201cbagaimana "
    "bentuk kurva ini\u201d, melainkan \u201cbagaimana bentuknya berubah ketika parameternya berubah, "
    "dan pada nilai berapa perubahannya terjadi\u201d.",
    s(
        "Keluarga kurva dan peran parameter",
        "Pembaca mampu membedakan peubah dari parameter pada satu rumus, lalu menjelaskan bahwa satu "
        "rumus dengan parameter berbeda menghasilkan kurva yang berbeda.",
        [
            "Pembedaan peubah x dari parameter a pada rumus y = x³ + ax",
            "Pengertian keluarga kurva sebagai kumpulan kurva dengan satu rumus",
            "Contoh tiga anggota keluarga y = x³ + ax untuk a = −3, 0, dan 3",
        ],
        "Parameter adalah bilangan tetap di dalam rumus yang nilainya dapat dipilih, berbeda dari peubah "
        "x yang berubah sepanjang sumbu mendatar. Keluarga kurva adalah himpunan semua kurva yang "
        "diperoleh ketika parameter itu menjelajahi nilai yang mungkin.",
        "Pertama tandai mana yang peubah dan mana yang parameter, lalu pilih beberapa nilai parameter, "
        "kemudian gambar anggotanya pada satu bidang untuk melihat perubahannya, misalnya "
        "y = x³ + ax berubah dari berlekuk menjadi landai ketika a bergerak dari negatif ke positif.",
        "Contoh: y = x³ − 3x mempunyai dua titik stasioner, y = x³ tidak mempunyai titik stasioner, dan "
        "y = x³ + 3x naik tegas. Latihan: gambar anggota keluarga y = x³ + ax untuk a = −1, 0, dan 1.",
        "Pembahasan berbatas pada keluarga dengan satu parameter; keluarga dua parameter diperlakukan "
        "sebagai gabungan dua kajian satu parameter dan tidak dibahas di sini.",
        "Subbab ini memakai turunan polinomial Buku 04 Bab 2 dan menjadi bahan Subbab B sampai E.",
        "Menganggap parameter sebagai peubah lalu menurunkan terhadap parameter, sehingga titik "
        "stasioner yang diperoleh tidak berarti apa pun bagi bentuk kurva.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 keluarga "
        "fungsi dan peran parameter.",
    ),
    s(
        "Nilai parameter kritis yang mengubah bentuk kurva",
        "Pembaca mampu menentukan nilai parameter yang membuat bentuk kurva berubah, yaitu nilai yang "
        "membuat titik stasioner berimpit atau hilang.",
        [
            "Penurunan y = x³ + ax terhadap x yang memberi titik stasioner bergantung a",
            "Penetapan a = 0 sebagai nilai kritis tempat dua titik stasioner berimpit",
            "Peta tiga bentuk: dua ekstrem, satu titik landai, dan naik tegas",
        ],
        "Nilai parameter kritis adalah nilai parameter yang membuat sifat kualitatif kurva berubah. Pada "
        "keluarga y = x³ + ax nilai itu a = 0, yaitu saat f′(x) = 3x² + a berhenti mempunyai dua akar "
        "berbeda.",
        "Pertama turunkan terhadap x sambil memperlakukan parameter sebagai tetapan, lalu selesaikan "
        "f′(x) = 0 dan periksa syarat keberadaan akarnya, kemudian tetapkan nilai parameter yang "
        "mengubah jumlah akar, misalnya 3x² + a = 0 berakar dua bila a < 0 dan tidak berakar bila a > 0.",
        "Contoh: untuk a = −3 titik stasionernya x = ±1, untuk a = 0 hanya x = 0 yang sekaligus titik "
        "landai, dan untuk a = 3 tidak ada titik stasioner sama sekali. Latihan: tentukan nilai "
        "parameter kritis keluarga y = x⁴ + ax².",
        "Pembahasan berhenti pada keluarga kubik dan kuartik sederhana; penentuan nilai kritis pada "
        "keluarga berderajat lebih tinggi memerlukan alat hitung dan diserahkan ke Bab 17.",
        "Subbab ini melanjutkan Subbab A dan menjadi bahan peta bentuk pada Subbab C.",
        "Menyimpulkan bentuk kurva hanya dari satu anggota keluarga, sehingga kekayaan bentuk keluarga "
        "itu tidak pernah terlihat.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 pengaruh parameter pada jumlah "
        "titik kritis.",
    ),
    s(
        "Pengaruh parameter pada letak dan tinggi puncak",
        "Pembaca mampu membedakan parameter yang menggeser letak puncak dari parameter yang hanya "
        "mengubah tingginya.",
        [
            "Keluarga y = a x/(x² + 1) yang puncaknya bergeser ketika a berubah",
            "Keluarga y = x e^{−x} + a yang tingginya bergeser tanpa mengubah bentuk",
            "Pembedaan dua jenis pengaruh: pergeseran bentuk dan pergeseran tegak",
        ],
        "Parameter dapat bekerja dengan dua cara. Cara pertama mengubah bentuk sehingga letak puncak "
        "ikut bergeser, dan cara kedua hanya menambah tetapan sehingga bentuknya tetap dan seluruh kurva "
        "naik atau turun.",
        "Pertama turunkan fungsi terhadap x dengan parameter sebagai tetapan, lalu periksa apakah letak "
        "titik stasioner bergantung pada parameter, kemudian bandingkan dengan keluarga yang hanya "
        "mengalami penambahan tetapan, misalnya x e^{−x} + a tetap berpuncak di x = 1.",
        "Contoh: y = a x/(x² + 1) berpuncak di x = 1 dengan tinggi a/2, sedangkan y = x e^{−x} + a "
        "berpuncak tetap di x = 1 dengan tinggi 1/e + a. Latihan: tentukan letak puncak keluarga "
        "y = a x e^{−x} beserta pengaruh a.",
        "Pembahasan berbatas pada keluarga dengan satu puncak; keluarga yang puncaknya berganti jumlah "
        "telah dibahas pada Subbab B, dan penggambarannya memakai Bab 14.",
        "Subbab ini memakai aturan hasil bagi Buku 04 Bab 5 dan melengkapi Subbab B.",
        "Menganggap penambahan tetapan menggeser puncak ke kanan atau ke kiri, padahal seluruh kurva "
        "hanya bergeser naik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 keluarga kurva dengan "
        "parameter pengali.",
    ),
    s(
        "Membaca parameter dari ciri kurva",
        "Pembaca mampu menaksir nilai parameter dari ciri kurva yang diberikan, misalnya dari tinggi "
        "puncak atau letak asimtot, lalu memeriksa taksirannya.",
        [
            "Penaksiran parameter dari tinggi puncak yang terbaca pada gambar",
            "Penaksiran parameter dari jarak dua titik stasioner",
            "Pemeriksaan taksiran dengan menghitung ulang titik stasionernya",
        ],
        "Membaca parameter adalah pekerjaan kebalikan: ciri kurva diketahui dan nilai parameter dicari. "
        "Caranya memakai hubungan antara ciri itu dan parameter yang telah diturunkan pada subbab "
        "sebelumnya.",
        "Pertama catat ciri yang terbaca, lalu pakai rumus ciri itu dalam parameter, kemudian selesaikan "
        "persamaan untuk parameternya, misalnya tinggi puncak a/2 sama dengan 2 memberi a = 4.",
        "Contoh: kurva keluarga a x/(x² + 1) yang berpuncak setinggi 2 memberi a = 4, dan keluarga "
        "x³ + ax yang titik stasionernya berjarak 4 memberi a = −12. Latihan: tentukan a bila keluarga "
        "x³ + ax mempunyai titik stasioner di x = 2.",
        "Pembacaan ini hanya memakai satu ciri; bila dua ciri memberi nilai parameter berbeda, berarti "
        "kurvanya bukan anggota keluarga itu, dan pemeriksaan semacam itu dibahas pada Subbab E.",
        "Subbab ini memakai Subbab B dan C secara terbalik dan menyiapkan pemeriksaan pada Bab 19.",
        "Menaksir parameter dari tinggi puncak pada gambar berskala tidak seragam, sehingga nilainya "
        "menyimpang jauh dari yang sebenarnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 "
        "penentuan parameter dari ciri grafik.",
    ),
    s(
        "Kasus batas: parameter yang mengubah jenis asimtot",
        "Pembaca mampu menentukan nilai parameter yang mengubah jenis asimtot fungsi rasional, misalnya "
        "dari asimtot datar menjadi asimtot miring.",
        [
            "Keluarga (x² + a)/(x − 1) yang berasimtot miring untuk semua a",
            "Keluarga (ax² + 1)/(x² + 1) yang berasimtot datar dengan tinggi bergantung a",
            "Nilai parameter yang membuat asimtot tegak berpindah letak",
        ],
        "Jenis asimtot ditentukan oleh selisih derajat pembilang dan penyebut. Parameter yang mengubah "
        "salah satu derajat, atau yang membuat penyebut berakar baru, dapat memindahkan atau mengubah "
        "jenis asimtotnya.",
        "Pertama bandingkan derajat pembilang dan penyebut dalam parameter, lalu periksa akar penyebut, "
        "kemudian tetapkan jenis dan letak asimtotnya, misalnya (ax² + 1)/(x² + 1) selalu berasimtot "
        "datar y = a.",
        "Contoh: (ax² + 1)/(x² + 1) mempunyai asimtot datar y = a untuk setiap a, sedangkan "
        "(x² + a)/(x − 1) selalu berasimtot miring y = x + 1 dan berasimtot tegak x = 1. Latihan: "
        "tentukan nilai a yang membuat (x + a)/(x² − 4) mempunyai asimtot tegak baru.",
        "Pembahasan berbatas pada keluarga rasional dengan satu parameter; perubahan jenis asimtot pada "
        "fungsi transenden tidak dibahas karena jenis asimtotnya sudah tetap, seperti pada Bab 13.",
        "Subbab ini menutup Bab 15 dan menyatukan Bab 6, Bab 7, dan Bab 14 dalam bentuk berparameter.",
        "Menganggap asimtot datar tetap di y = 0 untuk semua nilai parameter, sehingga tinggi asimtot "
        "pada gambar salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 jenis asimtot fungsi rasional "
        "berparameter.",
    ),
)
