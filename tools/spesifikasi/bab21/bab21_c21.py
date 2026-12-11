# -*- coding: utf-8 -*-
"""bab21_c21.py — Bab 21 Buku 21: Verifikasi Hasil: Uji Simetri dan Kasus Khusus."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 dan §16.7 pemeriksaan hasil."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 verifikasi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Sanity Checks for Integral Results*."

BAB = bab(
    "Verifikasi Hasil: Uji Simetri dan Kasus Khusus",
    "Bab ini memeriksa hasil melalui simetri, kasus eksak sederhana, dan perkiraan kasar. Spesifikasi kasus: satu "
    "kawat dan satu selimut beserta massa atau luas hasil perhitungan yang diserahkan.",
    "Tanpa bukti formal dan tanpa batas galat yang ketat; verifikasi memakai pemeriksaan kasus dan taksiran kasar.",
    s(
        "Uji simetri pada kawat dan selimut",
        "Pembaca mampu memakai uji simetri, lalu menjelaskan hasil yang seharusnya nol.",
        [
            "Integran ganjil pada lintasan simetris",
            "Bagian yang saling menghapus",
            "Contoh integran x pada lingkaran satuan",
        ],
        "Integran ganjil pada lintasan atau permukaan simetris memberi hasil nol. Hasil bukan nol menandakan batas atau "
        "integran yang salah.",
        "Pertama periksa simetrinya, lalu periksa kegenapan integrannya, kemudian simpulkan hasilnya, misalnya integran x pada "
        "lingkaran satuan.",
        "Contoh: massa kawat lingkaran satuan berkepadatan x adalah nol karena bagian kirinya menghapus bagian kanannya. Latihan: "
        "periksa massa kawat itu bila kepadatan |x|.",
        "Pembahasan tidak membahas simetri terhadap garis miring; pemeriksaan memakai sumbu koordinat.",
        "Subbab ini memakai simetri Bab 6 dan Bab 14 serta simetri Buku 19 Bab 6.",
        "Menerima hasil bukan nol pada integran ganjil karena perhitungannya panjang.",
        S1,
    ),
    s(
        "Uji kasus eksak: lingkaran dan bola satuan",
        "Pembaca mampu memakai kasus eksak, lalu membandingkan hasil hitungnya dengan nilai baku.",
        [
            "Keliling dan luas permukaan satuan",
            "Hasil baku sebagai pembanding",
            "Contoh massa selimut bola satuan berkepadatan tetap",
        ],
        "Kasus lingkaran dan bola satuan memiliki nilai baku yang mudah diingat. Hasil hitung yang menyimpang dari nilai itu "
        "menunjukkan kesalahan pada unsur atau batasnya.",
        "Pertama pilih kasus eksaknya, lalu hitung dengan rumus yang dipakai, kemudian bandingkan hasilnya, misalnya massa "
        "selimut bola satuan.",
        "Contoh: selimut bola satuan berkepadatan tetap 2 bermassa 8π, sesuai luas 4π dikali kepadatannya. Latihan: periksa massa "
        "selimut bola berjari-jari 2 berkepadatan tetap 1.",
        "Pembahasan tidak membahas kasus khusus dengan jari-jari pecahan; kasus uji memakai jari-jari bulat.",
        "Subbab ini memakai Subbab A dan luas permukaan Bab 9 serta massa Bab 14.",
        "Membandingkan massa selimut dengan volume bola, sehingga pembandingnya tidak sesuai.",
        S2,
    ),
    s(
        "Perkiraan kasar melalui taksiran",
        "Pembaca mampu memakai perkiraan kasar, lalu menolak hasil di luar selangnya.",
        [
            "Selang nilai integrannya",
            "Perkalian dengan panjang atau luas",
            "Contoh kawat panjang 4 dan selimut luas 6π",
        ],
        "Hasil integral diapit oleh nilai integran terkecil dan terbesarnya dikali panjang atau luas objeknya. Hasil di luar "
        "selang itu pasti keliru.",
        "Pertama tentukan selang integrannya, lalu hitung panjang atau luasnya, kemudian apit hasilnya, misalnya kawat panjang 4 "
        "dan selimut luas 6π.",
        "Contoh: kawat panjang 4 berkepadatan 1 sampai 3 bermassa antara 4 dan 12. Latihan: apit massa selimut luas 6π "
        "berkepadatan 2 sampai 4.",
        "Pembahasan tidak membahas batas galat yang ketat; perkiraan bersifat kasar.",
        "Subbab ini memakai taksiran Bab 10 dan Bab 14 serta Subbab B.",
        "Membandingkan hasil dengan luas proyeksi, padahal pembandingnya luas permukaan sebenarnya.",
        S3,
    ),
    s(
        "Pemeriksaan satuan hasil",
        "Pembaca mampu memeriksa satuan hasil, lalu mencocokkannya dengan besarannya.",
        [
            "Satuan kepadatan linier dan permukaan",
            "Satuan hasil massa dan luas",
            "Contoh kg/m pada meter dan kg/m² pada meter persegi",
        ],
        "Satuan hasil ditentukan oleh satuan integran dikali satuan unsur integralnya. Pencocokan satuan menangkap kesalahan "
        "pemakaian unsur dengan cepat.",
        "Pertama tentukan satuan integrannya, lalu kalikan dengan satuan unsurnya, kemudian cocokkan besarannya, misalnya kg/m pada "
        "meter.",
        "Contoh: kepadatan 3 kg/m pada kawat 2 m memberi 6 kg, sedangkan kepadatan 3 kg/m² pada selimut 2 m² juga 6 kg. Latihan: "
        "tentukan satuan hasil untuk kepadatan ruang pada volume.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.",
        "Subbab ini memakai Subbab C dan satuan Bab 20.",
        "Menuliskan satuan hasil sebagai satuan integrannya saja, sehingga besarannya tidak sesuai.",
        S1,
    ),
    s(
        "Verifikasi pada kasus yang diserahkan",
        "Pembaca mampu memverifikasi kasus yang diserahkan, lalu menyusun laporan pemeriksaannya.",
        [
            "Satu kawat dan satu selimut",
            "Tiga pemeriksaan berurutan",
            "Contoh kawat heliks dan selimut bola",
        ],
        "Kasus yang diserahkan berupa satu kawat dan satu selimut yang massanya telah dihitung. Verifikasinya memakai tiga "
        "pemeriksaan: simetri, kasus eksak, dan taksiran.",
        "Pertama periksa simetrinya, lalu bandingkan dengan kasus eksak, kemudian apit dengan taksiran, misalnya kawat heliks dan "
        "selimut bola.",
        "Contoh: kawat heliks berkepadatan 1 bermassa 2√2π ≈ 8,89 dan selimut bola satuan berkepadatan 1 bermassa 4π ≈ 12,57, "
        "keduanya lolos ketiga pemeriksaan. Latihan: verifikasi selimut bola berjari-jari 2 berkepadatan z.",
        "Pembahasan tidak membahas penyusunan baterai pemeriksaan yang lengkap; tiga pemeriksaan itu dianggap memadai.",
        "Subbab ini memakai Subbab A sampai D dan kesalahan Bab 16.",
        "Menyimpulkan hasilnya benar hanya karena lolos satu pemeriksaan yang longgar.",
        S2,
    ),
    s(
        "Kasus batas: verifikasi yang menyesatkan",
        "Pembaca mampu mengenali verifikasi yang menyesatkan, lalu memilih pemeriksaan tambahan.",
        [
            "Selang taksiran yang terlalu lebar",
            "Kasus eksak yang terlalu mirip soal",
            "Contoh selimut dengan kepadatan hampir tetap",
        ],
        "Sebagian pemeriksaan tidak menyaring kekeliruan karena selangnya terlalu lebar atau kasusnya terlalu mirip. Pada keadaan "
        "itu perlu pemeriksaan dengan parameterisasi kedua.",
        "Pertama periksa kelebaran selangnya, lalu pilih pemeriksaan kedua, kemudian ulangi verifikasinya, misalnya selimut "
        "berkepadatan hampir tetap.",
        "Contoh: selang antara 0 dan 100π tidak menyaring kekeliruan pada selimut bola, sehingga perlu parameterisasi kedua. "
        "Latihan: tentukan pemeriksaan tambahan untuk kawat parabola.",
        "Pembahasan tidak membahas verifikasi dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian verifikasi.",
        "Menerima hasil yang hanya lolos pemeriksaan longgar tanpa memeriksa ulang unsurnya.",
        S3,
    ),
)
