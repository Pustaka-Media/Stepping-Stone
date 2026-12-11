# -*- coding: utf-8 -*-
"""bab07_c14.py — Bab 14 Buku 07: Aplikasi Implisit dalam Model Fisika dan Ekonomi."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Implisit dalam Model Fisika dan Ekonomi",
    "Bab ini memodelkan besaran yang saling terikat persamaan seperti kurva indiferen dan lintasan, lalu "
    "menurunkannya secara implisit. Nilai tambahnya bukan pada rumus baru, melainkan pada pembacaan hasil: "
    "angka yang diperoleh selalu berarti perubahan satu besaran terhadap besaran lain sepanjang batasan "
    "yang dipegang tetap.",
    s(
        "Kurva indiferen dan tingkat substitusi marginal",
        "Pembaca mampu menurunkan persamaan kurva indiferen secara implisit, lalu menafsirkan hasilnya "
        "sebagai tingkat substitusi antara dua barang.",
        [
            "Bentuk umum kurva indiferen xy = k atau x^a y^b = k",
            "Hasil dy/dx = −y/x yang menyatakan tingkat substitusi marginal",
            "Contoh kurva xy = 36 dengan tingkat substitusi di titik (6, 6)",
        ],
        "Kurva indiferen adalah himpunan pasangan dua barang yang memberi tingkat kepuasan sama. Tingkat "
        "substitusi marginal adalah perubahan jumlah satu barang yang diperlukan untuk mengganti satu satuan "
        "barang lain tanpa mengubah kepuasan.",
        "Pertama turunkan persamaan kepuasan secara implisit, lalu selesaikan dy/dx, kemudian tafsirkan "
        "hasilnya sebagai perbandingan, misalnya xy = 36 memberi y + x y′ = 0 sehingga y′ = −y/x.",
        "Contoh: pada xy = 36 di titik (6, 6) tingkat substitusinya −1, dan di titik (3, 12) menjadi −4, "
        "artinya penggantian menjadi makin mahal. Latihan: tentukan tingkat substitusi x²y = 32 di titik "
        "(4, 2).",
        "Pembahasan tidak membahas fungsi manfaat secara umum atau syarat keseimbangan konsumen; kedua hal "
        "itu berada di luar cakupan dan hanya bentuk kurvanya yang dipakai.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi bahan perbandingan Subbab B.",
        "Menafsirkan kemiringan negatif sebagai pengurangan kepuasan, padahal tanda negatif itu hanya "
        "menandakan arah penggantian antara dua barang.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), "
        "Bab 11 tingkat substitusi marginal.",
    ),
    s(
        "Isokuan dan tingkat substitusi teknis",
        "Pembaca mampu menurunkan persamaan isokuan produksi secara implisit, lalu menafsirkan hasilnya "
        "sebagai tingkat pertukaran dua masukan.",
        [
            "Bentuk isokuan seperti K L = c atau K^{0,5} L^{0,5} = q",
            "Hasil dK/dL yang menyatakan pertukaran tenaga kerja dengan modal",
            "Contoh isokuan K L = 100 di titik (10, 10) dan (5, 20)",
        ],
        "Isokuan adalah himpunan pasangan masukan produksi yang menghasilkan keluaran sama. Tingkat "
        "substitusi teknis adalah perubahan jumlah satu masukan yang diperlukan untuk mengganti satu satuan "
        "masukan lain tanpa mengubah keluaran.",
        "Pertama turunkan persamaan isokuan secara implisit dengan masukan kedua sebagai peubah terikat, lalu "
        "selesaikan turunannya, kemudian tafsirkan, misalnya K L = 100 memberi K′ = −K/L.",
        "Contoh: pada K L = 100 di titik (10, 10) tingkat pertukarannya −1, sedangkan di (5, 20) menjadi −4. "
        "Latihan: tentukan tingkat pertukaran isokuan K^{0,5} L^{0,5} = 10 di titik (4, 25).",
        "Pembahasan tidak membahas peminimuman biaya produksi yang sudah menjadi isi Buku 05 Bab 15; di sini "
        "hanya bentuk kurvanya yang diturunkan.",
        "Subbab ini memakai pola Subbab A dan menjadi bahan pemeriksaan Subbab C.",
        "Menukar peran peubah terikat tanpa mengganti tanda hasil, sehingga tafsiran pertukarannya menjadi "
        "terbalik.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), "
        "Bab 11 isokuan dan tingkat substitusi teknis.",
    ),
    s(
        "Lintasan partikel dan garis singgungnya",
        "Pembaca mampu menentukan garis singgung lintasan yang dinyatakan secara implisit, lalu "
        "menafsirkannya sebagai arah gerak partikel di satu titik.",
        [
            "Bentuk lintasan seperti x² + 4y² = 16 atau x² − y² = 4",
            "Penentuan kemiringan dan arah gerak di satu titik",
            "Contoh lintasan elips di titik (2, √3)",
        ],
        "Lintasan implisit adalah kurva yang dilalui partikel dan dinyatakan sebagai persamaan yang mengikat "
        "kedua koordinat. Garis singgungnya menunjukkan arah gerak sesaat di satu titik.",
        "Pertama hitung dy/dx secara implisit, lalu tentukan nilainya di titik yang dibahas, kemudian "
        "tuliskan garis singgungnya, misalnya x² + 4y² = 16 memberi y′ = −x/(4y).",
        "Contoh: pada x² + 4y² = 16 di titik (2, √3) kemiringannya −1/(2√3) ≈ −0,2887, sehingga garis "
        "singgungnya y − √3 = −0,2887(x − 2). Latihan: tentukan garis singgung x² − y² = 4 di titik (3, √5).",
        "Pembahasan tidak membahas kecepatan dan percepatan sebagai turunan terhadap waktu; parameter waktu "
        "tidak dipakai karena persamaan di sini hanya mengikat kedua koordinat.",
        "Subbab ini memakai garis singgung Bab 3 Subbab D dan menjadi bahan tafsiran Subbab D.",
        "Menafsirkan kemiringan garis singgung sebagai kecepatan, padahal kemiringan hanya menunjukkan arah "
        "lintasan, bukan besar kecepatan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 garis singgung lintasan implisit.",
    ),
    s(
        "Membaca hasil turunan sebagai laju penggantian",
        "Pembaca mampu menafsirkan hasil turunan implisit pada model sebagai laju penggantian, lalu "
        "menuliskannya dalam kalimat bidang asalnya.",
        [
            "Aturan penafsiran: hasil turunan dibaca sebagai per satuan peubah bebas",
            "Pemeriksaan tanda dan besaran hasil pada dua titik berbeda",
            "Contoh kalimat tafsiran pada kurva indiferen dan pada lintasan",
        ],
        "Laju penggantian adalah banyaknya perubahan peubah terikat untuk setiap satu satuan perubahan peubah "
        "bebas sepanjang batasan tetap dipegang. Nilai turunan implisit selalu dibaca dengan cara ini.",
        "Pertama sebut batasan yang dipegang tetap, lalu sebut peubah bebasnya, kemudian nyatakan hasilnya "
        "sebagai perbandingan, misalnya pada xy = 36 di titik (3, 12) setiap tambahan satu unit x menuntut "
        "pengurangan empat unit y.",
        "Contoh: pada lintasan x² + 4y² = 16 di titik (2, √3) setiap tambahan kecil x menurunkan y sebesar "
        "0,2887 kali tambahan itu. Latihan: tuliskan kalimat tafsiran untuk isokuan K L = 100 di titik "
        "(5, 20).",
        "Pembahasan tidak membahas penafsiran untuk perubahan besar; turunan hanya sah untuk perubahan kecil, "
        "dan hampiran untuk perubahan besar memerlukan bahan Buku 08.",
        "Subbab ini memakai tafsiran Subbab A sampai C dan menjadi bahan laporan pada Bab 20.",
        "Menafsirkan hasil turunan sebagai perbandingan jumlah total, padahal nilainya berlaku untuk "
        "perubahan kecil di satu titik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 tafsiran laju pada persamaan "
        "implisit.",
    ),
    s(
        "Kasus batas: model yang berlaku hanya pada sebagian kurva",
        "Pembaca mampu menunjukkan model implisit yang hanya bermakna pada sebagian kurvanya, lalu "
        "menetapkan batas keberlakuannya.",
        [
            "Contoh kurva indiferen yang hanya bermakna untuk x > 0 dan y > 0",
            "Contoh lintasan yang hanya berlaku sampai titik tertentu",
            "Penetapan batas sebagai bagian dari laporan hasil",
        ],
        "Batas keberlakuan model adalah bagian kurva tempat model masih bermakna dalam bidang asalnya. Di luar "
        "bagian itu persamaannya tetap dapat diturunkan, tetapi hasilnya tidak lagi dapat ditafsirkan.",
        "Pertama tetapkan batas bidang, misalnya jumlah barang tidak negatif, lalu periksa bagian kurva yang "
        "masih masuk batas itu, kemudian nyatakan batasnya pada laporan, misalnya xy = 36 hanya bermakna "
        "untuk x > 0 dan y > 0.",
        "Contoh: kurva xy = 36 tetap terdefinisi untuk x negatif, tetapi tafsiran ekonominya hilang di sana, "
        "sedangkan lintasan x² + 4y² = 16 hanya berlaku sampai titik (±4, 0). Latihan: tetapkan batas "
        "keberlakuan model K L = 100.",
        "Pembahasan berhenti pada penetapan batas; pemilihan model yang lebih sesuai menuntut pengetahuan "
        "bidang dan tidak dibahas di sini.",
        "Subbab ini menutup Bab 14 dan menjadi bekal laporan Bab 20.",
        "Menurunkan model di luar batas keberlakuannya, sehingga hasilnya secara matematis benar tetapi tidak "
        "dapat ditafsirkan.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), "
        "Bab 11 batas keberlakuan model ekonomi.",
    ),
)
