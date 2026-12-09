# -*- coding: utf-8 -*-
"""bab05_c01.py — Bab 1 Buku 05: Konsep Dasar Optimasi dan Ekstremum."""

from _umum import bab, s
from bab05.bab05_c01_extra import S6

BAB = bab(
    "Konsep Dasar Optimasi dan Ekstremum",
    "Bab ini menetapkan kosakata optimasi yang dipakai sepanjang buku, yaitu pembedaan "
    "maksimum dan minimum, pembedaan nilai ekstrem lokal dari global, serta syarat "
    "keberadaan nilai ekstrem pada fungsi kontinu di interval tertutup, sehingga pembaca "
    "mengenali jenis masalah yang dihadapinya sebelum memilih alat. Pembuktian formal "
    "teorema nilai ekstrem tidak dikerjakan di sini karena menjadi milik Buku 03 Bab 16.",
    s(
        "Masalah optimasi sebagai pencarian nilai terbaik",
        "Pembaca mampu merumuskan sebuah masalah nyata menjadi pertanyaan optimasi yang "
        "menyebut besaran sasaran, peubah keputusan, dan wilayah nilai yang boleh dipakai, "
        "sehingga soal cerita berubah menjadi masalah matematis.",
        [
            "Ciri masalah optimasi: ada satu besaran yang hendak dimaksimalkan atau "
            "diminimalkan dan ada peubah yang bebas dipilih di dalam batas tertentu",
            "Perumusan tiga bagian: besaran sasaran ditulis sebagai fungsi, peubah keputusan "
            "diberi lambang, dan batas nilai peubah dinyatakan sebagai selang",
            "Penerjemahan kata “terbesar”, “terkecil”, “termurah”, dan “tercepat” menjadi "
            "maksimum atau minimum yang eksplisit",
        ],
        "Masalah optimasi adalah masalah memilih nilai peubah keputusan di dalam daerah "
        "yang diizinkan supaya besaran sasaran mencapai nilai terbaik. Fungsi sasaran "
        "ditulis f(x) dengan x peubah keputusan, sedangkan daerah yang diizinkan ditulis D "
        "dan disebut daerah layak.",
        "Pertama sebut besaran yang dioptimalkan beserta satuannya, lalu pilih satu lambang "
        "untuk peubah keputusan dan tuliskan batasnya, kemudian susun f(x) dari hubungan "
        "yang diketahui dan pastikan f hanya memuat peubah keputusan itu, misalnya luas "
        "pagar persegi panjang berpagar keliling 40 meter menjadi L(x) = x(20 − x) dengan "
        "0 ≤ x ≤ 20.",
        "Contoh: sebuah kawat 40 cm dibentuk persegi panjang, luasnya ditulis "
        "L(x) = x(20 − x) cm² untuk lebar x cm dengan 0 ≤ x ≤ 20, sehingga masalahnya "
        "menjadi mencari x yang membuat L terbesar. Latihan: sebuah kotak tanpa tutup "
        "bervolume 500 cm³ beralas persegi bersisi s cm; tuliskan luas bahan sebagai "
        "fungsi s, yaitu 2s² + 2000/s, dan sebutkan batas s > 0.",
        "Perumusan berhenti pada penyusunan fungsi sasaran dan daerah layak; pencarian "
        "nilai terbaiknya belum dikerjakan di sini karena menjadi isi Subbab B sampai "
        "Subbab E bab ini, sedangkan penggabungan dua peubah menjadi satu peubah melalui "
        "kendala menjadi isi Bab 14 buku ini.",
        "Subbab ini menjadi pintu masuk seluruh buku; rumus turunan yang dipakai untuk "
        "mencari nilai terbaik sudah tuntas di Buku 04 Bab 3, sedangkan penulisan selang "
        "sebagai daerah layak dilatih di Buku 01 Bab 3.",
        "Menuliskan fungsi sasaran yang masih memuat dua peubah lalu mencari turunannya, "
        "padahal fungsi dua peubah tidak dapat diturunkan terhadap satu peubah sebelum "
        "hubungan antar-peubah dipakai untuk menghapus salah satunya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 langkah penyusunan masalah optimasi.",
    ),
    s(
        "Maksimum dan minimum lokal serta global",
        "Pembaca mampu membedakan nilai ekstrem lokal dari global pada sebuah grafik dan "
        "menyebutkan nilai beserta titik tempat nilai itu dicapai, bukan hanya salah satunya.",
        [
            "Definisi maksimum lokal dan minimum lokal melalui perbandingan dengan nilai di "
            "sekitar titik, bukan dengan seluruh domain",
            "Definisi maksimum global dan minimum global melalui perbandingan dengan seluruh "
            "nilai fungsi pada domain",
            "Pembedaan nilai ekstrem dari titik ekstrem: satu bilangan hasil versus satu "
            "titik masukan",
        ],
        "f(c) disebut maksimum lokal bila f(c) ≥ f(x) untuk semua x di suatu selang terbuka "
        "yang memuat c. f(c) disebut maksimum global bila f(c) ≥ f(x) untuk semua x di "
        "domain. Titik c disebut titik maksimum, sedangkan f(c) disebut nilai maksimum.",
        "Pertama tandai seluruh titik puncak dan lembah pada grafik, lalu periksa apakah "
        "titik itu lebih tinggi atau lebih rendah daripada titik di kiri dan kanannya saja "
        "untuk menetapkan status lokal, kemudian bandingkan dengan seluruh kurva untuk "
        "menetapkan status global, misalnya f(x) = x³ − 3x pada −2 ≤ x ≤ 3 memberi maksimum "
        "lokal f(−1) = 2, minimum lokal f(1) = −2, maksimum global f(3) = 18, dan minimum "
        "global f(1) = −2.",
        "Contoh: pada f(x) = x² dengan domain semua bilangan real, f(0) = 0 adalah minimum "
        "global sekaligus minimum lokal, dan fungsi itu tidak punya maksimum karena nilainya "
        "membesar tanpa batas. Latihan: untuk f(x) = x³ − 3x pada −2 ≤ x ≤ 3, sebutkan "
        "maksimum lokal, minimum lokal, maksimum global, dan minimum global beserta nilainya.",
        "Pembedaan ini berhenti pada pembacaan grafik dan penetapan status; cara mencari "
        "titiknya secara aljabar dibangun pada Bab 2 dan Bab 3 buku ini, sedangkan perilaku "
        "fungsi di ujung selang tak berhingga menjadi milik Buku 06 Bab 16.",
        "Kosakata lokal dan global dipakai terus sampai Bab 20 buku ini; bahan grafik yang "
        "dibaca di sini sudah dibangun pada Buku 02 Bab 3 tentang pembacaan domain dan range "
        "dari grafik.",
        "Menyebut titik ekstrem padahal yang dimaksud nilai ekstrem, misalnya menjawab "
        "“maksimumnya x = 2” ketika nilai maksimumnya f(2) = 5.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 definisi maksimum dan minimum lokal serta global.",
    ),
    s(
        "Titik kritis sebagai calon ekstremum",
        "Pembaca mampu mendaftar seluruh titik kritis sebuah fungsi dengan menyelesaikan "
        "f′(x) = 0 dan memeriksa titik tempat f′ tidak ada, lalu menyatakan bahwa daftar itu "
        "memuat semua calon ekstremum interior.",
        [
            "Definisi titik kritis: titik interior domain tempat f′(x) = 0 atau tempat f′(x) "
            "tidak ada",
            "Penyelesaian f′(x) = 0 untuk polinomial dan fungsi rasional sederhana",
            "Contoh titik kritis yang lahir dari ketiadaan turunan, yaitu titik sudut nilai "
            "mutlak dan titik ujung domain akar",
        ],
        "Titik kritis fungsi f adalah bilangan c di dalam domain f dengan f′(c) = 0 atau "
        "f′(c) tidak ada. Setiap ekstrem lokal interior wajib terjadi di titik kritis, "
        "tetapi tidak setiap titik kritis menghasilkan ekstrem.",
        "Pertama turunkan f dan tulis f′ dalam bentuk terfaktor, lalu selesaikan f′(x) = 0 "
        "dan catat akar realnya, kemudian periksa penyebut atau batas domain untuk menemukan "
        "titik tempat f′ tidak ada, misalnya f(x) = x³ − 3x memberi f′(x) = 3x² − 3 = "
        "3(x − 1)(x + 1) sehingga titik kritisnya x = −1 dan x = 1.",
        "Contoh: f(x) = |x − 2| mempunyai titik kritis x = 2 karena turunannya tidak ada di "
        "sana, dan titik itu memang minimum global. Latihan: daftarkan seluruh titik kritis "
        "f(x) = x³ − 3x² + 1, yang memberikan f′(x) = 3x(x − 2) sehingga titik kritisnya "
        "x = 0 dan x = 2.",
        "Pendaftaran berhenti pada penetapan calon; penetapan jenis ekstremum memakai uji "
        "turunan pertama pada Bab 2 dan uji turunan kedua pada Bab 3 buku ini, sedangkan "
        "penggolongan lengkap titik tak terturunkan menjadi milik Buku 04 Bab 12.",
        "Daftar titik kritis menjadi bahan baku Bab 2 sampai Bab 4 buku ini, dan pemeriksaan "
        "ketiadaan turunan memakai hasil Buku 04 Bab 12 tentang titik balik tajam.",
        "Hanya menyelesaikan f′(x) = 0 lalu melupakan titik tempat f′ tidak ada, sehingga "
        "minimum pada titik sudut nilai mutlak terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 definisi bilangan kritis.",
    ),
    s(
        "Syarat keberadaan nilai ekstrem pada selang tertutup",
        "Pembaca mampu menyatakan syarat teorema nilai ekstrem dan menunjukkan contoh fungsi "
        "yang gagal memenuhinya sehingga nilai ekstremnya tidak dijamin ada.",
        [
            "Pernyataan teorema nilai ekstrem: fungsi kontinu pada selang tertutup pasti "
            "mencapai maksimum dan minimum global",
            "Kegagalan syarat kekontinuan pada contoh fungsi berlubang di dalam selang "
            "tertutup",
            "Kegagalan syarat ketertutupan selang pada contoh fungsi naik monoton di selang "
            "buka",
        ],
        "Teorema nilai ekstrem menyatakan bahwa bila f kontinu pada [a, b], maka ada c dan d "
        "di [a, b] dengan f(c) ≤ f(x) ≤ f(d) untuk semua x di [a, b]. Kedua syarat, yaitu "
        "kekontinuan dan ketertutupan selang, wajib dipenuhi bersama.",
        "Pertama periksa kekontinuan f pada seluruh titik di dalam selang, lalu periksa "
        "bahwa kedua ujung selang termasuk domain, kemudian simpulkan ada tidaknya jaminan, "
        "misalnya f(x) = 1/x pada (0, 1] tidak pernah mencapai maksimum karena nilainya "
        "membesar tanpa batas saat x mendekati 0.",
        "Contoh: f(x) = x² pada [−1, 2] memenuhi kedua syarat sehingga mencapai minimum "
        "f(0) = 0 dan maksimum f(2) = 4. Latihan: tunjukkan bahwa f(x) = x pada (0, 1) tidak "
        "mencapai maksimum maupun minimum walaupun fungsinya kontinu di seluruh titiknya.",
        "Jaminan keberadaan berhenti pada pernyataan ada atau tidak ada; cara menemukan "
        "nilai itu diuraikan pada Bab 4 buku ini, sedangkan pembuktian formal teorema "
        "menjadi milik Buku 03 Bab 16.",
        "Jaminan ini menjadi dasar prosedur Bab 4 buku ini, dan bahan kekontinuannya sudah "
        "dibangun pada Buku 03 Bab 9 tentang kekontinuan satu titik.",
        "Menyimpulkan bahwa fungsi kontinu selalu mencapai ekstrem padahal selangnya "
        "terbuka, misalnya pada f(x) = x pada (0, 1).",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 teorema nilai "
        "ekstrem.",
    ),
    s(
        "Kasus batas: titik kritis yang bukan ekstremum",
        "Pembaca mampu menunjukkan bahwa sebuah titik kritis dapat sama sekali bukan "
        "ekstremum dengan memeriksa tanda turunan di kiri dan kanannya, sehingga pembaca "
        "berhenti menyamakan titik kritis dengan jawaban.",
        [
            "Contoh titik belok datar: f(x) = x³ di x = 0 dengan f′(0) = 0 tetapi fungsi "
            "tetap naik di kedua sisinya",
            "Perbandingan dua titik kritis pada satu fungsi yang salah satunya ekstrem dan "
            "yang lain bukan",
            "Kesimpulan mengapa daftar titik kritis hanya daftar calon",
        ],
        "Titik kritis yang bukan ekstrem disebut titik belok datar pada fungsi satu peubah. "
        "Pada titik itu f′ berganti dari positif ke positif atau dari negatif ke negatif, "
        "sehingga arah fungsi tidak berbalik.",
        "Pertama pilih titik kritis yang dicurigai, lalu hitung f′ pada satu nilai di kiri "
        "dan satu nilai di kanan titik itu, kemudian bandingkan tandanya, misalnya "
        "f(x) = x³ memberi f′(−0,1) = 0,03 dan f′(0,1) = 0,03 sehingga x = 0 bukan ekstrem.",
        "Contoh: f(x) = x³ − 3x mempunyai titik kritis x = −1 dan x = 1 yang keduanya "
        "ekstrem, sedangkan g(x) = x³ hanya mempunyai titik kritis x = 0 yang bukan ekstrem. "
        "Latihan: periksa apakah x = 0 pada f(x) = x⁴ merupakan ekstrem, lalu bandingkan "
        "hasilnya dengan x³.",
        "Pemeriksaan berhenti pada penetapan bukan-ekstrem; penamaan titik itu sebagai titik "
        "belok beserta analisis kecekungannya menjadi milik Buku 06 Bab 4.",
        "Hasil subbab ini menutup rangkaian Bab 1 dan menyiapkan uji yang lebih murah pada "
        "Bab 2, sementara penafsiran geometris titik belok dipinjamkan ke Buku 06 Bab 4.",
        "Menyimpulkan bahwa f′(c) = 0 pasti menghasilkan ekstrem, sehingga x³ dikira "
        "mempunyai minimum di x = 0.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 contoh bilangan "
        "kritis yang bukan ekstrem.",
    ),
    S6,
)
