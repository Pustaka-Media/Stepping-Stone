# -*- coding: utf-8 -*-
"""bab39_c01.py — Bab 1 Buku 39: Konstruksi Bilangan Real dan Aksioma Kelengkapan."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.1 potongan Dedekind dan kelengkapan."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan aksioma bilangan real."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Construction of the Reals*, potongan Dedekind."
S4 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §1.1 aksioma kelengkapan."

BAB = bab(
    "Konstruksi Bilangan Real (Potongan Dedekind) dan Aksioma Kelengkapan",
    "Bab ini memilih satu konstruksi bilangan real, yaitu potongan Dedekind, lalu menegaskan aksioma kelengkapan beserta "
    "konsekuensinya sebagai akar keabsahan semua bukti berikutnya.",
    "Pembahasan tidak membandingkan konstruksi lain seperti barisan Cauchy; pemilihan konstruksi dilakukan sekali dan tidak "
    "diulang pada bab berikutnya.",
    s(
        "Mengapa bilangan real perlu dikonstruksi",
        "Pembaca mampu menjelaskan alasan bilangan real perlu dikonstruksi dari bilangan rasional.",
        ["Rasional tidak lengkap", "Contoh akar dua", "Kebutuhan supremum"],
        "Bilangan rasional memiliki lubang: himpunan bilangan rasional yang kuadratnya kurang dari dua tidak memiliki batas atas "
        "terkecil di dalam rasional. Konstruksi bilangan real menutup lubang itu sehingga setiap himpunan terbatas atas memiliki "
        "supremum.",
        "Tunjukkan satu lubang pada rasional, hubungkan dengan kebutuhan supremum, lalu nyatakan perlunya konstruksi.",
        "Contoh: himpunan rasional dengan kuadrat kurang dari dua tidak memiliki batas atas terkecil di dalam rasional. Latihan: "
        "tunjukkan lubang serupa untuk himpunan rasional yang kuadratnya kurang dari tiga.",
        "Pembahasan tidak mengulang sifat lapangan bilangan rasional secara rinci; sifat itu dianggap sudah dikenal.",
        "Subbab ini membuka buku dan menjadi alasan bagi seluruh rangkaian bukti.",
        "Menganggap bilangan real sudah ada tanpa penjelasan sehingga kelengkapan dipakai tanpa dasar.",
        S3,
    ),
    s(
        "Potongan Dedekind sebagai definisi",
        "Pembaca mampu menyatakan definisi potongan Dedekind dan memberi contohnya.",
        ["Himpunan ke bawah", "Tanpa unsur terbesar", "Bilangan real sebagai potongan"],
        "Potongan Dedekind adalah himpunan bagian bilangan rasional yang tertutup ke bawah, tidak kosong, bukan seluruh rasional, "
        "dan tidak memiliki unsur terbesar. Setiap potongan itu kemudian disebut satu bilangan real.",
        "Periksa keempat syaratnya pada satu himpunan, lalu tentukan apakah himpunan itu potongan.",
        "Contoh: himpunan rasional yang kurang dari nol merupakan potongan, sedangkan himpunan rasional yang kurang dari atau sama "
        "dengan nol bukan potongan karena memiliki unsur terbesar. Latihan: periksa himpunan rasional yang kuadratnya kurang dari "
        "dua.",
        "Pembahasan tidak membahas penjumlahan dan perkalian potongan secara rinci; definisi dan contohnya yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi definisi pokok bab.",
        "Memakai ketaksamaan tegas tanpa memeriksa syarat tanpa unsur terbesar sehingga himpunannya bukan potongan.",
        S1,
    ),
    s(
        "Urutan dan operasi pada potongan",
        "Pembaca mampu menjelaskan bagaimana urutan dan operasi didefinisikan pada potongan.",
        ["Urutan himpunan bagian", "Penjumlahan potongan", "Perkalian potongan"],
        "Urutan didefinisikan melalui himpunan bagian, sedangkan penjumlahan didefinisikan dengan menjumlahkan anggotanya. Perkalian "
        "menuntut penanganan tanda karena potongan dapat bernilai negatif.",
        "Tetapkan urutannya lewat relasi himpunan bagian, susun operasinya, lalu periksa bahwa hasilnya tetap potongan.",
        "Contoh: potongan yang menyatakan nol ditambah potongan apa pun menghasilkan potongan itu sendiri. Latihan: periksa apakah "
        "hasil penjumlahan dua potongan tetap tertutup ke bawah.",
        "Pembahasan tidak membuktikan sifat lapangan secara lengkap; contoh pemeriksaan dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi pelengkap konstruksi.",
        "Mendefinisikan perkalian dengan mengalikan batas atasnya sehingga tandanya keliru.",
        S4,
    ),
    s(
        "Aksioma kelengkapan",
        "Pembaca mampu menyatakan aksioma kelengkapan dan menjelaskan isinya.",
        ["Batas atas", "Batas atas terkecil", "Keberadaan supremum"],
        "Aksioma kelengkapan menyatakan bahwa setiap himpunan bilangan real tak kosong yang terbatas atas memiliki batas atas "
        "terkecil di dalam bilangan real. Aksioma itu yang membedakan bilangan real dari bilangan rasional.",
        "Ambil himpunan terbatas atas, tuntut adanya supremum, lalu hubungkan dengan sifat yang gagal pada rasional.",
        "Contoh: himpunan bilangan real yang kurang dari akar dua memiliki supremum akar dua itu sendiri. Latihan: tentukan "
        "supremum himpunan bilangan real yang kurang dari lima.",
        "Pembahasan tidak membahas bukti bahwa konstruksi potongan memenuhi aksioma itu secara panjang; hasilnya diterima.",
        "Subbab ini melanjutkan Subbab B dan menjadi puncak bab.",
        "Menyebut batas atas sebagai supremum tanpa memeriksa bahwa nilainya paling kecil.",
        S2,
    ),
    s(
        "Konsekuensi langsung kelengkapan",
        "Pembaca mampu menyebutkan konsekuensi langsung aksioma kelengkapan.",
        ["Sifat Archimedes", "Kerapatan rasional", "Akar bilangan positif"],
        "Dari kelengkapan mengalir sifat Archimedes, kerapatan bilangan rasional, dan keberadaan akar kuadrat setiap bilangan "
        "positif. Ketiga konsekuensi itu dipakai pada bab-bab berikutnya tanpa dibangun ulang.",
        "Turunkan satu konsekuensi sebagai contoh, lalu catat keduanya yang lain beserta tempat pemakaiannya.",
        "Contoh: keberadaan akar dua dibuktikan dari kelengkapan, bukan diandaikan. Latihan: sebutkan tempat sifat Archimedes "
        "dipakai pada Bab 2.",
        "Pembahasan tidak membuktikan ketiga konsekuensi secara rinci; salah satunya diturunkan sebagai contoh.",
        "Subbab ini menutup Bab 1 dan menyambung ke kerapatan Bab 2.",
        "Memakai kerapatan rasional sebagai aksioma padahal ia konsekuensi yang perlu bukti.",
        S3,
    ),
    s(
        "Menghindari pembuktian melingkar",
        "Pembaca mampu menjelaskan cara menghindari pembuktian melingkar pada landasan.",
        ["Urutan ketergantungan", "Daftar yang sudah dibuktikan", "Rujukan yang sah"],
        "Pembuktian melingkar terjadi bila suatu sifat dipakai untuk membuktikan sifat lain yang menjadi dasarnya. Pencegahan "
        "dilakukan dengan mencatat urutan ketergantungan dan hanya merujuk hasil yang sudah dibuktikan.",
        "Daftar hasil yang sudah terbukti, periksa rujukan tiap langkah, lalu susun urutan yang tidak melingkar.",
        "Contoh: memakai teorema nilai antara untuk membuktikan kelengkapan merupakan pembuktian melingkar. Latihan: periksa "
        "apakah bukti keberadaan akar dua pada Subbab E melingkar.",
        "Pembahasan tidak membahas logika formal secara rinci; pencatatan ketergantungan dipakai.",
        "Subbab ini melanjutkan Subbab D dan menjadi kendali mutu landasan.",
        "Merujuk sifat kerapatan untuk membuktikan kelengkapan yang justru menjadi dasarnya.",
        S1,
    ),
)
