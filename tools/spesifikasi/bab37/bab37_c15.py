# -*- coding: utf-8 -*-
"""bab37_c15.py — Bab 15 Buku 37: Kesalahan Umum Formulasi Sistem PDB."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, peringatan pada penulisan sistem."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 kesalahan formulasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 kesalahan lazim sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Common Errors with Systems*, daftar kekeliruan formulasi."

BAB = bab(
    "Kesalahan Umum Formulasi Sistem PDB",
    "Bab ini menghimpun kekeliruan yang paling sering muncul saat menyusun dan menyelesaikan sistem, mulai dari arah "
    "interaksi sampai kelengkapan peubah keadaan.",
    "Pembahasan dibatasi pada kekeliruan formulasi dan penyelesaian. Kekeliruan aritmetika biasa tidak dibahas.",
    s(
        "Arah interaksi yang terbalik",
        "Pembaca mampu mengenali dan menghindari kekeliruan arah interaksi.",
        ["Suku memberi manfaat", "Suku merugikan", "Pemeriksaan tanda"],
        "Kekeliruan lazim adalah menukar tanda suku interaksi sehingga pihak yang seharusnya dirugikan justru bertambah. "
        "Pemeriksaan tanda dilakukan dengan membaca peran tiap pihak dalam interaksinya.",
        "Tetapkan peran tiap pihak, tulis tanda sukunya, lalu periksa apakah tandanya sesuai peran itu.",
        "Contoh: pada model pemangsa-mangsa, suku interaksi mangsa harus negatif karena pemangsaan mengurangi mangsa. Latihan: "
        "periksa tanda pada model kerja sama.",
        "Pembahasan tidak membahas arah interaksi yang berubah terhadap waktu; interaksi tetap dipakai.",
        "Subbab ini melanjutkan formulasi Bab 3 dan menjadi kekeliruan pertama.",
        "Menyalin tanda dari satu persamaan ke persamaan lain karena keduanya tampak serupa.",
        S1,
    ),
    s(
        "Peubah keadaan yang tidak lengkap",
        "Pembaca mampu memastikan peubah keadaan yang dipakai lengkap.",
        ["Jumlah peubah", "Jumlah syarat", "Kelengkapan informasi"],
        "Himpunan peubah keadaan harus memuat semua informasi yang menentukan perubahan-perubahan lajunya. Bila satu besaran "
        "yang diperlukan tidak dimasukkan, sistemnya tidak dapat ditutup.",
        "Daftar besaran yang menentukan laju, periksa kelengkapannya, lalu lengkapi peubahnya sebelum menulis sistem.",
        "Contoh: pada model pegas, hanya memakai simpangan tanpa kecepatan membuat sistemnya tidak tertutup. Latihan: periksa "
        "kelengkapan peubah pada model dua tangki.",
        "Pembahasan tidak membahas peubah yang berlebihan; kelengkapan yang ditekankan.",
        "Subbab ini melanjutkan pengubahan orde Bab 2 dan menjadi kekeliruan kedua.",
        "Menambahkan peubah baru tanpa persamaan tambahan sehingga sistemnya kekurangan persamaan.",
        S4,
    ),
    s(
        "Menyelesaikan persamaan secara terpisah",
        "Pembaca mampu menghindari penyelesaian persamaan secara terpisah pada sistem terkait.",
        ["Persamaan terkait", "Penyelesaian bersama", "Pemeriksaan"],
        "Pada sistem terkait, menyelesaikan satu persamaan tanpa memperhatikan persamaan lainnya memberi hasil yang tidak "
        "memenuhi sistemnya. Penyelesaiannya harus dilakukan bersama atau melalui eliminasi yang sah.",
        "Periksa keterkaitan persamaannya, selesaikan secara bersama, lalu substitusikan hasilnya ke kedua persamaan.",
        "Contoh: menyelesaikan x' = x + 2y dengan mengabaikan y memberi hasil yang tidak memenuhi persamaan kedua. Latihan: "
        "periksa jawaban yang diperoleh dengan cara terpisah.",
        "Pembahasan tidak membahas sistem yang memang terpisah; sistem terkait yang dipakai.",
        "Subbab ini melanjutkan penyelesaian eksak Bab 4 dan menjadi kekeliruan ketiga.",
        "Menganggap hasil satu persamaan sudah memenuhi kedua persamaan karena bentuknya mirip.",
        S2,
    ),
    s(
        "Kekeliruan pada titik keseimbangan",
        "Pembaca mampu menghindari kekeliruan saat mencari titik keseimbangan.",
        ["Turunan nol", "Titik negatif", "Titik sepele"],
        "Kekeliruan lazim adalah menetapkan peubah sama dengan nol, bukan turunannya, atau menerima titik bernilai negatif "
        "sebagai keadaan yang bermakna pada model populasi. Titik sepele yang terlewat juga mengubah gambar bidang fase.",
        "Tetapkan turunannya nol, saring titik yang bermakna, lalu pastikan titik sepele ikut didaftar.",
        "Contoh: model persaingan memiliki titik (0, 2) yang mudah terlewat bila hanya titik positif yang dicari. Latihan: "
        "periksa daftar titik pada model Bab 13.",
        "Pembahasan tidak membahas titik keseimbangan di batas daerah; daerah positif dipakai.",
        "Subbab ini melanjutkan Bab 6 dan Bab 7 serta menjadi kekeliruan keempat.",
        "Menerima titik keseimbangan bernilai negatif sebagai keadaan populasi yang wajar.",
        S3,
    ),
    s(
        "Mengabaikan jumlah syarat awal",
        "Pembaca mampu memastikan jumlah syarat awal sesuai jumlah peubah.",
        ["Satu syarat per peubah", "Lintasan tunggal", "Pemeriksaan"],
        "Sistem dengan n peubah memerlukan n syarat awal agar lintasannya tunggal. Kekurangan syarat membuat jawaban masih "
        "memuat konstanta, sedangkan kelebihan syarat membuatnya bertentangan.",
        "Hitung jumlah peubahnya, periksa jumlah syarat awalnya, lalu lengkapi atau kurangi sesuai kebutuhan.",
        "Contoh: sistem dua peubah dengan hanya x(0) yang diberikan masih memuat satu konstanta bebas. Latihan: periksa masalah "
        "nilai awal pada Bab 10.",
        "Pembahasan tidak membahas syarat awal yang bergantung; syarat bebas dipakai.",
        "Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16.",
        "Menambahkan syarat awal baru untuk memaksakan jawaban agar cocok dengan tebakan.",
        S1,
    ),
)
