# -*- coding: utf-8 -*-
"""bab13_c13.py — Bab 13 Buku 13: Verifikasi Hasil Uji Dimensi dan Uji Skala."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Verifikasi Hasil: Uji Dimensi dan Uji Skala",
    "Bab ini menguji hasil, bukan menghitung ulang. Dua alat dipakai: uji dimensi memeriksa satuan, dan uji skala "
    "memeriksa perilaku hasil ketika ukuran benda diubah.",
    s(
        "Uji dimensi pada luas dan volume",
        "Pembaca mampu memeriksa satuan hasil luas dan volume, lalu menemukan kekeliruan yang tertangkap olehnya.",
        [
            "Satuan integran dikali satuan diferensial",
            "Luas bersatuan kuadrat, volume bersatuan kubik",
            "Contoh hasil yang bersatuan salah",
        ],
        "Uji dimensi memeriksa apakah satuan hasil sesuai dengan besaran yang dicari. Hasil luas harus bersatuan kuadrat, "
        "dan hasil volume harus bersatuan kubik.",
        "Pertama periksa satuan integrannya, lalu periksa satuan diferensialnya, kemudian cocokkan hasilnya, misalnya luas "
        "dan volume.",
        "Contoh: integral panjang busur yang hasilnya bersatuan kuadrat menandakan ada jari-jari yang ikut terintegrasi. "
        "Latihan: periksa satuan hasil luas permukaan.",
        "Pembahasan tidak membahas analisis dimensi secara formal; uji ini dipakai sebagai pemeriksaan praktis.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi alat pertama bab ini.",
        "Menerima hasil tanpa memeriksa satuannya, sehingga kekeliruan dimensi lolos.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 uji dimensi.",
    ),
    s(
        "Uji skala pada luas",
        "Pembaca mampu memakai uji skala pada luas, lalu menjelaskan mengapa hasilnya berubah kuadratik.",
        [
            "Perbesaran dengan faktor k",
            "Luas berubah sebanding k²",
            "Contoh daerah yang diperbesar dua kali",
        ],
        "Bila seluruh ukuran diperbesar dengan faktor k, luas berubah sebanding k². Uji ini menangkap kekeliruan yang "
        "membuat luas berubah linear.",
        "Pertama hitung luas aslinya, lalu hitung luas setelah diperbesar, kemudian bandingkan rasionya, misalnya daerah "
        "yang diperbesar dua kali.",
        "Contoh: luas daerah yang diperbesar dua kali menjadi empat kali, bukan dua kali. Latihan: hitung rasio luas bila "
        "faktornya tiga.",
        "Pembahasan tidak membahas perbesaran yang tidak seragam; bentuk itu tidak memenuhi syarat uji skala.",
        "Subbab ini memakai Subbab A dan menjadi alat kedua.",
        "Mengharapkan luas berubah linear, sehingga hasil yang sebenarnya benar dituduh salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 uji skala luas.",
    ),
    s(
        "Uji skala pada volume dan panjang busur",
        "Pembaca mampu memakai uji skala pada volume dan panjang busur, lalu membedakan pangkat perubahannya.",
        [
            "Volume berubah sebanding k³",
            "Panjang busur berubah sebanding k",
            "Contoh tabung yang diperbesar dua kali",
        ],
        "Volume berubah sebanding k³ karena tiga arah ikut diperbesar, sedangkan panjang busur hanya sebanding k karena "
        "satu arah. Perbedaan pangkat itu menjadi pemeriksaan yang kuat.",
        "Pertama tentukan besaran yang dicari, lalu tentukan pangkat perubahannya, kemudian bandingkan hasilnya, misalnya "
        "volume tabung.",
        "Contoh: tabung yang diperbesar dua kali memiliki volume delapan kali, bukan dua kali. Latihan: tentukan rasio "
        "panjang busur bila kurva diperbesar tiga kali.",
        "Pembahasan tidak membahas perbesaran sebagian arah; bentuk itu mengubah pangkat perubahannya.",
        "Subbab ini memakai Subbab B dan menjadi perluasan uji.",
        "Memakai pangkat perubahan yang sama untuk luas dan volume, sehingga pemeriksaan menjadi tidak peka.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 uji skala volume.",
    ),
    s(
        "Membaca hasil yang gagal uji",
        "Pembaca mampu membaca tanda kegagalan uji, lalu menelusuri sumber kekeliruannya.",
        [
            "Kegagalan uji sebagai petunjuk, bukan bukti",
            "Penelusuran jari-jari, batas, atau penguadratan",
            "Contoh hasil yang gagal uji dimensi",
        ],
        "Kegagalan uji menunjukkan adanya kekeliruan, tetapi kelulusan uji tidak membuktikan hasilnya benar. Penelusuran "
        "diarahkan pada unsur jari-jari, batas, dan penguadratan.",
        "Pertama jalankan ujinya, lalu telusuri unsur yang paling mungkin keliru, kemudian perbaiki dan uji lagi, misalnya "
        "hasil yang gagal uji dimensi.",
        "Contoh: hasil luas yang bersatuan kubik biasanya berasal dari jari-jari yang ikut diintegrasikan. Latihan: "
        "telusuri hasil volume yang gagal uji skala.",
        "Pembahasan tidak membahas penelusuran sistematis melalui tabel; urutan unsur di atas sudah cukup praktis.",
        "Subbab ini memakai Subbab A sampai C dan menjadi langkah penelusuran.",
        "Menganggap kelulusan satu uji sebagai bukti kebenaran, sehingga kekeliruan lain terlewat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 membaca kegagalan uji.",
    ),
    s(
        "Pemeriksaan melalui pendekatan sederhana",
        "Pembaca mampu memakai pendekatan sederhana sebagai pemeriksaan, lalu membandingkan hasilnya dengan hasil "
        "integral.",
        [
            "Penggantian kurva melengkung oleh garis",
            "Selisih hasil sebagai ukuran kewajaran",
            "Contoh daerah lengkung dan pendekatan trapesium",
        ],
        "Mengganti kurva melengkung oleh garis memberi nilai pendekatan yang mudah dihitung. Selisih yang wajar antara "
        "kedua hasil menandakan perhitungan integralnya berjalan benar.",
        "Pertama hitung pendekatannya, lalu hitung integralnya, kemudian bandingkan selisihnya, misalnya daerah lengkung.",
        "Contoh: daerah di bawah parabola dibandingkan dengan trapesium yang menghubungkan ujung-ujungnya. Latihan: "
        "bandingkan pendekatan dan hasil untuk daerah di bawah y = x³ pada [0, 1].",
        "Pembahasan tidak membahas besar selisih yang dianggap wajar; penilaiannya bergantung pada kelengkungan kurvanya.",
        "Subbab ini memakai Subbab D dan menjadi pemeriksaan tambahan.",
        "Menerima selisih yang sangat besar tanpa memeriksa batas atau metode yang dipakai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 pendekatan sederhana.",
    ),
    s(
        "Kasus batas: uji yang tidak dapat dipakai",
        "Pembaca mampu mengenali keadaan ketika uji dimensi dan uji skala tidak dapat dipakai, lalu memilih pemeriksaan "
        "lain.",
        [
            "Model dengan satuan campuran",
            "Benda yang tidak sebangun",
            "Pilihan: pemeriksaan numerik",
        ],
        "Uji dimensi dan uji skala memerlukan satuan yang seragam dan bentuk yang sebangun. Bila syarat itu tidak "
        "dipenuhi, pemeriksaan numerik menjadi pilihan yang lebih sesuai.",
        "Pertama periksa syarat ujinya, lalu pilih pemeriksaan lain bila gagal, kemudian jalankan pemeriksaannya, misalnya "
        "model dengan satuan campuran.",
        "Contoh: model dengan panjang dalam meter dan lebar dalam sentimeter tidak dapat diuji skalanya tanpa konversi. "
        "Latihan: tentukan pemeriksaan untuk benda yang tidak sebangun.",
        "Pembahasan tidak membahas pemeriksaan numerik secara rinci; cara itu sudah dibahas pada Bab 14.",
        "Subbab ini menutup Bab 13 dan menjadi jembatan ke Bab 14.",
        "Memakai uji skala pada benda yang tidak sebangun, sehingga kesimpulannya tidak sah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 batas uji.",
    ),
)
