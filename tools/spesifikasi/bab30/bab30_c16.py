# -*- coding: utf-8 -*-
"""bab30_c16.py — Bab 16 Buku 30: Kesalahan Umum pada Deret Tak Hingga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 catatan peringatan pada uji deret."
S2 = "Paul's Online Math Notes, *Calculus II — Series Basics*, bagian kesalahan lazim pada deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 peringatan pada pemakaian uji."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, catatan kesalahan mahasiswa pada deret."

BAB = bab(
    "Kesalahan Umum pada Deret Tak Hingga",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada uji konvergensi dan menunjukkan cara memeriksa diri "
    "agar kekeliruan itu tidak lolos.",
    "Bab ini tidak menambah uji baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun, sehingga pembaca "
    "dapat kembali ke sumbernya.",
    s(
        "Menyimpulkan konvergensi dari suku menuju nol",
        "Pembaca mampu menghindari kekeliruan terbesar pada deret, yaitu membalik arah uji divergensi.",
        ["Syarat perlu bukan cukup", "Contoh harmonik", "Pemeriksaan lanjutan"],
        "Suku yang menuju nol hanya syarat perlu. Deret harmonik menunjukkan syarat itu tidak cukup, sehingga setelah "
        "limit suku nol, pemeriksaan wajib dilanjutkan dengan uji lain.",
        "Hitung limit suku umum, bila nol jangan berhenti, lalu pilih uji sesuai bentuk deretnya.",
        "Contoh: ∑ 1/k memberi suku menuju 0 tetapi deretnya divergen. Latihan: lanjutkan pemeriksaan "
        "∑ 1/(k ln k) setelah suku umumnya menuju nol.",
        "Pembahasan tidak mengulang bukti harmonik; buktinya ada pada Bab 3 Subbab C dan Bab 6 Subbab D.",
        "Subbab ini merujuk pada Bab 5 Subbab C dan menjadi peringatan pertama bab ini.",
        "Menuliskan 'suku menuju nol maka deret konvergen' sebagai kesimpulan akhir.",
        S2,
    ),
    s(
        "Memakai uji rasio pada deret yang tidak cocok",
        "Pembaca mampu mengenali deret yang uji rasionya berakhir tanpa kesimpulan.",
        ["Kasus L = 1", "Deret p dan deret rasional", "Peralihan uji"],
        "Uji rasio gagal pada deret p dan deret rasional karena L = 1. Menyimpulkan konvergensi dari kasus itu adalah "
        "kekeliruan yang sering terjadi.",
        "Hitung L, bila L = 1 hentikan uji rasio, lalu lanjutkan dengan uji banding atau uji p.",
        "Contoh: ∑ 1/k³ memberi L = 1 tetapi deretnya konvergen menurut uji p. Latihan: perbaiki pemeriksaan "
        "∑ 1/(k² + 1) yang berhenti di uji rasio.",
        "Pembahasan tidak membahas uji lanjutan di luar cakupan; pilihan dibatasi uji yang sudah dibangun.",
        "Subbab ini merujuk pada Bab 10 Subbab E dan Bab 12 Subbab C.",
        "Melanjutkan perhitungan dari L = 1 lalu menyimpulkan konvergensi.",
        S1,
    ),
    s(
        "Membalik arah uji perbandingan",
        "Pembaca mampu memeriksa arah ketaksamaan sebelum menyimpulkan.",
        ["Arah konvergen", "Arah divergen", "Pembanding yang salah arah"],
        "Arah ketaksamaan menentukan kesimpulan. Perbandingan dengan deret konvergen hanya berguna bila suku deret yang "
        "diuji lebih kecil, dan sebaliknya untuk divergensi.",
        "Tandai arah ketaksamaannya, periksa sifat pembandingnya, lalu pastikan kombinasi keduanya memang menghasilkan "
        "kesimpulan yang dituju.",
        "Contoh: membandingkan ∑ 1/k dengan 1/k² yang lebih kecil tidak membuktikan apa pun. Latihan: perbaiki "
        "perbandingan untuk ∑ 1/(k + 1).",
        "Pembahasan tidak menuntut ketaksamaan terketat; hanya arah yang benar.",
        "Subbab ini merujuk pada Bab 7 Subbab A dan Bab 8 Subbab D.",
        "Memakai pembanding yang lebih kecil untuk membuktikan konvergensi.",
        S3,
    ),
    s(
        "Mengabaikan syarat uji akar dan uji integral",
        "Pembaca mampu memeriksa syarat fungsi dan syarat suku sebelum memakai uji.",
        ["Syarat monoton", "Syarat positif", "Akibat syarat yang dilanggar"],
        "Uji integral menuntut fungsi positif dan menurun, sedangkan uji akar dan rasio menuntut suku tak nol. Syarat "
        "yang dilanggar membuat kesimpulan uji tidak berlaku.",
        "Periksa syarat tiap uji lebih dahulu, catat hasilnya, lalu jalankan uji hanya bila syaratnya terpenuhi.",
        "Contoh: uji integral pada fungsi yang naik lalu turun memerlukan pembatasan selang. Latihan: periksa syarat uji "
        "untuk ∑ k e^{−k}.",
        "Pembahasan tidak membahas syarat yang lebih halus daripada yang disebutkan; cukup syarat baku tiap uji.",
        "Subbab ini merujuk pada Bab 6 Subbab A dan Bab 11 Subbab A.",
        "Memakai uji integral pada fungsi yang tidak monoton tanpa membatasi selangnya.",
        S4,
    ),
    s(
        "Kekeliruan pada deret berganti tanda",
        "Pembaca mampu menghindari penyimpulan divergensi dari kegagalan uji kebergantian.",
        ["Uji kebergantian tidak menolak", "Peran uji divergensi", "Penulisan jenis konvergensi"],
        "Uji kebergantian hanya membuktikan konvergensi. Kegagalannya tidak berarti divergensi, sehingga penolakan harus "
        "memakai uji divergensi atau bukti lain.",
        "Periksa limit suku mutlaknya, bila tidak nol tolak dengan uji divergensi, bila nol nyatakan bahwa uji "
        "kebergantian tidak menyimpulkan apa pun.",
        "Contoh: deret dengan b_k = (2 + (−1)^k)/k tidak dapat ditolak lewat uji kebergantian. Latihan: tentukan "
        "kesimpulan yang sah untuk deret itu.",
        "Pembahasan tidak membahas deret berganti tanda yang rumit di luar contoh baku.",
        "Subbab ini merujuk pada Bab 13 Subbab D dan menjadi peringatan terakhir bab ini.",
        "Menyimpulkan divergensi dari kegagalan kemenurunan b_k.",
        S2,
    ),
    s(
        "Kekeliruan mencampur jumlah dan suku",
        "Pembaca mampu menjaga batas antara nilai jumlah deret dan nilai sukunya.",
        ["Jumlah deret", "Suku tunggal", "Kesalahan satuan dan tafsir"],
        "Jumlah deret dan suku tunggal memiliki arti berbeda. Menyamakan keduanya menimbulkan kesalahan tafsir, "
        "terutama pada penaksiran sisa dan penerapan.",
        "Tandai objek yang dihitung, tulis satuannya, lalu periksa apakah hasilnya masuk akal sebagai jumlah atau suku.",
        "Contoh: pada deret geometri 1/2 + 1/4 + ... jumlahnya 1, bukan 1/2. Latihan: periksa tafsiran hasil pada satu "
        "soal penerapan.",
        "Pembahasan tidak membahas kesalahan satuan pada bidang lain; fokus pada deret.",
        "Subbab ini menutup Bab 16 dan menyambung ke latihan terpadu Bab 17.",
        "Menuliskan jumlah deret sama dengan suku terakhirnya.",
        S1,
    ),
)
