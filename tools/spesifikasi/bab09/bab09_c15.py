# -*- coding: utf-8 -*-
"""bab09_c15.py — Bab 15 Buku 09: Substitusi Linear sebagai Jembatan ke Buku 11."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi Linear sebagai Jembatan ke Buku 11",
    "Bab ini memperkenalkan peubah bantu pada bentuk yang paling aman, yaitu argumen linear. Polanya sama dengan "
    "teknik penuh pada Buku 11, tetapi batasnya dijaga agar tidak mendahului buku itu.",
    s(
        "Pola argumen linear: membagi dengan turunan argumen",
        "Pembaca mampu mengintegrasikan f(ax + b) dengan membagi hasilnya dengan a, lalu memeriksa hasilnya.",
        [
            "Aturan pembagi a berasal dari turunan ax + b",
            "Berlaku untuk pangkat, eksponensial, dan trigonometri",
            "Contoh ∫(3x + 1)⁴ dx dan ∫e^{2x − 1} dx",
        ],
        "Argumen linear memiliki turunan berupa konstanta, sehingga antiturunan fungsi luarnya cukup dibagi dengan "
        "konstanta itu. Pola ini berlaku seragam untuk banyak keluarga fungsi.",
        "Pertama tandai a pada argumen, lalu integrasikan fungsi luarnya, kemudian bagi dengan a, misalnya (3x + 1)⁴ "
        "menghasilkan (3x + 1)⁵/15.",
        "Contoh: ∫(3x + 1)⁴ dx = (3x + 1)⁵/15 + C, dan ∫e^{2x − 1} dx = e^{2x − 1}/2 + C. Latihan: hitung "
        "∫cos(4x + 1) dx.",
        "Pembahasan hanya berlaku untuk argumen linear; argumen kuadrat atau hasil kali diserahkan ke Buku 11 Bab 1.",
        "Subbab ini memakai Bab 6 Subbab D dan menjadi dasar Subbab B.",
        "Membagi dengan konstanta geser alih-alih koefisien peubah, sehingga hasilnya salah walaupun bentuknya mirip.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 pola argumen linear.",
    ),
    s(
        "Substitusi linear dalam penulisan u = ax + b",
        "Pembaca mampu menjalankan substitusi linear secara formal dengan menuliskan du, lalu mengembalikan hasil ke x.",
        [
            "Langkah: tetapkan u, hitung du, ganti, integrasikan, kembalikan",
            "Pemeriksaan bahwa tidak ada x yang tertinggal",
            "Contoh ∫2x(x² + 1)³ dx secara formal",
        ],
        "Substitusi linear menuliskan ulang integran dalam peubah bantu. Langkahnya baku, dan pemeriksaan terpenting "
        "adalah memastikan tidak ada peubah asal yang tertinggal.",
        "Pertama tetapkan u dan hitung du, lalu ganti seluruh integran, kemudian integrasikan dan kembalikan ke x, "
        "misalnya u = x² + 1 pada 2x(x² + 1)³.",
        "Contoh: ∫2x(x² + 1)³ dx = (x² + 1)⁴/4 + C. Latihan: kerjakan ∫3x²(x³ − 2)⁵ dx dengan langkah yang sama.",
        "Pembahasan tidak membahas substitusi yang memerlukan penyesuaian faktor peubah; bentuk itu dibahas pada "
        "Buku 11 Bab 1.",
        "Subbab ini memakai Subbab A dan menjadi pratinjau teknik penuh.",
        "Mengganti peubah tanpa mengganti diferensialnya, sehingga dx tertinggal dan hasilnya tidak sah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 substitusi linear.",
    ),
    s(
        "Mengenali bentuk yang belum siap disubstitusi",
        "Pembaca mampu menentukan kapan substitusi linear cukup dan kapan sebuah bentuk harus disederhanakan lebih "
        "dahulu.",
        [
            "Tanda bahwa bentuk belum siap: peubah tersisa di luar bentuk baku",
            "Penyederhanaan sebagai langkah pendahuluan",
            "Contoh x(x + 1)⁴ yang memerlukan penulisan ulang",
        ],
        "Substitusi linear hanya berhasil bila seluruh integran dapat ditulis dalam peubah bantu. Bila masih ada "
        "peubah asal yang tidak dapat dinyatakan, bentuknya perlu disederhanakan lebih dahulu.",
        "Pertama periksa apakah semua x dapat dinyatakan dengan u, lalu sederhanakan bila tidak, kemudian "
        "integrasikan, misalnya x(x + 1)⁴ ditulis dengan u − 1.",
        "Contoh: x(x + 1)⁴ ditulis (u − 1)u⁴ dengan u = x + 1 sehingga dapat diintegrasikan suku demi suku. Latihan: "
        "tentukan langkah pertama untuk x²(x + 2)³.",
        "Pembahasan tidak membahas penyelesaian lengkap bentuk semacam itu; penyelesaiannya memerlukan integrasi "
        "parsial pada Buku 11 Bab 3.",
        "Subbab ini memakai Subbab B dan menjadi batas kejujuran bab ini.",
        "Memaksa substitusi pada bentuk yang belum siap, lalu menyisakan x di dalam integral tanpa penjelasan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 kesiapan bentuk substitusi.",
    ),
    s(
        "Memilih antara pengalian keluar dan substitusi",
        "Pembaca mampu membandingkan biaya dua jalan pada satu soal, lalu memilih yang lebih murah beserta alasannya.",
        [
            "Pengalian keluar cocok untuk pangkat rendah",
            "Substitusi cocok untuk pangkat tinggi",
            "Contoh (x + 1)² dan (x + 1)^{12}",
        ],
        "Pilihan antara pengalian keluar dan substitusi bergantung pada derajat pangkat. Derajat rendah lebih murah "
        "dikalikan keluar, sedangkan derajat tinggi lebih murah disubstitusi.",
        "Pertama perkirakan panjang kedua jalan, lalu pilih yang lebih pendek, kemudian periksa hasilnya, misalnya "
        "(x + 1)^{12} jelas lebih murah disubstitusi.",
        "Contoh: (x + 1)² cukup dikalikan keluar, sedangkan (x + 1)^{12} memakai substitusi. Latihan: pilih jalan "
        "untuk (2x − 1)⁶.",
        "Pembahasan tidak memberi patokan angka pasti; batas pilihan bergantung pada bentuk dan kebiasaan pengerjanya.",
        "Subbab ini memakai Bab 14 Subbab B dan menjadi latihan keputusan.",
        "Mengalikan keluar pangkat dua belas karena terbiasa, sehingga pekerjaan berlangsung sangat panjang.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.5 perbandingan cara.",
    ),
    s(
        "Pemeriksaan hasil substitusi melalui penurunan berantai",
        "Pembaca mampu memeriksa hasil substitusi dengan menurunkannya melalui aturan rantai, lalu menunjukkan "
        "kesesuaiannya dengan integran.",
        [
            "Aturan rantai pada hasil substitusi",
            "Munculnya kembali turunan argumen sebagai pengali",
            "Contoh pemeriksaan (3x + 1)⁵/15",
        ],
        "Hasil substitusi selalu dapat diperiksa dengan aturan rantai, karena substitusi adalah kebalikan aturan itu. "
        "Pemeriksaan menampakkan kembali faktor turunan argumen.",
        "Pertama turunkan hasil dengan aturan rantai, lalu sederhanakan, kemudian bandingkan dengan integran, misalnya "
        "(3x + 1)⁵/15 memberi (3x + 1)⁴.",
        "Contoh: (3x + 1)⁵/15 diturunkan menjadi (3x + 1)⁴ sehingga lulus pemeriksaan. Latihan: periksa hasil "
        "∫e^{2x−1} dx = e^{2x−1}/2 + C.",
        "Pembahasan tidak menurunkan aturan rantai lagi; aturan itu sudah dibahas pada Buku 04 Bab 3.",
        "Subbab ini memakai Subbab A dan menutup rangkaian pemeriksaan.",
        "Memeriksa hasil tanpa aturan rantai, sehingga faktor turunan argumen tidak ikut diperiksa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.5 pemeriksaan hasil "
        "substitusi.",
    ),
    s(
        "Kasus batas: substitusi yang mengubah batas domain",
        "Pembaca mampu menemukan substitusi yang mempersempit domain, lalu memutuskan apakah hasilnya tetap sah.",
        [
            "Contoh substitusi yang menuntut syarat tambahan",
            "Perubahan domain pada bentuk akar",
            "Keputusan: catat syarat atau pilih jalan lain",
        ],
        "Sebagian substitusi menuntut syarat tambahan agar dapat dibalik. Syarat itu mempersempit domain, sehingga "
        "hasilnya tidak berlaku di seluruh domain asli.",
        "Pertama tentukan syarat pembalikan, lalu bandingkan domain asli dengan domain hasil, kemudian catat batasnya, "
        "misalnya substitusi pada bentuk akar menuntut nilai tak negatif.",
        "Contoh: substitusi u = x² menuntut pemilihan tanda akar ketika dikembalikan ke x, sehingga hasilnya hanya sah "
        "pada salah satu selang. Latihan: tentukan syarat pada u = √x.",
        "Pembahasan tidak membahas pembalikan substitusi trigonometri; hal itu menjadi bahan Buku 11 Bab 8.",
        "Subbab ini menutup Bab 15 dan menegaskan batas teknik yang dipakai.",
        "Membalik substitusi tanpa memeriksa tanda, sehingga hasilnya berlaku hanya pada separuh domain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 syarat pembalikan substitusi.",
    ),
)
