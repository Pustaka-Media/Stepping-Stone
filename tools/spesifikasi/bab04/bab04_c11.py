# -*- coding: utf-8 -*-
"""bab04_c11.py — Bab 11 Buku 04: Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung Tegak."""

from _umum import bab, s

BAB = bab(
    "Titik Tak Terturunkan: Sudut Tajam dan Garis Singgung Tegak",
    "Bab ini mengumpulkan tiga keadaan tempat turunan tidak ada, yaitu sudut tajam, garis singgung tegak, dan "
    "ketakkontinuan. Penggolongan itu berguna karena setiap keadaan menuntut penanganan berbeda pada buku-buku "
    "sesudahnya.",
    s(
        "Sudut tajam sebagai titik dengan dua arah berbeda",
        "Pembaca mampu mengenali sudut tajam dari bentuk kurva maupun dari hasil hitungan, lalu menjelaskan akibatnya "
        "pada pemakaian turunan.",
        [
            "Ciri sudut tajam: kedua turunan sepihak berhingga tetapi berbeda",
            "Penyebab lazim: nilai mutlak atau fungsi sepotong",
            "Contoh f(x) = |x| dan f(x) = |x − 2| + 1",
        ],
        "Sudut tajam adalah titik tempat kurva berbelok mendadak sehingga arah dari kiri dan kanan berbeda. Turunan "
        "tidak ada di titik itu, walaupun fungsinya kontinu.",
        "Pertama cari titik tempat rumus berganti atau isi nilai mutlak nol, lalu hitung turunan sepihak, kemudian "
        "bandingkan hasilnya, misalnya |x| memberi −1 dan 1 di titik asal.",
        "Contoh: f(x) = |x − 2| + 1 bersudut tajam di (2, 1) dengan turunan sepihak −1 dan 1. Latihan: tentukan titik "
        "sudut tajam f(x) = |2x + 4|.",
        "Pembahasan tidak mengulang pemeriksaan berurutan yang sudah dibahas pada Bab 10 Subbab D; di sini yang "
        "ditekankan penggolongan jenisnya.",
        "Subbab ini memakai Bab 10 Subbab B dan menjadi bahan Subbab B sampai E.",
        "Menyebut sudut tajam sebagai titik belok, padahal titik belok menuntut turunan yang ada.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 titik sudut tajam.",
    ),
    s(
        "Garis singgung tegak sebagai titik dengan kemiringan tak berhingga",
        "Pembaca mampu mengenali garis singgung tegak dari hasil limit, lalu menuliskan persamaan garisnya.",
        [
            "Ciri: limit hasil bagi menuju ∞ atau −∞ dari kedua sisi",
            "Penulisan persamaan garis singgung x = a",
            "Contoh f(x) = ∛x di titik asal",
        ],
        "Garis singgung tegak adalah garis singgung yang sejajar sumbu y, sehingga kemiringannya tidak berhingga. Pada "
        "titik itu turunan tidak ada, tetapi garis singgungnya masih dapat dituliskan.",
        "Pertama hitung limit hasil bagi, lalu periksa apakah nilainya menuju tak hingga, kemudian tuliskan persamaan "
        "garisnya, misalnya ∛x memberi garis singgung x = 0 di titik asal.",
        "Contoh: f(x) = ∛x mempunyai garis singgung tegak x = 0, dan f(x) = √x mempunyai garis singgung tegak x = 0 "
        "pula pada ujung domainnya. Latihan: tentukan garis singgung tegak f(x) = x^{1/5}.",
        "Pembahasan tidak membahas garis singgung tegak pada kurva implisit; keadaan itu sudah dibahas pada Buku 07 "
        "Bab 3.",
        "Subbab ini memakai Subbab A sebagai pembanding dan menjadi bahan Subbab C.",
        "Menyimpulkan kurva tidak mempunyai garis singgung karena turunannya tidak ada, padahal garis tegaknya tetap "
        "dapat dituliskan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 garis singgung tegak.",
    ),
    s(
        "Ketakkontinuan sebagai penyebab paling dasar ketakterturunan",
        "Pembaca mampu menyimpulkan ketakterturunan dari ketakkontinuan, lalu membedakan ketiga jenis ketakkontinuan "
        "yang mungkin.",
        [
            "Loncatan, lubang, dan asimtot sebagai tiga jenis ketakkontinuan",
            "Alasan: keterturunan menuntut kekontinuan lebih dahulu",
            "Contoh fungsi loncat, 1/x, dan (x² − 1)/(x − 1)",
        ],
        "Ketakkontinuan adalah keadaan ketika nilai fungsi tidak menyatu di satu titik. Karena keterturunan menuntut "
        "kekontinuan, setiap titik ketakkontinuan pasti titik ketakterturunan.",
        "Pertama periksa limit dua sisi dan nilai fungsinya, lalu tetapkan jenis ketakkontinuannya, kemudian simpulkan "
        "ketakterturunan tanpa menghitung hasil bagi, misalnya 1/x tidak terturunkan di 0 karena tidak terdefinisi.",
        "Contoh: fungsi loncat tidak terturunkan di titik loncatnya, 1/x tidak terturunkan di 0, dan "
        "(x² − 1)/(x − 1) tidak terturunkan di x = 1. Latihan: golongkan ketakkontinuan f(x) = 1/x² di x = 0.",
        "Pembahasan tidak mengulang klasifikasi tuntas ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9; di sini "
        "klasifikasi itu dipakai sebagai alasan.",
        "Subbab ini memakai Bab 10 Subbab A dan Buku 03 Bab 9.",
        "Menyimpulkan fungsi terturunkan di titik yang hanya mempunyai limit sepihak, padahal kekontinuan menuntut "
        "kedua sisinya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.4 ketakkontinuan dan ketakterturunan.",
    ),
    s(
        "Pemeriksaan berurutan untuk ketakterturunan sebuah fungsi",
        "Pembaca mampu menjalankan pemeriksaan tiga langkah yang menghasilkan golongan titik tak terturunkan beserta "
        "alasannya.",
        [
            "Langkah: kekontinuan, kemiringan sepihak, jenis titik",
            "Penulisan kesimpulan yang menyebut golongannya",
            "Contoh pemeriksaan menyeluruh pada satu fungsi sepotong",
        ],
        "Pemeriksaan berurutan adalah urutan tiga langkah yang menghasilkan kesimpulan bergolongan. Urutan itu "
        "memastikan alasannya selalu disebut, bukan hanya hasilnya.",
        "Pertama periksa kekontinuan, lalu hitung kemiringan sepihak bila kontinu, kemudian tetapkan golongannya, "
        "misalnya fungsi sepotong yang kontinu tetapi bersudut tajam digolongkan sudut tajam.",
        "Contoh: f(x) = x + |x| tidak terturunkan di 0 karena kemiringan sepihaknya 0 dan 2, sehingga digolongkan "
        "sudut tajam. Latihan: periksa f(x) = x|x| di titik asal dan tentukan golongannya.",
        "Pembahasan berbatas pada tiga golongan yang dibahas pada bab ini; keadaan turunan yang berosilasi sudah "
        "disinggung pada Bab 10 Subbab E.",
        "Subbab ini memakai Subbab A sampai C dan menjadi alat Bab 18.",
        "Melaporkan titik tak terturunkan tanpa golongannya, sehingga pembaca tidak tahu penanganan yang tepat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 penggolongan titik tak "
        "terturunkan.",
    ),
    s(
        "Kasus batas: titik tak terturunkan pada fungsi yang tetap dipakai pada buku lain",
        "Pembaca mampu menjelaskan akibat titik tak terturunkan pada alat buku lain, lalu menyebutkan pemeriksaan yang "
        "perlu dilakukan sebelum alat itu dipakai.",
        [
            "Akibat pada pencarian titik kritis dan uji turunan",
            "Akibat pada hampiran linear dan garis singgung",
            "Pemeriksaan awal yang mencegah pemakaian alat yang tidak sah",
        ],
        "Titik tak terturunkan membatasi pemakaian alat yang menuntut turunan. Karena itu alat semacam uji turunan "
        "pertama dan hampiran linear hanya boleh dipakai setelah titik itu diperiksa tersendiri.",
        "Pertama tandai semua titik tak terturunkan pada domain, lalu periksa apakah alat yang akan dipakai menuntut "
        "turunan di titik itu, kemudian tangani titik itu secara terpisah, misalnya |x| di 0 menuntut pemeriksaan "
        "manual sebagai titik minimum.",
        "Contoh: titik kritis fungsi |x| di 0 tidak dapat ditemukan melalui f′ = 0, sehingga harus dicatat sebagai titik "
        "tak terturunkan yang tetap menjadi calon ekstrem. Latihan: sebutkan dua alat yang tidak dapat dipakai di "
        "titik sudut tajam.",
        "Pembahasan berhenti pada pengaruhnya; penanganan tuntasnya menjadi isi Buku 05 dan Buku 06 dan tidak diulang "
        "di sini.",
        "Subbab ini menutup Bab 11 dan menjadi bekal Bab 19.",
        "Mencari titik kritis hanya melalui f′ = 0, sehingga titik tak terturunkan yang menjadi ekstrem sering "
        "terlewat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 titik tak terturunkan sebagai calon "
        "ekstrem.",
    ),
)
