# -*- coding: utf-8 -*-
"""bab29_c15.py — Bab 15 Buku 29: Latihan Membangun Bukti Kekonvergenan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 latihan pembuktian limit barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh penyusunan bukti epsilon-N sederhana."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 latihan barisan monoton terbatas."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, latihan memilih alat bukti."

BAB = bab(
    "Latihan Membangun Bukti Kekonvergenan",
    "Bab ini melatih penyusunan bukti singkat untuk tiga jenis pertanyaan: menetapkan nilai limit, menjamin "
    "keberadaan limit, dan menolak kekonvergenan.",
    "Bukti yang disusun tidak dituntut sepanjang bukti formal penuh. Yang dinilai adalah pilihan alat, urutan langkah, "
    "dan kelengkapan syarat.",
    s(
        "Kerangka bukti nilai limit",
        "Pembaca mampu menyusun bukti tiga langkah untuk barisan yang limitnya dapat dihitung langsung.",
        ["Tebak nilai limit", "Sederhanakan bentuk", "Tutup dengan aturan yang sah"],
        "Bukti nilai limit berjalan dari tebakan, penyederhanaan, lalu penutup dengan sifat aritmetika atau apitan. "
        "Setiap langkah harus menyebut sifat yang dipakai agar tidak tampak sebagai manipulasi bebas.",
        "Tulis calon nilai, sederhanakan suku umum, sebut sifat yang dipakai, lalu tutup dengan kesimpulan.",
        "Contoh: untuk (2n + 1)/(n + 3) bukti ditutup dengan sifat hasil bagi setelah penyebut dibagi n. Latihan: susun "
        "kerangka bukti untuk (5n² − 1)/(n² + 2).",
        "Pembahasan tidak menuntut penulisan kuantor secara formal; cukup alasan yang dapat diperiksa.",
        "Subbab ini merangkum Bab 6 dan Bab 10 menjadi satu kerangka kerja.",
        "Menutup bukti dengan kata 'jelas' tanpa menyebut sifat yang dipakai.",
        S1,
    ),
    s(
        "Kerangka bukti keberadaan limit",
        "Pembaca mampu menyusun bukti keberadaan limit lewat kemonotonan dan keterbatasan.",
        ["Periksa kenaikan", "Periksa batas atas", "Sebut teorema penjamin"],
        "Bukti keberadaan limit menuntut dua pemeriksaan, yaitu arah barisan dan batasnya, lalu penyebutan teorema "
        "yang menjamin kekonvergenan. Nilai limit tidak perlu dicari pada tahap ini.",
        "Tunjukkan a_{n+1} − a_n bertanda tetap, tunjukkan batas eksplisit, sebut teorema, lalu simpulkan konvergen.",
        "Contoh: a_n = 2 − 1/n naik karena selisihnya positif dan terbatas oleh 2 sehingga konvergen. Latihan: susun "
        "bukti untuk b_n = 3 − 1/√n.",
        "Pembahasan tidak mengulang bukti teoremanya; rujukannya pada Bab 4 Subbab A.",
        "Subbab ini memakai teorema Bab 4 dan menjadi bekal bukti nilai limit pada barisan rekursif.",
        "Menyimpulkan nilai limit dari bukti keberadaan tanpa langkah tambahan.",
        S3,
    ),
    s(
        "Kerangka bukti penolakan kekonvergenan",
        "Pembaca mampu menyusun bukti bahwa suatu barisan divergen dengan dua cara yang sah.",
        ["Uji dua sub-barisan", "Tunjukkan suku tak terbatas", "Sebut alasan yang dipakai"],
        "Kekonvergenan ditolak dengan menunjukkan dua sub-barisan berbeda limit, atau dengan menunjukkan suku-sukunya "
        "melewati setiap batas. Kedua cara sah, tetapi tidak boleh dicampur dalam satu langkah.",
        "Pilih cara, susun dua sub-barisan atau tunjukkan ketakterbatasan, lalu simpulkan divergensinya.",
        "Contoh: (−1)^n ditolak lewat sub-barisan genap dan ganjil; n² ditolak lewat ketakterbatasan. Latihan: tolak "
        "kekonvergenan n/(n + (−1)^n).",
        "Pembahasan tidak memakai ciri Cauchy untuk menolak kekonvergenan; alat itu disiapkan pada Bab 12.",
        "Subbab ini melanjutkan kerangka pada Subbab A dan memakai sub-barisan Bab 12 Subbab B.",
        "Menyimpulkan divergensi dari satu sub-barisan saja tanpa memperhatikan sub-barisan lainnya.",
        S4,
    ),
    s(
        "Bukti dengan sifat urutan dan ketaksamaan",
        "Pembaca mampu menyusun bukti perbandingan limit yang memakai ketaksamaan suku.",
        ["Ketaksamaan yang sah", "Kedua limit ada", "Kesimpulan tidak tegas"],
        "Bukti lewat ketaksamaan menuntut ketaksamaan yang berlaku untuk semua n besar dan kedua limit yang berhingga. "
        "Kesimpulan yang diperoleh selalu berbentuk tidak tegas.",
        "Tulis ketaksamaan, sebutkan berlakunya untuk n besar, hitung kedua limit, lalu simpulkan perbandingannya.",
        "Contoh: karena 1 − 1/n < 1 + 1/n maka limitnya memenuhi 1 ≤ 1. Latihan: susun bukti perbandingan untuk "
        "2 − 1/n² dan 2 + 1/n.",
        "Pembahasan tidak menuntut penentuan ambang N; cukup dinyatakan berlaku untuk n besar.",
        "Subbab ini melanjutkan Subbab A dan memakai sifat urutan Bab 11.",
        "Menuliskan kesimpulan dengan tanda tegas sehingga buktinya melampaui apa yang dibuktikan.",
        S2,
    ),
    s(
        "Memeriksa bukti sendiri",
        "Pembaca mampu menilai bukti yang sudah ditulis dan menemukan langkah yang tidak sah.",
        ["Pemeriksaan syarat tiap langkah", "Pemeriksaan arah kesimpulan", "Pemeriksaan kelengkapan"],
        "Bukti diperiksa dengan tiga pertanyaan: apakah syarat tiap sifat dipenuhi, apakah arah kesimpulannya sesuai, "
        "dan apakah semua yang diklaim benar-benar sudah ditunjukkan.",
        "Baca bukti baris demi baris, tandai sifat yang dipakai, periksa syaratnya, lalu perbaiki langkah yang tidak sah.",
        "Contoh: bukti yang memakai hasil bagi padahal penyebutnya menuju nol perlu diganti dengan penyederhanaan. "
        "Latihan: periksa bukti buatan sendiri pada Subbab A sampai D.",
        "Pembahasan tidak menilai gaya penulisan; yang dinilai kesahihan langkah dan kelengkapan syarat.",
        "Subbab ini menutup Bab 15 dan menyambung ke pengantar deret pada Bab 16.",
        "Melewatkan pemeriksaan syarat karena langkahnya tampak masuk akal.",
        S1,
    ),
)
