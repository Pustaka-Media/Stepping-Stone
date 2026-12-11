# -*- coding: utf-8 -*-
"""bab16_c01.py — Bab 1 Buku 16: Batas, Kekontinuan, dan Keteraturan Fungsi Dua Peubah."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Batas, Kekontinuan, dan Keteraturan Fungsi Dua Peubah",
    "Bab ini menguji batas dan kekontinuan fungsi dua peubah. Pendekatan dua jalur dipakai untuk menolak klaim batas, "
    "sedangkan penerimaan batas memerlukan estimasi yang berlaku pada seluruh jalur pendekatan.",
    "Tanpa bukti epsilon-delta secara formal dan tanpa turunan parsial; pembuktian keberadaan batas memakai pembatas "
    "radial yang berlaku seragam terhadap sudut.",
    s(
        "Batas fungsi dua peubah dan arti pendekatan",
        "Pembaca mampu menjelaskan arti batas fungsi dua peubah di satu titik, lalu membedakannya dari batas fungsi satu "
        "peubah.",
        [
            "Pendekatan dari segala arah pada bidang",
            "Nilai batas tidak bergantung pada jalur",
            "Contoh batas (x² − y²)/(x² + y²) di titik asal",
        ],
        "Batas fungsi dua peubah di satu titik adalah nilai yang didekati fungsi itu ketika titik masukannya mendekati "
        "titik tersebut dari segala arah. Nilai batas harus sama untuk seluruh jalur pendekatan.",
        "Pertama tetapkan titik yang didekati, lalu periksa nilai fungsi pada beberapa jalur, kemudian simpulkan hanya "
        "bila seluruh jalur memberi nilai sama, misalnya jalur sumbu x dan sumbu y pada (x² − y²)/(x² + y²) memberi 1 "
        "dan −1.",
        "Contoh: f(x, y) = (x² − y²)/(x² + y²) menuju 1 sepanjang sumbu x dan −1 sepanjang sumbu y di titik asal, "
        "sehingga batasnya tidak ada. Latihan: periksa batas (x² − y²)/(x² + y²) sepanjang jalur y = x.",
        "Pembahasan tidak memakai definisi epsilon-delta secara penuh; definisi itu hanya disebut sebagai dasar "
        "penerimaan batas.",
        "Subbab ini memakai domain Bab 4 Buku 15 dan batas fungsi satu peubah Buku 01 Bab 12.",
        "Menyimpulkan batas dari satu jalur saja, padahal jalur lain dapat memberi nilai berbeda.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 batas fungsi dua peubah.",
    ),
    s(
        "Menolak klaim batas dengan dua jalur",
        "Pembaca mampu menolak klaim batas dengan menyusun dua jalur yang memberi nilai berbeda, lalu menuliskan "
        "kesimpulannya.",
        [
            "Pemilihan dua jalur sederhana",
            "Dua nilai berbeda sebagai penolakan",
            "Contoh xy/(x² + y²) sepanjang y = x dan y = 2x",
        ],
        "Klaim bahwa batas bernilai tertentu ditolak dengan menemukan dua jalur yang memberi nilai berbeda. Dua jalur "
        "sudah cukup, karena satu jalur menyimpang membatalkan nilai batas.",
        "Pertama pilih dua jalur sederhana, lalu hitung nilai fungsi sepanjang masing-masing, kemudian bandingkan, "
        "misalnya xy/(x² + y²) memberi 1/2 sepanjang y = x dan 2/5 sepanjang y = 2x.",
        "Contoh: f(x, y) = xy/(x² + y²) menuju 1/2 sepanjang y = x dan 2/5 sepanjang y = 2x, sehingga batasnya tidak ada. "
        "Latihan: tolak batas x²/(x² + y²) di titik asal dengan dua jalur.",
        "Pembahasan tidak membahas jalur spiral; jalur lurus dan parabola sudah cukup untuk seluruh contoh penolakan.",
        "Subbab ini memakai Subbab A dan substitusi Bab 2 Buku 15.",
        "Memakai dua jalur yang sebenarnya sama, sehingga kedua nilai pasti sama dan penolakan gagal.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 jalur pendekatan.",
    ),
    s(
        "Menerima batas dengan pembatas radial",
        "Pembaca mampu menerima batas dengan pembatas radial yang berlaku seragam terhadap sudut, lalu menuliskan "
        "alasannya.",
        [
            "Penggunaan koordinat kutub x = r cos θ dan y = r sin θ",
            "Pembatas yang tidak bergantung pada θ",
            "Contoh batas x³/(x² + y²) di titik asal",
        ],
        "Batas diterima bila fungsi dapat dibatasi oleh besaran yang menuju nol dan batas itu berlaku untuk semua sudut. "
        "Pembatas yang masih memuat θ belum cukup, karena nilainya dapat berbeda menurut arah.",
        "Pertama ubah ke koordinat kutub, lalu cari pembatas yang hanya bergantung pada r, kemudian tunjukkan pembatas "
        "itu menuju nol, misalnya x³/(x² + y²) dibatasi oleh r.",
        "Contoh: f(x, y) = x³/(x² + y²) memenuhi |f| ≤ r karena |cos³θ| ≤ 1, sehingga batasnya di titik asal 0. Latihan: "
        "tunjukkan batas x²y/(x² + y²) di titik asal bernilai 0.",
        "Pembahasan tidak membahas bukti epsilon-delta; pembatas radial dipakai sebagai bukti praktis yang berlaku "
        "seragam.",
        "Subbab ini memakai Subbab A dan koordinat kutub Buku 07.",
        "Menerima batas dari pembatas yang masih memuat θ, padahal pembatas itu belum tentu berlaku seragam.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 batas melalui koordinat "
        "kutub.",
    ),
    s(
        "Kekontinuan fungsi dua peubah",
        "Pembaca mampu memeriksa kekontinuan fungsi dua peubah di satu titik, lalu menentukan jenis ketakkontinuan yang "
        "muncul.",
        [
            "Syarat kekontinuan: nilai, batas, dan kesamaannya",
            "Ketakkontinuan karena batas tidak ada",
            "Contoh f(x, y) = xy/(x² + y²) di titik asal",
        ],
        "Fungsi dua peubah kontinu di satu titik bila nilainya terdefinisi, batasnya ada, dan keduanya sama. Bila salah "
        "satu syarat gagal, fungsi itu tak kontinu di titik tersebut.",
        "Pertama periksa apakah nilainya terdefinisi, lalu periksa batasnya, kemudian bandingkan keduanya, misalnya "
        "xy/(x² + y²) tak terdefinisi di titik asal sehingga tak kontinu.",
        "Contoh: f(x, y) = xy/(x² + y²) tak kontinu di titik asal karena nilainya tak terdefinisi dan batasnya tidak ada. "
        "Latihan: periksa kekontinuan x³/(x² + y²) di titik asal bila nilainya ditetapkan 0.",
        "Pembahasan tidak membahas kekontinuan seragam; pembahasan dibatasi pada kekontinuan di satu titik dan pada "
        "daerah.",
        "Subbab ini memakai Subbab A sampai C dan kekontinuan fungsi satu peubah Buku 01 Bab 12.",
        "Memeriksa nilai fungsi saja lalu menyimpulkan kontinu, padahal batasnya belum diperiksa.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 kekontinuan fungsi dua peubah.",
    ),
    s(
        "Kekontinuan pada daerah dan penutupan celah",
        "Pembaca mampu menentukan daerah kekontinuan sebuah fungsi dua peubah, lalu menjelaskan cara menutup celah "
        "ketakkontinuan.",
        [
            "Daerah kekontinuan sebagai domain tanpa titik bermasalah",
            "Penetapan nilai di titik celah agar kontinu",
            "Contoh penutupan celah x³/(x² + y²) di titik asal",
        ],
        "Fungsi dua peubah umumnya kontinu pada seluruh domainnya kecuali titik atau kurva bermasalah. Celah "
        "ketakkontinuan dapat ditutup dengan menetapkan nilai di titik itu sebesar batasnya.",
        "Pertama tentukan titik bermasalahnya, lalu hitung batas di titik itu, kemudian tetapkan nilainya sama dengan "
        "batas, misalnya x³/(x² + y²) ditetapkan 0 di titik asal.",
        "Contoh: f(x, y) = x³/(x² + y²) kontinu pada bidang kecuali titik asal, dan celahnya tertutup bila nilainya "
        "ditetapkan 0 di titik asal. Latihan: tentukan daerah kekontinuan (x − y)/(x + y).",
        "Pembahasan tidak membahas perluasan kontinu pada kurva; seluruh celah yang ditutup berupa satu titik.",
        "Subbab ini memakai Subbab D dan domain fungsi dua peubah Bab 4 Buku 15.",
        "Menetapkan nilai sembarang di titik celah tanpa menghitung batasnya lebih dahulu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 perluasan kontinu.",
    ),
    s(
        "Kasus batas: batas bergantung arah dan batas tak hingga",
        "Pembaca mampu membedakan batas yang bergantung arah dari batas tak hingga, lalu menyatakan kesimpulan yang "
        "tepat untuk keduanya.",
        [
            "Batas bergantung arah sebagai batas yang tidak ada",
            "Batas tak hingga sebagai nilai yang membesar tanpa batas",
            "Contoh (x² + y²)/(x² + y²) dan 1/(x² + y²)",
        ],
        "Batas yang nilainya berbeda menurut arah disebut tidak ada, sedangkan batas yang membesar tanpa batas disebut "
        "tak hingga. Keduanya bukan bilangan, sehingga tidak dapat dipakai menghitung kekontinuan.",
        "Pertama periksa nilai sepanjang dua jalur, lalu periksa apakah nilainya membesar tanpa batas, kemudian "
        "simpulkan, misalnya 1/(x² + y²) menuju tak hingga di titik asal.",
        "Contoh: f(x, y) = 1/(x² + y²) menuju tak hingga di titik asal dan tak kontinu di sana, sedangkan "
        "y²/(x² + y²) bergantung arah. Latihan: tentukan batas x/(x² + y²) di titik asal sepanjang sumbu x.",
        "Pembahasan tidak membahas batas tak hingga bernilai negatif; seluruh contoh memakai nilai positif.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian batas serta kekontinuan.",
        "Menuliskan batas tak hingga sebagai bilangan besar tertentu, padahal nilainya tidak berhingga.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 kasus batas tak hingga.",
    ),
)
