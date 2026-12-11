# -*- coding: utf-8 -*-
"""bab14_c07.py — Bab 7 Buku 14: Pusat Massa Kawat dan Pelat."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pusat Massa Kawat dan Pelat",
    "Bab ini mencari titik tempat benda dapat dianggap seimbang. Pusat massa dihitung sebagai momen dibagi massa, dan "
    "kedua besaran itu dibangun dari integral yang sudah dikenal.",
    s(
        "Gagasan momen dan pusat massa",
        "Pembaca mampu menjelaskan momen sebagai hasil kali massa dan jarak, lalu menyusun pusat massa dari momen itu.",
        [
            "Momen terhadap sumbu sebagai ∫x dm",
            "Pusat massa sebagai momen dibagi massa total",
            "Contoh dua titik bermassa 2 kg dan 4 kg",
        ],
        "Momen mengukur kecenderungan massa untuk memutar terhadap sebuah sumbu. Pusat massa adalah titik tempat momen itu "
        "seimbang, sehingga diperoleh dari momen dibagi massa total.",
        "Pertama susun momennya, lalu bagi dengan massa totalnya, kemudian tafsirkan hasilnya, misalnya dua titik "
        "bermassa.",
        "Contoh: massa 2 kg di x = 0 dan 4 kg di x = 3 memiliki pusat massa di x = 2. Latihan: hitung pusat massa untuk "
        "massa 1 kg di x = 0 dan 3 kg di x = 4.",
        "Pembahasan tidak membahas benda tiga dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi dasar bab ini.",
        "Membagi momen dengan panjang benda, padahal pembaginya adalah massa total.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 pusat massa.",
    ),
    s(
        "Pusat massa kawat dengan kepadatan berubah",
        "Pembaca mampu menghitung pusat massa kawat, lalu memeriksa letaknya terhadap sebaran kepadatannya.",
        [
            "Momen kawat sebagai ∫x·λ(x) dx",
            "Pusat massa = momen dibagi massa",
            "Contoh kepadatan 1 + x pada [0, 1]",
        ],
        "Pusat massa kawat memakai momen terhadap titik asal. Karena kepadatannya dapat berubah, pusat massanya bergeser ke "
        "bagian yang lebih rapat.",
        "Pertama hitung momennya, lalu hitung massanya, kemudian bagi keduanya, misalnya kepadatan 1 + x.",
        "Contoh: kawat dengan kepadatan 1 + x pada [0, 1] memiliki pusat massa di x = 5/9. Latihan: hitung pusat massa "
        "kawat dengan kepadatan 2 + x pada [0, 1].",
        "Pembahasan tidak membahas kawat melengkung; bentuk itu memakai unsur panjang busur seperti Bab 5 Subbab C.",
        "Subbab ini memakai Subbab A dan Bab 5 Subbab B.",
        "Menghitung pusat massa sebagai titik tengah, padahal kepadatannya tidak seragam.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 pusat massa kawat.",
    ),
    s(
        "Pusat massa pelat dengan batas kurva",
        "Pembaca mampu menghitung koordinat pusat massa pelat, lalu menjelaskan peran kuadrat pada momennya.",
        [
            "Momen terhadap sumbu y sebagai ∫x·(tinggi) dx",
            "Momen terhadap sumbu x sebagai ½∫(tinggi)² dx",
            "Contoh daerah antara y = x dan y = x²",
        ],
        "Pusat massa pelat memerlukan dua momen, satu terhadap setiap sumbu. Momen terhadap sumbu x memuat kuadrat tinggi "
        "jalur, karena tinggi jalur itu sendiri menjadi lengan momennya.",
        "Pertama hitung momen terhadap sumbu y, lalu momen terhadap sumbu x, kemudian bagi dengan massanya, misalnya "
        "daerah antara y = x dan y = x².",
        "Contoh: pelat antara y = x dan y = x² memiliki pusat massa di x = 1/2 dan y = 2/5. Latihan: hitung pusat massa "
        "pelat antara y = x² dan y = 1.",
        "Pembahasan tidak membahas pelat yang batasnya berpotongan di dalam selang; bentuk itu memerlukan pemecahan.",
        "Subbab ini memakai Subbab A dan Bab 6 Subbab C.",
        "Menghilangkan faktor setengah pada momen terhadap sumbu x, sehingga ordinat pusat massanya dua kali lipat.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 pusat massa pelat.",
    ),
    s(
        "Pemeriksaan letak pusat massa",
        "Pembaca mampu memeriksa letak pusat massa melalui simetri dan sebaran massa, lalu menyimpulkan kewajarannya.",
        [
            "Simetri sebagai penentu satu koordinat",
            "Sebaran massa sebagai penentu arah pergeseran",
            "Contoh pelat simetris dan tidak simetris",
        ],
        "Pusat massa pelat simetris terletak pada sumbu simetrinya, sedangkan pada pelat tidak simetris letaknya bergeser ke "
        "bagian yang lebih berat. Pemeriksaan itu menangkap kekeliruan tanda atau pembagi.",
        "Pertama periksa simetrinya, lalu periksa sebaran massanya, kemudian bandingkan dengan hasil, misalnya pelat "
        "simetris.",
        "Contoh: pelat antara y = x² dan y = 4 simetris terhadap sumbu y sehingga absis pusat massanya nol. Latihan: "
        "periksa letak pusat massa pelat bersegitiga siku-siku.",
        "Pembahasan tidak membahas pusat massa benda tiga dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab C dan menjadi pemeriksaan hasil.",
        "Menerima absis pusat massa yang tidak nol pada pelat simetris terhadap sumbu y.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 pemeriksaan pusat massa.",
    ),
    s(
        "Pusat massa dan titik berat",
        "Pembaca mampu membedakan pusat massa dari titik berat, lalu menjelaskan kapan keduanya berimpit.",
        [
            "Pusat massa bergantung pada sebaran massa",
            "Titik berat bergantung pada medan gravitasi",
            "Contoh benda pada medan seragam",
        ],
        "Pusat massa bergantung pada sebaran massa, sedangkan titik berat bergantung pada medan gravitasi. Pada medan "
        "seragam keduanya berimpit, sehingga istilahnya sering ditukar.",
        "Pertama periksa keseragaman medannya, lalu tentukan istilah yang tepat, kemudian hitung, misalnya benda pada medan "
        "seragam.",
        "Contoh: pada medan gravitasi seragam, titik berat pelat berimpit dengan pusat massanya. Latihan: jelaskan keadaan "
        "ketika keduanya berbeda.",
        "Pembahasan tidak membahas medan gravitasi tidak seragam secara rinci; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A sampai D dan menjadi pembedaan istilah.",
        "Memakai istilah titik berat pada medan yang tidak seragam, sehingga pernyataannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 titik berat.",
    ),
    s(
        "Kasus batas: pusat massa di luar benda",
        "Pembaca mampu menjelaskan bagaimana pusat massa dapat berada di luar bendanya, lalu memberi contohnya.",
        [
            "Pusat massa bukan bagian benda",
            "Contoh kawat berbentuk huruf U",
            "Tafsiran pusat massa sebagai titik seimbang",
        ],
        "Pusat massa tidak harus berada di dalam benda. Pada benda berbentuk lengkung terbuka, pusat massanya dapat berada "
        "di ruang kosong, dan itu tidak mengurangi maknanya sebagai titik seimbang.",
        "Pertama hitung koordinatnya, lalu periksa letaknya terhadap benda, kemudian tafsirkan, misalnya kawat berbentuk "
        "huruf U.",
        "Contoh: kawat berbentuk huruf U memiliki pusat massa di ruang kosong di antara kedua kakinya. Latihan: periksa "
        "letak pusat massa kawat berbentuk huruf L.",
        "Pembahasan tidak membahas kestabilan benda; bentuk itu menjadi bahan pelajaran fisika.",
        "Subbab ini menutup Bab 7 dan menjadi peringatan tafsiran.",
        "Menyimpulkan hasilnya salah karena pusat massanya di luar benda, padahal keadaan itu wajar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 pusat massa di luar benda.",
    ),
)
