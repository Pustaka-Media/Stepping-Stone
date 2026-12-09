# -*- coding: utf-8 -*-
"""bab05_c20.py — Bab 20 Buku 05: Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu."""

from _umum import bab, s

BAB = bab(
    "Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu",
    "Bab ini menyatukan seluruh alat buku dalam satu prosedur pemeriksaan jawaban, yaitu "
    "memeriksa daerah layak, memeriksa jenis titik, memeriksa kewajaran satuan, dan memeriksa "
    "ketahanan hasil. Penutupnya satu studi kasus terpadu yang menuntut tiga alat sekaligus: "
    "prosedur selang tertutup, optimasi berkendala, dan analisis sensitivitas.",
    s(
        "Empat pemeriksaan wajib atas setiap jawaban optimasi",
        "Pembaca mampu menjalankan empat pemeriksaan berurutan atas sebuah jawaban optimasi dan "
        "menyatakan lulus atau tidaknya jawaban itu pada tiap pemeriksaan.",
        [
            "Pemeriksaan daerah layak: apakah titik jawaban memenuhi semua kendala",
            "Pemeriksaan jenis titik: apakah benar maksimum atau minimum menurut uji yang dipakai",
            "Pemeriksaan satuan dan kewajaran: apakah besaran dan tandanya masuk akal secara fisis",
            "Pemeriksaan ketahanan: apakah jawaban bertahan ketika parameter diubah sedikit",
        ],
        "Verifikasi jawaban adalah rangkaian pemeriksaan yang dijalankan setelah sebuah jawaban "
        "diperoleh, dengan tujuan menemukan kesalahan sebelum jawaban itu dilaporkan. Empat "
        "pemeriksaan pada subbab ini bersifat berurutan dan seluruhnya wajib.",
        "Pertama masukkan titik jawaban ke semua kendala, lalu periksa jenisnya dengan uji turunan "
        "yang sesuai, kemudian periksa satuan dan tanda hasilnya, dan terakhir ulangi perhitungan "
        "dengan parameter yang digeser sedikit, misalnya jawaban q = 17 pada model Bab 9 lulus "
        "keempat pemeriksaan.",
        "Contoh: jawaban q = 17 pada π(q) = −0,5q² + 17q − 10 lulus pemeriksaan daerah layak bila "
        "kapasitas mencukupi, lulus pemeriksaan jenis karena π″ = −1 < 0, lulus pemeriksaan satuan "
        "karena q bersatuan unit, dan lulus pemeriksaan ketahanan karena pergeseran biaya satu "
        "persen hanya menggeser q sekitar 0,015 unit. Latihan: jalankan keempat pemeriksaan pada "
        "jawaban x = 2 untuk f(x) = x + 4/x.",
        "Prosedur ini hanya memeriksa jawaban yang sudah diperoleh; ia tidak dapat memperbaiki "
        "kesalahan pemodelan, dan pemeriksaan statistik atas ketidakpastian parameter tidak "
        "termasuk di dalamnya karena menjadi bahan cabang Statistika.",
        "Subbab ini merangkum alat Bab 1 sampai Bab 19 dan menjadi daftar periksa yang dipakai "
        "pada seluruh buku, termasuk studi kasus Subbab E.",
        "Hanya memeriksa satuan lalu melaporkan jawaban sebagai benar, padahal jenis titiknya belum "
        "diperiksa dan dapat saja berupa titik belok.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "pemeriksaan kewajaran jawaban.",
    ),
    s(
        "Galeri kesalahan pemodelan yang paling sering terjadi",
        "Pembaca mampu mengenali lima kesalahan pemodelan yang khas beserta tanda-tandanya, lalu "
        "memperbaikinya sebelum perhitungan dimulai.",
        [
            "Fungsi sasaran masih memuat dua peubah karena kendala belum dipakai",
            "Kendala ditulis sebagai fungsi sasaran sehingga yang dioptimalkan justru syaratnya",
            "Selang daerah layak terlalu lebar sehingga memuat ukuran yang tidak mungkin",
            "Satuan tercampur antara sentimeter dan meter dalam satu fungsi",
            "Tanda pertidaksamaan terbalik ketika kendala dipindah ruas",
        ],
        "Kesalahan pemodelan adalah kesalahan yang terjadi sebelum turunan dihitung, yaitu pada "
        "penyusunan fungsi sasaran, kendala, atau daerah layak. Kesalahan semacam ini tidak dapat "
        "tertangkap oleh uji turunan karena perhitungannya sendiri benar.",
        "Pertama periksa jumlah peubah pada fungsi sasaran, lalu periksa kedudukan kendala, "
        "kemudian periksa satuan seluruh suku, dan terakhir periksa tanda pertidaksamaan, misalnya "
        "L(x) = x(20 − x) sudah satu peubah dan bersatuan cm².",
        "Contoh: menuliskan L(x, y) = xy tanpa memakai kendala 2x + 2y = 40 adalah kesalahan jenis "
        "pertama, dan menuliskan A(r) = πr² + 2000/r dengan satuan campuran cm² dan cm adalah "
        "kesalahan jenis keempat. Latihan: periksa model V(x) = x(12 − 2x)² dan sebutkan kesalahan "
        "yang mungkin muncul bila batas 0 ≤ x ≤ 6 tidak ditulis.",
        "Galeri ini memuat kesalahan pemodelan saja; kesalahan aturan turunan sudah dibahas pada "
        "Buku 04 Bab 17 dan tidak diulang di sini.",
        "Galeri ini melanjutkan peringatan pada Bab 1 Subbab A dan Bab 7 Subbab E, dan menjadi "
        "bahan pemeriksaan pertama pada studi kasus Subbab E.",
        "Membetulkan hasil hitung tanpa memeriksa modelnya, padahal kesalahannya berasal dari "
        "pemodelan sehingga jawaban yang dirapikan tetap salah.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 9 pemeriksaan model sebelum optimasi.",
    ),
    s(
        "Memilih alat: selang tertutup, substitusi, atau Lagrange",
        "Pembaca mampu memilih alat penyelesaian yang tepat untuk sebuah masalah berdasarkan "
        "bentuk kendalanya, lalu mempertanggungjawabkan pilihan itu.",
        [
            "Patokan pemilihan: ada tidaknya kendala, dapat tidaknya kendala diselesaikan, dan "
            "bentuk daerah layak",
            "Pohon keputusan tiga cabang beserta contoh masalah untuk tiap cabang",
            "Pemeriksaan bahwa alat yang dipilih memberi jawaban yang dapat diverifikasi",
        ],
        "Pohon keputusan alat adalah urutan pertanyaan yang menuntun pemilihan metode: tanpa "
        "kendala memakai prosedur selang tertutup Bab 4, dengan kendala yang dapat diselesaikan "
        "memakai substitusi Bab 14, dan dengan kendala yang tidak dapat diselesaikan memakai "
        "pengali Lagrange Bab 15.",
        "Pertama tanyakan apakah ada kendala, lalu bila ada tanyakan apakah kendala dapat "
        "diselesaikan terhadap satu peubah, kemudian pilih alat yang sesuai dan jalankan, misalnya "
        "kotak bervolume tetap memakai substitusi, sedangkan kendala x³ + y³ + xy = 4 memakai "
        "Lagrange.",
        "Contoh: masalah kemasan Bab 13 memakai substitusi karena volumenya dapat diselesaikan, "
        "sedangkan masalah x²y dengan x + y = 6 dapat diselesaikan dengan keduanya dan memberi "
        "jawaban sama. Latihan: tentukan alat untuk memaksimumkan x·y dengan kendala x² + y³ = 9 "
        "dan sebutkan alasannya.",
        "Pohon keputusan ini hanya memuat tiga alat pada buku ini; masalah dengan kendala "
        "pertidaksamaan dan peubah lebih dari dua tidak diselesaikan di rumpun ini dan menjadi "
        "bahan Buku 18 Bab 8.",
        "Subbab ini merangkum jalur Bab 4, Bab 14, dan Bab 15, dan menjadi panduan kerja studi "
        "kasus Subbab E.",
        "Memakai Lagrange untuk masalah tanpa kendala, sehingga pengali yang diperkenalkan tidak "
        "mempunyai arti apa pun.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 pemilihan metode "
        "menurut bentuk kendala.",
    ),
    s(
        "Membaca hasil optimasi dengan alat teknologi secara kritis",
        "Pembaca mampu memakai tabel atau grafik bantuan sebagai pemeriksa hasil turunan, sekaligus "
        "mengenali batas ketelitian alat itu.",
        [
            "Pemeriksaan hasil turunan dengan tabel nilai fungsi di sekitar titik kritis",
            "Batas ketelitian tampilan grafik dan risiko kehilangan titik yang berdekatan",
            "Contoh titik kritis yang berdekatan pada fungsi berosilasi cepat",
        ],
        "Alat bantu hitung adalah tabel, lembar hitung, atau grafik yang dipakai memeriksa hasil, "
        "bukan menggantikan turunan. Ketelitian tampilannya terbatas pada jarak antartitik yang "
        "digambarkan atau antarbaris tabel.",
        "Pertama hitung titik kritis secara analitis, lalu periksa nilai fungsi di beberapa titik "
        "di sekitarnya melalui tabel, kemudian bandingkan dengan tampilan grafik dan curigai "
        "perbedaan yang besar, misalnya f(x) = x + 0,1 sin 20x memuat titik kritis sekitar 7,1 dan "
        "7,4.",
        "Contoh: pada f(x) = x² − 4x + 3, tabel nilai di x = 1,9; 2; 2,1 memberi 2,01; 2; 2,01 "
        "sehingga x = 2 memang minimum. Latihan: periksa titik kritis f(x) = x³ − 3x dengan tabel "
        "nilai di sekitar x = 1.",
        "Pembahasan berbatas pada pemeriksaan berangka sederhana; analisis ketelitian alat dan "
        "galat pembulatan lanjut menjadi bahan Buku 08 Bab 14, dan penggambaran grafik terperinci "
        "menjadi milik Buku 06 Bab 17.",
        "Subbab ini melanjutkan gagasan pemeriksaan silang yang sudah dipakai pada Bab 6 Subbab B "
        "dan Bab 17 Subbab D.",
        "Menyimpulkan titik kritis tidak ada karena grafiknya tampak datar, padahal dua titik "
        "kritis berdekatan dapat menyatu dalam satu piksel tampilan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 penggunaan teknologi "
        "pada analisis fungsi.",
    ),
    s(
        "Studi kasus terpadu: kemasan, keuntungan, dan ketahanan dalam satu soal",
        "Pembaca mampu menyelesaikan satu kasus yang menuntut tiga alat sekaligus, yaitu optimasi "
        "berkendala, optimasi penerimaan atau keuntungan, dan analisis sensitivitas, lalu menyusun "
        "laporannya.",
        [
            "Rumusan kasus: kemasan bervolume tetap yang juga harus lulus batas bahan dan batas tinggi",
            "Tahap kedua: penentuan harga jual yang memaksimumkan keuntungan pada biaya kemasan hasil tahap pertama",
            "Tahap ketiga: pengujian ketahanan jawaban terhadap kenaikan biaya bahan",
        ],
        "Studi kasus terpadu adalah soal yang jawabannya hanya diperoleh setelah beberapa alat "
        "dipakai berurutan, dan setiap tahapnya menjadi masukan bagi tahap berikutnya. Pada kasus "
        "ini tahap pertama menetapkan biaya bahan, tahap kedua menetapkan harga, dan tahap ketiga "
        "menguji ketahanan keduanya.",
        "Pertama selesaikan optimasi kemasan untuk memperoleh luas bahan minimum, lalu ubah luas "
        "itu menjadi biaya dan susun fungsi keuntungan terhadap harga, kemudian cari harga optimum, "
        "dan terakhir uji ketahanannya, misalnya volume 1.000 cm³ memberi bahan sekitar 554 cm² "
        "pada bentuk silinder dan harga optimum mengikuti model permintaan.",
        "Contoh: kemasan silinder bervolume 1.000 cm³ memerlukan bahan sekitar 554 cm² pada "
        "r ≈ 5,42 cm; bila biaya bahan Rp2 per cm², biaya kemasannya sekitar Rp1.108, dan dengan "
        "biaya lain Rp4.000 per unit serta permintaan q = 200 − 4p diperoleh harga optimum sekitar "
        "Rp27,6 per unit. Latihan: ulangi tahap ketiga dengan biaya bahan naik sepuluh persen dan "
        "sebutkan pergeseran harga optimumnya.",
        "Kasus ini memakai model linear sederhana untuk biaya dan permintaan; model nyata dengan "
        "pajak, diskon kuantitas, dan kapasitas gudang menjadi bahan Bab 19 serta cabang ekonomi, "
        "dan tidak dikerjakan di sini.",
        "Studi kasus ini merangkum Bab 7, Bab 9, Bab 10, dan Bab 19 sekaligus, dan menutup buku "
        "dengan pola kerja yang dapat diulang pada masalah lain.",
        "Mengerjakan tahap kedua dengan biaya kemasan yang belum dioptimalkan, sehingga harga "
        "optimumnya dihitung dari biaya yang lebih tinggi daripada yang seharusnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "masalah terapan gabungan sebagai penutup bab optimasi.",
    ),
)
