# -*- coding: utf-8 -*-
"""bab09_c19.py — Bab 19 Buku 09: Membaca Tabel Antiturunan dan Batas Keberlakuannya."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Membaca Tabel Antiturunan dan Batas Keberlakuannya",
    "Bab ini melatih pembacaan tabel antiturunan dengan disiplin: setiap baris dibaca bersama syaratnya, dan setiap "
    "hasil dikembalikan ke bentuk asal sebelum dipakai.",
    s(
        "Struktur tabel dan kolom syarat yang sering terlewat",
        "Pembaca mampu membaca tabel antiturunan bersama kolom syaratnya, lalu memilih baris yang berlaku untuk "
        "sebuah integran.",
        [
            "Kolom bentuk, kolom hasil, dan kolom syarat",
            "Bahaya membaca hanya dua kolom pertama",
            "Contoh baris 1/x dengan syarat x ≠ 0",
        ],
        "Tabel antiturunan memuat tiga informasi: bentuk integran, hasil, dan syarat keberlakuan. Membaca hanya dua "
        "kolom pertama menghasilkan pemakaian yang salah pada titik atau selang tertentu.",
        "Pertama cocokkan bentuk integran, lalu baca hasilnya, kemudian periksa syaratnya, misalnya 1/x hanya berlaku "
        "pada x ≠ 0.",
        "Contoh: baris 1/x menghasilkan ln|x| dengan syarat x ≠ 0, dan baris 1/(x² + a²) menghasilkan arctangen dengan "
        "syarat a ≠ 0. Latihan: baca baris tan x beserta syaratnya.",
        "Pembahasan tidak memuat tabel lengkap; tabel yang dipakai dibatasi pada bentuk yang sudah dibahas.",
        "Subbab ini memakai Bab 11 Subbab A dan C dan menjadi dasar Subbab B.",
        "Membaca hasil tanpa syarat, sehingga antiturunan dipakai pada titik yang tidak termasuk domain.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.6 penggunaan tabel "
        "integral.",
    ),
    s(
        "Mencocokkan bentuk dengan baris tabel yang paling dekat",
        "Pembaca mampu mencocokkan integran yang tidak persis sama dengan baris tabel melalui penulisan ulang, lalu "
        "menjelaskan langkah penyesuaiannya.",
        [
            "Penulisan ulang agar bentuk cocok",
            "Penyesuaian konstanta setelah pencocokan",
            "Contoh ∫dx/(4x² + 9) yang dicocokkan ke bentuk baku",
        ],
        "Integran yang tidak persis sama sering dapat dicocokkan setelah penulisan ulang. Penyesuaian konstanta "
        "menyelesaikan sisa perbedaan bentuknya.",
        "Pertama tuliskan integran ke bentuk baku, lalu cocokkan dengan baris tabel, kemudian sesuaikan konstantanya, "
        "misalnya 4x² + 9 ditulis 4(x² + 9/4).",
        "Contoh: ∫dx/(4x² + 9) = (1/6) arctan(2x/3) + C setelah penulisan ulang. Latihan: cocokkan ∫dx/(9x² + 1) "
        "dengan tabel.",
        "Pembahasan tidak membahas pencocokan bentuk trigonometri majemuk; bentuk itu memerlukan penulisan ulang pada "
        "Buku 11.",
        "Subbab ini memakai Subbab A dan menjadi bekal Subbab C.",
        "Mencocokkan bentuk tanpa menyesuaikan konstanta, sehingga hasilnya berbeda faktor tetap dari yang benar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 pencocokan bentuk tabel.",
    ),
    s(
        "Mengembalikan hasil tabel ke peubah asal",
        "Pembaca mampu mengembalikan hasil tabel yang dinyatakan dalam peubah bantu ke peubah asal, lalu memeriksa "
        "hasilnya.",
        [
            "Pengembalian peubah setelah pencocokan",
            "Pemeriksaan dengan penurunan berantai",
            "Contoh pengembalian bentuk baku pada 2x",
        ],
        "Hasil tabel sering dinyatakan dalam peubah bantu atau bentuk baku. Mengembalikannya ke peubah asal adalah "
        "langkah wajib agar jawaban menjawab soal yang diajukan.",
        "Pertama tentukan hubungan peubah bantu dengan peubah asal, lalu kembalikan hasilnya, kemudian periksa dengan "
        "penurunan, misalnya u = 2x dikembalikan menjadi 2x.",
        "Contoh: hasil (1/2) arctan(u) dengan u = 2x dikembalikan menjadi (1/2) arctan(2x) + C. Latihan: kembalikan "
        "hasil (1/3) ln|u| dengan u = 3x + 1.",
        "Pembahasan tidak membahas pengembalian bentuk trigonometri terbalik yang memerlukan gambar segitiga; hal itu "
        "menjadi bahan Buku 11 Bab 8.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan wajib.",
        "Melaporkan hasil dalam peubah bantu, sehingga jawaban tidak dalam peubah yang diminta soal.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.4 pengembalian peubah.",
    ),
    s(
        "Batas tabel: bentuk yang memerlukan teknik di luar tabel",
        "Pembaca mampu mengenali bentuk yang tidak dapat diselesaikan hanya dengan tabel, lalu memilih buku lanjutan "
        "yang tepat.",
        [
            "Tanda bentuk di luar jangkauan tabel dasar",
            "Pemetaan ke Buku 11 Bab 1 sampai Bab 15",
            "Contoh x sin x dan ln(x² + 1)",
        ],
        "Tabel dasar hanya memuat bentuk yang sudah dibahas pada buku ini. Bentuk lain memerlukan teknik yang dibahas "
        "pada buku berikutnya.",
        "Pertama periksa apakah bentuknya ada pada tabel, lalu periksa apakah penulisan ulang cukup, kemudian pilih "
        "teknik lanjut bila tidak, misalnya x sin x memerlukan integrasi parsial.",
        "Contoh: x sin x memerlukan integrasi parsial Buku 11 Bab 3, dan ln(x² + 1) memerlukan teknik yang sama. "
        "Latihan: tentukan teknik untuk x e^{x}.",
        "Pembahasan tidak memberi petunjuk teknik lanjut; seluruhnya diserahkan ke Buku 11.",
        "Subbab ini memakai Subbab A dan menjadi peta jalan ke Buku 11.",
        "Memaksakan baris tabel yang mirip, sehingga hasilnya tidak dapat diperiksa melalui penurunan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 batas penggunaan "
        "tabel.",
    ),
    s(
        "Memakai tabel bersama penulisan ulang aljabar",
        "Pembaca mampu menggabungkan penulisan ulang aljabar dengan pencocokan tabel, lalu menyusun urutan kerja yang "
        "efisien.",
        [
            "Urutan: sederhanakan, cocokkan, sesuaikan, kembalikan",
            "Contoh gabungan pada bentuk rasional sederhana",
            "Pemeriksaan akhir melalui penurunan",
        ],
        "Tabel menjadi jauh lebih berguna bila didahului penyederhanaan aljabar. Urutan kerja yang tetap mencegah "
        "pencocokan yang dipaksakan pada bentuk yang belum siap.",
        "Pertama sederhanakan integran, lalu cocokkan dengan tabel, kemudian sesuaikan dan kembalikan, misalnya bentuk "
        "rasional disederhanakan lebih dahulu.",
        "Contoh: ∫(x + 3)/(x + 3) dx disederhanakan menjadi ∫dx sehingga hasilnya x + C tanpa tabel. Latihan: "
        "sederhanakan lebih dahulu ∫(x² + 2x)/x dx.",
        "Pembahasan tidak membahas penyederhanaan yang mengubah domain; hal itu sudah dibahas pada Bab 14 Subbab E.",
        "Subbab ini memakai Bab 14 dan Subbab B dan menjadi latihan terpadu.",
        "Mencocokkan tabel pada bentuk yang belum disederhanakan, sehingga baris yang tepat tidak ditemukan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 penggunaan tabel bersama aljabar.",
    ),
    s(
        "Kasus batas: tabel yang memberi hasil setara dengan bentuk berbeda",
        "Pembaca mampu menunjukkan dua hasil tabel yang setara sampai konstanta, lalu memilih bentuk yang paling "
        "sesuai kebutuhan.",
        [
            "Dua baris tabel yang hasilnya setara",
            "Pemeriksaan kesetaraan melalui selisih",
            "Contoh bentuk logaritma dan bentuk arctangen terbalik",
        ],
        "Sebagian tabel memuat dua baris yang hasilnya setara sampai konstanta. Kesetaraan itu bukan pertentangan, "
        "melainkan pilihan penulisan yang dapat disesuaikan dengan pemakaian berikutnya.",
        "Pertama kurangkan kedua hasil, lalu periksa apakah selisihnya konstanta, kemudian pilih bentuk yang paling "
        "sesuai, misalnya −ln|cos x| dan ln|sec x|.",
        "Contoh: −ln|cos x| dan ln|sec x| setara karena selisihnya nol, sedangkan bentuk lain hanya berbeda konstanta. "
        "Latihan: periksa kesetaraan dua bentuk antiturunan 1/(1 + x²) pada tabel yang berbeda.",
        "Pembahasan tidak membahas pembuktian identitas yang dipakai; identitas itu diambil dari buku trigonometri.",
        "Subbab ini menutup Bab 19 dan menjadi bekal studi kasus Bab 20.",
        "Menyimpulkan tabel yang berbeda salah karena hasilnya tidak sama bentuk, padahal keduanya setara.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 kesetaraan hasil tabel.",
    ),
)
