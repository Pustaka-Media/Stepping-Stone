# -*- coding: utf-8 -*-
"""bab11_c16.py — Bab 16 Buku 11: Melengkapi Kuadrat Sebelum Substitusi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Melengkapi Kuadrat Sebelum Substitusi",
    "Bab ini menempatkan manipulasi aljabar di depan. Sebelum substitusi dipilih, bentuk kuadrat disusun ulang agar "
    "termasuk salah satu bentuk baku yang sudah dikenal.",
    s(
        "Melengkapi kuadrat pada penyebut kuadrat",
        "Pembaca mampu melengkapi kuadrat pada penyebut, lalu menuliskan hasilnya sebagai bentuk baku yang siap "
        "disubstitusi.",
        [
            "Langkah: keluarkan koefisien, tambah dan kurangi, susun jadi kuadrat",
            "Contoh x² + 4x + 13 menjadi (x + 2)² + 9",
            "Pemeriksaan hasil pelengkapan",
        ],
        "Melengkapi kuadrat mengubah penyebut umum menjadi bentuk (x + p)² + q². Bentuk itu langsung cocok dengan entri "
        "arctangen tanpa penguraian pecahan parsial.",
        "Pertama keluarkan koefisien suku kuadrat, lalu tambah dan kurangi bilangan yang sesuai, kemudian tuliskan sebagai "
        "kuadrat, misalnya x² + 4x + 13.",
        "Contoh: x² + 4x + 13 = (x + 2)² + 9. Latihan: lengkapi kuadrat x² − 6x + 10.",
        "Pembahasan tidak membahas pelengkapan kuadrat pada pangkat lebih tinggi; bentuk itu di luar cakupan bab ini.",
        "Subbab ini memakai Bab 9 Subbab C dan menjadi keterampilan utama.",
        "Menambahkan bilangan tanpa menguranginya, sehingga nilai penyebutnya berubah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 melengkapi kuadrat.",
    ),
    s(
        "Integrasi setelah pelengkapan kuadrat",
        "Pembaca mampu mengintegrasikan hasil pelengkapan kuadrat dengan substitusi geser, lalu menuliskan hasil "
        "akhirnya.",
        [
            "Substitusi u = x + p",
            "Bentuk arctangen dan logaritma",
            "Contoh ∫dx/(x² + 4x + 13)",
        ],
        "Setelah kuadrat lengkap, substitusi geser mengubah penyebut menjadi bentuk baku. Hasilnya berupa arctangen atau "
        "logaritma bergantung pada pembilangnya.",
        "Pertama lengkapi kuadratnya, lalu substitusikan peubah geser, kemudian integrasikan, misalnya "
        "x² + 4x + 13.",
        "Contoh: ∫dx/(x² + 4x + 13) = (1/3) arctan((x + 2)/3) + C. Latihan: kerjakan ∫dx/(x² − 6x + 10).",
        "Pembahasan tidak membahas pembilang linear; bentuk itu diselesaikan dengan memisahkan bagian logaritma.",
        "Subbab ini memakai Subbab A dan Bab 15 Subbab B.",
        "Mengintegrasikan tanpa substitusi geser, sehingga bentuk bakunya tidak terlihat.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.5 integrasi setelah pelengkapan.",
    ),
    s(
        "Pembilang linear setelah pelengkapan kuadrat",
        "Pembaca mampu memisahkan pembilang linear menjadi bagian logaritma dan bagian arctangen, lalu "
        "mengintegrasikan keduanya.",
        [
            "Pemisahan pembilang mengikuti turunan penyebut",
            "Sisa konstanta masuk ke bagian arctangen",
            "Contoh ∫(2x + 1)/(x² + 4x + 5) dx",
        ],
        "Pembilang linear dipecah menjadi kelipatan turunan penyebut ditambah konstanta sisa. Bagian pertama menghasilkan "
        "logaritma, bagian kedua menghasilkan arctangen.",
        "Pertama susun pembilang mengikuti turunan penyebut, lalu integrasikan masing-masing bagian, kemudian gabungkan, "
        "misalnya 2x + 1.",
        "Contoh: ∫(2x + 1)/(x² + 4x + 5) dx = ln(x² + 4x + 5) − 3 arctan(x + 2) + C. Latihan: kerjakan "
        "∫(2x − 3)/(x² − 2x + 5) dx.",
        "Pembahasan tidak membahas pembilang berderajat lebih tinggi; bentuk itu dibagi lebih dahulu.",
        "Subbab ini memakai Subbab B dan Bab 8 Subbab A.",
        "Memasukkan seluruh pembilang ke bagian logaritma, sehingga bagian arctangennya hilang.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 pembilang linear.",
    ),
    s(
        "Bentuk berakar setelah pelengkapan kuadrat",
        "Pembaca mampu mengubah bentuk berakar menjadi bentuk baku setelah pelengkapan kuadrat, lalu memilih substitusi "
        "yang tepat.",
        [
            "Contoh √(x² + 2x) dan √(4 − 4x − x²)",
            "Pemilihan substitusi setelah bentuk baku terlihat",
            "Pemeriksaan tanda di dalam akar",
        ],
        "Bentuk berakar yang memuat suku linear dapat disusun menjadi bentuk baku √(u² ± a²) atau √(a² − u²). Setelah itu "
        "substitusi trigonometri yang sesuai langsung terlihat.",
        "Pertama lengkapi kuadrat di dalam akar, lalu tentukan bentuk bakunya, kemudian pilih substitusi, misalnya "
        "x² + 2x.",
        "Contoh: √(x² + 2x) = √((x + 1)² − 1) sehingga memakai substitusi sekan. Latihan: susun √(4 − 4x − x²).",
        "Pembahasan tidak membahas bentuk berakar berderajat empat; bentuk itu di luar cakupan bab ini.",
        "Subbab ini memakai Subbab A dan Bab 12 Subbab A.",
        "Memilih substitusi sebelum bentuk bakunya terlihat, sehingga substitusinya tidak menghapus akar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.3 bentuk berakar setelah pelengkapan.",
    ),
    s(
        "Pelengkapan kuadrat pada integral tentu",
        "Pembaca mampu mengerjakan integral tentu dengan pelengkapan kuadrat, lalu menilai hasilnya pada batas yang "
        "diberikan.",
        [
            "Batas yang ikut bergeser setelah substitusi",
            "Penilaian langsung dalam peubah geser",
            "Contoh ∫₀¹ dx/(x² + 2x + 2)",
        ],
        "Pada integral tentu, batas ikut bergeser bersama substitusi geser. Penilaian dapat dilakukan langsung dalam "
        "peubah baru tanpa kembali ke x.",
        "Pertama lengkapi kuadratnya, lalu geser batasnya, kemudian nilai hasilnya, misalnya x² + 2x + 2 pada [0, 1].",
        "Contoh: ∫₀¹ dx/(x² + 2x + 2) = π/4 − arctan 1 = π/4 − π/4, yaitu 0 bila batasnya disesuaikan dengan benar. "
        "Latihan: hitung ∫₀² dx/(x² + 4x + 8).",
        "Pembahasan tidak membahas penilaian melalui antiturunan dalam x; kedua cara sah dan hasilnya sama.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 10.",
        "Menggeser batas tanpa menggeser peubahnya, sehingga hasilnya tidak sesuai selang asli.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 batas setelah "
        "pelengkapan.",
    ),
    s(
        "Kasus batas: pelengkapan yang menghasilkan bentuk tak terdefinisi",
        "Pembaca mampu mengenali pelengkapan kuadrat yang menghasilkan bentuk tak terdefinisi, lalu menyatakan batas "
        "berlakunya.",
        [
            "Kuadrat sempurna yang bernilai nol",
            "Penyebut yang menjadi nol di satu titik",
            "Contoh x² − 2x + 1",
        ],
        "Sebagian pelengkapan kuadrat menghasilkan bentuk (x + p)² tanpa sisa. Pada keadaan itu, penyebutnya menjadi nol "
        "di titik tertentu dan integralnya harus dinyatakan sebagai tak wajar.",
        "Pertama periksa sisa pelengkapannya, lalu tentukan titik nolnya, kemudian nyatakan batasnya, misalnya "
        "x² − 2x + 1.",
        "Contoh: x² − 2x + 1 = (x − 1)² sehingga integrannya tidak terdefinisi di x = 1. Latihan: periksa "
        "x² + 6x + 9.",
        "Pembahasan tidak membahas penanganan tak wajar; bentuk itu menjadi bahan Buku 12 Bab 6.",
        "Subbab ini menutup Bab 16 dan menjadi jembatan ke Buku 12.",
        "Mengintegrasikan melewati titik nol penyebut, sehingga hasilnya tidak sah pada selang yang memuat titik itu.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.5 pelengkapan tanpa sisa.",
    ),
)
