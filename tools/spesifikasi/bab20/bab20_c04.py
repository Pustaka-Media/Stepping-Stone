# -*- coding: utf-8 -*-
"""bab20_c04.py — Bab 4 Buku 20: Konik dan Kurva Kuadrat dalam Koordinat Kutub."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6 konik dalam kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5 konik dan eksentrisitas."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus II*, bagian *Conic Sections in Polar Coordinates*."

BAB = bab(
    "Konik dan Kurva Kuadrat dalam Koordinat Kutub",
    "Bab ini menurunkan persamaan konik berbasis jari-jari fokus pada koordinat kutub, lalu menerapkan bentuk "
    "standar kurva kuadrat ke dalam koordinat kutub dan mengenali pola persamaannya.",
    "Tanpa pembahasan irisan bidang pada kerucut; konik dibatasi pada persamaan fokus-garis arah dan bentuk standarnya.",
    s(
        "Definisi fokus-garis arah dan eksentrisitas",
        "Pembaca mampu memakai definisi fokus-garis arah, lalu menjelaskan peran eksentrisitas.",
        [
            "Perbandingan jarak ke fokus dan ke garis arah",
            "Eksentrisitas sebagai nilai perbandingan",
            "Contoh parabola dengan e = 1",
        ],
        "Konik adalah himpunan titik yang perbandingan jaraknya ke fokus dan ke garis arah bernilai tetap. Perbandingan itu "
        "disebut eksentrisitas dan menentukan jenis koniknya.",
        "Pertama tentukan fokus dan garis arahnya, lalu hitung perbandingan jaraknya, kemudian kenali jenis koniknya, "
        "misalnya parabola dengan e = 1.",
        "Contoh: titik dengan perbandingan jarak 1 terhadap fokus dan garis arahnya membentuk parabola. Latihan: tentukan "
        "jenis konik bila perbandingannya 0,5.",
        "Pembahasan tidak membahas penurunan irisan kerucut; definisi fokus-garis arah dipakai sebagai titik tolak.",
        "Subbab ini memakai jarak titik ke garis Buku 01 Bab 9 dan parabola Buku 02 Bab 5.",
        "Membalik perbandingan jarak ke garis arah dan ke fokus, sehingga jenis koniknya tertukar.",
        S1,
    ),
    s(
        "Bentuk r = ed / (1 ± e cos θ)",
        "Pembaca mampu menuliskan bentuk baku konik kutub, lalu memilih tanda sesuai letak garis arahnya.",
        [
            "Bentuk dengan penyebut 1 ± e cos θ",
            "Tanda ditentukan letak garis arah",
            "Contoh r = 6/(1 + 2 cos θ)",
        ],
        "Persamaan konik dengan fokus di kutub berbentuk r = ed/(1 ± e cos θ). Tanda pada penyebut ditentukan oleh sisi "
        "tempat garis arahnya berada.",
        "Pertama bagi penyebutnya agar konstanta bernilai 1, lalu baca e dan ed, kemudian tentukan letak garis arahnya, "
        "misalnya r = 6/(1 + 2 cos θ).",
        "Contoh: persamaan r = 6/(1 + 2 cos θ) memiliki e = 2 sehingga berupa hiperbola dengan ed = 6 dan d = 3. Latihan: "
        "tentukan e dan d untuk r = 4/(1 − cos θ).",
        "Pembahasan tidak membahas konik yang sumbunya miring; bentuknya memuat cos(θ − θ₀).",
        "Subbab ini memakai Subbab A dan bentuk baku Buku 02 Bab 5.",
        "Membaca eksentrisitas dari koefisien cos θ sebelum penyebutnya dijadikan 1.",
        S2,
    ),
    s(
        "Mengenali jenis konik dari eksentrisitas",
        "Pembaca mampu mengenali jenis konik, lalu menghubungkannya dengan nilai eksentrisitasnya.",
        [
            "Elips untuk 0 < e < 1",
            "Parabola untuk e = 1 dan hiperbola untuk e > 1",
            "Contoh r = 3/(1 + 0,5 cos θ)",
        ],
        "Nilai eksentrisitas menentukan jenis koniknya: kurang dari satu untuk elips, sama dengan satu untuk parabola, dan "
        "lebih besar dari satu untuk hiperbola. Nilai nol memberi lingkaran.",
        "Pertama jadikan penyebutnya berkonstanta 1, lalu baca eksentrisitasnya, kemudian tentukan jenisnya, misalnya "
        "r = 3/(1 + 0,5 cos θ).",
        "Contoh: r = 3/(1 + 0,5 cos θ) memiliki e = 0,5 sehingga berupa elips dengan ed = 3 dan d = 6. Latihan: tentukan jenis "
        "konik r = 2/(1 + 3 sin θ).",
        "Pembahasan tidak membahas kasus e = 0 secara terpisah; bentuk itu dikenali sebagai lingkaran berpusat di kutub.",
        "Subbab ini memakai Subbab B dan lingkaran kutub Bab 1.",
        "Menyebut semua persamaan berpenyebut positif sebagai elips tanpa memeriksa nilai e.",
        S3,
    ),
    s(
        "Menentukan fokus, garis arah, dan titik puncak",
        "Pembaca mampu menentukan fokus, garis arah, dan titik puncak, lalu memeriksanya pada sudut utama.",
        [
            "Garis arah dari nilai d",
            "Titik puncak pada θ = 0 dan θ = π",
            "Contoh elips r = 4/(2 + cos θ)",
        ],
        "Garis arah berjarak d dari kutub pada sisi yang ditentukan tandanya. Titik puncak konik diperoleh dengan menghitung r "
        "pada sudut nol dan sudut π.",
        "Pertama jadikan penyebutnya berkonstanta 1, lalu hitung r pada kedua sudut utama, kemudian tentukan titik puncaknya, "
        "misalnya r = 4/(2 + cos θ).",
        "Contoh: r = 4/(2 + cos θ) menjadi r = 2/(1 + 0,5 cos θ) dengan titik puncak di r = 4/3 dan r = 4. Latihan: tentukan "
        "titik puncak r = 6/(3 + sin θ).",
        "Pembahasan tidak membahas titik pusat elips secara rinci; pembahasan dibatasi pada titik puncaknya.",
        "Subbab ini memakai Subbab B dan C serta Subbab A Bab 1.",
        "Menghitung titik puncak sebelum penyebutnya dijadikan berkonstanta 1, sehingga nilainya salah.",
        S1,
    ),
    s(
        "Mengubah bentuk kartesius ke bentuk kutub",
        "Pembaca mampu mengubah persamaan kuadrat kartesius ke bentuk kutub, lalu mengenali jenisnya.",
        [
            "Melengkapi kuadrat menjadi bentuk baku",
            "Penggantian x dan y dengan bentuk kutub",
            "Contoh x²/9 + y²/4 = 1",
        ],
        "Bentuk kuadrat kartesius diubah ke bentuk fokus-garis arah dengan melengkapi kuadrat lebih dahulu. Setelah itu "
        "penggantian kutub menghasilkan persamaan berbentuk r = ed/(1 ± e cos θ).",
        "Pertama lengkapi kuadratnya, lalu tentukan fokus dan garis arahnya, kemudian tuliskan bentuk kutubnya, misalnya "
        "x²/9 + y²/4 = 1.",
        "Contoh: elips x²/9 + y²/4 = 1 memiliki e = √5/3 dan dapat ditulis dalam bentuk kutub dengan fokus di kutub. Latihan: "
        "tentukan eksentrisitas x²/25 + y²/16 = 1.",
        "Pembahasan tidak membahas pergeseran fokus ke kutub secara rinci; langkahnya hanya disebutkan.",
        "Subbab ini memakai elips Buku 02 Bab 5 dan Subbab B.",
        "Mengubah bentuk kuadrat tanpa melengkapi kuadrat, sehingga eksentrisitasnya salah dibaca.",
        S2,
    ),
    s(
        "Kasus batas: eksentrisitas satu pada penyebut nol",
        "Pembaca mampu menangani penyebut yang menuju nol, lalu menjelaskan artinya bagi cabang hiperbola.",
        [
            "Penyebut nol pada sudut tertentu",
            "Cabang hiperbola yang menjauh tak hingga",
            "Contoh r = 2/(1 − cos θ) pada θ = 0",
        ],
        "Pada hiperbola, penyebut dapat bernilai nol pada sudut tertentu sehingga jari-jarinya menuju tak hingga. Keadaan itu "
        "menandakan cabang hiperbola yang menjauh tanpa batas ke arah sudut tersebut.",
        "Pertama cari sudut yang membuat penyebutnya nol, lalu periksa tanda jari-jarinya di sekitarnya, kemudian gambarkan "
        "cabangnya, misalnya r = 2/(1 − cos θ) pada θ = 0.",
        "Contoh: r = 2/(1 − cos θ) memiliki penyebut nol di θ = 0 sehingga cabangnya menjauh tak hingga ke arah sumbu x "
        "positif. Latihan: tentukan sudut penyebut nol untuk r = 3/(1 + cos θ).",
        "Pembahasan tidak membahas asimtot miring secara rinci; arah cabangnya saja yang ditunjukkan.",
        "Subbab ini memakai Subbab C dan menutup rangkaian konik kutub.",
        "Menganggap titik dengan penyebut nol sebagai titik biasa pada kurva, padahal jari-jarinya tak hingga.",
        S3,
    ),
)
