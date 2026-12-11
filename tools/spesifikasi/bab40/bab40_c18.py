# -*- coding: utf-8 -*-
"""bab40_c18.py — Bab 18 Buku 40: Latihan Terpadu Formulasi Model."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan penerapan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), latihan pemodelan."
S3 = "MIT OpenCourseWare 18.01SC, *Problem Sets*, latihan formulasi model."
S4 = "Paul's Online Math Notes, *Calculus — Practice*, latihan penerapan terpadu."

BAB = bab(
    "Latihan Terpadu Formulasi Model",
    "Bab ini melatih penerjemahan beragam situasi menjadi model kuantitatif siap dianalisis, dengan penekanan pada pemilihan "
    "peubah, asumsi, dan bentuk model.",
    "Pembahasan dibatasi pada model satu atau dua peubah yang dapat diselesaikan dengan tangan. Situasi yang menuntut data besar "
    "tidak dipakai.",
    s(
        "Alur latihan formulasi",
        "Pembaca mampu menjalani alur latihan formulasi secara berurutan.",
        ["Peubah dan asumsi", "Bentuk model", "Pemeriksaan"],
        "Alur latihan dimulai dengan menetapkan peubah dan asumsi, dilanjutkan pemilihan bentuk model, dan ditutup pemeriksaan "
        "satuan serta kewajaran hasilnya.",
        "Tetapkan peubahnya, tulis asumsinya, pilih bentuk modelnya, lalu periksa hasilnya.",
        "Contoh: situasi biaya perjalanan diterjemahkan menjadi model linear dua parameter. Latihan: kerjakan alur yang sama untuk "
        "situasi biaya percetakan.",
        "Pembahasan tidak membahas situasi dengan banyak besaran; dua peubah dipakai.",
        "Subbab ini melanjutkan peta keputusan Bab 17 dan menjadi kerangka latihan.",
        "Mulai menghitung sebelum asumsinya ditulis sehingga hasilnya tidak dapat diperiksa.",
        S3,
    ),
    s(
        "Latihan model proporsional dan tangga",
        "Pembaca mampu menyelesaikan latihan model proporsional dan fungsi tangga.",
        ["Konstanta pembanding", "Tarif bertingkat", "Pemeriksaan"],
        "Latihan jenis ini menuntut penentuan konstanta pembanding atau penyusunan tarif bertingkat beserta pemeriksaan nilai di "
        "batas selangnya.",
        "Tentukan konstanta atau tarifnya, susun fungsinya, lalu periksa nilainya di sekitar batasnya.",
        "Contoh: tarif bertingkat 5, 4, dan 3,5 memberi biaya 1250 untuk tiga ratus satuan. Latihan: hitung biaya untuk dua ratus "
        "lima puluh satuan.",
        "Pembahasan tidak membahas tarif dengan banyak tingkat; tiga tingkat dipakai.",
        "Subbab ini melanjutkan Bab 3 dan Bab 5 serta Subbab A.",
        "Menetapkan tarif tanpa memeriksa batas selangnya sehingga biayanya keliru.",
        S1,
    ),
    s(
        "Latihan model periodik dan aliran",
        "Pembaca mampu menyelesaikan latihan model periodik dan model aliran.",
        ["Parameter periode", "Keseimbangan", "Waktu ciri"],
        "Latihan model periodik menuntut penentuan amplitudo dan periode dari data, sedangkan latihan model aliran menuntut "
        "penentuan keseimbangan dan waktu pendekatannya.",
        "Tentukan parameternya dari data, susun modelnya, lalu hitung besaran yang ditanyakan.",
        "Contoh: suhu dengan nilai terbesar 32 dan terkecil 24 memberi amplitudo 4 dan nilai tengah 28. Latihan: tentukan "
        "keseimbangan tangki dengan masukan 10 dan koefisien 0,04.",
        "Pembahasan tidak membahas gejala dengan beberapa frekuensi; satu frekuensi dipakai.",
        "Subbab ini melanjutkan Bab 6 dan Bab 11 serta Subbab A.",
        "Menghitung amplitudo sebagai selisih penuh sehingga nilainya dua kali terlalu besar.",
        S4,
    ),
    s(
        "Latihan verifikasi dan sensitivitas",
        "Pembaca mampu menyelesaikan latihan verifikasi dan sensitivitas.",
        ["Residu", "Ukuran galat", "Elastisitas"],
        "Latihan verifikasi menuntut perhitungan residu dan ukuran galat, sedangkan latihan sensitivitas menuntut perhitungan "
        "turunan atau elastisitas terhadap parameter.",
        "Hitung residunya, hitung ukuran galatnya, lalu hitung sensitivitasnya terhadap satu parameter.",
        "Contoh: model dengan parameter 2,0357 memberi jumlah kuadrat residu sekitar 0,0421 dan elastisitas biaya sekitar 0,8571 "
        "pada seratus satuan. Latihan: hitung keduanya untuk parameter 2.",
        "Pembahasan tidak membahas pengujian statistik; perhitungan langsung dipakai.",
        "Subbab ini melanjutkan Bab 7 dan Bab 14 serta Subbab A.",
        "Menjumlahkan residu tanpa pengkuadratan sehingga ukuran galatnya terlalu kecil.",
        S2,
    ),
    s(
        "Latihan memilih bentuk model",
        "Pembaca mampu memilih bentuk model untuk situasi yang diberikan.",
        ["Sifat besaran", "Jumlah data", "Tujuan"],
        "Latihan ini menuntut penerapan kriteria pemilihan bentuk model pada situasi baru. Jawabannya berupa bentuk model beserta "
        "alasannya.",
        "Periksa sifat besarannya, jumlah datanya, dan tujuannya, lalu tetapkan bentuk model beserta alasannya.",
        "Contoh: data harian dengan tujuan perkiraan menyarankan model diskret dengan langkah satu hari. Latihan: pilih bentuk "
        "model untuk data suhu tiap jam dengan tujuan pemahaman pola.",
        "Pembahasan tidak membahas pilihan model campuran; satu bentuk dipilih.",
        "Subbab ini melanjutkan Bab 12 dan Bab 17 serta Subbab A.",
        "Memilih bentuk model tanpa menyebut alasan sehingga pilihannya tidak dapat dinilai.",
        S3,
    ),
    s(
        "Memeriksa jawaban latihan",
        "Pembaca mampu memeriksa jawaban latihan formulasi secara sistematis.",
        ["Satuan", "Kewajaran nilai", "Kecocokan data"],
        "Pemeriksaan mencakup konsistensi satuan, kewajaran nilai hasil, dan kecocokan dengan data. Ketiga butir itu menangkap "
        "sebagian besar kekeliruan formulasi.",
        "Periksa satuannya, periksa kewajaran nilainya, lalu bandingkan dengan datanya.",
        "Contoh: biaya rata-rata yang lebih kecil daripada tarif terendah menandakan kekeliruan pada model tangga. Latihan: periksa "
        "jawaban Latihan Subbab B dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 18 dan menyambung ke tinjauan Bab 19.",
        "Menerima hasil yang satuannya tidak konsisten karena angkanya tampak wajar.",
        S1,
    ),
)
