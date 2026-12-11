# -*- coding: utf-8 -*-
"""bab40_c19.py — Bab 19 Buku 40: Tinjauan Terpadu: Dari Persamaan ke Keputusan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan penerapan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan pemodelan."
S3 = "MIT OpenCourseWare 18.01SC, *Summary Notes*, alur pemodelan sampai keputusan."
S4 = "Paul's Online Math Notes, *Calculus — Summary*, ringkasan penerapan kalkulus."

BAB = bab(
    "Tinjauan Terpadu: Dari Persamaan ke Keputusan",
    "Bab ini merangkum alur dari formulasi persamaan sampai keputusan berbasis hasil model dalam satu peta yang dapat dipakai "
    "ulang.",
    "Pembahasan bersifat merangkum dan tidak memperkenalkan alat baru. Alat kalkulus hanya dirujuk beserta buku asalnya.",
    s(
        "Peta alur dari masalah ke keputusan",
        "Pembaca mampu memetakan alur dari masalah sampai keputusan.",
        ["Formulasi", "Penyelesaian", "Keputusan"],
        "Alur berjalan dari masalah menuju formulasi, penyelesaian, verifikasi, dan akhirnya keputusan. Setiap tahap memakai "
        "keluaran tahap sebelumnya sebagai masukan.",
        "Susun tahapnya, hubungkan keluarannya, lalu tandai tempat keputusan diambil.",
        "Contoh: keputusan jumlah produksi diambil setelah model laba terverifikasi dan sensitivitasnya diketahui. Latihan: susun "
        "peta alur untuk keputusan tarif layanan.",
        "Pembahasan tidak membahas pengambilan keputusan organisasi; alur teknisnya dipakai.",
        "Subbab ini melanjutkan siklus Bab 1 dan menjadi peta pertama.",
        "Mengambil keputusan sebelum model diverifikasi sehingga dasarnya rapuh.",
        S3,
    ),
    s(
        "Peta alat menurut bentuk pertanyaan",
        "Pembaca mampu memetakan alat kalkulus menurut bentuk pertanyaannya.",
        ["Laju dan akumulasi", "Nilai terbaik", "Kecocokan data"],
        "Pertanyaan tentang laju memakai turunan, pertanyaan tentang akumulasi memakai integral, pertanyaan tentang nilai terbaik "
        "memakai optimasi, dan pertanyaan tentang kecocokan data memakai ukuran galat.",
        "Kenali bentuk pertanyaannya, tentukan alatnya, lalu rujuk buku asal alat itu.",
        "Contoh: pertanyaan tentang total biaya seratus satuan memakai integral, sedangkan jumlah terbaik memakai optimasi. Latihan: "
        "petakan alat untuk pertanyaan tentang waktu mencapai keseimbangan.",
        "Pembahasan tidak menurunkan alat itu; pemetaannya yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan Bab 1 serta menjadi peta kedua.",
        "Memakai optimasi untuk pertanyaan yang hanya menuntut perhitungan nilai.",
        S1,
    ),
    s(
        "Peta batas keberlakuan",
        "Pembaca mampu memetakan batas keberlakuan tiap model yang dipelajari.",
        ["Model proporsional", "Model aliran", "Model diskret"],
        "Setiap model memiliki batas: model proporsional gagal di luar selang datanya, model aliran mengandaikan pencampuran "
        "sempurna, dan model diskret menuntut langkah yang sesuai skala pertanyaannya.",
        "Daftar modelnya, tulis batasnya, lalu hubungkan dengan keadaan yang melanggarnya.",
        "Contoh: model tangki dengan pencampuran sempurna gagal pada tangki bervolume besar tanpa pengaduk. Latihan: daftar batas "
        "untuk tiga model pilihan Anda.",
        "Pembahasan tidak membahas perluasan tiap model; batasnya yang dipetakan.",
        "Subbab ini melanjutkan Subbab A dan Bab 13 serta menjadi peta ketiga.",
        "Memakai model di luar batasnya tanpa peringatan.",
        S2,
    ),
    s(
        "Peta kendali mutu",
        "Pembaca mampu memetakan langkah kendali mutu model.",
        ["Daftar periksa formulasi", "Verifikasi data", "Sensitivitas"],
        "Kendali mutu berjalan dari daftar periksa formulasi, verifikasi terhadap data, sampai analisis sensitivitas. Ketiga "
        "langkah itu menjadi syarat sebelum hasil model dipakai bagi keputusan.",
        "Susun langkahnya, tetapkan keluarannya, lalu periksa kelengkapannya sebelum keputusan.",
        "Contoh: model yang lulus ketiga langkah itu masih dapat gagal, tetapi kegagalannya tidak lagi karena kekeliruan dasar. "
        "Latihan: terapkan peta ini pada model Bab 11.",
        "Pembahasan tidak membahas audit model formal; langkah kendali praktis dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi peta keempat.",
        "Melewati analisis sensitivitas karena hasil model sudah cocok dengan data.",
        S4,
    ),
    s(
        "Arah lanjutan setelah buku ini",
        "Pembaca mampu menyebutkan arah lanjutan setelah buku ini.",
        ["Optimasi operasional", "Model dinamis", "Model probabilistik"],
        "Setelah buku ini, pembaca dapat melanjutkan ke optimasi operasional pada cabang Matematika Terapan, model dinamis pada "
        "Buku 35 sampai Buku 37, dan model probabilistik di luar cakupan kalkulus.",
        "Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan arah lanjutannya.",
        "Contoh: optimasi operasional dengan banyak kendala dibahas pada cabang Matematika Terapan. Latihan: sebutkan dua arah "
        "lanjutan yang paling menarik bagi Anda.",
        "Pembahasan tidak merinci isi arah lanjutan; kaitannya yang ditunjukkan.",
        "Subbab ini menutup Bab 19 dan menyambung ke latihan validasi Bab 20.",
        "Menganggap buku ini sudah mencakup optimasi operasional secara penuh.",
        S3,
    ),
)
