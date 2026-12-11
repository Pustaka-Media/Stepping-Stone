# -*- coding: utf-8 -*-
"""bab13_c19.py — Bab 19 Buku 13: Tinjauan Terpadu Luas, Volume, dan Panjang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tinjauan Terpadu Luas, Volume, dan Panjang",
    "Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih adalah pembacaan bentuk, pemilihan alat, "
    "dan pemeriksaan hasil dalam satu alur.",
    s(
        "Peta besaran dan alatnya",
        "Pembaca mampu memetakan setiap besaran geometri ke alat integralnya, lalu memakainya pada satu contoh.",
        [
            "Luas, volume, panjang busur, dan luas permukaan",
            "Alat untuk setiap besaran",
            "Contoh satu daerah dengan empat besaran",
        ],
        "Setiap besaran geometri memiliki alat integralnya sendiri. Peta besaran dan alat mencegah pemakaian rumus yang "
        "tidak sesuai.",
        "Pertama kenali besarannya, lalu pilih alatnya, kemudian hitung, misalnya satu daerah dengan empat besaran.",
        "Contoh: satu daerah dapat ditanyakan luasnya, volume putarnya, panjang batasnya, dan luas permukaan putarnya. "
        "Latihan: petakan empat besaran untuk daerah antara y = x² dan y = 4.",
        "Pembahasan tidak membahas besaran lain di luar geometri; besaran fisis menjadi bahan Buku 14.",
        "Subbab ini merangkum Bab 1 sampai Bab 14.",
        "Memakai rumus volume untuk besaran luas, sehingga hasilnya tidak sesuai besaran yang diminta.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 peta besaran.",
    ),
    s(
        "Pemeriksaan tiga tingkat",
        "Pembaca mampu memeriksa hasil pada tiga tingkat, yaitu satuan, skala, dan kewajaran, lalu menyusun urutannya.",
        [
            "Tingkat satuan, skala, dan kewajaran",
            "Urutan dari cepat ke lambat",
            "Contoh pemeriksaan volume",
        ],
        "Pemeriksaan hasil dilakukan bertingkat: satuan paling cepat, lalu skala, lalu kewajaran angka. Urutan itu "
        "menangkap sebagian besar kekeliruan dengan biaya kecil.",
        "Pertama periksa satuannya, lalu periksa skalanya, kemudian periksa kewajaran angkanya, misalnya volume.",
        "Contoh: volume yang bersatuan kuadrat langsung tertangkap pada tingkat pertama. Latihan: periksa hasil luas "
        "permukaan dengan tiga tingkat itu.",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Bab 13 Subbab A sampai C dan menjadi patokan pemeriksaan.",
        "Memeriksa kewajaran angka lebih dahulu, sehingga kekeliruan satuan yang mudah terlewat.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 tiga tingkat pemeriksaan.",
    ),
    s(
        "Hubungan antar besaran pada satu benda",
        "Pembaca mampu menjelaskan hubungan antar besaran pada satu benda, lalu memakainya sebagai pemeriksaan silang.",
        [
            "Luas permukaan dan volume pada benda yang sama",
            "Rasio sebagai pemeriksaan",
            "Contoh tabung berjari-jari 2 m dan tinggi 5 m",
        ],
        "Besaran pada satu benda saling terkait, sehingga rasionya dapat dipakai sebagai pemeriksaan silang. Rasio yang "
        "janggal menandakan salah satu hasilnya keliru.",
        "Pertama hitung kedua besaran, lalu bandingkan rasionya, kemudian periksa kewajarannya, misalnya tabung.",
        "Contoh: tabung berjari-jari 2 m dan tinggi 5 m memiliki volume 20π m³ dan permukaan 28π m², dengan rasio 5/7. "
        "Latihan: hitung rasio untuk tabung berjari-jari 1 m dan tinggi 3 m.",
        "Pembahasan tidak membahas rasio untuk benda yang tidak sebangun; rasio itu bergantung pada ukurannya.",
        "Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan silang.",
        "Membandingkan rasio dua benda berbeda, sehingga selisihnya tidak bermakna.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 hubungan besaran.",
    ),
    s(
        "Kesalahan yang paling mahal dan penangkalnya",
        "Pembaca mampu mengenali kekeliruan yang paling mahal, lalu menyebutkan penangkalnya masing-masing.",
        [
            "Batas salah, jari-jari salah, dan lebar pita salah",
            "Penangkal: gambar, uji ujung, dan pemeriksaan satuan",
            "Contoh pekerjaan yang berputar",
        ],
        "Kekeliruan pada batas, jari-jari, dan lebar pita paling mahal karena mengubah hasil secara menyeluruh. Penangkalnya "
        "adalah gambar daerah, uji nilai di ujung, dan pemeriksaan satuan.",
        "Pertama kenali kekeliruannya, lalu jalankan penangkalnya, kemudian hitung, misalnya pekerjaan yang berputar.",
        "Contoh: jari-jari yang diukur dari sumbu koordinat mengubah setiap suku volume secara sistematis. Latihan: "
        "tentukan penangkal untuk batas yang salah.",
        "Pembahasan tidak membahas daftar lengkap kekeliruan; daftar itu sudah ada pada Bab 16.",
        "Subbab ini memakai Bab 16 Subbab A sampai G dan menjadi ringkasan.",
        "Mengulang perhitungan tanpa memperbaiki sumber kekeliruannya, sehingga hasilnya tetap salah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 kekeliruan mahal.",
    ),
    s(
        "Meninjau kembali daerah yang tampak sederhana",
        "Pembaca mampu meninjau kembali daerah sederhana, lalu menemukan hal yang terlewat pada pandangan pertama.",
        [
            "Contoh daerah segitiga dan daerah di bawah parabola",
            "Peran titik potong yang berimpit dengan batas",
            "Pemeriksaan ulang yang menghasilkan koreksi",
        ],
        "Daerah yang tampak sederhana sering menyimpan titik potong yang berimpit dengan batas atau perubahan posisi kurva. "
        "Peninjauan ulang dengan pertanyaan yang tepat menemukan hal itu.",
        "Pertama tanyakan letak titik potongnya, lalu tanyakan urutan kurvanya, kemudian periksa batasnya, misalnya daerah "
        "di bawah parabola.",
        "Contoh: daerah di bawah y = x² pada [−1, 1] memuat titik potong dengan sumbu di tengah selang. Latihan: tinjau "
        "daerah antara y = x² dan y = x pada [0, 1].",
        "Pembahasan tidak membahas peninjauan melalui grafik berskala; gambar hanya alat bantu.",
        "Subbab ini memakai Subbab A sampai D dan menjadi latihan peninjauan.",
        "Menerima hasil pandangan pertama tanpa meninjau letak titik potongnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 peninjauan daerah.",
    ),
    s(
        "Kasus batas: benda yang volumenya nol",
        "Pembaca mampu menjelaskan bagaimana benda putar dapat bervolume nol, lalu memeriksa model yang memberinya.",
        [
            "Daerah yang lebarnya nol",
            "Kesalahan model yang menghasilkan volume nol",
            "Contoh batas yang berimpit",
        ],
        "Volume nol muncul bila daerahnya tidak memiliki lebar atau bila batas integralnya berimpit. Hasil semacam itu "
        "hampir selalu menandakan kekeliruan model, bukan benda yang benar-benar kosong.",
        "Pertama periksa batas integralnya, lalu periksa lebar daerahnya, kemudian telusuri modelnya, misalnya batas "
        "berimpit.",
        "Contoh: batas yang tertulis dua kali sama membuat volume nol walaupun benda yang dimaksud jelas bervolume. "
        "Latihan: periksa hasil nol pada volume daerah antara y = x dan y = x.",
        "Pembahasan tidak membahas benda yang memang kosong; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20.",
        "Melaporkan volume nol sebagai hasil sah tanpa memeriksa batas dan lebar daerahnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 volume nol.",
    ),
)
