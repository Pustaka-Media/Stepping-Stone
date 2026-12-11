# -*- coding: utf-8 -*-
"""bab02_c24.py — Bab 24 Buku 02: Membaca Grafik Hasil Pengukuran dan Memilih Model Grafiknya."""

from _umum import bab, s

BAB = bab(
    "Membaca Grafik Hasil Pengukuran dan Memilih Model Grafiknya",
    "Bab ini memindahkan alat pembacaan grafik dari kurva hasil rumus ke sebaran titik hasil "
    "pengukuran. Pembaca dilatih menandai pencilan, memilih bentuk kurva yang wajar, dan "
    "menyatakan alasan pemilihannya tanpa memakai perangkat lunak.",
    s(
        "Sebaran titik sebagai grafik tanpa rumus",
        "Pembaca mampu membaca sebaran titik sebagai grafik, lalu menyatakan kecenderungan yang "
        "tampak tanpa menuliskan rumusnya.",
        [
            "Pembacaan kecenderungan naik, turun, dan mendatar",
            "Pemisahan pencilan dari titik yang mengikuti kecenderungan",
            "Contoh sebaran tujuh titik hasil pengukuran",
        ],
        "Sebaran titik adalah kumpulan pasangan hasil pengukuran tanpa rumus pengikat. "
        "Kecenderungannya dibaca dari arah umum, sedangkan titik yang menyimpang jauh disebut "
        "pencilan.",
        "Pertama tandai arah umum sebarannya, lalu tandai titik yang menyimpang, kemudian periksa "
        "apakah penyimpangan itu masuk akal, misalnya sebaran (1; 2), (2; 4), (3; 5), dan (4; 12) "
        "memiliki satu pencilan di (4, 12).",
        "Contoh: sebaran (0; 1), (1; 2,1), (2; 4,1), (3; 8,9) menaik makin cepat, sedangkan (0; 8), "
        "(1; 4,2), (2; 1,9), (3; 1,1) menurun melambat. Latihan: sebutkan kecenderungan dan pencilan "
        "pada sebaran (1; 3), (2; 5), (3; 7), (4; 19).",
        "Pembahasan tidak membahas ukuran statistik pencilan; penilaian di sini memakai bacaan visual "
        "dan alasan fisis, sedangkan ukuran formalnya menjadi cakupan cabang Statistika.",
        "Subbab ini memakai pembacaan kurva Bab 1 dan menjadi dasar Subbab B sampai D.",
        "Membuang pencilan tanpa memeriksa sebabnya, sehingga kesalahan pengukuran yang seharusnya "
        "diperbaiki justru disembunyikan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 membaca sebaran "
        "titik.",
    ),
    s(
        "Perbandingan bentuk: garis, parabola, eksponen, dan logaritma",
        "Pembaca mampu membandingkan empat bentuk kurva pada sebaran yang sama, lalu memilih bentuk "
        "yang paling wajar beserta alasannya.",
        [
            "Ciri garis: selisih tegak tetap",
            "Ciri parabola: selisih tegak berubah teratur",
            "Ciri eksponen dan logaritma: perbandingan atau selisih yang tetap",
        ],
        "Pemilihan bentuk kurva ditentukan oleh pola selisih atau perbandingan pada data, bukan oleh "
        "selera. Selisih tetap menunjuk garis, selisih yang berubah teratur menunjuk parabola, dan "
        "perbandingan tetap menunjuk eksponen.",
        "Pertama hitung selisih antarordinat, lalu hitung perbandingannya bila perlu, kemudian "
        "cocokkan pola itu dengan bentuk kurvanya, misalnya 2, 4, 8, 16 berperbandingan tetap 2 "
        "sehingga berbentuk eksponen.",
        "Contoh: (0; 1), (1; 3), (2; 5), (3; 7) berselisih tetap 2 sehingga bergaris y = 2x + 1, "
        "sedangkan (0; 1), (1; 2), (2; 4), (3; 8) berperbandingan tetap 2 sehingga bereksponen y = "
        "2ˣ. Latihan: pilih bentuk kurva untuk (1; 2), (2; 4), (3; 8), (4; 16).",
        "Pembahasan tidak membahas pencocokan kuadrat terkecil; pemilihan di sini memakai pola "
        "selisih dan perbandingan yang dapat dihitung tangan.",
        "Subbab ini memakai Subbab A dan grafik eksponen Bab 23.",
        "Memilih parabola untuk setiap sebaran melengkung, sehingga data eksponen dipaksa pada bentuk "
        "yang salah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 memilih model grafik.",
    ),
    s(
        "Skala sumbu yang menyesatkan pada grafik hasil ukur",
        "Pembaca mampu mengenali grafik hasil ukur yang tampak dramatis karena skala sumbunya "
        "dipotong atau diperlebar, lalu menyatakan cara menilainya.",
        [
            "Sumbu tegak yang tidak dimulai dari nol",
            "Perbandingan panjang sumbu yang tidak seimbang",
            "Contoh grafik kenaikan 2 satuan yang tampak berlipat",
        ],
        "Grafik hasil ukur dapat menyesatkan bila skala sumbunya dipilih untuk membesar-besarkan "
        "perubahan. Penilaian dilakukan dengan membaca angka pada sumbu, bukan dengan membandingkan "
        "kemiringan gambar.",
        "Pertama baca angka pada kedua ujung sumbu, lalu hitung perubahan sebenarnya, kemudian "
        "bandingkan dengan kesan visualnya, misalnya sumbu 10 sampai 12 membuat kenaikan 2 satuan "
        "tampak berlipat.",
        "Contoh: kenaikan suhu dari 10 °C ke 12 °C pada sumbu 10–12 tampak dua kali lipat, padahal "
        "pada sumbu 0–20 hanya sepersepuluh bagian. Latihan: jelaskan mengapa grafik nilai 98, 99, "
        "dan 100 pada sumbu 97–100 tampak menanjak tajam.",
        "Pembahasan tidak membahas aturan penyajian grafik secara baku; tujuannya hanya melatih "
        "pembacaan kritis, sedangkan aturan penyajian resmi masuk Buku 40.",
        "Subbab ini memakai Bab 2 Subbab A dan menutup rangkaian pembacaan grafik.",
        "Menyimpulkan besar perubahan dari kemiringan gambar, sehingga grafik berskala sempit "
        "dianggap menunjukkan perubahan besar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala dan tafsiran grafik.",
    ),
    s(
        "Grafik sebagai alat pemeriksa hasil hitung",
        "Pembaca mampu memakai grafik fungsi untuk memeriksa kewajaran hasil hitung, lalu menyatakan "
        "jenis kekeliruan yang tertangkap oleh pemeriksaan itu.",
        [
            "Pemeriksaan titik potong sumbu hasil hitung",
            "Pemeriksaan tanda dan daerah hasil",
            "Contoh pemeriksaan akar 2x + 3 = 0 dan hasil x = −1,5",
        ],
        "Grafik dipakai sebagai pemeriksa hasil karena titik potong, tanda, dan daerah hasilnya mudah "
        "dibaca. Hasil hitung yang bertentangan dengan gambar menandakan kekeliruan langkah, bukan "
        "kekeliruan gambar.",
        "Pertama gambar fungsinya secara kasar, lalu tandai hasil hitungnya, kemudian periksa apakah "
        "hasil itu masuk akal pada gambar, misalnya 2x + 3 = 0 memberi x = −1,5 yang tampak tepat di "
        "titik potong.",
        "Contoh: hasil x = −1,5 untuk 2x + 3 = 0 wajar karena grafiknya memotong sumbu x di titik "
        "itu, sedangkan hasil x = 3 untuk persamaan yang sama jelas keliru. Latihan: periksa "
        "kewajaran hasil x² = −4 dengan gambar y = x².",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak grafik; seluruh pemeriksaan "
        "dikerjakan dengan sketsa tangan dan tiga titik acuan.",
        "Subbab ini memakai Subbab A sampai C serta sketsa Bab 19.",
        "Memakai grafik yang salah gambar sebagai pembenaran hasil hitung, sehingga dua kekeliruan "
        "saling menutupi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik sebagai pemeriksa.",
    ),
    s(
        "Kasus batas: sebaran yang tidak dapat diwakili satu bentuk",
        "Pembaca mampu menangani sebaran yang berubah bentuk di tengah, lalu menyatakan cara "
        "membaginya menjadi dua bagian yang masing-masing wajar.",
        [
            "Sebaran yang berubah arah di satu titik",
            "Pembagian sebaran menjadi dua bagian",
            "Contoh sebaran yang naik lalu mendatar",
        ],
        "Sebagian sebaran tidak dapat diwakili satu bentuk karena perilakunya berubah di tengah. "
        "Sebaran seperti itu dibagi pada titik perubahannya, dan setiap bagian dianalisis dengan "
        "bentuknya sendiri.",
        "Pertama cari titik tempat arah sebaran berubah, lalu bagi data pada titik itu, kemudian "
        "pilih bentuk untuk setiap bagian, misalnya data naik sampai x = 3 lalu mendatar setelahnya.",
        "Contoh: sebaran (1; 1), (2; 3), (3; 5), (4; 5,2), (5; 5,1) berubah dari garis menjadi "
        "mendatar di sekitar x = 3. Latihan: bagi sebaran (1; 2), (2; 4), (3; 6), (4; 12), (5; 24) "
        "menjadi dua bagian yang wajar.",
        "Pembahasan tidak membahas pemodelan sepenggal secara formal; bentuk itu menjadi bahan Buku "
        "40 dan tidak diulang di sini.",
        "Subbab ini menutup Bab 24 dan menjadi bahan pemeriksaan pada Buku 03.",
        "Memaksakan satu bentuk pada seluruh sebaran, sehingga bagian yang berubah arah dianggap "
        "pencilan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 sebaran berubah "
        "bentuk.",
    ),
)
