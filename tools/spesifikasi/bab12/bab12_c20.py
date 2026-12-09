# -*- coding: utf-8 -*-
"""bab12_c20.py — Bab 20 Buku 12: Studi Kasus Menganalisis Integral Tak Wajar Bertahap."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Menganalisis Integral Tak Wajar Bertahap",
    "Bab ini menutup buku dengan empat kasus utuh. Setiap kasus dibaca dari bentuk, diuji statusnya, dinilai bila "
    "mungkin, lalu ditafsirkan dengan batas yang jujur.",
    s(
        "Kasus 1: pangkat negatif pada ujung berhingga",
        "Pembaca mampu menganalisis ∫₀¹ x^{−1/2} dx secara utuh, lalu mencatat setiap keputusan alatnya.",
        [
            "Pengenalan jenis kejanggalan",
            "Uji pangkat pada singularitas ujung",
            "Penilaian nilai melalui limit",
        ],
        "Integran x^{−1/2} meledak di ujung bawah sehingga integralnya tak wajar. Uji pangkat memberi status, dan "
        "penilaian melalui limit memberi nilainya.",
        "Pertama kenali kejanggalannya, lalu uji orde pangkatnya, kemudian nilai melalui limit, misalnya x^{−1/2}.",
        "Contoh: ∫₀¹ x^{−1/2} dx = 2. Latihan: analisis ∫₀¹ x^{−2/3} dx dengan langkah yang sama.",
        "Pembahasan tidak membahas bentuk yang meledak lebih cepat dari orde satu; bentuk itu divergen.",
        "Subbab ini memakai Bab 4 Subbab B dan Bab 3 Subbab B.",
        "Menilai antiturunan langsung pada nol, sehingga muncul bentuk tak terdefinisi yang tidak ditangani.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 studi kasus pangkat "
        "negatif.",
    ),
    s(
        "Kasus 2: hasil bagi rasional pada selang tak berhingga",
        "Pembaca mampu menganalisis ∫₁^∞ (x + 1)/(x³ + 1) dx secara utuh, lalu menyimpulkan status dan nilainya.",
        [
            "Taksiran orde melalui suku dominan",
            "Perbandingan limit sebagai alat status",
            "Penilaian nilai melalui pecahan parsial",
        ],
        "Hasil bagi rasional pada selang tak berhingga dibaca ordenya melalui suku dominan. Statusnya disimpulkan "
        "perbandingan limit, sedangkan nilainya menuntut penguraian pecahan parsial.",
        "Pertama taksir ordenya, lalu simpulkan statusnya, kemudian nilai melalui penguraian, misalnya "
        "(x + 1)/(x³ + 1).",
        "Contoh: (x + 1)/(x³ + 1) berperilaku seperti 1/x² sehingga integralnya konvergen. Latihan: analisis "
        "∫₁^∞ (2x + 1)/(x³ + x) dx.",
        "Pembahasan tidak membahas nilai eksak yang panjang; yang ditekankan adalah urutan langkahnya.",
        "Subbab ini memakai Bab 6 Subbab E dan Buku 11 Bab 9.",
        "Menilai integral tanpa menyimpulkan statusnya lebih dahulu, sehingga pekerjaan panjang dilakukan tanpa arah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 studi kasus rasional.",
    ),
    s(
        "Kasus 3: logaritma di dekat nol",
        "Pembaca mampu menganalisis ∫₀¹ ln x dx secara utuh, lalu menunjukkan bahwa nilai berhingga muncul dari "
        "peluruhan yang cukup cepat.",
        [
            "Pengenalan singularitas tersembunyi",
            "Penilaian melalui parsial dan limit",
            "Pemeriksaan tanda hasil",
        ],
        "Logaritma menuju tak berhingga negatif di dekat nol sehingga integralnya tak wajar. Nilainya berhingga dan "
        "bertanda negatif, sesuai dengan letak kurvanya di bawah sumbu.",
        "Pertama kenali singularitasnya, lalu nilai melalui parsial, kemudian periksa tandanya, misalnya ln x.",
        "Contoh: ∫₀¹ ln x dx = −1. Latihan: analisis ∫₀¹ x ln x dx dengan langkah yang sama.",
        "Pembahasan tidak membahas batas limit logaritma secara rinci; aturan limitnya sudah dipakai pada Buku 04.",
        "Subbab ini memakai Bab 3 Subbab E dan Buku 11 Bab 3.",
        "Menyimpulkan divergen karena logaritmanya menuju tak berhingga di nol.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 studi kasus logaritma.",
    ),
    s(
        "Kasus 4: integran bertanda pada selang tak berhingga",
        "Pembaca mampu menganalisis ∫₁^∞ sin x/x dx secara utuh, lalu memisahkan pertanyaan status dari pertanyaan nilai.",
        [
            "Penanganan melalui nilai mutlak",
            "Kesimpulan konvergensi bersyarat",
            "Pengakuan bahwa nilai eksaknya di luar jangkauan",
        ],
        "Integran bertanda menuntut nilai mutlak sebagai perantara. Statusnya dapat disimpulkan, tetapi nilai eksaknya "
        "tidak tersedia dalam kerangka buku ini.",
        "Pertama ambil nilai mutlaknya, lalu simpulkan statusnya, kemudian nyatakan batas nilai eksaknya, misalnya "
        "sin x/x.",
        "Contoh: ∫₁^∞ sin x/x dx konvergen bersyarat dan nilainya sekitar 0,6247. Latihan: analisis "
        "∫₁^∞ cos x/x² dx.",
        "Pembahasan tidak membahas nilai eksak melalui fungsi khusus; nilai itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 13 Subbab C dan Bab 18 Subbab H.",
        "Melaporkan nilai eksak yang tidak dapat diperiksa, padahal statusnya sudah cukup dijawab.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 studi kasus integran bertanda.",
    ),
    s(
        "Pola analisis yang dapat dipakai ulang",
        "Pembaca mampu menerapkan pola analisis yang sama pada kasus baru, lalu menyusun catatan langkahnya sendiri.",
        [
            "Urutan: baca bentuk, uji status, nilai, tafsirkan",
            "Catatan langkah sebagai alat pemeriksaan",
            "Contoh penerapan pada kasus baru",
        ],
        "Keempat kasus mengikuti pola yang sama: baca bentuk, uji status, nilai bila mungkin, lalu tafsirkan. Pola itu "
        "dapat dipakai ulang pada integran baru tanpa menghafal daftar uji.",
        "Pertama baca bentuknya, lalu uji statusnya, kemudian nilai dan tafsirkan, misalnya ∫₂^∞ dx/(x ln²x).",
        "Contoh: pola itu diterapkan pada dx/(x ln²x) dan memberi status konvergen serta nilai 1/ln 2. Latihan: terapkan "
        "pola pada ∫₀¹ x^{−0,9} dx.",
        "Pembahasan tidak membahas pola melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Bab 19 Subbab A sampai F dan menjadi penutup.",
        "Melewati tahap tafsiran, sehingga hasil yang benar tidak sampai pada makna yang dicari.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 pola analisis.",
    ),
    s(
        "Kasus batas: kasus yang berakhir pada pernyataan batas",
        "Pembaca mampu menutup kasus yang tidak dapat diselesaikan penuh, lalu menyatakan hasil yang jujur beserta "
        "alasannya.",
        [
            "Contoh yang berakhir tanpa nilai eksak",
            "Pernyataan batas sebagai hasil yang sah",
            "Arahan ke buku lain",
        ],
        "Tidak setiap kasus berakhir dengan nilai eksak. Menyatakan batas dengan alasan yang jelas adalah hasil yang sah, "
        "dan arahan ke buku lain menjaga kelanjutan pembaca.",
        "Pertama pastikan batasnya, lalu nyatakan alasan dan arahannya, kemudian tutup kasusnya, misalnya bentuk yang "
        "memerlukan fungsi khusus.",
        "Contoh: ∫₁^∞ cos x/x² dx dapat disimpulkan konvergen, sedangkan nilai eksaknya di luar jangkauan buku ini. "
        "Latihan: tutup kasus ∫₀^∞ e^{−x²} dx.",
        "Pembahasan tidak membahas fungsi khusus; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 20 dan seluruh Buku 12 serta mengarahkan ke Buku 13.",
        "Memaksakan nilai eksak pada kasus yang memang di luar jangkauan, sehingga hasilnya tidak dapat diperiksa.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 penutup kasus.",
    ),
)
