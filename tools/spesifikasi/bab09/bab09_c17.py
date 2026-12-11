# -*- coding: utf-8 -*-
"""bab09_c17.py — Bab 17 Buku 09: Nilai Awal dan Penentuan Konstanta dari Satu Titik."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Nilai Awal dan Penentuan Konstanta dari Satu Titik",
    "Bab ini mengubah keluarga antiturunan menjadi satu fungsi tertentu melalui satu data awal. Polanya dipakai "
    "pada banyak soal terapan, sehingga langkahnya perlu dikuasai secara tetap.",
    s(
        "Pola nilai awal: dari keluarga menuju satu fungsi",
        "Pembaca mampu menjalankan empat langkah nilai awal, lalu menunjukkan bahwa hasilnya tunggal.",
        [
            "Empat langkah: antiturunan umum, substitusi data, selesaikan konstanta, tulis hasil",
            "Ketunggalan hasil setelah data dipakai",
            "Contoh f′(x) = 2x dengan f(1) = 5",
        ],
        "Nilai awal adalah satu pasangan data yang menghubungkan masukan dengan keluaran antiturunan. Satu data "
        "menetapkan satu konstanta, sehingga hasilnya menjadi tunggal.",
        "Pertama cari antiturunan umum, lalu substitusi data awal, kemudian selesaikan konstantanya, dan terakhir tulis "
        "hasil lengkapnya, misalnya f′(x) = 2x dengan f(1) = 5.",
        "Contoh: f′(x) = 2x dan f(1) = 5 memberi f(x) = x² + 4. Latihan: tentukan f bila f′(x) = 6x dan f(0) = 1.",
        "Pembahasan hanya memakai data berbentuk nilai fungsi; data berbentuk kemiringan dibahas pada Subbab D.",
        "Subbab ini memakai Bab 16 Subbab C dan menjadi pola bagi seluruh bab.",
        "Menuliskan konstanta hasil penyelesaian sebagai C lagi, sehingga nilainya tidak tampak pada hasil akhir.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 masalah nilai awal.",
    ),
    s(
        "Dua data untuk dua kali integrasi",
        "Pembaca mampu menetapkan dua konstanta dari dua data berurutan, lalu memeriksa hasilnya pada kedua data itu.",
        [
            "Urutan pemakaian data: konstanta pertama lebih dahulu",
            "Data dapat berupa nilai dan kemiringan",
            "Contoh f″(x) = 6 dengan f′(0) = 2 dan f(0) = 1",
        ],
        "Integrasi dua kali menghasilkan dua konstanta, sehingga diperlukan dua data. Data pertama menetapkan konstanta "
        "dari integrasi kedua, lalu data kedua menetapkan sisanya.",
        "Pertama integrasikan sekali dan pakai data pertama, lalu integrasikan lagi dan pakai data kedua, kemudian "
        "periksa keduanya, misalnya f″ = 6 memberi f′ = 6x + C₁.",
        "Contoh: f″(x) = 6 dengan f′(0) = 2 dan f(0) = 1 memberi f(x) = 3x² + 2x + 1. Latihan: tentukan f bila "
        "f″(x) = 12x, f′(1) = 6, dan f(0) = 0.",
        "Pembahasan tidak membahas masalah nilai batas dengan data di dua ujung berbeda; bentuk itu menjadi bahan "
        "Buku 35.",
        "Subbab ini memakai Subbab A dan menjadi latihan urutan.",
        "Memakai kedua data pada tahap yang sama, sehingga satu konstanta tidak pernah ditetapkan dan hasilnya masih "
        "memuat C.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 masalah dua data.",
    ),
    s(
        "Data awal yang berupa laju dan tafsirannya",
        "Pembaca mampu menafsirkan data awal yang berupa laju, lalu memakai tafsiran itu untuk memeriksa kewajaran "
        "hasil.",
        [
            "Data laju sebagai nilai turunan di satu titik",
            "Tafsiran satuan pada konstanta",
            "Contoh kecepatan awal pada gerak",
        ],
        "Data awal dapat berupa nilai fungsi maupun laju. Bila datanya berupa laju, satuannya berbeda dan konstanta "
        "yang dihasilkan membawa satuan yang sesuai.",
        "Pertama tentukan jenis data, lalu tentukan satuannya, kemudian periksa kesesuaian satuan hasil, misalnya "
        "kecepatan awal bersatuan meter per detik.",
        "Contoh: bila v(t) = 2t + v₀ dengan v(0) = 3 m/det, maka v(t) = 2t + 3. Latihan: tentukan satuan konstanta "
        "pada soal posisi dengan data kecepatan.",
        "Pembahasan tidak membahas gerak dengan percepatan berubah; bentuk itu menjadi bahan Buku 35.",
        "Subbab ini memakai Subbab A dan tafsiran laju Buku 04 Bab 8.",
        "Mengabaikan satuan data, sehingga konstanta hasilnya dilaporkan tanpa satuan yang sesuai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 data awal berupa laju.",
    ),
    s(
        "Pemeriksaan hasil setelah konstanta ditetapkan",
        "Pembaca mampu memeriksa hasil akhir dengan dua cara sekaligus, yaitu penurunan dan pencocokan data awal.",
        [
            "Pemeriksaan ganda: turunkan dan substitusi data",
            "Kesalahan yang hanya tertangkap oleh satu pemeriksaan",
            "Contoh pemeriksaan f(x) = x² + 4",
        ],
        "Hasil akhir nilai awal harus lulus dua pemeriksaan: turunannya harus kembali ke fungsi yang diketahui, dan "
        "nilainya di titik awal harus sama dengan data. Keduanya menangkap kesalahan yang berbeda.",
        "Pertama turunkan hasil untuk memeriksa arah, lalu substitusi titik awal untuk memeriksa konstanta, kemudian "
        "bandingkan keduanya, misalnya x² + 4 diturunkan menjadi 2x.",
        "Contoh: f(x) = x² + 4 lulus kedua pemeriksaan untuk f′ = 2x dan f(1) = 5. Latihan: periksa f(x) = 3x² + 2x + 1 "
        "pada f′(0) = 2.",
        "Pembahasan tidak menambah pemeriksaan ketiga; dua cara itu sudah cukup untuk kasus satu dan dua konstanta.",
        "Subbab ini memakai Subbab A sampai C dan menjadi penutup rangkaian nilai awal.",
        "Memeriksa hanya penurunan, sehingga konstanta yang salah tetap lolos karena turunannya tidak berubah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 pemeriksaan hasil nilai awal.",
    ),
    s(
        "Data yang tidak konsisten dan cara mengenalinya",
        "Pembaca mampu mengenali data awal yang saling bertentangan, lalu menjelaskan mengapa persoalannya tidak "
        "memiliki penyelesaian.",
        [
            "Gejala data bertentangan: konstanta berbeda dari dua data yang sama peran",
            "Penyebab: kekeliruan penulisan soal atau salah baca data",
            "Contoh dua data yang menuntut konstanta berbeda",
        ],
        "Data awal yang saling bertentangan menghasilkan dua nilai konstanta berbeda untuk satu antiturunan. Keadaan "
        "itu menandakan soal atau pembacaan data yang keliru, bukan kekurangan teknik.",
        "Pertama tetapkan konstanta dari data pertama, lalu periksa apakah data kedua terpenuhi, kemudian laporkan "
        "pertentangannya bila tidak, misalnya dua data yang menuntut C = 4 dan C = 7 sekaligus.",
        "Contoh: f′(x) = 2x dengan f(1) = 5 dan f(2) = 3 saling bertentangan karena data kedua menuntut C = −1. "
        "Latihan: periksa kekonsistenan f(0) = 2 dan f(1) = 5 pada f′(x) = 3x².",
        "Pembahasan tidak membahas pencocokan data terukur yang mengandung galat; hal itu menjadi bahan Buku 08 Bab 14.",
        "Subbab ini memakai Subbab A sampai D dan menjadi peringatan bagi soal terapan.",
        "Memaksakan satu konstanta pada dua data yang bertentangan, lalu melaporkan hasil yang tidak memenuhi salah "
        "satu data.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 data yang tidak "
        "konsisten.",
    ),
    s(
        "Data awal pada soal yang memuat nilai mutlak",
        "Pembaca mampu memakai data awal untuk memilih konstanta pada selang yang benar ketika antiturunannya sepotong.",
        [
            "Data awal menentukan selang yang dipakai",
            "Konstanta pada selang lain ditetapkan melalui syarat sambung",
            "Contoh antiturunan |x| dengan f(2) = 5",
        ],
        "Pada antiturunan sepotong, data awal hanya menetapkan konstanta pada selang tempat data itu berada. "
        "Konstanta selang lain ditetapkan melalui syarat sambung, bukan melalui data tambahan.",
        "Pertama tentukan selang data, lalu tetapkan konstantanya, kemudian sambungkan selang lain, misalnya data di "
        "x = 2 hanya menetapkan cabang kanan.",
        "Contoh: antiturunan |x| dengan f(2) = 5 memberi cabang kanan x²/2 + 3, dan cabang kiri tersambung menjadi "
        "−x²/2 + 3. Latihan: tentukan antiturunan |x − 1| dengan f(0) = 2.",
        "Pembahasan tidak membahas soal dengan dua data pada dua selang berbeda; bentuk semacam itu jarang dan "
        "diselesaikan dengan pola yang sama.",
        "Subbab ini memakai Bab 12 Subbab B dan menjadi gabungan dua bab.",
        "Memakai data dari satu selang untuk menetapkan konstanta selang lain, sehingga hasilnya tidak bersambung.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.2 nilai awal pada antiturunan sepotong.",
    ),
    s(
        "Kasus batas: data awal yang berada di luar domain",
        "Pembaca mampu menemukan data awal yang tidak termasuk domain antiturunan, lalu menyatakan bahwa soal itu "
        "tidak dapat diselesaikan sebagaimana ditulis.",
        [
            "Data di titik di luar domain sebagai tanda soal cacat",
            "Penanganan: menyatakan batas atau meminta data lain",
            "Contoh data di x = 0 pada antiturunan 1/x",
        ],
        "Data awal harus berada di dalam domain antiturunan. Bila tidak, konstanta tidak dapat ditetapkan dan soal "
        "tidak memiliki penyelesaian yang sah.",
        "Pertama tentukan domain antiturunan, lalu periksa letak data, kemudian nyatakan masalahnya bila data di luar "
        "domain, misalnya data di x = 0 untuk antiturunan 1/x.",
        "Contoh: antiturunan 1/x dengan data di x = 0 tidak dapat ditetapkan konstantanya karena titik itu di luar "
        "domain. Latihan: periksa kelayakan data f(0) = 1 pada f′(x) = 1/x.",
        "Pembahasan tidak membahas penggantian data melalui pendekatan limit; bentuk itu menjadi bahan Buku 12.",
        "Subbab ini menutup Bab 17 dan menjadi peringatan bagi soal terapan Bab 20.",
        "Memakai data di luar domain karena angkanya mudah, sehingga hasilnya tidak sah walau tampak rapi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 kelayakan data awal.",
    ),
)
