# -*- coding: utf-8 -*-
"""bab13_c18.py — Bab 18 Buku 13: Aplikasi Terpadu dalam Satu Masalah Perancangan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aplikasi Terpadu dalam Satu Masalah Perancangan",
    "Bab ini menyatukan luas, volume, panjang busur, dan luas permukaan dalam satu masalah perancangan. Setiap besaran "
    "dihitung dengan alatnya sendiri, lalu hasilnya ditafsirkan bersama.",
    s(
        "Menetapkan besaran yang diperlukan",
        "Pembaca mampu menetapkan besaran yang diperlukan pada masalah perancangan, lalu memilih alat untuk masing-masing.",
        [
            "Daftar besaran: luas, volume, panjang, permukaan",
            "Pemetaan besaran ke alat integral",
            "Contoh wadah berbentuk kerucut",
        ],
        "Masalah perancangan menuntut daftar besaran lebih dahulu, baru pemilihan alat. Tanpa daftar itu, pekerjaan "
        "cenderung menghitung besaran yang tidak diperlukan.",
        "Pertama daftar besarannya, lalu petakan ke alatnya, kemudian hitung satu per satu, misalnya wadah kerucut.",
        "Contoh: wadah kerucut memerlukan volume untuk isi, luas permukaan untuk bahan, dan panjang busur untuk garis "
        "jahitan. Latihan: daftar besaran untuk tangki silinder dengan tutup.",
        "Pembahasan tidak membahas optimasi biaya; bentuk itu menjadi bahan buku lanjutan.",
        "Subbab ini memakai Bab 6 Subbab A dan menjadi langkah pertama.",
        "Menghitung volume padahal yang diperlukan luas permukaan untuk bahan, sehingga pekerjaan tidak berguna.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 besaran perancangan.",
    ),
    s(
        "Menghitung volume isi wadah",
        "Pembaca mampu menghitung volume isi wadah pada masalah perancangan, lalu memeriksa hasilnya dengan uji skala.",
        [
            "Metode cakram atau cincin sesuai bentuk",
            "Uji skala sebagai pemeriksaan",
            "Contoh wadah berbentuk dua kerucut terpancung",
        ],
        "Volume isi wadah dihitung dengan metode yang sesuai bentuknya. Uji skala dipakai untuk memeriksa apakah hasilnya "
        "berubah secara kubik ketika ukurannya diperbesar.",
        "Pertama pilih metodenya, lalu hitung volumenya, kemudian periksa skalanya, misalnya wadah dua kerucut terpancung.",
        "Contoh: wadah yang diperbesar dua kali memiliki isi delapan kali, sesuai uji skala kubik. Latihan: periksa skala "
        "pada wadah berjari-jari 2 m dan tinggi 4 m.",
        "Pembahasan tidak membahas ketebalan dinding; bentuk itu diabaikan pada model sederhana.",
        "Subbab ini memakai Subbab A dan Bab 12 Subbab A.",
        "Melaporkan isi tanpa memeriksa skalanya, sehingga kekeliruan pangkat tidak terdeteksi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 isi wadah.",
    ),
    s(
        "Menghitung bahan melalui luas permukaan",
        "Pembaca mampu menghitung bahan yang diperlukan melalui luas permukaan, lalu menambahkan bagian yang diperlukan.",
        [
            "Luas permukaan putar sebagai bahan",
            "Bagian tambahan: tutup dan sambungan",
            "Contoh wadah tanpa tutup",
        ],
        "Bahan wadah dihitung dari luas permukaan putarnya, ditambah bagian yang tidak termasuk putaran. Bagian tambahan "
        "itu harus disebut agar hasilnya tidak menyesatkan.",
        "Pertama hitung luas permukaan putarnya, lalu tambahkan bagian lain, kemudian jumlahkan, misalnya wadah tanpa "
        "tutup.",
        "Contoh: wadah tanpa tutup memerlukan luas permukaan putar tanpa lingkaran tutupnya. Latihan: hitung bahan untuk "
        "wadah dengan tutup datar.",
        "Pembahasan tidak membahas toleransi pemotongan bahan; bentuk itu menjadi bahan pekerjaan teknik.",
        "Subbab ini memakai Bab 9 Subbab B dan menjadi penerapan permukaan.",
        "Melupakan tutup atau sambungan, sehingga bahan yang dilaporkan terlalu sedikit.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 bahan wadah.",
    ),
    s(
        "Menghitung panjang garis pada permukaan",
        "Pembaca mampu menghitung panjang garis pada permukaan, lalu memakainya untuk keperluan jahitan atau potongan.",
        [
            "Panjang busur sebagai panjang garis",
            "Garis miring pada permukaan putar",
            "Contoh garis pelukis kerucut",
        ],
        "Panjang garis pada permukaan dihitung dengan rumus panjang busur bila garis itu berupa kurva pada permukaan. "
        "Untuk garis lurus pelukis, panjangnya dihitung langsung dari geometri.",
        "Pertama tentukan bentuk garisnya, lalu pilih alatnya, kemudian hitung panjangnya, misalnya garis pelukis kerucut.",
        "Contoh: garis pelukis kerucut berjari-jari 3 m dan tinggi 4 m panjangnya 5 m. Latihan: hitung panjang garis "
        "pelukis kerucut berjari-jari 5 m dan tinggi 12 m.",
        "Pembahasan tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.",
        "Subbab ini memakai Bab 7 Subbab B dan menjadi penerapan busur.",
        "Memakai tinggi kerucut sebagai panjang garis pelukis, sehingga panjangnya terlalu pendek.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 garis pada permukaan.",
    ),
    s(
        "Menyusun laporan hasil perancangan",
        "Pembaca mampu menyusun laporan hasil perancangan, lalu menyatakan asumsi dan ketelitian setiap besaran.",
        [
            "Penyajian besaran beserta satuannya",
            "Pernyataan asumsi model",
            "Contoh laporan singkat",
        ],
        "Laporan perancangan menyajikan setiap besaran beserta satuannya, disertai asumsi model dan ketelitian hasilnya. "
        "Tanpa asumsi, angka pada laporan tidak dapat dinilai pembaca lain.",
        "Pertama susun daftar besarannya, lalu tuliskan satuannya, kemudian nyatakan asumsinya, misalnya laporan wadah.",
        "Contoh: laporan mencantumkan isi 18π m³, bahan sekitar 20,12π m², dan asumsi dinding tanpa ketebalan. Latihan: susun laporan "
        "untuk tangki silinder dengan tutup.",
        "Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.",
        "Subbab ini memakai Subbab A sampai D dan menjadi langkah penutup.",
        "Melaporkan angka tanpa satuan dan asumsi, sehingga hasilnya tidak dapat diperiksa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 laporan perancangan.",
    ),
    s(
        "Kasus batas: besaran yang saling bergantung",
        "Pembaca mampu mengenali besaran yang saling bergantung pada perancangan, lalu menjelaskan akibatnya pada "
        "keputusan.",
        [
            "Perubahan ukuran memengaruhi beberapa besaran",
            "Contoh tinggi yang menambah bahan dan isi sekaligus",
            "Penjelasan tanpa optimasi",
        ],
        "Pada perancangan, satu perubahan ukuran memengaruhi beberapa besaran sekaligus. Buku ini hanya menghitung "
        "besarannya, sedangkan pemilihan ukuran terbaik menjadi persoalan optimasi di buku lanjutan.",
        "Pertama daftar besarannya, lalu periksa keterkaitannya, kemudian hitung setiap kemungkinan, misalnya tinggi yang "
        "menambah bahan dan isi.",
        "Contoh: menambah tinggi wadah menambah isi secara kubik tetapi menambah bahan secara kuadratik pada sisi tegak. "
        "Latihan: bandingkan kedua perubahan pada wadah berjari-jari tetap.",
        "Pembahasan tidak membahas optimasi; bentuk itu menjadi bahan buku kalkulus lanjutan.",
        "Subbab ini menutup Bab 18 dan menjadi jembatan ke Bab 19.",
        "Mengubah satu ukuran tanpa memeriksa akibatnya pada besaran lain, sehingga laporannya tidak konsisten.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 besaran bergantung.",
    ),
)
