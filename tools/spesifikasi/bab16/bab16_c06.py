# -*- coding: utf-8 -*-
"""bab16_c06.py — Bab 6 Buku 16: Contoh Ketakterturunan dan Keterbatasan Turunan Parsial."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Contoh Ketakterturunan dan Keterbatasan Turunan Parsial",
    "Bab ini menunjukkan fungsi yang turunan parsialnya ada tetapi tidak menjamin keterdiferensialan penuh. "
    "Keberadaan turunan parsial hanya menjamin perilaku pada arah sumbu, bukan pada segala arah.",
    "Tanpa bukti epsilon-delta dan tanpa gradien; keterdiferensialan penuh dibaca dari batas selisih dua arah, sedangkan "
    "gradien menjadi bahan Buku 17.",
    s(
        "Turunan parsial ada tetapi fungsi tak kontinu",
        "Pembaca mampu menunjukkan fungsi yang turunan parsialnya ada di satu titik meskipun fungsinya tak kontinu di "
        "titik itu.",
        [
            "Turunan parsial hanya membaca arah sumbu",
            "Ketakkontinuan pada arah lain",
            "Contoh f(x, y) = xy/(x² + y²) di titik asal",
        ],
        "Keberadaan turunan parsial hanya menyatakan perilaku fungsi pada arah sumbu x dan sumbu y. Fungsi dapat memiliki "
        "kedua turunan parsial itu tetapi tetap tak kontinu karena arah lain berperilaku berbeda.",
        "Pertama hitung kedua turunan parsial di titik yang diperiksa, lalu periksa batas pada arah lain, kemudian "
        "bandingkan, misalnya xy/(x² + y²) memiliki kedua turunan parsial nol tetapi tak kontinu.",
        "Contoh: f(x, y) = xy/(x² + y²) memiliki f_x(0, 0) = 0 dan f_y(0, 0) = 0, tetapi tak kontinu di titik asal. "
        "Latihan: periksa kedua turunan parsial x²y/(x² + y²) di titik asal.",
        "Pembahasan tidak membahas fungsi yang tak terdefinisi di seluruh kurva; pembahasan dibatasi pada satu titik "
        "bermasalah.",
        "Subbab ini memakai turunan parsial Bab 2 dan kekontinuan Bab 1.",
        "Menyimpulkan fungsi kontinu karena kedua turunan parsialnya ada.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 keterbatasan turunan "
        "parsial.",
    ),
    s(
        "Keterdiferensialan penuh dan selisih dua arah",
        "Pembaca mampu memeriksa keterdiferensialan penuh dengan batas selisih, lalu membedakannya dari keberadaan "
        "turunan parsial.",
        [
            "Selisih fungsi dikurangi pendekatan linear",
            "Batas selisih dibagi jarak menuju nol",
            "Contoh f(x, y) = x² + y² di titik asal",
        ],
        "Fungsi dua peubah terdiferensialkan penuh bila selisihnya terhadap pendekatan linear menuju nol lebih cepat "
        "daripada jaraknya. Syarat itu lebih kuat daripada keberadaan kedua turunan parsial.",
        "Pertama susun pendekatan linear di titik itu, lalu hitung selisihnya, kemudian bagi dengan jarak dan ambil "
        "batasnya, misalnya x² + y² memberi sisa yang menuju nol.",
        "Contoh: f(x, y) = x² + y² terdiferensialkan penuh di titik asal karena sisanya menuju nol lebih cepat daripada "
        "jarak. Latihan: periksa keterdiferensialan x² − y² di titik asal.",
        "Pembahasan tidak memakai notasi epsilon-delta; pemeriksaan memakai perbandingan sisa terhadap jarak.",
        "Subbab ini memakai Subbab A dan pendekatan linear Bab 7.",
        "Menganggap keterdiferensialan penuh sama dengan keberadaan turunan parsial, padahal syaratnya lebih kuat.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 keterdiferensialan penuh.",
    ),
    s(
        "Fungsi dengan satu turunan parsial tetapi tidak keduanya",
        "Pembaca mampu menunjukkan fungsi yang hanya memiliki satu turunan parsial di satu titik, lalu menjelaskan "
        "sebabnya.",
        [
            "Bentuk fungsi yang memuat akar atau nilai mutlak satu peubah",
            "Pemeriksaan kedua arah secara terpisah",
            "Contoh f(x, y) = |x| + y",
        ],
        "Fungsi dapat memiliki turunan parsial pada satu arah saja. Arah yang memuat bentuk nilai mutlak atau sudut "
        "tajam umumnya tidak memiliki turunan parsial di titik sudutnya.",
        "Pertama periksa arah x, lalu periksa arah y, kemudian simpulkan arah mana yang tidak memiliki turunan, misalnya "
        "|x| + y tidak memiliki turunan parsial terhadap x di titik asal.",
        "Contoh: f(x, y) = |x| + y memiliki ∂f/∂y = 1 di setiap titik tetapi ∂f/∂x tidak ada di titik asal. Latihan: "
        "periksa kedua turunan parsial |y| + x² di titik asal.",
        "Pembahasan tidak membahas fungsi dengan sudut pada arah miring; bentuk itu dibahas sebagai kasus lanjutan.",
        "Subbab ini memakai Subbab A dan turunan parsial yang tidak ada Bab 2.",
        "Menyimpulkan kedua turunan parsial ada karena salah satunya ada.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 satu turunan parsial.",
    ),
    s(
        "Permukaan yang tampak mulus pada gambar",
        "Pembaca mampu menjelaskan mengapa gambar permukaan dapat menyembunyikan ketakterturunan, lalu memilih alat "
        "pemeriksa yang tepat.",
        [
            "Gambar sebagai pendekatan tampilan",
            "Pemeriksaan dengan batas pada arah miring",
            "Contoh permukaan xy/(x² + y²)",
        ],
        "Gambar permukaan dapat tampak mulus meskipun fungsinya tidak kontinu di satu titik. Pemeriksaan yang tepat "
        "memakai batas pada arah miring, bukan penampakan gambar.",
        "Pertama pilih beberapa arah miring, lalu hitung batasnya, kemudian bandingkan hasilnya dengan gambar, misalnya "
        "xy/(x² + y²) memberi nilai berbeda pada dua arah.",
        "Contoh: permukaan xy/(x² + y²) tampak mulus pada gambar tetapi memberi nilai berbeda sepanjang y = x dan y = 2x. "
        "Latihan: sebutkan dua arah miring yang dapat memeriksa x²y/(x² + y²).",
        "Pembahasan tidak membahas keterbatasan resolusi gambar; pembacaan gambar selalu dibantu perhitungan batas.",
        "Subbab ini memakai Subbab A dan pembacaan gambar Bab 17 Buku 15.",
        "Menyimpulkan fungsi kontinu dari gambar yang tampak mulus.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.1 gambar dan ketakterturunan.",
    ),
    s(
        "Kasus batas: keterdiferensialan yang gagal hanya di satu titik",
        "Pembaca mampu menentukan bahwa keterdiferensialan penuh gagal hanya di satu titik, lalu menyatakan dampaknya "
        "bagi penggunaan turunan di sekitar titik itu.",
        [
            "Kegagalan terbatas pada satu titik",
            "Turunan tetap dapat dipakai di titik lain",
            "Contoh f(x, y) = x²y/(x² + y²)",
        ],
        "Kegagalan keterdiferensialan dapat terbatas pada satu titik saja. Di titik lain, turunan parsial tetap dapat "
        "dipakai selama syaratnya dipenuhi.",
        "Pertama periksa titik bermasalahnya, lalu periksa satu titik lain, kemudian simpulkan cakupan kegagalannya, "
        "misalnya x²y/(x² + y²) hanya bermasalah di titik asal.",
        "Contoh: f(x, y) = x²y/(x² + y²) tidak terdiferensialkan penuh di titik asal tetapi terdiferensialkan di titik "
        "lain, misalnya di (1, 1). Latihan: sebutkan titik bermasalah fungsi xy/(x² + y²).",
        "Pembahasan tidak membahas kegagalan pada kurva; seluruh contoh gagal hanya di satu titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian ketakterturunan.",
        "Membuang seluruh fungsi karena gagal di satu titik, padahal di titik lain turunannya tetap sah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 kegagalan di satu titik.",
    ),
)
