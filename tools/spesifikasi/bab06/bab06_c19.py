# -*- coding: utf-8 -*-
"""bab06_c19.py — Bab 19 Buku 06: Aplikasi Analisis Kualitatif dalam Model Terapan."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Analisis Kualitatif dalam Model Terapan",
    "Bab ini memakai seluruh alat analisis kualitatif pada model yang berasal dari bidang lain, yaitu "
    "farmakokinetik, pendinginan, pertumbuhan populasi, dan biaya rata-rata. Pertanyaannya bukan "
    "\u201cberapa nilai terbaik\u201d seperti pada Buku 05, melainkan \u201cbagaimana bentuk perilaku "
    "model itu dan pada keadaan apa bentuknya berubah\u201d.",
    s(
        "Model kadar obat: puncak, waktu puncak, dan ekor kurva",
        "Pembaca mampu membaca model kadar obat sebagai fungsi waktu, lalu menetapkan waktu puncak dan "
        "bentuk ekor kurvanya secara kualitatif.",
        [
            "Model C(t) = A t e^{−kt} sebagai bentuk kadar obat sesudah dosis tunggal",
            "Waktu puncak t = 1/k yang tidak bergantung pada besarnya dosis",
            "Ekor kurva yang menuju nol sehingga kadarnya habis dalam waktu lama",
        ],
        "Model kadar obat adalah fungsi yang menyatakan besarnya kadar zat dalam darah pada waktu t. "
        "Bentuk A t e^{−kt} naik dari nol, mencapai puncak, lalu menurun menuju nol tanpa pernah "
        "mencapainya.",
        "Pertama turunkan C terhadap t, lalu selesaikan C′(t) = 0 untuk memperoleh waktu puncak, kemudian "
        "periksa perilaku ujungnya, misalnya C(t) = A t e^{−kt} memberi C′(t) = A e^{−kt}(1 − kt) "
        "sehingga puncaknya di t = 1/k.",
        "Contoh: dengan A = 20 dan k = 0,5 kadar memuncak pada t = 2 jam dengan nilai 20 · 2 · e^{−1} ≈ "
        "14,7 satuan, lalu menurun menuju nol. Latihan: tentukan waktu puncak dan tinggi puncak model "
        "C(t) = 30 t e^{−0,3t}.",
        "Pembahasan hanya membaca bentuk kurva model; penaksiran parameter dari data pasien dan "
        "perhitungan luas di bawah kurva berada di luar cakupan buku ini.",
        "Subbab ini memakai Bab 11 Subbab A dan menjadi contoh penerapan urutan baku Bab 14.",
        "Menyimpulkan kadar tertinggi terjadi pada dosis terbesar, padahal waktu puncaknya ditentukan "
        "tetapan laju k, bukan besarnya dosis.",
        "Rowland dan Tozer, *Clinical Pharmacokinetics and Pharmacodynamics* 4e, Lippincott (2011), Bab 2 "
        "bentuk kurva kadar-waktu sesudah dosis tunggal.",
    ),
    s(
        "Model pendinginan dan pendekatan menuju suhu sekitar",
        "Pembaca mampu membaca model pendinginan sebagai fungsi yang turun menuju suhu sekitar, lalu "
        "menjelaskan mengapa suhu itu hanya didekati.",
        [
            "Model T(t) = Ts + (T0 − Ts) e^{−kt}",
            "Asimtot datar pada suhu sekitar Ts",
            "Pengaruh tetapan k pada kecepatan pendinginan tanpa mengubah suhu akhir",
        ],
        "Model pendinginan adalah fungsi yang menyatakan suhu benda terhadap waktu ketika benda itu "
        "dibiarkan di lingkungan bersuhu tetap. Bentuknya menurun secara eksponensial dan mendekati suhu "
        "lingkungan sebagai asimtot datar.",
        "Pertama kenali suhu awal dan suhu lingkungan, lalu periksa arah turunnya, kemudian tetapkan "
        "asimtot datarnya, misalnya T(t) = 25 + 75 e^{−0,05t} turun dari 100 menuju 25.",
        "Contoh: T(t) = 25 + 75 e^{−0,05t} menurun dari 100 derajat pada t = 0 dan mendekati 25 derajat "
        "tanpa pernah mencapainya. Latihan: tentukan asimtot datar dan arah model "
        "T(t) = 20 + 60 e^{−0,2t}.",
        "Pembahasan tidak menurunkan hukum pendinginan dari azas fisika; yang dibahas hanya bentuk "
        "kurvanya, sedangkan penurunan persamaan diferensialnya menjadi bahan Buku 35.",
        "Subbab ini memakai asimtot datar Bab 6 dan kemonotonan Bab 3 pada fungsi eksponensial.",
        "Menyimpulkan suhu benda akan turun di bawah suhu lingkungan karena kurva terus menurun pada "
        "gambar yang jendelanya terlalu pendek.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 model pendinginan dan asimtot "
        "datarnya.",
    ),
    s(
        "Model pertumbuhan logistik dan titik beloknya",
        "Pembaca mampu membaca model pertumbuhan logistik, lalu menetapkan titik beloknya sebagai titik "
        "laju pertumbuhan tercepat.",
        [
            "Model N(t) = K/(1 + a e^{−rt}) dengan K sebagai daya tampung",
            "Titik belok di N = K/2 sebagai tempat pertumbuhan tercepat",
            "Dua asimtot datar: nol di masa lalu dan K di masa depan",
        ],
        "Model logistik adalah fungsi pertumbuhan yang mula-mula naik cepat lalu melambat dan mendekati "
        "daya tampung K. Kurvanya berbentuk huruf S dengan titik belok di tengah, yaitu pada N = K/2.",
        "Pertama tentukan daya tampung K, lalu periksa titik belok dari f″ = 0, kemudian tetapkan arah "
        "pertumbuhan sebelum dan sesudahnya, misalnya N(t) = K/(1 + a e^{−rt}) mempunyai titik belok di "
        "N = K/2.",
        "Contoh: dengan K = 1000, a = 19, dan r = 0,3 populasi memulai dari 50, melewati titik belok di "
        "500, dan mendekati 1000 tanpa mencapainya. Latihan: tentukan letak titik belok model "
        "N(t) = 500/(1 + 9 e^{−0,5t}).",
        "Pembahasan tidak membahas penaksiran parameter dari data lapangan dan tidak membandingkan model "
        "logistik dengan model pertumbuhan lain secara kuantitatif.",
        "Subbab ini memakai titik belok Bab 4 Subbab B dan asimtot datar Bab 6.",
        "Menyebut daya tampung K sebagai nilai yang dicapai populasi, padahal nilai itu hanya didekati "
        "dalam waktu yang sangat panjang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.4 model "
        "pertumbuhan logistik.",
    ),
    s(
        "Model biaya rata-rata dan perilaku jangka panjangnya",
        "Pembaca mampu membaca model biaya rata-rata sebagai fungsi yang turun lalu mendatar pada biaya "
        "variabel per satuan.",
        [
            "Model biaya rata-rata A(q) = (F + c q)/q dengan F biaya tetap",
            "Asimtot datar pada biaya variabel per satuan c",
            "Pengaruh biaya tetap pada bentuk kurva tanpa mengubah asimtotnya",
        ],
        "Model biaya rata-rata adalah biaya total dibagi jumlah satuan yang diproduksi. Bentuknya turun "
        "tajam pada jumlah kecil dan mendatar pada biaya variabel per satuan ketika jumlahnya besar.",
        "Pertama tulis biaya rata-rata sebagai jumlah dua suku, lalu periksa arah turunnya, kemudian "
        "tetapkan asimtot datarnya, misalnya A(q) = F/q + c turun menuju c ketika q membesar.",
        "Contoh: A(q) = 5000/q + 20 turun dari 5020 pada q = 1 dan mendekati 20 pada q yang besar. "
        "Latihan: tentukan asimtot datar dan arah model A(q) = 12000/q + 35.",
        "Pembahasan berbatas pada pembacaan bentuk kurva; penentuan jumlah produksi yang memberi biaya "
        "rata-rata terkecil sudah dibahas pada Buku 05 Bab 9 dan tidak diulang.",
        "Subbab ini memakai asimtot datar Bab 6 dan bentuk fungsi rasional Bab 14.",
        "Menyimpulkan biaya rata-rata dapat mencapai nol bila produksi diperbesar, padahal asimtotnya "
        "adalah biaya variabel per satuan.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), "
        "Bab 9 bentuk kurva biaya rata-rata jangka panjang.",
    ),
    s(
        "Model respons dosis berbentuk kurva berlekuk",
        "Pembaca mampu membaca model respons yang naik lalu mendatar dan model yang naik lalu turun, "
        "lalu membedakan keduanya dari jumlah titik beloknya.",
        [
            "Model mendatar: respons yang naik lalu jenuh tanpa turun",
            "Model berlekuk: respons yang naik lalu turun karena pengaruh berlebih",
            "Pembedaan keduanya melalui tanda turunan pertama setelah puncak",
        ],
        "Model respons dosis adalah fungsi yang menyatakan besarnya tanggapan terhadap besarnya dosis. "
        "Ada dua bentuk yang sering muncul, yaitu bentuk jenuh yang mendatar dan bentuk berlekuk yang "
        "turun kembali setelah puncak.",
        "Pertama periksa arah fungsi pada dosis besar, lalu periksa jumlah titik beloknya, kemudian "
        "tetapkan bentuk mana yang sesuai, misalnya A d/(B + d) jenuh menuju A sedangkan A d e^{−kd} "
        "turun kembali setelah puncak.",
        "Contoh: f(d) = 100 d/(10 + d) naik dan mendekati 100 tanpa turun, sedangkan "
        "g(d) = 100 d e^{−0,2d} memuncak di d = 5 lalu turun menuju nol. Latihan: tentukan bentuk respons "
        "h(d) = 50 d/(1 + d²).",
        "Pembahasan hanya membandingkan bentuk kurva; penentuan dosis terbaik secara kuantitatif dan "
        "penaksiran parameter dari data percobaan berada di luar cakupan.",
        "Subbab ini memakai Bab 11 Subbab A dan Bab 14 Subbab A untuk membandingkan dua bentuk model.",
        "Menyimpulkan model berlekuk sama dengan model jenuh karena keduanya naik pada dosis kecil, "
        "padahal arahnya berbeda pada dosis besar.",
        "Rowland dan Tozer, *Clinical Pharmacokinetics and Pharmacodynamics* 4e, Lippincott (2011), Bab 3 "
        "bentuk kurva respons terhadap dosis.",
    ),
    s(
        "Kasus batas: model yang berubah bentuk ketika parameternya berubah",
        "Pembaca mampu menunjukkan satu model terapan yang bentuk kurvanya berubah ketika satu parameter "
        "melewati nilai tertentu, lalu menafsirkan perubahan itu dalam bahasa bidangnya.",
        [
            "Contoh model respons yang berubah dari berlekuk menjadi jenuh pada nilai parameter tertentu",
            "Peta dua bentuk beserta tafsiran terapan masing-masing",
            "Peringatan bahwa pemilihan bentuk model harus disertai alasan bidang, bukan hanya kecocokan gambar",
        ],
        "Model berparameter adalah model yang bentuk kurvanya bergantung pada nilai satu parameter. "
        "Perubahan bentuknya menandakan perubahan sifat gejala yang dimodelkan, sehingga tafsirannya harus "
        "dinyatakan dalam bahasa bidang asalnya.",
        "Pertama tentukan nilai parameter kritis seperti pada Bab 15, lalu gambar dua bentuk yang "
        "berada di kedua sisinya, kemudian tafsirkan perbedaannya, misalnya model A d e^{−kd} berubah "
        "dari menanjak landai menjadi berlekuk tajam ketika k membesar.",
        "Contoh: pada model A d e^{−kd} nilai k kecil memberi kurva yang hampir mendatar, sedangkan k "
        "besar memberi puncak tajam yang cepat turun. Latihan: tentukan nilai k yang membuat "
        "A d e^{−kd} berpuncak tepat di d = 2.",
        "Pembahasan tidak menyimpulkan model mana yang benar untuk suatu gejala; pemilihan itu menuntut "
        "pengetahuan bidang dan data, sedangkan di sini hanya ditunjukkan akibat perubahan bentuknya.",
        "Subbab ini menutup Bab 19 dan menyatukan Bab 15 dengan model terapan pada Bab 20.",
        "Memilih bentuk model hanya karena gambarnya lebih mirip data, tanpa memeriksa apakah nilai "
        "parameternya masuk akal dalam bidang asalnya.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), "
        "Bab 9 tafsiran parameter pada model terapan.",
    ),
)
