# -*- coding: utf-8 -*-
"""bab13_c08.py — Bab 8 Buku 13: Panjang Busur Kurva Parametrik dan Polar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Panjang Busur Kurva Parametrik dan Polar",
    "Bab ini memperluas gagasan unsur panjang ke kurva yang bukan grafik fungsi. Parametrisasi dan koordinat polar "
    "mengubah bentuk unsur panjangnya, tetapi gagasan penjumlahannya tetap.",
    s(
        "Unsur panjang pada kurva parametrik",
        "Pembaca mampu menyusun unsur panjang kurva parametrik, lalu menjelaskan asal bentuknya.",
        [
            "dx = x′(t) dt dan dy = y′(t) dt",
            "ds = √((x′)² + (y′)²) dt",
            "Contoh lingkaran berjari-jari satu",
        ],
        "Pada kurva parametrik, potongan kecil kurva ditentukan oleh perubahan kedua koordinat terhadap parameter. Unsur "
        "panjangnya adalah akar jumlah kuadrat kedua turunan itu.",
        "Pertama tentukan parametrisasinya, lalu cari kedua turunannya, kemudian susun unsur panjangnya, misalnya "
        "lingkaran satuan.",
        "Contoh: pada lingkaran (cos t, sin t) dengan t dari 0 sampai 2π, unsur panjangnya dt sehingga panjangnya 2π. "
        "Latihan: susun unsur panjang untuk (t, t²).",
        "Pembahasan tidak membahas kurva parametrik yang menelusuri titik yang sama lebih dari sekali; bentuk itu "
        "dihitung dengan batas yang sesuai.",
        "Subbab ini memakai Bab 7 Subbab A dan Buku 11 Bab 1.",
        "Memakai rumus busur kartesius tanpa mengganti diferensialnya, sehingga parameternya hilang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.2 busur parametrik.",
    ),
    s(
        "Menghitung panjang kurva parametrik",
        "Pembaca mampu menghitung panjang kurva parametrik, lalu menyederhanakan integran sebelum mengintegralkan.",
        [
            "Batas parameter sebagai batas integral",
            "Penyederhanaan integran yang sering muncul",
            "Contoh (t², t³) pada [0, 1]",
        ],
        "Panjang kurva parametrik dihitung dengan mengintegralkan unsur panjangnya pada batas parameternya. Integrannya "
        "sering menyederhana sebelum diintegralkan.",
        "Pertama susun unsur panjangnya, lalu sederhanakan, kemudian integralkan pada batas parameternya, misalnya "
        "(t², t³).",
        "Contoh: kurva (t², t³) pada [0, 1] memiliki panjang sekitar 1,4397. Latihan: hitung panjang (t, t²) pada [0, 1].",
        "Pembahasan tidak membahas kurva yang integran parametriknya tidak tertutup; bentuk itu ditaksir secara numerik.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Memakai batas x sebagai batas integral, padahal batasnya adalah parameter t.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 busur parametrik.",
    ),
    s(
        "Unsur panjang pada koordinat polar",
        "Pembaca mampu menyusun unsur panjang kurva polar, lalu menjelaskan peran kedua suku di dalamnya.",
        [
            "ds = √(r² + (dr/dθ)²) dθ",
            "Suku r sebagai akibat perubahan sudut",
            "Contoh lingkaran r = 3",
        ],
        "Pada koordinat polar, perubahan sudut saja sudah menggerakkan titik sejauh r dθ. Unsur panjangnya karena itu "
        "memuat suku r selain suku turunan r terhadap sudut.",
        "Pertama tentukan r sebagai fungsi θ, lalu cari turunannya, kemudian susun unsur panjangnya, misalnya r = 3.",
        "Contoh: pada lingkaran r = 3, unsur panjangnya 3 dθ sehingga kelilingnya 6π. Latihan: susun unsur panjang untuk "
        "r = θ.",
        "Pembahasan tidak membahas perubahan koordinat secara formal; bentuk unsur panjangnya dipakai sebagai hasil.",
        "Subbab ini memakai Subbab A dan Buku 11 Bab 1.",
        "Menghilangkan suku r di dalam akar, sehingga panjangnya hanya mengukur perubahan jari-jarinya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 busur polar.",
    ),
    s(
        "Menghitung panjang kurva polar",
        "Pembaca mampu menghitung panjang kurva polar pada satu putaran, lalu memeriksa kewajaran hasilnya.",
        [
            "Batas θ pada satu putaran",
            "Penyederhanaan isi akar",
            "Contoh r = 1 + cos θ",
        ],
        "Panjang kurva polar dihitung dengan mengintegralkan unsur panjangnya pada batas sudut yang sesuai. Isi akarnya "
        "sering menyederhana melalui identitas trigonometri.",
        "Pertama tentukan batas sudutnya, lalu sederhanakan isi akarnya, kemudian integralkan, misalnya r = 1 + cos θ.",
        "Contoh: panjang kardioida r = 1 + cos θ pada satu putaran adalah 8. Latihan: hitung panjang r = 2 + 2 cos θ.",
        "Pembahasan tidak membahas kurva polar yang menutup diri lebih dari satu putaran; bentuk itu dipecah sesuai batas.",
        "Subbab ini memakai Subbab C dan Bab 5 Subbab B.",
        "Memakai batas 0 sampai 2π pada kurva yang hanya menutup pada sebagian putaran.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §7.4 busur polar.",
    ),
    s(
        "Perbandingan ketiga bentuk unsur panjang",
        "Pembaca mampu membandingkan ketiga bentuk unsur panjang, lalu memilih bentuk yang sesuai dengan penyajian "
        "kurvanya.",
        [
            "Kartesius, parametrik, dan polar",
            "Pemilihan berdasarkan penyajian kurva",
            "Kesetaraan hasil pada kurva yang sama",
        ],
        "Ketiga bentuk unsur panjang menyatakan hal yang sama dengan penyajian berbeda. Pemilihan bentuknya mengikuti cara "
        "kurva disajikan, bukan preferensi pribadi.",
        "Pertama periksa penyajian kurvanya, lalu pilih bentuk unsur panjangnya, kemudian hitung, misalnya lingkaran.",
        "Contoh: lingkaran satuan dapat dihitung dengan ketiga bentuk dan memberi panjang 2π. Latihan: hitung lingkaran "
        "berjari-jari 2 dengan dua bentuk berbeda.",
        "Pembahasan tidak membahas perubahan bentuk secara formal; kesetaraannya dipakai sebagai hasil.",
        "Subbab ini memakai Subbab A sampai D dan menjadi patokan pemilihan.",
        "Memaksakan bentuk kartesius pada kurva yang disajikan polar, sehingga batasnya sulit ditentukan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.2 perbandingan unsur "
        "panjang.",
    ),
    s(
        "Kasus batas: kurva yang berulang pada satu putaran",
        "Pembaca mampu menentukan batas sudut yang tepat agar kurva tidak terhitung berulang, lalu menghitung panjangnya.",
        [
            "Penelusuran kurva polar yang berulang",
            "Penentuan batas satu lintasan penuh",
            "Contoh r = cos 2θ",
        ],
        "Sebagian kurva polar menelusuri bagian yang sama lebih dari sekali dalam satu putaran penuh. Batas sudutnya harus "
        "disesuaikan agar panjangnya tidak terhitung berulang.",
        "Pertama periksa pola penelusurannya, lalu tentukan batas satu lintasan, kemudian hitung panjangnya, misalnya "
        "r = cos 2θ.",
        "Contoh: r = cos 2θ menelusuri seluruh kelopaknya dalam satu putaran sehingga batasnya 0 sampai 2π. Latihan: "
        "tentukan batas untuk r = cos 3θ.",
        "Pembahasan tidak membahas penentuan batas melalui analisis simetri; cara itu menjadi pilihan yang lebih singkat.",
        "Subbab ini menutup Bab 8 dan menjadi peringatan bagi Bab 16.",
        "Memakai batas 0 sampai 2π pada kurva yang menutup lebih awal, sehingga panjangnya terhitung dua kali.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 kurva polar berulang.",
    ),
)
