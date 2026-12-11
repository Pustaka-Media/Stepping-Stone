# -*- coding: utf-8 -*-
"""bab40_c02.py — Bab 2 Buku 40: Variabel, Asumsi, dan Skala dalam Model."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan pemilihan peubah."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan skala dan satuan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Variables and Assumptions*, penetapan peubah model."
S4 = "Paul's Online Math Notes, *Calculus — Modeling*, contoh asumsi model."

BAB = bab(
    "Variabel, Asumsi, dan Skala dalam Model",
    "Bab ini menentukan peubah yang relevan, menuliskan asumsi yang dipakai, dan memilih skala yang membenarkan penyederhanaan "
    "model.",
    "Pembahasan dibatasi pada model dengan beberapa peubah dan satu atau dua parameter. Model dengan puluhan parameter tidak "
    "dibahas.",
    s(
        "Memilih peubah yang relevan",
        "Pembaca mampu memilih peubah yang relevan bagi pertanyaan model.",
        ["Peubah bebas", "Peubah tak bebas", "Peubah yang dibuang"],
        "Peubah relevan adalah peubah yang muncul pada pertanyaan dan berpengaruh nyata pada jawabannya. Peubah lain dibuang dengan "
        "alasan yang dicatat agar penyederhanaannya tidak menyesatkan.",
        "Daftar semua besaran yang mungkin, hubungkan dengan pertanyaannya, lalu tetapkan yang dipakai dan yang dibuang.",
        "Contoh: pada model biaya perjalanan, jarak dan tarif dipakai sedangkan warna kendaraan dibuang. Latihan: pilih peubah untuk "
        "model antrean layanan.",
        "Pembahasan tidak membahas pemilihan peubah secara statistik; penalaran kewajaran dipakai.",
        "Subbab ini melanjutkan siklus pemodelan Bab 1 dan menjadi langkah pertama.",
        "Memasukkan semua besaran yang terukur sehingga modelnya tidak dapat diselesaikan.",
        S3,
    ),
    s(
        "Menuliskan asumsi secara tegas",
        "Pembaca mampu menuliskan asumsi model secara tegas dan dapat diperiksa.",
        ["Asumsi kesebandingan", "Asumsi pengabaian", "Pemeriksaan"],
        "Asumsi ditulis sebagai pernyataan yang dapat diperiksa kebenarannya, misalnya laju sebanding dengan besaran tertentu atau "
        "pengaruh tertentu diabaikan. Asumsi yang kabur tidak dapat diuji.",
        "Tulis pernyataan asumsinya, tentukan cara memeriksanya, lalu catat akibatnya bila asumsi itu gagal.",
        "Contoh: asumsi bahwa biaya per satuan tetap mengabaikan potongan harga pada pembelian besar. Latihan: tulis tiga asumsi "
        "untuk model pertumbuhan tabungan.",
        "Pembahasan tidak membahas pengujian asumsi secara statistik; penulisan tegasnya yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi kendali model.",
        "Menuliskan asumsi sebagai kalimat umum yang tidak dapat diperiksa.",
        S1,
    ),
    s(
        "Skala dan penyederhanaan",
        "Pembaca mampu memilih skala yang membenarkan penyederhanaan model.",
        ["Orde besaran", "Pengaruh kecil", "Perbandingan"],
        "Penyederhanaan dibenarkan bila pengaruh yang dibuang jauh lebih kecil daripada pengaruh utama pada skala yang dipakai. "
        "Perbandingan orde besaran menjadi alat pemeriksanya.",
        "Tentukan skala persoalannya, bandingkan orde tiap pengaruh, lalu buang pengaruh yang jauh lebih kecil.",
        "Contoh: pada perjalanan empat jam, pengaruh percepatan awal berorde detik dapat diabaikan. Latihan: tentukan pengaruh yang "
        "dapat dibuang pada model pendinginan minuman.",
        "Pembahasan tidak membahas analisis dimensi secara rinci; perbandingan orde dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi dasar penyederhanaan.",
        "Membuang pengaruh tanpa membandingkan ordenya sehingga modelnya menyimpang.",
        S2,
    ),
    s(
        "Satuan dan konsistensi",
        "Pembaca mampu memeriksa konsistensi satuan pada model.",
        ["Satuan tiap suku", "Faktor pengubah", "Pemeriksaan hasil"],
        "Setiap suku dalam satu persamaan model harus bersatuan sama. Ketidaksesuaian satuan biasanya menandakan parameter yang "
        "salah tempat atau faktor pengubah yang terlupa.",
        "Tulis satuan tiap sukunya, samakan satuannya, lalu periksa nilai parameter beserta satuannya.",
        "Contoh: biaya tetap bersatuan rupiah harus dijumlahkan dengan tarif bersatuan rupiah per satuan dikali jumlah satuan. "
        "Latihan: periksa satuan model jarak sama dengan kecepatan dikali waktu.",
        "Pembahasan tidak membahas sistem satuan tertentu; konsistensi antar suku dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi pemeriksaan wajib.",
        "Menjumlahkan besaran bersatuan berbeda karena angkanya saja yang dianggap penting.",
        S4,
    ),
    s(
        "Mendokumentasikan pilihan peubah dan asumsi",
        "Pembaca mampu mendokumentasikan pilihan peubah dan asumsi dalam satu tabel.",
        ["Tabel peubah", "Alasan pemilihan", "Catatan pembuangan"],
        "Dokumentasi memuat tabel peubah beserta satuannya, alasan pemilihannya, dan catatan peubah yang dibuang. Dokumen itu "
        "memudahkan pemeriksaan ulang dan perbaikan model.",
        "Susun tabelnya, isi alasan tiap baris, lalu tambahkan catatan pembuangan.",
        "Contoh: tabel untuk model biaya perjalanan memuat jarak bersatuan kilometer dan tarif bersatuan rupiah per kilometer. "
        "Latihan: susun tabel untuk model pertumbuhan tabungan.",
        "Pembahasan tidak membahas format tabel tertentu; isi yang lengkap dipakai.",
        "Subbab ini menutup Bab 2 dan menyambung ke model proporsional Bab 3.",
        "Menyusun tabel tanpa alasan pemilihan sehingga pembuangannya tidak dapat diperiksa.",
        S3,
    ),
)
