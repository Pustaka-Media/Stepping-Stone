# -*- coding: utf-8 -*-
"""bab34_c07.py — Bab 7 Buku 34: Perilaku Deret pada Titik Ketidaklanjutan."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 perilaku deret di titik loncatan."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan nilai rata-rata di titik ketidaklanjutan."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh deret terpotong di sekitar loncatan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan sisa deret sebagai pembanding kasar."

BAB = bab(
    "Perilaku Deret pada Titik Ketidaklanjutan",
    "Bab ini memusatkan perhatian pada titik tempat fungsi meloncat, tempat deret terpotong memperlihatkan gejala yang tidak "
    "muncul di selang kontinu.",
    "Pembahasan bersifat gejala dan pengukuran. Analisis lonjakan secara analitis diserahkan pada kajian lanjut.",
    s(
        "Loncatan berhingga dan nilai deretnya",
        "Pembaca mampu menentukan nilai deret di titik loncatan berhingga.",
        ["Limit kiri dan kanan", "Rata-rata", "Nilai yang berbeda dari fungsi"],
        "Pada loncatan berhingga, deret menuju rata-rata limit kiri dan kanannya. Nilai itu dapat berbeda dari nilai fungsi "
        "yang didefinisikan di titik tersebut.",
        "Hitung kedua limit, ambil rata-ratanya, lalu bandingkan dengan nilai fungsi yang tertulis di titik itu.",
        "Contoh: gelombang persegi dengan nilai 1 dan −1 memiliki nilai deret 0 di titik loncatan. Latihan: tentukan nilai "
        "deret bila loncatannya dari 2 ke 6.",
        "Pembahasan tidak membahas loncatan tak berhingga; loncatan dianggap berhingga.",
        "Subbab ini melanjutkan syarat kekonvergenan Bab 6 dan menjadi dasar bab ini.",
        "Menganggap deret meloncat mengikuti fungsi sehingga nilainya didefinisikan sebagai nilai fungsi.",
        S2,
    ),
    s(
        "Gejala lonjakan di dekat titik loncatan",
        "Pembaca mampu menunjukkan bahwa deret terpotong melampaui nilai fungsi di dekat loncatan.",
        ["Deret terpotong", "Nilai maksimum berlebih", "Sifat yang tidak hilang"],
        "Di dekat titik loncatan, deret terpotong naik melebihi nilai fungsi sebelum berbalik. Lonjakan itu tidak hilang "
        "ketika jumlah suku ditambah, hanya menyempit ke sekitar titik loncatan.",
        "Hitung deret terpotong di beberapa titik dekat loncatan, catat nilai terbesarnya, lalu bandingkan untuk jumlah suku "
        "berbeda.",
        "Contoh: gelombang persegi dengan 101 suku mencapai 1,1784 di dekat loncatan, sedangkan nilai fungsinya 1. Latihan: "
        "bandingkan dengan 11 suku.",
        "Pembahasan tidak menurunkan nilai lonjakan secara analitis; nilainya diukur dari hitungan.",
        "Subbab ini melanjutkan Subbab A dan menjadi gejala khas deret Fourier.",
        "Menganggap lonjakan dapat dihilangkan dengan menambah suku tanpa batas.",
        S3,
    ),
    s(
        "Mengukur besar lonjakan",
        "Pembaca mampu mengukur besar lonjakan relatif terhadap tinggi loncatan.",
        ["Nilai puncak", "Tinggi loncatan", "Nisbah tetap"],
        "Lonjakan mencapai kira-kira 1,1789 kali tinggi loncatan, berapa pun jumlah suku yang dipakai. Nisbah itu tetap "
        "sehingga lonjakan tidak dapat dihilangkan dengan menambah suku.",
        "Ukur nilai puncak, bagi dengan tinggi loncatan, lalu bandingkan hasilnya untuk beberapa jumlah suku.",
        "Contoh: puncak 1,1784 pada loncatan berukuran 2 dari −1 ke 1 memberi nisbah 1,089 terhadap setengah loncatan. "
        "Latihan: hitung nisbah untuk loncatan berukuran 4.",
        "Pembahasan tidak membahas nilai nisbah secara analitis; nisbah diukur dari hitungan.",
        "Subbab ini melanjutkan Subbab B dan menjadi ukuran kuantitatif gejala.",
        "Mengira nisbah lonjakan bergantung pada jumlah suku sehingga hasilnya dianggap kesalahan hitung.",
        S1,
    ),
    s(
        "Pengaruh jumlah suku pada penyempitan lonjakan",
        "Pembaca mampu menunjukkan bagaimana lonjakan menyempit ketika jumlah suku ditambah.",
        ["Lebar lonjakan", "Titik yang terpengaruh", "Kesimpulan praktis"],
        "Menambah jumlah suku tidak menghilangkan lonjakan, tetapi menyempitkan daerah yang terpengaruh. Di luar daerah "
        "sempit itu, deret terpotong mendekati fungsi dengan sangat rapat.",
        "Hitung deret terpotong pada beberapa jarak dari loncatan, bandingkan untuk dua jumlah suku, lalu simpulkan "
        "penyempitannya.",
        "Contoh: dengan 11 suku lonjakan terasa sampai jarak sekitar 0,4 dari loncatan, sedangkan dengan 101 suku hanya sampai 0,05. "
        "Latihan: perkirakan jarak untuk 51 suku.",
        "Pembahasan tidak membahas laju penyempitan secara formal; pengamatan jarak dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran praktis.",
        "Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan.",
        S4,
    ),
    s(
        "Kapan lonjakan tidak menjadi masalah",
        "Pembaca mampu menilai apakah lonjakan perlu diperhatikan pada suatu pemakaian.",
        ["Keperluan ketelitian", "Jarak dari loncatan", "Pemilihan jumlah suku"],
        "Lonjakan tidak menjadi masalah bila pengamatan dilakukan jauh dari titik loncatan atau bila ketelitian yang diminta "
        "longgar. Lonjakan menjadi masalah bila nilai tepat di dekat loncatan harus ditaksir.",
        "Periksa jarak titik pengamatan ke loncatan, periksa ketelitian yang diminta, lalu tentukan jumlah suku yang memadai.",
        "Contoh: pada x = 1,5 dengan loncatan di 0, deret 11 suku sudah rapat. Latihan: tentukan jumlah suku untuk x = 0,1.",
        "Pembahasan tidak membahas peredaman lonjakan; jumlah suku dipakai sebagai satu-satunya kendali.",
        "Subbab ini menutup Bab 7 dan menyambung ke ekstensi setengah periode Bab 8.",
        "Memakai jumlah suku sangat besar untuk mengatasi lonjakan di titik yang sebenarnya jauh.",
        S2,
    ),
)
