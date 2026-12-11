# -*- coding: utf-8 -*-
"""bab21_c20.py — Bab 20 Buku 21: Tinjauan Terpadu Garis dan Permukaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 dan §16.7 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 dan §6.6 ringkasan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Line and Surface Integrals Recap*."

BAB = bab(
    "Tinjauan Terpadu Garis dan Permukaan",
    "Bab ini merangkum konsep, rumus, dan kondisi orientasi kedua jenis integral berdampingan.",
    "Tanpa tambahan rumus baru; bab ini hanya menata ulang bahan Bab 1 sampai Bab 15.",
    s(
        "Daftar rumus garis dan permukaan",
        "Pembaca mampu menyusun daftar rumus, lalu mencocokkan setiap rumus dengan unsurnya.",
        [
            "Rumus garis ∫f ds dan rumus permukaan ∬g dS",
            "Unsur ‖r′(t)‖ dt dan ‖r_u × r_v‖ du dv",
            "Contoh kurva dan permukaan sederhana",
        ],
        "Daftar rumus memuat integral garis dan integral permukaan beserta unsurnya. Pencocokan unsur menjadi kunci agar rumus "
        "tidak tertukar.",
        "Pertama tuliskan rumus garisnya, lalu rumus permukaannya, kemudian cocokkan unsurnya, misalnya kurva dan permukaan "
        "sederhana.",
        "Contoh: integral garis memakai ‖r′(t)‖ dt, sedangkan integral permukaan memakai ‖r_u × r_v‖ du dv. Latihan: cocokkan "
        "unsur untuk permukaan grafik z = f(x, y).",
        "Pembahasan tidak menambahkan rumus medan vektor; rumus itu berada di Buku 24 sampai Buku 28.",
        "Subbab ini memakai rumus Bab 2 dan rumus Bab 11.",
        "Menukar unsur garis dan permukaan, sehingga hasilnya tidak sesuai dimensi wilayahnya.",
        S1,
    ),
    s(
        "Peta orientasi kedua jenis integral",
        "Pembaca mampu memetakan pengaruh orientasi, lalu menyimpulkan perlakuan tiap jenis integral.",
        [
            "Integral skalar yang tidak bergantung orientasi",
            "Integral medan vektor yang bergantung orientasi",
            "Contoh ruas dan bidang",
        ],
        "Integral skalar tidak berubah bila orientasinya dibalik, sedangkan integral medan vektor berubah tanda. Pemetaan itu "
        "mencegah kesalahan tanda pada bab berikutnya.",
        "Pertama tentukan jenis integralnya, lalu periksa ketergantungan orientasinya, kemudian simpulkan perlakuannya, misalnya "
        "ruas dan bidang.",
        "Contoh: integral f ds pada ruas tidak berubah tanda bila arahnya dibalik, sedangkan integral F · dr berubah. Latihan: "
        "bandingkan keduanya pada lingkaran penuh.",
        "Pembahasan tidak membahas orientasi pada permukaan tak terorientasi; bentuk itu ada pada Bab 12.",
        "Subbab ini memakai Bab 5 dan Bab 12 serta Subbab A.",
        "Memberi tanda negatif pada integral skalar karena arahnya dibalik.",
        S2,
    ),
    s(
        "Kaitan massa kawat dan massa selimut",
        "Pembaca mampu membandingkan kedua besaran massa, lalu menjelaskan perbedaan unsur dan satuannya.",
        [
            "Kepadatan linier pada kawat",
            "Kepadatan permukaan pada selimut",
            "Contoh kawat dan selimut berukuran sama",
        ],
        "Massa kawat dan massa selimut memakai pola yang sama, yaitu integral kepadatan terhadap unsurnya. Perbedaannya terletak "
        "pada jenis unsur dan satuan kepadatannya.",
        "Pertama tentukan objeknya, lalu pilih unsur dan satuan kepadatannya, kemudian hitung massanya, misalnya kawat dan "
        "selimut berukuran sama.",
        "Contoh: kawat panjang 2 dengan kepadatan 3 bermassa 6, sedangkan selimut luas 2 dengan kepadatan 3 juga bermassa 6. "
        "Latihan: bandingkan satuan kedua hasil itu.",
        "Pembahasan tidak membahas benda pejal berkepadatan ruang; bentuk itu ada pada Buku 19 Bab 10.",
        "Subbab ini memakai massa kawat pada Bab 6 serta massa selimut pada Bab 14.",
        "Menuliskan satuan massa kawat sebagai massa per luas, sehingga satuannya tertukar.",
        S3,
    ),
    s(
        "Kesalahan yang paling sering muncul",
        "Pembaca mampu memilih kesalahan yang paling sering muncul, lalu menyebutkan cara menghindarinya.",
        [
            "Kesalahan unsur dan batas",
            "Kesalahan orientasi dan cabang",
            "Contoh tiga kesalahan utama",
        ],
        "Kesalahan yang paling sering muncul adalah unsur yang tertukar, batas parameter yang salah, dan pemilihan cabang yang "
        "keliru. Ketiganya dapat dicegah dengan pemeriksaan dimensi dan satuan.",
        "Pertama periksa unsurnya, lalu periksa batasnya, kemudian periksa cabangnya, misalnya tiga kesalahan utama.",
        "Contoh: memakai du dv sebagai unsur permukaan membuat luasnya sama dengan luas parameternya. Latihan: sebutkan cara "
        "menghindari kesalahan orientasi.",
        "Pembahasan tidak membahas kesalahan pada medan vektor; daftarnya ada pada Buku 24.",
        "Subbab ini memakai Bab 16 dan Subbab A sampai C.",
        "Memeriksa hasil akhir saja tanpa memeriksa unsur dan batas yang dipakai.",
        S1,
    ),
    s(
        "Alur kerja lima langkah",
        "Pembaca mampu memakai alur kerja lima langkah, lalu menerapkannya pada soal baru.",
        [
            "Kenali objek, pilih unsur, tentukan batas, hitung, periksa",
            "Pemeriksaan pada dua langkah terakhir",
            "Contoh soal gabungan sederhana",
        ],
        "Alur kerja lima langkah dimulai dari mengenali objek dan berakhir dengan pemeriksaan hasil. Urutan itu mencegah "
        "pengerjaan yang melompat ke perhitungan.",
        "Pertama kenali objeknya, lalu pilih unsurnya, kemudian tentukan batasnya, hitung, dan periksa hasilnya, misalnya soal "
        "gabungan sederhana.",
        "Contoh: soal massa selimut diselesaikan lewat lima langkah mulai dari objek permukaan sampai pemeriksaan taksiran. "
        "Latihan: terapkan alur itu pada soal panjang kawat.",
        "Pembahasan tidak membahas alur kerja untuk soal medan vektor; alurnya sedikit berbeda.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Bab 17.",
        "Melompat langsung ke perhitungan, sehingga unsur dan batasnya tidak pernah diperiksa.",
        S2,
    ),
    s(
        "Kasus batas: soal yang menuntut dua jenis integral",
        "Pembaca mampu mengenali soal dua jenis integral, lalu memecahnya menjadi dua bagian.",
        [
            "Besaran pada kurva dan permukaan sekaligus",
            "Pemecahan menjadi dua perhitungan",
            "Contoh rangka kawat dengan selimut",
        ],
        "Sebagian soal menuntut dua jenis integral karena besarannya tersebar pada kurva dan permukaan. Soal seperti itu dipecah "
        "menjadi dua perhitungan lalu hasilnya digabungkan.",
        "Pertama pisahkan objeknya, lalu hitung tiap bagian, kemudian gabungkan hasilnya, misalnya rangka kawat dengan selimut.",
        "Contoh: massa rangka kawat berjumlah 3 dan selimut penutupnya berjumlah 5 memberi massa total 8. Latihan: hitung total "
        "bila selimutnya dua kali lebih rapat.",
        "Pembahasan tidak membahas penggabungan lebih dari dua bagian; bentuk itu dipecah berulang.",
        "Subbab ini memakai Subbab A sampai E dan menutup tinjauan terpadu.",
        "Menjumlahkan hasil dari dua objek tanpa memeriksa satuannya, sehingga gabungannya tidak bermakna.",
        S3,
    ),
)
