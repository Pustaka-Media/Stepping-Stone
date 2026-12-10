# -*- coding: utf-8 -*-
"""bab32_c15.py — Bab 15 Buku 32: Kesalahan Umum Deret Taylor dan Penulisan Galat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 catatan peringatan deret Taylor."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, bagian kesalahan lazim pada ekspansi dan galat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 peringatan pada penulisan galat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, catatan kekeliruan mahasiswa."

BAB = bab(
    "Kesalahan Umum Deret Taylor dan Penulisan Galat",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada pengembangan deret Taylor dan penulisan batas galat.",
    "Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun agar pembaca "
    "dapat kembali ke sumbernya.",
    s(
        "Faktorial yang terlewat dan salah pangkat",
        "Pembaca mampu memeriksa pembagi faktorial dan bentuk pangkat pada deret yang ditulis.",
        ["Pembagi k!", "Pangkat (x − a)^k", "Pemeriksaan koefisien pertama"],
        "Dua kekeliruan tersering adalah melupakan pembagi faktorial dan menulis x^k padahal pusatnya bukan nol. Keduanya "
        "menghasilkan koefisien yang tampak wajar tetapi salah.",
        "Periksa faktorial dan pangkatnya, lalu cocokkan koefisien pertama dengan nilai fungsi di pusat.",
        "Contoh: penulisan sin x = x − x³ + ... salah karena kehilangan pembagi 6. Latihan: perbaiki penulisan deret "
        "cos x yang kehilangan pembagi 2.",
        "Pembahasan tidak menuntut pemeriksaan seluruh suku; dua suku pertama sudah menangkap banyak kekeliruan.",
        "Subbab ini merujuk pada Bab 2 Subbab E dan menjadi peringatan pertama bab ini.",
        "Memeriksa hanya suku pertama sehingga kesalahan pada suku berikutnya lolos.",
        S2,
    ),
    s(
        "Batas galat yang tidak sah",
        "Pembaca mampu memeriksa kesahihan batas M yang dipakai pada sisa Lagrange.",
        ["M di seluruh selang", "Arah ketaksamaan", "Pemeriksaan kewajaran"],
        "Batas galat tidak sah bila M hanya diambil di pusat atau bila arah ketaksamaannya terbalik. Batas yang sah harus "
        "berlaku untuk setiap titik pada selang.",
        "Tentukan selangnya, cari batas M di seluruh selang, lalu periksa bahwa batasnya lebih besar dari galat sebenarnya.",
        "Contoh: memakai M = 1 untuk e^x pada [0;1] tidak sah karena e^1 melebihi 1. Latihan: tentukan M yang sah untuk "
        "selang itu.",
        "Pembahasan tidak menuntut batas terketat; kesahihan yang dinilai.",
        "Subbab ini merujuk pada Bab 7 Subbab C dan D.",
        "Mengambil nilai fungsi di pusat sebagai batas atas seluruh selang.",
        S1,
    ),
    s(
        "Menyimpulkan kesetaraan tanpa memeriksa sisa",
        "Pembaca mampu menghindari penyimpulan kesetaraan yang melampaui bukti.",
        ["Syarat sisa menuju nol", "Kesimpulan per selang", "Peringatan contoh tandingan"],
        "Kesetaraan fungsi dan deret Taylor menuntut sisa menuju nol. Menyimpulkannya hanya dari kesamaan koefisien "
        "mengabaikan syarat itu dan dapat salah pada fungsi khusus.",
        "Periksa sisa menuju nol, tentukan selangnya, lalu tulis kesimpulan yang sesuai.",
        "Contoh: menyimpulkan e^x sama dengan deretnya di semua titik menuntut pemeriksaan batas sisa. Latihan: jelaskan "
        "mengapa contoh tandingan Bab 10 menjadi peringatan.",
        "Pembahasan tidak membahas kasus lanjut di luar contoh tandingan Bab 10.",
        "Subbab ini merujuk pada Bab 9 Subbab A dan Bab 10 Subbab E.",
        "Menuliskan tanda sama dengan tanpa menyebut alasan sisa menuju nol.",
        S3,
    ),
    s(
        "Salah menafsirkan suku pertama sisa",
        "Pembaca mampu menentukan suku pertama sisa dan arah galatnya.",
        ["Suku ke-(n+1)", "Tanda galat", "Pemotongan yang tepat"],
        "Suku pertama sisa adalah suku berorde n+1, bukan suku ke-n yang terakhir dijumlahkan. Arah galat mengikuti tanda "
        "suku itu.",
        "Tandai suku terakhir yang dijumlahkan, ambil suku berikutnya, lalu tentukan tandanya.",
        "Contoh: T_3 cos x memuat sampai suku berpangkat tiga yang koefisiennya nol, sehingga sisa pertamanya justru "
        "berorde empat, yaitu x⁴/24. Latihan: tentukan sisa pertama T_2 sin x.",
        "Pembahasan tidak menuntut penyelidikan suku berkoefisien nol; cukup diperiksa orde berikutnya yang tidak nol.",
        "Subbab ini merujuk pada Bab 7 Subbab B dan Bab 8 Subbab D.",
        "Mengambil suku terakhir yang dijumlahkan sebagai batas galat.",
        S4,
    ),
    s(
        "Kekeliruan pada pemilihan pusat",
        "Pembaca mampu menilai pemilihan pusat dan akibatnya pada banyaknya suku.",
        ["Jarak ke pusat", "Jumlah suku", "Perbaikan pilihan"],
        "Pusat yang jauh dari sasaran menuntut banyak suku untuk mencapai toleransi. Pemilihan pusat yang dekat biasanya "
        "menurunkan orde yang diperlukan.",
        "Hitung jarak sasaran ke pusat, taksir orde yang diperlukan, lalu pindahkan pusat bila ordenya terlalu tinggi.",
        "Contoh: menghampiri ln(1,5) jauh lebih hemat dengan pusat 1 daripada pusat 0. Latihan: bandingkan orde untuk "
        "kedua pilihan.",
        "Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.",
        "Subbab ini merujuk pada Bab 1 Subbab D dan Bab 8 Subbab C.",
        "Mempertahankan pusat nol untuk sasaran yang jauh lalu menambah orde berkali-kali.",
        S2,
    ),
    s(
        "Kekeliruan pada batas daerah",
        "Pembaca mampu memeriksa batas daerah pengembangan sebelum memakai hasilnya.",
        ["Radius dari singularitas", "Selang bergeser", "Pemeriksaan titik ujung"],
        "Batas daerah ditentukan oleh jarak ke singularitas dan bergeser bersama pusat. Memakai hasil di luar batas itu "
        "menghasilkan nilai yang menyimpang tanpa peringatan.",
        "Tentukan singularitasnya, hitung jaraknya ke pusat, tulis selangnya, lalu periksa titik yang dipakai ada di "
        "dalamnya.",
        "Contoh: ln(1 + x) tidak boleh dipakai di x = −1,5. Latihan: periksa keabsahan pemakaian di x = 1.",
        "Pembahasan tidak membahas fungsi dengan beberapa singularitas sekaligus.",
        "Subbab ini menutup Bab 15 dan menyambung ke peta keputusan Bab 16.",
        "Memakai deret di luar selang berlakunya lalu menyebut hasilnya sebagai nilai fungsi.",
        S1,
    ),
)
