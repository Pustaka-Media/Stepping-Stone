# -*- coding: utf-8 -*-
"""bab11_c12.py — Bab 12 Buku 11: Substitusi Trigonometri untuk Bentuk x² ± a²."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi Trigonometri untuk Bentuk x² ± a²",
    "Bab ini melengkapi keluarga substitusi trigonometri dengan bentuk yang memuat tanda tambah dan tanda kurang di "
    "dalam akar. Pemilihan substitusinya bergantung pada tanda itu.",
    s(
        "Bentuk x² + a² dan substitusi tangen",
        "Pembaca mampu memakai substitusi tangen untuk menghapus akar x² + a², lalu melanjutkan integrasinya.",
        [
            "Identitas 1 + tan²θ = sec²θ",
            "Penghapusan akar melalui sekan",
            "Contoh √(x² + 4) dengan x = 2 tan θ",
        ],
        "Substitusi tangen mengubah x² + a² menjadi a² sec²θ sehingga akarnya hilang. Hasil integrasinya berupa "
        "keluarga sekan yang diselesaikan dengan Bab 8.",
        "Pertama tetapkan x = a tan θ, lalu ganti integran, kemudian sederhanakan akarnya, misalnya √(x² + 4) menjadi "
        "2 sec θ.",
        "Contoh: dengan x = 2 tan θ, bentuk √(x² + 4) menjadi 2 sec θ. Latihan: ubah √(x² + 9) dengan substitusi yang "
        "sesuai.",
        "Pembahasan tidak membahas bentuk pangkat sekan yang lebih tinggi; bentuk itu memerlukan Bab 8 sebagai "
        "pendahuluan.",
        "Subbab ini memakai Bab 11 Subbab A dan Bab 8 Subbab D.",
        "Memakai substitusi sinus pada bentuk bertanda tambah, sehingga akarnya tidak terhapus.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 substitusi tangen.",
    ),
    s(
        "Bentuk x² − a² dan substitusi sekan",
        "Pembaca mampu memakai substitusi sekan untuk menghapus akar x² − a², lalu menyebutkan batas θ yang diperlukan.",
        [
            "Identitas sec²θ − 1 = tan²θ",
            "Batas θ yang membuat tangen tak negatif",
            "Contoh √(x² − 9) dengan x = 3 sec θ",
        ],
        "Substitusi sekan mengubah x² − a² menjadi a² tan²θ. Batas θ harus dipilih agar tangennya tak negatif sehingga "
        "akarnya dapat dibuka.",
        "Pertama tetapkan x = a sec θ, lalu ganti integran, kemudian periksa tanda akarnya, misalnya √(x² − 9) menjadi "
        "3 tan θ.",
        "Contoh: dengan x = 3 sec θ, bentuk √(x² − 9) menjadi 3 tan θ. Latihan: ubah √(x² − 1) dengan substitusi yang "
        "sesuai.",
        "Pembahasan tidak membahas daerah x negatif; pada daerah itu batas θ berubah dan tandanya menyesuaikan.",
        "Subbab ini memakai Subbab A dan Bab 11 Subbab A.",
        "Memakai substitusi tangen pada bentuk selisih kuadrat, sehingga akarnya tidak terhapus.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 substitusi sekan.",
    ),
    s(
        "Mengembalikan hasil melalui segitiga bantu",
        "Pembaca mampu mengembalikan hasil substitusi tangen dan sekan ke peubah asal melalui segitiga bantu.",
        [
            "Segitiga untuk tangen dan untuk sekan",
            "Pengembalian θ melalui fungsi invers",
            "Contoh pengembalian pada √(x² + 4)",
        ],
        "Segitiga bantu menampilkan hubungan antara θ dan x untuk kedua substitusi. Setiap fungsi trigonometri ditulis "
        "ulang dalam x, dan θ dikembalikan melalui fungsi inversnya.",
        "Pertama gambar segitiga yang sesuai, lalu baca nilai fungsinya, kemudian ganti ke x, misalnya tan θ = x/2.",
        "Contoh: pada x = 2 tan θ, berlaku tan θ = x/2 dan sec θ = √(x² + 4)/2. Latihan: kembalikan hasil untuk "
        "x = 3 sec θ.",
        "Pembahasan tidak membahas pengembalian melalui identitas tanpa gambar; kedua cara sah dan setara.",
        "Subbab ini memakai Subbab A dan B dan menjadi langkah penutup.",
        "Menukar sisi segitiga bantu, sehingga nilai fungsi trigonometrinya menjadi kebalikan dari yang benar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 segitiga bantu bentuk tambah kurang.",
    ),
    s(
        "Perbandingan tiga substitusi trigonometri",
        "Pembaca mampu memilih substitusi yang tepat untuk ketiga bentuk akar, lalu menjelaskan dasar pemilihannya.",
        [
            "Sinus untuk a² − x², tangen untuk x² + a², sekan untuk x² − a²",
            "Pemeriksaan tanda di dalam akar sebagai penentu",
            "Contoh tiga bentuk yang mirip",
        ],
        "Ketiga substitusi trigonometri dipilih berdasarkan tanda dan susunan suku di dalam akar. Salah memilih "
        "substitusi membuat akarnya tidak terhapus.",
        "Pertama periksa bentuk di dalam akar, lalu pilih substitusi yang sesuai, kemudian lanjutkan seperti biasa, "
        "misalnya √(a² − x²) memakai sinus.",
        "Contoh: √(4 − x²) memakai sinus, √(x² + 4) memakai tangen, dan √(x² − 4) memakai sekan. Latihan: pilih "
        "substitusi untuk √(25 − x²).",
        "Pembahasan tidak membahas bentuk akar dengan koefisien pada x²; bentuk itu disesuaikan lebih dahulu.",
        "Subbab ini memakai Subbab A dan B serta Bab 11 Subbab A.",
        "Memilih substitusi hanya dari kemiripan bentuk akar tanpa memeriksa tandanya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.3 pemilihan substitusi.",
    ),
    s(
        "Kasus batas: koefisien pada suku kuadrat",
        "Pembaca mampu menyesuaikan substitusi ketika suku kuadratnya berkoefisien, lalu melanjutkan integrasinya.",
        [
            "Penulisan 4x² + 9 sebagai (2x)² + 3²",
            "Penyesuaian peubah bantu",
            "Contoh ∫dx/√(4x² + 9)",
        ],
        "Koefisien pada suku kuadrat mengubah panjang sisi dalam substitusi. Penulisan sebagai kuadrat lengkap "
        "memperlihatkan bentuk bakunya.",
        "Pertama tuliskan suku kuadrat sebagai bentuk baku, lalu tetapkan substitusi dengan koefisien yang benar, "
        "kemudian integrasikan, misalnya 4x² + 9.",
        "Contoh: ∫dx/√(4x² + 9) = ½ ln(2x + √(4x² + 9)) + C. Latihan: kerjakan ∫dx/√(9x² + 16).",
        "Pembahasan tidak membahas koefisien yang tidak berbentuk kuadrat sempurna; bentuk itu ditulis ulang lebih "
        "dahulu.",
        "Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 19.",
        "Mengabaikan koefisien pada suku kuadrat, sehingga substitusi yang dipakai tidak menghapus akar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.3 koefisien suku kuadrat.",
    ),
)
