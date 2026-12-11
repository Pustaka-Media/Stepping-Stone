# -*- coding: utf-8 -*-
"""bab30_c03.py — Bab 3 Buku 30: Kekonvergenan dan Divergensi Deret: Definisi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 definisi deret konvergen."
S2 = "Paul's Online Math Notes, *Calculus II — Convergence Divergence*, definisi dan contoh dasar."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 definisi konvergensi deret."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret harmonik dan deret teleskopik."

BAB = bab(
    "Kekonvergenan dan Divergensi Deret: Definisi",
    "Bab ini menetapkan definisi konvergen dan divergen secara utuh, lalu memakainya pada deret yang jumlah parsialnya "
    "dapat dihitung langsung.",
    "Definisi dipakai dalam bentuk siap pakai: deret konvergen bila barisan jumlah parsialnya konvergen. Bukti formal "
    "dengan epsilon tetap dirujuk pada Buku 39.",
    s(
        "Definisi konvergen dan divergen",
        "Pembaca mampu menyatakan definisi deret konvergen dan menerapkannya pada deret sederhana.",
        ["Barisan jumlah parsial", "Limit jumlah sebagai jumlah deret", "Divergen bila limit tidak ada"],
        "Deret ∑ a_k konvergen bila barisan S_n konvergen ke bilangan berhingga S, dan S disebut jumlah deret. Bila "
        "barisan S_n tidak konvergen, deretnya divergen.",
        "Bentuk S_n, hitung limitnya, lalu simpulkan konvergen atau divergen beserta jumlahnya bila ada.",
        "Contoh: ∑ 1/2^k memiliki S_n = 1 − 1/2^n sehingga konvergen dengan jumlah 1. Latihan: selidiki "
        "∑ 1/(k(k+1)) dengan cara yang sama.",
        "Pembahasan tidak memakai uji apa pun selain definisi; uji khusus mulai diperkenalkan pada Bab 5.",
        "Subbab ini melanjutkan jumlah parsial Bab 1 dan menjadi acuan seluruh uji berikutnya.",
        "Menyimpulkan konvergensi dari beberapa suku awal tanpa menghitung limit jumlah parsialnya.",
        S1,
    ),
    s(
        "Deret teleskopik sebagai contoh definisi",
        "Pembaca mampu menghitung jumlah deret teleskopik lewat penyederhanaan jumlah parsial.",
        ["Pemecahan pecahan", "Penghapusan berpasangan", "Sisa dua suku"],
        "Pada deret teleskopik, S_n menyusut menjadi selisih dua suku sehingga limitnya mudah dihitung. Deret seperti "
        "ini memperlihatkan definisi konvergensi secara langsung.",
        "Pecah suku umum, tulis S_n, hapus suku berpasangan, lalu hitung limit sisanya.",
        "Contoh: ∑ 1/(k(k+2)) = 1/2 ∑ (1/k − 1/(k+2)) memberi jumlah 3/4. Latihan: hitung jumlah "
        "∑ 1/(k(k+3)).",
        "Pembahasan hanya memakai pemecahan pecahan sederhana; pemecahan dengan akar dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada peta uji Bab 12.",
        "Menghapus suku yang tidak berpasangan sehingga sisa S_n keliru.",
        S4,
    ),
    s(
        "Deret harmonik: contoh divergensi",
        "Pembaca mampu menunjukkan divergensi deret harmonik dengan pengelompokan suku.",
        ["Suku menuju nol", "Pengelompokan berlipat", "Jumlah parsial tak terbatas"],
        "Deret harmonik ∑ 1/k divergen meskipun sukunya menuju nol. Pengelompokan suku menjadi blok berukuran 2, 4, 8, "
        "... menunjukkan setiap blok menyumbang paling sedikit 1/2.",
        "Kelompokkan suku, tunjukkan tiap kelompok melampaui 1/2, lalu simpulkan jumlah parsialnya melewati setiap batas.",
        "Contoh: blok (1/3 + 1/4) > 1/2 dan (1/5 + ... + 1/8) > 1/2 sehingga S_8 > 1 + 3/2 = 2,5. Latihan: tunjukkan "
        "S_16 > 3.",
        "Bukti lengkap lewat uji integral ada pada Bab 6; pengelompokan dipakai sebagai bukti pengantar.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan bagi uji keharusan pada Bab 5.",
        "Menyimpulkan deret konvergen karena suku umumnya menuju nol.",
        S1,
    ),
    s(
        "Sifat dasar: suku dan jumlah parsial",
        "Pembaca mampu memakai hubungan a_n = S_n − S_{n−1} untuk memeriksa deret.",
        ["Hubungan suku dan jumlah parsial", "Pemeriksaan balik", "Kegunaan praktis"],
        "Suku ke-n dapat diperoleh kembali dari jumlah parsial, yaitu a_n = S_n − S_{n−1}. Hubungan ini dipakai untuk "
        "memeriksa apakah suatu rumus S_n memang berasal dari deret yang dimaksud.",
        "Hitung S_n dan S_{n−1}, kurangkan, lalu bandingkan hasilnya dengan suku umum yang diberikan.",
        "Contoh: S_n = 1 − 1/2^n memberi a_n = 1/2^n sesuai suku umum deretnya. Latihan: periksa S_n = 2 − 1/n terhadap "
        "suku umum 1/(n(n−1)).",
        "Pembahasan tidak menuntut penurunan rumus S_n; hanya pemeriksaan konsistensi.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat periksa pada latihan Bab 17.",
        "Menganggap setiap rumus S_n berasal dari deret positif tanpa memeriksa selisihnya.",
        S3,
    ),
    s(
        "Deret yang jumlah parsialnya berayun",
        "Pembaca mampu menunjukkan divergensi deret yang jumlah parsialnya tidak menuju satu nilai.",
        ["Jumlah parsial berayun", "Dua nilai tetap", "Kesimpulan divergen"],
        "Deret dengan jumlah parsial berayun tidak memiliki jumlah karena barisan S_n tidak konvergen. Contoh bakunya "
        "adalah 1 − 1 + 1 − 1 + ... yang jumlah parsialnya berganti 1 dan 0.",
        "Hitung beberapa jumlah parsial, tunjukkan dua nilai tetapnya, lalu simpulkan divergensinya.",
        "Contoh: jumlah parsial 2 − 2 + 2 − 2 + ... adalah 2; 0; 2; 0 sehingga deretnya divergen. Latihan: selidiki "
        "deret 3 − 3 + 3 − 3 + ...",
        "Pembahasan tidak membahas pemberian nilai lewat cara khusus; hanya limit biasa yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 16.",
        "Memberi nilai tengah pada deret berayun lalu menyebutnya jumlah deret.",
        S2,
    ),
    s(
        "Membaca definisi pada soal campuran",
        "Pembaca mampu memilih deret yang dapat diselesaikan lewat definisi dan yang memerlukan uji lain.",
        ["Deret dengan S_n tertutup", "Deret tanpa rumus S_n", "Pemilihan alat"],
        "Definisi langsung hanya praktis bila rumus S_n dapat ditulis tertutup. Untuk deret lain, uji konvergensi pada "
        "bab berikutnya lebih tepat dan tetap sahih karena berdiri di atas definisi yang sama.",
        "Periksa apakah S_n dapat ditulis tertutup, bila ya pakai definisi, bila tidak pilih uji yang sesuai.",
        "Contoh: deret teleskopik diselesaikan lewat definisi, sedangkan ∑ 1/k² memerlukan uji lain. Latihan: pilih alat "
        "untuk ∑ 1/(k² + 1).",
        "Pembahasan tidak menuntut penyelesaian deret yang sulit; pemilihan alat menjadi fokus.",
        "Subbab ini menutup Bab 3 dan menjadi jembatan ke uji keharusan pada Bab 5.",
        "Memaksakan definisi pada deret yang rumus S_n-nya tidak dapat ditulis.",
        S1,
    ),
)
