# -*- coding: utf-8 -*-
"""bab30_c04.py — Bab 4 Buku 30: Sifat Dasar Deret Konvergen."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 sifat deret konvergen."
S2 = "Paul's Online Math Notes, *Calculus II — Series Basics*, sifat kelinieran dan pengaruh banyak suku."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 sifat aljabar deret."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret yang berubah jumlah karena perubahan suku hingga."

BAB = bab(
    "Sifat Dasar Deret Konvergen",
    "Bab ini menghimpun sifat yang boleh dipakai pada deret konvergen: kelinieran, ketidakterpengaruhan suku hingga, "
    "dan akibat pengabaian sisa.",
    "Semua sifat berlaku untuk deret konvergen. Pada deret divergen, pemisahan atau penggabungan suku dapat mengubah "
    "kesimpulan, sehingga syarat ini wajib disebut.",
    s(
        "Kelinieran deret konvergen",
        "Pembaca mampu mengalikan dan menjumlahkan deret konvergen dengan benar.",
        ["Kelipatan konstanta", "Jumlah dua deret", "Syarat kedua konvergen"],
        "Bila ∑ a_k dan ∑ b_k konvergen maka ∑ (c a_k) konvergen dengan jumlah c ∑ a_k, dan ∑ (a_k + b_k) konvergen "
        "dengan jumlah jumlah keduanya.",
        "Periksa kekonvergenan kedua deret, keluarkan konstanta atau pisahkan penjumlahan, lalu hitung jumlahnya.",
        "Contoh: ∑ (2/3^k + 1/2^k) berjumlah 2·(1/2) + 1 = 2. Latihan: hitung ∑ (3/4^k − 1/5^k).",
        "Pembahasan tidak memisahkan deret yang salah satunya divergen; kasus itu dinyatakan tidak sah.",
        "Subbab ini melanjutkan definisi Bab 3 dan menjadi bekal operasi pada Bab 19.",
        "Memisahkan deret divergen menjadi dua bagian lalu menyimpulkan jumlah berhingga.",
        S2,
    ),
    s(
        "Suku hingga tidak mengubah kekonvergenan",
        "Pembaca mampu menjelaskan mengapa penambahan atau pengurangan suku berhingga tidak mengubah sifat konvergensi.",
        ["Perubahan jumlah parsial", "Sifat tetap", "Perubahan nilai jumlah"],
        "Menambah atau membuang suku berhingga hanya menggeser jumlah parsial dengan konstanta, sehingga kekonvergenan "
        "tidak berubah. Nilai jumlahnya berubah sebesar konstanta itu.",
        "Tandai suku yang dibuang, hitung jumlahnya, lalu kaitkan nilai jumlah baru dengan jumlah lama.",
        "Contoh: ∑ dari k = 1 sampai tak hingga 1/2^k = 1, sedangkan mulai k = 3 jumlahnya 1/4. Latihan: hitung jumlah "
        "∑ 1/3^k mulai k = 2.",
        "Pembahasan tidak membahas pembuangan suku tak berhingga; kasus itu justru dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar pergeseran indeks pada Bab 12.",
        "Menyimpulkan deret divergen karena suku awalnya besar, padahal suku-suku awalnya berhingga banyaknya.",
        S1,
    ),
    s(
        "Pengaruh pengabaian sisa",
        "Pembaca mampu menaksir galat yang timbul saat deret dihentikan pada suku ke-N.",
        ["Sisa deret", "Batas galat", "Pemilihan N"],
        "Menghentikan deret pada suku ke-N menimbulkan sisa, yaitu jumlah suku-suku setelahnya. Besar sisa menentukan "
        "ketelitian taksiran dan sering dipakai untuk memilih N.",
        "Tulis sisanya, taksir batasnya dengan deret pembanding, lalu pilih N agar batas itu di bawah toleransi.",
        "Contoh: untuk ∑ 1/2^k, sisa setelah N suku adalah 1/2^N sehingga N = 10 memberi galat di bawah 0,001. Latihan: "
        "taksir N agar galat ∑ 1/3^k di bawah 10⁻⁴.",
        "Pembahasan tidak menuntut taksiran sisa yang rumit; hanya deret geometri dan deret yang dapat dibandingkan.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan penaksiran jumlah pada Bab 19.",
        "Menganggap sisa deret konvergen selalu lebih kecil dari suku terakhir tanpa memeriksa tandanya.",
        S3,
    ),
    s(
        "Sifat yang tidak boleh dipindahkan ke deret divergen",
        "Pembaca mampu menunjukkan contoh pengelompokan suku yang mengubah hasil pada deret divergen.",
        ["Pengelompokan bebas", "Hasil yang berubah", "Peringatan"],
        "Pada deret divergen, pengelompokan suku dapat mengubah hasil. Deret 1 − 1 + 1 − 1 + ... dapat dibuat menuju 1 "
        "atau 0 hanya dengan mengubah pengelompokannya.",
        "Tulis dua pengelompokan berbeda, hitung jumlah parsialnya, lalu bandingkan hasilnya.",
        "Contoh: (1 − 1) + (1 − 1) + ... memberi 0, sedangkan 1 − (1 − 1) − (1 − 1) − ... memberi 1. Latihan: susun "
        "satu pengelompokan lain untuk deret yang sama.",
        "Pembahasan tidak membahas deret yang konvergen mutlak; topik itu ada pada Bab 14.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 16.",
        "Mengelompokkan suku deret divergen lalu menyimpulkan jumlahnya seperti pada deret konvergen.",
        S4,
    ),
    s(
        "Sifat kelinieran pada deret yang berindeks bergeser",
        "Pembaca mampu menyamakan indeks dua deret sebelum menjumlahkannya.",
        ["Penyamaan indeks", "Pergeseran suku umum", "Penjumlahan sah"],
        "Dua deret hanya dapat dijumlahkan suku demi suku setelah indeksnya disamakan. Pergeseran indeks menuntut "
        "penyesuaian suku umum agar nilainya tetap.",
        "Geser indeks salah satu deret, sesuaikan suku umumnya, periksa dua suku pertama, lalu jumlahkan.",
        "Contoh: ∑ dari k=1 1/2^k dan ∑ dari k=0 1/2^{k+1} sama-sama bernilai 1. Latihan: samakan indeks "
        "∑ dari k=1 1/3^k dengan ∑ dari k=0 1/3^{k+2}.",
        "Pembahasan tidak memakai pergeseran lebih dari satu langkah; cukup satu pergeseran.",
        "Subbab ini menutup Bab 4 dan menyambung ke uji keharusan Bab 5.",
        "Menjumlahkan dua deret dengan indeks berbeda tanpa menyesuaikan suku umumnya.",
        S2,
    ),
)
