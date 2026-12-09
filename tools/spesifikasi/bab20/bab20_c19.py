# -*- coding: utf-8 -*-
"""bab20_c19.py — Bab 19 Buku 20: Studi Kasus: Memilih Sistem Koordinat untuk Wilayah Rumit."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 studi kasus koordinat."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study in Coordinates*."

BAB = bab(
    "Studi Kasus: Memilih Sistem Koordinat untuk Wilayah Rumit",
    "Bab ini menuntun pemilihan dan evaluasi sistem koordinat terbaik pada satu masalah kompleks. Spesifikasi "
    "kasus: satu wilayah rumit dengan pemilihan sistem koordinat atau Jacobian yang dipertanggungjawabkan.",
    "Kasus dibatasi pada satu wilayah bersimetri putar terhadap sumbu z, dengan perbandingan dua sistem koordinat yang "
    "dipertanggungjawabkan.",
    s(
        "Membaca wilayah kasus",
        "Pembaca mampu membaca wilayah kasus, lalu menyebutkan permukaan yang membatasinya.",
        [
            "Wilayah di dalam bola dan di luar kerucut",
            "Permukaan pembatas pada sumbu z",
            "Contoh bola berjari-jari 2 dengan kerucut φ = π/3",
        ],
        "Wilayah kasus dibatasi bola berjari-jari 2 di bagian luar dan kerucut φ = π/3 di bagian dalam. Irisan keduanya "
        "membentuk sabuk yang simetris terhadap sumbu z.",
        "Pertama gambar potongan melintangnya, lalu sebutkan permukaan pembatasnya, kemudian tentukan wilayahnya, misalnya "
        "bola dengan kerucut.",
        "Contoh: wilayah di dalam bola berjari-jari 2 dan di luar kerucut φ = π/3 berbentuk sabuk setinggi 1,5. Latihan: "
        "gambarkan potongan melintang untuk kerucut φ = π/4.",
        "Pembahasan tidak membahas wilayah yang tidak bersimetri putar; bentuk seperti itu di luar cakupan studi kasus ini.",
        "Subbab ini memakai Subbab C Bab 7 dan Subbab A Bab 8.",
        "Membaca kerucut sebagai bidang datar, sehingga wilayahnya dianggap tabung.",
        S1,
    ),
    s(
        "Membandingkan dua sistem koordinat",
        "Pembaca mampu membandingkan dua sistem koordinat, lalu mempertanggungjawabkan pilihannya.",
        [
            "Perbandingan batas pada silinder dan bola",
            "Jumlah batas bergantung pada tiap sistem",
            "Contoh batas z dari √3 r sampai √(4 − r²)",
        ],
        "Pada koordinat silinder, wilayah kasus memakai batas z yang bergantung r sehingga batasnya berbentuk akar. Pada "
        "koordinat bola, batasnya menjadi tetap sehingga perhitungannya lebih ringkas.",
        "Pertama susun batas pada kedua sistem, lalu hitung batas bergantungnya, kemudian pilih yang lebih sederhana, misalnya "
        "batas z dari √3 r sampai √(4 − r²).",
        "Contoh: pada silinder batas z berjalan dari √3 r sampai √(4 − r²), sedangkan pada bola cukup φ dari π/3 sampai π/2. "
        "Latihan: susun batas silinder untuk kerucut φ = π/4.",
        "Pembahasan tidak membahas perbandingan waktu hitung; pilihan didasarkan pada bentuk batasnya.",
        "Subbab ini memakai Subbab E Bab 11 dan Subbab B Bab 10.",
        "Memilih silinder karena terbiasa, sehingga muncul dua akar pada batas z.",
        S2,
    ),
    s(
        "Konversi batas dan Jacobian",
        "Pembaca mampu mengonversi batas dan Jacobian, lalu menuliskan integral kasusnya.",
        [
            "Batas ρ, φ, dan θ pada wilayah kasus",
            "Jacobian ρ² sin φ",
            "Contoh integral volume sabuk",
        ],
        "Pada koordinat bola, wilayah kasus memakai ρ dari 0 sampai 2, φ dari π/3 sampai π/2, dan θ penuh. Jacobian yang "
        "dipakai adalah ρ² sin φ.",
        "Pertama tuliskan ketiga batasnya, lalu kalikan dengan Jacobiannya, kemudian susun integralnya, misalnya volume sabuk.",
        "Contoh: volume sabuk ditulis ∫₀²π∫_{π/3}^{π/2}∫₀² ρ² sin φ dρ dφ dθ. Latihan: tuliskan integral untuk kerucut "
        "φ = π/4 dengan batas yang sama.",
        "Pembahasan tidak membahas penggantian peubah umum; kasus ini cukup dengan koordinat bola.",
        "Subbab ini memakai Subbab B dan Subbab D Bab 12.",
        "Menghilangkan Jacobian karena batasnya sudah konstan, sehingga volumenya salah.",
        S3,
    ),
    s(
        "Evaluasi dan hasil akhir",
        "Pembaca mampu mengevaluasi integral kasus, lalu menuliskan hasil akhirnya dengan satuan.",
        [
            "Evaluasi tiga lapis berurutan",
            "Pemeriksaan dengan volume bola",
            "Contoh volume sabuk 8π",
        ],
        "Integral kasus dievaluasi dari lapis terdalam ke terluar. Hasilnya diperiksa terhadap volume bola penuh dan volume "
        "kerucut di dalamnya.",
        "Pertama evaluasi lapis ρ, lalu lapis φ, kemudian lapis θ, misalnya sabuk pada bola berjari-jari 2.",
        "Contoh: sabuk di dalam bola berjari-jari 2 dan di luar kerucut φ = π/3 bervolume 8π/3 ≈ 8,38. Latihan: hitung volume sabuk itu "
        "bila kerucutnya φ = π/4.",
        "Pembahasan tidak membahas hasil dalam bentuk desimal panjang; hasil dinyatakan dalam bentuk π.",
        "Subbab ini memakai Subbab C dan volume bangun Bab 9.",
        "Mengintegralkan φ dari 0 sampai π/2, sehingga bagian dalam kerucut ikut terhitung.",
        S1,
    ),
    s(
        "Pertanggungjawaban pilihan sistem",
        "Pembaca mampu menuliskan pertanggungjawaban pilihan sistem, lalu menyebutkan dua alasan utamanya.",
        [
            "Alasan bentuk batas dan simetri",
            "Perbandingan panjang langkah",
            "Contoh sabuk pada bola",
        ],
        "Pertanggungjawaban pilihan sistem menyebut dua alasan: bentuk batas yang menjadi konstan dan simetri wilayah yang "
        "sesuai dengan sistem itu. Alasan itu ditulis singkat dan dapat diperiksa.",
        "Pertama sebutkan bentuk batasnya, lalu sebutkan simetrinya, kemudian simpulkan pilihannya, misalnya sabuk pada bola.",
        "Contoh: koordinat bola dipilih karena batas ρ dan φ konstan serta wilayahnya bersimetri terhadap titik asal. Latihan: "
        "tuliskan pertanggungjawaban untuk kasus tabung dengan tutup bola.",
        "Pembahasan tidak membahas perbandingan dengan sistem di luar empat sistem baku; pilihan dibatasi pada empat sistem.",
        "Subbab ini memakai Subbab B dan Subbab A Bab 18.",
        "Mempertanggungjawabkan pilihan dengan alasan kebiasaan, bukan dengan bentuk batas.",
        S2,
    ),
    s(
        "Kasus batas: wilayah yang memerlukan dua sistem",
        "Pembaca mampu mengenali wilayah yang memerlukan dua sistem, lalu memecahnya menjadi dua bagian.",
        [
            "Bagian berbentuk tabung dan bagian berbentuk bola",
            "Pemecahan pada bidang pertemuan",
            "Contoh tabung dengan tutup bola",
        ],
        "Sebagian wilayah tidak efisien dihitung dengan satu sistem karena terdiri atas bagian berbentuk tabung dan bagian "
        "berbentuk bola. Wilayah seperti itu dipecah pada bidang pertemuannya.",
        "Pertama kenali bagian-bagiannya, lalu pilih sistem tiap bagian, kemudian jumlahkan hasilnya, misalnya tabung dengan "
        "tutup bola.",
        "Contoh: tabung berjari-jari 1 dan tinggi 1 dengan tutup setengah bola dihitung dalam silinder lalu bola, hasilnya "
        "5π/3. Latihan: hitung tabung berjari-jari 2 dengan tutup setengah bola.",
        "Pembahasan tidak membahas lebih dari dua bagian; bentuk yang lebih rumit dipecah berulang.",
        "Subbab ini memakai Subbab A sampai E dan menutup studi kasus.",
        "Memaksa satu sistem untuk seluruh wilayah, sehingga muncul batas yang sangat rumit.",
        S3,
    ),
)
