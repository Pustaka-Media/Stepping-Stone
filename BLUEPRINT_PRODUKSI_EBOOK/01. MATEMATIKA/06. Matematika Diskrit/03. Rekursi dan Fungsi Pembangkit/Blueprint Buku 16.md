<h1>Fungsi Pembangkit untuk Penghitungan</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> fungsi pembangkit biasa (OGF) untuk penghitungan diskrit—representasi deret pangkat formal, barisan satu dan konstan, operasi penjumlahan, pengurangan, pergeseran indeks, penyaringan genap-ganjil, perkalian konvolusi Cauchy, pemodelan pemilihan berulang dan berbatas (bawah, atas, paritas, kelipatan), penyelesaian relasi rekursi linear homogen maupun non-homogen lewat OGF, ekstraksi koefisien (pecahan parsial, pembagian polinom, diferensiasi/integrasi formal, pemotongan modulo xⁿ⁺¹), tabel referensi OGF dasar, analisis kesalahan umum, latihan bertahap, soal cerita pembagian objek, taksiran koefisien besar untuk OGF rasional, gabungan rekursi-OGF, serta kajian kasus penukaran uang. Solusi rekursi homogen dengan akar karakteristik menjadi milik Buku 14; solusi rekursi non-homogen dan penerapan kondisi awal secara langsung menjadi milik Buku 15; fungsi pembangkit momen (MGF) variabel acak menjadi milik cabang Probabilitas Buku 16; uji konvergensi analitik deret tak hingga menjadi milik cabang Kalkulus Buku 30.</p>

