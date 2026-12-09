# -*- coding: utf-8 -*-
"""bab14_c20.py — Bab 20 Buku 14: Studi Kasus Menghitung dari Pengukuran."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Menghitung Kerja, Massa, dan Rata-Rata dari Pengukuran",
    "Bab ini menutup buku dengan kasus yang dimulai dari data pengukuran, bukan dari rumus. Setiap kasus menuntut pemilihan "
    "model, penaksiran numerik, dan pernyataan ketelitian.",
    s(
        "Kasus 1: kerja dari tabel gaya",
        "Pembaca mampu menaksir kerja dari tabel gaya, lalu menyatakan ketelitian taksirannya.",
        [
            "Gaya terukur pada beberapa jarak",
            "Aturan trapesium sebagai alat",
            "Contoh lima titik pengukuran",
        ],
        "Gaya yang hanya tersedia sebagai tabel tidak dapat diintegralkan secara eksak. Kerjanya ditaksir dengan aturan "
        "trapesium, dan ketelitiannya dinyatakan melalui perbandingan dua kerapatan titik.",
        "Pertama susun tabelnya, lalu terapkan aturan trapesium, kemudian periksa ketelitiannya, misalnya lima titik "
        "pengukuran.",
        "Contoh: gaya 0 N, 5 N, 10 N, 15 N, dan 20 N pada jarak 0, 1, 2, 3, dan 4 m memberi kerja taksiran 40 J. Latihan: "
        "taksir kerja untuk gaya 0 N, 4 N, 8 N, 12 N pada jarak 0, 2, 4, 6 m.",
        "Pembahasan tidak membahas pencocokan kurva melalui regresi; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Bab 2 Subbab F dan Bab 17 Subbab B.",
        "Menganggap gaya tetap di antara dua titik, sehingga taksirannya menyimpang pada data yang melengkung.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kerja dari data.",
    ),
    s(
        "Kasus 2: massa kawat dari pengukuran kepadatan",
        "Pembaca mampu menaksir massa kawat dari pengukuran kepadatan, lalu memeriksa hasilnya dengan massa jenis bahan.",
        [
            "Kepadatan terukur pada beberapa titik",
            "Penaksiran integral kepadatan",
            "Pemeriksaan melalui massa jenis",
        ],
        "Kepadatan yang terukur pada beberapa titik ditaksir integralnya untuk memperoleh massa. Pemeriksaan melalui massa "
        "jenis bahan menangkap kekeliruan satuan lebih awal.",
        "Pertama susun data kepadatannya, lalu taksir integralnya, kemudian periksa dengan massa jenisnya, misalnya kawat "
        "baja.",
        "Contoh: kepadatan 2, 3, 4, dan 5 gram per sentimeter pada jarak 0, 10, 20, dan 30 cm memberi massa taksiran 105 "
        "gram. Latihan: taksir massa untuk kepadatan 1, 2, 3 gram per sentimeter pada jarak 0, 10, dan 20 cm.",
        "Pembahasan tidak membahas ketidakpastian pengukuran secara formal; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Bab 5 Subbab B dan Bab 17 Subbab B.",
        "Memakai satu pengukuran kepadatan untuk seluruh kawat, sehingga massanya menyimpang jauh.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 massa dari data.",
    ),
    s(
        "Kasus 3: kerja memompa dengan tangki yang diukur",
        "Pembaca mampu menghitung kerja memompa dari ukuran tangki yang diukur, lalu memeriksa hasilnya melalui energi "
        "potensial.",
        [
            "Ukuran tangki dari pengukuran",
            "Jari-jari sebagai fungsi ketinggian",
            "Pemeriksaan melalui energi potensial",
        ],
        "Tangki yang diukur pada beberapa ketinggian memberi jari-jari sebagai fungsi ketinggian. Kerja pompanya dihitung "
        "dari fungsi itu dan diperiksa melalui energi potensial seluruh isi.",
        "Pertama susun jari-jari sebagai fungsi ketinggian, lalu hitung kerjanya, kemudian periksa dengan energi potensial, "
        "misalnya tangki terukur.",
        "Contoh: tangki dengan jari-jari 1 m pada dasar dan 1,5 m pada ketinggian 3 m memerlukan kerja yang dihitung dari "
        "jari-jari linear. Latihan: susun jari-jari untuk tangki berjari-jari 1 m di dasar dan 2 m di ketinggian 4 m.",
        "Pembahasan tidak membahas ketebalan dinding tangki; bentuk itu diabaikan pada model sederhana.",
        "Subbab ini memakai Bab 13 Subbab C dan Bab 17 Subbab D.",
        "Memakai jari-jari dasar untuk seluruh tangki, sehingga kerjanya terlalu kecil.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 tangki terukur.",
    ),
    s(
        "Kasus 4: nilai rata-rata dari data laju",
        "Pembaca mampu menghitung nilai rata-rata dari data laju yang terukur, lalu menafsirkannya sebagai laju tetap "
        "setara.",
        [
            "Laju terukur pada beberapa waktu",
            "Rata-rata dari taksiran integral",
            "Tafsiran laju tetap setara",
        ],
        "Rata-rata dari data laju dihitung dari taksiran integralnya dibagi panjang waktu. Hasilnya ditafsirkan sebagai laju "
        "tetap yang menghasilkan total sama.",
        "Pertama taksir totalnya, lalu bagi dengan panjang waktunya, kemudian tafsirkan, misalnya data laju aliran.",
        "Contoh: laju 4, 6, 8, dan 10 liter per menit pada menit 0, 1, 2, dan 3 memberi rata-rata taksiran 7 liter per "
        "menit. Latihan: hitung rata-rata untuk laju 2, 4, 6 liter per menit pada menit 0, 1, dan 2.",
        "Pembahasan tidak membahas ketidakpastian data; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Bab 8 Subbab D dan Bab 10 Subbab A.",
        "Mengambil laju terbesar sebagai rata-ratanya, sehingga totalnya terlalu besar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 rata-rata dari data.",
    ),
    s(
        "Menyusun laporan dari pengukuran",
        "Pembaca mampu menyusun laporan dari data pengukuran, lalu menyatakan model, satuan, dan ketelitiannya.",
        [
            "Model yang dipilih dari data",
            "Satuan dan ketelitian setiap hasil",
            "Contoh laporan singkat",
        ],
        "Laporan dari pengukuran menyebut model yang dipilih, satuan hasil, dan ketelitiannya. Tanpa ketelitian, angka hasil "
        "taksiran tampak lebih tepat daripada datanya.",
        "Pertama tuliskan modelnya, lalu satuan dan ketelitiannya, kemudian hasilnya, misalnya laporan kerja dari data.",
        "Contoh: laporan kerja dari lima titik pengukuran mencantumkan taksiran 40 J dengan ketelitian dua angka. Latihan: "
        "susun laporan untuk massa kawat dari data kepadatan.",
        "Pembahasan tidak membahas format laporan laboratorium; yang dilatih adalah kelengkapan isinya.",
        "Subbab ini memakai Bab 17 Subbab A sampai D dan Bab 18 Subbab D.",
        "Menuliskan hasil taksiran dengan banyak angka, sehingga ketelitian yang sebenarnya tidak terbaca.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 laporan pengukuran.",
    ),
    s(
        "Kasus batas: data yang tidak mendukung model",
        "Pembaca mampu menutup kasus ketika data tidak mendukung model, lalu menyatakan batas hasilnya.",
        [
            "Data yang tidak monoton",
            "Model yang dipaksakan pada data",
            "Pernyataan batas yang jujur",
        ],
        "Sebagian data tidak mendukung model yang diinginkan, misalnya karena tidak monoton atau terlalu jarang. Menyatakan "
        "batas hasilnya lebih jujur daripada memaksakan model yang tidak sesuai.",
        "Pertama periksa polanya, lalu bandingkan dengan syarat modelnya, kemudian nyatakan batasnya, misalnya data tidak "
        "monoton.",
        "Contoh: data yang naik turun tidak mendukung model kepadatan yang menurun monoton. Latihan: periksa syarat model "
        "pada data gaya yang berayun.",
        "Pembahasan tidak membahas pemilihan model melalui uji statistik; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini menutup Bab 20 dan seluruh Buku 14, lalu mengarahkan pembaca ke geometri ruang pada Buku 15 dan deret pada Buku 30.",
        "Memaksakan model pada data yang tidak mendukungnya, sehingga laporannya menyesatkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 data tidak mendukung.",
    ),
)
