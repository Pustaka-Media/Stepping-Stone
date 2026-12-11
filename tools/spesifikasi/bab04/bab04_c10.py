# -*- coding: utf-8 -*-
"""bab04_c10.py — Bab 10 Buku 04: Keterdiferensialan dan Kekontinuan: Turunan Sepihak."""

from _umum import bab, s

BAB = bab(
    "Keterdiferensialan dan Kekontinuan: Turunan Sepihak",
    "Bab ini menetapkan hubungan yang tidak simetris antara dua sifat: fungsi yang terturunkan pasti kontinu, tetapi "
    "fungsi yang kontinu belum tentu terturunkan. Turunan sepihak dipakai sebagai alat untuk memeriksa batas antara "
    "kedua sifat itu.",
    s(
        "Terturunkan pada satu titik mengharuskan kontinu di titik itu",
        "Pembaca mampu membuktikan bahwa fungsi yang terturunkan di satu titik pasti kontinu di titik itu, lalu "
        "memakai akibatnya untuk menolak keterturunan.",
        [
            "Alasan: selisih nilai fungsi dapat ditulis sebagai hasil bagi dikali selisih masukan",
            "Akibat praktis: titik ketakkontinuan pasti titik ketakterturunan",
            "Contoh fungsi loncat yang tidak terturunkan di titik loncatnya",
        ],
        "Keterdiferensialan adalah sifat memiliki turunan di satu titik. Sifat itu lebih kuat daripada kekontinuan, "
        "sehingga fungsi yang tidak kontinu pasti tidak terturunkan.",
        "Pertama periksa kekontinuannya, lalu bila gagal simpulkan tidak terturunkan tanpa menghitung limit hasil "
        "bagi, misalnya fungsi loncat di x = 1 sudah cukup ditolak dari kekontinuannya.",
        "Contoh: fungsi yang bernilai 0 untuk x < 1 dan 1 untuk x ≥ 1 tidak terturunkan di x = 1 karena tidak "
        "kontinu di sana. Latihan: tolak keterturunan fungsi yang bernilai |x|/x di x = 0 lewat kekontinuannya.",
        "Pembahasan memakai akibat praktisnya tanpa pembuktian epsilon-delta; pembuktian formalnya menjadi bahan "
        "Buku 39.",
        "Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan fungsi tidak kontinu karena turunannya tidak ada, padahal arah implikasinya hanya satu arah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 keterdiferensialan "
        "dan kekontinuan.",
    ),
    s(
        "Turunan sepihak dari kiri dan dari kanan",
        "Pembaca mampu menghitung turunan sepihak dari kiri dan kanan, lalu memakai keduanya untuk memutuskan "
        "keterturunan di satu titik.",
        [
            "Definisi turunan kiri f′₋(a) dan turunan kanan f′₊(a)",
            "Syarat keterturunan: kedua nilai itu ada dan sama",
            "Contoh f(x) = |x| yang memberi −1 dan 1",
        ],
        "Turunan sepihak adalah limit hasil bagi yang hanya memakai h dari satu sisi. Fungsi terturunkan di satu titik "
        "bila kedua turunan sepihaknya ada dan nilainya sama.",
        "Pertama hitung limit dari kiri, lalu dari kanan, kemudian bandingkan hasilnya, misalnya |x| memberi −1 dan 1 "
        "di titik asal sehingga tidak terturunkan.",
        "Contoh: f(x) = |x| mempunyai turunan kiri −1 dan turunan kanan 1 di 0, sedangkan f(x) = x² mempunyai 0 dari "
        "kedua sisi. Latihan: tentukan turunan sepihak f(x) = |x − 3| di x = 3.",
        "Pembahasan tidak mengulang pengertian limit satu sisi yang sudah dibahas pada Buku 03 Bab 3; di sini limit "
        "itu dipakai pada hasil bagi.",
        "Subbab ini memakai Subbab A dan menjadi alat utama Bab 11 serta Bab 12.",
        "Menghitung kedua turunan sepihak lalu menyimpulkan terturunkan walaupun nilainya berbeda.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 turunan sepihak.",
    ),
    s(
        "Garis singgung tegak dan titik balik tajam",
        "Pembaca mampu membedakan garis singgung tegak dari titik balik tajam melalui hasil limit sepihak, lalu "
        "menjelaskan akibatnya pada keterturunan.",
        [
            "Garis singgung tegak: limit hasil bagi menuju tak hingga dari kedua sisi",
            "Titik balik tajam: kedua limit berhingga tetapi berbeda",
            "Contoh f(x) = x^{1/3} dan f(x) = |x|",
        ],
        "Garis singgung tegak terjadi ketika limit hasil bagi menuju tak hingga, sedangkan titik balik tajam terjadi "
        "ketika kedua limit berhingga tetapi berbeda. Keduanya membuat turunan tidak ada.",
        "Pertama hitung limit sepihak hasil baginya, lalu periksa apakah nilainya berhingga, kemudian tetapkan "
        "jenisnya, misalnya x^{1/3} memberi tak hingga dan |x| memberi dua nilai berhingga.",
        "Contoh: f(x) = x^{1/3} bergaris singgung tegak di 0, sedangkan f(x) = |x| bersudut tajam di 0. Latihan: "
        "tentukan jenis titik tak terturunkan f(x) = x^{2/5} di 0.",
        "Pembahasan hanya membedakan dua jenis itu; penggolongan lengkap beserta contoh tambahan dibahas pada Bab 11.",
        "Subbab ini memakai Subbab B dan menjadi bahan Bab 11.",
        "Menyebut garis singgung tegak sebagai titik balik tajam, padahal yang pertama limitnya tak hingga.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.4 garis singgung tegak.",
    ),
    s(
        "Pemeriksaan berurutan untuk ketakterturunan sebuah fungsi",
        "Pembaca mampu menjalankan pemeriksaan tiga langkah untuk memutuskan keterturunan sebuah fungsi di satu titik, "
        "lalu menuliskan kesimpulannya.",
        [
            "Langkah: kekontinuan, turunan sepihak, perbandingan nilainya",
            "Penulisan kesimpulan beserta alasannya",
            "Contoh pemeriksaan pada fungsi sepotong",
        ],
        "Pemeriksaan berurutan adalah urutan tiga langkah yang menghemat pekerjaan: kekontinuan diperiksa lebih dahulu "
        "karena kegagalannya langsung menutup persoalan.",
        "Pertama periksa kekontinuan, lalu hitung turunan sepihak bila perlu, kemudian bandingkan nilainya, misalnya "
        "fungsi sepotong yang kontinu tetapi bersudut tajam gagal di langkah kedua.",
        "Contoh: f(x) = x² untuk x < 1 dan 2x − 1 untuk x ≥ 1 kontinu di x = 1 dengan turunan sepihak 2 dan 2, "
        "sehingga terturunkan di sana. Latihan: periksa keterturunan fungsi bernilai x untuk x < 2 dan x² untuk "
        "x ≥ 2 di x = 2.",
        "Pembahasan tidak mengulang klasifikasi ketakkontinuan yang sudah dibahas pada Buku 03 Bab 9; di sini "
        "kekontinuan hanya dipakai sebagai saringan pertama.",
        "Subbab ini memakai Subbab A dan B dan menjadi alat Bab 12.",
        "Melewati pemeriksaan kekontinuan dan langsung menghitung turunan sepihak, sehingga pekerjaannya menjadi dua "
        "kali lebih panjang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.8 pemeriksaan "
        "keterturunan.",
    ),
    s(
        "Kasus batas: fungsi kontinu yang turunannya berosilasi di dekat satu titik",
        "Pembaca mampu menunjukkan fungsi yang kontinu dan terturunkan di semua titik tetapi turunannya tidak kontinu, "
        "lalu menjelaskan mengapa sifat itu tidak bertentangan.",
        [
            "Contoh fungsi dengan turunan yang berosilasi sangat cepat di dekat nol",
            "Perbedaan turunan yang ada dengan turunan yang kontinu",
            "Kesimpulan bahwa keterturunan tidak menjamin kekontinuan turunan",
        ],
        "Turunan yang berosilasi adalah turunan yang nilainya berganti cepat tanpa menuju satu nilai. Fungsi semacam "
        "itu tetap terturunkan, tetapi turunannya tidak kontinu.",
        "Pertama periksa keterturunan melalui definisi di titik itu, lalu periksa limit turunannya, kemudian bandingkan "
        "keduanya, misalnya fungsi yang memuat sin(1/x) dengan tambahan suku x² tetap terturunkan di 0.",
        "Contoh: f(x) = x² sin(1/x) untuk x ≠ 0 dan f(0) = 0 terturunkan di 0 dengan f′(0) = 0, tetapi f′ berosilasi "
        "di dekat 0. Latihan: jelaskan mengapa f′ pada contoh itu tidak kontinu di 0.",
        "Pembahasan berhenti pada satu contoh; kajian tuntas sifat turunan yang tidak kontinu menjadi bahan analisis "
        "lanjut dan tidak termasuk cakupan.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan bahwa turunan bukan fungsi yang selalu rapi.",
        "Menyimpulkan fungsi tidak terturunkan karena turunannya berosilasi, padahal nilainya di titik itu tetap ada.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 catatan turunan yang tidak kontinu.",
    ),
)
