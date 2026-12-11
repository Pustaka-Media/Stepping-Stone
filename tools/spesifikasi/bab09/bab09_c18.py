# -*- coding: utf-8 -*-
"""bab09_c18.py — Bab 18 Buku 09: Kesalahan Umum Penulisan dan Pemeriksaan Antiturunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Penulisan dan Pemeriksaan Antiturunan",
    "Bab ini menyusun galeri kesalahan yang paling sering muncul pada antiturunan, dikelompokkan menurut jenisnya. "
    "Setiap butir disertai gejala dan cara memperbaikinya.",
    s(
        "Kesalahan notasi: dx hilang dan peubah tertukar",
        "Pembaca mampu menemukan kesalahan notasi pada penulisan antiturunan, lalu memperbaikinya tanpa mengubah "
        "hasilnya.",
        [
            "Gejala: integran tanpa dx atau peubah hasil tidak sesuai",
            "Akibat: hasil tidak dapat diperiksa",
            "Contoh ∫x² dan ∫x² dt",
        ],
        "Kesalahan notasi tidak mengubah nilai hasil, tetapi membuat pekerjaan tidak dapat diperiksa. Tanpa dx, "
        "peubah integrasi tidak jelas dan pembaca tidak dapat menurunkan hasilnya dengan benar.",
        "Pertama periksa keberadaan dx, lalu cocokkan peubah hasilnya, kemudian turunkan hasil untuk memastikan, "
        "misalnya ∫x² dt menghasilkan x²t.",
        "Contoh: ∫x² dx = x³/3 + C, sedangkan ∫x² dt = x²t + C. Latihan: perbaiki penulisan ∫3x tanpa diferensial.",
        "Pembahasan tidak membahas notasi diferensial tingkat tinggi; bentuk itu menjadi bahan Buku 11 Bab 3.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi kesalahan pertama galeri ini.",
        "Menghilangkan dx karena dianggap tanda baca, sehingga hasilnya tidak dapat diperiksa melalui penurunan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 kesalahan notasi.",
    ),
    s(
        "Kesalahan bentuk: memakai aturan pangkat pada pangkat −1 dan sebaliknya",
        "Pembaca mampu menemukan pemakaian aturan yang tertukar pada pangkat −1, lalu menuliskan bentuk yang benar.",
        [
            "Gejala: muncul ln x pada integran bukan 1/x, atau x⁰/0 pada 1/x",
            "Penyebab: hafalan tanpa memeriksa pangkat",
            "Contoh ∫x^{−1} dx dan ∫x^{−2} dx",
        ],
        "Aturan pangkat dan bentuk logaritma tertukar hanya pada pangkat −1. Kesalahan ini mudah dikenali karena "
        "hasilnya memuat bentuk yang tidak mungkin, seperti pembagian dengan nol.",
        "Pertama periksa pangkatnya, lalu pilih aturannya, kemudian periksa hasil dengan penurunan, misalnya x^{−2} "
        "tetap memakai aturan pangkat.",
        "Contoh: ∫x^{−1} dx = ln|x| + C, sedangkan ∫x^{−2} dx = −1/x + C. Latihan: perbaiki ∫x^{−1} dx = x⁰/0 + C.",
        "Pembahasan tidak membahas pangkat yang sangat dekat dengan −1; bentuk itu tetap memakai aturan pangkat.",
        "Subbab ini memakai Bab 4 Subbab B dan menjadi kesalahan kedua galeri.",
        "Memakai logaritma untuk semua pangkat negatif, sehingga integran x^{−2} menghasilkan hasil yang salah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 kesalahan pangkat −1.",
    ),
    s(
        "Kesalahan tanda pada antiturunan trigonometri",
        "Pembaca mampu menemukan kesalahan tanda pada antiturunan sinus, kosinus, tangen, dan kosekan, lalu "
        "memperbaikinya.",
        [
            "Gejala: turunan hasil berlawanan tanda dengan integran",
            "Pemeriksaan pada dua titik berbeda",
            "Contoh ∫sin x dx dan ∫csc²x dx",
        ],
        "Kesalahan tanda muncul karena pasangan turunan trigonometri memuat tanda negatif. Pemeriksaan pada dua titik "
        "membuat kesalahan ini tampak dengan cepat.",
        "Pertama turunkan hasil, lalu bandingkan tanda dengan integran, kemudian perbaiki tandanya, misalnya sin x "
        "menghasilkan −cos x.",
        "Contoh: ∫sin x dx = −cos x + C, dan ∫csc²x dx = −cot x + C. Latihan: perbaiki ∫cos x dx = −sin x + C.",
        "Pembahasan tidak membahas tanda pada argumen linear; hal itu sudah dibahas pada Bab 6 Subbab D.",
        "Subbab ini memakai Bab 6 dan Bab 8 dan menjadi kesalahan ketiga galeri.",
        "Memeriksa hanya pada x = 0, sehingga kesalahan tanda tidak terlihat karena nilai fungsinya nol.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 kesalahan tanda antiturunan.",
    ),
    s(
        "Kesalahan penanganan: antiturunan sepotong yang tidak bersambung",
        "Pembaca mampu menemukan antiturunan sepotong yang meloncat di titik sambung, lalu memperbaikinya melalui "
        "syarat sambung.",
        [
            "Gejala: nilai cabang kiri dan kanan tidak sama di titik ganti",
            "Perbaikan: satu konstanta terikat",
            "Contoh antiturunan |x| dengan dua konstanta bebas",
        ],
        "Antiturunan fungsi kontinu seharusnya kontinu. Loncatan di titik sambung menandakan dua konstanta bebas "
        "dipakai padahal seharusnya hanya satu.",
        "Pertama hitung nilai kedua cabang di titik ganti, lalu samakan, kemudian tetapkan hubungan konstantanya, "
        "misalnya cabang kiri dan kanan |x| bertemu di nol.",
        "Contoh: antiturunan |x| yang ditulis −x²/2 + 1 dan x²/2 − 3 meloncat di nol dan harus diperbaiki. Latihan: "
        "sambungkan antiturunan |x − 2| di x = 2.",
        "Pembahasan tidak membahas antiturunan yang sengaja tidak kontinu; pilihan itu harus dinyatakan eksplisit.",
        "Subbab ini memakai Bab 12 Subbab B dan menjadi kesalahan keempat galeri.",
        "Memakai dua konstanta berbeda tanpa memeriksa sambungan, sehingga antiturunan meloncat di titik ganti.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 kesalahan antiturunan "
        "sepotong.",
    ),
    s(
        "Kesalahan konstanta: C hilang atau C dipakai terlalu banyak",
        "Pembaca mampu menemukan kesalahan jumlah konstanta pada hasil integrasi, lalu menyesuaikannya dengan jumlah "
        "integrasi.",
        [
            "Gejala: hasil integrasi tanpa C atau dengan C berlebih",
            "Aturan: satu C per integrasi, satu per selang",
            "Contoh integrasi dua kali dan antiturunan dua selang",
        ],
        "Jumlah konstanta harus sesuai dengan jumlah integrasi dan jumlah selang. Kesalahan ini tampak sepele, tetapi "
        "mengubah keumuman jawaban secara mendasar.",
        "Pertama hitung jumlah integrasi, lalu hitung jumlah selang, kemudian tetapkan jumlah konstanta, misalnya dua "
        "integrasi memerlukan dua konstanta.",
        "Contoh: integrasi dua kali menghasilkan C₁ dan C₂, sedangkan antiturunan 1/x pada dua selang memerlukan dua "
        "konstanta. Latihan: hitung jumlah konstanta pada integrasi tiga kali.",
        "Pembahasan tidak membahas penamaan konstanta pada hasil panjang; penamaan yang konsisten sudah dibahas pada "
        "Bab 11 Subbab D.",
        "Subbab ini memakai Bab 16 Subbab A dan D dan menjadi kesalahan kelima galeri.",
        "Menambahkan C pada setiap suku hasil, sehingga hasil memuat beberapa konstanta yang sebenarnya satu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 kesalahan penulisan konstanta.",
    ),
    s(
        "Kesalahan pemeriksaan: lolos satu uji, disimpulkan benar",
        "Pembaca mampu menjelaskan mengapa satu pemeriksaan tidak cukup, lalu menyusun pemeriksaan berlapis yang murah.",
        [
            "Keterbatasan satu titik uji",
            "Pemeriksaan berlapis: bentuk, tanda, dan penurunan",
            "Contoh hasil yang lolos satu uji tetapi gagal uji lain",
        ],
        "Satu pemeriksaan hanya menguji satu sifat. Hasil yang lolos pemeriksaan tanda dapat tetap salah pada "
        "koefisien, sehingga pemeriksaan perlu dilakukan berlapis.",
        "Pertama periksa bentuk hasil, lalu periksa tanda pada dua titik, kemudian turunkan hasilnya, misalnya 3x²/2 "
        "lolos uji tanda tetapi gagal uji koefisien.",
        "Contoh: hasil 3x²/2 untuk integran x² bertanda benar di semua titik, tetapi koefisiennya salah. Latihan: "
        "susun tiga pemeriksaan untuk ∫tan x dx.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; hal itu menjadi bahan Bab 19.",
        "Subbab ini memakai Bab 10 Subbab A sampai C dan menjadi penutup galeri.",
        "Menyimpulkan hasil benar setelah satu pemeriksaan, padahal pemeriksaan itu tidak menguji koefisien.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 pemeriksaan berlapis.",
    ),
)
