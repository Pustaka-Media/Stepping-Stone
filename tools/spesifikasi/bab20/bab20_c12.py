# -*- coding: utf-8 -*-
"""bab20_c12.py — Bab 12 Buku 20: Faktor Jacobian pada Tiap Sistem Koordinat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9 Jacobian."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7 Jacobian pada sistem koordinat."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, bagian *Change of Variables*."

BAB = bab(
    "Faktor Jacobian pada Tiap Sistem Koordinat",
    "Bab ini merangkum faktor pengali luas dan volume khas tiap perubahan koordinat beserta asalnya.",
    "Tanpa bukti formal Jacobian untuk peta umum; penurunan dibatasi pada tiga sistem koordinat baku.",
    s(
        "Jacobian sebagai determinan turunan parsial",
        "Pembaca mampu menghitung Jacobian peta koordinat, lalu menafsirkan nilainya sebagai pengubah luas atau volume.",
        [
            "Matriks turunan parsial peta",
            "Determinan bernilai mutlak sebagai faktor",
            "Contoh peta x = 2u, y = 3v",
        ],
        "Jacobian adalah determinan matriks turunan parsial peta koordinat. Nilai mutlaknya menyatakan berapa kali luas atau "
        "volume berubah oleh peta itu.",
        "Pertama susun matriks turunan parsialnya, lalu hitung determinannya, kemudian ambil nilai mutlaknya, misalnya peta "
        "x = 2u dan y = 3v.",
        "Contoh: peta x = 2u dan y = 3v memiliki Jacobian 6 sehingga luasnya membesar 6 kali. Latihan: hitung Jacobian peta "
        "x = u + v dan y = u − v.",
        "Pembahasan tidak membahas Jacobian yang nol di sebagian wilayah; titik seperti itu dikecualikan.",
        "Subbab ini memakai determinan Buku 01 Bab 8 dan turunan parsial Buku 16 Bab 2.",
        "Memakai Jacobian bertanda lalu melaporkan luas negatif, padahal luas selalu positif.",
        S1,
    ),
    s(
        "Faktor r pada koordinat kutub",
        "Pembaca mampu menurunkan faktor r pada koordinat kutub, lalu memeriksanya lewat luas juring.",
        [
            "Matriks turunan peta kutub",
            "Determinan r cos² θ + r sin² θ",
            "Contoh luas cakram satuan",
        ],
        "Turunan parsial peta kutub menghasilkan determinan r cos² θ + r sin² θ yang mengecil menjadi r. Faktor itu sama "
        "dengan hasil pembacaan luas juring kecil.",
        "Pertama susun matriks turunannya, lalu sederhanakan memakai identitas Pythagoras, kemudian periksa dengan luas "
        "juring, misalnya cakram satuan.",
        "Contoh: cakram satuan berluas π hanya benar bila unsur luasnya r dr dθ, bukan dr dθ. Latihan: hitung ulang luas cakram "
        "berjari-jari 2 dengan faktor r.",
        "Pembahasan tidak membahas koordinat kutub yang pusatnya bergeser; bentuknya memakai penggantian peubah umum.",
        "Subbab ini memakai Subbab A dan unsur luas Bab 3.",
        "Menyederhanakan determinan menjadi r tanpa memakai identitas Pythagoras, sehingga tandanya keliru.",
        S2,
    ),
    s(
        "Faktor r pada koordinat silinder",
        "Pembaca mampu menurunkan faktor silinder, lalu menjelaskan mengapa z tidak menambah faktor baru.",
        [
            "Matriks turunan berukuran tiga",
            "Faktor r dari bagian kutub",
            "Contoh volume tabung satuan",
        ],
        "Jacobian koordinat silinder sama dengan Jacobian kutub karena peubah z tidak berubah. Karena itu unsur volumenya "
        "menjadi r dz dr dθ tanpa faktor tambahan dari z.",
        "Pertama susun matriks turunannya, lalu hitung determinannya, kemudian periksa bahwa z tidak muncul, misalnya tabung "
        "berjari-jari 1 dan tinggi 1.",
        "Contoh: tabung berjari-jari 1 dan tinggi 1 bervolume π hanya benar dengan faktor r pada unsur volumenya. Latihan: "
        "hitung Jacobian peta silinder yang diperbesar dua kali pada arah r.",
        "Pembahasan tidak membahas koordinat silinder yang sumbunya bergeser; bentuknya memakai penggantian peubah umum.",
        "Subbab ini memakai Subbab B dan unsur volume Bab 6.",
        "Menambahkan faktor z pada unsur volume, sehingga volumenya bergantung pada ketinggian secara kuadratik.",
        S3,
    ),
    s(
        "Faktor ρ² sin φ pada koordinat bola",
        "Pembaca mampu menurunkan faktor bola, lalu menjelaskan asal kedua bagiannya.",
        [
            "Matriks turunan berukuran tiga",
            "Faktor ρ² dari dua sisi baji",
            "Contoh bola satuan bervolume 4π/3",
        ],
        "Jacobian koordinat bola bernilai ρ² sin φ. Faktor ρ² muncul dari dua sisi baji yang keduanya sebanding jari-jari, "
        "sedangkan sin φ muncul dari lingkaran lintang yang mengecil mendekati kutub.",
        "Pertama susun matriks turunannya, lalu hitung determinannya, kemudian periksa hasilnya dengan volume bola, misalnya "
        "bola satuan.",
        "Contoh: bola satuan bervolume 4π/3 hanya benar bila unsur volumenya ρ² sin φ dρ dφ dθ. Latihan: periksa volume bola "
        "berjari-jari 2 dengan faktor itu.",
        "Pembahasan tidak menurunkan determinan baris demi baris; hasilnya diperiksa lewat volume bola.",
        "Subbab ini memakai Subbab A dan unsur volume Bab 8.",
        "Menghilangkan sin φ, sehingga volume bola menjadi 2π² yang salah.",
        S1,
    ),
    s(
        "Faktor balik dan pemeriksaan hasil kali",
        "Pembaca mampu memakai faktor balik, lalu memeriksa hasil kali kedua Jacobian sama dengan satu.",
        [
            "Hubungan Jacobian peta dan peta baliknya",
            "Pemeriksaan pada koordinat kutub",
            "Contoh Jacobian balik 1/r",
        ],
        "Jacobian peta balik sama dengan kebalikan Jacobian peta asalnya. Hasil kali keduanya sama dengan satu, dan sifat itu "
        "dipakai sebagai pemeriksa cepat.",
        "Pertama hitung Jacobian peta asalnya, lalu hitung peta baliknya, kemudian kalikan keduanya, misalnya koordinat kutub "
        "memberi r dan 1/r.",
        "Contoh: Jacobian kutub r dan Jacobian baliknya 1/r berhasil kali 1 sehingga keduanya konsisten. Latihan: periksa hasil "
        "kali Jacobian peta x = 2u dan y = 3v dengan baliknya.",
        "Pembahasan tidak membahas peta yang Jacobiannya nol; bentuk itu tidak memiliki peta balik di titik tersebut.",
        "Subbab ini memakai Subbab A sampai D dan peta balik Buku 02 Bab 2.",
        "Mengalikan Jacobian peta dengan dirinya sendiri, sehingga pemeriksaannya tidak bermakna.",
        S2,
    ),
    s(
        "Kasus batas: Jacobian yang bergantung peubah",
        "Pembaca mampu menangani Jacobian bergantung peubah, lalu menjelaskan mengapa faktor itu tidak boleh dikeluarkan.",
        [
            "Faktor r dan ρ² sin φ yang bergantung peubah",
            "Akibat mengeluarkannya dari integral",
            "Contoh cakram berjari-jari 2",
        ],
        "Faktor Jacobian pada kutub dan bola bergantung pada peubah integrasi. Karena itu faktor itu tidak boleh dikeluarkan "
        "dari integral seperti konstanta.",
        "Pertama periksa ketergantungan faktornya, lalu letakkan di dalam integral, kemudian evaluasi bersamanya, misalnya "
        "cakram berjari-jari 2.",
        "Contoh: luas cakram berjari-jari 2 bernilai 4π, bukan 2π, karena r harus diintegralkan bersama batasnya. Latihan: "
        "hitung luas cakram berjari-jari 3 dengan dan tanpa mengeluarkan faktor r.",
        "Pembahasan tidak membahas faktor yang hanya bergantung sudut; bentuknya tetap di dalam integral.",
        "Subbab ini memakai Subbab B sampai E dan menutup rangkaian faktor Jacobian.",
        "Mengeluarkan faktor r sebagai konstanta, sehingga luas cakramnya menjadi setengah nilai sebenarnya.",
        S3,
    ),
)
