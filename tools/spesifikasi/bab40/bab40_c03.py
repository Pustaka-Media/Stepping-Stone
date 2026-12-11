# -*- coding: utf-8 -*-
"""bab40_c03.py — Bab 3 Buku 40: Model Kuantitatif Sederhana: Proporsional dan Kebalikan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 variasi proporsional."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan model sederhana."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Proportional Models*, hubungan proporsional dan kebalikan."
S4 = "Paul's Online Math Notes, *Calculus — Modeling*, contoh variasi langsung dan kebalikan."

BAB = bab(
    "Model Kuantitatif Sederhana: Proporsional dan Kebalikan",
    "Bab ini memakai hubungan proporsional dan kebalikan sebagai model awal sebelum masuk ke model dinamis, dengan pemeriksaan "
    "konstanta pembandingnya dari data.",
    "Pembahasan dibatasi pada hubungan antara dua besaran. Model dengan tiga besaran atau lebih hanya disinggung sebagai "
    "perluasan.",
    s(
        "Variasi proporsional langsung",
        "Pembaca mampu menyusun model proporsional langsung dari data.",
        ["Bentuk y = kx", "Konstanta pembanding", "Pemeriksaan"],
        "Pada variasi langsung, satu besaran sebanding dengan besaran lain sehingga nisbahnya tetap. Konstanta pembandingnya "
        "ditentukan dari satu pasangan data.",
        "Tulis bentuknya, tentukan konstanta dari data, lalu periksa kecocokannya pada pasangan data lain.",
        "Contoh: biaya sebanding jumlah satuan dengan tarif 2,5 memberi biaya 30 untuk 12 satuan. Latihan: tentukan tarif bila 20 "
        "satuan berbiaya 45.",
        "Pembahasan tidak membahas variasi langsung yang hanya berlaku pada selang terbatas; bentuk sederhana dipakai.",
        "Subbab ini melanjutkan pemilihan peubah Bab 2 dan menjadi model pertama.",
        "Menentukan konstanta pembanding dari nisbah yang terbalik sehingga nilainya keliru.",
        S1,
    ),
    s(
        "Variasi kebalikan",
        "Pembaca mampu menyusun model variasi kebalikan dan memeriksanya.",
        ["Bentuk y = k/x", "Hasil kali tetap", "Batas keberlakuan"],
        "Pada variasi kebalikan, hasil kali kedua besaran tetap sehingga kenaikan satu besaran menurunkan yang lain. Model semacam "
        "ini gagal di sekitar nilai nol.",
        "Tulis bentuknya, periksa hasil kali datanya, lalu tentukan batas nilai yang masih wajar.",
        "Contoh: hasil kali tekanan dan volume tetap sebesar 6 memberi volume 1,5 ketika tekanannya 4. Latihan: tentukan tekanan "
        "bila volumenya 2.",
        "Pembahasan tidak membahas variasi kebalikan berpangkat; pangkat satu dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk kedua.",
        "Memakai variasi kebalikan sampai nilai nol sehingga hasilnya tidak berhingga.",
        S3,
    ),
    s(
        "Menentukan konstanta dari data",
        "Pembaca mampu menentukan konstanta pembanding dari beberapa data.",
        ["Satu pasangan", "Rata-rata nisbah", "Pemeriksaan sebaran"],
        "Konstanta pembanding dapat ditentukan dari satu pasangan data atau, bila data lebih dari satu, dari nisbah rata-ratanya. "
        "Sebaran nisbah menunjukkan apakah hubungannya memang sebanding.",
        "Hitung nisbah tiap pasangan, bandingkan sebarannya, lalu tetapkan konstanta yang mewakili.",
        "Contoh: data berpasangan yang nisbahnya berkisar antara 2,0 dan 2,1 mendukung hubungan proporsional dengan konstanta 2,05. "
        "Latihan: hitung nisbah untuk tiga pasangan data pilihan Anda.",
        "Pembahasan tidak membahas pencocokan kuadrat terkecil; nisbah rata-rata dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi cara penentuan.",
        "Memakai satu pasangan data tanpa memeriksa sebaran nisbah pasangan lain.",
        S4,
    ),
    s(
        "Batas model proporsional",
        "Pembaca mampu menyebutkan batas keberlakuan model proporsional sederhana.",
        ["Selang terbatas", "Kejenuhan", "Pengaruh lain"],
        "Model proporsional hanya berlaku pada selang terbatas. Pada nilai besar, kejenuhan dan pengaruh lain biasanya muncul "
        "sehingga hubungannya tidak lagi sebanding.",
        "Tentukan selang datanya, periksa penyimpangan di ujungnya, lalu tentukan batas keberlakuannya.",
        "Contoh: biaya per satuan yang tetap gagal pada pembelian sangat besar karena potongan harga. Latihan: tentukan batas "
        "keberlakuan model proporsional pada data pilihan Anda.",
        "Pembahasan tidak membahas model kejenuhan secara rinci; batasnya yang ditandai.",
        "Subbab ini melanjutkan Subbab A sampai C serta menjadi kendali model.",
        "Memakai model proporsional di luar selang datanya tanpa peringatan.",
        S2,
    ),
    s(
        "Dari model sederhana ke model dinamis",
        "Pembaca mampu menjelaskan kapan model sederhana perlu diganti model dinamis.",
        ["Perubahan terhadap waktu", "Umpan balik", "Tanda peralihan"],
        "Model sederhana diganti model dinamis ketika besaran yang dimodelkan berubah terhadap waktu dan perubahannya dipengaruhi "
        "nilai besaran itu sendiri. Tanda peralihan itu adalah munculnya laju dalam pertanyaan.",
        "Periksa apakah pertanyaannya menyangkut perubahan, periksa umpan baliknya, lalu tentukan jenis modelnya.",
        "Contoh: pertanyaan tentang jumlah tabungan setelah beberapa tahun menuntut model dinamis, bukan sekadar proporsional. "
        "Latihan: tentukan jenis model untuk pertanyaan tentang suhu minuman setelah sepuluh menit.",
        "Pembahasan tidak membahas persamaan diferensial secara rinci; rujukan ke Buku 35 dipakai.",
        "Subbab ini menutup Bab 3 dan menyambung ke model proyektil Bab 4.",
        "Memakai model proporsional untuk pertanyaan yang menyangkut laju perubahan.",
        S1,
    ),
)
