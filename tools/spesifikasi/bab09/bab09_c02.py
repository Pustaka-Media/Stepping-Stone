# -*- coding: utf-8 -*-
"""bab09_c02.py — Bab 2 Buku 09: Notasi Integral Tak Tentu dan Keluarga Solusi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Notasi Integral Tak Tentu dan Keluarga Solusi",
    "Bab ini memperkenalkan tanda integral, lambang diferensial, dan cara membaca keduanya sebagai satu "
    "perintah. Notasi yang dibaca dengan benar mencegah dua kesalahan yang paling sering muncul pada bab "
    "berikutnya.",
    s(
        "Membaca lambang integral tak tentu dan diferensial",
        "Pembaca mampu membaca ∫f(x) dx sebagai perintah mencari seluruh antiturunan f, lalu menjelaskan "
        "peran setiap bagian lambangnya.",
        [
            "Tanda integral, integran, dan diferensial dx sebagai satu kesatuan",
            "Mengapa dx wajib ditulis dan bukan hiasan",
            "Contoh pembacaan ∫3x² dx",
        ],
        "Notasi ∫f(x) dx menyatakan himpunan seluruh antiturunan f terhadap x. Tanda ∫ menandai operasi "
        "balik, f(x) adalah integran yang dicari antiturunannya, dan dx menyatakan peubah integrasi.",
        "Pertama tandai peubah integrasinya, lalu cari antiturunan terhadap peubah itu, kemudian tambahkan "
        "konstanta dan tuliskan dalam notasi yang sama, misalnya ∫3x² dx menghasilkan x³ + C.",
        "Contoh: ∫3x² dx = x³ + C dan diperiksa dengan menurunkan x³. Latihan: tuliskan hasil ∫2x dx beserta "
        "pemeriksaannya.",
        "Pembahasan belum menafsirkan dx sebagai diferensial tersendiri; tafsiran itu baru dipakai pada "
        "Buku 11 Bab 3.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi dasar penulisan seluruh bab berikutnya.",
        "Menghilangkan dx ketika menuliskan soal, sehingga peubah integrasinya tidak jelas dan hasil tidak "
        "dapat diperiksa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 notasi "
        "integral tak tentu.",
    ),
    s(
        "Peubah integrasi dan salah tulis peubah",
        "Pembaca mampu membedakan integran yang memuat peubah integrasi dari yang memperlakukannya sebagai "
        "konstanta, lalu menuliskan hasil yang tepat.",
        [
            "Peubah integrasi sebagai penentu hasil",
            "Perlakuan konstanta terhadap peubah lain",
            "Contoh ∫t² dt, ∫a² da, dan ∫t² da",
        ],
        "Peubah integrasi menentukan terhadap apa antiturunan dicari. Lambang lain di dalam integran "
        "diperlakukan sebagai konstanta, sehingga hasilnya berbeda secara mendasar.",
        "Pertama periksa huruf setelah d, lalu tentukan mana yang konstanta, kemudian integrasikan, misalnya "
        "∫t² da menghasilkan a t² karena a peubah integrasinya.",
        "Contoh: ∫t² dt = t³/3 + C, sedangkan ∫t² da = a t² + C. Latihan: bandingkan ∫x dt dengan ∫x dx.",
        "Pembahasan tidak membahas integral lipat dengan lebih dari satu diferensial; bentuk itu menjadi "
        "bahan Buku 19.",
        "Subbab ini memakai Subbab A dan menjadi peringatan bagi Bab 18 Subbab A.",
        "Menganggap semua huruf di dalam integran sebagai peubah integrasi, sehingga konstanta ikut "
        "diintegrasikan.",
        "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 peubah integrasi.",
    ),
    s(
        "Keluarga kurva dan arti grafik konstanta integrasi",
        "Pembaca mampu menggambarkan keluarga kurva antiturunan sebagai salinan yang bergeser tegak, lalu "
        "menjelaskan peran konstanta pada gambar.",
        [
            "Konstanta integrasi sebagai geseran tegak",
            "Kurva-kurva keluarga tidak pernah berpotongan",
            "Contoh keluarga x² + C untuk C = −1, 0, 1, 2",
        ],
        "Keluarga antiturunan tampak sebagai satu kurva yang digeser naik atau turun. Karena geserannya tegak "
        "dan jaraknya tetap, anggota keluarga tidak pernah saling memotong.",
        "Pertama gambar satu anggota, lalu salin dengan geseran tegak sebesar beberapa nilai C, kemudian "
        "periksa bahwa jarak tegak antarkurva tetap, misalnya x² digeser menjadi x² + 1 dan x² − 1.",
        "Contoh: keluarga x² + C untuk C = −1, 0, 1, 2 menghasilkan empat parabola sejajar yang tidak "
        "berpotongan. Latihan: gambar tiga anggota keluarga x³/3 + C.",
        "Pembahasan hanya membahas geseran tegak; perubahan bentuk kurva akibat konstanta di dalam fungsi "
        "bukan lagi anggota keluarga yang sama.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi bahan Bab 16.",
        "Menggeser kurva ke kiri atau ke kanan saat menggambar konstanta, padahal konstanta integrasi "
        "menggeser secara tegak.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 keluarga kurva antiturunan.",
    ),
    s(
        "Membedakan integral tak tentu dari integral tentu",
        "Pembaca mampu menyatakan bahwa integral tak tentu menghasilkan fungsi sedangkan integral tentu "
        "menghasilkan bilangan, lalu menjelaskan akibat salah bacanya.",
        [
            "Hasil berupa fungsi dengan konstanta melawan hasil berupa bilangan",
            "Batas bawah dan atas sebagai penanda integral tentu",
            "Contoh ∫2x dx dan ∫₀¹ 2x dx",
        ],
        "Integral tentu memuat batas dan menghasilkan bilangan, sedangkan integral tak tentu tidak memuat "
        "batas dan menghasilkan keluarga fungsi. Keduanya dihitung dengan alat berbeda walaupun lambangnya "
        "mirip.",
        "Pertama periksa ada atau tidaknya batas pada lambang, lalu tentukan jenis hasilnya, kemudian pilih "
        "alat yang sesuai, misalnya ∫₀¹ 2x dx menghasilkan 1 tanpa konstanta.",
        "Contoh: ∫2x dx = x² + C berupa fungsi, sedangkan ∫₀¹ 2x dx = 1 berupa bilangan. Latihan: sebutkan "
        "jenis hasil ∫₀² 3x² dx tanpa menghitungnya.",
        "Pembahasan hanya menegaskan perbedaan hasil; cara menghitung integral tentu dibahas sepenuhnya pada "
        "Buku 10.",
        "Subbab ini memakai Subbab A dan menjadi jembatan ke Buku 10 Bab 1.",
        "Menambahkan konstanta C pada hasil integral tentu, padahal hasilnya bilangan tunggal yang tidak "
        "memuat konstanta.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 perbedaan integral tentu dan "
        "tak tentu.",
    ),
    s(
        "Kasus batas: notasi yang benar tetapi hasil salah",
        "Pembaca mampu membedakan kesalahan notasi dari kesalahan hitung, lalu memilih pemeriksaan yang tepat "
        "untuk masing-masing.",
        [
            "Gejala kesalahan notasi dan gejala kesalahan hitung",
            "Pemeriksaan melalui penurunan ulang",
            "Contoh ∫x² dx = x³/2 + C yang notasinya rapi tetapi salah",
        ],
        "Notasi yang rapi tidak menjamin hasil yang benar. Pemeriksaan yang paling murah adalah menurunkan "
        "kembali hasilnya, karena langkah itu menangkap kedua jenis kesalahan sekaligus.",
        "Pertama periksa kelengkapan notasi, lalu turunkan hasilnya, kemudian bandingkan dengan integran, "
        "misalnya x³/2 diturunkan menjadi 3x²/2 yang tidak sama dengan x².",
        "Contoh: ∫x² dx = x³/2 + C tampak rapi, tetapi turunannya 3x²/2, bukan x², sehingga hasilnya salah. "
        "Latihan: periksa ∫x³ dx = x⁴ + C dengan cara yang sama.",
        "Pembahasan tidak membahas penyebab kesalahan hitung satu per satu; daftarnya disusun pada Bab 18.",
        "Subbab ini menutup Bab 2 dan menjadi pengantar pemeriksaan Bab 10.",
        "Memeriksa hasil hanya dari kerapian tulisannya, sehingga kesalahan koefisien lolos tanpa terdeteksi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan "
        "hasil integral.",
    ),
)
