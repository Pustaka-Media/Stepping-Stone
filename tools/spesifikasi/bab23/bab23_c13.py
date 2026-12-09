# -*- coding: utf-8 -*-
"""bab23_c13.py — Bab 13 Buku 23: Aplikasi Divergensi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 penerapan divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 penerapan divergensi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Divergence in Practice*."

BAB = bab(
    "Aplikasi Divergensi: Pembacaan Kebocoran dan Penyebaran",
    "Bab ini memakai divergensi untuk membaca kebocoran, sumber, dan penyebaran pada medan nyata.",
    "Tanpa perhitungan laju aliran total; laju total memerlukan integral permukaan pada Buku 27.",
    s(
        "Membaca kebocoran pada medan aliran",
        "Pembaca mampu menunjuk titik kebocoran, lalu menjelaskan tandanya.",
        ["Titik dengan divergensi besar", "Tanda positif sebagai kebocoran keluar", "Contoh aliran pada pipa bocor"],
        "Titik kebocoran pada medan aliran ditandai divergensi positif yang besar. Sebaliknya, titik penyerapan ditandai "
        "divergensi negatif.",
        "Pertama hitung divergensi medannya, lalu cari titik dengan nilai terbesar, kemudian tafsirkan tandanya, misalnya aliran "
        "pada pipa bocor.",
        "Contoh: medan F = ⟨2x, 0⟩ berdivergensi 2 sehingga setiap titik dianggap bocor merata. Latihan: hitung divergensi "
        "F = ⟨3x, y⟩.",
        "Pembahasan tidak membahas laju kebocoran per satuan waktu; yang dibaca hanya kerapatan sumbernya.",
        "Subbab ini memakai divergensi Bab 2 dan tafsir sumber Bab 3.",
        "Menafsirkan divergensi negatif sebagai kebocoran keluar, padahal arahnya masuk.",
        S1,
    ),
    s(
        "Penyebaran pada medan radial",
        "Pembaca mampu mengukur penyebaran radial, lalu membandingkan dua medan berbeda.",
        ["Divergensi radial tetap 2 atau 3", "Penambahan pangkat mengubah penyebaran", "Contoh F = ⟨2x, 2y⟩"],
        "Medan radial berpangkat satu menyebar merata dengan divergensi tetap. Menambah pangkat membuat penyebarannya bergantung "
        "jarak.",
        "Pertama hitung divergensinya, lalu periksa ketergantungannya pada jarak, kemudian bandingkan dua medan, misalnya "
        "F = ⟨2x, 2y⟩.",
        "Contoh: F = ⟨2x, 2y⟩ berdivergensi 4 sehingga menyebar dua kali lebih kuat daripada medan ⟨x, y⟩. Latihan: hitung "
        "divergensi F = ⟨2x, 2y, 2z⟩.",
        "Pembahasan tidak membahas penyebaran pada medan yang tidak bersimetri radial; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 4.",
        "Menganggap penyebaran bergantung jarak pada medan radial berpangkat satu, padahal nilainya tetap.",
        S2,
    ),
    s(
        "Kebocoran pada medan dengan divergensi bergantung posisi",
        "Pembaca mampu menemukan wilayah kebocoran, lalu menggambarkannya sebagai peta sumber.",
        ["Wilayah dengan divergensi positif", "Peta sumber dan serapan", "Contoh F = ⟨x², y², 0⟩"],
        "Medan dengan divergensi bergantung posisi memiliki wilayah sumber dan wilayah serapan yang terpisah. Peta sumbernya "
        "digambar dengan menandai tanda divergensi pada setiap wilayah.",
        "Pertama hitung rumus divergensinya, lalu tentukan tanda pada tiap wilayah, kemudian gambar peta sumbernya, misalnya "
        "F = ⟨x², y², 0⟩.",
        "Contoh: F = ⟨x², y², 0⟩ berdivergensi 2x + 2y sehingga wilayah sumber berada pada x + y > 0. Latihan: gambar peta sumber "
        "F = ⟨x², 0, 0⟩.",
        "Pembahasan tidak membahas peta sumber berskala; peta hanya menunjukkan tanda, bukan besar.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 3.",
        "Menandai seluruh medan sebagai sumber karena diuji pada satu kuadran saja.",
        S3,
    ),
    s(
        "Pemeriksaan model aliran dengan divergensi",
        "Pembaca mampu memeriksa model aliran, lalu menolak model yang bertentangan dengan data kebocoran.",
        ["Model tak termampatkan pada aliran tertutup", "Ketidaksesuaian dengan data", "Contoh model F = ⟨−y, x, 0⟩"],
        "Model aliran tertutup seharusnya berdivergensi nol. Bila model memberi divergensi bukan nol, model itu bertentangan "
        "dengan data dan perlu diganti.",
        "Pertama hitung divergensi modelnya, lalu bandingkan dengan sifat aliran yang diamati, kemudian putuskan kesesuaiannya, "
        "misalnya F = ⟨−y, x, 0⟩.",
        "Contoh: F = ⟨−y, x, 0⟩ berdivergensi nol sehingga sesuai untuk aliran tertutup. Latihan: periksa model F = ⟨x, −y, 0⟩.",
        "Pembahasan tidak membahas pencocokan model dengan data lapangan; contoh memakai data yang sudah disederhanakan.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Menerima model berdivergensi bukan nol untuk aliran yang seharusnya tertutup.",
        S1,
    ),
    s(
        "Kasus batas: divergensi nol yang menyembunyikan kebocoran",
        "Pembaca mampu menjelaskan kebocoran yang tidak terlihat, lalu memakai pengamatan pada skala lebih kecil.",
        ["Sumber dan serapan yang seimbang", "Divergensi nol secara menyeluruh", "Contoh F = ⟨x, −y, 0⟩"],
        "Sebagian medan memiliki sumber dan serapan yang seimbang sehingga divergensinya nol meskipun ada kebocoran lokal. "
        "Kebocoran itu hanya terlihat pada skala kecil atau melalui pengamatan langsung.",
        "Pertama hitung divergensinya, lalu periksa kesetimbangan lokalnya, kemudian gunakan pengamatan skala kecil, misalnya "
        "F = ⟨x, −y, 0⟩.",
        "Contoh: F = ⟨x, −y, 0⟩ berdivergensi nol karena sumber pada arah x diimbangi serapan pada arah y. Latihan: periksa "
        "F = ⟨2x, −2y, 0⟩.",
        "Pembahasan tidak membahas medan dengan kebocoran berskala sangat kecil; contoh memakai skala medan itu sendiri.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi divergensi.",
        "Menyimpulkan tidak ada kebocoran hanya karena divergensi totalnya nol.",
        S2,
    ),
)
