# -*- coding: utf-8 -*-
"""bab39_c23.py — Bab 23 Buku 39: Dari Intuisi Buku Sebelumnya ke Bukti Formal."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan hubungan intuisi dan bukti."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §1.2 mengapa bukti diperlukan."
S3 = "MIT OpenCourseWare 18.100A, *Notes: From Intuition to Proof*, contoh klaim intuitif yang keliru."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan klaim intuitif."

BAB = bab(
    "Dari Intuisi Buku Sebelumnya ke Bukti Formal",
    "Bab ini membandingkan penerimaan intuitif pada buku kalkulus dengan pembuktian penuh pada buku ini, beserta contoh klaim "
    "intuitif yang ternyata perlu syarat tambahan.",
    "Pembahasan bersifat perbandingan tingkat ketelitian. Pembuktian baru tidak diperkenalkan pada bab ini.",
    s(
        "Apa yang diterima intuitif pada buku kalkulus",
        "Pembaca mampu menyebutkan klaim yang diterima intuitif pada buku kalkulus.",
        ["Grafik sebagai alasan", "Kelengkapan tanpa bukti", "Turunan sebagai kemiringan"],
        "Buku kalkulus sering menerima kelengkapan dan teorema kekontinuan berdasarkan gambaran grafik. Penerimaan itu wajar untuk "
        "keperluan berhitung, tetapi tidak memenuhi standar bukti.",
        "Daftar klaim yang diterima intuitif, sebutkan alasan penerimaannya, lalu tandai bahwa alasan itu bukan bukti.",
        "Contoh: teorema nilai antara diterima karena grafik kontinu tampak tidak melompat. Latihan: sebutkan dua klaim lain yang "
        "diterima dengan cara serupa.",
        "Pembahasan tidak merendahkan pendekatan intuitif; perbedaan standar yang ditunjukkan.",
        "Subbab ini melanjutkan peta kepemilikan Bab 22 dan menjadi sisi intuisi.",
        "Menganggap gambaran grafik sebagai bukti yang sah.",
        S4,
    ),
    s(
        "Klaim intuitif yang menuntut syarat",
        "Pembaca mampu menunjukkan klaim intuitif yang ternyata menuntut syarat tambahan.",
        ["Kontinu tetapi tidak terdiferensiasi", "Terbatas tetapi tidak mencapai maksimum", "Seragam tetapi tidak titik"],
        "Sebagian klaim intuitif gagal tanpa syarat tambahan: fungsi kontinu belum tentu terdiferensiasi, fungsi terbatas belum "
        "tentu mencapai maksimum pada selang terbuka, dan konvergensi titik belum tentu seragam.",
        "Ambil satu klaim, cari contoh penyangkalnya, lalu tentukan syarat yang perlu ditambahkan.",
        "Contoh: fungsi nilai mutlak kontinu tetapi tidak terdiferensiasi di nol. Latihan: cari contoh penyangkal untuk klaim bahwa "
        "konvergensi titik menjamin keseragaman.",
        "Pembahasan tidak membahas seluruh klaim yang menuntut syarat; tiga contoh dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh pembanding.",
        "Menambahkan syarat tanpa menunjukkan contoh yang gagal tanpanya.",
        S3,
    ),
    s(
        "Menerjemahkan intuisi menjadi bukti",
        "Pembaca mampu menerjemahkan satu intuisi menjadi kerangka bukti.",
        ["Pernyataan tegas", "Kuantor", "Langkah bukti"],
        "Penerjemahan dimulai dengan menuliskan pernyataan secara tegas beserta kuantornya, dilanjutkan memilih bentuk bukti, dan "
        "ditutup dengan menyusun langkahnya.",
        "Tulis pernyataannya, tetapkan kuantornya, pilih bentuk buktinya, lalu susun langkahnya.",
        "Contoh: intuisi bahwa fungsi kontinu tidak melompat diterjemahkan menjadi pernyataan kuantor tentang nilai antara. Latihan: "
        "terjemahkan intuisi bahwa barisan mengecil pasti konvergen.",
        "Pembahasan tidak membahas seluruh bentuk bukti; dua bentuk lazim dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi keterampilan inti.",
        "Menuliskan pernyataan tanpa kuantor sehingga bentuk buktinya tidak dapat dipilih.",
        S1,
    ),
    s(
        "Peran contoh dan contoh penyangkal",
        "Pembaca mampu memakai contoh dan contoh penyangkal secara tepat.",
        ["Contoh memperjelas", "Penyangkal membantah", "Tidak membuktikan"],
        "Contoh memperjelas pernyataan dan contoh penyangkal membantahnya, tetapi tidak ada contoh yang dapat membuktikan pernyataan "
        "universal. Kedudukan itu perlu dinyatakan tegas pada penulisan bukti.",
        "Periksa bentuk pernyataannya, tentukan peran contoh yang dipakai, lalu susun bukti umum bila diperlukan.",
        "Contoh: satu fungsi yang gagal seragam membantah klaim bahwa semua fungsi kontinu seragam pada selang terbuka. Latihan: "
        "bantah satu klaim dengan contoh penyangkal.",
        "Pembahasan tidak membahas heuristik penemuan bukti; kedudukan contoh yang ditegaskan.",
        "Subbab ini melanjutkan Subbab C dan kesalahan umum Bab 16.",
        "Membuktikan pernyataan universal dengan beberapa contoh yang berhasil.",
        S2,
    ),
    s(
        "Nilai pendekatan formal bagi pemakaian",
        "Pembaca mampu menjelaskan nilai pendekatan formal bagi pemakaian kalkulus.",
        ["Batas keberlakuan", "Kepercayaan pada hasil", "Pemilihan syarat"],
        "Pendekatan formal menunjukkan batas keberlakuan setiap hasil sehingga pemakaiannya tidak melampaui syaratnya. Nilai itu "
        "terasa ketika sebuah masalah menuntut syarat tambahan yang tidak tampak pada pendekatan intuitif.",
        "Ambil satu hasil yang biasa dipakai, periksa syaratnya, lalu tentukan apakah pemakaian Anda memenuhinya.",
        "Contoh: penggunaan turunan per suku pada deret menuntut keseragaman deret turunannya. Latihan: periksa satu pemakaian hasil "
        "pada buku teknik terhadap syaratnya.",
        "Pembahasan tidak membahas seluruh syarat pada pemakaian teknik; satu contoh dipakai.",
        "Subbab ini menutup Bab 23 dan menyambung ke studi kasus Bab 24.",
        "Memakai hasil formal dengan mengabaikan syaratnya karena hasilnya sudah terbukti.",
        S1,
    ),
)
