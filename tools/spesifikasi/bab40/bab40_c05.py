# -*- coding: utf-8 -*-
"""bab40_c05.py — Bab 5 Buku 40: Fungsi Tangga dan Model Biaya Diskret."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 fungsi tangga."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan fungsi sepotong."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Step Functions*, fungsi tangga dan penerapannya."
S4 = "Paul's Online Math Notes, *Calculus — Piecewise Functions*, contoh fungsi sepotong."

BAB = bab(
    "Fungsi Tangga dan Model Biaya Diskret",
    "Bab ini memakai fungsi tangga untuk memodelkan besaran diskret seperti biaya bertingkat dan langkah keputusan, beserta "
    "pembacaan grafiknya.",
    "Pembahasan dibatasi pada fungsi tangga dengan sejumlah hingga anak tangga. Fungsi dengan lompatan tak hingga banyaknya tidak "
    "dibahas.",
    s(
        "Menyusun fungsi tangga dari daftar tarif",
        "Pembaca mampu menyusun fungsi tangga dari daftar tarif bertingkat.",
        ["Selang pemakaian", "Tarif tiap selang", "Nilai di titik lompat"],
        "Fungsi tangga disusun dengan menetapkan selang pemakaian dan tarif pada tiap selang. Nilai di titik lompat ditetapkan "
        "secara sepihak agar modelnya tidak mendua.",
        "Daftar selangnya, tetapkan tarifnya, lalu tulis fungsinya beserta nilai di titik lompatnya.",
        "Contoh: tarif 5 untuk seratus satuan pertama, 4 untuk seratus berikutnya, dan 3,5 untuk sisanya memberi biaya 1250 untuk "
        "tiga ratus satuan. Latihan: hitung biaya untuk dua ratus lima puluh satuan.",
        "Pembahasan tidak membahas tarif yang berubah setiap satuan; tarif bertingkat dipakai.",
        "Subbab ini melanjutkan model sederhana Bab 3 dan menjadi model pertama bab ini.",
        "Menjumlahkan tarif berbeda tanpa memeriksa batas tiap selang sehingga biayanya keliru.",
        S3,
    ),
    s(
        "Membaca grafik fungsi tangga",
        "Pembaca mampu membaca grafik fungsi tangga beserta lompatannya.",
        ["Anak tangga", "Lompatan", "Nilai sepihak"],
        "Grafik fungsi tangga berupa anak tangga mendatar dengan lompatan di batas selang. Nilai di titik lompat dibaca dari pihak "
        "yang ditetapkan modelnya.",
        "Gambar anak tangganya, tandai lompatannya, lalu tentukan nilai di titik lompatnya.",
        "Contoh: grafik biaya bertingkat menunjukkan tiga anak tangga dengan kemiringan berbeda. Latihan: gambar grafik untuk tarif "
        "dua tingkat.",
        "Pembahasan tidak membahas grafik berskala; bentuk kualitatif dan nilainya dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi keterampilan membaca.",
        "Membaca nilai di titik lompat dari pihak yang salah sehingga hasilnya berbeda.",
        S4,
    ),
    s(
        "Rata-rata dan total pada model diskret",
        "Pembaca mampu menghitung total dan rata-rata pada model biaya diskret.",
        ["Jumlah per selang", "Rata-rata per satuan", "Perbandingan"],
        "Total biaya dihitung dengan menjumlahkan biaya tiap selang, sedangkan rata-rata per satuan diperoleh dengan membagi total "
        "itu dengan jumlah satuannya. Rata-rata itu menurun ketika jumlahnya bertambah.",
        "Hitung biaya tiap selang, jumlahkan, lalu bagi dengan jumlah satuannya.",
        "Contoh: biaya 1250 untuk tiga ratus satuan memberi rata-rata sekitar 4,1667 per satuan. Latihan: hitung rata-rata untuk "
        "dua ratus satuan.",
        "Pembahasan tidak membahas biaya marginal secara rinci; rata-rata dan total dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi besaran turunan.",
        "Membagi total dengan jumlah selang, bukan dengan jumlah satuannya.",
        S1,
    ),
    s(
        "Model langkah keputusan",
        "Pembaca mampu memakai fungsi tangga untuk model langkah keputusan.",
        ["Ambang keputusan", "Nilai tiap langkah", "Pemeriksaan"],
        "Sebagian keputusan berubah pada ambang tertentu, misalnya potongan harga setelah jumlah tertentu. Fungsi tangga memodelkan "
        "perubahan itu dengan tepat pada ambangnya.",
        "Tetapkan ambangnya, tetapkan nilai pada tiap langkah, lalu periksa nilai di sekitar ambangnya.",
        "Contoh: potongan lima persen berlaku mulai dua ratus satuan sehingga biaya rata-ratanya turun mendadak di ambang itu. "
        "Latihan: susun model untuk potongan bertingkat tiga.",
        "Pembahasan tidak membahas keputusan yang bergantung pada beberapa ambang sekaligus; satu ambang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi penerapan lain.",
        "Menaruh perubahan pada ambang yang salah sehingga grafiknya bergeser.",
        S2,
    ),
    s(
        "Batas model tangga",
        "Pembaca mampu menyebutkan batas penggunaan model fungsi tangga.",
        ["Lompatan mendadak", "Ketidakmulusan", "Pendekatan halus"],
        "Model tangga tidak dapat diturunkan di titik lompatnya sehingga alat kalkulus yang menuntut kemulusan tidak berlaku di "
        "titik itu. Bila perubahan sebenarnya berlangsung halus, model tangga hanya pendekatan kasar.",
        "Periksa letak lompatannya, tentukan alat yang masih berlaku, lalu pertimbangkan pendekatan halus bila perlu.",
        "Contoh: biaya marginal tidak terdefinisi tepat di ambang potongan harga. Latihan: sebutkan dua alat kalkulus yang gagal di "
        "titik lompat.",
        "Pembahasan tidak membahas pendekatan halus secara rinci; batasnya yang ditandai.",
        "Subbab ini menutup Bab 5 dan menyambung ke model periodik Bab 6.",
        "Menurunkan fungsi tangga di titik lompatnya seolah-olah fungsinya mulus.",
        S3,
    ),
)
