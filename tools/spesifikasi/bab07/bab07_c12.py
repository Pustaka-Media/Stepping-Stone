# -*- coding: utf-8 -*-
"""bab07_c12.py — Bab 12 Buku 07: Komposisi Berlapis dengan Fungsi Invers."""

from _umum import bab, s

BAB = bab(
    "Komposisi Berlapis dengan Fungsi Invers",
    "Bab ini menangani rantai komposisi yang memuat fungsi invers di tengah, termasuk penggabungan dengan "
    "aturan rantai biasa. Kesulitannya bukan pada aturan yang dipakai, melainkan pada urutan lapisan: "
    "fungsi mana yang di luar, mana yang di dalam, dan pada titik mana turunan fungsi dalam harus "
    "dihitung.",
    s(
        "Mengurai lapisan komposisi yang memuat invers",
        "Pembaca mampu mengurai sebuah komposisi berlapis menjadi daftar lapisan dari luar ke dalam, lalu "
        "menandai lapisan yang berupa fungsi invers.",
        [
            "Penandaan lapisan luar, tengah, dan dalam pada satu rumus",
            "Contoh arcsin(x² + 1), ln(arctan x), dan e^{arcsin x}",
            "Daftar lapisan sebagai langkah sebelum menurunkan",
        ],
        "Lapisan komposisi adalah fungsi-fungsi yang tersusun dari luar ke dalam pada satu rumus. Mengurai "
        "lapisan berarti menuliskannya sebagai daftar, sehingga setiap aturan turunan dapat diterapkan pada "
        "lapisan yang tepat.",
        "Pertama tandai fungsi terluar, lalu lapisan berikutnya, kemudian lapisan terdalam, misalnya "
        "ln(arctan x) berlapis ln di luar dan arctan di dalam.",
        "Contoh: arcsin(x² + 1) berlapis arcsin di luar dan x² + 1 di dalam, sedangkan e^{arcsin x} berlapis "
        "eksponensial di luar dan arcsin di dalam. Latihan: uraikan lapisan arctan(√(x + 1)).",
        "Pembahasan tidak mengulang aturan rantai dasar yang sudah dibahas pada Buku 04 Bab 3; yang dilatih "
        "di sini penguraian lapisan yang memuat invers.",
        "Subbab ini memakai pengertian komposisi Buku 01 Bab 17 dan menjadi dasar Subbab B sampai E.",
        "Menganggap lapisan dalam sama dengan lapisan luar, sehingga hanya satu aturan yang diterapkan pada "
        "komposisi yang sebenarnya berlapis dua.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 komposisi "
        "berlapis dengan fungsi invers trigonometri.",
    ),
    s(
        "Aturan rantai berlapis dengan invers di tengah",
        "Pembaca mampu menurunkan komposisi tiga lapis yang memuat fungsi invers di lapisan tengah dengan "
        "mengalikan turunan setiap lapisan.",
        [
            "Perkalian turunan lapisan luar, tengah, dan dalam secara berurutan",
            "Contoh ln(arctan x) yang memberi 1/((1 + x²) arctan x)",
            "Pemeriksaan hasil melalui kesederhanaan bentuk akhirnya",
        ],
        "Aturan rantai berlapis adalah penerapan aturan rantai berulang, sekali untuk setiap lapisan. "
        "Hasilnya berupa perkalian turunan semua lapisan, dievaluasi pada lapisan di bawahnya.",
        "Pertama turunkan lapisan terluar sambil menahan isinya, lalu turunkan lapisan tengah, kemudian "
        "lapisan dalam, lalu kalikan semuanya, misalnya ln(arctan x) menjadi (1/arctan x)·1/(1 + x²).",
        "Contoh: turunan ln(arctan x) adalah 1/((1 + x²) arctan x), dan turunan e^{arcsin x} adalah "
        "e^{arcsin x}/√(1 − x²). Latihan: turunkan arcsin(ln x).",
        "Pembahasan berbatas pada tiga lapisan; komposisi lebih dalam dikerjakan dengan pola yang sama dan "
        "tidak ditambah aturan baru.",
        "Subbab ini memakai hasil Bab 10 dan Bab 11 sebagai turunan lapisan tengah.",
        "Mengalikan turunan lapisan tetapi mengevaluasinya di titik x, bukan pada lapisan di bawahnya, "
        "sehingga bentuk akhirnya salah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 rantai komposisi tiga lapis.",
    ),
    s(
        "Komposisi yang saling membatalkan",
        "Pembaca mampu menyederhanakan komposisi fungsi dan inversnya sebelum menurunkan, lalu membandingkan "
        "hasilnya dengan penurunan tanpa penyederhanaan.",
        [
            "Penyederhanaan sin(arcsin x) menjadi x pada domain yang sah",
            "Penyederhanaan ln(e^x) menjadi x dan e^{ln x} menjadi x untuk x > 0",
            "Contoh perbandingan hasil dengan dan tanpa penyederhanaan",
        ],
        "Komposisi yang saling membatalkan adalah komposisi fungsi dengan inversnya sendiri. Pada domain yang "
        "sah hasilnya kembali menjadi masukan, sehingga turunannya menjadi satu.",
        "Pertama periksa apakah komposisinya benar-benar saling membatalkan pada domain yang dibahas, lalu "
        "sederhanakan, kemudian turunkan hasil sederhananya, misalnya sin(arcsin x) = x sehingga turunannya "
        "1.",
        "Contoh: turunan sin(arcsin x) adalah 1 untuk |x| < 1, sedangkan turunan arcsin(sin x) hanya 1 pada "
        "selang [−π/2, π/2] dan berubah tanda di luarnya. Latihan: turunkan cos(arccos(2x)).",
        "Pembahasan tidak membahas penyederhanaan komposisi yang tidak saling membatalkan; bentuk seperti "
        "itu tetap diturunkan dengan aturan rantai biasa.",
        "Subbab ini memakai sifat saling membatalkan Bab 2 Subbab A dan menjadi bahan pemeriksaan Subbab D.",
        "Menyederhanakan arcsin(sin x) menjadi x untuk semua x, padahal penyederhanaan itu hanya sah pada "
        "selang cabang utama.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 komposisi fungsi dengan inversnya.",
    ),
    s(
        "Pemeriksaan hasil melalui domain dan tanda",
        "Pembaca mampu memeriksa hasil turunan komposisi berlapis dengan menetapkan domainnya dan memeriksa "
        "tanda hasilnya pada beberapa titik.",
        [
            "Penetapan domain hasil turunan dari batas setiap lapisan",
            "Pemeriksaan tanda pada satu titik di setiap penggal domain",
            "Contoh pemeriksaan pada ln(arctan x) yang menuntut x > 0",
        ],
        "Pemeriksaan domain dan tanda adalah cara memastikan hasil turunan komposisi berlapis masuk akal. "
        "Domainnya ditetapkan dari batas semua lapisan, dan tandanya diperiksa pada satu titik di setiap "
        "penggal.",
        "Pertama kumpulkan batas dari setiap lapisan, lalu tentukan domain irisan, kemudian pilih satu titik "
        "uji pada setiap penggal dan periksa tandanya, misalnya ln(arctan x) menuntut arctan x > 0 sehingga "
        "x > 0.",
        "Contoh: turunan ln(arctan x) positif untuk x > 0 karena semua faktornya positif, sedangkan turunan "
        "arcsin(ln x) hanya berlaku untuk 1/e ≤ x ≤ e. Latihan: tentukan domain dan tanda turunan "
        "arctan(√(x − 1)).",
        "Pemeriksaan ini hanya memakai satu titik per penggal; jaminan tanda di seluruh penggal berasal dari "
        "tanda setiap faktor, seperti pada Buku 06 Bab 2.",
        "Subbab ini memakai penetapan domain Buku 01 Bab 12 dan menjadi kebiasaan kerja Bab 18.",
        "Melaporkan hasil turunan tanpa domain, sehingga rumusnya dipakai di luar selang yang sah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 domain hasil "
        "turunan komposisi.",
    ),
    s(
        "Kasus batas: komposisi yang turunannya tidak dapat disederhanakan",
        "Pembaca mampu menangani hasil turunan komposisi yang bentuknya panjang, lalu memutuskan kapan "
        "bentuk itu dibiarkan dan kapan disederhanakan.",
        [
            "Contoh hasil panjang pada arcsin(x/(1 + x²))",
            "Kriteria penyederhanaan: menghilangkan pengulangan, bukan mengejar bentuk pendek",
            "Pemeriksaan bahwa bentuk panjang dan bentuk sederhana bernilai sama",
        ],
        "Hasil yang tidak dapat disederhanakan adalah hasil turunan yang bentuknya panjang dan tidak berubah "
        "menjadi bentuk ringkas. Bentuk semacam itu tetap sah, dan penyederhanaan hanya dilakukan bila "
        "menghilangkan pengulangan.",
        "Pertama turunkan seperti biasa, lalu periksa apakah ada faktor yang sama di pembilang dan penyebut, "
        "kemudian sederhanakan seperlunya, misalnya arcsin(x/(1 + x²)) memberi hasil panjang yang tetap sah "
        "tanpa disederhanakan.",
        "Contoh: turunan arcsin(x/(1 + x²)) memuat √(1 − x²/(1 + x²)²) yang dapat ditulis ulang tetapi tidak "
        "menjadi jauh lebih pendek. Latihan: turunkan arctan(x/(1 − x)) dan putuskan perlunya penyederhanaan.",
        "Pembahasan tidak menuntut satu bentuk akhir tertentu; yang dituntut hanya kesamaan nilai dengan "
        "bentuk bakunya pada titik uji.",
        "Subbab ini menutup Bab 12 dan menyiapkan Bab 13.",
        "Memaksakan penyederhanaan yang salah demi bentuk pendek, sehingga hasilnya tidak lagi bernilai sama "
        "dengan bentuk asalnya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 penanganan hasil turunan yang "
        "panjang.",
    ),
)
