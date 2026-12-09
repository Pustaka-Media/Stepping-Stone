# -*- coding: utf-8 -*-
"""bab33_c15.py — Bab 15 Buku 33: Kapan Metode Analitik Lebih Baik daripada Numerik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 catatan pemilihan cara penyelesaian integral."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 perbandingan hasil eksak dan hampiran."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, batas keberlakuan hampiran numerik."
S4 = "Paul's Online Math Notes, *Calculus II — Integrals*, daya banding teknik integrasi eksak."

BAB = bab(
    "Kapan Metode Analitik Lebih Baik daripada Numerik",
    "Bab ini membandingkan penyelesaian analitik dan numerik, lalu memberi patokan memilih di antara keduanya untuk "
    "pekerjaan nyata.",
    "Pembahasan bersifat pertimbangan praktis dan tidak menetapkan aturan mutlak. Kedua cara dianggap saling melengkapi, "
    "bukan saling menggantikan.",
    s(
        "Nilai hasil eksak yang tidak dapat digantikan hampiran",
        "Pembaca mampu menjelaskan keunggulan hasil eksak yang tidak dimiliki hampiran.",
        ["Bentuk tertutup", "Keberlakuan umum", "Kemungkinan analisis lanjutan"],
        "Hasil eksak memberi bentuk tertutup yang berlaku untuk semua nilai, sehingga dapat dianalisis lebih lanjut. "
        "Hampiran hanya memberi angka pada satu titik dan tidak menunjukkan perilaku umum.",
        "Periksa apakah bentuk tertutup tersedia, bila ada gunakan dan manfaatkan untuk analisis lanjutan.",
        "Contoh: ∫ x e^x dx memiliki bentuk tertutup, sedangkan ∫ e^{−x²} dx tidak. Latihan: sebutkan satu integral lain "
        "yang memiliki bentuk tertutup.",
        "Pembahasan tidak membahas kelas fungsi elementer secara formal; contoh dipakai sebagai penanda.",
        "Subbab ini melanjutkan seluruh pembahasan integrasi numerik Bab 6 sampai Bab 8.",
        "Menganggap hampiran selalu cukup karena hanya memeriksa satu nilai.",
        S1,
    ),
    s(
        "Kapan hampiran numerik lebih praktis",
        "Pembaca mampu mengenali keadaan yang membuat hampiran numerik lebih praktis.",
        ["Antiturunan tidak elementer", "Data pengukuran", "Ketelitian terbatas yang cukup"],
        "Hampiran numerik lebih praktis ketika antiturunan tidak elementer, ketika yang tersedia hanya data, atau ketika "
        "ketelitian yang diperlukan memang terbatas.",
        "Periksa ketiga keadaan itu, bila salah satunya terpenuhi gunakan metode numerik dengan batas galat yang jelas.",
        "Contoh: menaksir ∫ dari 0 sampai 1 e^{−x²} dx dengan Simpson n = 8 memberi 0,746826, dan nilai itu sudah memadai "
        "untuk banyak keperluan. Latihan: tentukan keadaan pada satu soal pilihan.",
        "Pembahasan tidak membahas perangkat lunak komputasi; perhitungan tangan dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi pasangan pertimbangannya.",
        "Memakai hampiran untuk fungsi yang antiturunannya sederhana sehingga hasil eksaknya terbuang.",
        S2,
    ),
    s(
        "Kesalahan menyamakan hampiran dengan penyelesaian",
        "Pembaca mampu menjelaskan akibat menyajikan hampiran sebagai penyelesaian eksak.",
        ["Batas galat yang hilang", "Pemakaian di luar selang", "Penyesatan pembaca"],
        "Hampiran yang disajikan tanpa batas galat mudah disalahgunakan, terutama di luar selang hitungnya. Penyajian yang "
        "benar selalu menyertakan selang keberlakuan dan batas galat.",
        "Periksa apakah hasil disertai selang dan batas galat, bila tidak lengkapi sebelum disajikan.",
        "Contoh: hampiran linear √(1 + x) ≈ 1 + x/2 hanya baik untuk x kecil, sedangkan di x = 1 galatnya mencapai 0,0012. "
        "Latihan: tentukan batas x agar galatnya di bawah 10⁻⁴.",
        "Pembahasan tidak membahas penyajian hasil secara baku; prinsip penyertaan batas yang ditekankan.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi peringatan penyajian.",
        "Memakai hampiran di luar selang yang diuji tanpa memeriksa galatnya.",
        S3,
    ),
    s(
        "Memilih antara dua cara lewat perkiraan biaya",
        "Pembaca mampu membandingkan biaya kedua cara sebelum memutuskan.",
        ["Usaha memperoleh bentuk tertutup", "Usaha hitung numerik", "Ketelitian yang dicapai"],
        "Pemilihan cara sebaiknya mempertimbangkan usaha memperoleh bentuk tertutup dan usaha hitung numerik untuk mencapai "
        "ketelitian yang sama. Cara yang lebih murah dipilih selama ketelitiannya memadai.",
        "Perkirakan usaha kedua cara, bandingkan ketelitian yang tercapai, lalu pilih yang paling sepadan.",
        "Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx, usaha mencari antiturunan sia-sia sehingga Simpson n = 8 lebih murah. "
        "Latihan: bandingkan biaya untuk satu integral pilihan.",
        "Pembahasan tidak mengukur biaya dalam satuan waktu; perbandingan bersifat perkiraan.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi patokan keputusan.",
        "Memilih cara yang paling rumit hanya karena tampak lebih canggih.",
        S4,
    ),
    s(
        "Contoh gabungan: memakai keduanya secara berurutan",
        "Pembaca mampu memakai hasil eksak dan numerik secara berurutan untuk saling memeriksa.",
        ["Hasil eksak sebagai acuan", "Hasil numerik sebagai pemeriksa", "Penyimpangan yang wajar"],
        "Hasil eksak dapat dipakai sebagai acuan untuk menguji perhitungan numerik, dan sebaliknya hasil numerik dapat "
        "memeriksa kecurigaan pada hasil eksak. Penyimpangan kecil yang wajar menandakan keduanya benar.",
        "Hitung kedua cara, bandingkan hasilnya, lalu tafsirkan selisihnya sesuai batas galat yang diharapkan.",
        "Contoh: ∫ dari 0 sampai 1 x² dx memberi 1/3 secara eksak dan 0,34375 dengan trapesium n = 4, selisihnya 0,0104. "
        "Latihan: bandingkan cara yang sama untuk x³.",
        "Pembahasan tidak membahas pemeriksaan otomatis; perbandingan manual dianggap cukup.",
        "Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16.",
        "Menganggap setiap selisih sebagai kesalahan, padahal selisih kecil itu wajar.",
        S2,
    ),
    s(
        "Menyusun catatan keputusan untuk soal baru",
        "Pembaca mampu menyusun catatan singkat berisi alasan pemilihan cara.",
        ["Pemeriksaan antiturunan", "Ketelitian yang diminta", "Catatan batas galat"],
        "Catatan keputusan memuat hasil pemeriksaan antiturunan, ketelitian yang diminta, cara yang dipilih, dan batas "
        "galatnya. Catatan itu memudahkan pemeriksaan ulang oleh orang lain.",
        "Tulis hasil pemeriksaan, cara pilihan, dan batas galatnya dalam tiga baris sebelum mulai menghitung.",
        "Contoh: catatan untuk ∫ e^{−x²} dx menyebut antiturunan tidak elementer, ketelitian empat angka, dan Simpson n = "
        "8. Latihan: susun catatan untuk satu soal pilihan.",
        "Pembahasan tidak menyediakan format baku; urutan tiga baris dianggap cukup.",
        "Subbab ini menutup rangkaian pertimbangan bab ini.",
        "Menulis catatan setelah perhitungan selesai sehingga alasannya direkayasa.",
        S1,
    ),
)