<details>
<summary><h2>Bab 1: Gagasan fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun jembatan dari barisan bilangan menuju deret pangkat formal sebagai wadah aljabar yang menyimpan seluruh suku barisan sekaligus.</p>
  <details>
  <summary><h3>A. Mengemas barisan bilangan menjadi deret pangkat formal</h3></summary>
  <p><strong>Catatan:</strong> Barisan (a₀, a₁, a₂, …) diwakili oleh satu objek aljabar tunggal berbentuk ∑ aₙxⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi pembangkit biasa (OGF) dari sebuah barisan bilangan hingga maupun tak hingga.</p>
  <h4>Poin bahasan</h4><p>Transformasi barisan berindeks nol ke deret pangkat formal; peran variabel x sebagai penanda posisi pangkat; pembedaan barisan berhingga (polinom) dan tak hingga (deret formal); pembacaan kembali suku dari koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>OGF barisan (aₙ)ₙ≥₀ adalah G(x) = ∑ₙ₌₀^∞ aₙxⁿ dalam gelanggang deret pangkat formal ℝ[[x]]; koefisien xⁿ ditulis dengan operator [xⁿ]G(x) = aₙ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tulis suku mulai indeks 0; kalikan aₙ dengan xⁿ; jumlahkan semua suku; untuk barisan hingga yang berakhir di indeks m, hentikan penjumlahan di xᵐ dan anggap aₙ = 0 bagi n melebihi m.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (3, 0, 5, 2) menghasilkan polinom G(x) = 3 + 5x² + 2x³, sehingga [x¹]G(x) = 0 dan [x³]G(x) = 2. Latihan: susun OGF barisan (1, −2, 4, −8) dan tentukan [x²] serta [x⁴].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengodean aljabar formal tanpa menuntut x disubstitusikan nilai numerik. Uji konvergensi deret pangkat analitik menjadi milik Kalkulus Buku 30.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan notasi barisan rekursif dari Buku 14 dan Buku 15 serta menjadi fondasi seluruh operasi di Bab 2 sampai Bab 18. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku bernilai nol saat menghitung posisi indeks sehingga koefisien bergeser satu pangkat ke kiri.</p>
  </details>
  <details>
  <summary><h3>B. Variabel x sebagai gantungan label pangkat bukan bilangan</h3></summary>
  <p><strong>Catatan:</strong> Dalam kombinatorika formal, x berfungsi sebagai pemisah tempat (indeterminate) bukan peubah fungsi real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perlakuan deret pangkat formal dari fungsi kalkulus biasa agar pembaca tidak terjebak masalah daerah asal.</p>
  <h4>Poin bahasan</h4><p>Makna xⁿ sebagai penyimpan informasi urutan ke-n; kesamaan dua OGF ditentukan oleh kesamaan koefisien demi koefisien; alasan mengapa jari-jari konvergensi tidak menghentikan manipulasi kombinatorial.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua deret formal A(x) = ∑ aₙxⁿ dan B(x) = ∑ bₙxⁿ dikatakan sama (A = B) jika dan hanya jika aₙ = bₙ untuk setiap bilangan bulat n ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kesamaan: samakan koefisien pangkat identik [xⁿ]A(x) = [xⁿ]B(x) secara terpisah untuk n = 0, 1, 2, …, tanpa mensubstitusi x = 1 atau x = 2 ke bentuk tertutup yang belum dijamin konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada barisan deret faktorial (0!, 1!, 2!, 3!, …), OGF ∑ n!xⁿ divergen untuk setiap x ≠ 0 sebagai fungsi real, tetapi tetap sah disimpan dan dijumlahkan sebagai deret formal. Latihan: jelaskan mengapa persamaan [x²](1 + 3x + 5x²) = 5 sah tanpa menyebut nilai x.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang Banach, konvergensi seragam, atau deret Taylor kompleks yang dibahas pada cabang Analisis/Kalkulus.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kerangka kerja Bab 1A dan mencegah kekeliruan saat menurunkan identitas deret geometri di Bab 2. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dua deret formal hanya dengan mengecek nilainya pada x = 1 sehingga deret berbeda terdeteksi sama secara keliru.</p>
  </details>
  <details>
  <summary><h3>C. Membaca masalah cacah sebagai barisan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Setiap pertanyaan 'berapa banyak cara menyusun n objek?' diterjemahkan menjadi pencarian aₙ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan skenario penghitungan diskrit ke barisan target sebelum membentuk ekspresi deret.</p>
  <h4>Poin bahasan</h4><p>Identifikasi parameter ukuran n; penentuan kasus dasar n = 0 (objek kosong); pemeriksaan nilai awal a₀, a₁, a₂, a₃ secara manual sebagai jangkar verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Misal aₙ menyatakan cacah konfigurasi berukuran n; maka OGF masalah tersebut ialah F(x) = ∑ₙ₌₀^∞ aₙxⁿ dengan a₀ menyatakan cacah konfigurasi kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: definisikan makna aₙ dalam satu kalimat tegas; hitung manual n = 0, 1, 2, 3; susun empat suku pertama F(x) = a₀ + a₁x + a₂x² + a₃x³ + … sebagai kontrol awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk cacah string biner sepanjang n, diperoleh a₀ = 1 (string kosong), a₁ = 2, a₂ = 4, a₃ = 8 sehingga F(x) = 1 + 2x + 4x² + 8x³ + …. Latihan: tulis empat suku pertama OGF untuk cacah subset dari himpunan beranggota n.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada barisan berindeks satu variabel tunggal n; fungsi pembangkit dua peubah (bivariat) tidak menjadi bahasan inti buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju Bab 6 (perkalian sebagai pemilihan) dan Bab 15 (soal cerita pembagian objek). Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan a₀ = 0 pada masalah kombinatorial yang justru memiliki tepat 1 cara memilih nol objek.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk tertutup dibandingkan bentuk ekspansi deret</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan utama OGF terletak pada kemampuannya memampatkan deret tak hingga menjadi pecahan rasional ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyajian ekspansi suku-demi-suku dengan bentuk tertutup serta memahami manfaat masing-masing.</p>
  <h4>Poin bahasan</h4><p>Ciri ekspansi deret (koefisien langsung terlihat); ciri bentuk tertutup (ringkas dan mudah dimanipulasi aljabar); siklus dua arah: masalah → bentuk tertutup → ekspansi → koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk tertutup OGF ialah ekspresi aljabar berhingga seperti P(x)/Q(x) yang ekspansi deret formalnya di sekitar 0 mereproduksi barisan (aₙ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja pemodelan: (1) terjemahkan aturan cacah ke faktor deret, (2) ringkas tiap faktor ke bentuk tertutup, (3) kalikan/jumlahkan secara aljabar, (4) ekstrak kembali [xⁿ] dari hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspansi 1 + 2x + 4x² + 8x³ + … setara secara formal dengan bentuk tertutup 1/(1 − 2x). Latihan: uji bahwa perkalian (1 − 2x)(1 + 2x + 4x² + 8x³) menghasilkan 1 − 16x⁴.</p>
  <h4>Batas Cakupan</h4><p>Penurunan bentuk tertutup melalui uji rasio atau selang konvergensi kalkulus bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola pikir utama yang dipakai ulang di Bab 2, Bab 3, Bab 9, dan Bab 10. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk tertutup 1/(1 − x) hanya berarti operasi pembagian aritmetika biasa tanpa kaitan ke deret koefisiennya.</p>
  </details>
  <details>
  <summary><h3>E. Notasi ekstraksi koefisien [xⁿ] dan sifat dasarnya</h3></summary>
  <p><strong>Catatan:</strong> Operator [xⁿ] memungkinkan penulisan langkah ekstraksi secara rapi tanpa kata-kata berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai notasi [xⁿ] untuk membaca suku tertentu dari polinom maupun hasil perkalian aljabar.</p>
  <h4>Poin bahasan</h4><p>Sifat linearitas [xⁿ](cA + dB) = c[xⁿ]A + d[xⁿ]B; sifat pergeseran pangkat [xⁿ](xᵏA) = [xⁿ⁻ᵏ]A untuk n ≥ k dan bernilai 0 jika n kurang dari k.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator ekstraksi [xⁿ]: ℝ[[x]] → ℝ memetakan setiap deret formal ∑ aᵢxⁱ ke koefisien skalar aₙ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung [xⁿ](xᵏA(x)): periksa apakah n ≥ k; jika ya, geser indeks dan hitung [xⁿ⁻ᵏ]A(x); jika tidak, langsung hasilkan 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [x⁵](x²(1 + 3x + 4x² + 7x³)) = [x³](1 + 3x + 4x² + 7x³) = 7, sedangkan [x¹](x²(1 + 3x)) = 0. Latihan: tentukan [x⁴](x³/(1 − x) − 2x/(1 − 2x)).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat bulat non-negatif n ≥ 0; deret Laurent berpangkat negatif tidak dipakai.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara intensif di Bab 4 (pergeseran indeks), Bab 7 (binomial negatif), dan Bab 10 (ekstraksi koefisien). Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan indeks negatif yang tidak nol atau lupa menggeser pangkat dari n menjadi n − k saat menarik xᵏ keluar.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan fungsi pembangkit biasa dan fungsi pembangkit momen</h3></summary>
  <p><strong>Catatan:</strong> Nama yang mirip sering membingungkan pembaca yang juga mempelajari statistika dan peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan, definisi, dan domain penerapan OGF kombinatorial terhadap MGF dalam teori peluang.</p>
  <h4>Poin bahasan</h4><p>Struktur OGF (∑ aₙxⁿ, variabel formal, cacah diskrit); struktur MGF (E[e^(tX)], nilai ekspektasi, momen distribusi peluang); daftar periksa cepat memilih notasi yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>OGF: G(x) = ∑ aₙxⁿ dengan aₙ bilangan cacah kombinatorial; MGF: M_X(t) = E[e^(tX)] untuk variabel acak X dengan parameter real t di sekitar 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan OGF bila pertanyaan menanyakan banyak cara/konfigurasi diskrit; beralihlah ke MGF hanya bila diminta rata-rata, varians, atau momen ke-k dari distribusi probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Lemparan dua dadu bersisi enam menggunakan OGF (x + x² + x³ + x⁴ + x⁵ + x⁶)² untuk menghitung banyak pasangan jumlah 7 yaitu [x⁷] = 6, tanpa membagi 36 terlebih dahulu. Latihan: pilah lima kasus mana yang memakai OGF dan mana yang memakai MGF.</p>
  <h4>Batas Cakupan</h4><p>MGF dan fungsi karakteristik variabel acak merupakan cakupan cabang Probabilitas Buku 16, bukan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan terhadap cabang Probabilitas serta menyiapkan pembaca masuk ke Bab 2. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor 1/n! secara tidak sengaja ke OGF padahal masalah menuntut fungsi pembangkit biasa, bukan eksponensial atau MGF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi pembangkit barisan satu</h2></summary>
<p><strong>Catatan:</strong> Bab kedua membedah barisan paling mendasar (1, 1, 1, …) beserta bentuk tertutup geometri 1/(1 − x) dan variasinya.</p>
  <details>
  <summary><h3>A. Penurunan formal identitas 1/(1 − x) = ∑ xⁿ</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian aljabar dilakukan lewat perkalian langsung tanpa perlu limit parsial kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa kebalikan perkalian dari (1 − x) di gelanggang deret formal adalah 1 + x + x² + ….</p>
  <h4>Poin bahasan</h4><p>Teleskop perkalian (1 − x)(1 + x + x² + …); keunikan invers perkalian deret formal yang suku konstannya bernilai 1; syarat a₀ ≠ 0 agar deret dapat dibalik.</p>
  <h4>Definisi &amp; notasi</h4><p>1/(1 − x) = ∑ₙ₌₀^∞ xⁿ = 1 + x + x² + x³ + … karena (1 − x)∑ₙ₌₀^∞ xⁿ = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis S = 1 + x + x² + x³ + …; hitung xS = x + x² + x³ + …; kurangkan S − xS = 1 sehingga (1 − x)S = 1; simpulkan S = 1/(1 − x).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji koefisien n = 0 hingga n = 4 pada (1 − x)(1 + x + x² + x³ + x⁴) = 1 − x⁵, tampak suku tengah saling meniadakan. Latihan: buktikan invers formal (1 + x) adalah ∑ (−1)ⁿxⁿ.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus jumlah tak hingga melalui limit lim_{N→∞} x^{N+1} = 0 karena berada pada ranah analisis real.</p>
  <h4>Keterkaitan</h4><p>Menjadi balok bangun utama untuk Bab 3 (barisan konstan), Bab 7 (pangkat binomial negatif), dan Bab 11 (tabel referensi). Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap identitas 1/(1 − x) = ∑ xⁿ hanya berlaku untuk |x| kurang dari 1 saat memanipulasi koefisien formal.</p>
  </details>
  <details>
  <summary><h3>B. Barisan satu berhingga dan identitas faktorisasi (1 − x^{m+1})/(1 − x)</h3></summary>
  <p><strong>Catatan:</strong> Banyak kendala pembatasan di kombinatorika memotong barisan satu tepat sampai pangkat ke-m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah jumlah berhingga 1 + x + x² + … + xᵐ menjadi bentuk pecahan ringkas untuk memudahkan perkalian.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara jumlah hingga m+1 suku dengan selisih dua deret tak hingga; makna batas maksimum m pada objek yang boleh dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₖ₌₀^m xᵏ = 1 + x + … + xᵐ = (1 − x^{m+1})/(1 − x) untuk bilangan bulat m ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pangkat tertinggi m; naikkan menjadi m + 1 pada pembilang; bentuk (1 − x^{m+1})/(1 − x); periksa banyak suku = m + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilihan mengambil 0 sampai 4 koin identik memiliki OGF 1 + x + x² + x³ + x⁴ = (1 − x⁵)/(1 − x). Latihan: ubah 1 + x + x² + … + x⁹ ke bentuk tertutup dan hitung jumlah sukunya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deret geometri tak hingga bernilai numerik untuk r rasional selain peran koefisien formal.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung di Bab 8 (pembatasan jumlah objek) dan Bab 18 (penukaran uang dengan stok koin terbatas). Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis (1 − xᵐ)/(1 − x) padahal suku tertinggi adalah xᵐ sehingga pangkat xᵐ ikut terbuang.</p>
  </details>
  <details>
  <summary><h3>C. Variasi tanda berselang 1/(1 + x) = ∑ (−1)ⁿxⁿ</h3></summary>
  <p><strong>Catatan:</strong> Mengganti x dengan −x membalik tanda setiap suku berindeks ganjil secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk dan membaca koefisien barisan tanda berselang (1, −1, 1, −1, …) melalui substitusi formal −x.</p>
  <h4>Poin bahasan</h4><p>Substitusi x → −x pada 1/(1 − x); efek pangkat genap dan ganjil pada tanda koefisien; penggunaan dalam penyaringan paritas.</p>
  <h4>Definisi &amp; notasi</h4><p>1/(1 + x) = ∑ₙ₌₀^∞ (−1)ⁿxⁿ = 1 − x + x² − x³ + x⁴ − … dengan [xⁿ](1/(1 + x)) = (−1)ⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap x di 1/(1 − x) menjadi (−x); rapikan 1 − (−x) = 1 + x; nyatakan koefisien n sebagai 1 jika n genap dan −1 jika n ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [x⁷](1/(1 + x)) = (−1)⁷ = −1 dan [x¹²](1/(1 + x)) = 1. Latihan: tentukan [x⁶](1/(1 + x) + 1/(1 − x)).</p>
  <h4>Batas Cakupan</h4><p>Hanya substitusi formal −x; transformasi fungsi genap-ganjil pada integral tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan alami 1/(1 − x) untuk menyaring indeks genap dan ganjil pada Bab 2D dan Bab 4. Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan [xⁿ](1/(1 + x)) = −1 untuk semua n tanpa memeriksa paritas pangkat.</p>
  </details>
  <details>
  <summary><h3>D. Barisan indikator genap dan ganjil dari 1/(1 − x²)</h3></summary>
  <p><strong>Catatan:</strong> Meloncat dua langkah per suku menghasilkan deret yang hanya menyisakan pangkat genap atau pangkat ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi pembangkit untuk memilih objek dalam jumlah genap saja atau ganjil saja.</p>
  <h4>Poin bahasan</h4><p>Substitusi x → x² pada 1/(1 − x); penyusunan indikator genap (1, 0, 1, 0, …) dan ganjil (0, 1, 0, 1, …); hubungan rata-rata dari 1/(1 − x) dan 1/(1 + x).</p>
  <h4>Definisi &amp; notasi</h4><p>1/(1 − x²) = ∑ₖ₌₀^∞ x^{2k} = 1 + x² + x⁴ + …; sedangkan x/(1 − x²) = ∑ₖ₌₀^∞ x^{2k+1} = x + x³ + x⁵ + ….</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kelipatan d: bentuk 1/(1 − xᵈ) = ∑ x^{dk}; untuk sisa r saat dibagi d (0 ≤ r kurang dari d): kalikan dengan xʳ menjadi xʳ/(1 − xᵈ).</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak cara mengambil buku dalam jumlah ganjil tak terbatas diwakili x/(1 − x²) = x + x³ + x⁵ + …. Latihan: tulis bentuk tertutup barisan (0, 0, 1, 0, 0, 1, …) untuk indeks kongruen 2 mod 3.</p>
  <h4>Batas Cakupan</h4><p>Penyaringan kongruensi kompleks dengan akar satuan kompleks (roots of unity filter) berada di luar lingkup dasar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemodelan kendala paritas di Bab 8 dan soal cerita pengemasan di Bab 15. Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah meletakkan faktor x pada pembilang saat membentuk deret pangkat ganjil sehingga indeks nol justru bernilai 1.</p>
  </details>
  <details>
  <summary><h3>E. Pergeseran awal barisan satu dengan faktor xᵏ/(1 − x)</h3></summary>
  <p><strong>Catatan:</strong> Ketika penghitungan dimulai dari k alih-alih 0, seluruh barisan cukup digeser ke kanan sejauh k posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan barisan dengan k nol di depan diikuti deret angka satu tanpa henti.</p>
  <h4>Poin bahasan</h4><p>Arti kombinatorial 'minimal k objek dipilih'; faktor pengali xᵏ sebagai penggeser pangkat ke kanan; verifikasi koefisien sebelum dan sesudah k.</p>
  <h4>Definisi &amp; notasi</h4><p>xᵏ/(1 − x) = ∑ₙ₌ₖ^∞ xⁿ = xᵏ + x^{k+1} + x^{k+2} + … dengan koefisien 0 untuk n kurang dari k dan 1 untuk n ≥ k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis syarat minimal k; keluarkan faktor xᵏ; sisakan pilihan sisa mulai 0 yaitu 1/(1 − x); gabungkan menjadi xᵏ/(1 − x).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (0, 0, 0, 1, 1, 1, …) yang dimulai pada indeks 3 memiliki OGF x³/(1 − x). Latihan: nyatakan OGF barisan bernilai 1 hanya pada 2 ≤ n ≤ 5 dalam bentuk pecahan rasional.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergeseran indeks mundur tak berhingga yang memunculkan pangkat negatif x⁻¹.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam Bab 8 (batas bawah dan atas variabel) dan Bab 15 (pembagian objek dengan syarat minimum). Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi total n dengan k saat membaca [xⁿ](xᵏ/(1 − x)) dalam kombinasi bersama faktor lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fungsi pembangkit barisan konstan</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga memperluas barisan satu menuju barisan konstan c, barisan geometri crⁿ, serta barisan aritmetika dasar.</p>
  <details>
  <summary><h3>A. Skala konstanta c/(1 − x) untuk barisan konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan seluruh deret dengan konstanta skalar c menggandakan setiap suku tanpa menggeser pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dan mengenali fungsi pembangkit barisan (c, c, c, …) untuk sembarang konstanta real c.</p>
  <h4>Poin bahasan</h4><p>Sifat homogenitas deret formal c ∑ aₙxⁿ = ∑ (caₙ)xⁿ; perbedaan antara konstanta sebagai koefisien semua suku versus konstanta di indeks 0 saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk konstanta c ∈ ℝ, c/(1 − x) = ∑ₙ₌₀^∞ cxⁿ = c + cx + cx² + ….</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap suku n ≥ 0 bernilai sama sebesar c, langsung tulis c/(1 − x). Jika hanya a₀ yang berbeda (misal a₀ = b dan aₙ = c untuk n ≥ 1), tulis b + cx/(1 − x).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (5, 5, 5, 5, …) memiliki OGF 5/(1 − x), sedangkan barisan (2, 5, 5, 5, …) memiliki OGF 2 + 5x/(1 − x) = (2 + 3x)/(1 − x). Latihan: tentukan OGF barisan (7, 7, 7, 0, 0, 0, …).</p>
  <h4>Batas Cakupan</h4><p>Skalar terbatas pada bilangan real/rasional; medan hingga 𝔽_p tidak diulas di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2A dan menjadi dasar penjumlahan kombinasi linear di Bab 4. Rujukan: Brualdi (2010), Bab 7; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1/(1 − cx) padahal yang diminta barisan konstan c, sehingga justru memperoleh barisan geometri cⁿ.</p>
  </details>
  <details>
  <summary><h3>B. Barisan geometri crⁿ dari bentuk tertutup c/(1 − rx)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti x dengan rx melahirkan pertumbuhan eksponensial murni rⁿ di dalam koefisien xⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan membaca fungsi pembangkit barisan geometri aₙ = crⁿ untuk nilai r positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Substitusi formal x → rx ke identitas 1/(1 − x); peran parameter r sebagai rasio suku berurutan; pembacaan kembali a₀ = c dan rasio = r dari pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>c/(1 − rx) = ∑ₙ₌₀^∞ crⁿxⁿ = c + crx + cr²x² + cr³x³ + ….</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah pecahan bentuk a/(b − dx) menjadi bentuk baku (a/b)/(1 − (d/b)x), lalu langsung baca suku awal c = a/b dan rasio r = d/b sehingga aₙ = (a/b)(d/b)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6/(2 − 10x), bagi pembilang dan penyebut dengan 2 untuk memperoleh 3/(1 − 5x), sehingga aₙ = 3 · 5ⁿ (barisan 3, 15, 75, 375, …). Latihan: ekstrak bentuk eksplisit aₙ dari 4/(3 + 6x).</p>
  <h4>Batas Cakupan</h4><p>Solusi umum rekursi homogen berorde tinggi dengan akar karakteristik tetap menjadi fokus utama Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen utama hasil dekomposisi pecahan parsial di Bab 9 dan Bab 10. Rujukan: Brualdi (2010), Bab 7; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca rasio r = 10 dari 6/(2 − 10x) tanpa terlebih dahulu menormalkan suku konstan penyebut menjadi 1.</p>
  </details>
  <details>
  <summary><h3>C. Barisan hitung (1, 2, 3, 4, …) melalui 1/(1 − x)²</h3></summary>
  <p><strong>Catatan:</strong> Menguadratkan deret barisan satu secara alami menghitung berapa banyak pasangan pangkat berjumlah n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan antara 1/(1 − x)² dan barisan bilangan asli tergeser (n + 1).</p>
  <h4>Poin bahasan</h4><p>Perkalian Cauchy dari (1 + x + x² + …) dengan dirinya sendiri; penghitungan pasangan (i, j) non-negatif yang memenuhi i + j = n yaitu sebanyak n + 1 pasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>1/(1 − x)² = ∑ₙ₌₀^∞ (n + 1)xⁿ = 1 + 2x + 3x² + 4x³ + …; sedangkan x/(1 − x)² = ∑ₙ₌₀^∞ nxⁿ = x + 2x² + 3x³ + ….</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung [xⁿ](1/(1 − x)²) = n + 1; untuk memperoleh barisan (0, 1, 2, 3, …) yang dimulai dari 0 di indeks 0, kalikan dengan x.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pasangan bilangan cacah (i, j) berjumlah 5 adalah [x⁵](1/(1 − x)²) = 6, yakni (0,5),(1,4),(2,3),(3,2),(4,1),(5,0). Latihan: tentukan OGF barisan (2, 4, 6, 8, …).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyeluruh pangkat tinggi 1/(1 − x)ᵏ untuk k sembarang dibedah tuntas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A ke Bab 5 (perkalian deret) dan Bab 7 (kombinasi dengan pengulangan). Rujukan: Brualdi (2010), Bab 7; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara 1/(1 − x)² yang menghasilkan aₙ = n + 1 dengan x/(1 − x)² yang menghasilkan aₙ = n.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun barisan aritmetika umum aₙ = a + dn</h3></summary>
  <p><strong>Catatan:</strong> Setiap barisan aritmetika merupakan gabungan linear antara barisan konstan dan barisan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk fungsi pembangkit tertutup untuk barisan aritmetika sembarang dengan suku awal a dan beda d.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi aₙ = a · 1 + d · n; penjumlahan a/(1 − x) + dx/(1 − x)²; penyatuan penyebut menjadi (a + (d − a)x)/(1 − x)².</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₙ₌₀^∞ (a + dn)xⁿ = a/(1 − x) + dx/(1 − x)² = (a + (d − a)x)/(1 − x)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan suku indeks nol a = a₀ dan beda d = a₁ − a₀; substitusi ke a/(1 − x) + dx/(1 − x)²; samakan penyebut jika diperlukan bentuk satu pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk barisan ganjil (1, 3, 5, 7, …), a = 1 dan d = 2, sehingga G(x) = 1/(1 − x) + 2x/(1 − x)² = (1 + x)/(1 − x)². Latihan: tentukan bentuk tertutup untuk barisan (4, 7, 10, 13, …).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk barisan aritmetika tingkat satu (beda konstan); polinomial derajat tiga ke atas dibahas ringkas lewat diferensiasi formal di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menerapkan skala konstanta Bab 3A bersama barisan hitung Bab 3C sebagai prasyarat Bab 4. Rujukan: Brualdi (2010), Bab 7; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku awal barisan dimulai pada indeks 1 alih-alih indeks 0 sehingga konstanta a bergeser sebesar d.</p>
  </details>
  <details>
  <summary><h3>E. Barisan kuadrat sempurna dan trik operator x·d/dx</h3></summary>
  <p><strong>Catatan:</strong> Turunan formal mengalikan setiap koefisien aₙ dengan pangkatnya n, membuka jalan menuju barisan n².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi pembangkit barisan kuadrat (0, 1, 4, 9, 16, …) lewat turunan formal berulang.</p>
  <h4>Poin bahasan</h4><p>Tindakan operator turunan formal D(xⁿ) = nxⁿ⁻¹; pemulihan pangkat lewat perkalian x sehingga (xD)(xⁿ) = nxⁿ; penerapan dua kali untuk menghasilkan n².</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G(x) = ∑ aₙxⁿ, maka xG'(x) = ∑ naₙxⁿ; khususnya ∑ₙ₌₀^∞ n²xⁿ = x(1 + x)/(1 − x)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari G(x) = 1/(1 − x); hitung G'(x) = 1/(1 − x)² lalu kalikan x menjadi x/(1 − x)²; turunkan lagi menghasilkan (1 + x)/(1 − x)³, lalu kalikan x.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji suku awal x(1 + x)/(1 − x)³ = (x + x²)(1 + 3x + 6x² + 10x³ + …) = x + 4x² + 9x³ + 16x⁴ + …. Latihan: buktikan koefisien x³ bernilai 9.</p>
  <h4>Batas Cakupan</h4><p>Turunan didefinisikan murni secara aljabar D(∑ aₙxⁿ) = ∑ naₙxⁿ⁻¹ tanpa memakai definisi limit selisih kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan awal untuk teknik diferensiasi formal di Bab 10. Rujukan: Brualdi (2010), Bab 7; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan kembali dengan x setelah menurunkan sehingga barisan kuadrat tergeser ke indeks lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Operasi penjumlahan deret</h2></summary>
<p><strong>Catatan:</strong> Bab keempat memformalkan cara menggabungkan, memotong, menggeser, dan menyaring barisan lewat operasi linear.</p>
  <details>
  <summary><h3>A. Penjumlahan dan pengurangan dua deret suku demi suku</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan dua OGF sama persis dengan menjumlahkan dua barisan yang berada di posisi indeks identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penjumlahan, pengurangan, dan kombinasi linear dari dua atau lebih fungsi pembangkit.</p>
  <h4>Poin bahasan</h4><p>Struktur ruang vektor deret formal; aturan [xⁿ](A + B) = [xⁿ]A + [xⁿ]B; makna kombinatorial penjumlahan untuk kejadian saling lepas (aturan jumlah).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A(x) = ∑ aₙxⁿ dan B(x) = ∑ bₙxⁿ, maka αA(x) + βB(x) = ∑ (αaₙ + βbₙ)xⁿ untuk setiap α, β ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan penyebut bila keduanya pecahan rasional; gabungkan pembilang menurut pangkat x; verifikasi 3 suku pertama dari bentuk tertutup baru terhadap aₙ + bₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan barisan (1, 1, 1, …) dan (1, 2, 4, 8, …) adalah 1/(1 − x) + 1/(1 − 2x) = (2 − 3x)/((1 − x)(1 − 2x)) yang koefisiennya (2, 3, 5, 9, …). Latihan: hitung bentuk tertutup untuk aₙ = 3·2ⁿ − 5.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk penjumlahan berhingga buah deret (atau penjumlahan tak hingga bila hanya berhingga suku menyumbang di tiap pangkat xⁿ).</p>
  <h4>Keterkaitan</h4><p>Memakai fondasi Bab 2–3 dan diterapkan langsung dalam memecahkan rekursi di Bab 9. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan penyebut dengan penyebut saat menggabungkan pecahan rasional alih-alih menyamakan penyebut.</p>
  </details>
  <details>
  <summary><h3>B. Menggabungkan beberapa barisan dasar dengan pengurangan</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan membuang pola yang tidak diinginkan, misalnya menyisakan suku selain nol atau membuang pola tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekspresikan barisan berpola kompleks sebagai selisih dua atau lebih deret geometri/konstan.</p>
  <h4>Poin bahasan</h4><p>Prinsip komplemen dalam deret formal; pengurangan barisan parsial hingga untuk menyisakan ekor deret mulai indeks k.</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₙ₌ₖ^∞ aₙxⁿ = A(x) − ∑ₙ₌₀^{k−1} aₙxⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil OGF penuh A(x); hitung eksplisit suku 0 hingga k−1; kurangkan polinom suku awal tersebut dari A(x) untuk memperoleh ekor murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk barisan 2ⁿ mulai n = 3 (0, 0, 0, 8, 16, 32, …), gunakan 1/(1 − 2x) − (1 + 2x + 4x²) = 8x³/(1 − 2x). Latihan: bentuk ekor barisan aₙ = 3ⁿ untuk n ≥ 2 dengan dua cara berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik inklusi-eksklusi bertingkat yang menjadi bahasan tersendiri pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pergeseran pangkat Bab 2E dan penyelesaian rekursi di Bab 9. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung batas akhir polinom yang dikurangkan sehingga suku indeks k ikut hilang.</p>
  </details>
  <details>
  <summary><h3>C. Penjumlahan parsial dengan perkalian 1/(1 − x)</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan deret A(x) dengan 1/(1 − x) otomatis mengubah setiap suku menjadi jumlah kumulatif hingga posisi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk fungsi pembangkit barisan jumlah parsial Sₙ = a₀ + a₁ + … + aₙ tanpa menghitung sigma manual.</p>
  <h4>Poin bahasan</h4><p>Mekanisme perkalian A(x)·(1 + x + x² + …); pembacaan Sₙ = [xⁿ](A(x)/(1 − x)); pembuktian rumus jumlah bilangan asli dan jumlah kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Sₙ = ∑ₖ₌₀ⁿ aₖ, maka S(x) = ∑ₙ₌₀^∞ Sₙxⁿ = A(x)/(1 − x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali fungsi pembangkit barisan penjumlah A(x); cukup bagi A(x) dengan (1 − x); baca rumus Sₙ sebagai koefisien [xⁿ] dari pecahan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena A(x) = x/(1 − x)² menyimpan aₙ = n, maka S(x) = x/(1 − x)³ menyimpan jumlah parsial 1 + 2 + … + n = C(n+1, 2) = n(n+1)/2. Latihan: gunakan metode ini untuk membuktikan jumlah 1 + 3 + 5 + … + (2n−1) = n².</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas jumlah parsial diskrit berhingga dari 0 sampai n, bukan jumlah tak hingga deret angka.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan koefisien binomial negatif pada Bab 7 dan ekstraksi koefisien di Bab 10. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira A(x)/(1 − x) menghitung selisih antar-suku padahal justru mengakumulasi jumlah.</p>
  </details>
  <details>
  <summary><h3>D. Selisih maju antar-suku dengan perkalian (1 − x)</h3></summary>
  <p><strong>Catatan:</strong> Kebalikan dari penjumlahan parsial, mengalikan dengan (1 − x) mengembalikan barisan ke selisih antar-suku berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak barisan beda pertama aₙ − aₙ₋₁ secara aljabar menggunakan faktor (1 − x).</p>
  <h4>Poin bahasan</h4><p>Hubungan invers antara operator akumulasi 1/(1 − x) dan operator beda mundur (1 − x); penanganan suku batas n = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>(1 − x)A(x) = a₀ + ∑ₙ₌₁^∞ (aₙ − aₙ₋₁)xⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan A(x) dengan (1 − x); suku konstan tetap a₀; setiap suku n ≥ 1 berubah menjadi selisih aₙ − aₙ₋₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A(x) = ∑ (n + 1)xⁿ = 1/(1 − x)², perkalian (1 − x)A(x) = 1/(1 − x) = 1 + x + x² + … sesuai beda antar-suku yang selalu 1. Latihan: tentukan koefisien xⁿ dari (1 − x)∑ 2ⁿxⁿ.</p>
  <h4>Batas Cakupan</h4><p>Notasi operator selisih terhingga kompleks untuk interpolasi numerik tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep kunci ketika menurunkan OGF dari persamaan rekursi di Bab 9. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa suku n = 0 tetap bernilai a₀, bukan a₀ − a₁.</p>
  </details>
  <details>
  <summary><h3>E. Penyaringan suku berindeks genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi A(x) dan A(−x) menghilangkan setengah deret secara rapi tanpa perlu memeriksa satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi bagian genap (a₀, 0, a₂, 0, …) dan bagian ganjil (0, a₁, 0, a₃, …) dari sembarang OGF.</p>
  <h4>Poin bahasan</h4><p>Simetri tanda pada A(−x); rumus (A(x) + A(−x))/2 untuk mempertahankan indeks genap; rumus (A(x) − A(−x))/2 untuk mempertahankan indeks ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>A_genap(x) = (A(x) + A(−x))/2 = ∑ a_{2k}x^{2k}; A_ganjil(x) = (A(x) − A(−x))/2 = ∑ a_{2k+1}x^{2k+1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A(−x) dengan mengganti tiap x menjadi −x; jumlahkan atau kurangkan dengan A(x); bagi 2; sederhanakan bentuk pecahan rasionalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A(x) = 1/(1 − 2x), bagian genapnya ialah (1/(1 − 2x) + 1/(1 + 2x))/2 = 1/(1 − 4x²) = 1 + 4x² + 16x⁴ + …. Latihan: cari bagian ganjil dari 1/(1 − 3x) dan uji tiga suku pertamanya.</p>
  <h4>Batas Cakupan</h4><p>Penyaringan kelipatan d ≥ 3 dengan bilangan kompleks akar satuan tidak dibahas pada level dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas ide tanda berselang Bab 2C menuju manipulasi lanjutan Bab 10. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua hasil penjumlahan atau pengurangan sehingga semua koefisien terhitung ganda.</p>
  </details>
  <details>
  <summary><h3>F. Pergeseran indeks kiri dan kanan dalam penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Agar dua deret dapat dijumlahkan dalam satu simbol sigma, batas bawah dan pangkat x harus diselaraskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan indeks pangkat deret formal sebelum mengonversi persamaan rekursi menjadi bentuk tertutup.</p>
  <h4>Poin bahasan</h4><p>Pergeseran ke kanan (xᵏA(x) menggeser aₙ ke pangkat n+k); pergeseran ke kiri ((A(x) − suku awal)/xᵏ menggeser aₙ ke pangkat n−k).</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₙ₌₀^∞ a_{n+1}xⁿ = (A(x) − a₀)/x; secara umum ∑ₙ₌₀^∞ a_{n+k}xⁿ = (A(x) − ∑ᵢ₌₀^{k−1} aᵢxⁱ)/xᵏ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang sigma agar pangkat x menjadi xⁿ; pisahkan suku berindeks di bawah k yang belum muncul; nyatakan sisanya memakai A(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah ∑ₙ₌₀^∞ a_{n+2}xⁿ ke dalam A(x): diperoleh (A(x) − a₀ − a₁x)/x². Latihan: nyatakan ∑ₙ₌₂^∞ a_{n−2}xⁿ dalam bentuk A(x).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deret dua arah yang meluas ke indeks negatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah wajib pertama saat memecahkan relasi rekursi di Bab 9. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan suku awal a₀ dan a₁x saat membagi dengan x² sehingga muncul suku pangkat negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Operasi perkalian deret</h2></summary>
<p><strong>Catatan:</strong> Bab kelima membedah perkalian Cauchy dua deret formal sebagai mesin penggabung kombinasi independen.</p>
  <details>
  <summary><h3>A. Definisi konvolusi Cauchy pada perkalian dua deret</h3></summary>
  <p><strong>Catatan:</strong> Koefisien xⁿ dari hasil kali A(x)·B(x) mengumpulkan semua pasangan suku yang pangkatnya berjumlah tepat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien hasil kali dua deret pangkat formal menggunakan rumus konvolusi diskrit.</p>
  <h4>Poin bahasan</h4><p>Pengertian konvolusi (a * b)ₙ; struktur penjumlahan silang i + j = n; kejelasan mengapa tiap koefisien cₙ selalu berupa jumlah berhingga walaupun A dan B tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika C(x) = A(x)B(x), maka cₙ = ∑ₖ₌₀ⁿ aₖb_{n−k} = a₀bₙ + a₁b_{n−1} + … + aₙb₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari cₙ: daftarkan indeks k dari 0 sampai n; pasangkan aₖ dengan b_{n−k}; kalikan setiap pasangan; jumlahkan seluruh hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A(x) = 1 + 2x + 3x² dan B(x) = 4 + 5x + 6x², diperoleh c₂ = a₀b₂ + a₁b₁ + a₂b₀ = 1(6) + 2(5) + 3(4) = 28. Latihan: hitung c₃ jika keduanya diperluas satu suku lagi.</p>
  <h4>Batas Cakupan</h4><p>Konvolusi kontinu integral (f * g)(t) untuk transformasi Laplace atau Fourier tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti teknis bagi Bab 6 (perkalian sebagai pemilihan) dan Bab 14 (latihan perkalian deret). Rujukan: Brualdi (2010), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien seletak aₙ·bₙ alih-alih menjumlahkan semua pasangan indeks berjumlah n.</p>
  </details>
  <details>
  <summary><h3>B. Sifat aljabar: komutatif, asosiatif, dan distributif</h3></summary>
  <p><strong>Catatan:</strong> Hukum-hukum aljabar dasar memungkinkan kita mengelompokkan faktor dalam urutan yang paling hemat perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat gelanggang komutatif ℝ[[x]] untuk menyederhanakan perkalian tiga atau lebih deret.</p>
  <h4>Poin bahasan</h4><p>Komutativitas A·B = B·A; asosiatif (A·B)·C = A·(B·C); distributif A·(B + C) = A·B + A·C; elemen identitas perkalian bernilai 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap A, B, C ∈ ℝ[[x]]: AB = BA, (AB)C = A(BC), A(B + C) = AB + AC, dan 1·A = A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengekspansi produk panjang, urutkan dan kelompokkan faktor yang saling meniadakan (seperti (1 − x) dan 1/(1 − x)).</p>
  <h4>Contoh &amp; latihan</h4><p>Daripada mengalikan tiga polinom besar, hitung ((1 − x)(1 + x + x² + x³))·(1 + 2x) = (1 − x⁴)(1 + 2x) = 1 + 2x − x⁴ − 2x⁵. Latihan: sederhanakan (1 − x)²·(1 + x)²·1/(1 − x²)².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian abstrak aksioma gelanggang komutatif.</p>
  <h4>Keterkaitan</h4><p>Membantu efisiensi manipulasi di Bab 8 dan Bab 14. Rujukan: Brualdi (2010), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoret faktor secara tidak sah atau mengasumsikan semua deret memiliki invers perkalian.</p>
  </details>
  <details>
  <summary><h3>C. Perkalian dua polinom berhingga secara terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Tabel koefisien atau skema pengelompokan pangkat mencegah ada pasangan suku yang terlewat atau terhitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seluruh koefisien hasil kali dua polinom berderajat kecil dengan akurasi penuh.</p>
  <h4>Poin bahasan</h4><p>Penggunaan matriks/kisi perkalian (grid diagonal) di mana setiap diagonal memuat pangkat x yang sama; pengecekan cepat derajat hasil = deg(A) + deg(B) serta uji x = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika deg(A) = p dan deg(B) = q, maka deg(AB) = p + q dan (AB)(1) = A(1)·B(1) sebagai kontrol aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun koefisien A di baris atas dan B di kolom kiri; isi sel (i, j) dengan aᵢbⱼ; jumlahkan sel sepanjang diagonal i + j = n; validasi dengan mengalikan jumlah koefisien A dan B.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung (1 + x + x²)(2 + 3x + x²) = 2 + 5x + 6x² + 4x³ + x⁴. Uji x = 1: (3)(6) = 18 dan 2 + 5 + 6 + 4 + 1 = 18. Latihan: kalikan (1 + 2x + x³)(1 + x + x²) dan uji dengan x = 1.</p>
  <h4>Batas Cakupan</h4><p>Untuk polinom berhingga saja; uji substitusi x = 1 tidak boleh dipakai pada deret tak hingga divergen.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik verifikasi praktis untuk Bab 6 dan Bab 14. Rujukan: Brualdi (2010), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koefisien 0 pada pangkat yang hilang saat menyusun tabel diagonal.</p>
  </details>
  <details>
  <summary><h3>D. Syarat dan prosedur mencari invers perkalian deret</h3></summary>
  <p><strong>Catatan:</strong> Suatu deret formal memiliki invers perkalian tepat ketika suku konstannya a₀ tidak sama dengan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan beberapa suku awal kebalikan 1/A(x) secara rekursif koefisien demi koefisien.</p>
  <h4>Poin bahasan</h4><p>A(x)·B(x) = 1 menghasilkan a₀b₀ = 1 dan sistem rekursif untuk b₁, b₂, …; kaitan langsung ke pembagian panjang formal.</p>
  <h4>Definisi &amp; notasi</h4><p>A(x) = ∑ aₙxⁿ memiliki invers B(x) ∈ ℝ[[x]] jika dan hanya jika a₀ ≠ 0, dengan b₀ = 1/a₀ dan bₙ = −(1/a₀)∑ₖ₌₁ⁿ aₖb_{n−k} untuk n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek a₀ ≠ 0; hitung b₀ = 1/a₀; substitusi ke rumus rekursif berurutan b₁, b₂, b₃; uji ulang dengan mengalikan A(x)B(x) hingga pangkat n.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari invers A(x) = 1 − x − x² hingga x⁴: b₀ = 1, b₁ = 1, b₂ = 2, b₃ = 3, b₄ = 5 (barisan Fibonacci!). Latihan: hitung b₀ sampai b₄ untuk 1/(1 − 2x + x²).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi pecahan kontinu atau teori invers pada aljabar operator.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan asal-usul alami deret Fibonacci dalam fungsi pembangkit sebelum Bab 9. Rujukan: Brualdi (2010), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membagi langsung dengan 1/A(x) ketika a₀ = 0 (misal 1/x) lalu menganggap hasilnya masih deret pangkat formal.</p>
  </details>
  <details>
  <summary><h3>E. Pemotongan derajat (modulo xᴺ⁺¹) saat hanya butuh koefisien kecil</h3></summary>
  <p><strong>Catatan:</strong> Jika soal hanya meminta [xⁿ], setiap suku berpangkat lebih besar dari n boleh langsung dibuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat langkah hitung secara drastis dengan bekerja modulo xⁿ⁺¹ sepanjang proses perkalian.</p>
  <h4>Poin bahasan</h4><p>Konsep kongruensi formal A(x) ≡ B(x) (mod xⁿ⁺¹); sifat keamanan pembuangan suku tinggi karena pangkat non-negatif tidak pernah turun kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghitung [xⁿ](A(x)B(x)), cukup gunakan suku-suku pangkat 0 sampai n dari A dan B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan target n; pangkas seluruh suku berderajat di atas n sebelum maupun sesudah tiap tahap perkalian; kumpulkan hanya koefisien xⁿ di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencari [x³]((1 + 2x + 5x² + 9x⁴)(1 + x + x³ + 7x⁵)), pangkas menjadi (1 + 2x + 5x²)(1 + x + x³) lalu hitung [x³] = 1(1) + 2(0) + 5(1) = 6. Latihan: cari [x⁴]((1 + x²)³(1 + x + x⁵)).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila seluruh faktor berderajat non-negatif; tidak sah jika ada pembagi xᵏ di penyebut sebelum disederhanakan.</p>
  <h4>Keterkaitan</h4><p>Menjadi trik waktu terbaik saat menyelesaikan soal Bab 14 dan Bab 15. Rujukan: Brualdi (2010), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuang suku berpangkat di atas n pada bagian dalam sebelum membagi dengan xᵏ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perkalian sebagai pemilihan</h2></summary>
<p><strong>Catatan:</strong> Bab keenam adalah jantung intuisi kombinatorial: mengubah kata 'DAN' pada pemilihan objek menjadi perkalian faktor OGF.</p>
  <details>
  <summary><h3>A. Aturan perkalian diterjemahkan menjadi produk faktor OGF</h3></summary>
  <p><strong>Catatan:</strong> Eksponen merekam jumlah objek yang dipilih; perkalian basis yang sama otomatis menjumlahkan eksponennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan masalah pemilihan dari beberapa kelompok terpisah menjadi perkalian polinom atau deret.</p>
  <h4>Poin bahasan</h4><p>Hukum eksponen xᵃ · xᵇ = xᵃ⁺ᵇ sebagai mekanisme hitung total objek; hubungan satu-satu antara satu cara pemilihan dan satu suku hasil ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pilihan dari kelompok i sebanyak k objek dikodekan oleh faktor Fᵢ(x) = ∑ xᵏ (untuk k yang diizinkan), maka cacah cara memilih total n objek dari m kelompok adalah [xⁿ]∏ᵢ₌₁ᵐ Fᵢ(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah masalah ke kelompok independen; tulis daftar jumlah sah tiap kelompok sebagai polinom Fᵢ(x); kalikan semua Fᵢ(x); ekstrak [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih total 3 buah dari keranjang apel (0–2 buah: 1+x+x²) dan jeruk (0–2 buah: 1+x+x²) memberikan [x³](1+x+x²)² = [x³](1+2x+3x²+2x³+x⁴) = 2 cara. Latihan: hitung cara memilih 4 buah jika tersedia 0–3 apel dan 1–2 jeruk.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk objek yang dibedakan berdasarkan kelompok jenisnya, bukan susunan permutasi berurutan (yang memakai EGF).</p>
  <h4>Keterkaitan</h4><p>Menyatukan operasi perkalian Bab 5 dengan pemodelan kombinatorial menuju Bab 7 dan Bab 8. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan suku 1 (= x⁰) pada kelompok yang memperbolehkan tidak dipilih sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Faktor (1 + x) untuk objek unik yang diambil atau tidak</h3></summary>
  <p><strong>Catatan:</strong> Satu objek berbeda memiliki dua pilihan: tidak ikut (x⁰ = 1) atau ikut satu kali (x¹ = x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan pemilihan himpunan bagian (subset) berukuran n dari k objek berbeda lewat (1 + x)ᵏ.</p>
  <h4>Poin bahasan</h4><p>Ekspansi binomial (1 + x)ᵏ = ∑ C(k, n)xⁿ; pembuktian kombinatorial identitas binomial dari produk k buah faktor (1 + x).</p>
  <h4>Definisi &amp; notasi</h4><p>Cacah subset berukuran n dari k objek berbeda adalah [xⁿ](1 + x)ᵏ = C(k, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap objek tunggal yang hanya boleh dipilih paling banyak 1 kali, tulis faktor (1 + x). Untuk k objek serupa tanpa ikatan urutan, kalikan faktor sebanyak k kali menjadi (1 + x)ᵏ.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacah cara memilih 3 soal dari 5 soal berbeda adalah [x³](1 + x)⁵ = C(5, 3) = 10. Latihan: gunakan [xⁿ]((1+x)ᵃ(1+x)ᵇ) = [xⁿ](1+x)ᵃ⁺ᵇ untuk menjelaskan identitas Vandermonde.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan permutasi yang membedakan urutan pengambilan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap pemilihan berulang tak terbatas 1/(1 − x)ᵏ di Bab 7. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 1/(1 − x)ᵏ pada soal pemilihan anggota komite di mana setiap orang hanya boleh dipilih sekali.</p>
  </details>
  <details>
  <summary><h3>C. Faktor berbobot untuk objek dengan ukuran atau nilai berbeda</h3></summary>
  <p><strong>Catatan:</strong> Eksponen x tidak harus menghitung 'banyak barang'; eksponen boleh mewakili berat, harga, atau nilai poin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun faktor OGF dengan pangkat loncat (seperti 1 + x³ atau 1 + x⁵) sesuai nilai tiap objek.</p>
  <h4>Poin bahasan</h4><p>Prinsip eksponen sebagai kuantitas aditif (total harga, total massa, total angka dadu); fleksibilitas memakai xʷ untuk objek bernilai w.</p>
  <h4>Definisi &amp; notasi</h4><p>Objek tunggal bernilai w yang boleh dipilih 0 atau 1 kali menghasilkan faktor (1 + xʷ); bila boleh dipilih berulang tanpa batas menghasilkan 1/(1 − xʷ) = 1 + xʷ + x²ʷ + ….</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kuantitas yang dijumlahkan sebagai target n; tuliskan faktor pangkat sesuai nilai w setiap jenis barang; kalikan dan cari [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kupon bernilai 2, 3, dan 5 (masing-masing 1 lembar), total nilai yang mungkin adalah (1 + x²)(1 + x³)(1 + x⁵) = 1 + x² + x³ + 2x⁵ + x⁷ + x⁸ + x¹⁰; tepat 2 cara mencapai nilai 5. Latihan: susun OGF dua dadu bernomor {1, 2, 2, 3, 3, 4} dan {1, 3, 4, 5, 6, 8}.</p>
  <h4>Batas Cakupan</h4><p>Nilai w dibatasi pada bilangan bulat non-negatif agar tetap berbentuk deret pangkat formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi Bab 18 (kajian kasus penukaran uang). Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis faktor (1 + wx) alih-alih (1 + xʷ) sehingga mengalikan koefisien bukannya menjumlahkan nilai.</p>
  </details>
  <details>
  <summary><h3>D. Membaca arti setiap koefisien dari hasil ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Satu polinom hasil perkalian menjawab sekaligus pertanyaan untuk seluruh target n dari 0 hingga derajat maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan secara utuh makna koefisien [xⁿ] sekaligus memeriksa jumlah seluruh koefisien sebagai cek kewajaran.</p>
  <h4>Poin bahasan</h4><p>Distribusi frekuensi total cacah; uji integritas jumlah koefisien F(1) = total semua konfigurasi yang mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada polinom pemilihan F(x) = ∑ cₙxⁿ, nilai F(1) harus sama dengan hasil kali banyak opsi tiap kelompok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi penuh produk faktor; baca koefisien n tertentu sesuai soal; jumlahkan semua koefisien dan bandingkan dengan ∏ Fᵢ(1).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari (1 + x + x²)(1 + x³), diperoleh 1 + x + x² + x³ + x⁴ + x⁵; tampak setiap total dari 0 hingga 5 tepat 1 cara, dan F(1) = 3 · 2 = 6 cocok dengan 1+1+1+1+1+1. Latihan: interpretasikan setiap koefisien dari (1 + x)(1 + x²)(1 + x⁴).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas visualisasi histogram statistik distribusi probabilitas kontinu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 1C dan memperkuat kontrol mutu hitungan di Bab 13–15. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa satu angka akhir tanpa mengecek apakah total F(1) masuk akal.</p>
  </details>
  <details>
  <summary><h3>E. Menerjemahkan kata 'ATAU' dibandingkan 'DAN' ke aljabar</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pemodelan tersering berakar dari tertukarnya operasi penjumlahan dan perkalian pada struktur kalimat soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan penerjemahan kata hubung bahasa alami menjadi struktur faktor penjumlahan atau perkalian OGF.</p>
  <h4>Poin bahasan</h4><p>ATAU (saling lepas) → tanda tambah (+); DAN (dua tahap independen) → tanda kali (·); kombinasi campuran memakai tanda kurung eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam satu kelompok pilihan saling lepas: F = ∑ xʷᵢ; antar kelompok pilihan independen: F_total = ∏ F_kelompok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kata 'atau' di dalam satu jenis pilihan lalu ubah ke (+); tandai kata 'dan'/'bersamaan' antar jenis berbeda lalu ubah ke (·); uji nilai untuk kasus kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kantin menyediakan '1 roti (harga 2) atau 1 kue (harga 3)' DAN '1 teh (harga 1) atau 1 susu (harga 2)': F(x) = (x² + x³)(x + x²) = x³ + 2x⁴ + x⁵. Latihan: terjemahkan aturan 'ambil 0 atau 2 barang A, dan 1 atau 3 barang B'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup logika proposisional formal (Buku 01–06) selain sebagai intuisi penerjemahan kalimat soal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi kombinatorial Bab 6 menuju kendala kompleks Bab 8 dan soal cerita Bab 15. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis (x² · x³) untuk pilihan 'ambil A bernilai 2 atau B bernilai 3', padahal seharusnya (x² + x³).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi pembangkit pemilihan berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh menghubungkan teorema binomial yang diperluas untuk pangkat negatif dengan penghitungan kombinasi berulang (multiset).</p>
  <details>
  <summary><h3>A. Pemilihan berulang tanpa batas untuk k jenis objek</h3></summary>
  <p><strong>Catatan:</strong> Ketika k jenis barang masing-masing tersedia tanpa batas, OGF totalnya menjadi 1/(1 − x)ᵏ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi pembangkit bagi solusi bilangan cacah dari persamaan e₁ + e₂ + … + eₖ = n.</p>
  <h4>Poin bahasan</h4><p>Tiap jenis objek diwakili faktor 1/(1 − x); independensi antarkelompok mengalikan k faktor serupa; kesetaraan dengan metode bintang-dan-sekat (stars and bars).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ≥ 1 jenis objek yang boleh dipilih berulang tanpa batas, G(x) = (1 + x + x² + …)ᵏ = 1/(1 − x)ᵏ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan banyak jenis objek berbeda k; pasangkan faktor 1/(1 − x) untuk tiap jenis; pangkatkan menjadi 1/(1 − x)ᵏ; arahkan pencarian ke [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak cara membeli 6 donat dari 3 varian rasa tanpa batas adalah [x⁶](1/(1 − x)³). Latihan: tuliskan bentuk tertutup OGF untuk solusi e₁ + e₂ + e₃ + e₄ = n dengan eᵢ ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kombinasi tanpa urutan (multiset); permutasi berulang memakai fungsi pembangkit eksponensial yang berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6A (perkalian sebagai pemilihan) dan menggeneralisasi Bab 3C (kasus k = 2). Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara k (banyak jenis/kotak) dengan n (total objek yang dipilih) saat menentukan eksponen penyebut.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien binomial yang diperluas C(−k, n)</h3></summary>
  <p><strong>Catatan:</strong> Perluasan definisi C(α, n) untuk α negatif membuka jalan bagi ekspansi resmi 1/(1 − x)ᵏ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai koefisien binomial umum C(α, n) dan mengubah tanda negatif menjadi bentuk C(n + k − 1, n).</p>
  <h4>Poin bahasan</h4><p>Definisi C(α, n) = α(α−1)…(α−n+1)/n!; penarikan faktor (−1)ⁿ; kesetaraan C(−k, n)·(−1)ⁿ = C(n + k − 1, n).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan real α dan bulat n ≥ 0: C(α, n) = α(α−1)…(α−n+1)/n!; khususnya C(−k, n) = (−1)ⁿ C(n + k − 1, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n faktor menurun dimulai dari α; bagi dengan n!; jika α = −k, tarik tanda negatif dari tiap faktor sehingga menghasilkan (−1)ⁿ dan balikkan urutan menjadi k(k+1)…(k+n−1)/n!.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung C(−3, 4) = (−3)(−4)(−5)(−6)/24 = 360/24 = 15, cocok dengan (−1)⁴ C(4+3−1, 4) = C(6, 4) = 15. Latihan: evaluasi C(−4, 3) dan C(−2, 5) langsung dan lewat rumus konversi.</p>
  <h4>Batas Cakupan</h4><p>Pangkat pecahan α seperti 1/2 (deret bilangan Catalan) hanya disentuh sekilas di Bab 11 tanpa pembuktian analisis kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung aljabar wajib untuk Bab 7C, Bab 8, dan Bab 10. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap C(−k, n) = 0 sebagaimana C(k, n) saat n melebihi k pada pangkat positif.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi 1/(1 − x)ᵏ = ∑ C(n + k − 1, n)xⁿ</h3></summary>
  <p><strong>Catatan:</strong> Rumus binomial negatif memberi jalan pintas langsung menuju koefisien tanpa ekspansi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus tertutup [xⁿ](1/(1 − x)ᵏ) = C(n + k − 1, n) = C(n + k − 1, k − 1).</p>
  <h4>Poin bahasan</h4><p>Substitusi (−x) pada teorema binomial yang diperluas; saling meniadakannya (−1)ⁿ dengan (−1)ⁿ; simetri C(n + k − 1, n) = C(n + k − 1, k − 1).</p>
  <h4>Definisi &amp; notasi</h4><p>1/(1 − x)ᵏ = ∑ₙ₌₀^∞ C(n + k − 1, n)xⁿ = ∑ₙ₌₀^∞ C(n + k − 1, k − 1)xⁿ untuk bulat k ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan bentuk penyebut dengan (1 − x)ᵏ; catat nilai k dan pangkat target n; hitung C(n + k − 1, k − 1) karena biasanya k − 1 lebih kecil dan cepat dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 6 donat dari 3 rasa (k = 3, n = 6): [x⁶](1/(1 − x)³) = C(6 + 3 − 1, 3 − 1) = C(8, 2) = 28 cara. Latihan: hitung [x⁵](1/(1 − x)⁴) dan uji dengan menghitung jumlah pasangan suku dari 1/(1−x)²·1/(1−x)².</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk k bilangan bulat positif; kasus akar pangkat pecahan memerlukan penanganan terpisah.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kembali rumus bintang-dan-sekat lewat kerangka aljabar OGF. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis C(n + k − 1, k) alih-alih C(n + k − 1, k − 1) sehingga kelebihan satu faktor.</p>
  </details>
  <details>
  <summary><h3>D. Skala rasio 1/(1 − rx)ᵏ untuk bobot geometri ganda</h3></summary>
  <p><strong>Catatan:</strong> Jika setiap jenis objek memiliki bobot geometri r, koefisien tinggal dikalikan rⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak koefisien [xⁿ] dari pecahan berbentuk c/(1 − rx)ᵏ yang sering muncul di pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Substitusi x → rx pada ekspansi 1/(1 − x)ᵏ; pemisahan konstanta pengali c dan pangkat rⁿ; penormalan bentuk 1/(a − bx)ᵏ.</p>
  <h4>Definisi &amp; notasi</h4><p>c/(1 − rx)ᵏ = ∑ₙ₌₀^∞ c · C(n + k − 1, k − 1) rⁿ xⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalkan suku konstan penyebut menjadi 1 dengan memfaktorkan aᵏ keluar; identifikasi rasio r = b/a; kalikan koefisien binomial dengan rⁿ dan konstanta di luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [x³](2/(1 − 3x)²) = 2 · C(3 + 2 − 1, 1) · 3³ = 2 · 4 · 27 = 216. Latihan: temukan rumus umum [xⁿ] dari 5/(2 − 4x)³.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rasio bilangan kompleks konjugat untuk rekursi berakar imajiner.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan wajib dekomposisi akar rangkap pada Bab 9 dan Bab 10. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan konstanta penyebut a dengan k saat menarik a keluar dari (a − bx)ᵏ.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh substitusi xᵈ pada pemilihan berkelompok</h3></summary>
  <p><strong>Catatan:</strong> Ketika barang hanya boleh dibeli dalam paket isi d, penyebut berubah menjadi (1 − xᵈ)ᵏ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien [xⁿ] dari ekspansi 1/(1 − xᵈ)ᵏ dengan memeriksa syarat keterbagian.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pangkat kelipatan d; aturan koefisien nol bila d tidak membagi habis n; konversi indeks m = n/d saat n habis dibagi d.</p>
  <h4>Definisi &amp; notasi</h4><p>[xⁿ](1/(1 − xᵈ)ᵏ) = C(n/d + k − 1, k − 1) jika d membagi habis n, dan 0 jika sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sisa pembagian n oleh d; bila sisa ≠ 0, hasil langsung 0; bila sisa = 0, tetapkan m = n/d lalu evaluasi C(m + k − 1, k − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [x⁸](1/(1 − x²)³): karena 8 habis dibagi 2 dengan m = 4, diperoleh C(4 + 3 − 1, 2) = C(6, 2) = 15. Sedangkan [x⁷](1/(1 − x²)³) = 0. Latihan: cari [x⁹](1/(1 − x³)⁴) dan [x¹⁰](1/(1 − x³)⁴).</p>
  <h4>Batas Cakupan</h4><p>Untuk kombinasi campuran penyebut berbeda seperti 1/((1−x)(1−x²)), diperlukan teknik penjumlahan/pecahan parsial di Bab 10 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemodelan paket koin di Bab 18. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan n langsung ke dalam rumus C(n + k − 1, k − 1) tanpa membagi n dengan d terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi rumus binomial negatif terhadap hitung manual kecil</h3></summary>
  <p><strong>Catatan:</strong> Nilai n kecil selalu menjadi jangkar keamanan terbaik sebelum mempercayai jawaban n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kebiasaan memeriksa rumus tertutup 1/(1 − x)ᵏ lewat tabel Pascal miring atau enumerasi eksplisit.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian baris diagonal segitiga Pascal dengan koefisien 1/(1 − x)ᵏ; uji silang k = 1, 2, 3, 4 untuk n = 0, 1, 2, 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom k = 1 memberi (1,1,1,1,…); k = 2 memberi (1,2,3,4,…); k = 3 memberi (1,3,6,10,…); k = 4 memberi (1,4,10,20,…).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung satu nilai kecil n = 2 atau n = 3 dengan mendaftar semua tupel (e₁, …, eₖ) secara manual; bandingkan dengan keluaran rumus C(n + k − 1, k − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 3 dan n = 2, tupel sah adalah (2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1) = 6 cara, cocok dengan C(4, 2) = 6. Latihan: daftarkan semua tupel untuk k = 3, n = 3 lalu cocokkan dengan rumus.</p>
  <h4>Batas Cakupan</h4><p>Enumerasi manual hanya dipakai sebagai cek kewajaran ukuran kecil, bukan metode utama untuk n besar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum menerapkan batas bawah dan batas atas di Bab 8. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan rumus akhir untuk n = 50 tanpa menguji kasus uji n = 0, 1, 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fungsi pembangkit dengan pembatasan</h2></summary>
<p><strong>Catatan:</strong> Bab kedelapan menunjukkan kekuatan sejati OGF: menangani batas bawah, batas atas, paritas, dan kelipatan sekaligus dalam satu perkalian aljabar.</p>
  <details>
  <summary><h3>A. Kendala batas bawah (minimal mᵢ objek tiap jenis)</h3></summary>
  <p><strong>Catatan:</strong> Syarat minimal mᵢ cukup ditangani dengan mengeluarkan faktor xᵐⁱ sebelum menggabungkan semua penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah solusi bilangan bulat e₁ + … + eₖ = n dengan syarat eᵢ ≥ mᵢ.</p>
  <h4>Poin bahasan</h4><p>Faktor xᵐⁱ/(1 − x) untuk tiap variabel; pengumpulan semua faktor x menjadi x^(∑ mᵢ); reduksi ke [x^(n − M)](1/(1 − x)ᵏ) dengan M = ∑ mᵢ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika eᵢ ≥ mᵢ untuk tiap i = 1, …, k dan M = ∑ mᵢ, maka banyak solusi adalah [xⁿ](xᴹ/(1 − x)ᵏ) = C(n − M + k − 1, k − 1) untuk n ≥ M (dan 0 jika n kurang dari M).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh batas bawah M = ∑ mᵢ; periksa n ≥ M; kurangi n dengan M; terapkan rumus binomial negatif biasa pada n − M.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari solusi e₁ + e₂ + e₃ = 12 dengan e₁ ≥ 2, e₂ ≥ 1, e₃ ≥ 3. Karena M = 6, tersisa [x⁶](1/(1 − x)³) = C(8, 2) = 28 cara. Latihan: ubah syarat menjadi e₁ ≥ 4, e₂ ≥ 2, e₃ ≥ 0 untuk total 10.</p>
  <h4>Batas Cakupan</h4><p>Untuk batas bawah seragam mᵢ = 1, ini identik dengan komposisi bilangan bulat; tidak membahas partisi bilangan bulat tak berurut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2E (pergeseran awal) bersama Bab 7C (binomial negatif). Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan M hanya satu kali pada k bukannya pada n, atau lupa mengembalikan hasil 0 saat n kurang dari M.</p>
  </details>
  <details>
  <summary><h3>B. Kendala batas atas (maksimal uᵢ objek tiap jenis)</h3></summary>
  <p><strong>Catatan:</strong> Batas atas uᵢ mengubah faktor tak terbatas menjadi polinom hingga (1 − x^(uᵢ+1))/(1 − x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung solusi persamaan e₁ + … + eₖ = n dengan batas atas 0 ≤ eᵢ ≤ uᵢ melalui prinsip inklusi-eksklusi tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pembilang produk (1 − x^(uᵢ+1)) dari penyebut (1 − x)ᵏ; ekspansi pembilang lalu pembacaan beberapa suku [x^(n−s)] dari 1/(1 − x)ᵏ.</p>
  <h4>Definisi &amp; notasi</h4><p>G(x) = ∏ᵢ₌₁ᵏ (1 − x^(uᵢ+1)) / (1 − x)ᵏ; tiap suku −xᵃ pada pembilang otomatis membuang kasus yang melampaui batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis faktor (1 − x^(uᵢ+1)) untuk tiap variabel; ekspansi pembilang sambil membuang pangkat di atas n; kalikan setiap suku pembilang dengan rumus [x^(n−pangkat)](1/(1 − x)ᵏ).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung solusi e₁ + e₂ + e₃ = 7 dengan 0 ≤ eᵢ ≤ 3. G(x) = (1 − x⁴)³/(1 − x)³. Pembilang mod x⁸ adalah 1 − 3x⁴. Maka [x⁷] = C(9, 2) − 3·C(5, 2) = 36 − 30 = 6. Latihan: hitung solusi untuk total 6 dengan batas 0 ≤ e₁ ≤ 2, 0 ≤ e₂ ≤ 3, 0 ≤ e₃ ≤ 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan hafalan rumus inklusi-eksklusi terpisah karena ekspansi pembilang sudah mengerjakannya secara otomatis.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa OGF jauh lebih ringkas daripada metode bintang-dan-sekat bercabang ketika batas atas berbeda-beda. Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis (1 − x^(uᵢ)) pada pembilang alih-alih (1 − x^(uᵢ+1)) sehingga nilai tepat eᵢ = uᵢ terbuang.</p>
  </details>
  <details>
  <summary><h3>C. Gabungan batas bawah dan batas atas sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi lᵢ ≤ eᵢ ≤ uᵢ tetap menghasilkan satu faktor pecahan bersih dengan panjang rentang uᵢ − lᵢ + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan sistem penjumlahan dengan interval berbeda pada setiap variabel.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi xˡⁱ(1 − x^(uᵢ−lᵢ+1))/(1 − x); penyederhanaan awal dengan membagi seluruh target n dengan jumlah batas bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel dengan syarat lᵢ ≤ eᵢ ≤ uᵢ memiliki OGF xˡⁱ(1 − x^(uᵢ−lᵢ+1))/(1 − x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik xˡⁱ keluar dari semua faktor untuk digeser ke target n' = n − ∑ lᵢ; sisa variabel berubah menjadi 0 ≤ e'ᵢ ≤ uᵢ − lᵢ; jalankan metode batas atas Bab 8B.</p>
  <h4>Contoh &amp; latihan</h4><p>Syarat 1 ≤ e₁ ≤ 4, 2 ≤ e₂ ≤ 4, 0 ≤ e₃ ≤ 3 dengan jumlah 8 digeser menjadi e'₁ + e'₂ + e'₃ = 5 dengan 0 ≤ e'₁ ≤ 3, 0 ≤ e'₂ ≤ 2, 0 ≤ e'₃ ≤ 3. Pembilang mod x⁶: 1 − x³ − 2x⁴. Jadi [x⁵] = C(7, 2) − C(4, 2) − 2·C(3, 2) = 21 − 6 − 6 = 9. Latihan: verifikasi hasil 9 dengan mendaftar semua tupel.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk batas berupa bilangan bulat; pertidaksamaan linear tak-terpisah antar variabel berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju soal cerita pembagian objek di Bab 15. Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi uᵢ dengan lᵢ saat membentuk panjang rentang uᵢ − lᵢ + 1.</p>
  </details>
  <details>
  <summary><h3>D. Kendala paritas (genap saja atau ganjil saja)</h3></summary>
  <p><strong>Catatan:</strong> Variabel yang hanya boleh bernilai genap atau ganjil dengan mudah diganti memakai faktor 1/(1 − x²) atau x/(1 − x²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah komposisi dengan sebagian variabel dibatasi genap, sebagian ganjil, dan sebagian bebas.</p>
  <h4>Poin bahasan</h4><p>Penyatuan faktor 1/(1 − x) dan 1/(1 − x²) dengan mengalikan (1 + x)/(1 + x); penyederhanaan ke penyebut (1 − x²)ᵏ.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan 1/(1 − x²) untuk e genap (0,2,4,…) dan x/(1 − x²) untuk e ganjil (1,3,5,…); jika ada batas atas ganjil/genap, gunakan polinom eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis faktor sesuai paritas tiap variabel; jika penyebut campuran antara (1 − x) dan (1 − x²), ubah 1/(1 − x) menjadi (1 + x)/(1 − x²) agar semua penyebut seragam (1 − x²).</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi e₁ + e₂ + e₃ = 6 dengan e₁ genap, e₂ ganjil, e₃ bebas: G(x) = [1/(1−x²)]·[x/(1−x²)]·[1/(1−x)] = x(1+x)/(1−x²)³. Suku yang menghasilkan x⁶ hanya dari x·(1/(1−x²)³) pangkat x⁵ (mustahil) dan x²·(1/(1−x²)³) pangkat x⁴ → C(4/2 + 2, 2) = C(4, 2) = 6 cara. Latihan: cari untuk total 7 dengan syarat identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kendala hubungan paritas silang seperti 'e₁ dan e₂ harus berparitas sama' selain memecahnya jadi dua kasus saling lepas.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2D (indikator genap-ganjil) dan Bab 7E (substitusi xᵈ). Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai rumus C(n+k−1, k−1) langsung pada penyebut campuran (1−x)(1−x²) tanpa menyeragamkan pangkat.</p>
  </details>
  <details>
  <summary><h3>E. Kendala kelipatan dan sisa pembagian</h3></summary>
  <p><strong>Catatan:</strong> Memilih barang hanya dalam kelipatan d (seperti pak isi 3 atau pak isi 5) sangat alami dimodelkan oleh xʳ/(1 − xᵈ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dan mengekstrak koefisien dari model yang memuat kendala kongruensi modular.</p>
  <h4>Poin bahasan</h4><p>Faktor kelipatan 1/(1 − xᵈ); faktor sisa r yaitu xʳ/(1 − xᵈ); penyamaan penyebut ke KPK bila beberapa kelipatan berbeda muncul bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel e ≡ r (mod d) dengan e ≥ 0 dan 0 ≤ r kurang dari d diwakili oleh OGF xʳ/(1 − xᵈ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sisa terkecil r ≥ 0 dan langkah d untuk tiap variabel; tulis xʳ/(1 − xᵈ); tarik semua faktor xʳ keluar untuk mengurangi n; seragamkan penyebut bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kotak A (kelipatan 2), B (kelipatan 2), dan C (kelipatan 3) berisi total 8 bola: G(x) = 1/((1−x²)²(1−x³)). Koefisien x⁸ diperoleh dari koefisien (1+x³+x⁶) dikali 1/(1−x²)²: untuk x³ sisa x⁵ (0), untuk x⁰ sisa x⁸ (C(5,1)=5), untuk x⁶ sisa x² (C(2,1)=2). Total = 5 + 2 = 7 cara. Latihan: hitung untuk total 10 bola.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan aljabar polinom dan pengelompokan pangkat; bukan algoritma program dinamis atau teori bilangan analitik.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca menghadapi koin bernilai 1, 2, 5, 10, dst. pada Bab 18. Rujukan: Rosen (2019), Seksi 8.4; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku kelipatan 3 yang lebih tinggi (seperti x⁶) saat menjumlahkan kontribusi terhadap target n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Fungsi pembangkit untuk rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab kesembilan memperlihatkan cara OGF menyelesaikan relasi rekursi linear homogen maupun non-homogen dalam satu alur mekanis terpadu.</p>
  <details>
  <summary><h3>A. Resep empat langkah mengubah rekursi menjadi bentuk tertutup</h3></summary>
  <p><strong>Catatan:</strong> Semua relasi rekursi linear berkoefisien tetap dapat diselesaikan melalui urutan kerja standar tanpa menebak solusi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi persamaan rekursi lengkap dengan kondisi awalnya menjadi bentuk rasional G(x) = P(x)/Q(x).</p>
  <h4>Poin bahasan</h4><p>Langkah 1: kalikan rekursi dengan xⁿ dan jumlahkan atas seluruh n yang valid. Langkah 2: ganti tiap sigma dengan G(x) dikurangi suku awal. Langkah 3: selesaikan persamaan aljabar untuk G(x). Langkah 4: ekstrak [xⁿ]G(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rekursi orde d: aₙ + c₁aₙ₋₁ + … + c_daₙ₋_d = f(n) untuk n ≥ d, penyebut Q(x) selalu berbentuk 1 + c₁x + … + c_dxᵈ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis batas sigma n ≥ d; ubah ∑ₙ₌_d^∞ aₙ₋ᵢxⁿ = xⁱ(G(x) − ∑ⱼ₌₀^{d−i−1} aⱼxʲ); kumpulkan faktor G(x) di ruas kiri; pindahkan semua konstanta awal dan OGF f(n) ke ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aₙ = 3aₙ₋₁ + 2 (n ≥ 1) dengan a₀ = 1: G(x) − 1 = 3xG(x) + 2x/(1 − x), sehingga (1 − 3x)G(x) = (1 + x)/(1 − x) dan G(x) = (1 + x)/((1 − x)(1 − 3x)). Latihan: cari bentuk tertutup G(x) untuk aₙ = 2aₙ₋₁ − aₙ₋₂ dengan a₀ = 0, a₁ = 3.</p>
  <h4>Batas Cakupan</h4><p>Metode akar karakteristik murni telah dibahas di Buku 14 dan solusi khusus rekursi non-homogen di Buku 15; bab ini berfokus pada jalur OGF sebagai alternatif seragam.</p>
  <h4>Keterkaitan</h4><p>Memakai operasi pergeseran indeks Bab 4F dan menjadi masukan utama bagi ekstraksi koefisien di Bab 10. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memulai penjumlahan sigma dari n = 0 pada rekursi yang baru berlaku mulai n = 1 atau n = 2.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian rekursi homogen orde satu dan dua</h3></summary>
  <p><strong>Catatan:</strong> Dari bentuk tertutup G(x), kita langsung membaca hubungan antara faktor penyebut dan akar karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rekursi homogen linear orde 1 dan orde 2 menggunakan OGF dan pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Contoh pertumbuhan eksponensial orde satu; contoh orde dua dengan dua akar berbeda; pengecekan kembali terhadap a₀, a₁, a₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika aₙ = paₙ₋₁ + qaₙ₋₂ (n ≥ 2), maka G(x) = (a₀ + (a₁ − pa₀)x)/(1 − px − qx²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi p, q, a₀, a₁; faktorkan penyebut 1 − px − qx² = (1 − r₁x)(1 − r₂x); urai ke A/(1 − r₁x) + B/(1 − r₂x); baca aₙ = Ar₁ⁿ + Br₂ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekursi aₙ = 5aₙ₋₁ − 6aₙ₋₂ dengan a₀ = 1, a₁ = 4 menghasilkan G(x) = (1 − x)/((1 − 2x)(1 − 3x)) = 2/(1 − 3x) − 1/(1 − 2x), sehingga aₙ = 2·3ⁿ − 2ⁿ. Cek: a₀ = 1, a₁ = 4, a₂ = 14. Latihan: selesaikan aₙ = aₙ₋₁ + 6aₙ₋₂ dengan a₀ = 2, a₁ = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian teori ruang solusi homogen yang telah dibahas lengkap di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara visual polinomial karakteristik r² − pr − q (Buku 14) dengan penyebut 1 − px − qx². Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda minus pada pembilang (a₁ − pa₀)x sehingga konstanta A dan B meleset.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan rumus tertutup barisan Fibonacci (rumus Binet)</h3></summary>
  <p><strong>Catatan:</strong> Barisan Fibonacci Fₙ = Fₙ₋₁ + Fₙ₋₂ menjadi contoh klasik keanggunan fungsi pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk OGF barisan Fibonacci F(x) = x/(1 − x − x²) dan mengekstrak rumus eksplisit Binet.</p>
  <h4>Poin bahasan</h4><p>Kondisi awal F₀ = 0, F₁ = 1; faktorisasi 1 − x − x² = (1 − φx)(1 − ψx) dengan φ = (1+√5)/2 dan ψ = (1−√5)/2; pecahan parsial menuju rumus Binet.</p>
  <h4>Definisi &amp; notasi</h4><p>F(x) = x/(1 − x − x²) dan Fₙ = (φⁿ − ψⁿ)/√5 dengan φ = (1 + √5)/2 dan ψ = (1 − √5)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan F(x) dari F₀ = 0, F₁ = 1; faktorkan penyebut memakai rumus kuadrat pada 1/x; hitung konstanta A = 1/√5 dan B = −1/√5; uji untuk n = 0, 1, 2, 3, 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 2: (φ² − ψ²)/√5 = (φ − ψ)(φ + ψ)/√5 = (√5)(1)/√5 = 1 = F₂. Latihan: cari OGF barisan Lucas (L₀ = 2, L₁ = 1, Lₙ = Lₙ₋₁ + Lₙ₋₂) dan buktikan Lₙ = φⁿ + ψⁿ.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan asimtotik φⁿ/√5 untuk n besar akan diringkas tersendiri pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan invers formal 1/(1 − x − x²) yang sempat muncul di Bab 5D. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan rumus yang tergeser satu indeks karena menggunakan F₀ = 1 alih-alih F₀ = 0.</p>
  </details>
  <details>
  <summary><h3>D. Rekursi non-homogen tanpa perlu menebak solusi partikular</h3></summary>
  <p><strong>Catatan:</strong> Pada metode OGF, suku paksa non-homogen seperti 2ⁿ atau n otomatis ikut berubah menjadi pecahan rasional di ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rekursi non-homogen secara langsung termasuk kasus resonansi ketika suku paksa sama dengan akar homogen.</p>
  <h4>Poin bahasan</h4><p>Transformasi suku paksa ∑ f(n)xⁿ; munculnya faktor rangkap (1 − rx)² secara otomatis saat terjadi resonansi; ekstraksi melalui Bab 7D.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh resonansi: aₙ − 2aₙ₋₁ = 2ⁿ menghasilkan (1 − 2x)G(x) = a₀ + 2x/(1 − 2x), sehingga G(x) memuat penyebut (1 − 2x)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah suku paksa f(n) untuk n ≥ d ke bentuk tertutup OGF-nya; bagi dengan Q(x); dekomposisi pecahan parsial seluruh penyebut gabungan; terapkan rumus eksponen dan binomial negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aₙ = 2aₙ₋₁ + 2ⁿ (n ≥ 1) dengan a₀ = 1: (1 − 2x)G(x) − 1 = 2x/(1 − 2x), jadi G(x) = 1/(1 − 2x) + 2x/(1 − 2x)². Koefisiennya aₙ = 2ⁿ + n·2ⁿ = (n + 1)2ⁿ. Cek: a₀ = 1, a₁ = 4, a₂ = 12. Latihan: selesaikan aₙ = 3aₙ₋₁ + 1 dengan a₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Kasus suku paksa non-polinomial/non-eksponensial seperti n! atau ln(n) tidak memiliki OGF rasional sederhana.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan praktis OGF dibandingkan tebakan solusi partikular pada Buku 15. Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan nilai f(0) ke dalam penjumlahan suku paksa padahal relasi rekursi baru dimulai dari n = 1.</p>
  </details>
  <details>
  <summary><h3>E. Rekursi dengan akar karakteristik kembar</h3></summary>
  <p><strong>Catatan:</strong> Faktor kuadrat (1 − rx)² di penyebut secara alami melahirkan suku n·rⁿ pada solusi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak solusi rekursi linear yang memiliki akar rangkap menggunakan kombinasi 1/(1 − rx) dan 1/(1 − rx)².</p>
  <h4>Poin bahasan</h4><p>Bentuk dekomposisi A/(1 − rx) + B/(1 − rx)²; pembacaan aₙ = (A + B(n + 1))rⁿ; verifikasi tiga suku pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G(x) = P(x)/(1 − rx)² dengan deg(P) kurang dari 2, maka P(x)/(1 − rx)² = A/(1 − rx) + B/(1 − rx)² menghasilkan aₙ = (A + B + Bn)rⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan pembilang P(x) = A(1 − rx) + B; cari B dengan substitusi x = 1/r dan A dari koefisien x; terapkan [xⁿ](1/(1 − rx)²) = (n + 1)rⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aₙ = 4aₙ₋₁ − 4aₙ₋₂ (a₀ = 1, a₁ = 5), G(x) = (1 + x)/(1 − 2x)². Dengan A = −1/2 dan B = 3/2, diperoleh aₙ = (−1/2 + (3/2)(n+1))2ⁿ = (3n + 2)·2ⁿ⁻¹. Cek: a₀ = 1, a₁ = 5, a₂ = 16. Latihan: selesaikan aₙ = 6aₙ₋₁ − 9aₙ₋₂ dengan a₀ = 2, a₁ = 3.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum multiplicity m untuk akar orde tinggi disajikan ringkas lewat aturan pecahan parsial Bab 10.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 7D dan persiapan Bab 17 (gabungan rekursi dan fungsi pembangkit). Rujukan: Rosen (2019), Seksi 8.4; Wilf (2006), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis bentuk pecahan parsial sebagai A/(1 − rx) + Bx/(1 − rx)² tapi kemudian mencampurkan rumus koefisien (n+1) dengan n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mengekstrak koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab kesepuluh merangkum kotak peralatan lengkap untuk menarik nilai [xⁿ] dari berbagai bentuk tertutup rasional maupun produk.</p>
  <details>
  <summary><h3>A. Dekomposisi pecahan parsial untuk faktor linear berbeda</h3></summary>
  <p><strong>Catatan:</strong> Pecahan rasional dengan akar berbeda dipecah menjadi jumlah pecahan geometri sederhana yang koefisiennya langsung terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan P(x)/∏(1 − rᵢx) menjadi ∑ Aᵢ/(1 − rᵢx) menggunakan metode penutupan (cover-up).</p>
  <h4>Poin bahasan</h4><p>Syarat derajat deg(P) kurang dari deg(Q); metode substitusi titik x = 1/rᵢ untuk menemukan Aᵢ secara cepat; pembacaan akhir aₙ = ∑ Aᵢrᵢⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Q(x) = ∏ᵢ₌₁ᵐ (1 − rᵢx) dengan rᵢ saling berbeda dan deg(P) kurang dari m, maka P(x)/Q(x) = ∑ᵢ₌₁ᵐ Aᵢ/(1 − rᵢx) dan aₙ = ∑ Aᵢrᵢⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan deg(P) kurang dari deg(Q) (lakukan pembagian polinom jika perlu); untuk tiap i, tutup faktor (1 − rᵢx) dan substitusi x = 1/rᵢ untuk memperoleh Aᵢ; konversi tiap pecahan ke Aᵢrᵢⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Urai (5 − 7x)/((1 − x)(1 − 2x)): tutup (1 − x) dan pasang x = 1 → A₁ = (5−7)/(1−2) = 2; tutup (1 − 2x) dan pasang x = 1/2 → A₂ = (5−3,5)/(1−0,5) = 3. Hasil: aₙ = 2 + 3·2ⁿ. Latihan: ekstrak [xⁿ] dari (3 + x)/((1 − 2x)(1 + x)).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pecahan parsial atas bilangan real/rasional untuk penyebut yang terfaktorisasi penuh.</p>
  <h4>Keterkaitan</h4><p>Memakai identitas geometri Bab 3B dan menjadi metode paling sering dipakai pada soal Bab 9. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan metode penutupan ketika derajat pembilang sama atau lebih besar dari derajat penyebut tanpa pembagian polinom awal.</p>
  </details>
  <details>
  <summary><h3>B. Pecahan parsial untuk faktor linear berulang</h3></summary>
  <p><strong>Catatan:</strong> Ketika suatu faktor (1 − rx) muncul sebanyak m kali, kita perlu menyiapkan m pecahan dengan pangkat 1 sampai m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pecahan rasional dengan akar rangkap menjadi jumlah bentuk Aⱼ/(1 − rx)ʲ.</p>
  <h4>Poin bahasan</h4><p>Aturan penentuan jumlah suku pecahan parsial untuk multiplisitas m; penyelesaian sistem persamaan koefisien; ekstraksi memakai C(n + j − 1, j − 1)rⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor (1 − rx)ᵐ di penyebut menyumbangkan suku A₁/(1 − rx) + A₂/(1 − rx)² + … + Aₘ/(1 − rx)ᵐ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kedua ruas dengan penyebut penuh; kumpulkan koefisien pangkat x yang sama; selesaikan sistem linear untuk A₁, …, Aₘ; jumlahkan kontribusi tiap pecahan pada [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Urai 1/((1 − x)²(1 − 2x)) = A/(1 − x) + B/(1 − x)² + C/(1 − 2x). Diperoleh C = 4, B = −1, A = −2. Maka [xⁿ] = 4·2ⁿ − (n + 1) − 2 = 2ⁿ⁺² − n − 3. Cek n=0: 4−0−3=1; n=1: 8−1−3=4. Latihan: urai x/((1 − x)³(1 − 2x)).</p>
  <h4>Batas Cakupan</h4><p>Multiplisitas dibatasi pada kasus orde kecil (m ≤ 4) agar tetap praktis dikerjakan tanpa perangkat lunak aljabar simbolik.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 9E dan Bab 7D ke bentuk campuran linear dan rangkap. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan satu suku A/(1 − rx)ᵐ tanpa menyertakan pangkat-pangkat yang lebih rendah.</p>
  </details>
  <details>
  <summary><h3>C. Menangani derajat pembilang yang lebih besar atau sama dengan penyebut</h3></summary>
  <p><strong>Catatan:</strong> Pecahan tak sejati harus dibagi terlebih dahulu agar muncul suku polinom awal yang hanya memengaruhi nilai n kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pembagian panjang polinom terlebih dahulu sebelum dekomposisi pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Pengertian pecahan rasional sejati vs tak sejati; peran hasil bagi polinom H(x) sebagai penyesuai suku indeks kecil; sisa R(x) dengan deg(R) kurang dari deg(Q).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P(x) = H(x)Q(x) + R(x) dengan deg(R) kurang dari deg(Q), maka [xⁿ](P(x)/Q(x)) = [xⁿ]H(x) + [xⁿ](R(x)/Q(x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi P(x) dengan Q(x) menurut urutan pangkat menurun; pisahkan hasil bagi H(x); dekomposisi sisa R(x)/Q(x); tambahkan [xⁿ]H(x) hanya untuk n ≤ deg(H).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (1 + 2x²)/((1 − x)(1 − 2x)): pembagian memberi H(x) = 1 dan sisa R(x) = 3x, jadi aₙ = [xⁿ]1 + 3·(2ⁿ − 1) (yakni a₀ = 1, dan aₙ = 3·2ⁿ − 3 untuk n ≥ 1). Latihan: ekstrak rumus aₙ untuk (2 + x + x²)/(1 − 3x + 2x²).</p>
  <h4>Batas Cakupan</h4><p>Pembagian dilakukan menurut pangkat tertinggi terlebih dahulu (bukan pangkat terendah).</p>
  <h4>Keterkaitan</h4><p>Menutup celah kesalahan fatal yang sering terjadi saat menggunakan rumus pecahan parsial. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa [x⁰]H(x) ikut menambah nilai a₀ sehingga rumus tertutup hanya cocok mulai n ≥ 1.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi lewat diferensiasi dan integrasi formal</h3></summary>
  <p><strong>Catatan:</strong> Turunan formal menurunkan pangkat dan memunculkan faktor pengali n; integrasi formal melakukan kebalikannya dengan faktor 1/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan rumus tertutup deret seperti ∑ xⁿ/n dan ∑ n(n+1)xⁿ melalui operator turunan dan integral formal.</p>
  <h4>Poin bahasan</h4><p>Aturan D(1/(1 − x)) = 1/(1 − x)²; integrasi formal ∫ 1/(1 − t) dt = −ln(1 − x) = ∑ xⁿ/n; manipulasi deret logaritma dan trigonometri formal.</p>
  <h4>Definisi &amp; notasi</h4><p>D(∑ aₙxⁿ) = ∑ naₙxⁿ⁻¹; ∫₀ˣ (∑ aₙtⁿ) dt = ∑ (aₙ/(n+1))xⁿ⁺¹; khususnya ln(1/(1 − x)) = ∑ₙ₌₁^∞ xⁿ/n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali apakah koefisien yang dicari memuat faktor n di pembilang (pakai turunan) atau faktor n di penyebut (pakai integrasi); sesuaikan pangkat akhir dengan mengalikan atau membagi x.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung bentuk tertutup ∑ₙ₌₁^∞ nxⁿ/2ⁿ: mulai dari ∑ (x/2)ⁿ = 1/(1 − x/2), turunkan terhadap x memberi 1/(2(1 − x/2)²), lalu kalikan x menjadi 2x/(2 − x)². Latihan: tentukan bentuk tertutup ∑ₙ₌₁^∞ xⁿ/(n·3ⁿ).</p>
  <h4>Batas Cakupan</h4><p>Semua proses dianggap formal dalam gelanggang deret pangkat; tidak membahas konstanta integrasi C selain menetapkan suku konstan = 0 untuk deret mulai n = 1.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali trik x·d/dx yang diperkenalkan di Bab 3E. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor r dari aturan rantai saat menurunkan 1/(1 − rx).</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan ekspansi seri dengan aturan konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Bila satu faktor berbentuk polinom kecil (misal 1 + 2x − 3x²) dan faktor lain rasional sederhana, ekspansi langsung jauh lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak koefisien [xⁿ](P(x)·A(x)) dengan mendistribusikan setiap suku polinom P(x) ke rumus [xⁿ⁻ᵏ]A(x).</p>
  <h4>Poin bahasan</h4><p>Linearitas operator [xⁿ](∑ pₖxᵏ A(x)) = ∑ pₖ [xⁿ⁻ᵏ]A(x); syarat indeks batas bawah n ≥ max(k) agar rumus seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk P(x) = p₀ + p₁x + … + p_mxᵐ, berlaku [xⁿ](P(x)A(x)) = ∑ₖ₌₀ᵐ pₖ a_{n−k} dengan anggapan a_j = 0 bila j kurang dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urai P(x) menjadi suku-suku tunggal pₖxᵏ; hitung a_{n−k} memakai rumus ekspansi A(x); gabungkan secara linear; sebutkan pengecualian bila n kurang dari m.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [xⁿ]((2 − x + 3x²)/(1 − 2x)²) untuk n ≥ 2: 2(n+1)2ⁿ − n·2ⁿ⁻¹ + 3(n−1)2ⁿ⁻² = (8n + 8 − 2n + 3n − 3)·2ⁿ⁻² = (9n + 5)·2ⁿ⁻². Cek n=2: (23)·1 = 23. Latihan: cari [xⁿ]((1 + x³)/(1 − x)³) untuk n ≥ 3.</p>
  <h4>Batas Cakupan</h4><p>Cocok bila pembilang berderajat kecil; untuk polinom panjang gunakan pembagian atau komputasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi cara cepat utama untuk soal batas atas Bab 8B dan soal cerita Bab 15. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai n − k yang negatif ke dalam rumus eksplisit a_{n−k} padahal seharusnya bernilai 0.</p>
  </details>
  <details>
  <summary><h3>F. Strategi memilih metode ekstraksi paling efisien</h3></summary>
  <p><strong>Catatan:</strong> Keahlian praktis tidak hanya tahu semua metode, tetapi cepat memilih jalur terpendek untuk soal tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan alur ekstraksi koefisien paling hemat berdasarkan bentuk aljabar G(x).</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan cepat: bentuk tunggal 1/(1−rx)ᵏ → binomial negatif; produk linear berbeda → pecahan parsial cover-up; ada polinom pembilang pendek → geser indeks; hanya butuh satu nilai n kecil → perkalian mod xⁿ⁺¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan utama: (1) jika n kecil (n ≤ 6), potong derajat mod xⁿ⁺¹; (2) jika diminta rumus umum n dan penyebut terfaktor, pakai pecahan parsial; (3) jika ada faktor xᵏ di pembilang, geser indeks sebelum ekstraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah soal meminta angka tunggal [xⁿ] untuk n kecil atau rumus umum dalam n; periksa apakah penyebut mudah difaktorkan; pilih metode paling sedikit langkah hitung dan lakukan uji n = 0, 1, 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencari [x⁴] dari (1 + x + x²)/(1 − x)³, memotong derajat jauh lebih cepat daripada pecahan parsial: [x⁴] = C(6,2) + C(5,2) + C(4,2) = 15 + 10 + 6 = 31. Latihan: tentukan metode terbaik untuk lima ekspresi G(x) berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode titik pelana (saddle-point) analisis kompleks untuk ekstraksi asimtotik tingkat riset.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh teknik Bab 10 sebelum menyusun tabel referensi di Bab 11. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Wilf (2006), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pecahan parsial rumit padahal soal hanya menanyakan satu angka [x³].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel fungsi pembangkit dasar</h2></summary>
<p><strong>Catatan:</strong> Bab kesebelas menjadi buku saku referensi yang menyandingkan barisan, bentuk tertutup, rumus koefisien, serta contoh pemakaiannya.</p>
  <details>
  <summary><h3>A. Katalog barisan konstan, geometri, dan tanda berselang</h3></summary>
  <p><strong>Catatan:</strong> Lima bentuk paling dasar berikut mencakup sebagian besar blok penyusun OGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai secara cepat pasangan barisan ↔ bentuk tertutup untuk deret geometri dan turunannya.</p>
  <h4>Poin bahasan</h4><p>1/(1 − x) ↔ (1, 1, 1, …); 1/(1 + x) ↔ (1, −1, 1, −1, …); 1/(1 − rx) ↔ (1, r, r², …); 1/(1 − xᵈ) ↔ indikator kelipatan d; (1 − xᵐ⁺¹)/(1 − x) ↔ indikator 0 ≤ n ≤ m.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri memenuhi [xⁿ]G(x) = aₙ untuk seluruh bilangan bulat n ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara membaca tabel: gunakan arah kiri-ke-kanan saat menerjemahkan soal ke aljabar, dan arah kanan-ke-kiri saat mengekstrak koefisien akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi 1/(1 − 2x) − 1/(1 + 2x) langsung terbaca sebagai barisan (0, 4, 0, 16, 0, 64, …) berkat tabel geometri dan tanda berselang. Latihan: susun dua variasi baru dari entri katalog untuk barisan (1, 0, 3, 0, 9, …).</p>
  <h4>Batas Cakupan</h4><p>Mencakup OGF saja; tabel fungsi pembangkit eksponensial (EGF) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum hasil Bab 2 dan Bab 3 ke dalam satu referensi cepat. Rujukan: Rosen (2019), Seksi 8.4 (Tabel); Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara pangkat variabel 1/(1 − xᵈ) dan rasio konstanta 1/(1 − dx).</p>
  </details>
  <details>
  <summary><h3>B. Katalog barisan binomial positif dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Dua keluarga binomial menjadi penopang utama seluruh pemodelan memilih tanpa dan dengan pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dan memanggil secara akurat tabel ekspansi (1 + x)ᵐ, (1 − x)ᵐ, dan 1/(1 − x)ᵏ.</p>
  <h4>Poin bahasan</h4><p>Ekspansi (1 + x)ᵐ = ∑ C(m, n)xⁿ; ekspansi (1 − x)ᵐ = ∑ (−1)ⁿ C(m, n)xⁿ; ekspansi 1/(1 − x)ᵏ = ∑ C(n+k−1, n)xⁿ; ekspansi 1/(1 − rx)ᵏ = ∑ C(n+k−1, k−1)rⁿxⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k, m bilangan bulat positif: [xⁿ](1+x)ᵐ = C(m, n) dan [xⁿ](1−x)⁻ᵏ = C(n+k−1, k−1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanda di dalam kurung (+ atau −) dan tanda pangkat luar (positif atau negatif) cocok sebelum menyalin rumus koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan mencolok: [x³](1 + x)⁵ = C(5, 3) = 10, sedangkan [x³](1 − x)⁻⁵ = C(7, 3) = 35. Latihan: bandingkan [x⁴] dari (1 − x)⁶ dan 1/(1 − x)⁶.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koefisien multinomial umum untuk banyak variabel sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 6B dan Bab 7C dalam format acuan siap pakai. Rujukan: Rosen (2019), Seksi 8.4 (Tabel); Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus C(n+k−1, k−1) pada ekspresi (1 + x)⁻ᵏ dengan melupakan faktor tanda (−1)ⁿ.</p>
  </details>
  <details>
  <summary><h3>C. Katalog barisan polinomial (n, n², bilangan segitiga)</h3></summary>
  <p><strong>Catatan:</strong> Barisan polinomial berderajat rendah memiliki bentuk tertutup pecahan rasional berpenyebut (1 − x)ᵈ⁺¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan menurunkan bentuk tertutup bagi barisan n, n(n+1)/2, n², dan C(n, k).</p>
  <h4>Poin bahasan</h4><p>∑ nxⁿ = x/(1 − x)²; ∑ C(n+1, 2)xⁿ = 1/(1 − x)³; ∑ C(n, 2)xⁿ = x²/(1 − x)³; ∑ n²xⁿ = x(1 + x)/(1 − x)³; ∑ n³xⁿ = x(1 + 4x + x²)/(1 − x)⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang polinomial P(n) berderajat d, OGF ∑ P(n)xⁿ selalu berbentuk A(x)/(1 − x)ᵈ⁺¹ dengan deg(A) ≤ d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari derajat d polinomial aₙ; siapkan penyebut (1 − x)ᵈ⁺¹; hitung (1 − x)ᵈ⁺¹∑ aₙxⁿ untuk pangkat 0 sampai d guna memperoleh pembilang A(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk tertutup bilangan segitiga tₙ = n(n+1)/2 dimulai dari t₀=0, t₁=1, t₂=3, t₃=6 adalah x/(1 − x)³. Latihan: temukan pembilang A(x) untuk barisan aₙ = n² + n.</p>
  <h4>Batas Cakupan</h4><p>Bilangan Eulerian secara umum untuk derajat d ≥ 4 hanya disebut sekilas sebagai perluasan konsep.</p>
  <h4>Keterkaitan</h4><p>Memperkaya Bab 3C–3E dan memudahkan pemecahan rekursi non-homogen berpenyebut polinomial. Rujukan: Rosen (2019), Seksi 8.4 (Tabel); Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penyebut untuk barisan kuadrat (derajat 2) adalah (1 − x)³, bukan (1 − x)².</p>
  </details>
  <details>
  <summary><h3>D. Katalog barisan rekursi klasik (Fibonacci, Lucas, Catalan sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Beberapa barisan masyhur dalam kombinatorika memiliki bentuk tertutup ikonik yang patut dikenali di luar kepala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk tertutup Fibonacci, Lucas, dan mencicipi struktur non-rasional Catalan.</p>
  <h4>Poin bahasan</h4><p>Fibonacci: x/(1 − x − x²); Lucas: (2 − x)/(1 − x − x²); barisan Pell: x/(1 − 2x − x²); Catalan (pengenalan): (1 − √(1 − 4x))/(2x) = ∑ Cₙxⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Cₙ = C(2n, n)/(n + 1) menghasilkan (1, 1, 2, 5, 14, 42, …) dan memenuhi persamaan kuadrat xC(x)² − C(x) + 1 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan barisan klasik ini untuk verifikasi cepat model rekursi: jika bentuk tertutup G(x) cocok dengan salah satu pola, rumus eksplisit dapat langsung diadopsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacah cara menaiki n anak tangga dengan langkah 1 atau 2 memenuhi aₙ = aₙ₋₁ + aₙ₋₂ (a₀=1, a₁=1), memberi OGF 1/(1 − x − x²) = F(x)/x = ∑ F_{n+1}xⁿ. Latihan: periksa lima suku pertama barisan Pell dari x/(1 − 2x − x²).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian konvergensi deret akar √(1 − 4x) dan teori penuh bilangan Catalan menjadi ranah lanjut kombinatorika enumeratif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9C (Fibonacci) ke dunia kombinatorika yang lebih luas. Rujukan: Rosen (2019), Seksi 8.4 (Tabel); Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh OGF harus berupa pecahan rasional sehingga kebingungan melihat akar kuadrat pada bilangan Catalan.</p>
  </details>
  <details>
  <summary><h3>E. Katalog identitas transformasi dan aturan operasional</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan satu halaman untuk seluruh operasi manipulasi deret formal yang telah dipelajari dari Bab 1 sampai Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai tabel aturan transformasi untuk mempercepat konversi antar-ekspresi deret tanpa mengulang pembuktian.</p>
  <h4>Poin bahasan</h4><p>Pergeseran kanan xᵏA(x); pergeseran kiri (A(x) − suku awal)/xᵏ; skala A(rx); jumlah parsial A(x)/(1−x); selisih (1−x)A(x); bobot n yaitu xA'(x); saringan genap/ganjil (A(x)±A(−x))/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel transformasi mengaitkan operasi pada domain barisan aₙ secara satu-satu dengan operasi aljabar pada G(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kecocokan setiap baris tabel terhadap barisan uji paling mudah G(x) = 1/(1 − x) agar tanda dan pergeseran selalu akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menemukan OGF bagi naₙ dari G(x) = 1/(1 − 2x), terapkan xG'(x) = x·2/(1 − 2x)² = 2x/(1 − 2x)² = 2x + 8x² + 24x³ + …. Latihan: terapkan dua transformasi berurutan untuk barisan n·2ⁿ⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Z dua arah untuk sinyal waktu diskrit.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar rujukan penutup bagian teori sebelum Bab 12 (diagnosis kesalahan umum). Rujukan: Rosen (2019), Seksi 8.4 (Tabel); Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan dua transformasi tak-komutatif seperti menggeser pangkat terlebih dahulu lalu menurunkan xA'(x).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab kedua belas mengulas jebakan yang paling kerap muncul saat memodelkan, memanipulasi, dan mengekstrak koefisien fungsi pembangkit.</p>
  <details>
  <summary><h3>A. Kesalahan pergeseran indeks nol dan satu</h3></summary>
  <p><strong>Catatan:</strong> Selisih satu posisi antara indeks mulai 0 dan indeks mulai 1 adalah sumber bug klasik pada OGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memperbaiki kesalahan off-by-one pada perumusan barisan, kondisi awal, dan pembacaan koefisien.</p>
  <h4>Poin bahasan</h4><p>Konvensi OGF selalu berjangkar di x⁰; perbedaan 1/(1−x)² (mulai 1) dengan x/(1−x)² (mulai 0); perbedaan kasus a₀ = 0 dengan a₀ = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek selalu [x⁰]G(x) = a₀ dan [x¹]G(x) = a₁ sebelum menyimpulkan hasil umum [xⁿ]G(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis eksplisit nilai untuk n = 0, 1, 2 dari masalah asli; bandingkan dengan tiga suku pertama dari ekspansi G(x); jika semua nilai bergeser satu langkah, kalikan atau bagi x.</p>
  <h4>Contoh &amp; latihan</h4><p>Siswa mengklaim OGF untuk (0, 1, 2, 3, …) adalah 1/(1 − x)². Cek n = 0 memberi 1 ≠ 0, tanda pergeseran satu langkah. Perbaikan: x/(1 − x)². Latihan: temukan dan perbaiki kesalahan indeks pada tiga contoh solusi rekursi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kekeliruan pemodelan diskrit, bukan kesalahan pembulatan numerik.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan peringatan penting yang tersebar dari Bab 1 sampai Bab 10. Rujukan: Wilf (2006), Bab 1–2; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap rumus barisan otomatis dimulai dari n = 1 sebagaimana notasi suku pertama di SMA.</p>
  </details>
  <details>
  <summary><h3>B. Tersilap antara urutan (permutasi) dan tidak berurutan (kombinasi)</h3></summary>
  <p><strong>Catatan:</strong> OGF tidak membedakan urutan objek yang dipilih; memakai OGF langsung untuk soal susunan huruf akan gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat masalah kombinatorial yang cocok memakai OGF versus masalah permutasi berurutan.</p>
  <h4>Poin bahasan</h4><p>Uji urutan: apakah 'AB' dan 'BA' dianggap sama atau berbeda; contoh mengapa (1+x)ⁿ menghitung kombinasi bukan permutasi; pengenalan sekilas peran EGF (xⁿ/n!) untuk permutasi.</p>
  <h4>Definisi &amp; notasi</h4><p>OGF G(x) = ∑ aₙxⁿ menghitung konfigurasi tak berurutan/kombinasi; EGF E(x) = ∑ aₙxⁿ/n! menghitung konfigurasi berlabel/berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan satu uji kalimat: 'Jika dua objek berbeda ditukar posisinya, apakah hasilnya dihitung sebagai cara baru?' Jika YA, hentikan pemakaian OGF naif.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari banyak kata sepanjang 3 dari huruf A, B (boleh ulang) dengan (1/(1−x))² memberi [x³] = 4 (jumlah A dan B: 0A3B, 1A2B, 2A1B, 3A0B), padahal kata berurutan berjumlah 2³ = 8. Latihan: klasifikasikan enam soal cerita ke OGF atau bukan OGF.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai fungsi pembangkit eksponensial (EGF) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batasan domain yang sangat penting sebelum masuk ke latihan soal cerita Bab 13–15. Rujukan: Wilf (2006), Bab 1–2; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai OGF (1 + x)ⁿ untuk menghitung banyak susunan antrean n orang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan tanda aljabar dan normalisasi penyebut</h3></summary>
  <p><strong>Catatan:</strong> Tanda minus yang tertukar atau penyebut yang tidak dinormalkan ke 1 menghasilkan pertumbuhan yang salah arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan saat memfaktorkan 1/(a − bx), menyubstitusi −x, dan melakukan pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Jebakan membaca rasio langsung dari 1/(2 − 6x); tanda negatif pada ekspansi (1 + x)⁻ᵏ; tanda pada hasil penutupan pecahan parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>1/(a − bx) = (1/a)/(1 − (b/a)x) = ∑ₙ₌₀^∞ (bⁿ/aⁿ⁺¹)xⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ubah suku konstan penyebut menjadi tepat +1 sebelum menerapkan rumus geometri atau binomial negatif; uji nilai koefisien n = 0 dan n = 1 terhadap ekspresi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 1/(2 − 6x), kesalahan umum menulis 6ⁿ. Yang benar: faktor keluar 2 → (1/2)/(1 − 3x) = ∑ (1/2)·3ⁿxⁿ. Cek n = 0 memberi 1/2, bukan 1. Latihan: perbaiki kesalahan tanda dan normalisasi pada empat pecahan rasional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan kesalahan perangkat lunak kalkulus simbolik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan disiplin aljabar dari Bab 3B, Bab 7D, dan Bab 10A. Rujukan: Wilf (2006), Bab 1–2; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada pembagi x = −1/r saat menghitung konstanta metode penutupan.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan batas atas dan pengurangan suku kosong</h3></summary>
  <p><strong>Catatan:</strong> Melupakan opsi nol pada faktor objek atau salah batas (1 − xᵐ) menggugurkan tepat satu kasus ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan suku awal dan batas maksimum setiap faktor pemodelan.</p>
  <h4>Poin bahasan</h4><p>Kasus 'boleh tidak dipilih' (wajib ada suku 1); kasus 'minimal 1' (suku mulai dari x); batas 'paling banyak u' (pangkat terakhir xᵘ sehingga pembilang 1 − xᵘ⁺¹).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang 0 ≤ e ≤ u memiliki (u + 1) suku dengan bentuk tertutup (1 − xᵘ⁺¹)/(1 − x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah opsi tiap faktor melalui substitusi Fᵢ(1): harus tepat sama dengan uᵢ − lᵢ + 1; periksa apakah suku terendah xˡᵢ dan tertinggi xᵘᵢ cocok dengan kalimat soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 'maksimal 3 koin', banyak opsi = 4 (0, 1, 2, 3), sehingga F(x) = (1 − x⁴)/(1 − x) dengan F(1) = 4. Menulis (1 − x³)/(1 − x) hanya memberi F(1) = 3 opsi. Latihan: audit empat faktor pemodelan soal cerita yang keliru.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan diskrit berhingga dan tak hingga sederhana.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 6A dan Bab 8B–8C. Rujukan: Wilf (2006), Bab 1–2; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Membaca frasa 'kurang dari 5' sebagai batas 5 (padahal seharusnya maksimal 4, yakni pembilang 1 − x⁵).</p>
  </details>
  <details>
  <summary><h3>E. Protokol verifikasi mandiri tiga lapis sebelum mengunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Satu pemeriksaan sederhana selama 30 detik dapat menangkap hampir seluruh kekeliruan pemodelan maupun hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa tiga lapis (uji n kecil, uji batas n = 0, uji kewajaran total) pada setiap solusi OGF.</p>
  <h4>Poin bahasan</h4><p>Lapis 1: cocokkan a₀, a₁, a₂ manual dengan ekspansi G(x). Lapis 2: uji apakah rumus eksplisit benar saat dimasukkan n = 0, 1, 2. Lapis 3: pastikan koefisien berupa bilangan bulat non-negatif untuk soal cacah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jawaban sah harus memenuhi: aₙ ∈ ℤ≥₀ (untuk cacah) dan cocok pada minimal tiga titik uji awal independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan berurutan: (1) hitung manual 3 kasus kecil dari cerita, (2) bandingkan dengan koefisien bentuk tertutup, (3) pastikan tidak ada pecahan tersisa atau angka negatif pada rumus akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rumus menghasilkan a₁ = 2,5 atau a₂ = −3 untuk pertanyaan banyak cara memilih apel, pasti terjadi kesalahan aljabar pecahan parsial atau normalisasi. Latihan: terapkan protokol tiga lapis pada dua soal gabungan rekursi dan pemodelan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian formal dengan induksi matematika menyeluruh (cakupan cabang Logika/Pembuktian).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian konsep &amp; diagnosis sebelum masuk ke blok latihan intensif Bab 13–15. Rujukan: Wilf (2006), Bab 1–2; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Berhenti langsung setelah mendapat rumus panjang tanpa menguji satu pun nilai n kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan menyusun deret</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga belas melatih kefasihan menerjemahkan barisan bilangan, aturan verbal, dan kendala langsung menjadi bentuk tertutup OGF.</p>
  <details>
  <summary><h3>A. Menyusun OGF dari pola barisan angka eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Latihan membaca pola berulang, lompatan tetap, dan selisih antar-suku dari sederetan angka pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali aturan barisan dari lima hingga tujuh suku awal lalu menuliskan bentuk tertutup OGF-nya.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi barisan periodik; penjumlahan pola geometri dan aritmetika; pengecekan ulang tiga suku berikutnya dari hasil pecahan rasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap barisan periodik dengan periode p: (c₀, c₁, …, c_{p−1}, c₀, …) memiliki OGF (c₀ + c₁x + … + c_{p−1}x^{p−1})/(1 − xᵖ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah barisan periodik, aritmetika, geometri, atau gabungan; bentuk ekspresi pecahan; ekspansi ulang minimal 6 suku untuk memastikan tidak ada penyimpangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan periodik (1, 0, 2, 1, 0, 2, …) memiliki periode 3, sehingga G(x) = (1 + 2x²)/(1 − x³). Latihan: susun bentuk tertutup untuk (a) (0, 3, 0, 3, …), (b) (1, 4, 9, 16, …), dan (c) (2, 5, 11, 23, …).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan pola sederhana yang terdefinisi jelas; menghindari teka-teki barisan ambigu tanpa konteks.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2, Bab 3, dan tabel katalog Bab 11. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan penyebut (1 − x³) tetapi lupa menyertakan semua suku dalam satu siklus penuh di pembilang.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menyusun deret dari kendala rentang tunggal dan ganda</h3></summary>
  <p><strong>Catatan:</strong> Latihan bertahap mengubah syarat kalimat matematika menjadi faktor xˡ(1 − xᵘ⁻ˡ⁺¹)/(1 − x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan berbagai deskripsi batas bawah, batas atas, dan eksklusi titik menjadi faktor OGF yang tepat.</p>
  <h4>Poin bahasan</h4><p>Variasi kalimat: 'paling sedikit', 'lebih dari', 'tidak lebih dari', 'kurang dari', 'kecuali nilai 2', 'hanya bernilai 1, 3, atau 5'.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegas: 'lebih dari m' berarti mulai m + 1; 'kurang dari u' berarti berakhir di u − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan terlebih dahulu himpunan bilangan bulat sah untuk tiap variabel sebagai kontrol visual; baru tuliskan faktor polinom atau pecahan tertutupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Syarat 'lebih dari 1 dan kurang dari 5' memberi himpunan {2, 3, 4}, sehingga faktornya x² + x³ + x⁴ = x²(1 − x³)/(1 − x). Latihan: susun faktor OGF untuk lima deskripsi syarat kalimat berbeda termasuk satu kasus 'selain kelipatan 3'.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada himpunan nilai bulat non-negatif.</p>
  <h4>Keterkaitan</h4><p>Melatih kepekaan bahasa soal yang dipersiapkan di Bab 8 dan Bab 12D. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan makna 'kurang dari 5' dengan 'paling banyak 5'.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menyusun OGF untuk barisan bernilai bolak-balik dan tersisip nol</h3></summary>
  <p><strong>Catatan:</strong> Barisan dengan selingan angka nol atau pergantian tanda menguji keluwesan substitusi variabel −x dan xᵈ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk fungsi pembangkit bagi barisan berpola jarang (sparse) dan bertanda negatif berkala.</p>
  <h4>Poin bahasan</h4><p>Kombinasi substitusi x → −x, x → xᵈ, serta pergeseran xʳ; penyederhanaan tanda pada pembilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan (a₀, 0, −a₀, 0, a₀, 0, …): G(x) = a₀/(1 + x²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jarak antar suku tak-nol d, posisi mulai r, dan rasio bertanda (−c); tulis bentuk tertutup (a₀ xʳ)/(1 − (−c)xᵈ) lalu verifikasi suku-sukunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (0, 2, 0, −6, 0, 18, 0, −54, …) memiliki r = 1, d = 2, suku awal 2, rasio −3, sehingga G(x) = 2x/(1 + 3x²). Latihan: susun OGF untuk (3, 0, 0, −3, 0, 0, 3, …).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup barisan yang melompat dengan jarak tidak seragam seperti indeks bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Memperkuat penguasaan Bab 2C–2D dan Bab 3B. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Salah meletakkan tanda minus di luar kurung sehingga semua suku bernilai negatif, bukannya berselang-seling.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membangun OGF dari rekursi dengan syarat awal bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Mengganti kondisi awal a₀, a₁ mengubah pembilang G(x) meskipun penyebutnya tetap sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan siswa menuliskan bentuk tertutup G(x) dengan cepat dari relasi rekursi linear orde 1 hingga 3.</p>
  <h4>Poin bahasan</h4><p>Pengaruh nilai awal terhadap pembilang P(x); pola tetap penyebut Q(x); verifikasi koefisien sampai n = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aₙ = c₁aₙ₋₁ + c₂aₙ₋₂ (n ≥ 2), pembilang selalu P(x) = a₀ + (a₁ − c₁a₀)x dan penyebut Q(x) = 1 − c₁x − c₂x².</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung koefisien P(x) satu per satu; tulis G(x) = P(x)/Q(x); lakukan dua langkah pembagian panjang formal guna mencocokkan a₂ dan a₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aₙ = 2aₙ₋₁ + 3aₙ₋₂ dengan a₀ = 1, a₁ = 5: Q(x) = 1 − 2x − 3x² dan P(x) = 1 + (5−2)x = 1 + 3x. Cek a₂ = 2(5)+3(1) = 13. Latihan: susun G(x) untuk tiga variasi kondisi awal berbeda pada rekursi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Ekstraksi rumus eksplisit belum dituntut pada subbab ini karena fokusnya adalah ketepatan menyusun bentuk tertutup.</p>
  <h4>Keterkaitan</h4><p>Memperkuat langkah 1–3 dari resep Bab 9A. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda koefisien c₁ dan c₂ saat memindahkan ruas menuju G(x).</p>
  </details>
  <details>
  <summary><h3>E. Latihan penggabungan dua barisan berbeda secara linear dan parsial</h3></summary>
  <p><strong>Catatan:</strong> Beberapa soal membentuk barisan gabungan (piecewise) di mana rumus berubah mulai indeks tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu bentuk tertutup tunggal untuk barisan yang memiliki pengecualian di beberapa suku awal.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara bagian reguler dan suku koreksi awal; penambahan polinom koreksi ∑ (aᵢ_aktual − aᵢ_pola)xⁱ.</p>
  <h4>Definisi &amp; notasi</h4><p>G(x) = G_pola(x) + ∑ᵢ₌₀ᵐ (aᵢ − bᵢ)xⁱ dengan bᵢ adalah koefisien pola reguler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pola yang berlaku untuk n besar; tulis G_pola(x); bandingkan suku-suku awal dengan barisan asli; tambahkan selisih sebagai polinom koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (5, 3, 4, 8, 16, 32, …) mengikuti pola 2ⁿ mulai n = 2 (yang seharusnya 1, 2, 4, 8, …). Koreksinya (5−1) + (3−2)x = 4 + x. Jadi G(x) = 1/(1 − 2x) + 4 + x. Latihan: tulis OGF satu pecahan untuk (0, 0, 1, 3, 9, 27, …).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian terbatas pada berhingga banyak suku awal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4A–4B dalam konteks soal gabungan. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan seluruh nilai aᵢ bukannya selisih (aᵢ − bᵢ) sehingga suku awal terhitung berlebih.</p>
  </details>
  <details>
  <summary><h3>F. Kunci jawaban ringkas dan uji silang mandiri Bab 13</h3></summary>
  <p><strong>Catatan:</strong> Umpan balik bertahap membantu pembaca mengenali pola kesalahan paling awal sebelum beranjak ke perkalian deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan pemeriksaan mandiri untuk seluruh paket latihan Bab 13A–13E.</p>
  <h4>Poin bahasan</h4><p>Contoh solusi singkat langkah kunci; trik substitusi kecil untuk cek kebenaran bentuk tertutup; rubrik nilai kesiapan menuju Bab 14.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria tuntas Bab 13: tepat menyusun minimal 4 dari 5 tipe barisan dan bebas kesalahan off-by-one pada [x⁰] sampai [x³].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap latihan, hitung 4 suku pertama hasil ekspansi pecahan sendiri lalu bandingkan langsung dengan barisan target soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji mandiri cepat: jika G(x) = (1 + 3x)/(1 − 2x − 3x²) menghasilkan 1 + 5x + 13x² + 41x³ + …, cek 2(13)+3(5)=41 benar. Latihan: evaluasi ulang dua jawaban tersulit dari Bab 13A–13E.</p>
  <h4>Batas Cakupan</h4><p>Bukan ujian formal bersertifikasi, melainkan kalibrasi kesiapan internal buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju latihan perkalian dan konvolusi di Bab 14. Rujukan: Brualdi (2010), Bab 7; Rosen (2019), Seksi 8.4.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan bentuk akhir dengan kunci tanpa melakukan ekspansi uji balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan perkalian deret</h2></summary>
<p><strong>Catatan:</strong> Bab keempat belas mengasah kecepatan dan ketelitian dalam mengalikan polinom, menghitung konvolusi, serta memotong derajat modulo xᴺ⁺¹.</p>
  <details>
  <summary><h3>A. Latihan perkalian polinom dua dan tiga faktor</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan faktor-faktor pendek secara bertahap dan memeriksa jumlah koefisien mencegah kekeliruan diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan akurasi hitung manual saat mengekspansi produk dua atau tiga polinom berderajat rendah.</p>
  <h4>Poin bahasan</h4><p>Skema pengelompokan pangkat; uji nilai x = 1 pada setiap langkah antara; pemanfaatan faktor yang sama (a+b)² atau (1−x)(1+x).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol: (P·Q·R)(1) = P(1)·Q(1)·R(1) dan derajat total = deg(P) + deg(Q) + deg(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dua faktor paling pendek terlebih dahulu; lakukan uji x = 1; baru kalikan hasil dengan faktor ketiga; ulangi uji x = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalikan (1 + x)(1 + x²)(1 + x + x²): tahap satu (1 + x)(1 + x²) = 1 + x + x² + x³ (uji 2·2=4); tahap dua dikali (1+x+x²) = 1 + 2x + 3x² + 3x³ + 2x⁴ + x⁵ (uji 4·3=12, jumlah koefisien 1+2+3+3+2+1=12). Latihan: ekspansi penuh (1 + x + 2x²)(1 − x + x²)(1 + x³).</p>
  <h4>Batas Cakupan</h4><p>Maksimum derajat hasil sekitar 8–10 agar tetap masuk akal dikerjakan tanpa komputer.</p>
  <h4>Keterkaitan</h4><p>Melatih secara langsung prosedur Bab 5B–5C. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku silang pangkat tengah saat mengalikan langsung tiga faktor dalam satu baris.</p>
  </details>
  <details>
  <summary><h3>B. Latihan mengekstrak satu koefisien [xⁿ] dengan pemotongan derajat</h3></summary>
  <p><strong>Catatan:</strong> Tidak perlu mengekspansi keseluruhan polinom jika soal hanya meminta satu koefisien tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemangkasan modulo xⁿ⁺¹ secara disiplin untuk mempercepat ekstraksi satu koefisien.</p>
  <h4>Poin bahasan</h4><p>Pembuangan suku di atas n sebelum perkalian; pasangan indeks yang langsung berjumlah n tanpa menghitung pangkat lain.</p>
  <h4>Definisi &amp; notasi</h4><p>[xⁿ](A(x)B(x)) = ∑ₖ₌₀ⁿ aₖb_{n−k} dengan mengabaikan semua suku berpangkat melebihi n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan n; coret semua suku lebih besar dari xⁿ pada setiap faktor; pasangkan hanya suku-suku pangkat k dan n − k; jumlahkan hasil kalinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari [x⁵]((1 + 2x + x³ + 4x⁶)(1 + x² + 3x⁴ + 5x⁵)). Buang 4x⁶. Pasangan berjumlah 5: (1·5x⁵) + (2x·3x⁴) + (x³·x²) = 5 + 6 + 1 = 12. Latihan: hitung [x⁶] dari (1 + x + x³)³.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila seluruh eksponen bernilai non-negatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan nyata teknik Bab 5E untuk soal ujian berbatas waktu. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh koefisien dari x⁰ sampai x¹⁰ padahal yang ditanyakan hanya [x⁴].</p>
  </details>
  <details>
  <summary><h3>C. Latihan konvolusi antara dua barisan umum</h3></summary>
  <p><strong>Catatan:</strong> Perkalian dua deret tak hingga melahirkan identitas jumlah berhingga yang sering tidak disangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jumlah berbentuk ∑ₖ₌₀ⁿ aₖb_{n−k} dengan mengenali OGF masing-masing faktornya.</p>
  <h4>Poin bahasan</h4><p>Identifikasi A(x) dan B(x); pembentukan produk A(x)B(x); ekstraksi rumus tertutup [xⁿ](A(x)B(x)).</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₖ₌₀ⁿ aₖb_{n−k} = [xⁿ](A(x)·B(x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan suku aₖ dengan tabel OGF Bab 11; cocokkan b_{n−k} dengan tabel OGF; kalikan kedua bentuk tertutupnya; ekstrak koefisien xⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung ∑ₖ₌₀ⁿ (k + 1)·2ⁿ⁻ᵏ: kenali A(x) = 1/(1 − x)² dan B(x) = 1/(1 − 2x). Produknya 1/((1−x)²(1−2x)) = 4/(1−2x) − 1/(1−x)² − 2/(1−x), menghasilkan 2ⁿ⁺² − n − 3. Cek n=2: 1(4)+2(2)+3(1)=11 dan 16−2−3=11. Latihan: evaluasi ∑ₖ₌₀ⁿ C(n−k, 0)·3ᵏ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konvolusi dua arah tak hingga atas seluruh bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konvolusi Bab 5A langsung ke pecahan parsial Bab 10B. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah mengenali batas indeks awal k = 1 versus k = 0 sehingga faktor x terlewat.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyederhanakan perkalian dengan pembatalan faktor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali identitas aljabar seperti (1 − x)/(1 − x) atau (1 − x²) = (1 − x)(1 + x) memangkas perhitungan menjadi sekejap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pembatalan faktor pembilang-penyebut sebelum melakukan ekspansi atau ekstraksi.</p>
  <h4>Poin bahasan</h4><p>Pola klasik: (1 − xᵐ)/(1 − x) = 1 + x + … + xᵐ⁻¹; (1 − x²ᵏ)/(1 − xᵏ) = 1 + xᵏ; pemfaktoran selisih kuadrat berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa faktor persekutuan antara pembilang dan penyebut sebelum membuka tanda kurung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan penyebut dan pembilang sebisa mungkin; coret faktor sekutu formal; ekstrak koefisien dari bentuk yang jauh lebih ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung [x⁷]((1 − x⁴)/(1 − x))²: tidak perlu memakai binomial negatif, cukup (1 + x + x² + x³)² sehingga tidak ada x⁷ karena derajat maksimum hanya 6, hasilnya langsung 0! Latihan: sederhanakan (1 − x⁶)/((1 − x²)(1 − x³)).</p>
  <h4>Batas Cakupan</h4><p>Hindari mencoret faktor x/x pada saat mencari suku negatif yang tak sah dalam deret formal.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat gelanggang Bab 5B agar hitungan tetap elegan. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan pecahan parsial panjang pada ekspresi yang sebenarnya polinom murni.</p>
  </details>
  <details>
  <summary><h3>E. Pembuktian identitas binomial dengan perkalian deret</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan [xⁿ] dari dua cara menulis OGF yang sama menghasilkan bukti kombinatorial super singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas seperti Vandermonde dan jumlah kuadrat koefisien binomial lewat perkalian formal.</p>
  <h4>Poin bahasan</h4><p>Identitas (1+x)ᵃ(1+x)ᵇ = (1+x)ᵃ⁺ᵇ; pengekspresian ∑ C(n, k)² = C(2n, n); identifikasi suku simetris C(n, n−k) = C(n, k).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A(x) = B(x), maka [xⁿ]A(x) = [xⁿ]B(x) untuk setiap n ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dua ekspresi aljabar yang setara; jabarkan koefisien [xⁿ] ruas kiri memakai konvolusi; jabarkan koefisien [xⁿ] ruas kanan memakai rumus binomial; samakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari (1 + x)ⁿ(1 + x)ⁿ = (1 + x)²ⁿ, koefisien xⁿ ruas kiri adalah ∑ₖ₌₀ⁿ C(n, k)C(n, n−k) = ∑ C(n, k)², sedangkan ruas kanan C(2n, n). Latihan: buktikan ∑ₖ₌₀ⁿ (−1)ᵏ C(n, k)C(n, n−k) = 0 untuk n ganjil dari (1−x)ⁿ(1+x)ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identitas binomial tunggal; identitas hypergeometrik lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penguasaan perkalian deret sebelum soal cerita terapan di Bab 15. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah mengganti tanda negatif saat menyamakan koefisien dari (1 − x)ⁿ(1 + x)ⁿ = (1 − x²)ⁿ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pembagian objek</h2></summary>
<p><strong>Catatan:</strong> Bab kelima belas mengubah beragam skenario nyata—buah, kursi, panitia, bola, dan anggaran—menjadi model OGF lengkap.</p>
  <details>
  <summary><h3>A. Pembagian objek identik ke dalam wadah berbeda</h3></summary>
  <p><strong>Catatan:</strong> Ini adalah arketipe paling murni dari pemilihan berulang dengan batas bawah dan atas pada tiap wadah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan masalah distribusi benda identik ke wadah berbeda dengan syarat kapasitas berbeda.</p>
  <h4>Poin bahasan</h4><p>Identifikasi benda identik (sebagai nilai n) vs wadah berbeda (sebagai faktor-faktor perkalian); kapasitas tiap wadah menjadi rentang eksponen lᵢ ≤ eᵢ ≤ uᵢ.</p>
  <h4>Definisi &amp; notasi</h4><p>Cacah distribusi = [xⁿ]∏ᵢ₌₁ᵐ (∑_{eᵢ=lᵢ}^{uᵢ} x^{eᵢ}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan mana yang berperan sebagai 'objek identik' dan mana 'wadah berbeda'; susun satu faktor untuk setiap wadah; kalikan dan cari [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Membagikan 10 permen identik kepada 3 anak sehingga anak pertama mendapat 1–4, kedua 2–5, ketiga minimal 1: geser M = 1+2+1 = 4 → sisa 6 dengan batas 0–3, 0–3, tanpa batas. G(x) = (1−x⁴)²/(1−x)³. [x⁶] = C(8,2) − 2·C(4,2) = 28 − 12 = 16 cara. Latihan: ubah menjadi 12 permen dengan batas maksimum tiap anak 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembagian objek identik ke wadah identik (partisi bilangan bulat).</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara utuh teknik Bab 8A–8C. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menukar peran antara jumlah wadah (m) dengan jumlah objek (n) saat menyusun faktor.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan paket buah dan menu dengan syarat variasi</h3></summary>
  <p><strong>Catatan:</strong> Syarat 'setiap jenis wajib terpilih minimal satu' atau 'jumlah buah A harus genap' mudah disisipkan langsung ke faktor masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal cerita pemilihan keranjang belanja, paket makanan, atau komposisi tim.</p>
  <h4>Poin bahasan</h4><p>Penerjemahan syarat kombinasi batas dan paritas sekaligus; uji satu konfigurasi valid sebagai cek awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika barang A wajib genap dan barang B minimal 2, faktor gabungan adalah (1/(1 − x²))·(x²/(1 − x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah daftar menu menjadi kategori independen; tulis syarat tiap kategori dalam bentuk faktor OGF; seragamkan penyebut sebelum mencari [xⁿ].</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih 8 kue dari 3 jenis (cokelat genap, keju minimal 1, stroberi 0–2): F(x) = [1/(1−x²)]·[x/(1−x)]·(1+x+x²). Dengan mengubah 1/(1−x) = (1+x)/(1−x²), diperoleh x(1+x)(1+x+x²)/(1−x²)² = x(1+2x+2x²+x³)/(1−x²)². Pembilang menjadi x + 2x² + 2x³ + x⁴; untuk memperoleh x⁸ dari perkalian dengan 1/(1−x²)² hanya suku berpangkat genap yang berkontribusi, yakni 2x²·[x⁶](1/(1−x²)²) + x⁴·[x⁴](1/(1−x²)²) = 2·C(4, 1) + 1·C(3, 1) = 8 + 3 = 11 cara. Latihan: uji dengan mendaftar semua (c, k, s) untuk total 6 kue.</p>
  <h4>Batas Cakupan</h4><p>Masalah optimasi harga termurah (linear programming) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8C dan Bab 8D dalam skenario nyata. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kecocokan paritas pembilang saat mengalikan dengan 1/(1−x²)².</p>
  </details>
  <details>
  <summary><h3>C. Masalah penjumlahan angka dadu dan perolehan poin</h3></summary>
  <p><strong>Catatan:</strong> Setiap dadu atau babak permainan menjadi satu faktor dengan eksponen sesuai angka pada setiap sisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak kombinasi hasil lemparan beberapa dadu standar maupun dadu khusus berangka ulang.</p>
  <h4>Poin bahasan</h4><p>Dadu standar 6 sisi: x+x²+x³+x⁴+x⁵+x⁶ = x(1−x⁶)/(1−x); dadu tak standar (angka kembar memakai koefisien lebih dari 1); perhitungan banyak cara meraih jumlah skor tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k dadu bersisi enam biasa, cacah hasil berjumlah S adalah [xˢ]xᵏ(1−x⁶)ᵏ/(1−x)ᵏ = [x^{S−k}](1−x⁶)ᵏ/(1−x)ᵏ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis faktor setiap dadu sesuai frekuensi angkanya; tarik x keluar dari setiap dadu standar untuk menggeser target menjadi S − k; ekspansi pembilang mod x^{S−k+1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga dadu standar berjumlah 11: target geser 11 − 3 = 8. Pembilang (1−x⁶)³ mod x⁹ = 1 − 3x⁶. Jadi [x⁸] = C(10, 2) − 3·C(4, 2) = 45 − 18 = 27 cara. Latihan: hitung banyak cara mendapatkan jumlah 12 dari tiga dadu standar.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung banyak cara (frekuensi); bukan distribusi peluang teoretis atau nilai harapan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan antara soal distribusi bola dan soal lemparan dadu. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi total S dengan banyak dadu k ketika menarik xᵏ keluar dari pembilang.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi anggaran dan pemecahan poin berdenominasi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Ketika harga barang berbeda-beda (misal 2 ribu, 3 ribu, 5 ribu), faktornya menjadi berbentuk loncat xʷ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model OGF untuk mengalokasikan anggaran diskrit n ke berbagai pos berbiaya tetap.</p>
  <h4>Poin bahasan</h4><p>Normalisasi satuan (misal bagi semua harga dengan FPB 1.000); faktor 1/(1−xʷ) bila tanpa batas kuota dan (1−x^{(u+1)w})/(1−xʷ) bila ada kuota.</p>
  <h4>Definisi &amp; notasi</h4><p>Pos berbiaya w satuan dengan kuota maksimal u memiliki faktor 1 + xʷ + x²ʷ + … + xᵘʷ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi anggaran dan seluruh harga barang dengan FPB satuan mata uang agar eksponen kecil; tuliskan faktor tiap pos; ekstrak [xⁿ] dengan pemotongan derajat atau pengelompokan.</p>
  <h4>Contoh &amp; latihan</h4><p>Anggaran 9 satuan untuk kupon bernilai 2 (tanpa batas) dan 3 (maksimal 2 lembar): F(x) = (1 + x³ + x⁶)/(1 − x²). Suku x⁹ dari pembilang: x³·x⁶ (1 cara) + x⁶·x³ (0) + 1·x⁹ (0) → tepat 1 cara (3+2+2+2). Latihan: hitung untuk anggaran 12 satuan.</p>
  <h4>Batas Cakupan</h4><p>Penanganan sistematis koin banyak denominasi secara menyeluruh didalami di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6C (faktor berbobot) langsung menuju kajian kasus Bab 18. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tidak membagi harga ribuan dengan FPB-nya sehingga terpaksa bekerja dengan pangkat raksasa x²⁰⁰⁰.</p>
  </details>
  <details>
  <summary><h3>E. Menulis ulang kendala ketidaksamaan (jumlah ≤ n) memakai variabel selisih</h3></summary>
  <p><strong>Catatan:</strong> Syarat 'paling banyak n objek dipilih' cukup diubah menjadi persamaan tepat '= n' dengan menambah satu wadah pembuang (slack variable).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah soal cerita berbentuk ketidaksamaan e₁ + … + eₖ ≤ n menjadi bentuk persamaan standar.</p>
  <h4>Poin bahasan</h4><p>Pengenalan variabel selisih s = n − (e₁ + … + eₖ) ≥ 0; faktor tambahan 1/(1 − x) untuk s; hubungan erat dengan jumlah parsial Bab 4C.</p>
  <h4>Definisi &amp; notasi</h4><p>Cacah solusi e₁ + … + eₖ ≤ n setara dengan cacah solusi e₁ + … + eₖ + s = n (s ≥ 0), yang berarti mengalikan OGF asli dengan 1/(1 − x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan satu faktor 1/(1 − x) ke produk OGF asal; lakukan ekstraksi [xⁿ] seperti biasa; cek apakah batas bawah tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah cara memilih paling banyak 5 buah dari 3 jenis (masing-masing minimal 1): e₁ + e₂ + e₃ ≤ 5 dengan eᵢ ≥ 1 → e₁ + e₂ + e₃ + s = 5 → geser 5 − 3 = 2 dengan k = 4 variabel (3 jenis + s). Hasil: C(2+4−1, 3) = C(5, 3) = 10 cara. Cek: tepat 3 (1), tepat 4 (3), tepat 5 (6) → 1+3+6=10. Latihan: cari untuk paling banyak 7 buah dengan batas eᵢ ≤ 3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pertidaksamaan linear satu sisi berjumlah kurang dari atau sama dengan n.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali prinsip jumlah parsial Bab 4C secara intuitif. Rujukan: Rosen (2019), Seksi 8.4; Brualdi (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan 1/(1 − x) dua kali atau lupa menghitung variabel s dalam nilai k.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir koefisien besar</h2></summary>
<p><strong>Catatan:</strong> Bab keenam belas mengenalkan intuisi asimtotik dasar: suku mana yang mendominasi pertumbuhan aₙ saat n membesar menuju ratusan atau ribuan.</p>
  <details>
  <summary><h3>A. Akar dominan pada fungsi pembangkit rasional</h3></summary>
  <p><strong>Catatan:</strong> Di antara beberapa suku Aᵢrᵢⁿ, suku dengan nilai mutlak basis |rᵢ| paling besar akan menelan seluruh suku lainnya saat n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju pertumbuhan eksponensial dominan dari OGF berbentuk rasional melalui letak kutub terdekat ke nol.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara rasio r terbesar dan titik singular x = 1/r yang paling dekat ke asal; arti asimtotik aₙ ~ A·rⁿ (rasio aₙ/(A·rⁿ) → 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G(x) = ∑ Aᵢ/(1 − rᵢx) dan |r₁| lebih besar dari |rᵢ| untuk semua i ≥ 2 serta A₁ ≠ 0, maka aₙ ~ A₁ r₁ⁿ saat n → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan penyebut Q(x); cari semua akar x₀ sehingga Q(x₀) = 0; pilih akar dengan |x₀| paling kecil; rasio dominannya ialah r₁ = 1/x₀; hitung konstanta dominan A₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada barisan Fibonacci Fₙ = (φⁿ − ψⁿ)/√5 dengan φ ≈ 1,618 dan |ψ| ≈ 0,618, rasio φ jauh mendominasi sehingga Fₙ ~ φⁿ/√5. Untuk n = 10, φ¹⁰/√5 ≈ 55,0036 dibandingkan F₁₀ = 55. Latihan: tentukan taksiran dominan untuk aₙ = 3·5ⁿ − 100·2ⁿ + 7.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan analisis kompleks lanjutan (teorema Darboux, lingkaran Cauchy, metode titik pelana) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti solusi eksplisit Bab 9B–9C dengan pemahaman perilaku jangka panjang. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih akar penyebut terbesar |x₀| padahal yang tumbuh paling cepat adalah kebalikannya r = 1/x₀ terbesar.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir akar rangkap dominan dengan faktor polinomial nᵐ⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Jika akar dominan memiliki multiplisitas m, pertumbuhan tidak sekadar rⁿ tetapi diperkuat oleh faktor pangkat nᵐ⁻¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan suku dominan dari OGF rasional yang memiliki faktor penyebut rangkap (1 − rx)ᵐ.</p>
  <h4>Poin bahasan</h4><p>Dominasi suku C(n + m − 1, m − 1) ~ nᵐ⁻¹/(m − 1)!; perbandingan kekuatan antara nᵐ·r₁ⁿ dan r₂ⁿ ketika |r₁| lebih besar dari |r₂|.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku utama dari B/(1 − rx)ᵐ adalah B · (nᵐ⁻¹ / (m − 1)!) · rⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi multiplisitas tertinggi m pada rasio dominan r; hitung konstanta koefisien B untuk pangkat tertinggi m (tutup (1 − rx)ᵐ dan substitusi x = 1/r); gabungkan ke rumus taksiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(x) = (1 + x)/((1 − 3x)²(1 − 2x)), rasio dominan r = 3 bermultiplisitas 2. Konstanta B = (1 + 1/3)/(1 − 2/3) = (4/3)/(1/3) = 4. Jadi aₙ ~ 4·n·3ⁿ. Latihan: tentukan taksiran asimtotik untuk 1/((1 − 2x)³(1 − x)).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kutub dominan tunggal real positif; kasus dua kutub kompleks berkonjugasi menghasilkan osilasi yang dibahas singkat di Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung ekspansi binomial negatif Bab 7D dan pecahan parsial Bab 10B. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku berderajat rendah A/(1 − rx) sama kuatnya dengan B/(1 − rx)² saat n besar.</p>
  </details>
  <details>
  <summary><h3>C. Kasus dua kutub sama kuat (osilasi atau pembatalan)</h3></summary>
  <p><strong>Catatan:</strong> Jika ada dua rasio sama besar seperti r dan −r, keduanya bergabung dan bisa saling meniadakan pada indeks tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi di mana suku dominan tidak tunggal sehingga memerlukan penjumlahan dua suku utama.</p>
  <h4>Poin bahasan</h4><p>Contoh G(x) = 1/(1 − 4x²) menghasilkan kutub r₁ = 2 dan r₂ = −2; perilaku genap-ganjil 2ⁿ + (−2)ⁿ = 0 pada n ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika beberapa kutub memiliki nilai mutlak minimum yang sama, taksiran utama adalah jumlah seluruh suku kontribusi kutub-kutub tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai mutlak seluruh kutub penyebut; kumpulkan semua kutub yang berjarak sama terdekat ke 0; jumlahkan suku dominan dari masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari G(x) = 1/(1 − 4x²) + 1/(1 − x), rasio dominan adalah ±2: aₙ ~ (1/2)(2ⁿ + (−2)ⁿ), yang bernilai 2ⁿ untuk n genap dan 0 (sehingga suku kedua 1 muncul!) untuk n ganjil. Latihan: jelaskan perilaku asimtotik aₙ untuk G(x) = (1 + 2x)/(1 − 9x²).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus osilasi sudut fase bilangan kompleks untuk akar kuadrat tak terfaktorisasi.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir terhadap hasil saringan genap-ganjil Bab 4E. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis notasi ~ pada indeks di mana suku dominan berjumlah tepat nol.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan taksiran dengan nilai eksak secara numerik</h3></summary>
  <p><strong>Catatan:</strong> Menguji galat relatif |eksak − taksiran|/eksak membantu membangun kepekaan seberapa cepat konvergensi terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat absolut dan galat relatif taksiran asimtotik pada n = 5, 10, dan 20.</p>
  <h4>Poin bahasan</h4><p>Konsep galat relatif menuju nol meskipun galat absolut kadang tetap ada atau membesar; pengaruh rasio |r₂/r₁| terhadap kecepatan konvergensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif = |aₙ − âₙ| / |aₙ|; semakin kecil rasio |r₂/r₁|, semakin cepat taksiran âₙ akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai eksak aₙ dan taksiran âₙ untuk beberapa nilai n bertingkat; hitung selisih lalu bagi dengan |aₙ| dalam persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aₙ = 3·5ⁿ − 2ⁿ dengan taksiran âₙ = 3·5ⁿ: untuk n = 2, eksak 71, taksiran 75 (galat relatif 5,6%); untuk n = 5, eksak 9343, taksiran 9375 (galat relatif 0,34%). Latihan: buat tabel galat untuk Fₙ dibandingkan φⁿ/√5 pada n = 3, 6, 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi asimtotik bertingkat (deret Poincaré) untuk mengecilkan galat orde kedua.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan diskrit dengan literasi numerik praktis. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira taksiran akurat berarti selisih |aₙ − âₙ| harus mendekati nol.</p>
  </details>
  <details>
  <summary><h3>E. Membaca skala pertumbuhan kombinatorial pada jumlah koin dan langkah</h3></summary>
  <p><strong>Catatan:</strong> Dalam banyak masalah nyata, pertanyaan pentingnya bukan angka eksak 30 digit, melainkan 'tumbuh secepat apa bila n digandakan?'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan makna laju pertumbuhan rⁿ dan nᵏ dalam konteks penghitungan diskrit dan kompleksitas algoritma sederhana.</p>
  <h4>Poin bahasan</h4><p>Dampak menaikkan n sebesar 1 terhadap perkalian faktor r; perbedaan tajam antara pertumbuhan polinomial (penukaran uang) dan eksponensial (string/tangga).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk penukaran uang memakai koin {1, 2, …, d} tanpa batas, kutub dominan semuanya bernilai x = 1 dengan multiplisitas d sehingga aₙ tumbuh polinomial ~ c·nᵈ⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah akar dominan bernilai |x₀| = 1 (pertumbuhan polinomial) atau |x₀| kurang dari 1 (pertumbuhan eksponensial); gunakan hasil tersebut untuk membandingkan dua skenario.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacah cara menaiki tangga dengan langkah 1 atau 2 tumbuh eksponensial ~ φⁿ/√5 (bertambah ~62% tiap 1 anak tangga), sedangkan cacah cara menukar uang n rupiah memakai koin 1, 2, 5 tumbuh kuadratik ~ n²/20. Latihan: bandingkan laju pertumbuhan pada n = 100.</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas asimtotik lengkap (notasi Big-O algoritma graf/sorting) menjadi ranah cabang Struktur Data &amp; Algoritma.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju kajian kasus penukaran uang di Bab 18. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua masalah penghitungan dengan OGF pasti tumbuh eksponensial.</p>
  </details>
  <details>
  <summary><h3>F. Batas penggunaan metode kutub rasional</h3></summary>
  <p><strong>Catatan:</strong> Taksiran rasional bekerja hebat untuk pecahan P(x)/Q(x), tetapi harus hati-hati bila muncul akar kuadrat atau logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan taksiran kutub rasional berlaku langsung dan kapan diperlukan teori lanjutan.</p>
  <h4>Poin bahasan</h4><p>Syarat keberlakuan: G(x) rasional dan kutub dominan teridentifikasi; catatan singkat perilaku berbeda pada bilangan Catalan (4ⁿ / (√π n³/²)) karena adanya titik cabang akar.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode bab ini berlaku mutlak bagi seluruh fungsi pembangkit rasional P(x)/Q(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa struktur G(x): jika rasional, lanjutkan dengan langkah Bab 16A–16C; jika memuat √(1−4x) atau ln(1−x), tandai perlunya teori singularitas lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>OGF bilangan Catalan C(x) = (1 − √(1 − 4x))/(2x) memiliki kutub cabang di x = 1/4 yang memberi faktor 4ⁿ disertai pembagi n³/², bukan pengali nᵏ positif seperti kutub rasional. Latihan: identifikasi dari lima OGF mana yang bisa langsung ditaksir dengan metode rasional.</p>
  <h4>Batas Cakupan</h4><p>Teorema transfer Flajolet-Odlyzko tidak dibahas secara teknis di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas kejujuran analitik sebelum menuju gabungan rekursi dan OGF di Bab 17. Rujukan: Wilf (2006), Bab 2; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus polinomial kutub rangkap pada ekspresi yang mengandung akar kuadrat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan rekursi dan fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh belas memadukan pemodelan kombinatorial rekursif dengan kekuatan aljabar fungsi pembangkit pada masalah yang lebih kaya.</p>
  <details>
  <summary><h3>A. Dari masalah ubin dan string menuju rekursi lalu OGF</h3></summary>
  <p><strong>Catatan:</strong> Banyak masalah cacah dimulai dengan membedah kasus ujung terakhir untuk melahirkan relasi rekursi sebelum diubah ke OGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah penutupan ubin (tiling) dan string terlarang lewat alur cerita → rekursi → OGF → rumus.</p>
  <h4>Poin bahasan</h4><p>Dekonstruksi papan 1×n dari ubin paling kanan; contoh ubin 1×1 dan 1×2 (Fibonacci); variasi dengan ubin berwarna.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika papan 1×n ditutup ubin 1×1 (a warna) dan 1×2 (b warna), maka tₙ = a·tₙ₋₁ + b·tₙ₋₂ dengan T(x) = 1/(1 − ax − bx²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan t₀ = 1 (papan kosong); periksa kasus ubin ujung terakhir untuk menurunkan rekursi; konversi langsung ke T(x); ekstrak [xⁿ] bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan 1×n ditutup ubin 1×1 merah/biru (2 warna) dan 1×2 hijau (1 warna): tₙ = 2tₙ₋₁ + tₙ₋₂ (t₀=1, t₁=2) memberi T(x) = 1/(1 − 2x − x²). Cek t₂ = 5, t₃ = 12. Latihan: bangun OGF untuk papan 1×n dengan ubin 1×1 dan 1×3.</p>
  <h4>Batas Cakupan</h4><p>Masalah ubin dua dimensi lebar ≥ 3 (seperti papan 3×n) diselesaikan lewat sistem rekursi majemuk yang cukup dicontohkan ringan pada Bab 17B.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 9 dengan intuisi kombinatorial Bab 6. Rujukan: Wilf (2006), Bab 1; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menetapkan t₀ = 0 alih-alih t₀ = 1 sehingga seluruh ekspresi kehilangan suku konstan.</p>
  </details>
  <details>
  <summary><h3>B. Sistem dua rekursi terikat dan eliminasi OGF</h3></summary>
  <p><strong>Catatan:</strong> Ketika dua barisan aₙ dan bₙ saling bergantung, mengubah keduanya menjadi A(x) dan B(x) mengubah masalah menjadi sistem dua persamaan linear biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pasangan rekursi simultan dengan metode substitusi/eliminasi pada domain OGF.</p>
  <h4>Poin bahasan</h4><p>Pembentukan dua persamaan aljabar dalam A(x) dan B(x); eliminasi satu variabel untuk mengisolasi A(x); pembacaan hasil eksplisit aₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem linear aₙ = p·aₙ₋₁ + q·bₙ₋₁ dan bₙ = r·aₙ₋₁ + s·bₙ₋₁ berubah menjadi sistem 2×2 atas ℝ(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah tiap persamaan rekursi menjadi bentuk OGF masing-masing; susun sebagai persamaan linear A(x) dan B(x); selesaikan dengan eliminasi atau aturan Cramer; ekstrak [xⁿ]A(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Misal aₙ = aₙ₋₁ + bₙ₋₁ dan bₙ = aₙ₋₁ (n ≥ 1) dengan a₀ = 1, b₀ = 0. Maka A − 1 = xA + xB dan B = xA. Substitusi: A(1 − x − x²) = 1 → A(x) = 1/(1 − x − x²) = ∑ F_{n+1}xⁿ. Latihan: selesaikan aₙ = 2aₙ₋₁ + bₙ₋₁, bₙ = aₙ₋₁ + 2bₙ₋₁ dengan a₀ = 1, b₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagonalisasi matriks nilai eigen secara umum (bagian dari Aljabar Linear).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa aljabar linear sederhana atas OGF langsung menyelesaikan sistem rekursi. Rujukan: Wilf (2006), Bab 1; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi kondisi awal a₀ atau b₀ saat mengonversi kedua persamaan secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Rekursi konvolusi menuju persamaan kuadrat OGF</h3></summary>
  <p><strong>Catatan:</strong> Jika rekursi memuat perkalian aₖ·a_{n−1−k}, penjumlahan terhadap xⁿ otomatis berubah menjadi kuadrat G(x)².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola konvolusi diri sendiri pada relasi rekursi dan mengubahnya menjadi persamaan kuadrat dalam G(x).</p>
  <h4>Poin bahasan</h4><p>Asal-usul persamaan Catalan cₙ₊₁ = ∑ cₖcₙ₋ₖ; konversi menjadi C(x) − 1 = xC(x)²; pemilihan tanda akar negatif agar C(0) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari C(x) − 1 = xC(x)², rumus kuadrat memberi C(x) = (1 ± √(1 − 4x))/(2x); dipilih tanda (−) agar limit saat x → 0 bernilai 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bentuk sigma konvolusi; ganti dengan x·G(x)²; kumpulkan dalam bentuk ax·G² + b·G + c = 0; gunakan rumus kuadrat; uji tanda dengan syarat G(0) = a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek pilihan tanda pada x = 0: pembilang (1 − √(1 − 4x)) = 1 − (1 − 2x − 2x² − …) = 2x + 2x² + …, dibagi 2x memberi 1 + x + 2x² + … (cocok dengan c₀=1, c₁=1, c₂=2). Latihan: terapkan metode ini untuk tₙ = ∑ tₖtₙ₋ₖ₋₁ dengan t₀ = 2.</p>
  <h4>Batas Cakupan</h4><p>Ekstraksi umum [xⁿ]√(1 − 4x) lewat binomial pecahan hanya disebut sebagai hasil akhir tanpa pembuktian panjang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perkenalan barisan Catalan dari Bab 11D. Rujukan: Wilf (2006), Bab 1; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih tanda (+) pada rumus kuadrat sehingga muncul kutub x⁻¹ yang melanggar bentuk deret pangkat formal.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan identitas jumlah barisan dengan menumpuk rekursi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rekursi barisan dengan faktor 1/(1 − x) menghasilkan pembuktian rapi bagi rumus jumlah kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan OGF untuk menghitung jumlah parsial barisan rekursif seperti ∑ₖ₌₀ⁿ Fₖ = Fₙ₊₂ − 1.</p>
  <h4>Poin bahasan</h4><p>Hubungan S(x) = F(x)/(1 − x); manipulasi aljabar pembilang agar memisahkan F(x)/x² dan 1/(1 − x); verifikasi pada n = 0 sampai 5.</p>
  <h4>Definisi &amp; notasi</h4><p>∑ₖ₌₀ⁿ Fₖ = Fₙ₊₂ − 1 dibuktikan dari F(x)/(1 − x) = (F(x) − x)/x² − 1/(1 − x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis S(x) = G(x)/(1 − x); uji apakah selisih antara S(x) dan versi pergeseran G(x) menyisakan pecahan sederhana; terjemahkan kembali ke bentuk n.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek untuk Fibonacci: n = 4 memberi F₀+F₁+F₂+F₃+F₄ = 0+1+1+2+3 = 7, dan F₆ − 1 = 8 − 1 = 7. Latihan: gunakan metode OGF untuk menemukan rumus jumlah parsial suku ganjil F₁ + F₃ + … + F_{2n−1}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian dengan matriks Fibonacci Q = [[1,1],[1,0]].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4C (jumlah parsial) dengan Bab 9C (Fibonacci). Rujukan: Wilf (2006), Bab 1; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa konstanta offset −1 yang berasal dari suku 1/(1 − x).</p>
  </details>
  <details>
  <summary><h3>E. Mengevaluasi ulang keabsahan hasil gabungan terhadap batas kombinatorial</h3></summary>
  <p><strong>Catatan:</strong> Setiap kali rekursi dan OGF dipadukan, verifikasi balik ke cerita awal menjaga konsistensi logika pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji silang tiga arah antara deskripsi cerita, persamaan rekursi, dan ekspansi OGF.</p>
  <h4>Poin bahasan</h4><p>Uji n = 0, 1, 2, 3 pada cerita langsung; uji rumus rekursi; uji koefisien hasil ekspansi OGF; rekonsiliasi jika muncul satu saja perbedaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga representasi (cerita, rekursi, koefisien OGF) wajib menghasilkan barisan identik pada setiap nilai uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel mini 4 baris (n = 0..3) dengan kolom 'Hitung Cerita', 'Rekursi', dan 'OGF'; tandai cocok hanya bila ketiga kolom bernilai persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada masalah papan 1×n ubin 1×1 dan 1×2: cerita n=0→1, n=1→1, n=2→2, n=3→3; rekursi identik; ekspansi 1/(1−x−x²) = 1+x+2x²+3x³+…. Ketiganya seragam. Latihan: buat tabel verifikasi serupa untuk soal string biner tanpa '00'.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi hingga n = 4 cukup untuk menangkap kesalahan model; pembuktian absolut tetap bertumpu pada derivasi aljabar.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan ketelitian akhir sebelum mengeksekusi studi kasus puncak Bab 18. Rujukan: Wilf (2006), Bab 1; Graham, Knuth &amp; Patashnik (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan OGF dengan rekursi tanpa mengecek apakah rekursi sendiri sudah sesuai cerita.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus penukaran uang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup membedah masalah klasik penukaran uang (coin change) secara tuntas dari model OGF, reduksi bertahap, dekomposisi kuasi-polinomial, hingga verifikasi.</p>
  <details>
  <summary><h3>A. Merumuskan OGF penukaran uang dengan koin tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Setiap pecahan koin d menyumbangkan satu faktor geometri 1/(1 − xᵈ) di mana pangkatnya melambangkan total nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi pembangkit resmi untuk cacah cara menukar nominal n dengan himpunan pecahan koin tertentu.</p>
  <h4>Poin bahasan</h4><p>Koin tidak membedakan urutan pengambilan (misal 1+2 sama dengan 2+1); peran stok tak terbatas; normalisasi FPB bila seluruh pecahan kelipatan 100 atau 500.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pecahan koin D = {d₁, d₂, …, dₖ} tanpa batas stok, C(x) = ∏ᵢ₌₁ᵏ 1/(1 − x^{dᵢ}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi nominal target dan seluruh pecahan dengan FPB-nya agar eksponen sesederhana mungkin; bentuk satu faktor 1/(1 − xᵈ) per jenis koin; kalikan semua faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk koin Indonesia {Rp100, Rp200, Rp500}, bagi semua dengan 100 sehingga D = {1, 2, 5} dan C(x) = 1/((1−x)(1−x²)(1−x⁵)). Menukar Rp1.000 setara mencari [x¹⁰]C(x). Latihan: susun OGF untuk pecahan {1, 5, 10, 25}.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menukar uang yang membedakan urutan pemberian (misal 1+2 berbeda dari 2+1) merupakan komposisi, bukan masalah koin biasa.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali Bab 6C (faktor berbobot) dan Bab 15D (distribusi anggaran). Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penukaran koin dengan mengasumsikan urutan penting memakai rekursi cₙ = cₙ₋₁ + cₙ₋₂ + cₙ₋₅ (ini justru menghitung komposisi terurut!).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung penukaran nominal kecil dengan pembaruan bertahap (tabel DP-OGF)</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan satu faktor 1/(1 − xᵈ) berarti memperbarui tabel koefisien menggunakan c_baru[i] = c_lama[i] + c_baru[i − d].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak koefisien [xⁿ]C(x) secara super cepat dan bebas salah hitung memakai tabel baris demi baris.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian aljabar (1 − xᵈ)C_baru = C_lama dengan relasi c_baru[i] = c_lama[i] + c_baru[i − d]; peran tabel sebagai simulasi perkalian deret berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menambah koin bernilai d: c_baru[i] = c_lama[i] jika i kurang dari d, dan c_baru[i] = c_lama[i] + c_baru[i − d] jika i ≥ d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari baris awal [1, 0, 0, …, 0] (panjang n + 1); untuk tiap koin d, perbarui array dari kiri ke kanan dengan menambahkan nilai d posisi di kirinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = {1, 2, 5} hingga n = 10: setelah d=1 → [1,1,1,1,1,1,1,1,1,1,1]; setelah d=2 → [1,1,2,2,3,3,4,4,5,5,6]; setelah d=5 → [1,1,2,2,3,4,5,6,7,8,10]. Jadi [x¹⁰] = 10 cara menukar Rp1.000! Latihan: perluas tabel hingga n = 12 dan daftarkan seluruh 10 cara untuk n = 10.</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk n menengah; pemrograman komputer untuk n raksasa menjadi bahasan mata kuliah Algoritma.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konkret arti aljabar 1/(1 − xᵈ) dengan prosedur pengisian tabel yang anti-salah. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui array dari kanan ke kiri (yang hanya cocok untuk stok koin 1 buah) bukannya dari kiri ke kanan.</p>
  </details>
  <details>
  <summary><h3>C. Rumus tertutup untuk koin {1, 2} dan koin {1, 2, 5}</h3></summary>
  <p><strong>Catatan:</strong> Dengan sedikit aljabar pecahan parsial atau pembagian pola modulo KPK, kita memperoleh rumus satu baris yang berlaku untuk n berapapun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup langsung untuk kasus koin dua pecahan {1, 2} dan mengenali pola kuasi-polinomial {1, 2, 5}.</p>
  <h4>Poin bahasan</h4><p>Untuk {1, 2}: cₙ = ⌊n/2⌋ + 1; untuk {1, 2, 5}: perilaku periodik modulo 10 akibat penyebut (1−x)(1−x²)(1−x⁵); bentuk pembulatan terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = {1, 2}: [xⁿ](1/((1−x)(1−x²))) = ⌊n/2⌋ + 1. Untuk D = {1, 2, 5}: rumus asimtotik utama ~ (n + 4)²/20 + koreksi periodik kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada {1, 2}, ubah 1/(1−x) menjadi (1+x)/(1−x²) sehingga diperoleh (1+x)/(1−x²)², lalu pisahkan n genap dan ganjil. Untuk {1, 2, 5}, kelompokkan berdasarkan sisa n mod 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji rumus {1, 2}: n = 7 memberi ⌊7/2⌋ + 1 = 4 (yakni 7×1, 5×1+1×2, 3×1+2×2, 1×1+3×2). Cek {1, 2, 5} untuk n = 10: (10+4)²/20 = 196/20 = 9,8 → dibulatkan 10 cara. Latihan: turunkan rumus eksak untuk D = {1, 3}.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh rumus kuasi-polinomial untuk 4+ pecahan besar seperti {1, 5, 10, 25, 50} tidak diwajibkan secara manual.</p>
  <h4>Keterkaitan</h4><p>Memadukan teknik Bab 8E, Bab 10, dan pemahaman laju pertumbuhan Bab 16E. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengasumsikan rumus tertutup koin hanya berupa satu polinomial tunggal tanpa komponen pembulatan atau sisa modulo.</p>
  </details>
  <details>
  <summary><h3>D. Variasi stok koin terbatas dan syarat minimal tiap pecahan</h3></summary>
  <p><strong>Catatan:</strong> Ketika laci kasir hanya punya 3 keping koin 200-an, faktornya otomatis memendek menjadi (1 − x⁸)/(1 − x²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan model penukaran uang untuk kondisi stok koin terbatas maupun syarat wajib memakai koin tertentu.</p>
  <h4>Poin bahasan</h4><p>Penerapan faktor hingga (1 − x^{(u+1)d})/(1 − xᵈ); faktor batas bawah x^{ld}/(1 − xᵈ); pembaruan tabel dari kanan ke kiri khusus untuk stok 1 keping.</p>
  <h4>Definisi &amp; notasi</h4><p>Koin bernilai d dengan stok minimal l dan maksimal u memiliki faktor x^{ld}(1 − x^{(u−l+1)d})/(1 − xᵈ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik semua nominal minimal ke depan untuk mengurangi target n; terapkan pembatasan atas pada tiap jenis koin; hitung sisa koefisien memakai ekspansi atau tabel berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar n = 10 dengan koin 1 (tanpa batas), koin 2 (maks 2 keping: 1+x²+x⁴), koin 5 (wajib tepat 1 keping: x⁵). Geser target: 10 − 5 = 5, lalu hitung [x⁵]((1+x²+x⁴)/(1−x)) = 1 + 1 + 1 = 3 cara. Latihan: cari banyak cara menukar n = 10 jika stok koin 1 maks 4, koin 2 maks 3, koin 5 maks 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi meminimalkan banyak keping koin (greedy atau coin-change minimum).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 8C (batas bawah-atas) ke dalam kasus penukaran uang. Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi nominal target saat menetapkan koin tertentu wajib dipakai minimal satu keping.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis penutup: kerangka kerja menyeluruh dari soal ke jawaban terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Seluruh isi Buku 16 bermuara pada satu kebiasaan berpikir runtut yang dapat diterapkan pada sembarang masalah penghitungan diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alur kerja utuh dari identifikasi masalah, pemodelan OGF, penyederhanaan, ekstraksi koefisien, hingga verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa lima tahap (model → normalisasi → sederhanakan → ekstrak → verifikasi tiga lapis); refleksi keterkaitan dengan Buku 14, Buku 15, dan cabang lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur produksi solusi OGF: (1) pastikan urutan tak diperhatikan, (2) bangun faktor independen, (3) normalisasi/sederhanakan bentuk tertutup, (4) ekstrak [xⁿ], (5) verifikasi n kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan lima tahap tersebut secara berurutan pada setiap masalah baru tanpa melompati tahap 1 (cek urutan) dan tahap 5 (uji n kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek mini penutup: tentukan banyak cara menukar uang Rp2.000 dengan koin {Rp100, Rp200, Rp500, Rp1.000} tanpa batas (D = {1, 2, 5, 10}, target n = 20) dengan tabel bertahap, lalu konfirmasi ulang memakai pembagian kasus jumlah koin 10 (0, 1, atau 2 keping). Latihan: uji pemahaman lintas bab dengan membuat 1 soal cerita orisinal berbatas bawah-atas dan paritas beserta kunci verifikasinya.</p>
  <h4>Batas Cakupan</h4><p>Penutup cakupan Matematika Diskrit — Rumpun 03 (Rekursi dan Fungsi Pembangkit); teori graf dasar dilanjutkan pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menutup secara resmi Buku 16 sekaligus menyiapkan transisi mulus menuju Rumpun 04: Teori Graf Dasar (Buku 17). Rujukan: Graham, Knuth &amp; Patashnik (1994), Bab 7; Bender &amp; Williamson (2010), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa OGF hanyalah alat bantu berpikir; tanpa pemahaman definisi variabel dan batas masalah, manipulasi aljabar sesempurna apa pun dapat menjawab pertanyaan yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Bender, E. A., &amp; Williamson, S. G. (2010). <em>Foundations of Combinatorics with Applications</em>. University of California, San Diego, Bab 10 (Ordinary Generating Functions).</li>
  <li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (Ed. 5). Pearson, Bab 7 (Generating Functions and Their Applications).</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (Ed. 2). Addison-Wesley, Bab 7 (Generating Functions).</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (Ed. 8). McGraw-Hill Education, Seksi 8.4 (Generating Functions).</li>
  <li>Wilf, H. S. (2006). <em>generatingfunctionology</em> (Ed. 3). A K Peters / CRC Press, Bab 1–2 (Introductory Ideas and Examples; Series).</li>
</ul>
</details>
