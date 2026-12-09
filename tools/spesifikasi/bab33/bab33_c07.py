# -*- coding: utf-8 -*-
"""bab33_c07.py — Bab 7 Buku 33: Aturan Simpson dan Ketepatannya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 aturan Simpson."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 aturan Simpson dan batas galatnya."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, ketepatan Simpson pada polinomial kubik."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh Simpson dengan n = 4 dan n = 8."

BAB = bab(
    "Aturan Simpson dan Ketepatannya",
    "Bab ini memperkenalkan aturan Simpson yang menaksir integral dengan busur parabola pada setiap pasangan subselang, "
    "lalu menjelaskan mengapa ketepatannya melampaui aturan trapesium.",
    "Aturan Simpson menuntut jumlah subselang genap. Penurunan rumus lewat polinomial penginterpolasi hanya ditampilkan "
    "ringkas, tidak dibuktikan penuh.",
    s(
        "Gagasan busur parabola",
        "Pembaca mampu menjelaskan bagaimana busur parabola menggantikan garis lurus pada aturan trapesium.",
        ["Tiga titik per pasangan", "Parabola melalui tiga titik", "Luas di bawah busur"],
        "Aturan Simpson memakai tiga titik berjarak sama untuk menentukan satu parabola, lalu menghitung luas di bawah "
        "parabola itu. Karena itu subselangnya dipakai berpasangan.",
        "Ambil tiga titik berurutan, tentukan parabolanya, hitung luas di bawahnya, lalu jumlahkan untuk seluruh pasangan.",
        "Contoh: pada titik (0; 1), (0,5; 0,6065), dan (1; 0,3679) parabola yang melalui ketiganya menaksir luas ∫ dari 0 "
        "sampai 1 e^{−x} dx. Latihan: hitung luas itu dengan rumus Simpson.",
        "Pembahasan tidak menurunkan rumus bobot 1, 4, 1 secara penuh; bobot diperoleh dari integrasi parabola.",
        "Subbab ini melanjutkan aturan trapesium Bab 6 dan menjadi dasar Subbab B.",
        "Memakai jumlah subselang ganjil sehingga satu subselang tidak mendapat pasangan.",
        S1,
    ),
    s(
        "Rumus Simpson dan bobot 1, 4, 1",
        "Pembaca mampu menerapkan rumus Simpson dengan bobot berselang-seling.",
        ["Lebar langkah h/3", "Bobot 4 pada indeks ganjil", "Bobot 2 pada indeks genap dalam"],
        "Rumus Simpson mengalikan sepertiga lebar langkah dengan jumlah nilai fungsi berbobot: ujung berbobot 1, titik "
        "berindeks ganjil berbobot 4, dan titik berindeks genap di dalam berbobot 2.",
        "Bagi selang menjadi jumlah genap, beri bobot menurut indeks, jumlahkan, lalu kalikan sepertiga lebar langkah.",
        "Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4 diperoleh 0,746855, sedangkan nilai acuannya 0,746824. "
        "Latihan: hitung dengan n = 8.",
        "Pembahasan tidak membahas penerapan pada jumlah subselang ganjil; syarat genap dianggap mutlak.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini.",
        "Menukar bobot 2 dan 4 sehingga hasilnya menyimpang tanpa terlihat jelas.",
        S4,
    ),
    s(
        "Ketepatan pada polinomial",
        "Pembaca mampu menunjukkan bahwa aturan Simpson tepat untuk polinomial sampai derajat tiga.",
        ["Uji polinomial derajat satu sampai tiga", "Hasil eksak", "Perbandingan dengan trapesium"],
        "Aturan Simpson memberi hasil tepat untuk polinomial berderajat sampai tiga, sedangkan aturan trapesium hanya tepat "
        "untuk polinomial derajat satu. Sifat ini menjelaskan ketelitiannya yang tinggi.",
        "Uji aturan pada polinomial berderajat naik, bandingkan hasilnya dengan integral eksak, lalu catat derajat tertinggi "
        "yang masih tepat.",
        "Contoh: untuk ∫ dari 0 sampai 1 x³ dx dengan n = 2, Simpson memberi tepat 1/4, sedangkan trapesium memberi 0,34375 "
        "pada x². Latihan: uji ∫ x⁴ dx dan amati penyimpangannya.",
        "Pembahasan tidak membuktikan sifat ketepatan itu secara umum; pengujian pada contoh dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi alasan pemilihan Simpson.",
        "Menyimpulkan bahwa Simpson tepat untuk semua polinomial tanpa batas derajat.",
        S3,
    ),
    s(
        "Membandingkan Simpson dan trapesium",
        "Pembaca mampu membandingkan kedua aturan pada jumlah titik yang sama.",
        ["Jumlah titik sama", "Selisih galat", "Biaya hitung"],
        "Dengan jumlah titik yang sama, galat Simpson jauh lebih kecil daripada galat trapesium. Tambahan biayanya hanya "
        "bobot yang berbeda, bukan titik baru.",
        "Hitung kedua taksiran dengan jumlah subselang sama, bandingkan selisihnya terhadap acuan, lalu simpulkan.",
        "Contoh: pada e^{−x²} dengan n = 4, trapesium memberi galat 0,00384 sedangkan Simpson memberi 0,0000312 (tanda berlawanan). Latihan: "
        "ulangi perbandingan dengan n = 8.",
        "Pembahasan tidak menyatakan nisbah galat secara umum; perbandingan dilakukan per contoh.",
        "Subbab ini melanjutkan Subbab C dan menjadi dasar pemilihan aturan.",
        "Membandingkan Simpson n = 4 dengan trapesium n = 8 lalu menyimpulkan Simpson lebih buruk.",
        S2,
    ),
    s(
        "Menaksir galat Simpson dan memperbaiki hasil",
        "Pembaca mampu menaksir galat Simpson dan memperbaiki taksiran dengan selisih dua langkah.",
        ["Selisih dua langkah", "Faktor lima belas", "Perbaikan hasil"],
        "Galat Simpson kira-kira seperlima belas selisih antara taksiran berlangkah kasar dan halus. Menambahkan koreksi itu "
        "ke taksiran halus memberi hasil yang jauh lebih teliti.",
        "Hitung dua taksiran, ambil selisihnya, bagi lima belas, lalu tambahkan ke taksiran halus.",
        "Contoh: S₄ = 0,7468554 dan S₈ = 0,7468261 memberi koreksi 0,00000195 sehingga hasil perbaikan 0,74682417, sangat "
        "dekat acuan 0,7468241. Latihan: terapkan pada fungsi lain.",
        "Pembahasan tidak membahas ekstrapolasi berulang; satu tingkat koreksi dianggap cukup.",
        "Subbab ini melanjutkan Subbab D dan menutup rangkaian aturan integral.",
        "Membagi selisih dengan lima, bukan lima belas, sehingga koreksinya terlalu besar.",
        S3,
    ),
    s(
        "Memilih aturan untuk ketelitian yang diminta",
        "Pembaca mampu memilih antara trapesium dan Simpson berdasarkan ketelitian dan usaha hitung.",
        ["Ketelitian yang diminta", "Jumlah titik tersedia", "Kemudahan data"],
        "Trapesium dipilih bila data hanya tersedia pada sedikit titik atau bila fungsi kurang mulus. Simpson dipilih bila "
        "ketelitian tinggi diperlukan dan fungsi cukup mulus.",
        "Periksa ketelitian yang diminta, hitung perkiraan galat tiap aturan, lalu pilih aturan yang paling ekonomis.",
        "Contoh: untuk empat angka benar pada e^{−x²}, Simpson n = 8 sudah memadai sedangkan trapesium memerlukan n jauh "
        "lebih besar. Latihan: tentukan aturan untuk tiga angka benar.",
        "Pembahasan tidak membahas fungsi tak mulus berkeping; pemilihan dibatasi pada fungsi mulus.",
        "Subbab ini menutup Bab 7 dan menyambung ke analisis galat Bab 8.",
        "Memilih Simpson untuk data yang titiknya tidak berjarak sama.",
        S1,
    ),
    s(
        "Fungsi berpuncak tajam dan batas keberlakuan Simpson",
        "Pembaca mampu mengenali bentuk fungsi yang membuat keunggulan Simpson berkurang.",
        ["Puncak sempit di dalam selang", "Turunan keempat besar", "Pilihan aturan lain"],
        "Simpson mengandaikan fungsi cukup mulus pada setiap pasangan subselang. Bila fungsi memiliki puncak sempit, busur "
        "parabola pada subselang itu tidak mampu mengikutinya dan galatnya membesar.",
        "Periksa bentuk grafik, cari puncak sempit, bila ada perhalus langkah di sekitar puncak atau pakai aturan trapesium "
        "dengan langkah kecil.",
        "Contoh: fungsi berpuncak sempit di dekat 0,5 memerlukan n jauh lebih besar daripada yang diperkirakan rumus galat "
        "berbasis turunan keempat maksimum. Latihan: bandingkan hasil n = 8 dan n = 16 pada fungsi semacam itu.",
        "Pembahasan tidak membahas aturan adaptif yang memusatkan titik di sekitar puncak; gejalanya yang ditunjukkan.",
        "Subbab ini melengkapi Subbab C sampai E dan menutup Bab 7.",
        "Menganggap batas galat Simpson selalu terpenuhi tanpa memeriksa kemulusan fungsi.",
        S2,
    ),
)
