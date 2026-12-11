# -*- coding: utf-8 -*-
"""bab40_c16.py — Bab 16 Buku 40: Mengomunikasikan Model: Laporan, Grafik, dan Simpulan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan penyajian hasil."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan grafik dan tafsiran."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Communicating Results*, laporan model."
S4 = "Paul's Online Math Notes, *Calculus — Writing Up Solutions*, penyajian hasil perhitungan."

BAB = bab(
    "Mengomunikasikan Model: Laporan, Grafik, dan Simpulan",
    "Bab ini menyajikan model, hasil, dan keterbatasannya secara jelas kepada pembaca nonspesialis melalui laporan, grafik, dan "
    "simpulan bersyarat.",
    "Pembahasan dibatasi pada laporan pendek satu model. Penyajian untuk banyak model sekaligus tidak dibahas.",
    s(
        "Struktur laporan model",
        "Pembaca mampu menyusun struktur laporan model yang lengkap.",
        ["Masalah dan tujuan", "Model dan asumsi", "Hasil dan batas"],
        "Struktur laporan memuat masalah beserta tujuannya, model beserta asumsinya, hasil beserta ukuran galatnya, dan batas "
        "keberlakuannya. Urutan itu memudahkan pembaca menilai kesimpulannya.",
        "Susun kerangka laporannya, isi tiap bagian, lalu periksa kelengkapannya.",
        "Contoh: laporan model biaya memuat tarif terkalibrasi 2,0357 dan jumlah kuadrat residu 0,0421 beserta catatan batasnya. "
        "Latihan: susun kerangka laporan untuk model aliran Bab 11.",
        "Pembahasan tidak membahas format lembaga tertentu; struktur umum dipakai.",
        "Subbab ini melanjutkan iterasi Bab 15 dan menjadi langkah pertama penyajian.",
        "Menyajikan hasil tanpa menyebut tujuan awalnya sehingga pembaca tidak dapat menilai kecocokannya.",
        S3,
    ),
    s(
        "Memilih grafik yang menunjang",
        "Pembaca mampu memilih grafik yang menunjang simpulan.",
        ["Data dan model bersama", "Residu", "Skala yang jujur"],
        "Grafik yang menunjang simpulan menampilkan data dan model pada sumbu yang sama serta residunya. Skala sumbu dipilih agar "
        "perbedaan yang dibicarakan terlihat tanpa melebih-lebihkannya.",
        "Pilih jenis grafiknya, tentukan skalanya, lalu periksa apakah grafik itu menunjang simpulannya.",
        "Contoh: grafik data bersama model dengan sumbu berskala wajar menunjukkan kecocokan tanpa membesar-besarkan penyimpangan "
        "kecil. Latihan: pilih grafik untuk laporan model periodik Bab 6.",
        "Pembahasan tidak membahas estetika grafik; kejujuran skala yang ditekankan.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat penyajian.",
        "Memotong sumbu tegak sehingga perbedaan kecil tampak sangat besar.",
        S1,
    ),
    s(
        "Menyatakan angka dengan jujur",
        "Pembaca mampu menyatakan angka hasil model secara jujur.",
        ["Angka penting", "Ketelitian data", "Pembulatan"],
        "Jumlah angka yang disajikan disesuaikan dengan ketelitian datanya. Menyajikan angka berlebih memberi kesan teliti yang "
        "tidak didukung datanya.",
        "Periksa ketelitian datanya, tentukan jumlah angka yang wajar, lalu bulatkan hasilnya sesuai.",
        "Contoh: data dengan dua angka penting tidak mendukung penyajian tarif sampai lima angka. Latihan: bulatkan satu hasil "
        "model Anda secara wajar.",
        "Pembahasan tidak membahas aturan pembulatan resmi; kewajaran ketelitian dipakai.",
        "Subbab ini melanjutkan Subbab A dan pembacaan data Bab 8.",
        "Menyalin angka dari kalkulator seluruhnya tanpa menyesuaikan ketelitiannya.",
        S4,
    ),
    s(
        "Menyusun simpulan bersyarat",
        "Pembaca mampu menyusun simpulan bersyarat yang tidak melampaui model.",
        ["Syarat keberlakuan", "Rumusan tegas", "Peringatan"],
        "Simpulan bersyarat menyebut syarat keberlakuan modelnya secara tegas, misalnya berlaku untuk jumlah tertentu dan pada "
        "selang data tertentu. Peringatan ditambahkan bila model dipakai mendekati batasnya.",
        "Tulis simpulannya, sebutkan syaratnya, lalu tambahkan peringatan di dekat batasnya.",
        "Contoh: simpulan bahwa biaya naik sebanding jumlah berlaku untuk pemakaian di bawah dua ratus satuan. Latihan: susun "
        "simpulan bersyarat untuk model pilihan Anda.",
        "Pembahasan tidak membahas gaya bahasa laporan; ketegasan syarat yang ditekankan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi penutup penyajian.",
        "Menyusun simpulan umum yang berlaku di luar selang datanya.",
        S2,
    ),
    s(
        "Menyampaikan kepada pembaca nonspesialis",
        "Pembaca mampu menyampaikan hasil model kepada pembaca nonspesialis.",
        ["Tanpa jargon berlebih", "Contoh konkret", "Batas yang jelas"],
        "Penyampaian kepada nonspesialis menghindari jargon berlebih, memakai contoh konkret, dan tetap menyebut batasnya. "
        "Penyederhanaan bahasa tidak boleh menghilangkan syarat keberlakuannya.",
        "Ganti istilah teknis dengan padanan yang jelas, beri contoh konkret, lalu sebutkan batasnya dalam bahasa sederhana.",
        "Contoh: menjelaskan tarif 2,04 per satuan sebagai tambahan biaya sekitar dua rupiah untuk tiap satuan tambahan. Latihan: "
        "jelaskan satu hasil model Anda dalam tiga kalimat.",
        "Pembahasan tidak membahas teknik presentasi; kejelasan bahasa dipakai.",
        "Subbab ini menutup Bab 16 dan menyambung ke peta keputusan Bab 17.",
        "Menyederhanakan bahasa sampai syarat keberlakuannya hilang.",
        S3,
    ),
)
