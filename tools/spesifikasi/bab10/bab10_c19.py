# -*- coding: utf-8 -*-
"""bab10_c19.py — Bab 19 Buku 10: Tinjauan Terpadu Teorema Dasar Kalkulus."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tinjauan Terpadu Teorema Dasar Kalkulus",
    "Bab ini menyusun kembali seluruh isi buku menjadi satu rangkaian kerja: dari jumlah menuju batas, dari batas "
    "menuju akumulasi, lalu dari akumulasi menuju penilaian.",
    s(
        "Rantai gagasan dari jumlah menuju penilaian",
        "Pembaca mampu menjelaskan rantai gagasan buku ini secara utuh, lalu menunjukkan tempat setiap bab di dalam "
        "rantai itu.",
        [
            "Jumlah Riemann sebagai titik tolak",
            "Batas jumlah sebagai definisi integral tentu",
            "Fungsi akumulasi dan penilaian melalui antiturunan",
        ],
        "Buku ini bergerak dari jumlah berhingga menuju batasnya, lalu menghubungkan batas itu dengan antiturunan "
        "melalui teorema dasar. Setiap bab menempati satu mata rantai pada rangkaian itu.",
        "Pertama sebutkan titik tolaknya, lalu sebutkan hasil batasnya, kemudian hubungkan dengan antiturunan, misalnya "
        "jumlah Riemann x² menuju 1/3.",
        "Contoh: jumlah Riemann x² pada [0, 1] menuju 1/3, dan teorema dasar memberi 1/3 melalui x³/3. Latihan: "
        "jelaskan rantai itu untuk x³ pada [0, 2].",
        "Pembahasan tidak menambah gagasan baru; seluruh isinya sudah dibahas pada Bab 1 sampai Bab 17.",
        "Subbab ini merangkum Bab 1 sampai Bab 9 dan menjadi peta bagi subbab berikutnya.",
        "Menghafal rumus penilaian tanpa mengetahui asalnya, sehingga tidak dapat memilih alat saat rumus tidak berlaku.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 ringkasan teorema "
        "dasar.",
    ),
    s(
        "Memilih alat: penilaian, akumulasi, atau numerik",
        "Pembaca mampu memilih alat yang tepat untuk sebuah soal integral tentu, lalu menjelaskan alasan pilihannya.",
        [
            "Penilaian melalui antiturunan untuk integran bersahaja",
            "Akumulasi untuk data laju",
            "Numerik untuk integran tanpa antiturunan tertutup",
        ],
        "Tiga alat itu menutup tiga keadaan berbeda: antiturunan tersedia, data berupa laju, atau antiturunan tidak "
        "tersedia. Pemilihan alat yang tepat menghemat waktu dan menjaga ketelitian.",
        "Pertama periksa ketersediaan antiturunan, lalu periksa bentuk datanya, kemudian pilih alat, misalnya e^{−x²} "
        "memerlukan numerik.",
        "Contoh: ∫₀¹ x² dx dinilai melalui antiturunan, akumulasi laju memakai data, dan ∫₀¹ e^{−x²} dx memerlukan "
        "numerik. Latihan: pilih alat untuk ∫₀¹ sin(x²) dx.",
        "Pembahasan tidak membandingkan ketelitian ketiga alat secara kuantitatif; batas galat sudah dibahas pada Bab "
        "16.",
        "Subbab ini memakai Bab 7, Bab 9, dan Bab 15 dan menjadi inti keputusan.",
        "Memilih penilaian pada integran tanpa antiturunan tertutup, sehingga pekerjaan tidak pernah selesai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.5 pemilihan alat.",
    ),
    s(
        "Pemeriksaan berlapis pada hasil integral tentu",
        "Pembaca mampu memeriksa hasil integral tentu melalui apitan, tanda, dan satuan, lalu menyimpulkan "
        "kelayakannya.",
        [
            "Apitan dari nilai integran",
            "Pemeriksaan tanda terhadap grafik",
            "Pemeriksaan satuan akumulasi",
        ],
        "Pemeriksaan berlapis menangkap kesalahan yang tidak terlihat oleh satu cara. Apitan menguji besarnya, tanda "
        "menguji arah, dan satuan menguji kesesuaian dengan besaran yang diminta.",
        "Pertama apit nilainya, lalu periksa tandanya, kemudian periksa satuannya, misalnya hasil 1/3 untuk x² pada "
        "[0, 1].",
        "Contoh: hasil 1/3 untuk ∫₀¹ x² dx lulus ketiga pemeriksaan. Latihan: periksa hasil 8 untuk ∫₀² x² dx terhadap "
        "apitannya.",
        "Pembahasan tidak menambah pemeriksaan keempat; tiga lapis itu sudah memadai untuk kasus buku ini.",
        "Subbab ini memakai Bab 5, Bab 11, dan Bab 9 Subbab D.",
        "Memeriksa hanya besarnya, sehingga kesalahan tanda dan satuan tetap lolos.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.4 pemeriksaan hasil integral.",
    ),
    s(
        "Perbandingan dua jalur pada soal yang sama",
        "Pembaca mampu menyelesaikan satu soal melalui dua jalur, lalu membandingkan panjang pekerjaan dan "
        "ketelitiannya.",
        [
            "Jalur antiturunan melawan jalur numerik",
            "Kesamaan hasil sebagai pemeriksaan silang",
            "Contoh ∫₁² dx/x",
        ],
        "Dua jalur yang berbeda pada soal yang sama memberi pemeriksaan silang yang kuat. Kesamaan hasilnya menaikkan "
        "keyakinan, sedangkan perbedaan menandakan kekeliruan pada salah satu jalur.",
        "Pertama selesaikan dengan satu jalur, lalu selesaikan dengan jalur lain, kemudian bandingkan hasilnya, misalnya "
        "∫₁² dx/x secara analitik dan numerik.",
        "Contoh: ∫₁² dx/x bernilai ln 2 ≈ 0,693147 secara analitik dan 0,694444 melalui Simpson dengan n = 2. Latihan: "
        "bandingkan kedua jalur untuk ∫₀¹ x³ dx.",
        "Pembahasan tidak membahas perangkat lunak komputer aljabar; penggunaannya menjadi bahan Buku 11 Bab 17.",
        "Subbab ini memakai Bab 16 Subbab A dan menjadi pemeriksaan silang.",
        "Memakai dua jalur yang sesungguhnya sama, sehingga kesalahan yang sama terulang.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 pemeriksaan silang numerik.",
    ),
    s(
        "Peta jalan ke buku berikutnya",
        "Pembaca mampu memetakan pertanyaan yang belum terjawab ke buku lanjutan, lalu memilih buku yang tepat.",
        [
            "Pertanyaan teknik integrasi dan pemiliknya",
            "Pertanyaan selang tak hingga dan pemiliknya",
            "Pertanyaan luas dan volume serta pemiliknya",
        ],
        "Buku ini berhenti pada integral tentu pada selang berhingga dengan integran yang bersahaja. Pertanyaan tentang "
        "teknik, selang tak hingga, dan ukuran geometri dijawab oleh buku berikutnya.",
        "Pertama kumpulkan pertanyaan yang muncul, lalu golongkan, kemudian cocokkan dengan buku lanjutan, misalnya "
        "teknik integrasi masuk Buku 11.",
        "Contoh: teknik integrasi masuk Buku 11, integral tak wajar masuk Buku 12, dan luas serta volume masuk Buku 13. "
        "Latihan: susun peta tiga pertanyaanmu sendiri.",
        "Pembahasan hanya memetakan isi; tidak ada materi baru yang diperkenalkan.",
        "Subbab ini memakai seluruh bab dan menjadi jembatan ke studi kasus Bab 20.",
        "Menganggap buku ini sudah memuat seluruh pemakaian integral, sehingga pembaca berhenti sebelum aplikasinya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), peta isi Bab 5 sampai Bab 8.",
    ),
)
