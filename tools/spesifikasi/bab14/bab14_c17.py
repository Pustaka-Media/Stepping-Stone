# -*- coding: utf-8 -*-
"""bab14_c17.py — Bab 17 Buku 14: Verifikasi Hasil melalui Uji Skala dan Pendekatan Kasar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Verifikasi Hasil melalui Uji Skala dan Pendekatan Kasar",
    "Bab ini memeriksa hasil besaran fisis tanpa menghitung ulang integralnya. Uji skala memeriksa perilaku hasil ketika "
    "ukuran diubah, dan pendekatan kasar memberi batas yang mudah dihitung.",
    s(
        "Uji skala pada besaran fisis",
        "Pembaca mampu menerapkan uji skala pada besaran fisis, lalu menyebutkan pangkat perubahan setiap besaran.",
        [
            "Perbesaran ukuran dengan faktor k",
            "Kerja, massa, dan rata-rata memiliki pangkat berbeda",
            "Contoh tangki yang diperbesar dua kali",
        ],
        "Setiap besaran fisis berubah dengan pangkat tertentu ketika ukuran benda diperbesar. Kerja dan massa berubah "
        "kubik, sedangkan nilai rata-rata tidak berubah karena pembilang dan pembaginya sama-sama berubah.",
        "Pertama tentukan besarannya, lalu tentukan pangkat perubahannya, kemudian bandingkan hasilnya, misalnya tangki yang "
        "diperbesar dua kali.",
        "Contoh: kerja memompa tangki yang diperbesar dua kali menjadi delapan kali, sedangkan rata-rata tekanannya menjadi "
        "dua kali. Latihan: tentukan pangkat perubahan massa pelat yang diperbesar tiga kali.",
        "Pembahasan tidak membahas perbesaran sebagian arah; bentuk itu mengubah pangkat perubahannya.",
        "Subbab ini memakai Bab 13 Subbab D dan menjadi alat pertama bab ini.",
        "Mengharapkan semua besaran berubah dengan pangkat yang sama, sehingga pemeriksaannya menjadi tidak peka.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 uji skala besaran.",
    ),
    s(
        "Pendekatan kasar melalui besaran tetap",
        "Pembaca mampu menyusun pendekatan kasar dengan menganggap besaran tetap, lalu membandingkannya dengan hasil "
        "integral.",
        [
            "Gaya tetap sebagai pendekatan gaya berubah",
            "Tekanan pada kedalaman rata-rata",
            "Contoh kerja pompa",
        ],
        "Pendekatan kasar dibuat dengan mengganti besaran yang berubah oleh nilai tetap, misalnya gaya rata-rata atau "
        "tekanan pada kedalaman rata-rata. Selisih yang wajar menandakan integralnya berjalan benar.",
        "Pertama pilih nilai tetapnya, lalu hitung pendekatannya, kemudian bandingkan dengan hasil, misalnya kerja pompa.",
        "Contoh: kerja pompa tangki silinder didekati dengan mengangkat seluruh air dari pusat massanya, dan hasilnya berada "
        "di dekat nilai integral. Latihan: dekati kerja gaya linear dengan gaya tetap di tengahnya.",
        "Pembahasan tidak membahas besar selisih yang dianggap wajar; penilaiannya bergantung pada bentuk fungsinya.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksaan kasar.",
        "Menerima selisih yang sangat besar tanpa memeriksa ulang modelnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 pendekatan kasar.",
    ),
    s(
        "Pemeriksaan tanda dan arah",
        "Pembaca mampu memeriksa tanda dan arah hasil besaran, lalu menjelaskan makna tanda negatif.",
        [
            "Kerja bertanda menurut arah",
            "Gaya yang menahan memberi kerja negatif",
            "Contoh gaya pemulih pegas",
        ],
        "Tanda hasil besaran fisis memiliki makna arah. Kerja negatif berarti gaya menahan perpindahan, dan tanda itu harus "
        "ditafsirkan, bukan dibuang.",
        "Pertama periksa arah gayanya, lalu periksa tanda hasilnya, kemudian tafsirkan, misalnya gaya pemulih pegas.",
        "Contoh: kerja oleh gaya pemulih pegas saat ditarik bertanda negatif karena arahnya berlawanan dengan perpindahan. "
        "Latihan: tentukan tanda kerja gaya gesek.",
        "Pembahasan tidak membahas kerja oleh gaya yang arahnya berubah terus; bentuk itu dipecah pada titik balik.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan tanda.",
        "Membuang tanda negatif, sehingga arah gayanya tidak lagi terbaca dari hasil.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 pemeriksaan tanda.",
    ),
    s(
        "Pemeriksaan melalui besaran pembanding",
        "Pembaca mampu memeriksa hasil melalui besaran pembanding yang sudah diketahui, lalu menafsirkan selisihnya.",
        [
            "Berat total sebagai pembanding kerja minimum",
            "Volume sebagai pembanding massa",
            "Contoh tangki dan pelat",
        ],
        "Besaran pembanding yang mudah dihitung memberi batas bagi hasil integral. Kerja memompa tidak mungkin lebih kecil "
        "daripada berat total dikali jarak terpendek, dan massa pelat tidak mungkin melebihi kepadatan terbesar dikali "
        "luasnya.",
        "Pertama pilih pembandingnya, lalu hitung batasnya, kemudian bandingkan dengan hasil, misalnya tangki dan pelat.",
        "Contoh: kerja pompa selalu lebih besar daripada berat total air dikali jarak dari pusat massanya. Latihan: periksa "
        "massa pelat dengan kepadatan terbesar sebagai batas atas.",
        "Pembahasan tidak membahas batas yang lebih tajam; batas kasar sudah cukup untuk menangkap kekeliruan besar.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan batas.",
        "Menerima hasil di luar batas pembandingnya tanpa memeriksa modelnya kembali.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 besaran pembanding.",
    ),
    s(
        "Kasus batas: uji skala yang tidak berlaku",
        "Pembaca mampu mengenali keadaan ketika uji skala tidak berlaku, lalu memilih pemeriksaan lain.",
        [
            "Benda yang tidak sebangun",
            "Besaran yang bergantung pada bahan",
            "Pilihan: pemeriksaan melalui pendekatan kasar",
        ],
        "Uji skala menuntut benda yang diperbesar secara seragam. Bila bentuknya berubah atau bahannya berbeda, uji skala "
        "tidak berlaku dan pendekatan kasar menjadi pilihan yang lebih sesuai.",
        "Pertama periksa kesebangunan bentuknya, lalu periksa kesamaan bahannya, kemudian pilih pemeriksaannya, misalnya "
        "benda tidak sebangun.",
        "Contoh: pelat yang diperbesar hanya pada satu arah tidak mengikuti uji skala kubik. Latihan: tentukan pemeriksaan "
        "untuk tangki dengan bahan berbeda.",
        "Pembahasan tidak membahas perbesaran sebagian arah secara rinci; bentuk itu menjadi kasus tersendiri.",
        "Subbab ini menutup Bab 17 dan menjadi jembatan ke Bab 18.",
        "Memakai uji skala pada benda yang tidak sebangun, sehingga kesimpulannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 batas uji skala.",
    ),
)
