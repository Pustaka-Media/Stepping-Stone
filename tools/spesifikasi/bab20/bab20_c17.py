# -*- coding: utf-8 -*-
"""bab20_c17.py — Bab 17 Buku 20: Estimasi dan Verifikasi Hasil pada Koordinat Khusus."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 verifikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Checking Answers in Curvilinear Coordinates*."

BAB = bab(
    "Estimasi dan Verifikasi Hasil pada Koordinat Khusus",
    "Bab ini memeriksa hasil konversi terhadap kasus sederhana yang nilainya sudah diketahui.",
    "Tanpa taksiran galat yang ketat; verifikasi memakai nilai eksak kasus khusus dan taksiran selang.",
    s(
        "Verifikasi melalui kasus khusus eksak",
        "Pembaca mampu memverifikasi hasil melalui kasus khusus eksak, lalu menyebutkan kasus yang dipakai.",
        [
            "Kasus cakram dan bola baku",
            "Pemeriksaan pada jari-jari satu",
            "Contoh volume bola satuan 4π/3",
        ],
        "Setiap rumus konversi diuji pada kasus yang nilainya sudah diketahui, misalnya cakram satuan dan bola satuan. Hasil "
        "yang menyimpang dari nilai itu menandakan rumusnya salah.",
        "Pertama pilih kasus eksaknya, lalu hitung dengan rumus yang dipakai, kemudian bandingkan hasilnya, misalnya bola "
        "satuan.",
        "Contoh: rumus ∫₀²π∫₀^π∫₀¹ ρ² sin φ dρ dφ dθ memberi 4π/3, sesuai volume bola satuan. Latihan: uji rumus silinder pada "
        "tabung berjari-jari 1 dan tinggi 1.",
        "Pembahasan tidak membahas kasus khusus dengan jari-jari pecahan; kasus uji memakai jari-jari satu.",
        "Subbab ini memakai Bab 9 dan Bab 12 serta volume bola Buku 15 Bab 12.",
        "Menguji rumus pada bangun yang rumusnya juga belum diketahui, sehingga pemeriksaannya tidak bermakna.",
        S1,
    ),
    s(
        "Verifikasi melalui simetri",
        "Pembaca mampu memakai simetri sebagai pemeriksa, lalu menjelaskan hasil yang seharusnya bernilai nol.",
        [
            "Integran ganjil pada wilayah simetris",
            "Suku yang langsung hilang",
            "Contoh integran x pada bola satuan",
        ],
        "Integran ganjil pada wilayah yang simetris memberi hasil nol, sehingga hasil bukan nol menandakan kekeliruan. "
        "Pemeriksaan ini cepat dan tidak memerlukan perhitungan ulang.",
        "Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian simpulkan hasilnya, misalnya integran "
        "x pada bola satuan.",
        "Contoh: integran x pada bola satuan harus bernilai nol karena ganjil terhadap x. Latihan: periksa integran y z pada "
        "bola satuan.",
        "Pembahasan tidak membahas simetri terhadap bidang miring; pemeriksaan memakai bidang koordinat.",
        "Subbab ini memakai simetri Buku 19 Bab 6 dan Subbab A.",
        "Menerima hasil bukan nol pada integran ganjil karena langkah integralnya panjang.",
        S2,
    ),
    s(
        "Verifikasi melalui skala",
        "Pembaca mampu memakai perubahan skala sebagai pemeriksa, lalu menjelaskan pertumbuhan hasilnya.",
        [
            "Penskalaan jari-jari dan pengaruhnya",
            "Hasil yang tumbuh sesuai pangkat dimensi",
            "Contoh luas dan volume pada jari-jari dua kali",
        ],
        "Hasil luas tumbuh sebanding kuadrat skala, sedangkan volume tumbuh sebanding pangkat tiga. Pertumbuhan yang tidak "
        "sesuai menunjukkan faktor Jacobian atau batas yang keliru.",
        "Pertama gandakan jari-jarinya, lalu hitung hasil barunya, kemudian bandingkan dengan hasil semula, misalnya cakram "
        "berjari-jari 2 dan 4.",
        "Contoh: cakram berjari-jari 4 memiliki luas 4 kali luas cakram berjari-jari 2, yaitu 16π. Latihan: hitung pertumbuhan "
        "volume bola bila jari-jarinya digandakan.",
        "Pembahasan tidak membahas penskalaan pada arah tunggal; penskalaan di sini seragam.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 9.",
        "Memakai pertumbuhan linear untuk luas, sehingga skalanya tidak sesuai.",
        S3,
    ),
    s(
        "Verifikasi melalui taksiran selang",
        "Pembaca mampu memakai taksiran selang sebagai pemeriksa, lalu menolak hasil di luar selangnya.",
        [
            "Batas bawah dan atas dari nilai integran",
            "Perbandingan dengan bangun pemuat",
            "Contoh volume paraboloid 8π",
        ],
        "Hasil diverifikasi dengan mengalikan ukuran wilayah dengan nilai integran terkecil dan terbesarnya. Hasil di luar "
        "selang itu pasti keliru.",
        "Pertama tentukan batas taksirannya, lalu bandingkan hasilnya, kemudian periksa satuannya, misalnya paraboloid "
        "bervolume 8π.",
        "Contoh: volume 8π untuk paraboloid terletak di antara volume kerucut dan tabung pemuatnya. Latihan: periksa volume 50 "
        "untuk paraboloid yang sama.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.",
        "Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab A.",
        "Menerima hasil di luar selang taksiran karena langkah aljabarnya tampak rapi.",
        S1,
    ),
    s(
        "Verifikasi melalui satuan",
        "Pembaca mampu memeriksa satuan hasil, lalu menjelaskan satuan yang seharusnya muncul.",
        [
            "Satuan unsur luas dan volume",
            "Satuan besaran turunan",
            "Contoh kepadatan kg/m³ pada volume m³",
        ],
        "Satuan hasil ditentukan oleh satuan integran dikali satuan unsur luas atau volume. Satuan yang tidak sesuai besaran "
        "menandakan pemakaian rumus yang keliru.",
        "Pertama tentukan satuan integrannya, lalu kalikan dengan satuan unsur, kemudian cocokkan dengan besarannya, misalnya "
        "kepadatan kg/m³.",
        "Contoh: kepadatan 3 kg/m³ pada volume 4 m³ memberi massa 12 kg lewat integral bola. Latihan: tentukan satuan hasil "
        "integral bersatuan J/m³ pada volume m³.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.",
        "Subbab ini memakai satuan Buku 19 Bab 10 dan Subbab A sampai D.",
        "Menuliskan satuan hasil sebagai satuan integran saja, sehingga besarannya tidak sesuai.",
        S2,
    ),
    s(
        "Kasus batas: verifikasi yang tidak menyimpulkan",
        "Pembaca mampu mengenali verifikasi yang tidak menyimpulkan, lalu memilih pemeriksaan tambahan.",
        [
            "Kasus yang terlalu longgar",
            "Perlunya pemeriksaan kedua",
            "Contoh selang yang sangat lebar",
        ],
        "Sebagian pemeriksaan terlalu longgar sehingga hampir semua jawaban lolos. Pada keadaan itu perlu pemeriksaan kedua "
        "yang lebih tajam, misalnya membandingkan dengan kasus eksak.",
        "Pertama periksa kelebaran selangnya, lalu pilih pemeriksaan kedua, kemudian ulangi verifikasinya, misalnya selang yang "
        "sangat lebar.",
        "Contoh: selang antara 0 dan 100 untuk paraboloid tidak menyaring kekeliruan, sehingga perlu kasus eksak. Latihan: "
        "tentukan pemeriksaan tambahan untuk volume kerucut.",
        "Pembahasan tidak membahas penyusunan baterai pemeriksaan yang lengkap; contoh dibatasi pada dua pemeriksaan.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian verifikasi.",
        "Menyimpulkan hasilnya benar hanya karena lolos satu pemeriksaan yang longgar.",
        S3,
    ),
)
