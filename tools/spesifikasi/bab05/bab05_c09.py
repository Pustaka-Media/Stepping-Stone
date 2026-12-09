# -*- coding: utf-8 -*-
"""bab05_c09.py — Bab 9 Buku 05: Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya",
    "Bab ini menerapkan turunan pada fungsi biaya, pendapatan, dan keuntungan dengan model "
    "yang benar-benar dipakai di buku ekonomi: biaya tetap ditambah biaya berubah, harga yang "
    "menurun ketika jumlah yang diminta bertambah, dan keuntungan sebagai selisih keduanya. "
    "Pembahasannya berhenti pada penetapan jumlah dan harga yang optimum; elastisitas dan "
    "hubungannya dengan penerimaan marginal menjadi isi Bab 10.",
    s(
        "Fungsi biaya, pendapatan, dan keuntungan dalam satu model",
        "Pembaca mampu menyusun fungsi biaya total, pendapatan total, dan keuntungan total dari "
        "keterangan harga dan biaya, lalu menyatakan domain jumlah yang masuk akal.",
        [
            "Susunan biaya total C(q) = biaya tetap + biaya berubah per unit dikali q",
            "Pendapatan total R(q) = p(q) dikali q dengan p(q) fungsi permintaan menurun",
            "Keuntungan total sebagai selisih, yaitu π(q) = R(q) − C(q)",
        ],
        "Biaya total C(q) adalah seluruh pengeluaran untuk memproduksi q unit. Pendapatan total "
        "R(q) adalah harga per unit dikali jumlah terjual. Keuntungan π(q) = R(q) − C(q), dan "
        "lambang π di sini dipakai untuk keuntungan, bukan untuk bilangan 3,14.",
        "Pertama tulis biaya tetap dan biaya berubah per unit, lalu tulis fungsi permintaan "
        "p(q), kemudian susun R(q) = p(q)·q dan π(q) = R(q) − C(q), misalnya p(q) = 20 − 0,5q "
        "dan C(q) = 3q + 10 memberi π(q) = −0,5q² + 17q − 10.",
        "Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, keuntungannya π(q) = −0,5q² + 17q "
        "− 10; pada q = 10 keuntungannya 110 satuan uang. Latihan: susun fungsi keuntungan bila "
        "p(q) = 50 − 2q dan C(q) = 5q + 20, lalu hitung keuntungan pada q = 8.",
        "Penyusunan berhenti pada fungsi total; penentuan q yang memaksimumkan π dikerjakan "
        "pada Subbab B, sedangkan pembahasan biaya rata-rata dan biaya marginal secara rinci "
        "menjadi bahan Bab 10 dan Bab 19.",
        "Subbab ini menjadi bahan baku Bab 9 dan Bab 10, dan fungsi linear serta kuadrat yang "
        "dipakai sudah dibangun pada Buku 01 Bab 5 dan Buku 02 Bab 13.",
        "Menukar lambang q sebagai jumlah unit dengan p sebagai harga, sehingga fungsi "
        "pendapatan tertulis p + q atau p·q yang tertukar dengan fungsi permintaan.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 9 fungsi pendapatan dan biaya total.",
    ),
    s(
        "Keuntungan maksimum dari pendapatan marginal sama dengan biaya marginal",
        "Pembaca mampu menentukan jumlah produksi yang memaksimumkan keuntungan dengan "
        "menyamakan pendapatan marginal dan biaya marginal, lalu memeriksa syarat keduanya.",
        [
            "Pembedaan pendapatan marginal R′(q) dari biaya marginal C′(q)",
            "Penurunan syarat π′(q) = 0 menjadi R′(q) = C′(q)",
            "Pemeriksaan π″(q) < 0 untuk memastikan maksimum, bukan minimum",
        ],
        "Pendapatan marginal adalah R′(q), yaitu tambahan pendapatan dari satu unit tambahan. "
        "Biaya marginal adalah C′(q), yaitu tambahan biaya dari satu unit tambahan. Keuntungan "
        "maksimum terjadi ketika R′(q) = C′(q) dan π″(q) < 0.",
        "Pertama turunkan R dan C, lalu selesaikan R′(q) = C′(q) untuk q, kemudian periksa "
        "π″(q) < 0 dan hitung π(q), misalnya R′(q) = 20 − q dan C′(q) = 3 memberi q = 17 dan "
        "π(17) = 134,5.",
        "Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, syarat R′(q) = C′(q) memberi "
        "20 − q = 3 sehingga q = 17, dan π(17) = −0,5(289) + 17(17) − 10 = 134,5. Latihan: "
        "tentukan jumlah yang memaksimumkan keuntungan bila R(q) = 40q − q² dan C(q) = 4q + 30.",
        "Syarat ini hanya menetapkan maksimum keuntungan jangka pendek tanpa memperhitungkan "
        "kapasitas produksi; keuntungan dengan kendala kapasitas menjadi isi Bab 14, dan "
        "pembahasan biaya rata-rata sebagai pembanding menjadi bahan Bab 10.",
        "Subbab ini menjadi pusat Bab 9 dan memakai aturan turunan polinomial dari Buku 04 "
        "Bab 2, sementara penafsiran marginalnya disempurnakan pada Bab 10.",
        "Menyamakan R(q) dengan C(q), padahal yang disamakan adalah turunannya; titik temu "
        "kedua fungsi itu adalah titik pulang pokok, bukan titik keuntungan maksimum.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 9 syarat keuntungan maksimum.",
    ),
    s(
        "Biaya rata-rata minimum dan hubungannya dengan biaya marginal",
        "Pembaca mampu menentukan jumlah yang meminimumkan biaya rata-rata dan menjelaskan "
        "mengapa pada titik itu biaya rata-rata sama dengan biaya marginal.",
        [
            "Definisi biaya rata-rata AC(q) = C(q)/q",
            "Penurunan syarat AC′(q) = 0 menjadi C′(q) = AC(q)",
            "Contoh biaya total kuadrat dan titik biaya rata-rata minimumnya",
        ],
        "Biaya rata-rata adalah biaya per unit, yaitu AC(q) = C(q)/q. Pada titik biaya "
        "rata-rata minimum berlaku C′(q) = AC(q), sehingga kurva biaya marginal memotong kurva "
        "biaya rata-rata tepat di titik minimumnya.",
        "Pertama bagi C(q) dengan q, lalu turunkan AC(q) dan selesaikan AC′(q) = 0, kemudian "
        "periksa bahwa hasilnya minimum, misalnya C(q) = q² + 100 memberi AC(q) = q + 100/q "
        "sehingga minimum di q = 10.",
        "Contoh: C(q) = q² + 100 memberi AC(q) = q + 100/q dengan minimum AC(10) = 20, dan pada "
        "q = 10 biaya marginalnya C′(10) = 20 juga. Latihan: tentukan q yang meminimumkan biaya "
        "rata-rata bila C(q) = 2q² + 200, beserta nilai biaya rata-rata dan biaya marginalnya.",
        "Pembahasan dibatasi pada biaya total berbentuk sederhana; biaya rata-rata yang "
        "memotong asimtot dan bentuk kurvanya dibaca sebagai grafik pada Buku 06 Bab 14.",
        "Sifat pemotongan di titik minimum ini melanjutkan bentuk x + k/x dari Bab 5 Subbab C, "
        "dan menjadi bahan perbandingan pada Bab 10.",
        "Menganggap biaya rata-rata minimum sama dengan keuntungan maksimum, padahal keduanya "
        "menjawab pertanyaan yang berbeda.",
        "Rowland dan Tozer, *Clinical Pharmacokinetics and Pharmacodynamics* 4e, Lippincott "
        "Williams & Wilkins (2011), prinsip besaran per satuan waktu dan dosis yang dipakai "
        "sebagai analogi biaya per unit.",
    ),
    s(
        "Titik pulang pokok dan batas daerah untung",
        "Pembaca mampu menentukan batas jumlah produksi tempat usaha mulai untung dan berhenti "
        "untung, lalu menyatakan daerah layak produksi yang menguntungkan.",
        [
            "Penyelesaian R(q) = C(q) sebagai persamaan kuadrat dalam q",
            "Penafsiran dua akar sebagai titik pulang pokok bawah dan atas",
            "Penentuan selang q yang memberi keuntungan positif",
        ],
        "Titik pulang pokok adalah jumlah q dengan R(q) = C(q), yaitu keuntungannya nol. Bila "
        "modelnya kuadrat, ada dua titik pulang pokok dan keuntungan positif di antaranya.",
        "Pertama susun π(q) = R(q) − C(q), lalu selesaikan π(q) = 0, kemudian tentukan tanda "
        "π(q) di antara kedua akar untuk menetapkan daerah untung, misalnya π(q) = −0,5q² + "
        "17q − 10 memberi akar q ≈ 0,6 dan q ≈ 33,4.",
        "Contoh: π(q) = −0,5q² + 17q − 10 memberi keuntungan positif pada 0,6 < q < 33,4, "
        "dengan puncak keuntungan di q = 17. Latihan: tentukan titik pulang pokok dan selang "
        "untung untuk R(q) = 30q − q² dan C(q) = 5q + 50.",
        "Pembahasan berhenti pada model satu produk dengan harga mengikuti fungsi permintaan; "
        "model dengan beberapa produk atau dengan pajak per unit menjadi bahan Bab 19.",
        "Subbab ini memakai penyelesaian persamaan kuadrat dari Buku 01 Bab 6 dan menetapkan "
        "daerah layak yang dipakai lagi pada Bab 19 tentang analisis sensitivitas.",
        "Menyebut titik pulang pokok sebagai titik keuntungan maksimum, padahal di titik itu "
        "keuntungannya justru nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh titik pulang pokok.",
    ),
    s(
        "Kasus batas: keuntungan maksimum di batas kapasitas",
        "Pembaca mampu menangani model keuntungan ketika jumlah optimum hasil turunan melampaui "
        "kapasitas produksi, sehingga jawaban berpindah ke batas kapasitas.",
        [
            "Contoh kapasitas 12 unit yang lebih kecil daripada q optimum 17",
            "Perbandingan keuntungan di q = 12 dan di q = 17",
            "Kesimpulan bahwa batas kapasitas mengubah jawaban dari titik kritis menjadi titik ujung",
        ],
        "Batas kapasitas adalah jumlah maksimum yang dapat diproduksi, ditulis q ≤ Q. Bila q "
        "optimum tanpa kendala melampaui Q, maka keuntungan terbesar pada daerah layak tercapai "
        "di q = Q.",
        "Pertama cari q optimum tanpa kendala, lalu bandingkan dengan kapasitas Q, kemudian bila "
        "melampaui hitung π(Q) dan nyatakan jawabannya di batas, misalnya π(q) = −0,5q² + 17q − "
        "10 dengan q ≤ 12 memberi π(12) = 122.",
        "Contoh: pada model π(q) = −0,5q² + 17q − 10 dengan kapasitas 12 unit, keuntungan "
        "terbesar adalah π(12) = 122, lebih kecil daripada π(17) = 134,5 yang tidak dapat "
        "dicapai. Latihan: tentukan jumlah produksi terbaik bila kapasitasnya 15 unit pada model "
        "yang sama.",
        "Penanganan di sini memakai pemeriksaan langsung di batas; penanganan kendala secara "
        "umum dengan pengali Lagrange menjadi isi Bab 15, dan pengaruh perubahan kapasitas "
        "terhadap keuntungan menjadi bahan Bab 19.",
        "Subbab ini menutup Bab 9 dan menyiapkan Bab 19 tentang sensitivitas, dengan pesan yang "
        "sama seperti Bab 7 Subbab E: batas kendala dapat memindahkan jawaban.",
        "Melaporkan q optimum tanpa kendala walaupun kapasitas tidak mencukupi, sehingga "
        "jawabannya tidak dapat dilaksanakan.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 9 optimasi dengan batas produksi.",
    ),
)
