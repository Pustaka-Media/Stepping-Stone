# -*- coding: utf-8 -*-
"""bab13_c16.py — Bab 16 Buku 13: Kesalahan Umum Batas Integral dan Arah Rotasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Batas Integral dan Arah Rotasi",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada aplikasi geometri. Setiap kekeliruan dikaitkan "
    "dengan pemeriksaan yang dapat menangkapnya.",
    s(
        "Batas yang dipakai tanpa titik potong",
        "Pembaca mampu mendeteksi batas yang dipakai tanpa memeriksa titik potong, lalu memperbaikinya.",
        [
            "Batas dari soal dan batas dari titik potong",
            "Contoh daerah antara y = x dan y = x²",
            "Pemeriksaan melalui gambar daerah",
        ],
        "Batas integral untuk luas daerah harus berasal dari titik potong bila batasnya tidak diberikan. Memakai batas "
        "sebarang membuat luasnya tidak sesuai daerah yang dimaksud.",
        "Pertama cari titik potongnya, lalu bandingkan dengan batas pada soal, kemudian pakai batas yang benar, misalnya "
        "y = x dan y = x².",
        "Contoh: memakai batas [0, 2] pada daerah antara y = x dan y = x² menghitung daerah yang salah. Latihan: tentukan "
        "batas untuk y = x² dan y = 4.",
        "Pembahasan tidak membahas batas yang diberikan sebagian; bentuk itu dilengkapi dengan titik potong.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi kekeliruan pertama.",
        "Memakai batas dari soal tanpa memeriksa apakah kedua kurva berpotongan di dalamnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 kesalahan batas.",
    ),
    s(
        "Jari-jari yang diukur dari sumbu yang salah",
        "Pembaca mampu mendeteksi jari-jari yang diukur dari sumbu yang salah, lalu memperbaikinya.",
        [
            "Jari-jari diukur dari garis putar",
            "Contoh pemutaran terhadap y = −1",
            "Pemeriksaan melalui nilai jari-jari di ujung selang",
        ],
        "Jari-jari selalu diukur dari garis putar, bukan dari sumbu koordinat. Kekeliruan pada titik ini membuat volumenya "
        "salah secara sistematis.",
        "Pertama tentukan garis putarnya, lalu ukur jarak kurva ke garis itu, kemudian periksa nilainya di ujung selang, "
        "misalnya pemutaran terhadap y = −1.",
        "Contoh: pada pemutaran terhadap y = −1, jari-jari kurva y = √x adalah √x + 1, bukan √x. Latihan: tentukan "
        "jari-jari untuk pemutaran terhadap x = 2.",
        "Pembahasan tidak membahas pemutaran terhadap garis miring; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 2 Subbab D dan menjadi kekeliruan kedua.",
        "Mengukur jari-jari dari sumbu koordinat walaupun garis putarnya bukan sumbu itu.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 kesalahan jari-jari.",
    ),
    s(
        "Penguadratan yang salah tempat",
        "Pembaca mampu memeriksa letak penguadratan pada rumus cakram dan selimut, lalu memperbaikinya.",
        [
            "Penguadratan pada cakram dan cincin",
            "Tidak ada penguadratan pada selimut",
            "Contoh hasil yang berbeda jauh",
        ],
        "Rumus cakram dan cincin memuat kuadrat jari-jari, sedangkan rumus selimut tidak. Menempatkan penguadratan pada "
        "rumus yang salah mengubah hasil secara besar.",
        "Pertama tentukan metodenya, lalu periksa letak penguadratannya, kemudian hitung, misalnya cakram dan selimut.",
        "Contoh: memakai π∫y² dx pada metode selimut memberi hasil yang jauh berbeda dari π∫2xy dx. Latihan: periksa "
        "letak penguadratan pada rumus cincin.",
        "Pembahasan tidak membahas penurunan rumus; bentuk rumusnya dipakai sebagai hasil.",
        "Subbab ini memakai Bab 2 Subbab B dan Bab 4 Subbab B.",
        "Menguadratkan jari-jari pada rumus selimut karena terbawa kebiasaan rumus cakram.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 kesalahan penguadratan.",
    ),
    s(
        "Memakai dx sebagai lebar pita permukaan",
        "Pembaca mampu mendeteksi pemakaian dx pada luas permukaan, lalu menggantinya dengan unsur panjang busur.",
        [
            "Lebar pita adalah ds",
            "Akibat pada permukaan yang miring",
            "Contoh y = x pada [0, 1]",
        ],
        "Lebar pita permukaan adalah unsur panjang busur, bukan dx. Memakai dx membuat permukaan miring terhitung lebih "
        "kecil daripada seharusnya.",
        "Pertama susun unsur panjangnya, lalu periksa apakah dx masih dipakai, kemudian ganti dengan ds, misalnya y = x.",
        "Contoh: memakai dx pada permukaan y = x memberi π alih-alih π√2. Latihan: periksa hasil permukaan y = 2x.",
        "Pembahasan tidak membahas pita yang lebarnya sama dengan dx; keadaan itu hanya terjadi pada kurva mendatar.",
        "Subbab ini memakai Bab 9 Subbab A dan menjadi kekeliruan keempat.",
        "Memakai dx pada luas permukaan, sehingga hasilnya hilang faktor akar dari turunannya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 kesalahan lebar pita.",
    ),
    s(
        "Arah rotasi yang tidak memengaruhi hasil",
        "Pembaca mampu menjelaskan bahwa arah rotasi tidak memengaruhi volume, lalu membedakannya dari kesalahan yang "
        "benar-benar berpengaruh.",
        [
            "Arah putar tidak mengubah volume",
            "Yang berpengaruh: letak sumbu dan daerah",
            "Contoh dua arah pada daerah yang sama",
        ],
        "Arah perputaran tidak mengubah volume maupun luas permukaan, karena benda yang terbentuk sama. Yang berpengaruh "
        "adalah letak sumbu putar dan bentuk daerahnya.",
        "Pertama periksa letak sumbu, lalu periksa daerahnya, kemudian hitung tanpa mempersoalkan arah putar, misalnya "
        "daerah yang sama.",
        "Contoh: memutar daerah ke kiri atau ke kanan menghasilkan benda yang sama sehingga volumenya sama. Latihan: "
        "tentukan unsur yang berpengaruh pada hasil luas permukaan.",
        "Pembahasan tidak membahas orientasi permukaan berarah; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab B dan C serta Bab 10 Subbab D.",
        "Menganggap arah putar mengubah volume, sehingga pekerjaan diulang tanpa manfaat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 arah putar.",
    ),
    s(
        "Satuan yang tidak konsisten pada model nyata",
        "Pembaca mampu memeriksa konsistensi satuan pada model nyata, lalu menemukan sumber ketidaksesuaiannya.",
        [
            "Satuan panjang dan satuan turunan luas",
            "Contoh denah dengan satuan campuran",
            "Pemeriksaan sebelum pelaporan",
        ],
        "Model nyata sering mencampur satuan, misalnya panjang dalam meter dan lebar dalam sentimeter. Hasil integralnya "
        "hanya bermakna bila satuannya diseragamkan lebih dahulu.",
        "Pertama periksa satuan setiap sumbu, lalu seragamkan, kemudian hitung dan laporkan, misalnya denah dengan satuan "
        "campuran.",
        "Contoh: lebar 200 cm harus diubah menjadi 2 m sebelum diintegralkan bersama panjang dalam meter. Latihan: "
        "seragamkan satuan pada denah 50 m kali 3.000 mm.",
        "Pembahasan tidak membahas konversi satuan secara rinci; konversi mengikuti faktor baku.",
        "Subbab ini memakai Bab 11 Subbab B dan Bab 12 Subbab D.",
        "Mengintegralkan sumbu dengan satuan berbeda, sehingga hasilnya keliru sebesar faktor konversi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 satuan model nyata.",
    ),
    s(
        "Kasus batas: kekeliruan yang saling menutupi",
        "Pembaca mampu mengenali dua kekeliruan yang saling menutupi, lalu memeriksa keduanya secara terpisah.",
        [
            "Contoh jari-jari salah dengan batas salah",
            "Pemeriksaan terpisah setiap unsur",
            "Bahaya hasil yang tampak wajar",
        ],
        "Dua kekeliruan dapat saling menutupi sehingga hasilnya tampak wajar. Pemeriksaan terpisah pada setiap unsur, "
        "yaitu batas, jari-jari, dan metode, menemukan kekeliruan semacam itu.",
        "Pertama periksa batasnya, lalu periksa jari-jarinya, kemudian periksa metodenya, misalnya hasil yang tampak wajar.",
        "Contoh: jari-jari yang terlalu kecil dengan batas yang terlalu lebar dapat menghasilkan volume yang tampak masuk "
        "akal. Latihan: periksa ketiga unsur pada hasil luas permukaan.",
        "Pembahasan tidak membahas pemeriksaan otomatis; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini menutup Bab 16 dan menjadi jembatan ke Bab 17.",
        "Menerima hasil karena angkanya tampak wajar, tanpa memeriksa unsur-unsurnya secara terpisah.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 kekeliruan menutupi.",
    ),
)
