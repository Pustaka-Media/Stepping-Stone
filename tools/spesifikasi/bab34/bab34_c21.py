# -*- coding: utf-8 -*-
"""bab34_c21.py — Bab 21 Buku 34: Studi Kasus: Menganalisis Sinyal Periodik dengan Deret Fourier."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 studi kasus gelombang periodik."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh analisis sinyal berkotak dan pengaruh jumlah suku."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh penyelesaian lengkap satu gelombang."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 pola penyelesaian masalah pendekatan."

BAB = bab(
    "Studi Kasus: Menganalisis Sinyal Periodik dengan Deret Fourier",
    "Bab ini menuntun satu analisis lengkap: dari pembacaan sinyal berbentuk kotak, perhitungan koefisien, sampai penentuan "
    "jumlah suku yang memadai untuk pengamatan tertentu.",
    "Studi kasus dibatasi pada satu sinyal kotak simetris. Pola pengerjaannya dapat dipindahkan ke sinyal lain, tetapi tidak "
    "dibahas sebagai algoritme umum.",
    s(
        "Membaca sinyal dan menetapkan model",
        "Pembaca mampu mengubah keterangan sinyal menjadi fungsi periodik yang siap diolah.",
        ["Tinggi dan lebar pulsa", "Periode", "Penulisan fungsi bagian"],
        "Sinyal kotak digambarkan oleh tinggi pulsa dan lebar pulsanya, sedangkan periodenya menentukan panjang satu gelombang "
        "penuh. Kedua keterangan itu menjadi rumus fungsi bagian pada satu periode.",
        "Baca keterangan sinyal, tulis tinggi dan lebar pulsanya, tentukan periode, lalu susun rumus fungsi bagian.",
        "Contoh: pulsa bernilai 2 selebar setengah periode memberi fungsi bagian bernilai 2 dan 0. Latihan: susun model untuk "
        "sinyal dengan pulsa selebar seperempat periode.",
        "Pembahasan tidak membahas sinyal dengan pulsa bergeser; pulsa dianggap mulai di titik nol.",
        "Subbab ini melanjutkan aplikasi Bab 16 dan membuka studi kasus.",
        "Menetapkan periode dari lebar pulsa sehingga panjang gelombang penuhnya salah.",
        S2,
    ),
    s(
        "Memeriksa simetri dan memilih bentuk deret",
        "Pembaca mampu memilih bentuk deret berdasarkan simetri sinyal yang dimodelkan.",
        ["Simetri terhadap sumbu tegak", "Simetri terhadap titik asal", "Bentuk deret"],
        "Sinyal kotak yang pulsanya simetris terhadap sumbu tegak bersifat genap sehingga deretnya hanya memuat kosinus. Bila "
        "pulsanya digeser menjadi ganjil, deretnya hanya memuat sinus.",
        "Periksa simetri model, tentukan bentuk deret, lalu hitung hanya koefisien yang diperlukan.",
        "Pulsa simetris selebar setengah periode memberi suku tetap 1 dan koefisien kosinus yang lenyap untuk indeks genap. "
        "Latihan: tentukan bentuk deret untuk pulsa yang digeser.",
        "Pembahasan tidak membahas sinyal dengan simetri sebagian; simetri dianggap menyeluruh.",
        "Subbab ini melanjutkan Subbab A dan Bab 5 serta menjadi keputusan bentuk.",
        "Memilih deret sinus untuk sinyal genap sehingga suku tetapnya hilang.",
        S1,
    ),
    s(
        "Menghitung koefisien sinyal kotak",
        "Pembaca mampu menghitung koefisien deret sinyal kotak secara lengkap.",
        ["Suku tetap", "Koefisien kosinus", "Indeks yang lenyap"],
        "Sinyal kotak genap dengan pulsa selebar setengah periode memiliki suku tetap 1 dan koefisien kosinus 2 sin(nπ/2)/(nπ). "
        "Koefisien itu lenyap untuk indeks genap.",
        "Hitung suku tetap, hitung koefisien kosinus, periksa indeks genap, lalu tulis deretnya.",
        "Koefisien pertamanya 2/π dan ketiganya −2/(3π). Latihan: hitung koefisien kelima.",
        "Pembahasan tidak membahas sinyal dengan pulsa tidak simetris; contoh diambil dari pulsa simetris.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan kasus.",
        "Memakai rumus koefisien sinus untuk sinyal genap sehingga hasilnya nol di semua indeks.",
        S3,
    ),
    s(
        "Menentukan jumlah suku untuk pengamatan tertentu",
        "Pembaca mampu menentukan jumlah suku yang memadai untuk pengamatan di titik tertentu.",
        ["Jarak dari loncatan", "Amplitudo harmonik", "Ketelitian yang diminta"],
        "Jumlah suku ditentukan dari jarak titik pengamatan ke loncatan dan dari ketelitian yang diminta. Makin dekat titik ke "
        "loncatan, makin banyak suku yang diperlukan.",
        "Tentukan jarak titik ke loncatan, periksa amplitudo harmonik berikutnya, lalu tetapkan jumlah suku yang memadai.",
        "Pengamatan di titik tengah pulsa cukup dengan lima suku, sedangkan di dekat loncatan diperlukan lebih dari lima puluh "
        "suku. Latihan: tentukan jumlah suku untuk jarak seperdelapan periode.",
        "Pembahasan tidak menyediakan rumus jumlah suku; penetapan dilakukan lewat pemeriksaan beberapa nilai.",
        "Subbab ini melanjutkan Subbab C dan Bab 11 serta menjadi keputusan praktis.",
        "Memakai jumlah suku yang sama untuk semua titik pengamatan tanpa memeriksa jaraknya ke loncatan.",
        S4,
    ),
    s(
        "Menafsirkan hasil analisis sinyal",
        "Pembaca mampu menafsirkan hasil analisis dalam bahasa sinyal.",
        ["Harmonik dominan", "Pengaruh lebar pulsa", "Kesimpulan analisis"],
        "Harmonik dominan menentukan bentuk dasar sinyal, sedangkan lebar pulsa menentukan seberapa cepat amplitudo harmonik "
        "menurun. Kedua hal itu dipakai menyimpulkan gejala sinyal.",
        "Urutkan amplitudo, hubungkan dengan lebar pulsa, lalu tulis kesimpulan analisisnya.",
        "Pulsa selebar setengah periode memberi harmonik ganjil dominan, sedangkan pulsa sempit memberi penurunan yang lebih "
        "lambat. Latihan: tafsirkan sinyal dengan pulsa seperempat periode.",
        "Pembahasan tidak membahas pengaruh fase; tafsiran dibatasi pada amplitudo.",
        "Subbab ini melanjutkan Subbab C dan D serta menjadi penutup kasus.",
        "Menyimpulkan gejala hanya dari satu harmonik tanpa memeriksa kehadiran harmonik lain.",
        S2,
    ),
    s(
        "Menyusun laporan analisis singkat",
        "Pembaca mampu menyusun laporan analisis sinyal beserta batas keberlakuannya.",
        ["Model sinyal", "Bentuk deret", "Batas keberlakuan"],
        "Laporan analisis memuat model sinyal, bentuk deret yang dipilih, koefisien utama, dan batas keberlakuan hasil di dekat "
        "loncatan. Laporan itu memudahkan pemeriksaan ulang.",
        "Tulis model, bentuk deret, koefisien utama, lalu sebutkan batas keberlakuan dan pemeriksaan yang dilakukan.",
        "Contoh: laporan sinyal kotak mencantumkan suku tetap 1 dan koefisien 2/π, −2/(3π), serta catatan lonjakan di dekat "
        "titik ganti. Latihan: susun laporan untuk satu sinyal pilihan.",
        "Pembahasan tidak menyediakan format baku; urutan empat bagian itu dianggap cukup.",
        "Subbab ini menutup Bab 21 dan seluruh rangkaian Buku 34.",
        "Menyerahkan deret tanpa menyebut batas keberlakuannya di dekat loncatan.",
        S1,
    ),
)
