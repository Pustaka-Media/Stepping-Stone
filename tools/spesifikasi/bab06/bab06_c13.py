# -*- coding: utf-8 -*-
"""bab06_c13.py — Bab 13 Buku 06: Perbandingan Pertumbuhan dan Dominasi di Kejauhan."""

from _umum import bab, s

BAB = bab(
    "Perbandingan Pertumbuhan dan Dominasi di Kejauhan",
    "Bab ini menetapkan suku mana yang menentukan bentuk kurva ketika x membesar tanpa batas. "
    "Kesimpulannya menjadi dasar penentuan asimtot datar pada fungsi transenden, penggambaran kurva "
    "campuran, dan pembacaan laju pertumbuhan pada model terapan.",
    s(
        "Hierarki pertumbuhan: logaritma, pangkat, dan eksponen",
        "Pembaca mampu mengurutkan laju pertumbuhan logaritma, pangkat, dan eksponen, lalu memakainya "
        "untuk menebak bentuk kurva di kejauhan.",
        [
            "Pernyataan bahwa ln x tumbuh lebih lambat daripada x^p untuk setiap p > 0",
            "Pernyataan bahwa x^p tumbuh lebih lambat daripada e^x",
            "Contoh kurva ln x, x, dan e^x yang digambar pada satu bidang",
        ],
        "Hierarki pertumbuhan adalah urutan laju pertumbuhan fungsi di kejauhan, yaitu logaritma "
        "paling lambat, kemudian pangkat positif, lalu eksponensial paling cepat. Urutan ini berlaku "
        "untuk semua pangkat positif berapa pun kecilnya.",
        "Pertama bandingkan kedua fungsi dengan menulis nisbahnya, lalu hitung limit nisbah di tak "
        "hingga, kemudian simpulkan yang lebih cepat bila limitnya tak hingga, misalnya ln x / x menuju "
        "nol sehingga ln x tumbuh lebih lambat daripada x.",
        "Contoh: pada x = 1000, ln x ≈ 6,91, x = 1000, dan e^x melebihi 10^434, sehingga e^x jauh "
        "mendominasi. Latihan: urutkan laju pertumbuhan √x, x³, dan ln x di kejauhan.",
        "Pembahasan berbatas pada perbandingan kualitatif; pembuktian limit nisbah secara formal "
        "memakai aturan L'Hôpital yang sudah dibahas pada Buku 03 Bab 14 dan tidak diulang.",
        "Subbab ini memakai limit di tak hingga Bab 6 dan menjadi bahan Subbab B sampai E.",
        "Menyimpulkan x³ tumbuh lebih cepat daripada e^{0,001x} karena pangkatnya besar, padahal "
        "eksponensial akhirnya selalu menang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.4 "
        "hierarki laju pertumbuhan.",
    ),
    s(
        "Menentukan suku dominan fungsi campuran",
        "Pembaca mampu menentukan suku dominan fungsi campuran, lalu menggambar kurvanya di kejauhan "
        "dengan hanya memakai suku itu.",
        [
            "Pemilihan suku dominan pada penjumlahan fungsi berbeda keluarga",
            "Pengaruh suku tak dominan yang hanya menggeser kurva sedikit",
            "Contoh f(x) = x + ln x yang berbentuk hampir seperti x di kejauhan",
        ],
        "Suku dominan adalah suku yang nilainya paling besar ketika x membesar, sehingga menentukan "
        "bentuk kurva di kejauhan. Suku lain hanya memberi koreksi kecil yang mengecil nisbahnya.",
        "Pertama uraikan fungsi menjadi jumlah suku, lalu bandingkan laju pertumbuhannya, kemudian "
        "pilih suku tercepat sebagai penentu bentuk, misalnya f(x) = x + ln x didominasi suku x "
        "sehingga mendekati garis y = x.",
        "Contoh: f(x) = x + ln x berbentuk hampir seperti y = x dengan selisih ln x yang tumbuh sangat "
        "lambat, sedangkan f(x) = e^x + x² berbentuk hampir seperti e^x. Latihan: tentukan suku dominan "
        "f(x) = √x + ln x dan bentuk kurvanya di kejauhan.",
        "Pembahasan hanya menyebut bentuk kualitatif; selisih terhadap garis pendekat tidak dihitung "
        "secara rinci, karena itu bagian dari pembahasan asimtot miring Bab 7.",
        "Subbab ini melengkapi Bab 6 tentang asimtot datar dan menambah bahan gambar Bab 14.",
        "Memilih suku dengan koefisien terbesar sebagai suku dominan, padahal yang menentukan adalah "
        "laju pertumbuhan, bukan koefisien.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 suku dominan fungsi "
        "campuran.",
    ),
    s(
        "Asimtot datar fungsi transenden",
        "Pembaca mampu menentukan asimtot datar fungsi transenden dan fungsi campuran, termasuk yang "
        "hanya mempunyai asimtot datar di satu sisi.",
        [
            "Asimtot datar e^{−x} di y = 0 hanya pada satu arah",
            "Asimtot datar x e^{−x} di y = 0 di kedua arah",
            "Contoh ln x / x yang menuju nol sehingga bergaris bantu y = 0",
        ],
        "Asimtot datar fungsi transenden adalah garis mendatar yang didekati kurva di kejauhan. "
        "Berbeda dari fungsi rasional, asimtotnya dapat muncul hanya pada satu arah, dan penetapannya "
        "memakai hierarki pertumbuhan.",
        "Pertama tentukan suku dominan pembilang dan penyebut, lalu bandingkan lajunya, kemudian "
        "tetapkan garis mendatarnya, misalnya e^{−x} menuju nol ketika x → ∞ tetapi tak hingga ketika "
        "x → −∞.",
        "Contoh: f(x) = e^{−x} mempunyai asimtot datar y = 0 hanya di kanan, sedangkan "
        "f(x) = x e^{−x} mempunyai asimtot datar y = 0 di kedua arah. Latihan: tentukan asimtot datar "
        "f(x) = (ln x)/x.",
        "Pembahasan tidak mengulang aturan derajat pada fungsi rasional yang sudah dibahas pada Bab 6; "
        "yang ditambahkan di sini adalah penerapannya pada fungsi transenden dan campuran.",
        "Subbab ini menerapkan Subbab A dan B pada penentuan asimtot datar.",
        "Menyimpulkan e^{−x} menuju nol di kedua arah, sehingga bagian kiri kurvanya digambar "
        "mendatar padahal menjulang ke atas.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 asimtot datar fungsi "
        "transenden.",
    ),
    s(
        "Membandingkan dua kandidat model dengan nisbah",
        "Pembaca mampu membandingkan dua kandidat model pertumbuhan dengan menghitung nisbahnya, lalu "
        "memilih model yang lebih sesuai dengan data di kejauhan.",
        [
            "Penyusunan nisbah dua model sebagai alat pembanding",
            "Pembacaan hasil nisbah: menuju nol, menuju tetapan, atau tak hingga",
            "Contoh model linear dan model eksponensial pada data pertumbuhan awal yang mirip",
        ],
        "Nisbah pembanding adalah hasil bagi dua kandidat model. Bila nisbahnya menuju nol, model "
        "penyebut tumbuh lebih cepat; bila menuju tetapan, keduanya sebanding; bila tak hingga, model "
        "pembilang yang lebih cepat.",
        "Pertama susun nisbah kedua model, lalu hitung limitnya di tak hingga, kemudian tafsirkan "
        "hasilnya sebagai urutan laju, misalnya nisbah 1000x terhadap e^{0,1x} menuju nol sehingga model "
        "eksponensial lebih cepat.",
        "Contoh: nisbah x² terhadap e^{0,1x} menuju nol sehingga model eksponensial akhirnya menang, "
        "walaupun pada x = 100 model pangkat masih bernilai 10.000 dan eksponensial sekitar 22.000. "
        "Latihan: bandingkan model 5x dan x ln x dengan nisbahnya.",
        "Pembahasan hanya pada perbandingan kualitatif; pencocokan model dengan data secara kuantitatif "
        "memakai alat hitung dan dibahas pada Bab 17.",
        "Subbab ini memakai Subbab A dan B untuk keperluan pemilihan model pada Bab 19.",
        "Memilih model hanya dari kecocokan pada data awal, padahal dua model dapat mirip di awal dan "
        "berbeda jauh di kejauhan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 3 perbandingan model "
        "pertumbuhan pada data terbatas.",
    ),
    s(
        "Kasus batas: fungsi yang tampak memiliki asimtot datar tetapi memotongnya",
        "Pembaca mampu menunjukkan fungsi yang mendekati garis mendatar tetapi memotongnya berkali-kali, "
        "lalu menjelaskan bahwa asimtot tidak berarti kurva tidak menyentuh garis itu.",
        [
            "Contoh f(x) = 1 + (sin x)/x yang memotong y = 1 berkali-kali",
            "Definisi asimtot yang hanya menuntut jarak menuju nol, bukan tanpa persentuhan",
            "Perbedaan asimtot dengan garis singgung di kejauhan",
        ],
        "Asimtot datar hanya menuntut selisih nilai fungsi dan garis menuju nol, tanpa melarang "
        "persentuhan. Karena itu kurva dapat memotong garis asimtotnya berkali-kali sambil tetap "
        "mendekatinya.",
        "Pertama tulis selisih fungsi dan garis calon, lalu periksa apakah selisih itu menuju nol, "
        "kemudian periksa apakah selisih itu pernah nol, misalnya f(x) = 1 + (sin x)/x memotong y = 1 "
        "setiap x = kπ.",
        "Contoh: f(x) = 1 + (sin x)/x memotong y = 1 di setiap x = π, 2π, 3π, dan seterusnya, tetapi "
        "selisihnya menuju nol sehingga y = 1 tetap asimtot datar. Latihan: periksa apakah "
        "f(x) = 2 + (cos x)/x² memotong asimtotnya.",
        "Pembahasan berhenti pada satu contoh; teori asimtot yang lebih umum tidak dibahas, dan "
        "pemakaian fungsi berosilasi pada model terapan diserahkan ke Bab 19.",
        "Subbab ini menutup Bab 13 dan mengoreksi anggapan bahwa asimtot tidak boleh dipotong, anggapan "
        "yang juga muncul pada Bab 6 Subbab E.",
        "Menyimpulkan y = 1 bukan asimtot karena kurvanya memotong garis itu, padahal syaratnya hanya "
        "jarak yang menuju nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 catatan "
        "kurva yang memotong asimtotnya.",
    ),
)
