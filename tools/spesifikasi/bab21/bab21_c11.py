# -*- coding: utf-8 -*-
"""bab21_c11.py — Bab 11 Buku 21: Integral Permukaan pada Permukaan Parametrik r(u,v)."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.7 permukaan parametrik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 integral pada permukaan parametrik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Surface Integrals on Parametrized Surfaces*."

BAB = bab(
    "Integral Permukaan pada Permukaan Parametrik r(u,v)",
    "Bab ini memperluas penilaian integral permukaan ke parameterisasi umum dua peubah. Batas: parameterisasi umum "
    "tetap integral skalar; penilaian F · n dS dan curl F · n dS tidak dicakup. Parameterisasi umum ini tetap "
    "memakai prasyarat vektor dari modul jalur awal.",
    "Tanpa penilaian F · n dS dan tanpa curl; keduanya menjadi milik Buku 27 dan Buku 28.",
    s(
        "Rumus ∬ g(r(u, v)) ‖r_u × r_v‖ du dv",
        "Pembaca mampu memakai rumus integral pada parameterisasi umum, lalu menjelaskan tiap unsurnya.",
        [
            "Penggantian posisi oleh parameternya",
            "Faktor ‖r_u × r_v‖",
            "Contoh g = z pada bola berjari-jari 1",
        ],
        "Pada parameterisasi umum, integrannya dievaluasi pada r(u, v) lalu dikalikan panjang hasil kali silangnya. Rumus itu "
        "memperumum rumus grafik pada Bab 10.",
        "Pertama ganti posisinya dengan parameternya, lalu hitung panjang hasil kali silangnya, kemudian integralkan pada daerah "
        "parameternya, misalnya g = z pada bola satuan.",
        "Contoh: integral z pada bola satuan bernilai nol karena bagian atas dan bawahnya saling menghapus. Latihan: hitung "
        "integral z² pada bola satuan.",
        "Pembahasan tidak membahas permukaan implisit yang sulit diparameterisasi; bentuk itu memakai Bab 13.",
        "Subbab ini memakai permukaan parametrik Bab 8 dan Subbab A Bab 10.",
        "Mengevaluasi integrannya pada peubah parameter, bukan pada posisi permukaannya.",
        S1,
    ),
    s(
        "Penilaian pada permukaan bola",
        "Pembaca mampu menilai integral pada bola, lalu memakai parameterisasi sudut yang baku.",
        [
            "Parameterisasi ρ sin φ cos θ dan seterusnya",
            "Faktor ρ² sin φ",
            "Contoh g = z² pada bola satuan",
        ],
        "Pada bola, parameterisasi sudut memberi faktor ρ² sin φ sehingga unsurnya sederhana. Integran yang memuat z berubah "
        "menjadi ρ cos φ.",
        "Pertama parameterisasi bolanya, lalu ubah integrannya, kemudian integralkan pada batas sudutnya, misalnya g = z² pada "
        "bola satuan.",
        "Contoh: integral z² pada bola satuan bernilai 4π/3. Latihan: hitung integral x² pada bola yang sama.",
        "Pembahasan tidak membahas bola yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.",
        "Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8.",
        "Menghilangkan faktor sin φ, sehingga hasilnya terlalu besar di dekat kutub.",
        S2,
    ),
    s(
        "Penilaian pada silinder parametrik",
        "Pembaca mampu menilai integral pada silinder parametrik, lalu memakai faktor jari-jarinya.",
        [
            "Parameterisasi dengan sudut dan tinggi",
            "Faktor a du dv pada silinder berjari-jari a",
            "Contoh g = z pada silinder berjari-jari 2",
        ],
        "Pada silinder berjari-jari a, parameterisasi sudut dan tinggi memberi faktor a sehingga unsurnya konstan. Integralnya "
        "menjadi keliling dikali integral sepanjang tingginya.",
        "Pertama parameterisasi silindernya, lalu keluarkan faktor a, kemudian integralkan pada sudut dan tingginya, misalnya "
        "g = z pada silinder berjari-jari 2.",
        "Contoh: integral z pada silinder berjari-jari 2 dengan 0 ≤ z ≤ 3 bernilai 18π. Latihan: hitung integral 1 pada silinder "
        "yang sama.",
        "Pembahasan tidak membahas silinder yang sumbunya bukan sumbu z; bentuk itu memakai parameterisasi lain.",
        "Subbab ini memakai Subbab A dan parameterisasi silinder Buku 20 Bab 5.",
        "Memakai keliling 2π tanpa mengalikan jari-jarinya, sehingga hasilnya terlalu kecil.",
        S3,
    ),
    s(
        "Penilaian pada permukaan berbentuk kerucut",
        "Pembaca mampu menilai integral pada kerucut, lalu memakai parameterisasi dengan jari-jari berubah.",
        [
            "Parameterisasi kerucut dengan tinggi dan sudut",
            "Faktor yang bergantung jari-jari",
            "Contoh g = 1 pada kerucut z = r",
        ],
        "Pada kerucut, parameterisasi memuat jari-jari yang berubah sehingga faktornya bergantung parameter itu. Unsurnya sering "
        "memuat akar dari kemiringannya.",
        "Pertama parameterisasi kerucutnya, lalu susun unsurnya, kemudian integralkan, misalnya g = 1 pada kerucut z = r.",
        "Contoh: kerucut z = r dengan 0 ≤ r ≤ 1 memiliki luas selimut π√2 ≈ 4,44. Latihan: hitung luas selimut kerucut z = 2r "
        "dengan 0 ≤ r ≤ 1.",
        "Pembahasan tidak membahas kerucut yang puncaknya tidak di titik asal; bentuknya memakai parameterisasi bergeser.",
        "Subbab ini memakai Subbab A dan geometri kerucut Buku 20 Bab 9.",
        "Memakai luas alas kerucut sebagai luas selimutnya, sehingga hasilnya terlalu kecil.",
        S1,
    ),
    s(
        "Pemeriksaan hasil pada parameterisasi umum",
        "Pembaca mampu memeriksa hasil parameterisasi umum, lalu membandingkannya dengan penulisan grafik.",
        [
            "Perbandingan dua parameterisasi",
            "Hasil yang harus sama",
            "Contoh bidang yang sama dengan dua parameterisasi",
        ],
        "Hasil integral tidak bergantung pada pilihan parameterisasi selama unsurnya benar. Perbandingan dua parameterisasi "
        "menjadi pemeriksaan yang kuat.",
        "Pertama hitung dengan satu parameterisasi, lalu hitung dengan yang lain, kemudian bandingkan hasilnya, misalnya bidang "
        "yang sama dengan dua penulisan.",
        "Contoh: bidang z = x + y di atas persegi satuan memberi √3 pada kedua parameterisasi. Latihan: bandingkan penulisan "
        "grafik dan parametrik untuk bidang z = 2x.",
        "Pembahasan tidak membahas parameterisasi yang tidak reguler; bentuk itu dikecualikan seperti pada Bab 9.",
        "Subbab ini memakai Subbab A sampai D dan Subbab A Bab 10.",
        "Menerima dua hasil berbeda dari dua parameterisasi tanpa memeriksa kembali unsurnya.",
        S2,
    ),
    s(
        "Kasus batas: parameterisasi dengan daerah tak terbatas",
        "Pembaca mampu menangani daerah parameter tak terbatas, lalu memeriksa kekonvergenan integralnya.",
        [
            "Daerah parameter yang tak terbatas",
            "Integral yang menuju nilai hingga",
            "Contoh bidang tak terbatas dengan kepadatan menurun",
        ],
        "Daerah parameter yang tak terbatas masih dapat memberi nilai integral hingga bila integrannya menurun cukup cepat. "
        "Pemeriksaannya memakai limit batas atas.",
        "Pertama tuliskan batasnya sebagai limit, lalu integralkan, kemudian ambil limitnya, misalnya bidang tak terbatas dengan "
        "kepadatan menurun.",
        "Contoh: integral 1/(1 + x²) pada bidang z = 0 sepanjang x tak terbatas bernilai π. Latihan: hitung integral "
        "1/(1 + x²)² pada bidang yang sama.",
        "Pembahasan tidak membahas integral yang menuju tak hingga; kasus itu hanya disebut sebagai pembanding.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral permukaan parametrik.",
        "Menganggap daerah tak terbatas selalu memberi nilai tak hingga, sehingga hasilnya ditolak.",
        S3,
    ),
)
