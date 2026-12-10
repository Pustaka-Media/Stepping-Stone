# -*- coding: utf-8 -*-
"""bab33_c13.py — Bab 13 Buku 33: Kestabilan, Divergensi, dan Pengendalian Iterasi."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan kestabilan pada penelusuran solusi PDB."
S2 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, gejala divergensi ketika langkah terlalu besar."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 catatan batas langkah metode Euler."
S4 = "Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh hasil Euler yang berayun membesar."

BAB = bab(
    "Kestabilan, Divergensi, dan Pengendalian Iterasi",
    "Bab ini membahas keadaan ketika iterasi numerik menghasilkan nilai yang makin jauh dari solusi, beserta cara mengenali "
    "dan mengendalikannya.",
    "Pembahasan bersifat gejala dan pengendalian praktis. Analisis kestabilan formal dengan bilangan kompleks berada di luar "
    "cakupan buku ini.",
    s(
        "Tanda-tanda divergensi pada iterasi",
        "Pembaca mampu mengenali gejala divergensi dari tabel iterasi.",
        ["Nilai membesar", "Tanda berganti-ganti", "Selisih antar langkah membesar"],
        "Iterasi divergen bila nilainya makin jauh dari solusi, sering dengan tanda yang berganti-ganti. Selisih antar "
        "langkah juga membesar, bukan menyusut seperti pada iterasi yang sehat.",
        "Susun tabel iterasi, periksa pola nilainya, lalu bandingkan dengan solusi eksak bila tersedia.",
        "Contoh: y' = −10y dengan h = 0,25 memberi y(1) = 5,0625 sedangkan solusi eksaknya mendekati nol. Latihan: susun "
        "tabel untuk h = 0,2.",
        "Pembahasan tidak membahas kriteria kestabilan secara aljabar; gejalanya dibaca dari tabel.",
        "Subbab ini melanjutkan langkah Euler Bab 12 dan menjadi pintu masuk kestabilan.",
        "Menganggap nilai yang berganti tanda sebagai osilasi solusi, bukan gejala divergensi.",
        S2,
    ),
    s(
        "Pengaruh langkah terhadap kestabilan",
        "Pembaca mampu menunjukkan bahwa langkah terlalu besar merusak hasil meskipun metodenya benar.",
        ["Batas langkah", "Contoh h kecil dan besar", "Perbandingan hasil"],
        "Pada persamaan dengan laju perubahan besar, langkah yang terlalu besar membuat iterasi melampaui solusi dan "
        "membesar. Langkah yang cukup kecil menjaga hasilnya tetap mendekati solusi.",
        "Uji beberapa h, catat hasil akhirnya, lalu tentukan h terbesar yang masih memberi hasil wajar.",
        "Contoh: y' = −10y dengan h = 0,1 memberi 0, h = 0,2 memberi −1, dan h = 0,25 memberi 5,0625. Latihan: uji h = "
        "0,05.",
        "Pembahasan tidak menurunkan batas langkah secara umum; batas dibaca dari percobaan.",
        "Subbab ini melanjutkan Subbab A dan menjadi penjelasan utama gejalanya.",
        "Menyimpulkan metode Euler selalu buruk padahal yang salah adalah pilihan langkah.",
        S1,
    ),
    s(
        "Kestabilan pada persamaan dengan laju besar",
        "Pembaca mampu menjelaskan mengapa persamaan dengan laju besar menuntut langkah sangat kecil.",
        ["Koefisien laju", "Kebutuhan langkah", "Biaya hitung"],
        "Semakin besar koefisien laju, semakin kecil langkah yang diperlukan agar iterasi tetap stabil. Karena itu persamaan "
        "semacam itu menuntut biaya hitung tinggi pada metode Euler.",
        "Periksa koefisien laju, tentukan batas langkah dari percobaan, lalu perkirakan jumlah langkah yang diperlukan.",
        "Contoh: pada y' = −10y, h = 0,2 masih tidak stabil sedangkan h = 0,1 stabil. Latihan: tentukan batas untuk y' = "
        "−20y.",
        "Pembahasan tidak memakai notasi kaku atau metode implisit; batas praktis yang dibahas.",
        "Subbab ini melanjutkan Subbab B dan menjelaskan hubungan dengan koefisien.",
        "Memakai langkah yang sama untuk semua persamaan tanpa memeriksa koefisiennya.",
        S3,
    ),
    s(
        "Pengendalian iterasi dengan pemeriksaan mandiri",
        "Pembaca mampu menerapkan pemeriksaan mandiri pada iterasi yang dijalankan.",
        ["Perbandingan dua langkah", "Pemeriksaan tanda", "Penghentian dini"],
        "Iterasi dikendalikan dengan membandingkan hasil dua langkah berbeda dan memeriksa tanda hasilnya. Bila keduanya "
        "jauh berbeda atau tandanya tidak wajar, langkah diperkecil sebelum iterasi dilanjutkan.",
        "Jalankan iterasi dengan dua h, bandingkan hasil akhirnya, periksa tanda, lalu putuskan apakah h perlu diperkecil.",
        "Contoh: hasil h = 0,25 yang bernilai 5,0625 pada solusi menurun langsung menandakan masalah. Latihan: susun "
        "pemeriksaan untuk persamaan menurun lainnya.",
        "Pembahasan tidak membahas kendali langkah otomatis; pemeriksaan manual dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi kebiasaan kerja.",
        "Melanjutkan iterasi setelah hasilnya jelas tidak wajar.",
        S4,
    ),
    s(
        "Divergensi pada iterasi akar",
        "Pembaca mampu mengenali divergensi pada metode akar dan membedakannya dari divergensi PDB.",
        ["Tebakan menjauh", "Nilai fungsi membesar", "Perbaikan tebakan"],
        "Iterasi akar juga dapat divergen, yaitu ketika tebakan makin jauh dari akar. Gejalanya berbeda: nilai fungsinya "
        "membesar, bukan sekadar berganti tanda seperti pada PDB.",
        "Amati nilai fungsi tiap langkah, periksa apakah membesar, lalu ganti tebakan atau metode.",
        "Contoh: metode Newton pada f(x) = x³ − 2x + 2 dari tebakan 0 berayun antara 0 dan 1 tanpa menyusut. Latihan: "
        "tentukan tebakan lain yang konvergen.",
        "Pembahasan tidak membandingkan kedua jenis divergensi secara formal; gejalanya dibedakan lewat contoh.",
        "Subbab ini melanjutkan Bab 3 sampai Bab 5 dan menyatukan gejala divergensi.",
        "Menyamakan divergensi PDB dengan divergensi iterasi akar karena keduanya berganti tanda.",
        S2,
    ),
    s(
        "Menyusun prosedur pengendalian",
        "Pembaca mampu menyusun prosedur kerja yang mencegah hasil menyesatkan.",
        ["Pemilihan langkah awal", "Pemeriksaan hasil", "Pencatatan batas galat"],
        "Prosedur yang aman dimulai dari langkah yang cukup kecil, disertai pemeriksaan hasil pada dua langkah berbeda dan "
        "pencatatan batas galat. Hasil yang lolos pemeriksaan baru disajikan.",
        "Tetapkan h awal, jalankan dua kali dengan h berbeda, periksa kestabilan dan tanda, lalu sajikan hasil bersama "
        "batasnya.",
        "Contoh: hasil 5,0625 pada solusi menurun ditolak, sedangkan 0,0000 dari h = 0,1 diterima dengan catatan. Latihan: "
        "terapkan prosedur pada satu persamaan pilihan.",
        "Pembahasan tidak menuntut perangkat lunak khusus; prosedur ditulis sebagai langkah manual.",
        "Subbab ini menutup Bab 13 dan menyambung ke propagasi galat Bab 14.",
        "Menyajikan hasil iterasi tanpa pernah membandingkannya dengan langkah lain.",
        S1,
    ),
)
