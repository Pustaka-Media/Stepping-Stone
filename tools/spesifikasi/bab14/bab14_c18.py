# -*- coding: utf-8 -*-
"""bab14_c18.py — Bab 18 Buku 14: Aplikasi Terpadu Kerja, Massa, dan Rata-Rata."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aplikasi Terpadu Kerja, Massa, dan Rata-Rata dalam Satu Sistem",
    "Bab ini menyatukan tiga besaran pada satu sistem. Satu benda sering menuntut lebih dari satu besaran, dan setiap "
    "besaran dihitung dengan modelnya sendiri dari penyajian yang sama.",
    s(
        "Membaca satu sistem menjadi tiga besaran",
        "Pembaca mampu membaca satu sistem menjadi tiga besaran, lalu menetapkan model untuk masing-masing.",
        [
            "Sistem tangki sebagai contoh",
            "Kerja, massa, dan rata-rata pada satu benda",
            "Urutan pengerjaan yang hemat",
        ],
        "Satu sistem dapat menuntut kerja, massa, dan nilai rata-rata sekaligus. Ketiganya dihitung dari penyajian yang sama, "
        "tetapi dengan model dan batas yang berbeda.",
        "Pertama daftar besarannya, lalu tetapkan modelnya, kemudian hitung berurutan, misalnya sistem tangki.",
        "Contoh: tangki berisi air dapat ditanyakan kerja pompanya, massa airnya, dan rata-rata tekanannya. Latihan: daftar "
        "tiga besaran untuk sistem pegas dengan beban.",
        "Pembahasan tidak membahas kopel antar besaran; bentuk itu menjadi bahan buku lanjutan.",
        "Subbab ini memakai Bab 16 Subbab E dan menjadi langkah pertama.",
        "Menghitung satu besaran lalu memakainya untuk besaran lain yang sebenarnya menuntut model berbeda.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 sistem terpadu.",
    ),
    s(
        "Kerja dan massa pada sistem yang sama",
        "Pembaca mampu menghitung kerja dan massa pada sistem yang sama, lalu memeriksa keduanya dengan besaran pembanding.",
        [
            "Massa sebagai dasar berat",
            "Kerja sebagai berat lapisan dikali jarak angkat",
            "Contoh tangki silinder",
        ],
        "Massa dan kerja pada sistem yang sama saling terkait karena berat adalah massa dikali percepatan gravitasi. "
        "Pemeriksaan massa membantu memeriksa kerja yang dihitung darinya.",
        "Pertama hitung massanya, lalu hitung kerjanya, kemudian periksa keduanya, misalnya tangki silinder.",
        "Contoh: tangki silinder berjari-jari 1 m dan tinggi 4 m berisi air bermassa sekitar 12.566 kg dan memerlukan kerja "
        "pompa sekitar 246.301 joule. Latihan: hitung massa dan kerja untuk tangki berjari-jari 2 m dan tinggi 3 m.",
        "Pembahasan tidak membahas kerja oleh pompa berdaya tetap; bentuk itu menjadi bahan pelajaran fisika.",
        "Subbab ini memakai Subbab A dan Bab 13 Subbab B.",
        "Menghitung kerja tanpa massa, sehingga berat lapisan fluida tidak pernah ditentukan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 sistem terpadu.",
    ),
    s(
        "Kerja dan nilai rata-rata pada sistem yang sama",
        "Pembaca mampu menghitung kerja dan nilai rata-rata pada sistem yang sama, lalu menjelaskan perbedaan batasnya.",
        [
            "Batas kerja mengikuti jarak angkat",
            "Batas rata-rata mengikuti selang fungsi",
            "Contoh laju aliran dan kerja pompa",
        ],
        "Kerja dan nilai rata-rata memakai batas yang berbeda walaupun penyajiannya sama. Kerja mengikuti jarak atau waktu "
        "pengangkatan, sedangkan rata-rata mengikuti selang fungsi yang dirata-ratakan.",
        "Pertama tetapkan batas kerjanya, lalu tetapkan batas rata-ratanya, kemudian hitung keduanya, misalnya laju aliran.",
        "Contoh: kerja pompa memakai batas ketinggian tangki, sedangkan rata-rata laju aliran memakai batas waktu. Latihan: "
        "tentukan kedua batas untuk sistem pengisian tangki.",
        "Pembahasan tidak membahas sistem yang batasnya saling bergantung; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A dan Bab 8 Subbab D.",
        "Memakai batas kerja untuk nilai rata-rata, sehingga rata-ratanya tidak sesuai fungsi yang dirata-ratakan.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 batas pada sistem terpadu.",
    ),
    s(
        "Menyusun laporan tiga besaran",
        "Pembaca mampu menyusun laporan tiga besaran, lalu menyatakan asumsi dan satuan setiap hasil.",
        [
            "Satuan setiap besaran",
            "Asumsi model yang dipakai",
            "Contoh laporan sistem tangki",
        ],
        "Laporan tiga besaran mencantumkan satuan, asumsi, dan hasil pemeriksaan setiap besaran. Kelengkapan itu membuat "
        "laporan dapat diperiksa ulang tanpa menebak model yang dipakai.",
        "Pertama susun daftar besarannya, lalu tuliskan satuan dan asumsinya, kemudian cantumkan pemeriksaannya, misalnya "
        "sistem tangki.",
        "Contoh: laporan tangki mencantumkan massa air, kerja pompa, dan rata-rata tekanan beserta satuannya. Latihan: susun "
        "laporan untuk sistem pegas dengan beban.",
        "Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.",
        "Subbab ini memakai Subbab A sampai C dan menjadi langkah penutup.",
        "Melaporkan angka tanpa satuan dan asumsi, sehingga hasilnya tidak dapat diperiksa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 laporan besaran.",
    ),
    s(
        "Kasus batas: besaran yang saling bergantung",
        "Pembaca mampu mengenali besaran yang saling bergantung pada satu sistem, lalu menyusun urutan pengerjaan yang "
        "benar.",
        [
            "Hasil satu besaran menjadi masukan besaran lain",
            "Urutan pengerjaan yang benar",
            "Contoh massa air yang menentukan kerja pompa",
        ],
        "Sebagian besaran menjadi masukan bagi besaran lain, misalnya massa air yang menentukan berat lapisan pada kerja "
        "pompa. Urutan pengerjaannya harus mengikuti ketergantungan itu.",
        "Pertama susun urutan ketergantungannya, lalu hitung dari besaran dasar, kemudian lanjutkan, misalnya massa air pada "
        "kerja pompa.",
        "Contoh: massa air dihitung lebih dahulu, baru kerja pompa dihitung dari berat lapisannya. Latihan: susun urutan "
        "untuk sistem pelat yang ditanyakan massa dan pusat massanya.",
        "Pembahasan tidak membahas sistem dengan ketergantungan melingkar; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 18 dan menjadi jembatan ke Bab 19.",
        "Menghitung besaran turunan lebih dahulu, sehingga masukan yang benar belum tersedia.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 besaran bergantung.",
    ),
)
