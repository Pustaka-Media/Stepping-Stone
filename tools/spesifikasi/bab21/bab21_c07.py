# -*- coding: utf-8 -*-
"""bab21_c07.py — Bab 7 Buku 21: Jembatan ke Medan Vektor dan Pembagian Tugas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 dan §16.2 pembandingan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 medan vektor dan §6.2 integral skalar."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Vector Fields versus Scalar Line Integrals*."

BAB = bab(
    "Jembatan menuju Medan Vektor dan Delegasi ke Buku 24",
    "Bab ini memperkenalkan gagasan kerja sepanjang lintasan sebagai persiapan pembahasan di Buku 24.",
    "Tanpa pembahasan medan vektor, fluks, dan sirkulasi; ketiganya menjadi milik Buku 24 sampai Buku 28.",
    s(
        "Medan skalar dan medan vektor",
        "Pembaca mampu membedakan medan skalar dan medan vektor, lalu menyebutkan contoh masing-masing.",
        [
            "Medan skalar sebagai satu nilai per titik",
            "Medan vektor sebagai arah dan besar per titik",
            "Contoh suhu dan kecepatan aliran",
        ],
        "Medan skalar memberi satu nilai pada setiap titik, sedangkan medan vektor memberi arah dan besar. Integral garis "
        "skalar bekerja pada medan skalar, bukan pada medan vektor.",
        "Pertama tentukan banyak nilai pada tiap titiknya, lalu kenali jenis medannya, kemudian pilih integral yang sesuai, "
        "misalnya suhu dan kecepatan aliran.",
        "Contoh: suhu ruang adalah medan skalar, sedangkan kecepatan aliran air adalah medan vektor. Latihan: tentukan jenis "
        "medan pada tekanan udara dan gaya gravitasi.",
        "Pembahasan tidak membahas operasi turunan pada medan vektor; operasi itu ada pada Buku 24.",
        "Subbab ini memakai fungsi dua dan tiga peubah Buku 15 Bab 1 serta Subbab A Bab 2.",
        "Menganggap medan vektor dapat diintegralkan dengan rumus integral skalar, sehingga hasilnya kehilangan arah.",
        S1,
    ),
    s(
        "Perbedaan unsur ds dan dr",
        "Pembaca mampu membandingkan unsur ds dan dr, lalu menjelaskan pengaruhnya pada hasil integral.",
        [
            "ds sebagai panjang potongan busur",
            "dr sebagai vektor perpindahan potongan",
            "Contoh hasil skalar dan hasil vektor",
        ],
        "Unsur ds berupa panjang sehingga hasil integralnya skalar. Unsur dr berupa vektor sehingga hasil integralnya bergantung "
        "arah dan dapat berubah tanda.",
        "Pertama tentukan unsur yang dipakai, lalu periksa jenis hasilnya, kemudian pilih rumus yang sesuai, misalnya "
        "perbandingan hasil skalar dan vektor.",
        "Contoh: integral f ds memberi skalar, sedangkan integral F · dr memberi skalar yang berubah tanda bila arahnya dibalik. "
        "Latihan: tentukan unsur yang dipakai pada perhitungan usaha.",
        "Pembahasan tidak membahas unsur dr pada permukaan; bentuk itu ada pada buku berikutnya.",
        "Subbab ini memakai Subbab A dan orientasi Bab 5.",
        "Menukar ds dengan dr, sehingga integral skalar ikut berubah tanda saat arahnya dibalik.",
        S2,
    ),
    s(
        "Pembagian tugas dengan Buku 24",
        "Pembaca mampu menyebutkan pembagian tugas dengan Buku 24, lalu menempatkan topik pada buku yang tepat.",
        [
            "Topik yang tetap di buku ini",
            "Topik yang diserahkan ke Buku 24",
            "Contoh usaha dan fluks",
        ],
        "Buku ini menangani integral skalar sepanjang kurva dan pada permukaan. Usaha, sirkulasi, dan fluks diserahkan ke Buku 24 "
        "karena memerlukan medan vektor.",
        "Pertama kenali topiknya, lalu periksa apakah memerlukan arah medan, kemudian tempatkan pada buku yang sesuai, misalnya "
        "usaha dan fluks.",
        "Contoh: massa kawat tetap di buku ini, sedangkan fluks medan melalui permukaan masuk Buku 24. Latihan: tempatkan topik "
        "sirkulasi medan pada buku yang tepat.",
        "Pembahasan tidak membahas isi Buku 24 secara rinci; pembagian tugasnya disebut satu per satu.",
        "Subbab ini memakai Subbab A dan B serta batas berkas Buku 21.",
        "Memasukkan fluks ke buku ini, sehingga muncul pembahasan medan vektor yang belum siap.",
        S3,
    ),
    s(
        "Pembagian tugas dengan Buku 13",
        "Pembaca mampu membedakan luas permukaan benda putar dan luas permukaan parametrik, lalu menempatkannya pada buku yang "
        "tepat.",
        [
            "Luas benda putar sebagai milik Buku 13",
            "Luas permukaan parametrik sebagai milik buku ini",
            "Contoh kerucut dan bola",
        ],
        "Luas permukaan benda putar dihitung dengan rumus khusus pada Buku 13. Luas permukaan parametrik yang memerlukan "
        "integral lipat dibahas pada Bab 9 buku ini.",
        "Pertama periksa apakah permukaannya hasil putar, lalu pilih rumusnya, kemudian tempatkan pada buku yang sesuai, "
        "misalnya kerucut dan bola.",
        "Contoh: luas selimut kerucut hasil putar dihitung dengan rumus Buku 13, sedangkan bola lewat parameterisasi dihitung "
        "di Bab 9. Latihan: tempatkan luas permukaan torus pada buku yang tepat.",
        "Pembahasan tidak membahas torus secara rinci; bentuknya hanya dipakai sebagai contoh penempatan.",
        "Subbab ini memakai Subbab C dan luas benda putar Buku 13 Bab 6.",
        "Menghitung luas permukaan parametrik dengan rumus benda putar, sehingga unsurnya tidak sesuai.",
        S1,
    ),
    s(
        "Peta keputusan sebelum masuk Bab 8",
        "Pembaca mampu memakai peta keputusan, lalu memilih rumus yang tepat untuk soal yang diberikan.",
        [
            "Pertanyaan tentang kurva atau permukaan",
            "Pertanyaan tentang medan skalar atau vektor",
            "Contoh empat jenis soal",
        ],
        "Peta keputusan memeriksa dua hal: objeknya kurva atau permukaan, dan medannya skalar atau vektor. Jawaban kedua "
        "pertanyaan itu menentukan rumus yang dipakai.",
        "Pertama tentukan objeknya, lalu tentukan jenis medannya, kemudian pilih rumusnya, misalnya empat jenis soal.",
        "Contoh: kurva dengan medan skalar memakai ∫f ds, sedangkan kurva dengan medan vektor memakai ∫F · dr. Latihan: pilih "
        "rumus untuk permukaan dengan medan skalar.",
        "Pembahasan tidak membahas soal yang memuat kurva dan permukaan sekaligus; bentuk itu dipecah menjadi dua bagian.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Bab 17.",
        "Memilih rumus permukaan untuk soal kurva karena bentuk soalnya mirip.",
        S2,
    ),
    s(
        "Kasus batas: soal yang tampak milik buku lain",
        "Pembaca mampu mengenali soal yang tampak milik buku lain, lalu memeriksa unsur yang dipakainya.",
        [
            "Soal dengan istilah kerja dan fluks",
            "Pemeriksaan unsur yang diminta",
            "Contoh soal usaha pada pegas",
        ],
        "Sebagian soal memakai istilah yang biasa muncul pada medan vektor, tetapi unsurnya masih skalar. Pemeriksaan dilakukan "
        "pada unsur yang diminta, bukan pada istilahnya.",
        "Pertama periksa unsur yang diminta, lalu periksa jenis medannya, kemudian tentukan buku yang menanganinya, misalnya "
        "usaha pada pegas.",
        "Contoh: soal massa kawat berkepadatan berubah tetap di buku ini meskipun memakai istilah kepadatan linier. Latihan: "
        "periksa soal panjang busur heliks dengan istilah keliling.",
        "Pembahasan tidak membahas soal campuran yang memuat dua buku sekaligus; soal seperti itu dipecah.",
        "Subbab ini memakai Subbab C dan D serta menutup jembatan ke medan vektor.",
        "Memindahkan soal ke buku lain hanya karena istilahnya, sehingga pembahasannya terlambat.",
        S3,
    ),
)
