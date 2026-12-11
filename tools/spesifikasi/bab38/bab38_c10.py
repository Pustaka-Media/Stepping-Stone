# -*- coding: utf-8 -*-
"""bab38_c10.py — Bab 10 Buku 38: Pendahuluan Persamaan Euler untuk Fungsi Dua Peubah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial orde dua."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan integral lipat dua."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Variational Problems in Two Variables*, pengantar variasi dua peubah."
S4 = "Paul's Online Math Notes, *Calculus III — Double Integrals*, integral lipat dua yang dipakai."

BAB = bab(
    "Pendahuluan Persamaan Euler untuk Fungsi Dua Peubah",
    "Bab ini mengangkat gagasan variasi ke fungsi dua peubah dengan persamaan Euler yang sesuai, dibatasi pada satu contoh yang "
    "sudah ditetapkan.",
    "Pembahasan merupakan pengayaan terbatas: penurunan formal hanya untuk fungsional dua peubah pada satu contoh, tanpa "
    "menjanjikan teknik penyelesaian persamaan diferensial parsial umum. Prasyarat turunan parsial dan integral lipat dua "
    "dinyatakan.",
    s(
        "Prasyarat turunan parsial dan integral lipat",
        "Pembaca mampu menyebutkan prasyarat yang diperlukan bab ini.",
        ["Turunan parsial", "Integral lipat dua", "Notasi fungsi dua peubah"],
        "Bab ini memerlukan turunan parsial orde dua dan integral lipat dua atas daerah di bidang. Keduanya dipakai untuk menyusun "
        "fungsional atas fungsi dua peubah.",
        "Daftar prasyaratnya, periksa penguasaannya, lalu lanjutkan ke penyusunan fungsional.",
        "Contoh: fungsional luas permukaan ditulis sebagai integral lipat dua atas daerah parameternya. Latihan: tulis integral "
        "lipat dua untuk luas daerah persegi satuan.",
        "Pembahasan tidak mengulang teknik integral lipat; prasyarat dianggap sudah dikuasai.",
        "Subbab ini melanjutkan fungsional satu peubah Bab 2 dan menetapkan prasyaratnya.",
        "Menuliskan fungsional dua peubah sebagai integral tunggal sehingga daerahnya hilang.",
        S4,
    ),
    s(
        "Fungsional untuk fungsi dua peubah",
        "Pembaca mampu menyusun fungsional untuk fungsi dua peubah pada satu contoh.",
        ["Pembobot dua peubah", "Turunan parsial", "Daerah integrasi"],
        "Fungsional dua peubah memuat pembobot yang bergantung pada fungsi dan kedua turunan parsialnya, lalu diintegralkan atas "
        "daerah di bidang. Contoh bakunya adalah luas permukaan grafik.",
        "Tetapkan pembobotnya, tulis kedua turunan parsialnya, susun integral lipatnya, lalu tentukan daerahnya.",
        "Contoh: luas permukaan grafik fungsi dua peubah ditulis dengan akar satu tambah kuadrat kedua turunan parsialnya. "
        "Latihan: tulis fungsional untuk grafik fungsi konstan.",
        "Pembahasan tidak membahas fungsional dengan turunan parsial orde dua; orde satu dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh utama bab.",
        "Melewatkan salah satu turunan parsial sehingga pembobotnya keliru.",
        S1,
    ),
    s(
        "Persamaan Euler dua peubah",
        "Pembaca mampu menuliskan bentuk persamaan Euler untuk fungsi dua peubah.",
        ["Turunan parsial pembobot", "Turunan terhadap koordinat", "Bentuk akhir"],
        "Persamaan Euler dua peubah menyatakan bahwa jumlah turunan parsial dari turunan pembobot terhadap masing-masing turunan "
        "parsial fungsi sama dengan turunan pembobot terhadap fungsinya. Bentuknya menyerupai persamaan satu peubah dengan dua "
        "suku tambahan.",
        "Tulis bentuk persamaannya, jelaskan tiap sukunya, lalu periksa pada contoh yang sudah ditetapkan.",
        "Contoh: pada pembobot luas permukaan, persamaannya menjadi persamaan diferensial parsial yang rumit. Latihan: tulis "
        "bentuk persamaan untuk pembobot yang hanya memuat kedua turunan parsialnya.",
        "Pembahasan tidak menyelesaikan persamaan diferensial parsial yang muncul; penulisannya yang dilatih.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab.",
        "Menjumlahkan suku turunan parsial tanpa memperhatikan koordinatnya.",
        S3,
    ),
    s(
        "Contoh permukaan minimal",
        "Pembaca mampu menjelaskan contoh permukaan minimal secara kualitatif.",
        ["Bentuk pelana", "Kelengkungan rata-rata", "Perbandingan dengan satu peubah"],
        "Permukaan dengan luas terkecil yang dibatasi suatu lengkung tertutup disebut permukaan minimal. Contohnya berupa bentuk "
        "pelana yang kelengkungan rata-ratanya nol di setiap titik.",
        "Kenali lengkung batasnya, hubungkan dengan syarat kelengkungan, lalu bandingkan dengan kurva rantai satu peubah.",
        "Contoh: selaput sabun yang terbentang pada kerangka kawat berbentuk permukaan minimal. Latihan: sebutkan perbedaan "
        "permukaan minimal dengan kurva rantai.",
        "Pembahasan tidak membahas penyelesaian permukaan minimal secara analitis; gambaran kualitatifnya dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi contoh pengayaan.",
        "Menganggap permukaan minimal selalu berupa bidang datar.",
        S2,
    ),
    s(
        "Batas pengayaan ini",
        "Pembaca mampu menyebutkan batas pengayaan bab ini.",
        ["Satu contoh", "Tanpa teknik umum", "Arah lanjutan"],
        "Bab ini hanya menurunkan bentuk persamaan pada satu contoh dan tidak menyediakan teknik umum penyelesaian persamaan "
        "diferensial parsial. Pembahasan lanjut menjadi urusan cabang Persamaan Diferensial.",
        "Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan arah lanjutannya.",
        "Contoh: bentuk persamaan sudah diperoleh, tetapi cara menyelesaikannya belum. Latihan: sebutkan dua hal yang perlu "
        "dipelajari lanjut.",
        "Pembahasan tidak membahas teori persamaan diferensial parsial; batasnya yang ditandai.",
        "Subbab ini menutup Bab 10 dan menyambung ke fungsi dengan turunan kedua Bab 11.",
        "Menganggap bab ini sudah memberi cara menyelesaikan semua masalah dua peubah.",
        S1,
    ),
)
