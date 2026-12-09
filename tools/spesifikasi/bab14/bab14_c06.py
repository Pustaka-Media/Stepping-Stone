# -*- coding: utf-8 -*-
"""bab14_c06.py — Bab 6 Buku 14: Massa Pelat Tipis dan Kepadatan Permukaan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Massa Pelat Tipis dan Kepadatan Permukaan",
    "Bab ini menaikkan kepadatan dari garis ke bidang. Pelat tipis diperlakukan sebagai daerah datar, dan massanya "
    "dijumlahkan dari potongan yang kepadatannya dapat berubah menurut satu arah.",
    s(
        "Kepadatan permukaan dan potongan pelat",
        "Pembaca mampu menjelaskan kepadatan permukaan, lalu menyusun potongan massa pada pelat tipis.",
        [
            "Kepadatan permukaan sebagai massa per luas",
            "Potongan massa dm = σ(x)·(tinggi potongan) dx",
            "Contoh pelat dengan kepadatan tetap 3 g/cm²",
        ],
        "Kepadatan permukaan menyatakan massa per satuan luas. Potongan pelat berbentuk jalur sempit, dan massanya adalah "
        "kepadatan dikali luas jalur itu.",
        "Pertama tentukan kepadatan permukaannya, lalu susun luas setiap jalur, kemudian integralkan, misalnya kepadatan "
        "tetap 3 g/cm².",
        "Contoh: pelat berukuran 10 cm kali 5 cm dengan kepadatan tetap 3 g/cm² bermassa 150 g. Latihan: hitung massa pelat "
        "8 cm kali 4 cm dengan kepadatan 2,5 g/cm².",
        "Pembahasan tidak membahas pelat yang tebalnya berubah; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi pola dasar bab ini.",
        "Mengalikan kepadatan dengan keliling pelat, sehingga satuannya tidak sesuai massa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kepadatan permukaan.",
    ),
    s(
        "Pelat dengan kepadatan yang berubah menurut satu arah",
        "Pembaca mampu menghitung massa pelat yang kepadatannya berubah menurut satu arah, lalu memeriksa hasilnya.",
        [
            "Kepadatan sebagai fungsi satu peubah",
            "Panjang jalur sebagai pengali",
            "Contoh pelat segitiga dengan kepadatan σ(x) = 2 + x",
        ],
        "Bila kepadatan berubah hanya menurut satu arah, massa pelat dihitung dengan mengintegralkan kepadatan dikali "
        "panjang jalurnya. Perubahan satu arah itu yang membuat integral satu peubah cukup.",
        "Pertama nyatakan panjang jalurnya, lalu susun integrannya, kemudian hitung massanya, misalnya pelat segitiga.",
        "Contoh: pelat segitiga dengan jalur selebar x dan kepadatan 2 + x pada [0, 2] memberi massa 6,67 gram. Latihan: "
        "hitung massa bila kepadatannya 1 + 2x pada [0, 3].",
        "Pembahasan tidak membahas kepadatan yang berubah pada dua arah; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Mengabaikan panjang jalur, sehingga massanya hanya menjumlahkan kepadatan tanpa luas.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 massa pelat.",
    ),
    s(
        "Pelat dengan batas berbentuk kurva",
        "Pembaca mampu menghitung massa pelat yang batasnya berbentuk kurva, lalu menyusun panjang jalurnya dari selisih "
        "kurva.",
        [
            "Jalur sebagai selisih dua kurva",
            "Kepadatan dikali panjang jalur",
            "Contoh daerah antara y = x dan y = x²",
        ],
        "Pada pelat berbatas kurva, panjang jalurnya adalah selisih kedua kurva pada posisi x. Massanya menjadi integral "
        "kepadatan dikali selisih itu.",
        "Pertama tentukan selisih kurvanya, lalu kalikan dengan kepadatan, kemudian integralkan, misalnya y = x dan "
        "y = x².",
        "Contoh: pelat antara y = x dan y = x² dengan kepadatan tetap 1 bermassa 1/6 gram. Latihan: hitung massa pelat "
        "antara y = x² dan y = 4 dengan kepadatan tetap 2.",
        "Pembahasan tidak membahas pelat yang batasnya berpotongan di dalam selang; bentuk itu memerlukan pemecahan.",
        "Subbab ini memakai Subbab B dan Buku 13 Bab 1.",
        "Memakai satu kurva sebagai panjang jalur, sehingga massa pelat terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 massa pelat berbatas kurva.",
    ),
    s(
        "Pemeriksaan melalui massa jenis dan ketebalan",
        "Pembaca mampu menghubungkan kepadatan permukaan dengan massa jenis dan ketebalan, lalu memeriksa konsistensinya.",
        [
            "Kepadatan permukaan = massa jenis kali ketebalan",
            "Pemeriksaan satuan",
            "Contoh pelat baja tebal 0,2 cm",
        ],
        "Kepadatan permukaan berhubungan dengan massa jenis bahan dan ketebalan pelat. Hubungan itu memberi pemeriksaan "
        "satuan dan taksiran kasar sebelum menghitung integral.",
        "Pertama tentukan massa jenis dan tebalnya, lalu hitung kepadatan permukaannya, kemudian pakai pada integral, "
        "misalnya pelat baja.",
        "Contoh: baja dengan massa jenis 7,8 g/cm³ dan tebal 0,2 cm memiliki kepadatan permukaan 1,56 g/cm². Latihan: "
        "hitung kepadatan permukaan aluminium bermassa jenis 2,7 g/cm³ dan tebal 0,5 cm.",
        "Pembahasan tidak membahas pelat berlapis; bentuk itu dijumlahkan dari beberapa lapisan.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan satuan.",
        "Mengalikan massa jenis dengan luas tanpa ketebalan, sehingga satuannya tidak sesuai massa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 massa jenis dan ketebalan.",
    ),
    s(
        "Kasus batas: pelat yang berlubang",
        "Pembaca mampu menghitung massa pelat berlubang, lalu mengurangi bagian lubangnya dengan benar.",
        [
            "Lubang sebagai pengurangan massa",
            "Batas jalur yang terputus",
            "Contoh pelat persegi dengan lubang lingkaran",
        ],
        "Pelat berlubang dihitung dengan mengurangi massa bagian lubang. Bila lubangnya tidak memotong seluruh jalur, "
        "panjang jalurnya harus dikurangi pada posisi yang terkena.",
        "Pertama hitung massa pelat utuh, lalu hitung massa lubangnya, kemudian kurangkan, misalnya pelat dengan lubang "
        "lingkaran.",
        "Contoh: pelat persegi berukuran 10 cm kali 10 cm dengan lubang lingkaran berjari-jari 2 cm mengurangi massa "
        "sebesar 4π kali kepadatan. Latihan: hitung pengurangan massa untuk lubang berjari-jari 3 cm.",
        "Pembahasan tidak membahas lubang yang jumlahnya banyak; polanya sama dan diulang.",
        "Subbab ini menutup Bab 6 dan menjadi peringatan bagi Bab 15.",
        "Menambahkan massa lubang, sehingga massa pelat berlubang menjadi lebih besar daripada pelat utuh.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 pelat berlubang.",
    ),
)
