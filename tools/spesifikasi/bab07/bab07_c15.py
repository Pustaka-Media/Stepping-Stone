# -*- coding: utf-8 -*-
"""bab07_c15.py — Bab 15 Buku 07: Kekonkavan dan Titik Belok pada Kurva Implisit."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kekonkavan dan Titik Belok pada Kurva Implisit",
    "Bab ini menghitung turunan kedua persamaan implisit untuk menguji kecekungan dan menemukan titik belok "
    "kurva. Pada kurva implisit, kecekungan tidak selalu seragam sebagaimana pada grafik fungsi, sehingga "
    "pembacaan hasil turunan kedua harus dibatasi pada satu cabang.",
    s(
        "Kecekungan per cabang pada kurva implisit",
        "Pembaca mampu menetapkan kecekungan kurva implisit pada setiap cabangnya dengan memeriksa tanda "
        "turunan kedua.",
        [
            "Pembatasan pemeriksaan kecekungan pada satu cabang",
            "Tanda d²y/dx² sebagai penentu arah lengkung cabang",
            "Contoh lingkaran yang cekung ke bawah pada cabang atas dan ke atas pada cabang bawah",
        ],
        "Kecekungan cabang adalah arah lengkung kurva pada satu cabangnya. Karena cabang atas dan cabang "
        "bawah dapat melengkung ke arah berlawanan, kecekungannya harus dinyatakan per cabang.",
        "Pertama pilih satu cabang melalui titik uji, lalu hitung d²y/dx² pada cabang itu, kemudian tentukan "
        "tandanya, misalnya x² + y² = 25 memberi y″ = −25/y³ yang negatif pada cabang atas.",
        "Contoh: pada x² + y² = 25 cabang atas cekung ke bawah karena y″ < 0, sedangkan cabang bawah cekung ke "
        "atas karena y″ > 0. Latihan: tentukan kecekungan x² + 4y² = 16 pada kedua cabangnya.",
        "Pembahasan tidak mengulang pengertian kecekungan fungsi yang sudah dibahas pada Buku 06 Bab 4; di "
        "sini pengertian itu diterapkan per cabang.",
        "Subbab ini memakai turunan kedua Bab 4 Subbab B dan menjadi dasar Subbab B sampai E.",
        "Menyebut satu kurva cekung ke atas secara keseluruhan, padahal kedua cabangnya melengkung ke arah "
        "berlawanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kecekungan "
        "kurva implisit.",
    ),
    s(
        "Menemukan titik belok melalui turunan kedua implisit",
        "Pembaca mampu menemukan titik belok kurva implisit dengan menyelesaikan d²y/dx² = 0 dan memeriksa "
        "perubahan tandanya.",
        [
            "Penyelesaian d²y/dx² = 0 setelah penggantian y′",
            "Pemeriksaan perpindahan tanda di sekitar calon titik belok",
            "Contoh kurva x² − y² = 4 yang tidak mempunyai titik belok",
        ],
        "Titik belok kurva implisit adalah titik tempat kecekungan berganti dari satu arah ke arah lain. "
        "Calonnya diperoleh dari d²y/dx² = 0, tetapi baru sah setelah tandanya berganti.",
        "Pertama hitung y″ dan ganti y′ dengan hasil sebelumnya, lalu selesaikan y″ = 0, kemudian periksa "
        "tanda di kedua sisinya, misalnya x² − y² = 4 memberi y″ = −4/y³ yang tidak pernah nol.",
        "Contoh: kurva x² − y² = 4 tidak mempunyai titik belok karena y″ tidak pernah nol, sedangkan kurva "
        "y² = x³ mempunyai perubahan kecekungan di kedua cabangnya. Latihan: cari titik belok pada "
        "x² + y² = 25 bila ada.",
        "Pembahasan berhenti pada kurva yang dapat diselesaikan; kurva yang tidak dapat diselesaikan diperiksa "
        "melalui titik terpilih seperti pada Subbab D.",
        "Subbab ini memakai Subbab A dan Bab 6 Subbab A untuk membedakan titik belok dari titik singular.",
        "Menyebut titik singular sebagai titik belok, padahal di titik singular kurva dapat berbalik tanpa "
        "melewati arah yang berlawanan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 titik belok pada kurva implisit.",
    ),
    s(
        "Kekonkavan pada elips dan hiperbola",
        "Pembaca mampu menetapkan kecekungan elips dan hiperbola pada setiap kuadran, lalu menjelaskan "
        "perbedaan bentuk keduanya.",
        [
            "Elips yang cekung ke bawah pada cabang atas dan cekung ke atas pada cabang bawah",
            "Hiperbola yang kecekungannya berganti antar cabang",
            "Contoh x²/16 + y²/9 = 1 dan x²/16 − y²/9 = 1",
        ],
        "Elips adalah kurva tertutup yang kedua cabangnya melengkung ke arah berlawanan, sedangkan hiperbola "
        "terdiri atas dua cabang terpisah yang masing-masing melengkung menjauhi pusatnya.",
        "Pertama selesaikan y sebagai akar, lalu hitung y″ pada setiap cabang, kemudian tetapkan tandanya, "
        "misalnya x²/16 + y²/9 = 1 memberi cabang atas cekung ke bawah.",
        "Contoh: pada x²/16 + y²/9 = 1 cabang atas cekung ke bawah dan cabang bawah cekung ke atas, sedangkan "
        "pada x²/16 − y²/9 = 1 cabang kanan cekung ke kanan. Latihan: tentukan kecekungan cabang kanan "
        "hiperbola x²/9 − y²/16 = 1.",
        "Pembahasan tidak mengulang pembahasan irisan kerucut yang sudah ada pada Buku 02 Bab 11; di sini "
        "hanya kecekungannya yang ditetapkan.",
        "Subbab ini memakai Subbab A dan menjadi contoh baku pada Bab 20.",
        "Menyamakan kecekungan elips dan hiperbola karena persamaannya mirip, padahal bentuk keduanya sangat "
        "berbeda.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kecekungan pada irisan kerucut.",
    ),
    s(
        "Pemeriksaan kecekungan melalui titik terpilih",
        "Pembaca mampu memeriksa kecekungan kurva implisit yang tidak dapat diselesaikan dengan menghitung "
        "turunan kedua di beberapa titik terpilih.",
        [
            "Pemilihan titik pada kurva melalui pencarian jawaban numerik",
            "Penghitungan d²y/dx² di titik terpilih beserta tandanya",
            "Contoh pemeriksaan pada x³ + y³ = 6xy",
        ],
        "Pemeriksaan melalui titik terpilih adalah cara menetapkan kecekungan tanpa bentuk eksplisit, yaitu "
        "dengan menghitung turunan kedua di beberapa titik pada kurva.",
        "Pertama cari titik yang memenuhi relasi, lalu hitung y′ lalu y″ di titik itu, kemudian catat tandanya, "
        "misalnya pada x³ + y³ = 6xy di titik (3, 3) diperoleh tanda tertentu.",
        "Contoh: pada x³ + y³ = 6xy di titik (3, 3) diperoleh y′ = −1 dan y″ bernilai negatif, sehingga kurva "
        "di sekitar titik itu cekung ke bawah. Latihan: periksa kecekungan relasi itu di titik (0, 0) dan "
        "jelaskan hasilnya.",
        "Pembahasan tidak menjamin kecekungan di seluruh kurva dari beberapa titik; kesimpulannya dibatasi "
        "pada sekitar titik yang diperiksa.",
        "Subbab ini memakai pola audit Bab 7 Subbab D dan menjadi bahan laporan Bab 21.",
        "Menggeneralisasi tanda di satu titik menjadi tanda di seluruh kurva, padahal kecekungan dapat "
        "berganti di tempat lain.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 3 pemeriksaan turunan "
        "kedua pada titik terpilih.",
    ),
    s(
        "Kasus batas: kecekungan di sekitar titik singular",
        "Pembaca mampu menjelaskan mengapa kecekungan di titik singular tidak dapat ditetapkan dari rumus, "
        "lalu memakai pemeriksaan bentuk untuk menetapkannya.",
        [
            "Kegagalan rumus y″ di titik singular karena penyebutnya nol",
            "Pemeriksaan bentuk melalui cabang di kedua sisi titik",
            "Contoh y² = x³ di titik asal",
        ],
        "Kecekungan di titik singular tidak dapat dibaca dari rumus karena turunan keduanya tidak terdefinisi "
        "di sana. Penetapannya memerlukan pemeriksaan bentuk cabang di sekitar titik itu.",
        "Pertama pastikan titik itu singular, lalu selesaikan cabangnya di kedua sisi, kemudian periksa arah "
        "lengkungnya, misalnya y² = x³ memberi cabang y = ±x^{3/2} yang keduanya cekung menjauhi sumbu.",
        "Contoh: pada y² = x³ di titik asal kedua cabang melengkung ke arah yang sama sehingga bentuknya "
        "runcing, bukan berbelok. Latihan: periksa kecekungan di sekitar titik asal pada y² = x²(1 − x).",
        "Pembahasan berhenti pada pemeriksaan bentuk; penggolongan bentuk titik singular sudah ditetapkan "
        "pada Bab 6 dan tidak diulang.",
        "Subbab ini menutup Bab 15 dan menyatukan Bab 4 dengan Bab 6.",
        "Menghitung kecekungan di titik singular dengan memasukkan nilai yang sangat kecil, sehingga hasilnya "
        "hanya derau hitungan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kecekungan di "
        "sekitar titik singular.",
    ),
)
