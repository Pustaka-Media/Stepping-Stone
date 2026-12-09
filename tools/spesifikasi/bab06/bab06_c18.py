# -*- coding: utf-8 -*-
"""bab06_c18.py — Bab 18 Buku 06: Kasus Batas dan Kesalahan Umum Analisis Kualitatif."""

from _umum import bab, s

BAB = bab(
    "Kasus Batas dan Kesalahan Umum Analisis Kualitatif",
    "Bab ini mengumpulkan kesalahan yang paling sering muncul ketika bentuk kurva dibaca tanpa "
    "hitungan. Setiap kesalahan dibahas sebagai kebiasaan kerja yang dapat diperbaiki, bukan sebagai "
    "kecelakaan, sehingga pembaca memperoleh daftar kecurigaan yang dipakai sebelum gambar dianggap "
    "selesai.",
    s(
        "Peta kesalahan umum dan sumbernya",
        "Pembaca mampu memetakan kesalahan analisis kualitatif ke sumbernya, yaitu salah membaca "
        "domain, salah menurunkan, atau salah menyimpulkan.",
        [
            "Tiga sumber kesalahan: domain, penurunan, dan penyimpulan",
            "Gejala setiap sumber kesalahan pada sketsa akhir",
            "Contoh kesalahan yang tampak sama tetapi bersumber berbeda",
        ],
        "Sumber kesalahan adalah tahap tempat kesalahan itu bermula. Kesalahan domain membuat sebagian "
        "kurva digambar di tempat yang tidak sah, kesalahan penurunan membuat tanda turunan salah, dan "
        "kesalahan penyimpulan membuat ciri yang benar ditafsirkan berlebihan.",
        "Pertama kenali gejalanya pada gambar, lalu lacak ke tahap yang menghasilkannya, kemudian "
        "perbaiki pada tahap itu, misalnya cabang kurva di daerah terlarang menunjukkan kesalahan domain, "
        "bukan kesalahan penggambaran.",
        "Contoh: kurva yang naik di tempat yang seharusnya turun berasal dari kesalahan penurunan, "
        "sedangkan kurva yang benar tetapi disimpulkan salah berasal dari kesalahan penyimpulan. Latihan: "
        "tentukan sumber kesalahan pada sebuah sketsa yang memuat cabang di daerah terlarang.",
        "Pembahasan hanya memetakan kesalahan pada tingkat analisis kualitatif; kesalahan pada aturan "
        "diferensiasi itu sendiri sudah dibahas pada Buku 04 Bab 17.",
        "Subbab ini merangkum Bab 1 sampai Bab 17 dan menjadi peta bagi Subbab B sampai G.",
        "Memperbaiki gambar tanpa melacak sumber kesalahannya, sehingga kesalahan yang sama muncul lagi "
        "pada soal berikutnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 daftar "
        "kekeliruan lazim pada penggambaran kurva.",
    ),
    s(
        "Kesalahan tanda pada tabel dan cara menemukannya",
        "Pembaca mampu menemukan kesalahan tanda pada tabel dengan menguji satu titik pada setiap "
        "selang, lalu memperbaiki tabelnya.",
        [
            "Uji titik pada setiap selang sebagai pemeriksaan tanda",
            "Perbedaan tanda f dan tanda f′ yang sering tertukar",
            "Contoh tabel yang tampak rapi tetapi memuat dua tanda keliru",
        ],
        "Kesalahan tanda adalah kekeliruan menuliskan tanda positif atau negatif pada satu selang. "
        "Kesalahan ini paling sering terjadi karena tanda dari selang sebelumnya disalin tanpa "
        "pemeriksaan.",
        "Pertama pilih satu titik uji di dalam setiap selang, lalu hitung tanda f, f′, dan f″ di titik "
        "itu, kemudian bandingkan dengan tabel yang sudah ditulis, misalnya uji x = 2 pada "
        "f(x) = (x + 1)/(x − 1) memberi f′ < 0 dan f″ > 0.",
        "Contoh: tabel untuk f(x) = (x + 1)/(x − 1) yang menulis f′ positif pada (1, ∞) keliru, karena "
        "f′(2) = −2 < 0. Latihan: periksa tabel f(x) = (x² + 1)/(x − 1) dengan menguji satu titik per "
        "selang.",
        "Pemeriksaan ini hanya memakai titik uji, bukan pembuktian; jaminan bahwa tanda tetap pada satu "
        "selang berasal dari sifat faktor-faktornya seperti pada Bab 2 Subbab C.",
        "Subbab ini memakai tabel tanda Bab 14 Subbab B dan menjadi bahan koreksi Subbab C sampai E.",
        "Mempercayai tabel yang dibuat sekali tanpa uji titik, sehingga satu tanda keliru menjalar ke "
        "seluruh gambar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pemeriksaan tanda dengan uji "
        "titik.",
    ),
    s(
        "Memperlakukan asimtot sebagai titik potong atau sebaliknya",
        "Pembaca mampu membedakan tiga garis bantu pada sketsa, yaitu asimtot tegak, asimtot datar atau "
        "miring, dan titik potong sumbu, lalu menempatkannya dengan benar.",
        [
            "Asimtot tegak sebagai garis yang tidak pernah dipotong kurva",
            "Asimtot datar yang boleh dipotong kurva",
            "Contoh sketsa yang memuat asimtot tegak, asimtot miring, dan dua titik potong sekaligus",
        ],
        "Asimtot tegak adalah garis yang tidak pernah dipotong kurva karena di titik itu fungsi tidak "
        "terdefinisi, sedangkan asimtot datar atau miring hanya didekati dan boleh dipotong berkali-kali. "
        "Titik potong sumbu adalah titik tempat kurva melewati sumbu x atau sumbu y.",
        "Pertama gambar semua garis bantu sebagai garis putus-putus, lalu gambar kurva yang tidak "
        "menyentuh asimtot tegak, kemudian periksa titik potongnya terhadap sumbu, misalnya "
        "f(x) = (x² + 1)/(x − 1) memotong sumbu y di (0; −1).",
        "Contoh: f(x) = (x² + 1)/(x − 1) mempunyai asimtot tegak x = 1 yang tidak dipotong, asimtot "
        "miring y = x + 1 yang dipotong di sekitar x = −2, dan titik potong sumbu y di (0; −1). Latihan: "
        "gambar tiga jenis garis bantu itu untuk f(x) = x/(x² − 4).",
        "Pembahasan memakai definisi asimtot yang sudah ditetapkan pada Bab 6, Bab 7, dan Bab 8; "
        "perbedaannya di sini hanya pada penempatan gambarnya.",
        "Subbab ini memakai Bab 7 Subbab D dan Bab 14 Subbab D untuk pemeriksaan gambar akhir.",
        "Menggambar asimtot tegak sebagai garis yang dipotong kurva, sehingga fungsi tampak terdefinisi "
        "di titik terlarang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 penempatan garis bantu pada "
        "sketsa.",
    ),
    s(
        "Menambahkan titik belok dari f″ = 0",
        "Pembaca mampu memeriksa calon titik belok dengan syarat perpindahan tanda, lalu membuang calon "
        "yang ternyata bukan titik belok.",
        [
            "Syarat perpindahan tanda sebagai penentu titik belok",
            "Contoh f(x) = x⁴ yang f″ = 0 di nol tetapi bukan titik belok",
            "Pemeriksaan melalui nilai f″ di dua titik di sekitar calon",
        ],
        "Calon titik belok adalah titik dengan f″ = 0 atau f″ tidak terdefinisi. Calon itu baru menjadi "
        "titik belok bila tanda f″ di kiri dan kanannya berbeda.",
        "Pertama kumpulkan calon dari f″ = 0 atau f″ tak terdefinisi, lalu uji tanda f″ di dua titik di "
        "sekitar calon, kemudian tetapkan titik belok hanya bila tandanya berbeda, misalnya f(x) = x⁴ "
        "memberi f″ = 12x² yang positif di kedua sisi nol.",
        "Contoh: f(x) = x³ mempunyai titik belok di (0, 0) karena f″ = 6x berganti tanda, sedangkan "
        "f(x) = x⁴ tidak mempunyai titik belok walaupun f″ = 0 di nol. Latihan: periksa calon titik belok "
        "f(x) = x⁵ − x.",
        "Pembacaan pangkat faktor pada f″ sudah dibahas pada Bab 12 Subbab C; di sini yang ditambahkan "
        "adalah kebiasaan memeriksa sebelum menuliskan titik belok pada gambar.",
        "Subbab ini memakai Bab 4 Subbab B dan Bab 12 Subbab C sebagai dasar pemeriksaan.",
        "Menuliskan titik belok setiap kali f″ = 0, sehingga fungsi seperti x⁴ dilaporkan berbelok di "
        "titik yang sebenarnya hanya landai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 syarat "
        "titik belok.",
    ),
    s(
        "Mengabaikan domain dan titik terlarang",
        "Pembaca mampu menunjukkan akibat pengabaian domain pada gambar, lalu menyusun pemeriksaan domain "
        "sebagai langkah pertama yang tidak boleh dilewati.",
        [
            "Contoh ln x yang digambar untuk x negatif karena domain dilupakan",
            "Contoh penyederhanaan yang menghapus titik terlarang",
            "Pemeriksaan domain sebagai langkah nol pada daftar periksa",
        ],
        "Pengabaian domain adalah kebiasaan menurunkan dan menggambar fungsi sebelum menetapkan "
        "domainnya. Akibatnya cabang kurva muncul di daerah yang tidak sah, atau titik terlarang hilang "
        "setelah penyederhanaan.",
        "Pertama tetapkan domain sebelum apa pun, lalu tandai titik terlarang dan titik ujung, kemudian "
        "baru turunkan dan gambar, misalnya ln x hanya digambar untuk x > 0 walaupun perangkat dapat "
        "menampilkan nilai untuk x negatif pada beberapa modus.",
        "Contoh: menyederhanakan (x² − 1)/(x − 1) menjadi x + 1 menghapus titik terlarang x = 1, dan "
        "menggambar ln x untuk x < 0 menghasilkan cabang yang tidak sah. Latihan: tentukan domain dan "
        "titik terlarang f(x) = ln(x² − 4)/(x − 3).",
        "Pembahasan tidak mengulang penetapan domain fungsi dasar yang sudah dibahas pada Buku 01 Bab 12 "
        "dan Buku 04 Bab 8; penekanannya pada kebiasaan kerja.",
        "Subbab ini memakai Bab 1 Subbab C dan Bab 8 Subbab E, dan menjadi langkah nol pada Subbab G.",
        "Menyederhanakan fungsi lebih dahulu lalu menetapkan domain dari bentuk sederhananya, sehingga "
        "titik terlarang yang sebenarnya hilang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 pemeriksaan domain sebelum "
        "analisis bentuk.",
    ),
    s(
        "Menyimpulkan dari gambar, bukan dari hitungan",
        "Pembaca mampu menjelaskan mengapa gambar tidak dapat menjadi bukti, lalu menyusun cara "
        "menyimpulkan yang selalu merujuk pada limit atau turunan.",
        [
            "Contoh ciri yang tampak pada gambar tetapi tidak dapat dibuktikan dari rumus",
            "Kalimat kesimpulan yang merujuk limit dan turunan sebagai ganti rujukan gambar",
            "Pemeriksaan apakah setiap ciri pada gambar berasal dari satu hitungan",
        ],
        "Menyimpulkan dari gambar berarti mengambil kesimpulan berdasarkan tampilan visual tanpa "
        "hitungan pendukung. Cara yang sah adalah menyimpulkan dari limit untuk perilaku ujung dan dari "
        "tanda turunan untuk arah serta kecekungan.",
        "Pertama daftar semua ciri yang diklaim, lalu lacak setiap ciri ke hitungan yang mendukungnya, "
        "kemudian buang ciri yang tidak dapat dilacak, misalnya klaim maksimum global harus didukung "
        "perbandingan nilai, bukan tampilan puncak tertinggi.",
        "Contoh: klaim bahwa f(x) = x³ − 3x mempunyai maksimum global tidak dapat didukung karena limit "
        "ujungnya tak hingga, walaupun gambarnya tampak terbatas pada jendela sempit. Latihan: periksa "
        "lima klaim pada sketsa Anda dan lacak masing-masing ke hitungan.",
        "Pembahasan tidak membahas perangkat lunak tertentu; kaidahnya berlaku untuk gambar tangan "
        "maupun gambar perangkat, seperti pada Bab 17 Subbab F.",
        "Subbab ini memakai Bab 17 Subbab F dan menjadi bahan daftar periksa Subbab G.",
        "Menyimpulkan fungsi terbatas karena gambarnya muat di jendela, padahal jendela hanya memotong "
        "sebagian grafik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), Bab 1 catatan bahwa grafik bukan bukti.",
    ),
    s(
        "Daftar periksa akhir dan latihan menemukan kesalahan",
        "Pembaca mampu menjalankan daftar periksa tujuh butir sebelum sketsa dinyatakan selesai, lalu "
        "memakai daftar itu untuk menemukan kesalahan pada sketsa orang lain.",
        [
            "Tujuh butir periksa: domain, titik potong, tanda f′, tanda f″, asimtot, kejauhan, dan rujukan hitungan",
            "Latihan menemukan kesalahan pada sketsa yang sengaja dibuat salah",
            "Pencatatan kesalahan yang paling sering muncul pada pekerjaan sendiri",
        ],
        "Daftar periksa akhir adalah rangkaian tujuh pertanyaan yang dijawab sebelum gambar diserahkan. "
        "Setiap butir merujuk satu tahap analisis yang sudah dibahas pada bab sebelumnya.",
        "Pertama jawab tujuh butir itu secara tertulis, lalu cocokkan setiap jawaban dengan gambar, "
        "kemudian perbaiki ketidakcocokan yang ditemukan, misalnya butir kejauhan menuntut pernyataan "
        "limit di kedua ujung.",
        "Contoh: sketsa f(x) = x e^{−x} lolos daftar periksa bila menyebut domain seluruh bilangan, titik "
        "potong di (0, 0), puncak di x = 1, titik belok di x = 2, dan limit nol di kedua ujung. Latihan: "
        "temukan tiga kesalahan pada sketsa yang memuat cabang di daerah terlarang dan titik belok di "
        "x = 0 untuk x⁴.",
        "Pembahasan berbatas pada sketsa fungsi satu peubah; daftar periksa untuk kajian multivariabel "
        "tidak termasuk cakupan buku ini.",
        "Subbab ini menutup Bab 18 dan menjadi bekal pemeriksaan pada Bab 20.",
        "Menjalankan daftar periksa secara lisan tanpa menuliskan jawaban, sehingga butir yang terlewat "
        "tidak pernah ketahuan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 daftar "
        "periksa penggambaran kurva.",
    ),
)
