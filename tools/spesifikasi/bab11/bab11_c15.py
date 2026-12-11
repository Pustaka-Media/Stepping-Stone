# -*- coding: utf-8 -*-
"""bab11_c15.py — Bab 15 Buku 11: Integral Tabel dan Pencocokan Bentuk Baku."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integral Tabel dan Pencocokan Bentuk Baku",
    "Bab ini memperkenalkan penggunaan tabel integral secara bertanggung jawab. Pencocokan bentuk baku menuntut "
    "penyesuaian peubah, bukan sekadar menyalin rumus.",
    s(
        "Membaca tabel integral dengan benar",
        "Pembaca mampu membaca entri tabel beserta syarat berlakunya, lalu memeriksa kesesuaiannya dengan integran.",
        [
            "Syarat yang menyertai setiap entri",
            "Pemeriksaan kesesuaian bentuk",
            "Contoh entri untuk bentuk kuadrat di penyebut",
        ],
        "Setiap entri tabel integral berlaku dengan syarat tertentu. Membaca syarat itu sama pentingnya dengan membaca "
        "rumusnya.",
        "Pertama baca rumus dan syaratnya, lalu periksa kesesuaian dengan integran, kemudian terapkan, misalnya bentuk "
        "kuadrat di penyebut.",
        "Contoh: entri ∫dx/(x² + a²) = (1/a) arctan(x/a) + C mensyaratkan a tidak nol. Latihan: sebutkan syarat entri "
        "∫dx/√(a² − x²).",
        "Pembahasan tidak memuat tabel lengkap; tabel dipakai sebagai rujukan di luar buku.",
        "Subbab ini memakai Bab 9 Subbab C dan menjadi dasar bab ini.",
        "Memakai entri tanpa memeriksa syaratnya, sehingga hasilnya tidak berlaku pada nilai parameter tertentu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.6 tabel integral.",
    ),
    s(
        "Penyesuaian peubah sebelum mencocokkan",
        "Pembaca mampu menyesuaikan integran agar cocok dengan entri tabel, lalu menyelesaikan integrasinya.",
        [
            "Penskalaan dan penggeseran peubah",
            "Penyusunan bentuk baku",
            "Contoh ∫dx/(4x² + 9)",
        ],
        "Sebagian besar integran tidak langsung cocok dengan tabel. Penskalaan atau penggeseran peubah menyusunnya "
        "menjadi bentuk baku entri yang tersedia.",
        "Pertama tuliskan integrannya dalam bentuk baku, lalu cocokkan dengan entri, kemudian terapkan, misalnya "
        "4x² + 9.",
        "Contoh: ∫dx/(4x² + 9) = (1/6) arctan(2x/3) + C setelah penyusunan bentuk baku. Latihan: kerjakan "
        "∫dx/(9x² + 4).",
        "Pembahasan tidak membahas pencocokan dengan bantuan perangkat lunak; pencocokan tangan menjadi tujuan bab ini.",
        "Subbab ini memakai Subbab A dan menjadi keterampilan utama.",
        "Mencocokkan tanpa penyesuaian peubah, sehingga faktor skala pada hasilnya hilang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.6 penyesuaian peubah.",
    ),
    s(
        "Menggabungkan tabel dengan substitusi",
        "Pembaca mampu memakai substitusi lebih dahulu, lalu mencocokkan hasilnya dengan entri tabel.",
        [
            "Substitusi untuk menghasilkan bentuk baku",
            "Pencocokan setelah substitusi",
            "Contoh ∫x dx/√(1 − x⁴)",
        ],
        "Sebagian integran mencapai bentuk baku hanya setelah substitusi. Tabel dipakai pada tahap akhir, bukan pada "
        "bentuk aslinya.",
        "Pertama substitusikan bagian yang sesuai, lalu cocokkan hasilnya dengan tabel, kemudian kembalikan, misalnya "
        "x dx/√(1 − x⁴).",
        "Contoh: ∫x dx/√(1 − x⁴) = ½ arcsin(x²) + C setelah substitusi u = x². Latihan: kerjakan "
        "∫x dx/(1 + x⁴).",
        "Pembahasan tidak membahas substitusi ganda; bentuk itu diselesaikan bertahap dengan pola yang sama.",
        "Subbab ini memakai Subbab B dan Bab 1 Subbab A.",
        "Mencocokkan bentuk asli dengan tabel, padahal bentuk bakunya baru muncul setelah substitusi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 tabel dengan substitusi.",
    ),
    s(
        "Memeriksa hasil pencocokan",
        "Pembaca mampu memeriksa hasil pencocokan tabel melalui penurunan, lalu menunjukkan kesesuaiannya dengan "
        "integran.",
        [
            "Penurunan hasil dengan aturan rantai",
            "Pemeriksaan faktor skala",
            "Contoh pemeriksaan pada Subbab B",
        ],
        "Hasil pencocokan tabel mudah kehilangan faktor skala. Penurunan hasilnya memperlihatkan apakah faktor itu sudah "
        "benar.",
        "Pertama turunkan hasilnya, lalu sederhanakan, kemudian bandingkan dengan integran, misalnya hasil Subbab B.",
        "Contoh: hasil (1/6) arctan(2x/3) diturunkan menghasilkan 1/(4x² + 9). Latihan: periksa hasil "
        "∫dx/(9x² + 4).",
        "Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.",
        "Subbab ini memakai Subbab B dan C dan menjadi pemeriksaan wajib.",
        "Memeriksa hasil tanpa memperhatikan faktor skala, sehingga hasil yang keliru tetap lolos.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 pemeriksaan hasil tabel.",
    ),
    s(
        "Kasus batas: entri tabel yang tidak berlaku pada selang tertentu",
        "Pembaca mampu menentukan selang berlaku suatu entri, lalu menyesuaikan hasilnya bila diperlukan.",
        [
            "Syarat selang pada entri berakar",
            "Akibat pemakaian di luar selang",
            "Contoh ∫dx/√(x² − 4)",
        ],
        "Sebagian entri tabel hanya berlaku pada selang tertentu, misalnya bentuk berakar dengan argumen positif. Di "
        "luar selang itu, hasilnya harus ditulis dengan tanda atau bentuk lain.",
        "Pertama periksa selang berlakunya, lalu sesuaikan hasilnya, kemudian catat batasnya, misalnya x² − 4.",
        "Contoh: ∫dx/√(x² − 4) = ln|x + √(x² − 4)| + C berlaku untuk |x| lebih dari 2. Latihan: tentukan selang berlakunya.",
        "Pembahasan tidak membahas penyesuaian melalui bilangan kompleks; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 15 dan menjadi peringatan bagi Bab 19.",
        "Memakai entri di luar selang berlakunya, sehingga hasilnya tidak sah untuk sebagian nilai x.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.6 selang berlaku entri.",
    ),
)
