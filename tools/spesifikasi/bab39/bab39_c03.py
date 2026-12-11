# -*- coding: utf-8 -*-
"""bab39_c03.py — Bab 3 Buku 39: Logika Limit Epsilon-Delta: Definisi dan Keabsahannya."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §4.1 definisi limit."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §4.2 logika limit."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Epsilon-Delta*, urutan kuantor pada definisi limit."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 definisi limit secara formal."

BAB = bab(
    "Logika Limit Epsilon-Delta: Definisi dan Keabsahannya",
    "Bab ini merapikan logika definisi limit epsilon-delta, mulai dari urutan kuantor sampai penulisan penolakannya, agar setiap "
    "bukti limit berdiri di atas dasar yang sama.",
    "Pembahasan dibatasi pada logika definisi dan penolakannya. Teorema limit dibuktikan pada bab-bab berikutnya, bukan di sini.",
    s(
        "Urutan kuantor pada definisi",
        "Pembaca mampu menjelaskan urutan kuantor pada definisi limit dan akibatnya.",
        ["Untuk setiap epsilon", "Ada delta", "Ketergantungan delta pada epsilon"],
        "Definisi limit menuntut bahwa untuk setiap epsilon positif ada delta positif sedemikian rupa sehingga setiap titik dekat "
        "titik limit dengan jarak kurang dari delta memberi nilai fungsi dekat nilai limit dengan jarak kurang dari epsilon.",
        "Tulis urutan kuantornya, tandai peubah yang boleh bergantung pada peubah lain, lalu periksa ketergantungannya.",
        "Contoh: pada fungsi linear, delta dapat dipilih sebesar epsilon dibagi kemiringannya. Latihan: tentukan ketergantungan "
        "delta pada epsilon untuk fungsi kuadrat di titik satu.",
        "Pembahasan tidak mengulang definisi limit secara informal; definisi formalnya yang dipakai.",
        "Subbab ini melanjutkan bahan bukti Bab 2 dan menjadi dasar seluruh bab.",
        "Membalik urutan kuantor sehingga delta dipilih lebih dahulu daripada epsilon.",
        S3,
    ),
    s(
        "Keabsahan pemilihan delta",
        "Pembaca mampu menyusun pemilihan delta yang sah beserta pemeriksaannya.",
        ["Pilihan bergantung epsilon", "Batas atas ekspresi", "Pemeriksaan akhir"],
        "Pemilihan delta dinyatakan sah bila ekspresi yang hendak dibatasi memang lebih kecil daripada epsilon untuk semua titik "
        "yang memenuhi syarat jaraknya.",
        "Taksir ekspresinya, pilih delta yang membuat taksirannya lebih kecil daripada epsilon, lalu periksa untuk semua titik.",
        "Contoh: untuk fungsi dengan nilai mutlak, memilih delta sebesar epsilon bekerja langsung. Latihan: pilih delta untuk "
        "fungsi yang ekspresinya memuat kuadrat jarak.",
        "Pembahasan tidak membahas pemilihan delta yang bergantung pada titik selain titik limit; kasus itu ditandai sebagai "
        "batas.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan utama bab.",
        "Memilih delta yang memenuhi satu titik saja, bukan semua titik di dalam lingkungannya.",
        S1,
    ),
    s(
        "Menuliskan penolakan definisi",
        "Pembaca mampu menuliskan penolakan definisi limit dengan benar.",
        ["Penukaran kuantor", "Adanya epsilon", "Semua delta gagal"],
        "Penolakan definisi menukar urutan kuantornya: ada epsilon positif sehingga untuk setiap delta positif terdapat titik dekat "
        "titik limit yang nilainya tetap jauh dari nilai limit.",
        "Tukar kuantornya satu per satu, periksa hasilnya, lalu susun contoh yang memenuhi penolakan itu.",
        "Contoh: fungsi yang melompat di satu titik menolak definisi limit karena ada epsilon yang tidak dapat dipenuhi. Latihan: "
        "tuliskan penolakan untuk kekontinuan di satu titik.",
        "Pembahasan tidak membahas penolakan untuk limit di tak hingga; limit berhingga dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat bukti tak langsung.",
        "Menegasikan hanya bagian akhir definisi tanpa menukar urutan kuantornya.",
        S2,
    ),
    s(
        "Kekeliruan epsilon yang tetap",
        "Pembaca mampu mengenali kekeliruan memakai satu epsilon untuk semua keadaan.",
        ["Epsilon sebarang", "Bukan epsilon terkecil", "Pemeriksaan logika"],
        "Definisi menuntut berlakunya pernyataan untuk setiap epsilon positif, bukan untuk satu nilai tertentu. Memakai satu "
        "epsilon tetap membuat buktinya tidak sah meskipun hasilnya benar.",
        "Periksa apakah epsilon dinyatakan sebarang, telusuri pemakaiannya, lalu pastikan tidak ada nilai khusus yang disisipkan.",
        "Contoh: bukti yang memulai dengan mengambil epsilon sama dengan satu hanya membuktikan satu kasus. Latihan: perbaiki bukti "
        "semacam itu untuk fungsi linear.",
        "Pembahasan tidak membahas pemilihan epsilon terkecil; epsilon sebarang dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi kendali logika.",
        "Mengganti epsilon sebarang dengan nilai tertentu di tengah bukti.",
        S4,
    ),
    s(
        "Hubungan limit dan kekontinuan",
        "Pembaca mampu menjelaskan hubungan definisi limit dengan kekontinuan.",
        ["Nilai fungsi di titik", "Limit sama dengan nilai", "Prasyarat"],
        "Kekontinuan di satu titik menuntut limit di titik itu ada dan nilainya sama dengan nilai fungsi di titik tersebut. Karena "
        "itu definisi limit menjadi prasyarat bagi definisi kekontinuan.",
        "Tulis definisi limitnya, tambahkan syarat nilai fungsinya, lalu simpulkan definisi kekontinuannya.",
        "Contoh: fungsi yang limitnya ada tetapi nilainya berbeda di titik itu tidak kontinu di titik tersebut. Latihan: tentukan "
        "apakah fungsi yang tidak terdefinisi di satu titik dapat kontinu di titik itu.",
        "Pembahasan tidak membahas kekontinuan pada selang; kekontinuan di satu titik dipakai.",
        "Subbab ini menutup Bab 3 dan menyambung ke supremum Bab 4.",
        "Menganggap adanya limit sudah cukup untuk kekontinuan tanpa memeriksa nilai fungsinya.",
        S3,
    ),
)
