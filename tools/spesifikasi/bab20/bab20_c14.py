# -*- coding: utf-8 -*-
"""bab20_c14.py — Bab 14 Buku 20: Kesalahan Umum Konversi, Batas, dan Tanda Koordinat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 kesalahan umum."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 pemeriksaan konversi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors in Curvilinear Coordinates*."

BAB = bab(
    "Kesalahan Umum Konversi, Batas, dan Tanda Koordinat",
    "Bab ini menghimpun kesalahan seperti lupa faktor Jacobian dan tertukarnya selang sudut.",
    "Tanpa pembahasan galat pembulatan; bab ini dibatasi pada kekeliruan struktur konversi dan batas.",
    s(
        "Lupa faktor Jacobian",
        "Pembaca mampu mengenali kelalaian faktor Jacobian, lalu memperbaikinya lewat pemeriksaan nilai.",
        [
            "Gejala hasil terlalu kecil",
            "Pemeriksaan dengan rumus bangun yang sudah dikenal",
            "Contoh cakram satuan bernilai 1 bukan π",
        ],
        "Kelalaian faktor Jacobian membuat hasilnya terlalu kecil dan tidak sesuai rumus bangun yang dikenal. Gejalanya "
        "langsung terlihat bila wilayahnya berupa cakram atau bola.",
        "Pertama periksa unsur luas atau volumenya, lalu bandingkan hasilnya dengan rumus bangun, kemudian tambahkan faktornya, "
        "misalnya cakram satuan.",
        "Contoh: cakram satuan memberi 1 tanpa faktor r, sedangkan nilai yang benar π. Latihan: perbaiki hasil 2 untuk bola "
        "satuan.",
        "Pembahasan tidak membahas faktor yang hanya berlaku pada sebagian wilayah; faktor selalu dikalikan pada seluruh "
        "integral.",
        "Subbab ini memakai Bab 12 dan pemeriksaan Bab 13.",
        "Menambahkan faktor Jacobian sebagai suku tambahan, bukan sebagai pengali unsur luas.",
        S1,
    ),
    s(
        "Selang sudut yang tertukar",
        "Pembaca mampu mengenali selang sudut tertukar, lalu memperbaikinya dengan melihat kuadran wilayahnya.",
        [
            "Gejala hasil negatif atau terlalu besar",
            "Pemeriksaan kuadran wilayah",
            "Contoh daerah kuadran kedua",
        ],
        "Selang sudut yang tertukar menghasilkan luas negatif atau wilayah yang salah. Kuadran wilayahnya menjadi patokan "
        "untuk memperbaiki selang itu.",
        "Pertama periksa kuadran wilayahnya, lalu bandingkan dengan selang yang dipakai, kemudian perbaiki, misalnya daerah "
        "kuadran kedua.",
        "Contoh: daerah kuadran kedua memakai selang π/2 sampai π, bukan 0 sampai π/2. Latihan: perbaiki selang untuk daerah "
        "kuadran keempat.",
        "Pembahasan tidak membahas sudut di luar selang 0 sampai 2π; sudut selalu dinyatakan dalam selang itu.",
        "Subbab ini memakai Subbab A Bab 1 dan Subbab A Bab 3.",
        "Memakai selang 0 sampai 2π untuk semua wilayah, sehingga daerah di luar wilayahnya ikut terhitung.",
        S2,
    ),
    s(
        "Menukar kolatitud dengan azimut",
        "Pembaca mampu membedakan kolatitud dari azimut, lalu memperbaiki batas yang tertukar.",
        [
            "Kolatitud diukur dari sumbu z",
            "Azimut diukur pada bidang xy",
            "Contoh titik (2, 0, π/2)",
        ],
        "Kolatitud diukur dari sumbu z positif, sedangkan azimut diukur pada bidang xy. Menukar keduanya memindahkan titik ke "
        "kedudukan yang sama sekali berbeda.",
        "Pertama periksa sumbu acuan tiap sudut, lalu cocokkan dengan nilainya, kemudian perbaiki penulisannya, misalnya titik "
        "(2, 0, π/2).",
        "Contoh: titik (2, 0, π/2) berada pada bidang xy, sedangkan (2, π/2, 0) berada pada sumbu z. Latihan: tentukan letak "
        "titik (3, π/2, π/2).",
        "Pembahasan tidak membahas penamaan sudut pada buku lain; penamaan di sini tetap θ untuk azimut.",
        "Subbab ini memakai Subbab A Bab 7 dan Subbab E Bab 7.",
        "Membaca sudut dari bidang xy sebagai kolatitud, sehingga ketinggian titiknya terbalik.",
        S3,
    ),
    s(
        "Batas r yang bernilai negatif",
        "Pembaca mampu mendeteksi batas r negatif, lalu mempersempit selang sudutnya.",
        [
            "Gejala batas r negatif di sebagian selang",
            "Penyempitan selang sudut",
            "Contoh batas r = 2 cos θ",
        ],
        "Batas r yang bernilai negatif pada sebagian selang menandakan selang sudutnya terlalu lebar. Jari-jari kutub tidak "
        "boleh negatif pada batas integral.",
        "Pertama periksa tanda batas r-nya, lalu cari selang yang membuatnya tak negatif, kemudian persempit selangnya, "
        "misalnya 2 cos θ.",
        "Contoh: batas r = 2 cos θ hanya tak negatif pada −π/2 ≤ θ ≤ π/2 sehingga selang lain harus dibuang. Latihan: tentukan "
        "selang sah untuk r = 1 + 2 cos θ.",
        "Pembahasan tidak membahas batas yang berubah tanda tanpa mengubah bentuk kurvanya; bentuk itu dipecah.",
        "Subbab ini memakai Subbab D Bab 10 dan Subbab B Bab 1.",
        "Membiarkan batas r negatif lalu melaporkan luas negatif sebagai hasil akhir.",
        S1,
    ),
    s(
        "Integran yang masih memuat peubah kartesius",
        "Pembaca mampu mengenali integran yang belum dikonversi, lalu melengkapinya.",
        [
            "Gejala hasil yang bergantung x atau y",
            "Pemeriksaan peubah pada integran dan batas",
            "Contoh integran x y pada koordinat kutub",
        ],
        "Integran yang masih memuat x atau y menandakan konversinya belum selesai. Hal yang sama berlaku pada batas yang "
        "seharusnya sudah berbentuk r, θ, atau φ.",
        "Pertama periksa peubah pada integrannya, lalu periksa batasnya, kemudian lengkapi konversinya, misalnya integran x y.",
        "Contoh: integran x y pada koordinat kutub menjadi r² cos θ sin θ. Latihan: ubah integran x + y pada koordinat kutub.",
        "Pembahasan tidak membahas integran yang sengaja ditulis campuran; bentuk seperti itu tidak dipakai.",
        "Subbab ini memakai Subbab B Bab 3 dan Subbab B Bab 8.",
        "Membiarkan peubah kartesius pada batas, sehingga integralnya tidak dapat dievaluasi.",
        S2,
    ),
    s(
        "Menyimpulkan hasil tanpa taksiran",
        "Pembaca mampu memeriksa hasil dengan taksiran, lalu menolak hasil di luar selangnya.",
        [
            "Taksiran dari luas atau volume bangun pembanding",
            "Pemeriksaan satuan hasil",
            "Contoh volume tabung 12π",
        ],
        "Hasil konversi sebaiknya diperiksa dengan taksiran dari bangun pembanding dan satuannya. Hasil di luar selang "
        "taksiran pasti keliru.",
        "Pertama tentukan bangun pembandingnya, lalu hitung taksirannya, kemudian bandingkan hasilnya, misalnya tabung "
        "bervolume 12π.",
        "Contoh: volume tabung 12π masuk akal karena terletak antara volume kerucut dan tabung yang memuatnya. Latihan: periksa "
        "hasil 60 untuk tabung berjari-jari 2 dan tinggi 3.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran dipakai sebagai penyaring kekeliruan besar.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian kesalahan konversi.",
        "Menerima jawaban akhir tanpa pemeriksaan taksiran maupun satuan.",
        S3,
    ),
)
