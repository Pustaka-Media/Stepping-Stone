# SAMPEL ACAK 10 PERSEN FIELD - RONDE 3

Dibangun oleh `buat_sampel_acak.py`. Sampel ini untuk spot-check Q8 Auditor.

- Populasi        : 350 field pada 7 bab (Bab 1 sampai 7)
- Benih           : 20261018  (ditetapkan dari tanggal 2026-10-15 + nomor ronde, bukan dari jam)
- Jumlah terpilih : 35 field = round(350 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 3 20261018`

Isi field disalin apa adanya dari `b03_brief_*.py` supaya yang diuji Auditor
adalah teks yang sesungguhnya terpakai, bukan ringkasannya.

Sebaran sampel per bab: Bab 1 = 7, Bab 2 = 6, Bab 3 = 6, Bab 4 = 1, Bab 5 = 2, Bab 6 = 8, Bab 7 = 5

## B1/A [Tujuan] - 160 karakter

Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu

## B1/C [Kesalahan umum] - 248 karakter

memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan

## B1/C [Persamaan atau metode] - 228 karakter

pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 memberi 0,99999983 sehingga dugaannya L = 1

## B1/D [Kedalaman] - 197 karakter

Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini

## B1/D [Kesalahan umum] - 230 karakter

membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan bentuk sederhananya sebagai dua objek yang identik

## B1/D [Keterkaitan] - 141 karakter

Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7

## B1/E [Keterkaitan] - 160 karakter

Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18

## B2/A [Asumsi dan batas] - 205 karakter

Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 1

## B2/A [Kedalaman] - 181 karakter

Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini

## B2/A [Keterkaitan] - 145 karakter

Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2

## B2/B [Notasi] - 118 karakter

0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε

## B2/D [Contoh penerapan] - 345 karakter

Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431

## B2/E [Persamaan atau metode] - 304 karakter

pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya simpulkan hanya delta yang dirumuskan dari epsilon yang sah

## B3/A [Kedalaman] - 184 karakter

Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab ini

## B3/A [Kesalahan umum] - 254 karakter

menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan

## B3/B [Istilah dan definisi] - 156 karakter

Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a

## B3/C [Kedalaman] - 148 karakter

Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi jenis keterputusan yang muncul tidak diberikan di subbab ini

## B3/D [Cakupan] - 163 karakter

Domain alami dari akar dan logaritma, pendekatan dari arah yang tersedia, dan penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada

## B3/D [Keterkaitan] - 147 karakter

Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17

## B4/B [Kesalahan umum] - 246 karakter

memakai δ = ε/5 tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 kehilangan dasarnya; membulatkan delta ke atas sehingga ketaksamaan akhirnya justru terlampaui; menyusun penaksiran yang melingkar karena memakai kesimpulan yang belum diperoleh

## B5/D [Notasi] - 127 karakter

sin 3x / x ditulis ulang sebagai 3 · sin 3x / 3x; bentuk (1 − cos x)/x² ditulis ulang memakai identitas 1 − cos x = 2 sin²(x/2)

## B5/E [Kesalahan umum] - 238 karakter

menyatakan domain q sebagai domain p padahal p menolak dua titik tambahan; menghitung p(1) = −1,5 tanpa menyadari bahwa p tidak terdefinisi di titik itu; membatalkan faktor yang sebenarnya tidak sekutu karena tanda atau pangkatnya berbeda

## B6/A [Asumsi dan batas] - 173 karakter

Ketaksamaan penjepit hanya dituntut pada selang sekitar titik, sedangkan pembuktian teorema apit dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 35 Bab 1

## B6/A [Contoh penerapan] - 269 karakter

Contoh pertama memakai x² sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi −0,00544021 dan x = 0,01 memberi −0,00005064; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,1; 0,1) tanpa titik nol dengan −x² = −0,01 dan x² = 0,01 di ujung selang

## B6/B [Tujuan] - 159 karakter

Melatih pemilihan dua fungsi penjepit yang limitnya sudah diketahui lebih dulu, karena teorema apit hanya bekerja bila kedua ujungnya menuju bilangan yang sama

## B6/C [Asumsi dan batas] - 189 karakter

Sudut diukur dalam radian dan x berada pada selang 0 < x < π/2, sedangkan pembuktian menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: Trigonometri buku 04 sampai 07

## B6/C [Keterkaitan] - 136 karakter

Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di Buku 01 Bab 15

## B6/D [Notasi] - 107 karakter

usulan sin x < x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1; sifat ganjilnya ditulis sin(−x) = −sin x

## B6/D [Tujuan] - 165 karakter

Melatih penolakan sebuah usulan penjepit dengan menemukan bagian selang tempat ketaksamaannya berbalik, karena penjepit yang cacat menghasilkan kesimpulan yang cacat

## B6/E [Notasi] - 102 karakter

f(x) = x sin(1/x) dengan x ≠ 0; penjepitnya −|x| ≤ x sin(1/x) ≤ |x| yang diperoleh dari |sin(1/x)| ≤ 1

## B7/A [Cakupan] - 178 karakter

Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya, penerapan teorema apit pada fungsi tengah, dan perluasan hasilnya ke x negatif lewat kegenapan

## B7/B [Asumsi dan batas] - 213 karakter

Identitas sudut paruh dipakai sebagai alat yang sudah terbukti kebenarannya, sedangkan penurunan menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: berkas Trigonometri buku 04 sampai buku 07

## B7/B [Tujuan] - 182 karakter

Menetapkan nilai limit kosinus di titik nol lalu menurunkan dua bentuk selisih satu kurang kosinus yang sering tampil sebagai pembilang, yaitu yang dibagi x dan yang dibagi x kuadrat

## B7/C [Contoh penerapan] - 326 karakter

Contoh pertama memakai tan x / x yang berlaku untuk 0 < |x| < π/2 dengan x = 0,05 sehingga tan 0,05 = 0,05004171 dan hasil baginya 1,00083417; contoh kedua mengambil x = 1,57 yang berlaku sangat dekat dengan titik luar domain karena π/2 = 1,57079633 sehingga tan 1,57 = 1255,7656 dan bentuk bakunya jelas tidak berlaku di situ

## B7/E [Kesalahan umum] - 258 karakter

menyebut sinc(0) = 1 sebagai nilai asli fungsi padahal nilai itu hasil sebuah penetapan ulang; mengira lubang di titik nol membuat limit fungsi sinc tidak ada; menyamakan fungsi sinc dengan fungsi sinus sehingga nol-nolnya dianggap berada di tempat yang sama
