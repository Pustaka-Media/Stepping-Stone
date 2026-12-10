# -*- coding: utf-8 -*-
"""bab29_c17.py — Bab 17 Buku 29: Kesalahan Umum pada Barisan dan Kekonvergenan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 catatan peringatan pada limit barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian common mistakes pada barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 peringatan pada pembuktian limit."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, catatan kesalahan lazim mahasiswa."

BAB = bab(
    "Kesalahan Umum pada Barisan dan Kekonvergenan",
    "Bab ini menghimpun kekeliruan yang paling sering muncul saat menentukan limit dan membuktikan kekonvergenan, "
    "lalu menunjukkan cara memeriksa diri agar kekeliruan itu tidak lolos.",
    "Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang sebenarnya dibangun, sehingga "
    "pembaca dapat kembali ke sumbernya.",
    s(
        "Menyimpulkan limit dari beberapa suku awal",
        "Pembaca mampu mengenali kekeliruan menebak limit dari suku-suku awal dan memeriksa perilaku jangka panjangnya.",
        ["Suku awal tidak menentukan limit", "Contoh barisan yang menipu", "Pemeriksaan indeks besar"],
        "Nilai beberapa suku awal tidak menentukan limit barisan. Barisan dapat tampak menuju satu nilai pada suku-suku "
        "kecil lalu berbelok karena bentuk suku umumnya.",
        "Hitung suku pada indeks yang jauh lebih besar, periksa bentuk suku umumnya, lalu simpulkan dari bentuk itu.",
        "Contoh: pada a_n = (1 + 1/n)^n suku awal 2; 2,25; 2,49 tampak lambat, tetapi limitnya e ≈ 2,718. Latihan: hitung "
        "suku ke-100 barisan itu.",
        "Pembahasan tidak membahas barisan yang suku awalnya dirancang khusus menipu; contoh diambil dari barisan baku.",
        "Subbab ini merujuk pada Bab 2 Subbab A dan menjadi peringatan bagi latihan pada Bab 19.",
        "Menetapkan limit sama dengan nilai suku ke-5 karena angkanya sudah dekat.",
        S2,
    ),
    s(
        "Menganggap terbatas berarti konvergen",
        "Pembaca mampu membedakan keterbatasan dari kekonvergenan dan memberi contoh pembedanya.",
        ["Terbatas tetapi divergen", "Contoh (−1)^n", "Syarat tambahan yang diperlukan"],
        "Barisan terbatas belum tentu konvergen; (−1)^n terbatas tetapi berayun. Keterbatasan baru memberi kekonvergenan "
        "bila disertai kemonotonan seperti pada teorema Bab 4.",
        "Periksa keterbatasan, periksa kemonotonan atau sub-barisannya, lalu simpulkan hanya bila syaratnya lengkap.",
        "Contoh: (−1)^n terbatas dan divergen, sedangkan 1 − 1/n terbatas dan konvergen. Latihan: klasifikasikan "
        "sin(n) terhadap kedua sifat itu.",
        "Pembahasan tidak memakai contoh barisan yang terbatas dan monoton sebagian; cukup kasus baku.",
        "Subbab ini merujuk pada Bab 4 Subbab A dan Bab 2 Subbab D.",
        "Memakai teorema monoton terbatas pada barisan yang tidak monoton.",
        S4,
    ),
    s(
        "Kekeliruan pada pembagian pangkat tertinggi",
        "Pembaca mampu memeriksa langkah pembagian dan menemukan pembagian yang tidak seragam.",
        ["Bagi semua suku", "Pangkat yang dipakai", "Bentuk akar yang perlu hati-hati"],
        "Membagi pangkat tertinggi harus dilakukan pada seluruh suku pembilang dan penyebut. Pada bentuk akar, membagi "
        "di dalam akar menuntut penyesuaian pangkat.",
        "Tentukan pangkat tertinggi, bagi setiap suku, sederhanakan termasuk akarnya, lalu hitung limit tiap bagian.",
        "Contoh: (√(n² + 1))/(3n) dibagi n menjadi √(1 + 1/n²)/3 sehingga limitnya 1/3. Latihan: hitung limit "
        "(√(4n² + n))/(2n + 1).",
        "Pembahasan tidak memakai notasi limit parsial; langkah ditulis utuh agar mudah diperiksa.",
        "Subbab ini merujuk pada Bab 6 Subbab D dan Bab 8 Subbab B.",
        "Membagi sebagian suku saja sehingga bentuk barunya tidak setara dengan bentuk asal.",
        S1,
    ),
    s(
        "Kekeliruan pada bentuk tak tentu",
        "Pembaca mampu menghindari pemakaian aturan pada bentuk yang tidak memenuhi syarat.",
        ["Bukan 0/0 atau ∞/∞", "Salah menerapkan L'Hôpital", "Lupa mengembalikan logaritma"],
        "Aturan L'Hôpital hanya berlaku pada bentuk 0/0 dan ∞/∞, dan pemakaian logaritma harus diakhiri dengan "
        "pengembalian lewat eksponensial. Melupakan salah satu syarat membuat hasilnya salah.",
        "Periksa bentuknya, catat aturan yang dipakai, jalankan, lalu periksa apakah ada langkah pengembalian yang terlewat.",
        "Contoh: (n + 1)/n bukan ∞/∞ yang perlu L'Hôpital karena langsung menuju 1. Latihan: periksa apakah "
        "n^{1/n} dapat diselesaikan tanpa logaritma.",
        "Pembahasan tidak membahas bentuk tak tentu yang lebih rumit daripada lima bentuk baku pada Bab 14.",
        "Subbab ini merujuk pada Bab 14 Subbab B sampai E.",
        "Menerapkan L'Hôpital pada bentuk 1·∞ sehingga hasilnya tidak sah.",
        S3,
    ),
    s(
        "Kekeliruan pada penulisan bukti",
        "Pembaca mampu mengenali bukti yang melompat atau memakai kesimpulan sebagai alasan.",
        ["Penalaran melingkar", "Syarat yang tidak disebut", "Kesimpulan melampaui bukti"],
        "Bukti menjadi tidak sah bila memakai nilai limit sebelum keberadaannya dijamin, tidak menyebut syarat, atau "
        "menyimpulkan lebih dari yang ditunjukkan. Ketiga kekeliruan ini paling sering muncul pada barisan rekursif.",
        "Periksa urutan klaim, tandai tempat nilai limit dipakai, pastikan keberadaannya sudah dijamin, lalu periksa "
        "cakupan kesimpulannya.",
        "Contoh: menulis L = √(2 + L) tanpa lebih dahulu menunjukkan barisannya konvergen adalah penalaran melingkar. "
        "Latihan: perbaiki urutan bukti itu.",
        "Pembahasan tidak masuk ke pemeriksaan formal kuantor; cukup pemeriksaan urutan dan syarat.",
        "Subbab ini merujuk pada Bab 9 Subbab D dan Bab 15 Subbab A sampai E.",
        "Memakai nilai limit sebagai alasan keberadaan limit itu sendiri.",
        S2,
    ),
    s(
        "Kekeliruan mencampur barisan dan deret",
        "Pembaca mampu menjaga batas antara pertanyaan barisan dan pertanyaan deret.",
        ["Suku umum versus jumlah", "Deret harmonik sebagai contoh", "Penulisan yang membingungkan"],
        "Pertanyaan deret tidak dijawab oleh limit suku umumnya. Deret harmonik memiliki suku menuju nol tetapi "
        "jumlahnya divergen, sehingga batas antara kedua pertanyaan harus dijaga.",
        "Tentukan objek pertanyaannya, tulis objek yang dihitung, lalu gunakan kriteria yang sesuai dengan objek itu.",
        "Contoh: pernyataan '1/n → 0' benar, sedangkan 'jumlah 1/n berhingga' salah. Latihan: tandai pernyataan yang "
        "keliru pada satu daftar soal campuran.",
        "Pembahasan tidak memakai uji deret; uji itu menjadi isi Buku 30.",
        "Subbab ini merujuk pada Bab 16 Subbab F dan menjadi jembatan ke Buku 30 Bab 5.",
        "Menjawab pertanyaan deret dengan menghitung limit suku umumnya saja.",
        S1,
    ),
)
