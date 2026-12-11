# -*- coding: utf-8 -*-
"""bab33_c18.py — Bab 18 Buku 33: Kesalahan Umum dalam Komputasi Numerik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 peringatan penyajian hasil hampiran."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 kesalahan lazim pada integrasi numerik."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, daftar kekeliruan mahasiswa pada hitungan hampiran."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, peringatan penggunaan n ganjil pada Simpson."

BAB = bab(
    "Kesalahan Umum dalam Komputasi Numerik",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan numerik, mulai dari pemilihan langkah sampai "
    "penyajian hasil, beserta cara menghindarinya.",
    "Pembahasan bersifat pemeriksaan praktis, bukan teori galat. Setiap kekeliruan ditampilkan lewat contoh hitung yang "
    "menunjukkan akibatnya.",
    s(
        "Menyajikan hasil melebihi ketelitiannya",
        "Pembaca mampu mengenali penyajian angka yang melebihi batas galat hasilnya.",
        ["Angka yang dijamin", "Pembulatan sesuai batas", "Penyesatan pembaca"],
        "Menyajikan angka melebihi batas galat menyesatkan pembaca karena mengesankan ketelitian yang tidak ada. Jumlah angka "
        "yang sah ditentukan oleh batas galat, bukan oleh banyaknya angka yang tercetak.",
        "Tentukan batas galat, cari angka pertama yang tidak dijamin, lalu bulatkan hasil pada angka sebelumnya.",
        "Contoh: hasil 0,7468554 dengan batas 0,00004 disajikan sebagai 0,74686. Latihan: sajikan 1,41421356 dengan batas "
        "10⁻³.",
        "Pembahasan tidak membahas aturan pembulatan resmi; posisi angka terhadap batas yang dipakai.",
        "Subbab ini melanjutkan Subbab E Bab 1 dan menjadi kesalahan penyajian utama.",
        "Menyalin seluruh angka keluaran kalkulator tanpa memeriksa batas galatnya.",
        S1,
    ),
    s(
        "Memakai jumlah subselang ganjil pada aturan Simpson",
        "Pembaca mampu mengenali dan memperbaiki pemakaian aturan Simpson dengan jumlah subselang ganjil.",
        ["Syarat genap", "Akibat ganjil", "Perbaikan n"],
        "Aturan Simpson memerlukan jumlah subselang genap karena setiap pasangan memakai tiga titik. Bila n ganjil, satu "
        "subselang tidak mendapat pasangan dan bobotnya menjadi keliru.",
        "Periksa paritas n, bila ganjil tambahkan satu, lalu hitung ulang dengan bobot yang benar.",
        "Contoh: Simpson dengan n = 5 memakai bobot yang tidak berselang-seling dengan benar dan hasilnya menyimpang. "
        "Latihan: perbaiki dengan n = 6.",
        "Pembahasan tidak membahas aturan Simpson untuk n ganjil yang dimodifikasi; syarat genap dianggap mutlak.",
        "Subbab ini melanjutkan aturan Simpson Bab 7 dan menjadi kekeliruan penerapan.",
        "Membulatkan n ke bawah agar genap sehingga ketelitian yang diminta tidak tercapai.",
        S4,
    ),
    s(
        "Menganggap pengecilan langkah selalu memperbaiki hasil",
        "Pembaca mampu menjelaskan mengapa pengecilan langkah tanpa batas justru merugikan.",
        ["Galat pemotongan", "Galat pembulatan", "Titik berhenti"],
        "Pengecilan langkah hanya memperbaiki galat pemotongan, sedangkan galat pembulatan bertambah. Setelah titik tertentu, "
        "hasil justru memburuk sehingga pengecilan langkah perlu dihentikan.",
        "Bandingkan hasil pada beberapa langkah, amati titik tempat hasil berhenti membaik, lalu hentikan di sekitar titik "
        "itu.",
        "Contoh: pada selisih terhingga, h = 10⁻⁸ memberi galat lebih besar daripada h = 10⁻⁵. Latihan: jelaskan gejalanya "
        "dengan banyaknya angka yang dipakai.",
        "Pembahasan tidak membahas aritmetika mesin; gejala praktis yang ditekankan.",
        "Subbab ini melanjutkan Bab 8 dan Bab 10 serta menjadi kekeliruan berpikir.",
        "Menganggap h terkecil selalu memberi hasil terbaik tanpa menguji.",
        S2,
    ),
    s(
        "Mengabaikan pemeriksaan tanda dan kestabilan",
        "Pembaca mampu menerapkan pemeriksaan tanda dan kestabilan sebelum menerima hasil iterasi.",
        ["Pemeriksaan tanda", "Pemeriksaan kestabilan", "Penolakan hasil"],
        "Hasil iterasi yang tandanya tidak wajar atau yang berubah drastis ketika langkah diubah patut ditolak. Pemeriksaan "
        "ini murah dan mencegah kesalahan yang menyebar.",
        "Jalankan iterasi dengan dua langkah berbeda, periksa tanda dan besarnya hasil, lalu tolak hasil yang tidak wajar.",
        "Contoh: hasil 5,0625 pada solusi y' = −y menandakan langkah terlalu besar. Latihan: susun pemeriksaan untuk satu "
        "persamaan pilihan.",
        "Pembahasan tidak membahas kendali otomatis; pemeriksaan manual dianggap cukup.",
        "Subbab ini melanjutkan kestabilan Bab 13 dan menjadi kebiasaan kerja.",
        "Menerima hasil karena angkanya tampak rapi tanpa memeriksa kewajarannya.",
        S3,
    ),
    s(
        "Menyamakan taksiran galat dengan batas galat",
        "Pembaca mampu membedakan taksiran galat dari batas galat yang dijamin.",
        ["Taksiran galat", "Batas yang dijamin", "Pemakaian yang tepat"],
        "Taksiran galat berasal dari selisih dua perhitungan dan bersifat perkiraan, sedangkan batas galat berasal dari rumus "
        "yang menjamin. Keduanya tidak boleh dipertukarkan dalam penyajian.",
        "Tentukan sumber angkanya, sebut sebagai taksiran atau batas, lalu pakai istilah yang tepat pada penyajian.",
        "Contoh: selisih trapesium n = 4 dan n = 8 memberi taksiran galat, sedangkan rumus turunan kedua memberi batas. "
        "Latihan: tentukan istilah yang tepat untuk satu hasil pilihan.",
        "Pembahasan tidak membahas taksiran galat yang lebih halus; dua jenis itu dianggap cukup.",
        "Subbab ini melanjutkan Bab 6 sampai Bab 8 dan menjadi kekeliruan istilah.",
        "Menyebut taksiran galat sebagai batas galat yang pasti.",
        S4,
    ),
    s(
        "Memakai rumus yang tidak sesuai dengan datanya",
        "Pembaca mampu memilih rumus yang sesuai dengan bentuk data yang tersedia.",
        ["Data berjarak sama", "Data berjarak tidak sama", "Ketersediaan titik ujung"],
        "Rumus trapesium dan Simpson yang dibahas menuntut jarak seragam, sedangkan selisih tengah menuntut titik di kedua "
        "sisi. Memakai rumus di luar syaratnya menghasilkan angka yang tidak bermakna.",
        "Periksa jarak data dan ketersediaan titik, pilih rumus yang syaratnya terpenuhi, lalu hitung.",
        "Contoh: data berjarak tidak sama tidak boleh dimasukkan ke rumus trapesium berjarak seragam. Latihan: pilih rumus "
        "untuk data dengan jarak 1, 2, dan 1.",
        "Pembahasan tidak membahas rumus untuk jarak tidak seragam; pemilihan rumus yang sesuai yang ditekankan.",
        "Subbab ini menutup Bab 18 dan menyambung ke peta metode Bab 19.",
        "Memaksakan rumus pada data karena rumusnya lebih dikenal.",
        S1,
    ),
)
