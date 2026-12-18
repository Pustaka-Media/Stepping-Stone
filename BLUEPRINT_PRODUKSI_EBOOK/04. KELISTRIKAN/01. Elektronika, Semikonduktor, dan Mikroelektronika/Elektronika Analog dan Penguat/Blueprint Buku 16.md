<h1>Penguat RF Low Noise (LNA) dan Mixer</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> LNA gain 20-30 dB; noise figure kurang dari 1 dB; impedance matching 50 ohm; mixer untuk frequency conversion. TIDAK membahas antena (di cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal).</p>

<p><em>Identitas Kurikulum:</em> Bidang 04. KELISTRIKAN, Cabang Elektronika, Semikonduktor, dan Mikroelektronika, Rumpun Elektronika Analog dan Penguat. Struktur: 21 bab, 109 subbab.</p>

<ul>
<li>Bab 1: Peta Rantai Penerima RF, Spesifikasi LNA, dan Peran Mixer (5 subbab)</li>
<li>Bab 2: Representasi Dua-Port dan S-Parameter pada Impedansi 50 Ohm (5 subbab)</li>
<li>Bab 3: Smith Chart: Refleksi, Impedansi, dan Admitansi dalam Desain RF (5 subbab)</li>
<li>Bab 4: Jaringan Pencocokan Impedansi: L-Section, Pi, T, dan Stub (6 subbab)</li>
<li>Bab 5: Analisis Kestabilan Penguat RF: Faktor K Rollett dan Parameter Mu (5 subbab)</li>
<li>Bab 6: Penguatan Daya RF: GT, Gp, Ga, dan Lingkaran Penguatan (5 subbab)</li>
<li>Bab 7: Parameter Derau Dua-Port, Friis, dan Lingkaran Noise Figure (5 subbab)</li>
<li>Bab 8: LNA Pita Sempit Berbasis Degenerasi Sumber Induktif (5 subbab)</li>
<li>Bab 9: Topologi LNA Pita Lebar: Resistive Feedback, Common-Gate, dan Noise-Cancelling (6 subbab)</li>
<li>Bab 10: Jaringan Bias DC, RF Choke, dan Isolasi Catu Daya LNA (5 subbab)</li>
<li>Bab 11: Linearitas RF: P1dB, IIP3, IIP2, dan Rentang Dinamik SFDR (5 subbab)</li>
<li>Bab 12: Pencocokan Simultan untuk NF Rendah, Gain 20–30 dB, dan Return Loss (5 subbab)</li>
<li>Bab 13: Prinsip Dasar Mixer dan Konversi Frekuensi Heterodin (5 subbab)</li>
<li>Bab 14: Mixer Dioda Schottky: Single-Ended, Single-Balanced, dan Double-Balanced (6 subbab)</li>
<li>Bab 15: Mixer Pasif CMOS Berbasis Sakelar dan Arsitektur Current-Driven (5 subbab)</li>
<li>Bab 16: Mixer Aktif Sel Gilbert: Topologi, Penguatan Konversi, dan Noise Figure (6 subbab)</li>
<li>Bab 17: Isolasi Port LO–RF, LO–IF, RF–IF, dan Analisis Spurious Mixer (5 subbab)</li>
<li>Bab 18: Mixer Penolak Citra: Arsitektur Hartley dan Weaver (5 subbab)</li>
<li>Bab 19: Mixer Upconversion dan Persyaratan Driver Local Oscillator (LO) (5 subbab)</li>
<li>Bab 20: Integrasi Kaskade LNA–Mixer, Tata Letak PCB RF, dan Proteksi ESD (5 subbab)</li>
<li>Bab 21: Verifikasi Laboratorium: VNA, Pengukuran NF Y-Factor, dan Uji Two-Tone (5 subbab)</li>
</ul>


<details>
<summary><h2>Bab 1: Peta Rantai Penerima RF, Spesifikasi LNA, dan Peran Mixer</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan fungsi blok penerima RF sebelum pembahasan rancangan LNA dan mixer secara lebih terperinci. Fokusnya ialah antarmuka sistem 50 ohm, sasaran penguatan LNA 20–30 dB dan noise figure kurang dari 1 dB, serta konversi frekuensi oleh mixer; antena tidak dibahas.</p>

<details>
<summary><h3>A. Susunan dan Fungsi Blok Penerima RF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi urutan blok penerima RF dan menjelaskan fungsi LNA serta mixer dalam aliran sinyal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jalur sinyal dari masukan RF 50 ohm menuju keluaran frekuensi antara (IF) atau tahap berikutnya.</li>
<li>Fungsi LNA untuk memperkuat sinyal lemah dengan tambahan derau yang rendah.</li>
<li>Fungsi mixer untuk menggeser frekuensi sinyal melalui pencampuran dengan sinyal osilator lokal (LO).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{RF}}$ adalah frekuensi masukan RF, $f_{\mathrm{LO}}$ frekuensi osilator lokal, dan $f_{\mathrm{IF}}$ frekuensi antara; ketiganya dinyatakan dalam hertz (Hz). Penguatan daya $G$ dinyatakan sebagai rasio tanpa satuan atau dalam desibel (dB). Sumber: Razavi (2012), Bab 1; Lee (2004), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambarkan urutan blok sebagai masukan RF 50 ohm → LNA → mixer → keluaran IF. Tandai sinyal LO sebagai masukan terpisah ke mixer. Untuk setiap blok dengan penguatan daya $G_i$, ubah ke desibel menggunakan $G_{i,\mathrm{dB}}=10\log_{10}(G_i)$; jumlahkan nilai dB untuk memperoleh penguatan kaskade, dengan asumsi kondisi impedansi dan titik referensi pengukuran konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LNA memiliki penguatan 25 dB dan mixer memiliki konversi rugi 7 dB, penguatan bersih kedua blok adalah $25-7=18$ dB. Latihan: buat diagram tiga blok yang menunjukkan masukan RF, LNA, mixer, masukan LO, dan keluaran IF; cantumkan fungsi setiap blok.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas susunan blok penerima dan aliran sinyal, bukan rancangan antena, pemilihan kanal, demodulasi, atau implementasi lengkap transceiver.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi peta bagi spesifikasi LNA pada Subbab 1B, pencocokan impedansi pada Subbab 1C, dan konversi frekuensi pada Subbab 1D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap mixer selalu memberikan penguatan daya positif; mixer pasif lazimnya memiliki rugi konversi. Kesalahan lain ialah mengabaikan port LO saat menggambarkan jalur sinyal.</p>
</details>

<details>
<summary><h3>B. Sasaran Penguatan dan Noise Figure LNA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi apakah nilai penguatan dan noise figure suatu LNA memenuhi sasaran desain bab ini.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna penguatan daya LNA sebesar 20–30 dB pada kondisi pengukuran yang ditentukan.</li>
<li>Noise figure sebagai ukuran degradasi rasio sinyal terhadap derau.</li>
<li>Pengaruh kinerja tahap pertama terhadap kualitas derau kaskade penerima.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Noise factor $F$ adalah rasio signal-to-noise ratio (SNR) masukan terhadap SNR keluaran, tanpa satuan; noise figure $NF=10\log_{10}(F)$ dinyatakan dalam dB. Penguatan daya LNA $G_1$ dinyatakan sebagai rasio atau dB. Sasaran bab ini adalah penguatan 20–30 dB dan $NF$ kurang dari 1 dB. Sumber: Razavi (2012), Bab 2; Lee (2004), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi nilai noise figure dengan $F=10^{NF/10}$. Untuk mengecek derau kaskade dua tahap, gunakan bentuk linear persamaan Friis, $F_{\mathrm{tot}}=F_1+(F_2-1)/G_1$, dengan $G_1$ sebagai penguatan daya linear. Langkahnya: konversikan NF setiap tahap ke $F$, konversikan penguatan LNA ke rasio linear, hitung $F_{\mathrm{tot}}$, lalu ubah kembali ke dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>LNA dengan $NF_1=0{,}8$ dB dan $G_1=25$ dB memiliki $F_1\approx1{,}202$ dan $G_1\approx316{,}2$. Jika tahap berikutnya memiliki $NF_2=6$ dB, maka $F_2\approx3{,}981$ dan $F_{\mathrm{tot}}\approx1{,}211$, atau $NF_{\mathrm{tot}}\approx0{,}83$ dB. Latihan: hitung NF kaskade jika $NF_1=0{,}6$ dB, $G_1=20$ dB, dan $NF_2=8$ dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan dan memeriksa sasaran penguatan serta derau LNA. Detail topologi transistor, bias, stabilitas, dan optimasi rangkaian dibahas pada bagian rancangan LNA, bukan di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab 1A memperlihatkan posisi LNA dalam rantai; hasil perhitungan derau kaskade ini menjadi pertimbangan untuk pencocokan pada Subbab 1C dan integrasi mixer pada Subbab 1E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan persamaan Friis dengan besaran dB secara langsung, bukan nilai linear. Kesalahan lain ialah menganggap penguatan tinggi dengan sendirinya menjamin noise figure rendah.</p>
</details>

<details>
<summary><h3>C. Antarmuka dan Pencocokan Impedansi 50 Ohm</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien refleksi pada antarmuka 50 ohm dan menilai kecocokan impedansi masukan LNA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Impedansi karakteristik 50 ohm sebagai acuan antarmuka RF.</li>
<li>Koefisien refleksi dan return loss sebagai ukuran pantulan daya.</li>
<li>Perbedaan antara pencocokan daya dan kondisi optimum untuk noise rendah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0$ adalah impedansi acuan, di sini 50 ohm; $Z_{\mathrm{in}}$ adalah impedansi masukan rangkaian dalam ohm; $\Gamma$ adalah koefisien refleksi tanpa satuan. Return loss $RL=-20\log_{10}|\Gamma|$ dinyatakan dalam dB. Sumber: Razavi (2012), Bab 2; Pozar (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk impedansi masukan yang dinyatakan sebagai impedansi kompleks, hitung $\Gamma=(Z_{\mathrm{in}}-Z_0)/(Z_{\mathrm{in}}+Z_0)$, kemudian hitung $RL=-20\log_{10}|\Gamma|$. Bandingkan hasil dengan kebutuhan antarmuka yang ditentukan. Pencocokan ke 50 ohm tidak selalu sama dengan pencocokan optimum noise; pilihan jaringan harus mempertimbangkan kedua sasaran tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $Z_0=50$ ohm dan $Z_{\mathrm{in}}=75$ ohm resistif, maka $\Gamma=25/125=0{,}2$ dan $RL\approx13{,}98$ dB. Latihan: hitung $\Gamma$ dan return loss untuk $Z_{\mathrm{in}}=40$ ohm resistif pada acuan 50 ohm.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas antarmuka dan impedansi rangkaian RF 50 ohm. Antena dan pencocokan antena sengaja dikecualikan karena berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Parameter 50 ohm melengkapi spesifikasi LNA pada Subbab 1B dan menjadi acuan antarmuka menuju mixer pada Subbab 1D.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung return loss dari impedansi tanpa mengacu pada $Z_0$ yang benar. Kesalahan lain ialah menyamakan pencocokan 50 ohm dengan pencapaian noise figure minimum tanpa memeriksa kondisi rangkaian.</p>
</details>

<details>
<summary><h3>D. Konversi Frekuensi oleh Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan komponen frekuensi keluaran mixer ideal dari frekuensi RF dan LO yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkalian sinyal RF dan LO sebagai dasar pencampuran.</li>
<li>Komponen jumlah dan selisih frekuensi pada keluaran mixer.</li>
<li>Pemilihan komponen IF yang digunakan pada rantai penerima.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{RF}}$ adalah frekuensi masukan RF, $f_{\mathrm{LO}}$ frekuensi LO, dan $f_{\mathrm{IF}}$ frekuensi selisih yang dipilih sebagai IF; satuan semuanya Hz. Sumber: Razavi (2012), Bab 2; Maas (1992), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua sinyal sinusoidal, identitas $\cos(2\pi f_{\mathrm{RF}}t)\cos(2\pi f_{\mathrm{LO}}t)=\frac{1}{2}\cos(2\pi(f_{\mathrm{RF}}-f_{\mathrm{LO}})t)+\frac{1}{2}\cos(2\pi(f_{\mathrm{RF}}+f_{\mathrm{LO}})t)$ menunjukkan komponen selisih dan jumlah. Tentukan frekuensi IF dengan $f_{\mathrm{IF}}=|f_{\mathrm{RF}}-f_{\mathrm{LO}}|$, lalu identifikasi komponen jumlah sebagai produk pencampuran lain yang perlu dipertimbangkan dalam analisis sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f_{\mathrm{RF}}=900$ MHz dan $f_{\mathrm{LO}}=890$ MHz, komponen selisih berada pada 10 MHz dan komponen jumlah pada 1.790 MHz. Latihan: tentukan kedua komponen jika $f_{\mathrm{RF}}=2{,}4$ GHz dan $f_{\mathrm{LO}}=2{,}35$ GHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip konversi frekuensi ideal. Rancangan jaringan penolak produk pencampuran, respons harmonik, dan implementasi rangkaian mixer dibatasi untuk pembahasan lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 1A menempatkan mixer setelah LNA dalam rantai. Subbab 1C memberi acuan antarmuka RF, sedangkan Subbab 1E menghubungkan konversi frekuensi dengan pemeriksaan kinerja sistem.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi jumlah sebagai IF tanpa memastikan bahwa sistem memang memilih komponen tersebut. Kesalahan lain ialah mengabaikan nilai mutlak pada rumus frekuensi selisih.</p>
</details>

<details>
<summary><h3>E. Neraca Kinerja dan Pemeriksaan Rantai Penerima</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan awal yang menggabungkan penguatan LNA, derau kaskade, impedansi acuan, dan konversi frekuensi mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan satuan linear untuk perhitungan noise factor dan satuan dB untuk neraca penguatan.</li>
<li>Pemeriksaan konsistensi frekuensi RF, LO, dan IF.</li>
<li>Pencatatan titik referensi pengukuran dan impedansi sistem 50 ohm.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_{\mathrm{dB}}$ adalah penguatan atau rugi dalam dB; $F_{\mathrm{tot}}$ adalah noise factor total dalam bentuk linear; $f_{\mathrm{IF}}$ adalah frekuensi keluaran yang dipilih. Sumber: Razavi (2012), Bab 1–2; Lee (2004), Bab 1; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1, 5952-8255E).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $G_{\mathrm{rantai,dB}}=\sum_i G_{i,\mathrm{dB}}$ untuk neraca penguatan bertahap, dengan rugi dinyatakan sebagai nilai dB negatif. Untuk derau, hitung $F_{\mathrm{tot}}=F_1+(F_2-1)/G_1+(F_3-1)/(G_1G_2)+\cdots$ menggunakan noise factor dan penguatan daya linear. Setelah itu, periksa $f_{\mathrm{IF}}=|f_{\mathrm{RF}}-f_{\mathrm{LO}}|$ dan pastikan pengukuran mengacu pada impedansi 50 ohm serta kondisi yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LNA memberi 24 dB, mixer memiliki rugi konversi 6 dB, dan tahap keluaran memberi 10 dB, penguatan bersih adalah $24-6+10=28$ dB. Untuk $f_{\mathrm{RF}}=1{,}0$ GHz dan $f_{\mathrm{LO}}=990$ MHz, IF selisihnya 10 MHz. Latihan: susun urutan pemeriksaan bagi rantai dengan LNA 22 dB, mixer rugi 5 dB, dan IF yang ditargetkan 15 MHz; tentukan nilai LO untuk RF 915 MHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menyediakan pemeriksaan tingkat sistem, bukan prosedur pengukuran laboratorium terperinci, desain filter, demodulasi, atau analisis antena.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum parameter yang diperkenalkan pada Subbab 1A–1D dan menjadi landasan untuk bab lanjutan tentang perancangan serta pengukuran LNA dan mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan noise figure dalam dB secara langsung untuk mendapatkan NF kaskade. Kesalahan lain ialah mencampur nilai penguatan linear dan dB dalam satu persamaan.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Representasi Dua-Port dan S-Parameter pada Impedansi 50 Ohm</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun cara menganalisis rangkaian RF sebagai jaringan dua-port dan menggunakan S-parameter dengan impedansi acuan 50 ohm. Representasi tersebut menjadi dasar untuk menilai gain LNA 20–30 dB, pencocokan impedansi, dan hubungan antartahap dalam sistem yang mencakup mixer untuk konversi frekuensi; pembahasan tidak mencakup antena.</p>

<details>
<summary><h3>A. Model Jaringan Dua-Port dan Variabel Gelombang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi port masukan dan keluaran serta membedakan variabel tegangan-arus dari variabel gelombang pada jaringan RF dua-port.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvensi port 1 sebagai masukan dan port 2 sebagai keluaran, dengan arus didefinisikan masuk ke jaringan.</li>
<li>Representasi tegangan dan arus melalui parameter impedansi, admitansi, atau transmisi.</li>
<li>Alasan penggunaan variabel gelombang untuk analisis rangkaian pada frekuensi RF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jaringan dua-port memiliki tegangan $V_1,V_2$ dalam volt dan arus $I_1,I_2$ dalam ampere. Untuk impedansi acuan real $Z_0$, gelombang datang dan pantul pada port ke-$k$ dinyatakan sebagai $a_k=(V_k+Z_0 I_k)/(2\sqrt{Z_0})$ dan $b_k=(V_k-Z_0 I_k)/(2\sqrt{Z_0})$, dengan normalisasi daya dalam watt. Sumber: Pozar (2011), Bab 4, bagian parameter hamburan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan impedansi dua-port dapat ditulis $\begin{bmatrix}V_1\\V_2\end{bmatrix}=\begin{bmatrix}Z_{11}&amp;Z_{12}\\Z_{21}&amp;Z_{22}\end{bmatrix}\begin{bmatrix}I_1\\I_2\end{bmatrix}$. Untuk beralih ke variabel gelombang, tetapkan $Z_0$, hitung $a_k$ dan $b_k$ dari pasangan tegangan-arus, lalu gunakan relasi $b_k=\sum_{j=1}^{2}S_{kj}a_j$. Parameter impedansi umumnya memerlukan kondisi rangkaian terbuka, sedangkan pengukuran RF lebih praktis dilakukan dengan terminasi acuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_0=50\ \Omega$, $V_1=1.0\ \mathrm{V}$ dan $I_1=10\ \mathrm{mA}$, diperoleh $a_1=0.1061\ \sqrt{\mathrm{W}}$ dan $b_1=0.03536\ \sqrt{\mathrm{W}}$. Latihan: hitung $a_1$ dan $b_1$ ketika $V_1=0.6\ \mathrm{V}$ dan $I_1=4\ \mathrm{mA}$ pada acuan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan model dan konvensi port untuk komponen LNA serta mixer. Analisis jaringan terdistribusi, rancangan antena, dan pemodelan internal transistor secara mendalam dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Konvensi variabel ini digunakan pada Subbab 2B untuk mendefinisikan matriks S dan menjadi landasan pembahasan rangkaian bertingkat pada bab selanjutnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mendefinisikan arus port keluar dari jaringan tanpa mengubah tanda persamaan, atau mencampur amplitudo gelombang dengan besaran daya.</p>
</details>

<details>
<summary><h3>B. Definisi dan Interpretasi S-Parameter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan arti empat elemen matriks S dua-port dan menjelaskan kondisi terminasi yang digunakan untuk mengukurnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi $S_{11}$ dan $S_{22}$ sebagai koefisien refleksi pada port masukan dan keluaran.</li>
<li>Definisi $S_{21}$ sebagai transmisi maju dan $S_{12}$ sebagai transmisi balik.</li>
<li>Pengukuran tiap elemen dengan gelombang datang pada satu port dan port lainnya diterminasi dengan $Z_0$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks hamburan memenuhi $\begin{bmatrix}b_1\\b_2\end{bmatrix}=\begin{bmatrix}S_{11}&amp;S_{12}\\S_{21}&amp;S_{22}\end{bmatrix}\begin{bmatrix}a_1\\a_2\end{bmatrix}$. Secara khusus, $S_{11}=b_1/a_1$ saat $a_2=0$, dan $S_{21}=b_2/a_1$ saat $a_2=0$; kondisi $a_2=0$ berarti port 2 diterminasi dengan impedansi acuan. Sumber: Pozar (2011), Bab 4; Gonzalez (1997), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh $S_{11}$ dan $S_{21}$, berikan gelombang datang hanya pada port 1 dan cocokkan terminasi port 2 dengan $Z_0$. Ukur $a_1$, $b_1$, dan $b_2$, lalu hitung $S_{11}=b_1/a_1$ serta $S_{21}=b_2/a_1$. Ulangi dengan eksitasi pada port 2 untuk mendapatkan $S_{22}$ dan $S_{12}$. Nilai dB untuk magnitudo dihitung sebagai $20\log_{10}|S_{ij}|$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $a_1=1\ \sqrt{\mathrm{W}}$, $b_1=0.1\ \sqrt{\mathrm{W}}$, dan $b_2=5\ \sqrt{\mathrm{W}}$ saat $a_2=0$, maka $S_{11}=0.1$ atau $-20\ \mathrm{dB}$ dan $S_{21}=5$ atau $13.98\ \mathrm{dB}$. Latihan: hitung $S_{22}$ dan $S_{12}$ dari data eksitasi port 2 yang diberikan dalam bentuk $a_2$, $b_2$, dan $b_1$.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya ialah definisi S-parameter linier pada frekuensi tertentu dan acuan 50 ohm. Kalibrasi instrumen secara rinci, de-embedding, serta karakterisasi antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 2A menyediakan definisi gelombang yang diperlukan, sedangkan Subbab 2C menggunakan elemen S untuk menghitung gain dan daya yang diteruskan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $S_{21}$ sebagai gain transduser untuk semua kondisi sumber dan beban adalah keliru; nilai itu merupakan rasio gelombang transmisi pada kondisi terminasi acuan.</p>
</details>

<details>
<summary><h3>C. Gain, Daya, dan Parameter Transmisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung gain daya berdasarkan kondisi terminasi dan membedakan gain yang relevan untuk evaluasi LNA dari besar $S_{21}$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan gain transduser, gain daya tersedia, dan gain daya operasional.</li>
<li>Hubungan $S_{21}$ dengan rasio daya saat kedua port cocok pada impedansi acuan.</li>
<li>Penggunaan parameter transmisi untuk menggabungkan jaringan yang tersusun berurutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gain transduser $G_T$ ialah rasio daya yang diterima beban terhadap daya tersedia dari sumber, tanpa dimensi dan lazim dinyatakan dalam dB. Untuk sumber dan beban cocok pada $Z_0$ real, $G_T=|S_{21}|^2$. Matriks transmisi ABCD menghubungkan tegangan-arus pada kedua port dengan konvensi arus port 2 keluar: $\begin{bmatrix}V_1\\I_1\end{bmatrix}=\begin{bmatrix}A&amp;B\\C&amp;D\end{bmatrix}\begin{bmatrix}V_2\\-I_2\end{bmatrix}$. Sumber: Pozar (2011), Bab 4; Gonzalez (1997), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk port cocok, hitung $G_T=|S_{21}|^2$ dan $G_T(\mathrm{dB})=10\log_{10}G_T=20\log_{10}|S_{21}|$. Untuk sumber atau beban yang tidak cocok, gunakan koefisien refleksi $\Gamma_S$ dan $\Gamma_L$ bersama seluruh parameter S; gain transduser menjadi $G_T=\frac{(1-|\Gamma_S|^2)|S_{21}|^2(1-|\Gamma_L|^2)}{|(1-S_{11}\Gamma_S)(1-S_{22}\Gamma_L)-S_{12}S_{21}\Gamma_S\Gamma_L|^2}$. Untuk blok berurutan, konversikan S ke ABCD, kalikan matriks sesuai urutan, lalu konversikan kembali bila diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $|S_{21}|=10$ dan port cocok, maka $G_T=100$ atau $20\ \mathrm{dB}$, sesuai gain sasaran tahap LNA pada batas bawah rentang 20–30 dB. Latihan: tentukan gain dalam dB untuk $|S_{21}|=15$ pada kondisi kedua port cocok.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada gain linier dan jaringan dua-port pada satu frekuensi. Kompresi gain, intermodulasi, dan analisis noise figure tidak dirinci di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab 2B mendefinisikan parameter S yang dipakai dalam rumus gain, sementara Subbab 2D membahas pemilihan terminasi agar refleksi terkendali.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah rasio amplitudo menjadi dB dengan faktor 10, bukan 20, menghasilkan gain yang salah. Kesalahan lain ialah menyamakan daya tersedia sumber dengan daya yang benar-benar diterima masukan.</p>
</details>

<details>
<summary><h3>D. Koefisien Refleksi dan Pencocokan 50 Ohm</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien refleksi dan return loss dari impedansi masukan atau keluaran terhadap acuan 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi koefisien refleksi tegangan dengan impedansi yang dinormalisasi.</li>
<li>Makna return loss dan rasio gelombang berdiri sebagai indikator ketidakcocokan.</li>
<li>Pengaruh pencocokan pada transfer daya dan kondisi operasi perangkat RF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien refleksi beban adalah $\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$, dengan $Z_L$ dan $Z_0$ dalam ohm. Return loss didefinisikan sebagai $RL=-20\log_{10}|\Gamma|$ dB. Untuk jaringan dua-port dengan port 2 cocok, impedansi masukan ternormalisasi terhadap $Z_0$ memenuhi $z_\mathrm{in}=(1+S_{11})/(1-S_{11})$. Sumber: Pozar (2011), Bab 4; Gonzalez (1997), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah impedansi kompleks menjadi koefisien refleksi dengan memasukkan nilai $Z_L$ dan $Z_0$. Hitung magnitudo $|\Gamma|$, kemudian tentukan $RL=-20\log_{10}|\Gamma|$. Untuk impedansi masukan jaringan, gunakan $Z_\mathrm{in}=Z_0(1+S_{11})/(1-S_{11})$. Nilai $|\Gamma|=0$ menunjukkan pencocokan sempurna; semakin besar return loss, semakin kecil fraksi daya yang dipantulkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_L=75\ \Omega$ dan $Z_0=50\ \Omega$, diperoleh $\Gamma=0.2$ dan $RL=13.98\ \mathrm{dB}$. Fraksi daya yang dipantulkan adalah $|\Gamma|^2=0.04$, atau 4%. Latihan: hitung $\Gamma$ dan return loss untuk $Z_L=40\ \Omega$ pada acuan 50 ohm.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pencocokan antarkomponen RF dan antartahap pada acuan 50 ohm. Jaringan pencocok antena serta teknik pencocokan untuk meminimalkan noise secara terperinci dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Nilai refleksi menggunakan $S_{11}$ yang diperkenalkan pada Subbab 2B dan menentukan kondisi aktual untuk perhitungan gain pada Subbab 2C. Implikasinya terhadap pengukuran dibahas pada Subbab 2E.</p>
<h4>Kesalahan umum</h4>
<p>Return loss negatif akibat penggunaan tanda yang keliru pada definisinya sering terjadi; untuk $|\Gamma|$ antara nol dan satu, return loss bernilai positif. Impedansi kompleks juga tidak boleh diperlakukan sebagai bilangan real saat menghitung $\Gamma$.</p>
</details>

<details>
<summary><h3>E. Pengukuran S-Parameter dan Pemeriksaan Kinerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prosedur dasar pengukuran S-parameter dua-port dan memeriksa konsistensi hasil untuk evaluasi blok LNA atau mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan penganalisis jaringan dengan bidang acuan dan impedansi sistem 50 ohm.</li>
<li>Urutan kalibrasi, penyambungan perangkat, pemilihan frekuensi, dan pencatatan data kompleks.</li>
<li>Pemeriksaan kewajaran gain, refleksi, dan arah transmisi sebelum mengaitkannya dengan kinerja sistem.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penganalisis jaringan mengukur rasio gelombang pantul dan transmisi untuk menghasilkan $S_{11}$, $S_{21}$, $S_{12}$, dan $S_{22}$ sebagai fungsi frekuensi. Bidang acuan ialah lokasi tempat nilai tersebut didefinisikan; perubahan kabel atau adaptor setelah kalibrasi dapat menggeser bidang itu. Sumber: Pozar (2011), Bab 4; Gonzalez (1997), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan rentang frekuensi dan daya uji yang tidak mendorong perangkat keluar dari daerah linier. Kalibrasikan port pada bidang acuan 50 ohm, sambungkan perangkat tanpa mengubah konfigurasi kabel, lalu ukur seluruh parameter S. Sajikan magnitudo dalam dB menggunakan $20\log_{10}|S_{ij}|$ dan fase dalam derajat. Bandingkan gain yang diperoleh dengan sasaran LNA 20–30 dB; verifikasi noise figure kurang dari 1 dB melalui metode pengukuran noise tersendiri, bukan dari S-parameter saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil pengukuran $S_{21}=12\angle 30^\circ$ pada suatu frekuensi menghasilkan magnitudo transmisi $21.58\ \mathrm{dB}$; bila kedua port cocok, gain daya terkait adalah $|S_{21}|^2=144$ atau $21.58\ \mathrm{dB}$. Latihan: untuk data $S_{11}=-15\ \mathrm{dB}$ dan $S_{21}=25\ \mathrm{dB}$, tentukan magnitudo koefisien refleksi masukan dan gain daya dalam kondisi port cocok.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ini meliputi pengukuran jaringan dua-port linier dan pemeriksaan data S. Detail ketidakpastian noise figure, pengukuran mixer dengan banyak frekuensi keluaran, serta pengujian antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 2A–2D memberi definisi dan interpretasi besaran yang diukur. Hasilnya menjadi masukan bagi bab rancangan LNA dan mixer, termasuk evaluasi pencocokan serta konversi frekuensi pada mixer.</p>
<h4>Kesalahan umum</h4>
<p>Pengukuran tanpa kalibrasi yang sesuai bidang acuan menyebabkan kabel dan adaptor tercampur dalam hasil perangkat. Menganggap pengukuran $S_{21}$ saja membuktikan noise figure memenuhi sasaran juga tidak tepat.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Smith Chart: Refleksi, Impedansi, dan Admitansi dalam Desain RF</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan cara membaca refleksi serta mengubah impedansi dan admitansi pada bidang kompleks untuk analisis rangkaian RF yang menggunakan sistem acuan 50 ohm. Keterampilan tersebut diterapkan pada pencocokan masukan dan keluaran LNA dengan sasaran gain 20–30 dB dan noise figure kurang dari 1 dB, serta pada jaringan di sekitar mixer frequency conversion.</p>

<details>
<summary><h3>A. Koefisien Refleksi dan Geometri Smith Chart</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien refleksi dari impedansi beban dan menentukan posisi impedansi tersebut pada Smith Chart ternormalisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan gelombang datang, gelombang pantul, dan koefisien refleksi tegangan.</li>
<li>Normalisasi impedansi terhadap impedansi karakteristik saluran.</li>
<li>Lingkaran koefisien refleksi konstan dan batas pasif pada bidang Smith Chart.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien refleksi tegangan ialah $\Gamma = V^- / V^+$, dengan $V^+$ dan $V^-$ masing-masing amplitudo gelombang datang dan pantul. Impedansi ternormalisasi ialah $z = Z/Z_0 = r + jx$, dengan $Z$ dan $Z_0$ dalam ohm, sedangkan $r$ dan $x$ tidak berdimensi. Sumber: Pozar (2011), Bab 2; Gonzalez (1997), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\Gamma = (z-1)/(z+1)$ atau $\Gamma = (Z-Z_0)/(Z+Z_0)$. Untuk memetakan beban, hitung $z$, evaluasi bagian real dan imajiner $\Gamma$, lalu baca magnitudo dan fase pada bidang refleksi. Daya yang dipantulkan sebagai fraksi daya datang ialah $|\Gamma|^2$ untuk saluran dengan impedansi acuan riil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_0=50\,\Omega$ dan $Z_L=100\,\Omega$, diperoleh $z_L=2$ dan $\Gamma_L=(2-1)/(2+1)=0{,}333$. Fraksi daya pantul ialah $0{,}333^2=0{,}111$, atau sekitar 11,1%. Latihan: hitung $\Gamma_L$ dan fraksi daya pantul untuk $Z_L=50+j50\,\Omega$ pada $Z_0=50\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas representasi refleksi pada port rangkaian dan saluran transmisi. Analisis pola radiasi, polarisasi, dan pencocokan antena tidak termasuk cakupan bab.</p>
<h4>Keterkaitan</h4>
<p>Subbab 3A menetapkan koordinat dan besaran yang digunakan pada Subbab 3B untuk membaca impedansi serta pada Subbab 3C untuk membaca admitansi.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menormalisasi impedansi dengan nilai selain $Z_0$ tanpa menyatakan acuan, atau menganggap $|\Gamma|$ sebagai fraksi daya pantul; fraksi daya ialah $|\Gamma|^2$.</p>
</details>

<details>
<summary><h3>B. Pembacaan Impedansi dan Transformasi Sepanjang Saluran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan impedansi masukan saluran tanpa rugi dari impedansi beban dan panjang listriknya menggunakan Smith Chart.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kurva resistansi konstan dan reaktansi konstan pada chart impedansi.</li>
<li>Pergerakan koefisien refleksi sepanjang saluran dengan panjang listrik tertentu.</li>
<li>Pengubahan panjang fisik menjadi panjang listrik berdasarkan frekuensi dan faktor kecepatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Impedansi masukan saluran ialah $Z_\mathrm{in}$ dalam ohm; panjang saluran ialah $l$ dalam meter; konstanta fase ialah $\beta$ dalam radian per meter; dan panjang gelombang terpandu ialah $\lambda_g$ dalam meter. Sumber: Pozar (2011), Bab 2; Gonzalez (1997), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk saluran tanpa rugi, $z_\mathrm{in}=(z_L+j\tan(\beta l))/(1+jz_L\tan(\beta l))$, dengan $\beta l=2\pi l/\lambda_g$. Pada chart, mulai dari titik beban lalu bergerak menuju generator sepanjang lingkaran $|\Gamma|$ konstan sejauh $l/\lambda_g$ dalam skala panjang listrik. Konversikan hasil ternormalisasi menjadi ohm dengan $Z_\mathrm{in}=z_\mathrm{in}Z_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk beban cocok $z_L=1$, saluran tanpa rugi dengan $l=\lambda_g/8$ tetap memberikan $z_\mathrm{in}=1$, sehingga $Z_\mathrm{in}=50\,\Omega$ pada sistem 50 ohm. Latihan: tentukan $Z_\mathrm{in}$ untuk $Z_L=100\,\Omega$, $Z_0=50\,\Omega$, dan $l=\lambda_g/8$ menggunakan persamaan transformasi.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan saluran ideal tanpa rugi untuk menegaskan transformasi impedansi. Rugi konduktor, rugi dielektrik, dan struktur saluran terdistribusi rinci dibahas di luar subbab ini; tidak ada pembahasan saluran pencatu antena.</p>
<h4>Keterkaitan</h4>
<p>Subbab 3B memakai koefisien refleksi dari Subbab 3A dan menyiapkan operasi rotasi chart yang diperlukan untuk pencocokan pada Subbab 3D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah bergerak menuju beban ketika mencari impedansi ke arah generator, atau memakai panjang gelombang ruang bebas ketika saluran memiliki faktor kecepatan yang berbeda dari satu.</p>
</details>

<details>
<summary><h3>C. Admitansi dan Konversi Antarbidang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah impedansi ternormalisasi menjadi admitansi ternormalisasi dan menggunakan chart admitansi untuk analisis rangkaian paralel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan resiprokal antara impedansi dan admitansi kompleks.</li>
<li>Pemetaan titik impedansi ke titik admitansi yang berseberangan pada chart.</li>
<li>Penjumlahan admitansi untuk elemen atau cabang paralel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Admitansi ialah $Y=1/Z=G+jB$, dinyatakan dalam siemens; $G$ adalah konduktansi dalam siemens dan $B$ adalah suseptansi dalam siemens. Untuk normalisasi terhadap $Y_0=1/Z_0$, admitansi ternormalisasi ialah $y=Y/Y_0=1/z=g+jb$. Sumber: Pozar (2011), Bab 2; Gonzalez (1997), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $y=1/z$ atau gunakan relasi $y=(1-\Gamma)/(1+\Gamma)$. Pada chart, titik admitansi berada pada posisi yang berjarak 180 derajat dari titik impedansi pada lingkaran refleksi yang sama. Untuk cabang paralel, jumlahkan admitansi ternormalisasi secara aljabar: $y_\mathrm{total}=\sum_k y_k$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $z=2+j0$, maka $y=1/2=0{,}5$, sehingga pada sistem 50 ohm diperoleh $Y=0{,}5/50=0{,}01\,\mathrm{S}$. Latihan: ubah $z=1+j1$ menjadi $y$, lalu tentukan konduktansi dan suseptansi ternormalisasinya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas representasi admitansi untuk analisis port dan jaringan paralel RF. Rancangan rangkaian bias dan model perangkat aktif lengkap tidak menjadi fokus.</p>
<h4>Keterkaitan</h4>
<p>Konversi ini melengkapi pembacaan impedansi pada Subbab 3B; Subbab 3D memanfaatkan admitansi untuk merancang pencocokan dengan elemen shunt.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengambil kebalikan hanya dari bagian real atau imajiner, bukan dari impedansi kompleks utuh, serta mencampur satuan siemens dengan nilai ternormalisasi tanpa dimensi.</p>
</details>

<details>
<summary><h3>D. Pencocokan Impedansi dengan Elemen Reaktif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan urutan transformasi seri dan shunt untuk mencocokkan beban tertentu ke sistem 50 ohm pada satu frekuensi rancangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lintasan pencocokan pada chart impedansi dan admitansi.</li>
<li>Pengaruh reaktansi seri dan suseptansi shunt terhadap posisi titik kerja.</li>
<li>Pemilihan nilai komponen dari reaktansi atau suseptansi yang diperlukan pada frekuensi target.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Reaktansi $X$ dinyatakan dalam ohm dan suseptansi $B$ dalam siemens. Kapasitor ideal memiliki $X_C=-1/(\omega C)$ dan $B_C=\omega C$, sedangkan induktor ideal memiliki $X_L=\omega L$ dan $B_L=-1/(\omega L)$, dengan $\omega=2\pi f$ dalam radian per detik. Sumber: Pozar (2011), Bab 2; Gonzalez (1997), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasikan beban terhadap 50 ohm dan tandai titiknya. Untuk jaringan L, pilih lintasan seri pada chart impedansi atau lintasan shunt pada chart admitansi sehingga titik akhir mencapai pusat chart, yaitu $z=1$ atau $y=1$. Baca nilai reaktansi atau suseptansi yang diperlukan, lalu hitung $L=X_L/\omega$, $C=-1/(\omega X_C)$, atau nilai komponen shunt dari $B$ sesuai tanda dan topologi yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_L=25\,\Omega$ pada $f=1\,\mathrm{GHz}$, rasio resistansi beban terhadap 50 ohm ialah 0,5. Jaringan L dengan elemen seri dan shunt dapat dicari melalui lintasan chart; besar faktor kualitas untuk solusi ideal ialah $Q=\sqrt{50/25-1}=1$, sehingga besar reaktansi seri yang diperlukan adalah $|X_s|=Q R_L=25\,\Omega$. Latihan: tentukan tanda reaktansi seri dan suseptansi shunt untuk dua pilihan jaringan L, lalu hitung nilai komponennya pada 1 GHz.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan komponen ideal dan pencocokan pada satu frekuensi. Toleransi komponen, parasitik tata letak, serta sintesis jaringan pita lebar tidak diuraikan; pencocokan antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 3D menggabungkan transformasi saluran pada Subbab 3B dengan operasi admitansi pada Subbab 3C, lalu menjadi dasar penerapan pencocokan pada LNA dan mixer di Subbab 3E.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang umum ialah memilih tanda kapasitor atau induktor yang berlawanan dengan lintasan chart, serta mengabaikan bahwa pencocokan ideal pada satu frekuensi dapat berubah ketika frekuensi bergeser.</p>
</details>

<details>
<summary><h3>E. Penerapan Smith Chart pada Antarmuka LNA dan Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Smith Chart untuk menilai pencocokan port 50 ohm pada antarmuka LNA dan mixer tanpa mengabaikan sasaran noise figure dan konversi frekuensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembacaan parameter refleksi port dari data impedansi atau parameter S.</li>
<li>Pembedaan pencocokan untuk transfer daya dan pencocokan yang mempertimbangkan noise LNA.</li>
<li>Pemeriksaan port RF, LO, dan IF mixer pada frekuensi kerja masing-masing.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter hamburan $S_{11}$ menyatakan koefisien refleksi masukan pada kondisi port keluaran diterminasi impedansi acuan; $S_{22}$ menyatakan koefisien refleksi keluaran dengan kondisi terkait. Gain dinyatakan dalam dB dan noise figure dalam dB. Sumber: Gonzalez (1997), Bab 2; Pozar (2011), Bab 2; Razavi (2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk impedansi acuan 50 ohm, plot $S_{11}$ atau $\Gamma_\mathrm{in}$ pada chart dan baca impedansi ternormalisasi melalui $z=(1+\Gamma)/(1-\Gamma)$. Evaluasi pencocokan masukan bersama parameter noise perangkat; impedansi sumber optimum noise tidak selalu sama dengan 50 ohm atau impedansi konjugat untuk transfer daya maksimum. Untuk mixer, lakukan pemeriksaan terpisah pada port RF, LO, dan IF sesuai frekuensi masing-masing, karena frequency conversion menghubungkan respons pada frekuensi berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika hasil ukur masukan LNA pada frekuensi kerja memberikan $S_{11}=0{,}2\angle 0^\circ$, maka $z_\mathrm{in}=(1+0{,}2)/(1-0{,}2)=1{,}5$, sehingga $Z_\mathrm{in}=75\,\Omega$. Nilai refleksi tersebut tidak dengan sendirinya membuktikan bahwa sasaran noise figure kurang dari 1 dB tercapai; parameter noise perlu diperiksa terpisah. Latihan: untuk $S_{11}=0{,}1\angle 90^\circ$, hitung $z_\mathrm{in}$ dan $Z_\mathrm{in}$ pada sistem 50 ohm, lalu jelaskan data tambahan yang diperlukan untuk menilai noise figure.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi penerapan chart pada port dan jaringan pencocokan perangkat. Desain rinci transistor, optimasi kestabilan, pengukuran noise figure, serta teori lengkap mixer berada di luar fokus; tidak dibahas antena.</p>
<h4>Keterkaitan</h4>
<p>Subbab 3E menerapkan koefisien refleksi, transformasi impedansi, admitansi, dan pencocokan dari Subbab 3A sampai 3D pada sasaran sistem buku: LNA bergain 20–30 dB dengan noise figure kurang dari 1 dB serta mixer untuk frequency conversion.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan nyata ialah menganggap pusat Smith Chart menjamin noise figure minimum, atau menggunakan impedansi hasil ukur pada satu frekuensi untuk menyimpulkan pencocokan port mixer pada seluruh frekuensi RF, LO, dan IF.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Jaringan Pencocokan Impedansi: L-Section, Pi, T, dan Stub</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas jaringan pasif untuk mengubah impedansi antara port 50 ohm dan rangkaian RF, termasuk LNA dengan sasaran gain 20–30 dB dan noise figure kurang dari 1 dB serta mixer untuk konversi frekuensi. Pencocokan daya, pencocokan noise, dan pencocokan pada frekuensi operasi merupakan sasaran yang berkaitan, tetapi tidak selalu menghasilkan impedansi optimum yang sama.</p>

<details>
<summary><h3>A. Prinsip Pencocokan dan Jaringan L-Section</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai komponen jaringan L untuk mencocokkan dua resistansi riil pada satu frekuensi operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transformasi impedansi menggunakan satu elemen seri dan satu elemen paralel.</li>
<li>Faktor kualitas berbeban jaringan dan hubungan antara resistansi sumber serta beban.</li>
<li>Pembedaan pencocokan daya maksimum dari pencocokan noise optimum pada masukan LNA.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\mathrm{low}}$ dan $R_{\mathrm{high}}$ adalah resistansi riil, dengan satuan ohm; $Q$ adalah faktor kualitas tanpa satuan; $X$ adalah reaktansi dalam ohm; dan $B$ adalah suseptansi dalam siemens. Untuk masukan LNA, impedansi optimum noise $Z_{\mathrm{opt}}$ tidak selalu sama dengan konjugat impedansi sumber. Sumber: Pozar (2011), Bab 5; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk transformasi dari resistansi rendah ke tinggi, $Q=\sqrt{R_{\mathrm{high}}/R_{\mathrm{low}}-1}$, $|X_s|=Q R_{\mathrm{low}}$, dan $|B_p|=Q/R_{\mathrm{high}}$. Pilih tanda reaktansi untuk menentukan realisasi induktif atau kapasitif, lalu hitung $L=X_L/(2\pi f)$ atau $C=1/(2\pi f|X_C|)$ untuk elemen seri; untuk elemen paralel gunakan $C=B/(2\pi f)$ atau $L=1/(2\pi f|B|)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk transformasi 50 ohm ke 100 ohm pada 1 GHz, $Q=1$. Pilihan low-pass memakai induktor seri dengan $X_s=50$ ohm dan kapasitor paralel pada sisi 100 ohm dengan $B_p=0{,}01$ S. Hasilnya $L=7{,}96$ nH dan $C=1{,}59$ pF. Latihan: hitung komponen jaringan high-pass untuk transformasi yang sama pada 2 GHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pencocokan resistansi riil menggunakan elemen lumped dan kaitannya dengan port 50 ohm. Perancangan bias LNA, optimasi kestabilan, serta pencocokan noise terperinci dibahas di luar subbab ini; antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan prinsip yang digunakan pada jaringan Pi dan T di Subbab 4B dan 4C, lalu diperluas ke saluran transmisi pada Subbab 4D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memasukkan rasio resistansi terbalik ke persamaan $Q$ atau menganggap pencocokan 50 ohm otomatis memberikan noise figure minimum pada LNA.</p>
</details>

<details>
<summary><h3>B. Jaringan Pi untuk Transformasi Impedansi dan Penekanan Harmonik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan urutan perancangan jaringan Pi dengan memilih resistansi virtual dan menghitung faktor kualitas tiap transformasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan dua cabang shunt dan satu elemen seri.</li>
<li>Pembagian transformasi melalui resistansi virtual di antara sumber dan beban.</li>
<li>Pengaruh faktor kualitas terhadap lebar pita dan selektivitas frekuensi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_v$ adalah resistansi virtual dalam ohm; $Q_1$ dan $Q_2$ adalah faktor kualitas pada masing-masing bagian jaringan; dan $f_0$ adalah frekuensi tengah dalam hertz. Bentuk Pi dapat diwujudkan dengan kapasitor shunt serta induktor seri untuk respons low-pass, atau dengan topologi dual. Sumber: Pozar (2011), Bab 5; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sisi yang mentransformasikan $R_a$ ke $R_b$ dengan $R_b \gt R_a$, gunakan $Q=\sqrt{R_b/R_a-1}$. Pilih $R_v$ di antara resistansi ujung, hitung $Q_1$ dari $R_s$ ke $R_v$ dan $Q_2$ dari $R_v$ ke $R_L$, lalu hitung reaktansi dan suseptansi tiap bagian menggunakan persamaan jaringan L. Gabungkan cabang shunt yang bertemu pada simpul yang sama dan verifikasi impedansi masuk pada $f_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R_s=50$ ohm, $R_L=200$ ohm, dan pilihan $R_v=80$ ohm, diperoleh $Q_1=\sqrt{80/50-1}=0{,}775$ dan $Q_2=\sqrt{200/80-1}=1{,}225$. Latihan: pilih resistansi virtual lain di antara 50 dan 200 ohm, kemudian hitung kedua nilai $Q$ dan bandingkan nilai terbesarnya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup prinsip sintesis Pi dan pemilihan faktor kualitas, bukan optimasi komponen terhadap parasitik paket atau simulasi elektromagnetik. Penerapan khusus jaringan keluaran penguat daya tidak menjadi fokus bab ini.</p>
<h4>Keterkaitan</h4>
<p>Persamaan jaringan L pada Subbab 4A menjadi dasar perhitungan kedua bagian Pi. Subbab 4C membandingkan pendekatan tersebut dengan topologi T.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memilih $R_v$ tanpa memeriksa apakah setiap bagian dapat merealisasikan transformasi yang diminta, serta mengabaikan bahwa nilai $Q$ yang lebih tinggi mempersempit respons frekuensi.</p>
</details>

<details>
<summary><h3>C. Jaringan T dan Pemilihan Faktor Kualitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis jaringan T sebagai dua transformasi impedansi berurutan dan menetapkan nilai awal reaktansi dari resistansi virtual.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan dua elemen seri dengan satu elemen shunt.</li>
<li>Penentuan resistansi virtual untuk membagi transformasi sumber–beban.</li>
<li>Perbandingan pertukaran antara rentang nilai komponen, faktor kualitas, dan lebar pita.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_s$ dan $R_L$ menyatakan resistansi sumber dan beban dalam ohm; $R_v$ menyatakan resistansi virtual dalam ohm; sedangkan $X_{s1}$, $X_{s2}$, dan $B_p$ menyatakan reaktansi seri serta suseptansi shunt. Jaringan T merupakan bentuk dual terhadap jaringan Pi untuk susunan elemen ideal yang sesuai. Sumber: Pozar (2011), Bab 5; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk topologi T murni (seri–shunt–seri), pilih resistansi virtual lebih besar dari kedua ujung: $R_v \gt \max(R_s, R_L)$ agar kedua elemen shunt bertemu di simpul tengah $R_v$. Hitung $Q_1=\sqrt{R_v/R_s-1}$ dan $Q_2=\sqrt{R_v/R_L-1}$. Gunakan $|X_s|=Q R_{\mathrm{low}}$ pada sisi $R_s$ dan $R_L$, serta $|B_p|=Q/R_v$ pada simpul tengah, gabungkan kedua suseptansi shunt menjadi satu elemen paralel, lalu hitung nilai komponen pada $f_0$ dan cek impedansi masuk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R_s=50$ ohm, $R_L=200$ ohm, dan $R_v=250$ ohm ($R_v \gt \max(50,200)$), diperoleh $Q_1=\sqrt{250/50-1}=2$ dan $Q_2=\sqrt{250/200-1}=0{,}5$. Transformasi pertama ($R_s=50$ ohm ke $R_v=250$ ohm) menghasilkan $|X_{s1}|=Q_1 R_s=100$ ohm di sisi $R_s$ dan $|B_{p1}|=Q_1/R_v=2/250=0{,}008$ S di simpul tengah $R_v$; transformasi kedua ($R_v=250$ ohm ke $R_L=200$ ohm) menghasilkan $|X_{s2}|=Q_2 R_L=100$ ohm di sisi $R_L$ dan $|B_{p2}|=Q_2/R_v=0{,}5/250=0{,}002$ S di simpul tengah $R_v$, sehingga kedua elemen shunt bergabung di satu simpul tengah. Latihan: tentukan $Q_1$, $Q_2$, $|B_{p1}|$, dan $|B_{p2}|$ jika $R_v=300$ ohm, lalu nyatakan sisi transformasi yang memiliki $Q$ lebih tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menguraikan sintesis awal T untuk impedansi resistif pada frekuensi sasaran. Penentuan nilai akhir dengan model perangkat aktif, parasitik layout, dan kestabilan LNA berada di luar cakupan; antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Jaringan T dan Pi menggunakan prinsip pembagian transformasi yang sama, tetapi susunan elemennya berbeda. Subbab 4D mengganti elemen lumped dengan saluran transmisi dan stub.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering dijumpai ialah menganggap dua jaringan T dengan resistansi virtual berbeda memiliki lebar pita yang sama atau menghitung kedua tahap tanpa mempertimbangkan tanda reaktansi.</p>
</details>

<details>
<summary><h3>D. Pencocokan dengan Stub Saluran Transmisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang stub satuan panjang gelombang untuk membatalkan suseptansi beban pada impedansi karakteristik yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Normalisasi impedansi dan admitansi terhadap impedansi karakteristik saluran.</li>
<li>Stub hubung singkat atau hubung terbuka sebagai susceptance yang dapat diatur.</li>
<li>Pengaruh panjang listrik dan frekuensi pada hasil pencocokan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0$ adalah impedansi karakteristik dalam ohm; $y=g+jb$ adalah admitansi ternormalisasi tanpa satuan; $\beta=2\pi/\lambda$ adalah konstanta fase dalam radian per meter; dan $l$ adalah panjang stub dalam meter. Sumber: Pozar (2011), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk stub hubung singkat, admitansi ternormalisasi stub adalah $y_{\mathrm{stub}}=-j\cot(\beta l)$. Jika beban pada bidang sambungan memiliki $y_L=g+jb_L$, pilih panjang stub agar $b_{\mathrm{stub}}=-b_L$ saat $g=1$. Hitung $\beta l$ dari persamaan susceptance, pilih solusi fisik dalam rentang satu periode, lalu konversi menggunakan $l=\lambda(\beta l)/(2\pi)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bidang sambungan, misalkan $y_L=1+j0{,}5$. Stub hubung singkat harus memberi $b_{\mathrm{stub}}=-0{,}5$, sehingga $-\cot(\beta l)=-0{,}5$ dan $\beta l=63{,}435^\circ$. Panjangnya $l=0{,}1762\lambda$. Latihan: tentukan panjang stub hubung singkat untuk $y_L=1-j0{,}4$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas stub ideal dan pencocokan pada bidang sambungan tertentu. Efek diskontinuitas, rugi dielektrik, serta perancangan geometri PCB terperinci tidak dihitung; pembahasan antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Stub merealisasikan reaktansi pencocokan yang pada Subbab 4A–4C dibentuk oleh komponen lumped. Subbab 4E menghubungkan pilihan jaringan dengan sasaran penerima LNA dan mixer.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan impedansi, bukan admitansi, ketika menjumlahkan cabang paralel serta mencampur panjang fisik dengan panjang listrik tanpa konversi melalui panjang gelombang.</p>
</details>

<details>
<summary><h3>E. Pencocokan pada Masukan LNA dan Antarmuka Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan sasaran pencocokan yang berbeda untuk masukan LNA berderau rendah dan antarmuka RF mixer pada sistem berimpedansi 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan antara impedansi masukan untuk transfer daya dan impedansi optimum untuk noise minimum.</li>
<li>Dampak jaringan pencocokan terhadap gain, noise figure, dan rugi sisipan sebelum LNA.</li>
<li>Pencocokan port RF mixer tanpa mengubah fungsi inti mixer sebagai pengubah frekuensi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_S$ adalah impedansi sumber; $Z_{\mathrm{in}}$ adalah impedansi masukan rangkaian; $Z_{\mathrm{opt}}$ adalah impedansi sumber optimum untuk noise minimum; dan $NF$ adalah noise figure dalam dB. Port 50 ohm menjadi acuan pengukuran dan interkoneksi RF. Sumber: Razavi (2012), Bab 2; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk transfer daya maksimum pada beban pasif, syarat konjugatnya adalah $Z_{\mathrm{in}}=Z_S^*$. Untuk noise minimum, pilih jaringan yang menghadirkan impedansi sumber mendekati $Z_{\mathrm{opt}}$ pada bidang referensi transistor, lalu evaluasi kembali gain dan kestabilan. Rugi jaringan pasif sebelum LNA menambah noise figure sistem; untuk jaringan dengan rugi daya linear $L \ge 1$ pada suhu referensi, kontribusi noise figure jaringan adalah $10\log_{10}(L)$ dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika jaringan masukan memiliki rugi sisipan 0,3 dB dan LNA memiliki noise figure 0,7 dB, noise figure kaskade ideal mendekati 1,0 dB ketika rugi jaringan mendahului LNA. Sasaran kurang dari 1 dB tidak tercapai pada kondisi tersebut. Latihan: tentukan rugi maksimum jaringan masukan agar noise figure kaskade tetap kurang dari 1 dB untuk LNA dengan noise figure 0,65 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan sasaran pencocokan untuk LNA bergain 20–30 dB dan antarmuka RF mixer. Analisis transistor terperinci, perancangan osilator lokal, produk intermodulasi, dan konversi frekuensi lengkap dibahas di bagian lain; antena tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 4A–4D menyediakan topologi dan teknik pencocokan yang dapat diterapkan pada port rangkaian. Subbab 4F merangkum validasi rancangan dan prosedur pemeriksaan.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang sering terjadi ialah mengejar return loss masukan terbaik tanpa memeriksa noise figure, atau mengabaikan rugi jaringan pasif yang terletak sebelum LNA.</p>
</details>

<details>
<summary><h3>F. Validasi, Toleransi, dan Pemilihan Topologi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun langkah validasi terukur untuk memastikan jaringan pencocokan memenuhi impedansi sasaran pada frekuensi operasi dan tetap konsisten dengan kinerja penerima.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan impedansi, koefisien refleksi, dan return loss pada bidang referensi yang dinyatakan.</li>
<li>Pemilihan L-section, Pi, T, atau stub berdasarkan rentang rasio impedansi, lebar pita, dan realisasi komponen.</li>
<li>Evaluasi pergeseran frekuensi akibat toleransi komponen dan parasitik layout.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Gamma$ adalah koefisien refleksi kompleks tanpa satuan; $S_{11}$ adalah parameter hamburan masukan; dan return loss dinyatakan dalam dB. Untuk sistem acuan 50 ohm, $Z_0=50$ ohm. Sumber: Pozar (2011), Bab 5; Gonzalez (1997), Microwave Transistor Amplifiers: Analysis and Design, edisi ke-2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\Gamma=(Z_{\mathrm{in}}-Z_0)/(Z_{\mathrm{in}}+Z_0)$ dan return loss $RL=-20\log_{10}|\Gamma|$ dB. Prosedur validasi: tetapkan bidang referensi 50 ohm, hitung nilai awal jaringan, modelkan parasitik komponen, simulasikan rentang frekuensi, lalu ukur $S_{11}$ pada kondisi bias dan konfigurasi yang sama dengan pemakaian. Untuk penerima, ukur pula gain serta noise figure agar hasil pencocokan tidak dinilai dari $S_{11}$ saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $|\Gamma|=0{,}1$, maka $RL=20$ dB. Latihan: hitung return loss ketika $|\Gamma|=0{,}05$ dan tentukan apakah nilainya lebih tinggi atau lebih rendah daripada 20 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup verifikasi jaringan pada port RF rangkaian dan pengaruh toleransi. Prosedur kalibrasi alat ukur secara terperinci, desain layout lengkap, serta pembahasan antena berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Validasi ini menutup alur dari sintesis L-section, Pi, T, dan stub pada Subbab 4A–4D hingga penerapan LNA dan mixer pada Subbab 4E. Hasilnya menjadi dasar bagi bab berikutnya yang membahas kinerja rangkaian RF.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah melaporkan $S_{11}$ tanpa menyatakan bidang referensi atau frekuensi, serta menyamakan return loss yang baik dengan noise figure dan gain yang otomatis memenuhi sasaran.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Analisis Kestabilan Penguat RF: Faktor K Rollett dan Parameter Mu</h2></summary>

<p><strong>Catatan:</strong> Kestabilan menentukan apakah penguat RF dua-port tetap stabil untuk seluruh impedansi sumber dan beban pasif yang mungkin dijumpai. Bab ini menggunakan parameter S pada acuan 50 ohm untuk menilai rancangan LNA dengan sasaran gain 20–30 dB dan noise figure kurang dari 1 dB, serta tahap RF yang mendahului mixer frequency conversion.</p>

<details>
<summary><h3>A. Model Dua-Port dan Syarat Stabilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi syarat stabilitas tanpa syarat dari parameter S dua-port pada frekuensi operasi yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasi penguat sebagai jaringan dua-port dengan parameter S kompleks.</li>
<li>Perbedaan stabilitas tanpa syarat dan stabilitas bersyarat terhadap impedansi terminasi.</li>
<li>Peran pasivitas sumber dan beban dalam penerapan kriteria kestabilan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$S_{11}$ dan $S_{22}$ adalah koefisien refleksi masukan dan keluaran, sedangkan $S_{21}$ dan $S_{12}$ masing-masing menyatakan transmisi maju dan balik. Parameter S tidak berdimensi dan dapat dinyatakan dalam bentuk kompleks atau magnitudo dB; $Z_0$ adalah impedansi acuan, lazimnya 50 ohm. Stabilitas tanpa syarat berarti tidak muncul osilasi untuk semua koefisien refleksi sumber dan beban pasif, yaitu magnitudonya tidak melebihi satu. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung determinan jaringan dengan $\Delta=S_{11}S_{22}-S_{12}S_{21}$. Pada setiap frekuensi evaluasi, stabilitas tanpa syarat dapat disertifikasi dengan $K\gt 1$ dan $|\Delta|\lt 1$, atau dengan memeriksa bahwa parameter stabilitas mu dan mu-prima keduanya lebih besar dari satu. Gunakan parameter S kompleks pada bidang frekuensi yang relevan; kriteria satu titik frekuensi tidak membuktikan kestabilan pada seluruh pita.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $S_{11}=0{,}50$, $S_{22}=0{,}40$, $S_{21}=3{,}00$ dan $S_{12}=0{,}05$, semuanya real pada satu frekuensi, diperoleh $\Delta=0{,}05$ dan $|\Delta|=0{,}05$. Nilai-nilai ini menjadi masukan bagi pengujian K dan mu pada subbab berikutnya. Latihan: hitung $\Delta$ untuk $S_{11}=0{,}30\angle 20^\circ$, $S_{22}=0{,}45\angle -10^\circ$, $S_{21}=2\angle 30^\circ$, dan $S_{12}=0{,}08\angle 5^\circ$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi analisis pada kestabilan jaringan dua-port dan terminasi pasif. Pemodelan perangkat aktif tingkat transistor, kestabilan osilator, dan rancangan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan notasi dan syarat yang digunakan pada 5B untuk faktor K serta pada 5C untuk parameter mu.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan fase parameter S saat menghitung $\Delta$ dapat menghasilkan determinan yang keliru. Menilai kestabilan hanya dari $S_{11}$ atau gain maju juga tidak cukup untuk menentukan perilaku jaringan dua-port.</p>
</details>

<details>
<summary><h3>B. Faktor K Rollett dan Determinan Delta</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung faktor K Rollett dan determinan Delta dari parameter S kompleks, lalu menguji syarat stabilitas tanpa syarat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna faktor kestabilan Rollett untuk jaringan dua-port.</li>
<li>Hubungan faktor K dengan determinan jaringan Delta.</li>
<li>Interpretasi hasil hitung sebagai kriteria yang harus diperiksa bersama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$K$ adalah faktor stabilitas Rollett yang tidak berdimensi, dan $\Delta$ adalah determinan matriks parameter S. Tanda bintang pada $S^*$ menyatakan konjugat kompleks; $|\cdot|$ menyatakan magnitudo. Kriteria Rollett untuk stabilitas tanpa syarat mensyaratkan $K\gt 1$ sekaligus $|\Delta|\lt 1$. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $K=\frac{1-|S_{11}|^2-|S_{22}|^2+|\Delta|^2}{2|S_{12}S_{21}|}$ dengan $\Delta=S_{11}S_{22}-S_{12}S_{21}$. Prosedurnya: hitung perkalian kompleks untuk $\Delta$, tentukan magnitudo dan kuadrat magnitudo setiap parameter, masukkan semuanya ke persamaan K, kemudian periksa kedua syarat Rollett. Jika $S_{12}S_{21}=0$, bentuk rasio tersebut tidak dapat diterapkan langsung dan kasus jaringan perlu ditangani sesuai modelnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan data $S_{11}=0{,}50$, $S_{22}=0{,}40$, $S_{21}=3{,}00$, dan $S_{12}=0{,}05$ dari subbab 5A, pembilang K adalah $1-0{,}25-0{,}16+0{,}0025=0{,}5925$, sedangkan penyebutnya $2(0{,}05)(3)=0{,}30$. Maka $K=1{,}975$ dan $|\Delta|=0{,}05$; kedua syarat terpenuhi. Latihan: gunakan $S_{11}=0{,}60$, $S_{22}=0{,}50$, $S_{21}=2{,}5$, dan $S_{12}=0{,}10$ untuk menghitung K serta menentukan apakah kedua syarat Rollett terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Analisis ini menggunakan parameter S linear, bukan parameter S dalam dB langsung. Dampak kestabilan terhadap gain, matching, dan noise figure dibahas sebagai konsekuensi desain, bukan sebagai pengganti pengukuran kinerja tersebut.</p>
<h4>Keterkaitan</h4>
<p>Hasil K pada subbab ini dapat dibandingkan dengan parameter mu pada 5C. Penerapan kriteria pada impedansi sumber dan beban dibahas pada 5D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan magnitudo dB untuk suku kuadrat pada persamaan K menghasilkan nilai yang salah; konversikan parameter ke magnitudo linear terlebih dahulu. Kesalahan lain ialah menyatakan stabil tanpa syarat hanya karena $K\gt 1$, tanpa menguji $|\Delta|\lt 1$.</p>
</details>

<details>
<summary><h3>C. Parameter Mu dan Margin Kestabilan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung parameter mu dan mu-prima untuk menilai jarak kestabilan jaringan dua-port terhadap batas osilasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter mu sebagai ukuran kestabilan yang mempertimbangkan refleksi dan umpan balik dua-port.</li>
<li>Penggunaan mu-prima sebagai pemeriksaan dari sisi keluaran.</li>
<li>Perbandingan hasil mu dengan kriteria Rollett tanpa mencampur definisi keduanya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mu$ dan $\mu'$ adalah parameter kestabilan tanpa dimensi untuk pemeriksaan dari sisi masukan dan keluaran. Nilai keduanya yang lebih besar dari satu memenuhi syarat stabilitas tanpa syarat dalam definisi ini; margin dapat dinyatakan sebagai jarak nilai terhadap satu. $S_{11}^*$ dan $S_{22}^*$ adalah konjugat kompleks. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\mu=\frac{1-|S_{11}|^2}{|S_{22}-\Delta S_{11}^*|+|S_{12}S_{21}|}$ dan $\mu'=\frac{1-|S_{22}|^2}{|S_{11}-\Delta S_{22}^*|+|S_{12}S_{21}|}$. Evaluasi kedua nilai dari parameter S pada frekuensi yang sama, lalu pastikan $\mu\gt 1$ dan $\mu'\gt 1$. Nilai yang mendekati satu menunjukkan margin kestabilan yang lebih kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk data $S_{11}=0{,}50$, $S_{22}=0{,}40$, $S_{21}=3{,}00$, $S_{12}=0{,}05$, dan $\Delta=0{,}05$, diperoleh $\mu=0{,}75/(|0{,}40-0{,}025|+0{,}15)=1{,}429$ serta $\mu'=0{,}84/(|0{,}50-0{,}020|+0{,}15)=1{,}333$. Keduanya lebih besar dari satu. Latihan: hitung mu dan mu-prima untuk parameter S pada soal latihan 5B, lalu bandingkan hasilnya dengan uji Rollett.</p>
<h4>Batas Cakupan</h4>
<p>Parameter mu digunakan di sini untuk jaringan dua-port linear kecil-sinyal. Analisis kestabilan nonlinear besar-sinyal, termasuk kondisi osilasi akibat perubahan bias atau pemanasan, berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 5B memperkenalkan K dan Delta yang diperlukan dalam persamaan mu. Subbab 5D menghubungkan hasil mu dengan lingkaran kestabilan serta pemilihan terminasi.</p>
<h4>Kesalahan umum</h4>
<p>Menukar susunan $S_{11}$ dan $S_{22}$ pada rumus mu-prima dapat memberi kesimpulan yang tidak konsisten. Menganggap nilai mu besar sebagai ukuran gain atau noise figure juga keliru karena mu mengukur kestabilan.</p>
</details>

<details>
<summary><h3>D. Lingkaran Kestabilan dan Impedansi Terminasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan wilayah koefisien refleksi sumber atau beban yang berpotensi tidak stabil dari lingkaran kestabilan masukan dan keluaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemetaan batas kestabilan pada bidang koefisien refleksi kompleks.</li>
<li>Hubungan terminasi pasif 50 ohm dengan titik pusat bidang refleksi.</li>
<li>Penggunaan lingkaran sebagai alat diagnosis ketika jaringan tidak memenuhi kriteria stabil tanpa syarat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Gamma_S$ dan $\Gamma_L$ adalah koefisien refleksi sumber dan beban pada bidang referensi dua-port. Lingkaran kestabilan menandai batas tempat bagian real impedansi masuk atau keluar mencapai nol; sisi stabil harus ditentukan melalui titik uji. Koefisien refleksi 0 bersesuaian dengan terminasi yang cocok terhadap $Z_0=50$ ohm. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk lingkaran kestabilan beban, pusatnya ialah $C_L=\frac{(S_{22}-\Delta S_{11}^*)^*}{|S_{22}|^2-|\Delta|^2}$ dan jari-jarinya $r_L=\frac{|S_{12}S_{21}|}{\left||S_{22}|^2-|\Delta|^2\right|}$. Untuk lingkaran sumber, $C_S=\frac{(S_{11}-\Delta S_{22}^*)^*}{|S_{11}|^2-|\Delta|^2}$ dan $r_S=\frac{|S_{12}S_{21}|}{\left||S_{11}|^2-|\Delta|^2\right|}$. Gambar lingkaran pada bidang kompleks, uji titik $\Gamma=0$ melalui impedansi masuk atau keluar, kemudian tandai sisi stabil. Bila penyebut pusat nol, gunakan bentuk batas yang sesuai dan jangan menerapkan rumus pusat secara langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk data pada 5B, pusat lingkaran beban adalah $C_L=(0{,}40-0{,}025)/(|0{,}40|^2-|0{,}05|^2)=2{,}381$ dan jari-jarinya $r_L=0{,}15/(0{,}16-0{,}0025)=0{,}952$. Karena jarak pusat ke titik asal adalah $2{,}381 \gt r_L$, titik $\Gamma_L=0$ berada di luar lingkaran; verifikasi sisi stabil tetap dilakukan dengan menghitung kondisi jaringan pada titik uji, bukan hanya membaca posisi geometris. Latihan: hitung $C_S$ dan $r_S$ untuk parameter yang sama, lalu tentukan sisi stabil dengan menguji $\Gamma_S=0$.</p>
<h4>Batas Cakupan</h4>
<p>Lingkaran diterapkan pada impedansi terminasi yang direpresentasikan oleh koefisien refleksi pada bidang referensi. Rancangan antena, pola radiasi, dan pencocokan feed antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Lingkaran memperinci kondisi yang diringkas oleh K dan mu pada 5B–5C. Subbab 5E menggunakan hasil pemeriksaan ini dalam alur desain LNA dan tahap RF sebelum mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan sisi stabil hanya dari posisi titik 50 ohm tanpa menghitung kondisi uji dapat membalik interpretasi lingkaran. Penggunaan nilai parameter S dari frekuensi atau bidang referensi yang berbeda juga membuat lingkaran tidak sah.</p>
</details>

<details>
<summary><h3>E. Penerapan Kestabilan pada LNA dan Tahap RF Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prosedur verifikasi kestabilan per frekuensi untuk LNA dan tahap RF yang terhubung ke mixer, sambil mempertahankan sasaran gain, noise figure, dan impedansi 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan K, Delta, mu, dan mu-prima pada rentang frekuensi operasi serta di luar pita yang relevan.</li>
<li>Pengaruh jaringan stabilisasi terhadap gain, matching, dan noise figure LNA.</li>
<li>Verifikasi ulang kestabilan setelah tahap RF dihubungkan ke beban masukan mixer yang nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_T$ menyatakan transducer gain dalam dB, $NF$ menyatakan noise figure dalam dB, dan $Z_0$ adalah impedansi sistem 50 ohm. LNA dalam cakupan buku menargetkan gain 20–30 dB dan $NF$ kurang dari 1 dB. Mixer mengubah frekuensi sinyal melalui pencampuran; impedansi masuknya pada port RF dapat memengaruhi terminasi tahap sebelumnya. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12; Razavi (2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur atau simulasikan parameter S dua-port dengan bidang referensi dan bias yang ditetapkan. Pada setiap frekuensi, hitung $\Delta$, K, mu, dan mu-prima; catat frekuensi yang gagal memenuhi $K\gt 1$ dan $|\Delta|\lt 1$ atau $\mu\gt 1$ dan $\mu'\gt 1$. Periksa terminasi aktual, termasuk masukan RF mixer, lalu evaluasi ulang parameter S jaringan gabungan. Jika diperlukan elemen stabilisasi, ulangi pemeriksaan gain, matching 50 ohm, dan noise figure; jangan menganggap perbaikan kestabilan otomatis mempertahankan $G_T$ atau $NF$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah LNA memiliki $G_T=24$ dB dan $NF=0{,}8$ dB pada titik kerja yang dirancang, tetapi pada satu frekuensi dekat batas pita hasil ukur menunjukkan $\mu=0{,}96$. Kondisi ini belum memenuhi kriteria stabilitas tanpa syarat meskipun sasaran gain dan noise figure tercapai; terminasi dan jaringan stabilisasi perlu ditinjau, kemudian seluruh kriteria serta kinerja diukur ulang. Latihan: susun tabel evaluasi untuk lima frekuensi yang mencatat K, $|\Delta|$, mu, mu-prima, gain, dan noise figure setelah port RF mixer dipasang.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menghubungkan kestabilan dengan sasaran LNA dan port RF mixer, tetapi tidak membahas teori konversi mixer secara rinci, pengukuran noise figure secara prosedural, ataupun sistem antena. Analisis berfokus pada jaringan RF berbasis impedansi acuan 50 ohm.</p>
<h4>Keterkaitan</h4>
<p>Subbab 5A–5D menyediakan kriteria dan alat analisis yang diterapkan di sini. Hasil verifikasi menjadi masukan bagi tahap perancangan matching, bias, dan pengujian perangkat pada bab-bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Mengoptimalkan gain atau noise figure pada satu frekuensi tanpa memeriksa kestabilan di rentang frekuensi yang lebih luas dapat menyisakan kondisi osilasi di luar pita. Menggunakan terminasi 50 ohm ideal ketika masukan mixer nyata memiliki koefisien refleksi berbeda juga dapat menutupi masalah kestabilan.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Penguatan Daya RF: GT, Gp, Ga, dan Lingkaran Penguatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan penguatan transduser, penguatan daya, dan penguatan daya tersedia pada rangkaian dua-port RF, lalu menggunakan lingkaran penguatan untuk memilih impedansi terminasi. Analisis memakai impedansi acuan 50 Ω dan mendukung perancangan LNA dengan gain 20–30 dB serta noise figure kurang dari 1 dB; pembahasan mixer dibatasi pada pengaruh terminasi terhadap konversi frekuensi, tanpa membahas antena.</p>

<details>
<summary><h3>A. Model Daya dan Notasi Penguatan Dua-Port</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi daya masukan, daya keluaran, dan daya tersedia yang diperlukan untuk menghitung tiga jenis penguatan dua-port.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model sumber dengan daya tersedia $P_{avs}$ dan koefisien refleksi sumber $\Gamma_S$.</li>
<li>Daya yang diterima port masukan, daya beban $P_L$, dan daya tersedia pada keluaran.</li>
<li>Peran parameter-$S$ pada frekuensi kerja dengan impedansi acuan $Z_0=50\ \Omega$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{avs}$ adalah daya maksimum yang dapat disalurkan sumber ke beban konjugatnya, dalam watt; $P_{in}$ adalah daya yang diterima port masukan, $P_L$ adalah daya yang diserap beban, dan $P_{av,out}$ adalah daya tersedia pada port keluaran. Koefisien refleksi kompleks $\Gamma_S$ dan $\Gamma_L$ tidak berdimensi. Parameter-$S$ ditulis $S_{ij}$ untuk impedansi acuan 50 Ω. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk impedansi referensi real $Z_0$, koefisien refleksi beban ialah $\Gamma_L=(Z_L-Z_0)/(Z_L+Z_0)$. Daya yang diterima beban berkaitan dengan gelombang keluar port 2 melalui $P_L=|b_2|^2(1-|\Gamma_L|^2)$ dalam normalisasi gelombang daya. Tetapkan frekuensi, $Z_0$, parameter-$S$, dan terminasi terlebih dahulu; kemudian hitung daya yang sesuai dengan definisi penguatan yang hendak dilaporkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_0=50\ \Omega$ dan $Z_L=100\ \Omega$, diperoleh $\Gamma_L=1/3$ dan $1-|\Gamma_L|^2=8/9$. Jadi, 8/9 dari daya gelombang datang di port 2 diserap beban. Latihan: hitung $\Gamma_L$ dan fraksi daya terserap untuk $Z_L=25+j25\ \Omega$ pada $Z_0=50\ \Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan definisi daya dan referensi gelombang untuk jaringan dua-port. Pembahasan tidak mencakup perancangan antena, kalibrasi alat ukur, atau model noise transistor secara terperinci.</p>
<h4>Keterkaitan</h4>
<p>Notasi ini menjadi landasan definisi $G_T$, $G_P$, dan $G_A$ pada Subbab 6B, serta digunakan kembali saat membaca lingkaran penguatan pada Subbab 6D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan daya tersedia sumber dengan daya yang benar-benar diterima port masukan dapat menghasilkan rasio penguatan yang salah. Koefisien refleksi juga harus dinyatakan terhadap impedansi acuan yang sama dengan parameter-$S$.</p>
</details>

<details>
<summary><h3>B. Penguatan Transduser $G_T$ dan Penguatan Daya $G_P$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung $G_T$ dan $G_P$ dari daya rangkaian serta menjelaskan pengaruh mismatch sumber dan beban terhadap masing-masing rasio.</p>
<h4>Poin bahasan</h4>
<ul>
<li>$G_T$ membandingkan daya beban dengan daya tersedia sumber.</li>
<li>$G_P$ membandingkan daya beban dengan daya yang diterima port masukan.</li>
<li>Rasio tersebut dapat berbeda ketika terjadi mismatch pada sumber atau beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penguatan transduser didefinisikan sebagai $G_T=P_L/P_{avs}$, sedangkan penguatan daya didefinisikan sebagai $G_P=P_L/P_{in}$. Keduanya besaran linear tanpa satuan; nilai desibelnya dihitung dengan $10\log_{10}(G)$. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jaringan dua-port dengan terminasi $\Gamma_S$ dan $\Gamma_L$, definisikan $\Delta=S_{11}S_{22}-S_{12}S_{21}$. Penguatan transduser ialah $G_T=\frac{(1-|\Gamma_S|^2)|S_{21}|^2(1-|\Gamma_L|^2)}{|(1-S_{11}\Gamma_S)(1-S_{22}\Gamma_L)-S_{12}S_{21}\Gamma_S\Gamma_L|^2}$. Untuk menghitung $G_P$, terlebih dahulu hitung $\Gamma_{in}=S_{11}+\frac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}$, lalu gunakan $G_P=\frac{|S_{21}|^2(1-|\Gamma_L|^2)}{|1-S_{22}\Gamma_L|^2(1-|\Gamma_{in}|^2)}$. Konversi ke desibel dilakukan setelah nilai linear diperoleh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $P_{avs}=1\ \mathrm{mW}$, $P_{in}=0{,}8\ \mathrm{mW}$, dan $P_L=10\ \mathrm{mW}$, maka $G_T=10$ atau 10 dB, sedangkan $G_P=12{,}5$ atau sekitar 10,97 dB. Latihan: dengan $P_{avs}=2\ \mathrm{mW}$, $P_{in}=1{,}6\ \mathrm{mW}$, dan $P_L=16\ \mathrm{mW}$, hitung kedua penguatan dalam dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas definisi dan evaluasi penguatan daya untuk jaringan dua-port linear pada satu frekuensi. Distorsi, kompresi, dan gain konversi mixer tidak dihitung sebagai penguatan dua-port linear.</p>
<h4>Keterkaitan</h4>
<p>$G_T$ dan $G_P$ memakai dasar daya yang telah ditetapkan pada Subbab 6A. Subbab 6C melengkapi perbandingan dengan penguatan daya tersedia $G_A$.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $P_{avs}$ sebagai penyebut $G_P$ mencampuradukkan definisi dengan $G_T$. Mengubah rasio daya ke dB memakai $20\log_{10}$ juga keliru; rasio daya memakai $10\log_{10}$.</p>
</details>

<details>
<summary><h3>C. Penguatan Daya Tersedia $G_A$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan $G_A$ dari daya tersedia pada keluaran dan membedakannya dari daya yang benar-benar diserap beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>$G_A$ mengacu pada daya tersedia jaringan, bukan selalu daya aktual pada beban.</li>
<li>Impedansi sumber menentukan daya yang diterima masukan dan kondisi keluaran tersedia.</li>
<li>Perbandingan $G_A$ dengan $G_T$ menunjukkan pengaruh mismatch beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penguatan daya tersedia adalah $G_A=P_{av,out}/P_{avs}$, dengan $P_{av,out}$ sebagai daya maksimum yang dapat disalurkan keluaran jaringan ke beban konjugat. $G_A$ adalah rasio linear tanpa satuan, atau dinyatakan dalam dB menggunakan $10\log_{10}(G_A)$. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk parameter-$S$ dua-port dan sumber $\Gamma_S$, hitung $\Gamma_{out}=S_{22}+\frac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}$. Kemudian $G_A=\frac{|S_{21}|^2(1-|\Gamma_S|^2)}{|1-S_{11}\Gamma_S|^2(1-|\Gamma_{out}|^2)}$. Persamaan mengasumsikan kondisi pasif daya tersedia yang terdefinisi, termasuk $|\Gamma_{out}| \lt 1$. Bandingkan hasil dengan $G_T$ pada beban aktual; keduanya sama ketika beban menerima daya tersedia keluaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $P_{avs}=1\ \mathrm{mW}$ dan daya tersedia keluaran $P_{av,out}=20\ \mathrm{mW}$, maka $G_A=20$, setara sekitar 13,01 dB. Bila beban aktual hanya menyerap $16\ \mathrm{mW}$, $G_T=16$ atau sekitar 12,04 dB. Latihan: hitung $G_A$ dalam dB untuk $P_{avs}=0{,}5\ \mathrm{mW}$ dan $P_{av,out}=5\ \mathrm{mW}$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada daya tersedia dalam kondisi sinyal kecil dan parameter-$S$ yang diketahui. Pengaruh temperatur, noise figure, dan stabilitas dibahas sebagai persyaratan sistem, bukan diturunkan dalam persamaan $G_A$.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi $G_T$ dan $G_P$ dari Subbab 6B. Perbedaan ketiga definisi tersebut mendasari interpretasi kurva gain konstan di Subbab 6D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $G_A$ selalu sama dengan $G_T$ mengabaikan mismatch beban. Perhitungan $G_A$ juga menjadi tidak bermakna sebagai daya tersedia pasif bila kondisi keluaran tidak memenuhi batas kestabilan yang sesuai.</p>
</details>

<details>
<summary><h3>D. Lingkaran Penguatan pada Bidang Koefisien Refleksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan lingkaran gain konstan untuk memilih terminasi sumber atau beban yang memenuhi target penguatan pada bidang Smith.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lingkaran penguatan menyatakan himpunan koefisien refleksi yang menghasilkan gain tertentu.</li>
<li>Lingkaran gain beban dan gain sumber harus dibaca sesuai definisi penguatan yang digunakan.</li>
<li>Pendekatan unilateral menyederhanakan bentuk lingkaran, tetapi mengabaikan transmisi balik $S_{12}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lingkaran gain konstan adalah lokus nilai kompleks $\Gamma_L$ atau $\Gamma_S$ yang menghasilkan nilai penguatan tertentu. Untuk pendekatan unilateral, diasumsikan $S_{12}\approx0$; lingkaran gain daya beban memakai $G_{P,u}=|S_{21}|^2(1-|\Gamma_L|^2)/|1-S_{22}\Gamma_L|^2$. Subskrip $u$ menandai pendekatan unilateral. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $g=G_{P,u}/|S_{21}|^2$ dan $s=|S_{22}|$. Untuk $s\ne0$, persamaan lingkarannya ialah $|\Gamma_L-C_L|=r_L$, dengan pusat $C_L=\frac{g S_{22}^{*}}{1+s^2g}$ dan jari-jari $r_L=\frac{\sqrt{1-(1-s^2)g}}{1+s^2g}$. Langkah kerja: normalisasikan target gain untuk memperoleh $g$, hitung pusat dan jari-jari, lalu pilih titik $\Gamma_L$ di dalam batas pasif $|\Gamma_L|\lt1$. Jika $S_{12}$ tidak dapat diabaikan, gunakan persamaan gain dua-port lengkap dan buat lokus dengan menyelesaikan persamaan untuk berbagai nilai fase $\Gamma_L$; jangan gunakan lingkaran unilateral sebagai hasil eksak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan $|S_{21}|^2=100$, $S_{22}=0{,}2$, dan target $G_{P,u}=50$, sehingga $g=0{,}5$. Diperoleh $C_L=(0{,}5\times0{,}2)/(1+0{,}04\times0{,}5)\approx0{,}098$ dan $r_L=\sqrt{1-0{,}96\times0{,}5}/1{,}02\approx0{,}707$. Latihan: hitung $C_L$ dan $r_L$ untuk $S_{22}=0{,}3$, $|S_{21}|^2=64$, dan target $G_{P,u}=32$.</p>
<h4>Batas Cakupan</h4>
<p>Lingkaran eksplisit pada subbab ini memakai pendekatan unilateral untuk gain daya beban. Lingkaran eksak pada jaringan bilateral, optimasi noise, serta pemetaan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan lingkaran memakai definisi penguatan Subbab 6B dan notasi Subbab 6A. Hasil pemilihan terminasi diterapkan sebagai keputusan desain pada Subbab 6E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai gain linear pada persamaan yang memerlukan nilai dB atau sebaliknya menggeser lingkaran secara besar. Mengabaikan $S_{12}$ tanpa memeriksa besarnya dapat membuat titik desain meleset dari gain dua-port sebenarnya.</p>
</details>

<details>
<summary><h3>E. Pemilihan Gain untuk LNA dan Terminasi Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan prosedur pemilihan terminasi yang memenuhi sasaran gain LNA sambil memeriksa batas noise dan menjelaskan penggunaan konsep gain pada mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gain LNA ditentukan dari definisi yang konsisten dan diverifikasi pada impedansi acuan 50 Ω.</li>
<li>Pencapaian gain 20–30 dB harus dievaluasi bersama sasaran noise figure kurang dari 1 dB.</li>
<li>Pada mixer, gain konversi membandingkan daya keluaran frekuensi antara dengan daya masukan RF dan bukan identik dengan gain dua-port pada frekuensi yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_T$ menyatakan rasio daya beban terhadap daya tersedia sumber, sedangkan noise figure $NF$ mengukur degradasi rasio sinyal terhadap noise dan dilaporkan dalam dB. Gain konversi mixer $G_C$ didefinisikan di sini sebagai $P_{IF}/P_{RF}$ untuk port dan kondisi terminasi yang dinyatakan; satuannya rasio daya atau dB. Sumber: Gonzalez (1997), Bab 3; Pozar (2011), Bab 12; Maas (1992), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk LNA, tetapkan frekuensi dan $Z_0=50\ \Omega$, gunakan parameter-$S$ terukur untuk menghitung $G_T$, lalu uji terminasi kandidat pada lingkaran gain yang sesuai. Verifikasi gain target dalam rentang 20–30 dB dan ukur atau evaluasi noise figure terhadap sasaran $NF \lt 1\ \mathrm{dB}$ pada kondisi sumber yang sama. Untuk mixer, nyatakan frekuensi RF, LO, dan IF serta terminasi tiap port sebelum menghitung $G_C=10\log_{10}(P_{IF}/P_{RF})$; jangan menafsirkan $G_C$ sebagai $G_T$ dua-port pada frekuensi tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah LNA menghasilkan $P_{avs}=0{,}1\ \mathrm{mW}$ dan $P_L=10\ \mathrm{mW}$ pada terminasi terukur, sehingga $G_T=100$ atau 20 dB. Hasil gain memenuhi batas bawah sasaran, tetapi rancangan hanya memenuhi spesifikasi bila pengukuran noise figure juga menunjukkan nilai kurang dari 1 dB. Latihan: jika mixer menerima $-10\ \mathrm{dBm}$ RF dan menghasilkan $-14\ \mathrm{dBm}$ IF, hitung gain konversinya dan tuliskan dua kondisi terminasi yang harus dicatat.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menghubungkan penguatan dua-port dengan spesifikasi LNA dan terminasi mixer. Tidak membahas topologi antena, sintesis rangkaian pencocok secara terperinci, mekanisme noise mixer, atau analisis harmonik konversi.</p>
<h4>Keterkaitan</h4>
<p>Prosedur memakai definisi $G_T$, $G_P$, dan $G_A$ dari Subbab 6B–6C serta pemilihan terminasi dari Subbab 6D. Parameter noise dan konversi frekuensi menjadi batas antarmuka dengan pembahasan LNA dan mixer pada bab lain.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan gain LNA tanpa menyebut definisi penguatan dan terminasi membuat angka tidak dapat dibandingkan secara sah. Menganggap gain konversi mixer sebagai gain penguat RF mengabaikan perubahan frekuensi dan definisi port daya.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Parameter Derau Dua-Port, Friis, dan Lingkaran Noise Figure</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan model derau dua-port dengan perancangan dan evaluasi LNA serta mixer pada sistem RF berimpedansi acuan 50 ohm. Parameter derau, persamaan Friis, dan lingkaran noise figure digunakan untuk menilai kompromi pencocokan sumber, target noise figure kurang dari 1 dB, dan penguatan LNA 20–30 dB sebelum konversi frekuensi oleh mixer.</p>

<details>
<summary><h3>A. Faktor Derau dan Model Dua-Port</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung faktor derau dua-port dari rasio daya derau masukan dan keluaran untuk kondisi sumber serta suhu acuan yang dinyatakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi faktor derau linear dan noise figure dalam desibel.</li>
<li>Model dua-port dengan daya derau masukan dan derau tambahan perangkat.</li>
<li>Hubungan suhu derau ekuivalen dengan faktor derau pada suhu acuan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>F adalah faktor derau tanpa satuan; NF adalah noise figure dalam dB; SNR<sub>in</sub> dan SNR<sub>out</sub> adalah rasio daya sinyal terhadap daya derau pada masukan dan keluaran; T<sub>0</sub> adalah suhu acuan 290 K; T<sub>e</sub> adalah suhu derau ekuivalen dalam K. Sumber: Gonzalez (1997), Bab 4; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $F=\mathrm{SNR}_{in}/\mathrm{SNR}_{out}$ dan $\mathrm{NF}=10\log_{10}(F)$. Untuk model derau ekuivalen, $F=1+T_e/T_0$. Hitung SNR pada kedua bidang acuan, bentuk rasionya, lalu konversikan F ke dB; suhu acuan dan lebar pita harus sama pada perbandingan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika SNR masukan 30 dB dan SNR keluaran 29,2 dB, maka $F=10^{(30-29,2)/10}=1,202$ dan NF = 0,80 dB. Latihan: tentukan T<sub>e</sub> untuk perangkat dengan NF = 0,65 dB pada T<sub>0</sub> = 290 K.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup definisi dan model derau perangkat dua-port; perancangan jaringan pencocok terperinci, karakterisasi antena, dan analisis derau osilator berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar parameter derau dua-port pada Subbab 7B dan perhitungan kaskade LNA-mixer pada Subbab 7D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengurangkan nilai NF dalam dB secara langsung atau mencampur suhu acuan yang berbeda tanpa koreksi.</p>
</details>

<details>
<summary><h3>B. Parameter Derau Dua-Port dan Impedansi Sumber</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan faktor derau dua-port pada koefisien refleksi sumber tertentu menggunakan parameter derau perangkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter F<sub>min</sub>, Γ<sub>opt</sub>, dan R<sub>n</sub>.</li>
<li>Pengaruh koefisien refleksi sumber terhadap faktor derau.</li>
<li>Perbedaan kondisi derau minimum dengan pencocokan daya maksimum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>F<sub>min</sub> adalah faktor derau minimum linear; Γ<sub>opt</sub> adalah koefisien refleksi sumber kompleks yang menghasilkan F<sub>min</sub>; R<sub>n</sub> adalah resistansi derau dalam ohm; Γ<sub>s</sub> adalah koefisien refleksi sumber; Z<sub>0</sub> adalah impedansi acuan, di sini 50 ohm. Sumber: Gonzalez (1997), Bab 4; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk parameter yang dinyatakan terhadap Z<sub>0</sub>, gunakan $F=F_{min}+\frac{4R_n}{Z_0}\frac{|\Gamma_s-\Gamma_{opt}|^2}{(1-|\Gamma_s|^2)|1+\Gamma_{opt}|^2}$. Pastikan F<sub>min</sub> linear, R<sub>n</sub> dan Z<sub>0</sub> memakai satuan yang sama, serta koefisien refleksi dinyatakan pada bidang acuan yang sama. Substitusikan Γ<sub>s</sub>, hitung F, lalu ubah menjadi NF dengan $10\log_{10}(F)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil F<sub>min</sub> = 0,15 dB, R<sub>n</sub> = 5 ohm, Z<sub>0</sub> = 50 ohm, Γ<sub>opt</sub> = 0,30∠30° dan Γ<sub>s</sub> = Γ<sub>opt</sub>. Hasilnya F = 10<sup>0,15/10</sup> = 1,035 dan NF = 0,15 dB. Latihan: hitung NF jika Γ<sub>s</sub> = 0,20∠30° dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas hubungan sumber dan derau transistor pada port RF 50 ohm; detail ekstraksi parameter dari wafer dan rangkaian pencocok fisik tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Parameter pada subbab ini menjadi masukan konstruksi lingkaran noise figure pada Subbab 7C dan pemilihan impedansi sumber untuk LNA.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Γ<sub>opt</sub> dengan koefisien refleksi untuk penguatan maksimum dapat menghasilkan pencocokan yang tidak memenuhi target derau.</p>
</details>

<details>
<summary><h3>C. Lingkaran Noise Figure pada Bidang Γ<sub>s</sub></h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pusat dan jari-jari lingkaran noise figure untuk batas NF yang ditentukan pada bidang koefisien refleksi sumber.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontur faktor derau konstan pada bidang Γ<sub>s</sub>.</li>
<li>Makna geometris F<sub>min</sub>, pusat lingkaran, dan radius.</li>
<li>Penggunaan kontur untuk memilih pencocokan sumber yang memenuhi target NF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>N adalah parameter kontur tanpa satuan; C<sub>F</sub> adalah pusat lingkaran kompleks; ρ<sub>F</sub> adalah radius lingkaran. F adalah batas faktor derau linear, sedangkan F<sub>min</sub>, R<sub>n</sub>, Γ<sub>opt</sub>, dan Z<sub>0</sub> mengikuti definisi Subbab 7B. Sumber: Gonzalez (1997), Bab 4; Razavi (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk batas F yang lebih besar dari F<sub>min</sub>, hitung $N=\frac{(F-F_{min})|1+\Gamma_{opt}|^2}{4R_n/Z_0}$. Kemudian $C_F=\frac{\Gamma_{opt}}{1+N}$ dan $\rho_F=\frac{\sqrt{N(N+1-|\Gamma_{opt}|^2)}}{1+N}$. Plot kontur dengan $|\Gamma_s-C_F|=\rho_F$; daerah di dalamnya memenuhi batas derau tersebut, dengan syarat pasifitas sumber $|\Gamma_s|\lt 1$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Γ<sub>opt</sub> = 0,30∠0°, R<sub>n</sub>/Z<sub>0</sub> = 0,10, F<sub>min</sub> = 1, batas F = 1,10, diperoleh N = 0,4225, C<sub>F</sub> ≈ 0,211, dan ρ<sub>F</sub> ≈ 0,528. Latihan: ulangi perhitungan untuk batas NF = 0,5 dB dengan parameter perangkat yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas interpretasi dan perhitungan kontur derau; optimasi kestabilan, penguatan, dan realisasi jaringan pencocok dibatasi pada kaitannya dengan pemilihan Γ<sub>s</sub>.</p>
<h4>Keterkaitan</h4>
<p>Lingkaran dibangun dari parameter Subbab 7B; pilihan impedansi sumber yang lolos kontur diterapkan pada analisis penguatan dan kaskade di Subbab 7D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan selisih NF dalam dB sebagai F − F<sub>min</sub> menghasilkan N dan radius yang keliru; kedua nilai harus lebih dahulu dikonversi ke skala linear.</p>
</details>

<details>
<summary><h3>D. Persamaan Friis untuk Kaskade LNA dan Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung faktor derau total kaskade LNA dan mixer berdasarkan faktor derau serta penguatan daya tiap tahap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penjumlahan kontribusi derau tahap berikutnya yang dirujuk ke masukan.</li>
<li>Pengaruh penguatan LNA terhadap derau mixer.</li>
<li>Konversi faktor derau dan penguatan dB ke besaran linear sebelum substitusi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>F<sub>i</sub> adalah faktor derau linear tahap ke-i; G<sub>i</sub> adalah penguatan daya transduser linear tahap ke-i; F<sub>tot</sub> adalah faktor derau total. Untuk mixer, NF merujuk pada kondisi konversi frekuensi dan bidang acuan yang ditetapkan. Sumber: Razavi (2012), Bab 5; Gonzalez (1997), Bab 4; Maas (1992), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kaskade, $F_{tot}=F_1+\frac{F_2-1}{G_1}+\frac{F_3-1}{G_1G_2}+\cdots$. Ubah setiap NF menjadi $F_i=10^{NF_i/10}$ dan setiap penguatan menjadi $G_i=10^{G_{i,dB}/10}$; hitung suku berurutan, jumlahkan, lalu konversi F<sub>tot</sub> ke dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>LNA dengan NF 0,70 dB dan penguatan 20 dB diikuti mixer dengan NF 10 dB menghasilkan $F_{tot}=10^{0,07}+(10-1)/100=1,265$, sehingga NF total ≈ 1,02 dB. Latihan: tentukan NF total jika penguatan LNA dinaikkan menjadi 25 dB, dengan NF LNA dan mixer tetap.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup kaskade pita RF hingga tahap mixer dan penggunaan penguatan konversi yang sesuai; perancangan rangkaian pembangkit LO serta analisis respons kanal setelah mixer dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan menggunakan F dan G dari Subbab 7A serta hasil pemilihan Γ<sub>s</sub> pada Subbab 7B–7C; Subbab 7E mengaitkannya dengan pengukuran NF.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan penguatan dalam dB langsung ke penyebut persamaan Friis atau mengabaikan rugi pasif di antara tahap dapat meremehkan NF total.</p>
</details>

<details>
<summary><h3>E. Pengukuran dan Verifikasi Noise Figure</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan pengukuran NF dua-port yang memisahkan kontribusi perangkat dari ketidakpastian bidang acuan dan sistem ukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran NF dengan metode sumber derau dan faktor Y.</li>
<li>Pengaruh rugi kabel, konektor, dan ketidakcocokan impedansi 50 ohm.</li>
<li>Verifikasi konsistensi hasil dengan parameter derau dan perhitungan Friis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Y adalah rasio daya keluaran pada keadaan sumber derau panas dan dingin; ENR adalah excess noise ratio sumber derau dalam dB; T<sub>h</sub> dan T<sub>c</sub> adalah suhu derau sumber panas dan dingin dalam K. Sumber: Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1, 5952-8255E); Keysight Technologies, Minimize Noise Figure Uncertainties (AN 5989-8056).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam model dua suhu, $Y=P_h/P_c$ dan $T_e=(T_h-YT_c)/(Y-1)$, dengan daya diukur pada bandwidth dan penguatan yang sama. Hitung $F=1+T_e/T_0$, kemudian NF dalam dB. Kalibrasikan bidang acuan, masukkan rugi pasif sebelum perangkat secara benar, dan dokumentasikan ENR, frekuensi, bandwidth, serta kondisi pencocokan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika T<sub>h</sub> = 900 K, T<sub>c</sub> = 290 K, dan Y = 2,00, maka T<sub>e</sub> = 320 K, F = 2,103, dan NF ≈ 3,23 dB. Latihan: dengan suhu sumber sama, hitung T<sub>e</sub> dan NF untuk Y = 3,00.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi NF pada port RF 50 ohm dan ketidakpastian pengukuran; pengukuran antena, karakterisasi medan, dan prosedur kalibrasi internal instrumen tertentu berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Hasil ukur memvalidasi model dua-port Subbab 7A–7B dan performa kaskade LNA-mixer pada Subbab 7D; data Γ<sub>opt</sub> dan R<sub>n</sub> dapat dibandingkan dengan kontur Subbab 7C.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan rugi kabel sebelum LNA atau ketidakpastian ENR dapat membuat NF terukur tampak lebih tinggi atau lebih rendah daripada nilai perangkat.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: LNA Pita Sempit Berbasis Degenerasi Sumber Induktif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas rancangan LNA pita sempit CMOS dengan induktor pada sumber untuk membantu pencocokan masukan 50 ohm tanpa resistor masukan yang menambah derau. Analisis menghubungkan pencocokan, penguatan 20–30 dB, dan sasaran noise figure kurang dari 1 dB; mixer dibahas hanya sebagai beban tahap berikutnya yang melakukan konversi frekuensi.</p>

<details>
<summary><h3>A. Prinsip Degenerasi Sumber Induktif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan impedansi masukan orde pertama penguat common-source dengan induktor sumber dan mengidentifikasi kontribusinya terhadap resistansi masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Induktor sumber menghasilkan umpan balik lokal yang bergantung pada frekuensi.</li>
<li>Bagian real impedansi masukan dapat digunakan untuk mendekati impedansi sumber 50 ohm.</li>
<li>Analisis orde pertama mengasumsikan transistor bekerja pada daerah frekuensi di sekitar resonansi dan parasitik gerbang dapat diabaikan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$g_m$ adalah transkonduktansi dalam siemens, $C_{gs}$ kapasitansi gerbang-ke-sumber dalam farad, $L_s$ induktansi sumber dalam henry, dan $\omega$ frekuensi sudut dalam radian per detik. $Z_{in}$ menyatakan impedansi masukan kompleks dalam ohm. Sumber: Lee (2004), Bab 12; Razavi (2012), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan model small-signal sederhana, impedansi masukan mendekati $Z_{in}\approx \frac{1}{j\omega C_{gs}}+j\omega(L_g+L_s)+\frac{g_mL_s}{C_{gs}}$, dengan $L_g$ induktansi seri gerbang. Langkah analisis: tentukan $g_m$ dan $C_{gs}$ pada bias kerja, hitung kontribusi resistif $R_{in}\approx g_mL_s/C_{gs}$, lalu pilih $L_g$ untuk meresonansikan bagian reaktif pada frekuensi sasaran. Model ini tidak mencakup seluruh parasitik transistor dan interkoneksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $g_m=20$ mS, $C_{gs}=0{,}5$ pF, dan $L_s=0{,}5$ nH, diperoleh $R_{in}\approx 20$ ohm. Nilai tersebut belum mencapai 50 ohm. Latihan: hitung $R_{in}$ jika $L_s=1{,}0$ nH dengan nilai $g_m$ dan $C_{gs}$ yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas model small-signal masukan LNA pita sempit; tidak membahas desain antena, jaringan distribusi RF, ataupun konversi frekuensi mixer.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan model yang dipakai pada Subbab 8B untuk menentukan komponen pencocokan; hasil pencocokan menjadi masukan analisis penguatan pada Subbab 8C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $L_s$ hanya menambah reaktansi dan mengabaikan kontribusi resistif akibat umpan balik transistor. Menggunakan model orde pertama sebagai hasil akhir tanpa memeriksa parasitik transistor pada simulasi atau pengukuran.</p>
</details>

<details>
<summary><h3>B. Pencocokan Masukan 50 Ohm pada Frekuensi Sasaran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan nilai awal $L_s$ dan $L_g$ agar bagian real masukan mendekati 50 ohm dan bagian imajiner mendekati nol pada satu frekuensi kerja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penentuan $L_s$ mengikuti resistansi masukan yang ditetapkan oleh $g_m/C_{gs}$.</li>
<li>Resonansi masukan ditetapkan melalui jumlah induktansi seri dan kapasitansi gerbang efektif.</li>
<li>Pencocokan hasil hitung perlu diverifikasi dengan parameter S dan model transistor yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_S=50$ ohm adalah resistansi acuan masukan, $f_0$ frekuensi tengah dalam hertz, dan $\omega_0=2\pi f_0$. $L_g$ dan $L_s$ dinyatakan dalam henry. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pencocokan resistif orde pertama, pilih $L_s\approx R_S C_{gs}/g_m$. Resonansi masukan memenuhi $\omega_0^2(L_g+L_s)C_{gs}\approx 1$, sehingga $L_g\approx 1/(\omega_0^2C_{gs})-L_s$. Prosedurnya: tetapkan bias transistor, ekstrak $g_m$ dan $C_{gs}$, hitung kedua induktansi, lalu optimalkan jaringan dengan model parasitik pada $f_0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R_S=50$ ohm, $g_m=20$ mS, $C_{gs}=0{,}5$ pF, dan $f_0=2{,}4$ GHz, diperoleh $L_s\approx1{,}25$ nH. Jumlah induktansi resonansi sekitar $8{,}80$ nH, sehingga nilai awal $L_g\approx7{,}55$ nH. Latihan: hitung kembali $L_s$ dan $L_g$ untuk $g_m=25$ mS dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada pencocokan masukan LNA pita sempit. Pencocokan keluaran dibahas dalam konteks penguatan, sedangkan pencocokan antena dan jaringan antena tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 8A menjelaskan asal resistansi masukan; nilai komponen hasil subbab ini digunakan pada Subbab 8C untuk mengevaluasi penguatan dan lebar pita.</p>
<h4>Kesalahan umum</h4>
<p>Memakai nilai $g_m$ dari titik bias yang berbeda dari titik operasi rancangan. Mengabaikan kapasitansi parasitik sehingga nilai $L_g$ hitung tidak menghasilkan resonansi pada frekuensi sasaran.</p>
</details>

<details>
<summary><h3>C. Penguatan dan Lebar Pita LNA Pita Sempit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi penguatan LNA pada frekuensi tengah dan mengaitkan selektivitas rangkaian resonan dengan lebar pita kerjanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penguatan bergantung pada transkonduktansi, beban efektif, dan jaringan pencocokan keluaran.</li>
<li>Penguatan terukur dinyatakan melalui parameter S atau gain transduser dengan kondisi terminasi yang ditentukan.</li>
<li>Faktor kualitas rangkaian resonan memengaruhi lebar pita dan toleransi terhadap pergeseran komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$S_{21}$ adalah parameter transmisi maju dalam kondisi acuan 50 ohm, $G_T$ gain transduser sebagai rasio daya tak berdimensi, $G_{T,\mathrm{dB}}=10\log_{10}G_T$, $f_0$ frekuensi tengah, dan $B$ lebar pita 3 dB. Sumber: Razavi (2012), Bab 5; Pozar (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan terminasi 50 ohm dan pencocokan yang memadai, gain daya dapat dilaporkan sebagai $G_{T,\mathrm{dB}}=10\log_{10}G_T$; untuk pengukuran dua-port teradaptasi, $20\log_{10}|S_{21}|$ memberikan gain transmisi dalam dB. Untuk resonator dengan faktor kualitas termuat $Q_L$, pendekatan lebar pita relatif ialah $B/f_0\approx1/Q_L$. Ukur atau simulasikan respons frekuensi, temukan puncak gain, lalu tentukan titik batas yang berada 3 dB di bawah puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $|S_{21}|=15{,}85$ pada $f_0$, gain transmisi terukur sekitar $20\log_{10}(15{,}85)=24{,}0$ dB, berada dalam sasaran 20–30 dB. Jika $f_0=2{,}4$ GHz dan $Q_L=12$, estimasi lebar pita ialah $B\approx200$ MHz. Latihan: tentukan lebar pita estimasi pada frekuensi tengah yang sama jika $Q_L=16$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penguatan dan respons frekuensi LNA, bukan desain penguat pita lebar, rantai pemancar, atau rangkaian antena. Mixer disebut hanya sebagai beban tahap berikutnya dalam rantai penerima.</p>
<h4>Keterkaitan</h4>
<p>Subbab 8B menetapkan pencocokan masukan; Subbab 8D menilai derau dari rancangan yang sama, dan Subbab 8E merangkum verifikasi terpadu sebelum LNA dihubungkan ke mixer.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan gain tegangan dengan gain daya tanpa menyatakan impedansi acuan. Menggunakan pendekatan $B/f_0\approx1/Q_L$ sebagai pengganti pengukuran ketika respons rangkaian dipengaruhi beberapa resonansi atau parasitik.</p>
</details>

<details>
<summary><h3>D. Derau dan Sasaran Noise Figure Kurang dari 1 dB</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung noise figure dari faktor derau dan menilai pengaruh resistansi sumber, bias transistor, serta tahap berikutnya terhadap sasaran NF kurang dari 1 dB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Noise figure membandingkan rasio sinyal terhadap derau pada masukan dan keluaran.</li>
<li>Derau transistor dan rugi jaringan pasif sebelum transistor menambah derau yang dirujuk ke masukan.</li>
<li>Derau mixer tahap berikutnya ditekan dampaknya pada sistem oleh penguatan LNA, tetapi tetap perlu diperhitungkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$F$ adalah faktor derau tak berdimensi, $NF=10\log_{10}F$ dalam dB, $T_0=290$ K adalah suhu acuan, dan $G_1,F_1,F_2$ masing-masing menyatakan gain linear LNA, faktor derau LNA, dan faktor derau tahap kedua. Sumber: Razavi (2012), Bab 5; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements, AN 57-1; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $F=(SNR)_{in}/(SNR)_{out}$ dan $NF=10\log_{10}F$. Untuk dua tahap berantai, $F_{\mathrm{total}}=F_1+(F_2-1)/G_1$, dengan semua faktor dan gain dinyatakan dalam bentuk linear. Konversikan nilai dB ke linear sebelum menerapkan persamaan; ukur NF dengan bidang kalibrasi dan kondisi impedansi yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika hasil ukur LNA adalah $NF_1=0{,}8$ dB, maka $F_1\approx1{,}202$. Untuk gain LNA 24 dB, $G_1\approx251{,}2$, dan mixer dengan $NF_2=8$ dB memiliki $F_2\approx6{,}31$. Persamaan Friis menghasilkan $F_{\mathrm{total}}\approx1{,}223$, atau $NF_{\mathrm{total}}\approx0{,}87$ dB. Latihan: hitung NF total jika gain LNA turun menjadi 20 dB dengan faktor derau kedua tahap tetap.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas derau LNA dan kontribusi tahap mixer berikutnya melalui persamaan kaskade. Implementasi internal mixer, pengukuran antena, serta analisis derau sistem antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 8C menyediakan nilai gain LNA untuk persamaan Friis. Subbab 8E menggunakan sasaran derau ini dalam pemeriksaan rancangan dan pengukuran akhir.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan nilai NF dalam dB secara langsung pada persamaan Friis. Mengabaikan rugi jaringan pasif sebelum transistor, yang dapat meningkatkan derau efektif pada masukan.</p>
</details>

<details>
<summary><h3>E. Alur Verifikasi Rancangan dan Pengukuran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan urutan verifikasi LNA agar pencocokan masukan, gain 20–30 dB, dan NF kurang dari 1 dB diperiksa pada titik bias serta kondisi pengukuran yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Validasi model transistor dan titik bias sebelum optimasi jaringan induktif.</li>
<li>Periksa parameter S, stabilitas, dan respons frekuensi pada acuan 50 ohm.</li>
<li>Ukur NF dengan kalibrasi yang sesuai dan dokumentasikan ketidakpastian pengukuran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$S_{11}$ adalah koefisien refleksi masukan, $S_{21}$ transmisi maju, $NF$ noise figure, dan $Z_0=50$ ohm impedansi acuan. $\Gamma$ menyatakan koefisien refleksi kompleks. Sumber: Lee (2004), Bab 12; Razavi (2012), Bab 5; Keysight Technologies, Minimize Noise Figure Uncertainties, AN 5989-8056.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk terminasi acuan resistif, $S_{11}=(Z_{in}-Z_0)/(Z_{in}+Z_0)$. Prosedur: tetapkan bias; simulasikan pencocokan dan kestabilan; verifikasi $S_{11}$ serta $S_{21}$ pada rentang frekuensi; ukur NF setelah kalibrasi bidang ukur; ulangi pemeriksaan pada kondisi suhu dan bias yang dicatat. Nilai $S_{21}$ dalam dB dan NF harus dibandingkan dengan sasaran pada frekuensi tengah dan rentang kerja yang ditentukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $f_0=2{,}4$ GHz, misalkan pengukuran menghasilkan $S_{11}=-15$ dB dan $S_{21}=24$ dB, sementara NF terukur 0,8 dB. Ketiga hasil memenuhi sasaran nominal pencocokan yang baik, gain 20–30 dB, dan NF kurang dari 1 dB; penerimaan akhir tetap bergantung pada toleransi spesifikasi dan ketidakpastian ukur. Latihan: tentukan apakah LNA memenuhi sasaran gain dan NF jika hasil berikutnya $S_{21}=19$ dB dan $NF=0{,}9$ dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup verifikasi rangkaian LNA dan metode pengukuran parameter RF serta derau. Pengujian antena, karakterisasi kanal, dan rancangan mixer di luar antarmuka sebagai beban tahap berikutnya tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab 8A–8D menyediakan model, nilai awal pencocokan, estimasi gain, dan analisis derau yang diperiksa dalam alur ini. Hasil verifikasi menjadi dasar untuk mengintegrasikan LNA dengan mixer pada bab terkait konversi frekuensi.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan hasil ukur dengan sasaran tanpa memastikan bidang kalibrasi dan impedansi acuan 50 ohm. Mengklaim NF di bawah 1 dB tanpa mempertimbangkan ketidakpastian alat, rugi kabel, dan perubahan bias selama pengukuran.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Topologi LNA Pita Lebar: Resistive Feedback, Common-Gate, dan Noise-Cancelling</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga topologi LNA pita lebar melalui mekanisme pencocokan masukan, penguatan, dan kontribusi derau. Analisisnya mendukung perancangan antarmuka 50 ohm dengan sasaran gain 20–30 dB dan noise figure kurang dari 1 dB, tanpa menganggap bahwa sasaran tersebut otomatis tercapai oleh setiap topologi; mixer dibahas hanya sebagai tahap konversi frekuensi setelah LNA.</p>

<details>
<summary><h3>A. Kerangka Evaluasi LNA Pita Lebar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung besaran dasar pencocokan, gain, dan noise figure untuk mengevaluasi kelayakan sebuah LNA pada sistem 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Impedansi acuan 50 ohm dan koefisien refleksi masukan.</li>
<li>Hubungan gain daya, gain tegangan, dan terminasi.</li>
<li>Noise figure sebagai ukuran degradasi rasio sinyal terhadap derau.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0$ adalah impedansi acuan dalam ohm; $Z_\mathrm{in}$ adalah impedansi masukan dalam ohm; $\Gamma_\mathrm{in}$ adalah koefisien refleksi; $G$ adalah gain daya; dan $F$ adalah faktor derau linear, dengan $NF=10\log_{10}F$ dalam dB. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem satu port, $\Gamma_\mathrm{in}=(Z_\mathrm{in}-Z_0)/(Z_\mathrm{in}+Z_0)$ dan return loss $RL=-20\log_{10}|\Gamma_\mathrm{in}|$. Konversi faktor derau adalah $F=10^{NF/10}$. Prosedur: tetapkan $Z_0=50\,\Omega$, tentukan $Z_\mathrm{in}$ pada frekuensi kerja, hitung $\Gamma_\mathrm{in}$, lalu evaluasi gain dan NF secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $Z_\mathrm{in}=50+j10\,\Omega$ dan $Z_0=50\,\Omega$, maka $|\Gamma_\mathrm{in}|=10/\sqrt{100^2+10^2}\approx0{,}0995$ dan $RL\approx20{,}0$ dB. Latihan: hitung $RL$ untuk $Z_\mathrm{in}=60-j15\,\Omega$ pada acuan 50 ohm.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan metrik evaluasi rangkaian LNA; perancangan antena, propagasi, dan pencocokan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Kerangka ini menjadi dasar perbandingan topologi pada Subbab 9B–9E dan evaluasi gabungan pada Subbab 9F.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan return loss yang baik dengan NF yang rendah, atau membandingkan gain tegangan tanpa memperhitungkan impedansi sumber dan beban.</p>
</details>

<details>
<summary><h3>B. Resistive Feedback untuk Pencocokan Lebar Pita</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menaksir resistansi umpan balik yang diperlukan untuk mendekatkan impedansi masukan LNA ke 50 ohm dalam model penguat tegangan sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Umpan balik shunt-series dan pengaruhnya terhadap impedansi masukan.</li>
<li>Hubungan pendekatan antara resistansi umpan balik, transkonduktansi, dan impedansi masukan.</li>
<li>Trade-off antara lebar pita, gain, daya DC, dan derau termal resistor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_f$ adalah resistansi umpan balik dalam ohm; $g_m$ adalah transkonduktansi dalam siemens; $A_v$ adalah gain tegangan tanpa dimensi. Pada model satu tingkat dengan umpan balik shunt-series, pendekatan $R_\mathrm{in}\approx R_f/(1+|A_v|)$ berlaku bila jalur umpan balik dominan. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk target $R_\mathrm{in}\approx Z_0$, taksiran awalnya $R_f\approx Z_0(1+|A_v|)$. Pilih nilai awal tersebut, lalu hitung respons rangkaian lengkap dengan kapasitansi parasitik dan impedansi keluaran; pendekatan ini bukan pengganti analisis kestabilan. Derau termal resistor pada kerapatan spektral tegangan adalah $\overline{v_n^2}/\Delta f=4kTR_f$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $Z_0=50\,\Omega$ dan $|A_v|=4$, diperoleh taksiran $R_f\approx250\,\Omega$. Nilai ini hanya titik awal; kapasitansi masukan dapat mengubah pencocokan pada frekuensi tinggi. Latihan: ulangi taksiran untuk $|A_v|=6$ dan jelaskan mengapa resistor tersebut menambahkan derau.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mencakup umpan balik resistif pada LNA; implementasi jaringan pencocokan pasif eksternal dan rancangan antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan metrik Subbab 9A; Subbab 9C membandingkannya dengan pencocokan masukan berbasis common-gate.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus pendekatan tanpa memeriksa fase umpan balik dan kestabilan, serta mengabaikan derau Johnson resistor pada NF.</p>
</details>

<details>
<summary><h3>C. Common-Gate dan Pencocokan Masukan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan nilai awal $g_m$ transistor common-gate agar resistansi masukannya mendekati 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masukan diberikan ke terminal source, sedangkan gate diberi bias AC-ground.</li>
<li>Resistansi masukan kecil muncul dari transkonduktansi perangkat.</li>
<li>Derau kanal dan kapasitansi parasitik membatasi pencocokan dan NF pita lebar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_\mathrm{in}$ adalah resistansi masukan kecil-sinyal dalam ohm; $g_m$ adalah transkonduktansi dalam siemens; $R_S$ adalah resistansi sumber dalam ohm; $\gamma$ adalah koefisien derau kanal MOS pada model yang digunakan. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan orde pertama, $R_\mathrm{in}\approx1/g_m$. Untuk pencocokan 50 ohm, pilih $g_m\approx1/50=0{,}020$ S, kemudian verifikasi impedansi kompleks dengan kapasitansi terminal, resistansi keluaran sumber, dan jaringan bias. NF harus dihitung dari model derau lengkap, bukan disimpulkan dari pencocokan saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $g_m=20$ mS, maka $R_\mathrm{in}\approx50\,\Omega$. Untuk perangkat MOS dengan $\gamma=2/3$, pendekatan kasar kontribusi derau kanal pada pencocokan ideal, $F\approx1+\gamma/(g_mR_S)$, memberi $F\approx1{,}67$ atau $NF\approx2{,}22$ dB; hasil ini menunjukkan bahwa pencocokan saja tidak menjamin NF di bawah 1 dB. Latihan: hitung nilai $g_m$ untuk target masukan 40 ohm.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas model masukan common-gate dan derau kanal orde pertama; teknik noise-cancelling dibahas pada Subbab 9D.</p>
<h4>Keterkaitan</h4>
<p>Model evaluasi berasal dari Subbab 9A; keterbatasan derau common-gate memotivasi topologi noise-cancelling berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $1/g_m$ sebagai impedansi masukan tepat pada semua frekuensi, atau memakai nilai $\gamma$ tanpa menyebut model dan kondisi perangkat.</p>
</details>

<details>
<summary><h3>D. Noise-Cancelling pada LNA Pita Lebar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan syarat amplitudo dan fase agar kontribusi derau perangkat masukan dapat saling meniadakan pada keluaran, sementara sinyal tetap dijumlahkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua jalur penguatan menghasilkan komponen sinyal dan derau dengan hubungan fase berbeda.</li>
<li>Derau yang berkorelasi dapat dikurangi melalui penjumlahan berbobot antarkeluaran.</li>
<li>Ketidakcocokan, derau jalur bantu, dan parasitik membatasi pembatalan praktis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_{n1}$ dan $v_{n2}$ adalah tegangan derau ekuivalen dalam V rms; $H_1$ dan $H_2$ adalah fungsi alih tak berdimensi dari masukan ke keluaran; $w$ adalah bobot penjumlahan tak berdimensi. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penjumlahan keluaran $v_o=v_{o1}+wv_{o2}$, kontribusi derau berkorelasi dapat ditekan bila $H_{n1}+wH_{n2}\approx0$. Sinyal tetap diperkuat bila $H_{s1}+wH_{s2}$ tidak mendekati nol. Prosedur desain: turunkan fungsi alih sinyal dan derau tiap jalur, tentukan $w$ pada frekuensi sasaran, lalu hitung NF termasuk derau tak berkorelasi dari jalur bantu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika transfer derau ternormalisasi dua jalur adalah $H_{n1}=1$ dan $H_{n2}=-0{,}9$, maka bobot $w=1/0{,}9\approx1{,}11$ menghasilkan pembatalan ideal pada model tersebut. Jika transfer sinyal kedua jalur sama-sama 1, transfer sinyal total menjadi sekitar 2,11. Latihan: tentukan bobot yang membatalkan derau untuk $H_{n1}=0{,}8$ dan $H_{n2}=-0{,}95$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip penjumlahan sinyal dan derau di dalam LNA; perancangan pengolah sinyal setelah konversi frekuensi tidak dicakup.</p>
<h4>Keterkaitan</h4>
<p>Subbab 9C menunjukkan batas NF common-gate sederhana; Subbab 9E membandingkan trade-off ketiga topologi dalam anggaran gain dan derau.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembatalan derau berlaku pada seluruh pita tanpa memperhitungkan perubahan fase, atau mengabaikan derau tambahan dari jalur penguat bantu.</p>
</details>

<details>
<summary><h3>E. Perbandingan Topologi dan Anggaran Gain–Derau</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun perbandingan terukur antara resistive feedback, common-gate, dan noise-cancelling terhadap sasaran gain serta NF LNA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Resistive feedback menawarkan pencocokan lebar pita dengan penalti derau resistor.</li>
<li>Common-gate memberi impedansi masukan yang dapat ditentukan melalui $g_m$.</li>
<li>Noise-cancelling mengurangi kontribusi derau tertentu dengan biaya kompleksitas dan konsumsi daya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_\mathrm{dB}=10\log_{10}G$ adalah gain daya dalam dB; $NF$ adalah noise figure dalam dB; $B$ adalah lebar pita dalam Hz. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gain daya linear 20–30 dB setara dengan $G=10^{G_\mathrm{dB}/10}$, yaitu 100 hingga 1000. Untuk kaskade, persamaan Friis adalah $F_\mathrm{tot}=F_1+(F_2-1)/G_1+(F_3-1)/(G_1G_2)+\cdots$. Pilih topologi masukan berdasarkan pencocokan dan NF, lalu tetapkan gain tahap pertama agar derau tahap berikutnya cukup ditekan; validasi stabilitas dan respons pita.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tahap pertama memiliki $G_1=100$ (20 dB) dan $F_1=1{,}20$, sedangkan tahap kedua memiliki $F_2=2$, maka $F_\mathrm{tot}=1{,}20+1/100=1{,}21$, atau $NF_\mathrm{tot}\approx0{,}83$ dB. Latihan: hitung NF total jika $F_1=1{,}15$, $G_1=100$, dan $F_2=3$.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dibatasi pada LNA dan kaskade penerima sebelum mixer; detail konversi frekuensi mixer menjadi cakupan bab mixer.</p>
<h4>Keterkaitan</h4>
<p>Subbab 9B–9D menyediakan mekanisme tiap topologi; Subbab 9F merangkum pemilihan arsitektur dan antarmuka menuju mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan angka NF dalam dB secara langsung pada kaskade, atau menganggap gain 20 dB saja memastikan NF total di bawah 1 dB.</p>
</details>

<details>
<summary><h3>F. Pemilihan Topologi dan Verifikasi Antarmuka ke Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan urutan verifikasi LNA terpilih sebelum sinyal RF diteruskan ke masukan mixer untuk konversi frekuensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Spesifikasi gain, NF, impedansi masukan, kestabilan, dan konsumsi daya harus dinilai bersama.</li>
<li>Pencocokan 50 ohm diukur pada bidang referensi rangkaian yang dinyatakan.</li>
<li>Gain LNA menentukan tingkat sinyal yang diterima mixer, sedangkan mixer mengubah frekuensi melalui pencampuran sinyal RF dan LO.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_\mathrm{in}$ dan $P_\mathrm{out}$ adalah daya masukan dan keluaran dalam dBm; $G_\mathrm{dB}=P_\mathrm{out}-P_\mathrm{in}$ untuk pengukuran daya dengan kondisi impedansi yang sama; $f_\mathrm{RF}$, $f_\mathrm{LO}$, dan $f_\mathrm{IF}$ adalah frekuensi RF, LO, dan IF dalam Hz. Sumber: Razavi (2012), Bab 5; Lee (2004), Bab 12; Maas (1992), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa berurutan: ukur $S_{11}$ dan gain pada pita kerja; ukur NF dengan kalibrasi serta koreksi ketidakpastian; uji kestabilan terhadap rentang frekuensi yang relevan; lalu ukur respons antarmuka LNA–mixer pada impedansi yang ditentukan. Untuk mixer, frekuensi keluaran yang diinginkan memenuhi $f_\mathrm{IF}=|f_\mathrm{RF}-f_\mathrm{LO}|$ pada konversi turun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LNA menghasilkan gain 24 dB dan NF 0,8 dB pada terminasi 50 ohm, keduanya memenuhi sasaran bab, tetapi pencocokan dan kestabilan tetap harus diverifikasi terpisah. Untuk $f_\mathrm{RF}=2{,}40$ GHz dan $f_\mathrm{LO}=2{,}30$ GHz, frekuensi selisihnya $f_\mathrm{IF}=100$ MHz. Latihan: susun urutan pengukuran untuk memverifikasi LNA 50 ohm sebelum pengujian konversi mixer.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup verifikasi LNA dan hubungan frekuensi pada antarmuka mixer; rancangan antena, pemancar LO, dan analisis rinci nonlinier mixer dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan hasil Subbab 9A–9E dan menghubungkan keluaran LNA dengan bab berikutnya tentang mixer sebagai pengubah frekuensi.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur NF tanpa memperhitungkan rugi kabel dan ketidakpastian alat, atau mencampuradukkan frekuensi IF dengan frekuensi RF ketika menilai keluaran mixer.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Jaringan Bias DC, RF Choke, dan Isolasi Catu Daya LNA</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyediaan bias DC dan pengendalian jalur RF pada penguat derau rendah (LNA), dengan rujukan utama pada analisis jaringan bias penguat gelombang mikro dan praktik kompatibilitas elektromagnetik. Rancangan ditujukan untuk LNA dengan gain 20–30 dB, noise figure kurang dari 1 dB, dan antarmuka 50 ohm; prinsip isolasi catu daya juga dikaitkan dengan mixer untuk konversi frekuensi.</p>

<details>
<summary><h3>A. Penetapan Titik Kerja dan Jaringan Bias LNA</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan tegangan dan arus bias transistor LNA dari titik kerja yang ditetapkan serta menghitung kebutuhan resistor bias dengan toleransi yang dinyatakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan titik kerja berdasarkan karakteristik transistor, gain, stabilitas, dan derau.</li>
<li>Bias basis atau gerbang dan bias kolektor atau drain, termasuk jalur arus balik.</li>
<li>Pengaruh resistor bias, toleransi komponen, dan variasi tegangan catu terhadap titik kerja.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{CC}$ adalah tegangan catu kolektor dalam volt, $V_{CE}$ tegangan kolektor-emitor dalam volt, $I_C$ arus kolektor dalam ampere, dan $R_C$ resistor kolektor dalam ohm. Titik kerja ditulis $Q=(V_{CE},I_C)$. Pemilihan titik kerja harus mengacu pada model atau data transistor yang digunakan, bukan hanya nilai gain nominal. Sumber: Gonzalez (1997), Bab 3; Razavi (2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk rangkaian kolektor dengan resistor seri, gunakan $R_C=(V_{CC}-V_{CE})/I_C$. Prosedurnya: tetapkan $I_C$ dan $V_{CE}$ dari kondisi operasi transistor; hitung $R_C$; pilih nilai standar terdekat; lalu hitung ulang $V_{CE}=V_{CC}-I_CR_C$. Evaluasi perubahan titik kerja untuk variasi catu dan toleransi resistor sebelum mengunci nilai desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $V_{CC}=5.0\ \mathrm{V}$, $V_{CE}=3.0\ \mathrm{V}$, dan $I_C=10\ \mathrm{mA}$, diperoleh $R_C=200\ \Omega$. Jika dipilih resistor standar $200\ \Omega$ dan arus tetap $10\ \mathrm{mA}$, tegangan jatuhnya $2.0\ \mathrm{V}$ dan $V_{CE}=3.0\ \mathrm{V}$. Latihan: hitung $R_C$ untuk $V_{CC}=3.3\ \mathrm{V}$, $V_{CE}=2.1\ \mathrm{V}$, dan $I_C=8\ \mathrm{mA}$, lalu periksa hasil dengan resistor standar terdekat.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan titik kerja dan jaringan bias DC tingkat rangkaian. Perancangan detail struktur transistor, sintesis pencocokan masukan-keluaran 50 ohm, dan perancangan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan arus yang menjadi dasar pemilihan RF choke pada Subbab 10B. Hasil titik kerja juga menjadi kondisi awal evaluasi isolasi catu pada Subbab 10D.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan resistor hanya dari tegangan catu tanpa menghitung tegangan transistor yang tersisa dapat menempatkan transistor di luar titik kerja yang dimaksud. Mengabaikan toleransi resistor dan perubahan arus terhadap suhu menyebabkan bias aktual bergeser dari nilai rancangan.</p>
</details>

<details>
<summary><h3>B. Pemilihan RF Choke pada Jalur Bias</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih RF choke yang memiliki impedansi cukup tinggi pada pita kerja, arus nominal memadai, dan resonansi parasitik di luar rentang operasi yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Impedansi induktor ideal dan kebutuhan penahanan sinyal RF pada cabang bias.</li>
<li>Resistansi DC, arus saturasi, faktor mutu, dan frekuensi resonansi diri komponen.</li>
<li>Pengaruh model komponen nyata dan tata letak terhadap impedansi choke.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ adalah induktansi dalam henry, $f$ frekuensi dalam hertz, $\omega=2\pi f$ frekuensi sudut dalam radian per detik, dan $Z_L$ impedansi induktif dalam ohm. Pada komponen nyata, impedansi juga dipengaruhi resistansi seri, kapasitansi parasitik, dan frekuensi resonansi diri. Sumber: Gonzalez (1997), Bab 3; Pozar (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model induktor ideal, $Z_L=j\omega L$ dan besar impedansinya $|Z_L|=2\pi fL$. Sebagai pemeriksaan awal, hitung $|Z_L|$ pada frekuensi terendah pita operasi dan bandingkan dengan impedansi cabang yang ingin diisolasi. Selanjutnya, periksa kurva impedansi komponen, batas arus, resistansi DC, dan frekuensi resonansi diri pada lembar data. Model ideal tidak menggantikan simulasi dengan model komponen nyata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $L=100\ \mathrm{nH}$ pada $f=1.0\ \mathrm{GHz}$, model ideal menghasilkan $|Z_L|=2\pi(1.0\times10^9)(100\times10^{-9})\approx628\ \Omega$. Nilai ini hanya perkiraan awal; parasitik dan resonansi diri dapat mengubah impedansi aktual. Latihan: hitung impedansi ideal choke $68\ \mathrm{nH}$ pada $900\ \mathrm{MHz}$, kemudian tentukan parameter lembar data yang perlu diperiksa sebelum pemilihan final.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah fungsi choke dalam jalur bias LNA. Sintesis filter RF, desain pencocokan 50 ohm, dan pemilihan komponen untuk antena berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Arus dan titik kerja dari Subbab 10A menentukan persyaratan arus choke. Subbab 10C melengkapi choke dengan kapasitor bypass agar energi RF yang masuk ke cabang catu memiliki jalur impedansi rendah ke ground.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap induktansi nominal menjamin impedansi tinggi di seluruh pita operasi mengabaikan resonansi diri dan kapasitansi parasitik. Memilih choke tanpa memeriksa arus nominal dapat menyebabkan perubahan karakteristik atau kegagalan komponen.</p>
</details>

<details>
<summary><h3>C. Kapasitor Bypass dan Pemisahan Jalur RF-DC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kapasitor bypass dan susunannya untuk menyediakan jalur RF ke ground tanpa mengganggu kebutuhan DC pada terminal bias.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reaktansi kapasitif sebagai pemeriksaan awal impedansi bypass.</li>
<li>Pemilihan kapasitor berdasarkan frekuensi, ESR, ESL, dan resonansi diri.</li>
<li>Penempatan kapasitor serta pengaruh panjang jalur dan induktansi via ground.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi dalam farad, $X_C$ adalah besar reaktansi kapasitif dalam ohm, ESR adalah resistansi seri ekuivalen, dan ESL adalah induktansi seri ekuivalen. Kapasitor bypass ideal menghantarkan sinyal RF ke ground, tetapi komponen nyata tidak berperilaku kapasitif di atas frekuensi resonansi dirinya. Sumber: Ott (2009), Bab 11; Gonzalez (1997), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reaktansi ideal diberikan oleh $|X_C|=1/(2\pi fC)$. Hitung nilai ini pada frekuensi terendah yang perlu dibypass; kemudian periksa impedansi aktual kapasitor dari data pabrikan atau model simulasi. Tempatkan kapasitor dengan sambungan sesingkat mungkin ke bidang ground. Jika beberapa kapasitor diparalelkan, periksa resonansi gabungan dan impedansi keseluruhan, bukan hanya menjumlahkan nilai kapasitansinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kapasitor $100\ \mathrm{pF}$ pada $1.0\ \mathrm{GHz}$ memiliki reaktansi ideal $|X_C|\approx1.59\ \Omega$. Nilai tersebut belum memasukkan ESR, ESL, dan induktansi jalur ground. Latihan: hitung reaktansi ideal kapasitor $47\ \mathrm{pF}$ pada $2.4\ \mathrm{GHz}$ dan sebutkan dua parameter komponen yang harus diperiksa untuk memastikan kelayakan bypass.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas bypass pada jalur bias dan tata letak lokal. Desain jaringan pencocokan antartahap, filter selektif kanal, dan jaringan antena tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membentuk pasangan fungsional dengan RF choke pada Subbab 10B: choke menghambat RF menuju catu, sedangkan bypass menyediakan jalur RF ke ground. Susunan bypass tersebut menjadi bagian dari kajian isolasi catu pada Subbab 10D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai kapasitansi saja untuk memperkirakan kinerja pada frekuensi gigahertz mengabaikan ESL dan resonansi diri. Jalur ground yang panjang dapat menambah induktansi sehingga kapasitor tidak lagi memberikan impedansi rendah pada frekuensi sasaran.</p>
</details>

<details>
<summary><h3>D. Isolasi Catu, Decoupling, dan Pengendalian Kopling</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun jaringan isolasi catu yang menekan perambatan gangguan dan umpan balik RF antartahap tanpa menimbulkan penurunan tegangan DC di luar batas rancangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan jalur catu LNA dari beban lain melalui elemen isolasi dan bypass lokal.</li>
<li>Pengaruh impedansi bersama pada jalur ground dan catu terhadap kopling antartahap.</li>
<li>Pemeriksaan kestabilan, respons frekuensi, dan penurunan tegangan DC jaringan isolasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_S(f)$ adalah impedansi jaringan catu terhadap frekuensi dalam ohm, $\Delta V$ adalah perubahan tegangan catu dalam volt, dan $I_{DC}$ adalah arus searah dalam ampere. Decoupling berarti menyediakan impedansi rendah lokal bagi gangguan pada jalur catu; isolasi berarti membatasi transmisi gangguan antarcabang. Sumber: Ott (2009), Bab 11; Gonzalez (1997), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk resistansi seri $R_S$ yang membawa arus DC, penurunan tegangan adalah $\Delta V=I_{DC}R_S$ dan disipasi dayanya $P=I_{DC}^2R_S$. Prosedur rancangan: tentukan batas penurunan tegangan; pilih elemen isolasi sesuai arus dan impedansi frekuensi; tempatkan bypass lokal; lalu ukur atau simulasikan impedansi catu serta respons rangkaian pada rentang frekuensi yang relevan. Periksa kemungkinan resonansi jaringan decoupling.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika cabang LNA menarik $12\ \mathrm{mA}$ melalui resistor isolasi $10\ \Omega$, penurunan DC adalah $0.12\ \mathrm{V}$ dan disipasi resistor $1.44\ \mathrm{mW}$. Latihan: untuk arus $18\ \mathrm{mA}$ dan batas penurunan tegangan $0.15\ \mathrm{V}$, hitung resistansi maksimum yang diizinkan dan daya disipasinya pada batas tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada integritas catu dan kopling di dalam rangkaian LNA serta rangkaian RF terkait. Analisis EMC tingkat sistem, emisi perangkat, dan rancangan distribusi daya produk secara menyeluruh tidak dicakup.</p>
<h4>Keterkaitan</h4>
<p>Jaringan ini menggabungkan prinsip choke dan bypass dari Subbab 10B dan 10C. Pada Subbab 10E, kebutuhan isolasi ditinjau untuk mixer yang menerima sinyal RF dan sinyal osilator lokal.</p>
<h4>Kesalahan umum</h4>
<p>Memilih resistor isolasi hanya dari nilai peredaman RF tanpa memeriksa penurunan DC dapat menggeser bias LNA. Menambah kapasitor tanpa memeriksa resonansi jaringan dapat membentuk puncak impedansi yang justru memperburuk kopling.</p>
</details>

<details>
<summary><h3>E. Penerapan Isolasi Catu pada LNA dan Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kebutuhan bias dan isolasi catu LNA dari mixer serta memeriksa dampaknya terhadap gain, derau, dan konversi frekuensi pada tingkat rangkaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LNA membutuhkan titik kerja stabil dan jaringan bias yang tidak menambahkan rugi berarti pada jalur masukan peka derau.</li>
<li>Mixer memerlukan bias sesuai topologi serta pengendalian kebocoran sinyal RF dan osilator lokal melalui catu dan ground.</li>
<li>Validasi jaringan catu bersama dengan pengukuran gain, noise figure, dan respons konversi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G$ adalah gain dalam desibel, NF adalah noise figure dalam desibel, $f_{RF}$ adalah frekuensi masukan RF, $f_{LO}$ adalah frekuensi osilator lokal, dan $f_{IF}$ adalah frekuensi antara. Pada pencampuran dasar, komponen keluaran dapat muncul pada frekuensi jumlah atau selisih, termasuk $f_{IF}=|f_{RF}-f_{LO}|$. Sumber: Gonzalez (1997), Bab 3; Maas (1992); Ott (2009), Bab 11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rugi sisipan pasif sebelum LNA pada temperatur acuan berkontribusi langsung terhadap noise figure sistem, sehingga jaringan bias tidak boleh membebani jalur sinyal secara tidak terkendali. Prosedur pemeriksaan: ukur atau simulasikan gain LNA dan NF pada catu nominal; variasikan tegangan serta arus dalam toleransi desain; lalu periksa spektrum keluaran mixer untuk komponen IF yang diharapkan dan kebocoran RF atau LO. Untuk pencocokan port, gunakan acuan impedansi sistem $50\ \Omega$ dan verifikasi pada bidang referensi yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mixer dengan $f_{RF}=1.000\ \mathrm{GHz}$ dan $f_{LO}=1.010\ \mathrm{GHz}$, komponen selisih berada pada $f_{IF}=10\ \mathrm{MHz}$. Jika catu mixer berbagi jalur dengan LNA, tambahkan bypass lokal dan cabang isolasi yang sesuai, lalu verifikasi bahwa perubahan catu tidak menurunkan gain LNA 20–30 dB atau menaikkan NF hingga 1 dB maupun lebih. Latihan: tentukan frekuensi IF selisih untuk $f_{RF}=2.400\ \mathrm{GHz}$ dan $f_{LO}=2.410\ \mathrm{GHz}$, kemudian susun tiga pemeriksaan catu untuk memastikan kebocoran LO tidak mengganggu LNA.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengaitkan bias dan isolasi catu dengan fungsi LNA serta konversi frekuensi mixer. Perancangan antena, perencanaan kanal komunikasi, dan analisis sistem pemrosesan sinyal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep titik kerja, choke, bypass, dan decoupling dari Subbab 10A sampai 10D. Pemeriksaan akhirnya menjadi masukan untuk bab berikutnya mengenai pengujian performa rangkaian RF.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap catu bersama tidak memengaruhi LNA mengabaikan kopling sinyal LO melalui impedansi catu dan ground. Menilai keberhasilan mixer hanya dari frekuensi IF tanpa memeriksa kebocoran LO, stabilitas bias, dan kinerja NF LNA menghasilkan evaluasi yang tidak lengkap.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Linearitas RF: P1dB, IIP3, IIP2, dan Rentang Dinamik SFDR</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengukur batas linearitas LNA dan mixer pada jalur RF berimpedansi 50 ohm, serta menghubungkan distorsi dengan gain LNA 20–30 dB dan target noise figure kurang dari 1 dB. Parameter yang dibahas membantu menilai apakah penguatan dan konversi frekuensi tetap memenuhi kebutuhan ketika sinyal masukan meningkat atau terdapat beberapa nada sekaligus.</p>

<details>
<summary><h3>A. Kerangka Pengukuran Linearitas RF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi besaran daya, kondisi pengukuran, dan acuan input atau output yang diperlukan untuk membandingkan linearitas LNA dan mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan respons linear, kompresi gain, dan distorsi intermodulasi.</li>
<li>Acuan daya masukan dan keluaran pada bidang referensi 50 ohm.</li>
<li>Pengaruh gain dan bandwidth pengukuran terhadap interpretasi hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Linearitas menyatakan seberapa dekat keluaran mengikuti hubungan proporsional terhadap masukan sebelum kompresi atau produk distorsi menjadi berarti. Daya dinyatakan dalam watt atau dBm, dengan $P_{\mathrm{dBm}}=10\log_{10}(P/1\,\mathrm{mW})$; gain daya dalam dB adalah $G_{\mathrm{dB}}=P_{\mathrm{out,dBm}}-P_{\mathrm{in,dBm}}$. Untuk beban resistif 50 ohm, daya sinusoidal rata-rata memenuhi $P=V_{\mathrm{rms}}^2/50\,\Omega$. Sumber: Razavi (2012), Bab 2; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan bidang referensi pengukuran, impedansi sistem 50 ohm, frekuensi kerja, dan bandwidth sebelum membandingkan hasil. Ukur daya masukan aktual pada bidang referensi perangkat; hitung daya keluaran dan gain sebagai selisih dalam dB. Untuk mixer, nyatakan frekuensi RF, LO, dan IF serta ukur produk yang diamati pada frekuensi keluaran yang sesuai. Catat apakah daya yang dilaporkan merupakan daya per nada atau daya total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LNA menerima daya −30 dBm dan menghasilkan −5 dBm, gain terukur adalah 25 dB, sesuai rentang gain sasaran 20–30 dB. Latihan: sebuah mixer menghasilkan nada IF −18 dBm dari nada RF masukan −35 dBm; hitung gain konversi daya dalam dB dan sebutkan dua frekuensi yang harus dicatat bersama hasil tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan konvensi pengukuran untuk LNA dan mixer, bukan prosedur desain jaringan matching rinci atau teori pengukuran noise figure. Sistem antena dan propagasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan acuan untuk pengukuran P1dB pada 11B, lalu menjadi dasar interpretasi IIP3, IIP2, dan SFDR pada 11C–11E.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur daya per nada dengan daya total dapat menghasilkan kesimpulan linearitas yang keliru. Mengabaikan rugi kabel atau pergeseran bidang referensi juga membuat daya input aktual berbeda dari nilai yang diasumsikan.</p>
</details>

<details>
<summary><h3>B. Kompresi Gain dan Titik P1dB</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan titik kompresi 1 dB dari kurva daya masukan–keluaran LNA atau mixer pada kondisi frekuensi dan impedansi yang dinyatakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekstrapolasi respons gain kecil sebagai garis acuan linear.</li>
<li>Definisi titik kompresi 1 dB pada sisi input dan output.</li>
<li>Perbedaan P1dB dari batas distorsi dua nada dan rentang dinamik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{1\mathrm{dB,in}}$ adalah daya input ketika gain aktual turun 1 dB dari gain kecil-sinyal; $P_{1\mathrm{dB,out}}$ adalah daya output aktual pada titik yang sama. Untuk gain kecil-sinyal $G_0$, keluaran ekstrapolasi pada titik tersebut adalah $P_{\mathrm{in}}+G_0$, sedangkan keluaran aktual 1 dB lebih rendah. Sumber: Razavi (2012), Bab 2; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur $P_{\mathrm{out}}$ terhadap $P_{\mathrm{in}}$ sambil menaikkan input bertahap dan mempertahankan kondisi pengukuran. Tentukan $G_0$ dari wilayah linear, lalu cari titik ketika $P_{\mathrm{out}}=P_{\mathrm{in}}+G_0-1\,\mathrm{dB}$. Nilai output pada titik itu adalah $P_{1\mathrm{dB,out}}$; input yang bersesuaian adalah $P_{1\mathrm{dB,in}}$. Untuk mixer, ukur komponen konversi yang ditentukan, bukan produk harmonik yang tidak diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>LNA bergain kecil-sinyal 25 dB menerima −5 dBm. Keluaran ekstrapolasi adalah 20 dBm; jika keluaran aktual 19 dBm, titik tersebut memenuhi definisi kompresi 1 dB. Latihan: untuk gain kecil-sinyal 22 dB dan input −8 dBm, hitung keluaran ekstrapolasi serta keluaran aktual pada P1dB.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada penentuan kompresi fundamental atau komponen konversi yang diamati. Perancangan rangkaian bias, prediksi daya jenuh transistor, dan karakterisasi termal terperinci tidak dicakup.</p>
<h4>Keterkaitan</h4>
<p>Metode daya dan acuan dari 11A digunakan di sini; P1dB memberi batas kompresi yang melengkapi ukuran intermodulasi dua nada pada 11C dan 11D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan keluaran aktual sebagai keluaran ekstrapolasi akan menggeser titik P1dB sebesar 1 dB. Menentukan gain acuan dari data yang sudah mulai melengkung juga membuat titik kompresi terhitung terlalu rendah.</p>
</details>

<details>
<summary><h3>C. Intersepsi Orde Ketiga IIP3</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung IIP3 dari uji dua nada dan membedakan nilai input-referred dari nilai output-referred.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Produk intermodulasi orde ketiga pada frekuensi $2f_1-f_2$ dan $2f_2-f_1$.</li>
<li>Kemiringan 1 dB/dB untuk nada fundamental dan 3 dB/dB untuk produk orde ketiga.</li>
<li>Hubungan intersepsi input dan output melalui gain kecil-sinyal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>IIP3 adalah titik intersepsi orde ketiga yang diekstrapolasi ke bidang input; OIP3 adalah titik intersepsi yang dirujuk ke bidang output. Untuk dua nada berdaya sama, $\Delta$ adalah selisih dB antara fundamental keluaran dan produk IM3 terdekat. Titik intersepsi ini merupakan hasil ekstrapolasi, bukan daya operasi yang harus dicapai perangkat. Sumber: Razavi (2012), Bab 2; Lee (2004), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berikan dua nada berjarak frekuensi kecil, ukur daya fundamental keluaran $P_{\mathrm{fund,out}}$ dan daya IM3 $P_{\mathrm{IM3,out}}$ per produk, lalu hitung $\Delta=P_{\mathrm{fund,out}}-P_{\mathrm{IM3,out}}$. Untuk nada input sama kuat, $OIP3=P_{\mathrm{fund,out}}+\Delta/2$ dan $IIP3=P_{\mathrm{in,tone}}+\Delta/2$. Jika gain kecil-sinyal $G$ diketahui, pemeriksaan silang adalah $IIP3=OIP3-G$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Setiap nada input −30 dBm pada penguat bergain kecil-sinyal 25 dB menghasilkan fundamental −5 dBm dan IM3 −45 dBm. Maka $\Delta=40$ dB, $IIP3=-30+20=-10$ dBm, dan $OIP3=-5+20=+15$ dBm. Latihan: jika selisih fundamental–IM3 adalah 30 dB dan tiap nada input −25 dBm, hitung IIP3.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas uji dua nada dan ekstrapolasi IM3 pada jalur LNA atau mixer. Efek produk orde lebih tinggi, pemodelan transistor nonlinier lengkap, dan interferensi dari sistem eksternal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>P1dB pada 11B mengukur kompresi satu nada, sedangkan IIP3 mengukur kecenderungan distorsi dua nada sebelum kompresi berat. IIP3 menjadi masukan perhitungan SFDR pada 11E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai selisih daya total kedua produk IM3, bukan daya satu produk, dapat memberi kesalahan 3 dB. Menambahkan gain ketika mengubah OIP3 menjadi IIP3 juga membalik arah konversi yang benar.</p>
</details>

<details>
<summary><h3>D. Intersepsi Orde Kedua IIP2</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan IIP2 dari pengukuran dua nada dan mengaitkannya dengan produk orde kedua yang jatuh pada kanal pengamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Produk jumlah dan selisih frekuensi pada orde kedua.</li>
<li>Kemiringan 2 dB/dB produk orde kedua terhadap daya input per nada.</li>
<li>Perbedaan definisi intersepsi input dan output serta kondisi pengukuran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>IIP2 adalah daya input hasil ekstrapolasi ketika respons fundamental dan produk orde kedua berpotongan; OIP2 merujuk titik yang sama ke bidang output. Pada uji dua nada, produk selisih dapat berada pada $|f_1-f_2|$, sedangkan produk jumlah berada pada $f_1+f_2$. Pemilihan produk yang dianalisis harus dinyatakan bersama kondisi RF, LO, dan IF untuk mixer. Sumber: Razavi (2012), Bab 2; Maas (1992), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur fundamental keluaran $P_{\mathrm{fund,out}}$ dan produk orde kedua $P_{\mathrm{IM2,out}}$ saat level nada input dinaikkan. Definisikan $\Delta_2=P_{\mathrm{fund,out}}-P_{\mathrm{IM2,out}}$. Dengan daya input per nada $P_{\mathrm{in,tone}}$, hitung $OIP2=P_{\mathrm{fund,out}}+\Delta_2$ dan $IIP2=P_{\mathrm{in,tone}}+\Delta_2$. Kemiringan orde kedua sebesar 2 dB/dB menjadi pemeriksaan terhadap data sebelum kompresi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan input −30 dBm per nada, fundamental keluaran −5 dBm, dan IM2 −45 dBm, diperoleh $\Delta_2=40$ dB, $IIP2=10$ dBm, serta $OIP2=35$ dBm. Latihan: fundamental keluaran −12 dBm dan produk IM2 −42 dBm; jika input per nada −28 dBm, hitung IIP2 dan OIP2.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah definisi dan ekstraksi IIP2 untuk LNA dan mixer. Pembatalan distorsi orde kedua melalui kalibrasi atau arsitektur diferensial tidak dirancang secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Uji dua nada pada 11C juga digunakan di sini, tetapi produk yang diukur berbeda. Hasil IIP2 melengkapi evaluasi SFDR pada 11E ketika produk orde kedua membatasi kanal yang diamati.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap produk orde kedua berada di kanal IF dapat menyesatkan karena lokasinya bergantung pada frekuensi nada dan skema konversi mixer. Menggunakan rumus IIP3 dengan faktor setengah untuk IIP2 juga menghasilkan nilai salah.</p>
</details>

<details>
<summary><h3>E. Rentang Dinamik Bebas Spurius SFDR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung SFDR dari batas noise dan kemiringan produk distorsi, serta menyatakan bandwidth dan acuan input atau outputnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas bawah yang ditentukan oleh noise terintegrasi dalam bandwidth pengamatan.</li>
<li>Batas atas bebas spurius yang ditentukan oleh produk intermodulasi.</li>
<li>Pengaruh bandwidth, noise figure, dan pilihan produk orde kedua atau ketiga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SFDR adalah rentang daya input atau output yang noise dan produk distorsinya berada di bawah ambang yang ditetapkan. $N_{\mathrm{out}}$ menyatakan noise keluaran terintegrasi dalam bandwidth $B$; jika noise termal dirujuk ke keluaran, pendekatan daya noise adalah $-174\,\mathrm{dBm/Hz}+10\log_{10}(B/\mathrm{Hz})+NF+G$, dengan NF dan gain dalam dB. Sumber: Razavi (2012), Bab 2; Lee (2004), Bab 12; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk batas IM3 dengan nada tunggal sebagai acuan, rentang input bebas spurius adalah $SFDR_3=\frac{2}{3}(IIP3-N_{\mathrm{in}})$; bentuk output-referred yang setara ialah $\frac{2}{3}(OIP3-N_{\mathrm{out}})$. Hitung noise pada bandwidth pengukuran yang ditetapkan, gunakan IIP3 atau OIP3 pada bidang referensi yang sama, lalu nyatakan hasil dalam dB. Untuk pembatas IM2, kemiringan produk orde kedua memberi $SFDR_2=\frac{1}{2}(IIP2-N_{\mathrm{in}})$, dengan konvensi pengukuran noise dan nada yang konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $OIP3=15$ dBm dan noise keluaran terintegrasi dalam bandwidth pengukuran adalah −105 dBm, maka $SFDR_3=\frac{2}{3}[15-(-105)]=80$ dB. Latihan: untuk $IIP3=−5$ dBm dan noise input-referred −115 dBm pada bandwidth yang telah ditetapkan, hitung SFDR orde ketiga.</p>
<h4>Batas Cakupan</h4>
<p>SFDR dibatasi pada definisi noise dan distorsi dalam bandwidth pengukuran yang dinyatakan untuk LNA atau mixer. Analisis deteksi sinyal, pengolahan kanal, dan pengaruh antena tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>SFDR menggunakan hasil IIP3 dari 11C atau IIP2 dari 11D dan noise yang relevan bagi penerima. Nilai ini melengkapi P1dB pada 11B: yang satu menilai rentang bebas spurius, sedangkan yang lain menilai kompresi.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah bandwidth tanpa menghitung ulang noise mengubah SFDR yang dilaporkan. Mencampur noise input-referred dengan OIP3, atau noise output dengan IIP3, membuat acuan daya tidak konsisten.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Pencocokan Simultan untuk NF Rendah, Gain 20–30 dB, dan Return Loss</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan analisis kestabilan, gain, dan derau pada perancangan LNA dengan port berimpedansi acuan 50 ohm, sambil menilai kompromi antara noise figure dan pencocokan daya. Sasaran desainnya ialah gain 20–30 dB dan noise figure kurang dari 1 dB; pembahasan mixer dibatasi pada kebutuhan pencocokan di antarmuka konversi frekuensi.</p>

<details>
<summary><h3>A. Parameter Derau dan Impedansi Sumber Optimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung noise figure dari parameter derau transistor untuk impedansi sumber tertentu dan mengenali kondisi pencocokan derau minimum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Parameter derau minimum, resistansi derau, dan koefisien refleksi sumber optimum.</li>
<li>Ketergantungan noise figure terhadap besar dan fase koefisien refleksi sumber.</li>
<li>Perbedaan pencocokan derau dengan pencocokan daya maksimum pada port 50 ohm.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$F$ adalah faktor derau linear, sedangkan $NF=10\log_{10}(F)$ dinyatakan dalam dB. $F_{\min}$ adalah faktor derau minimum, $R_n$ resistansi derau dalam ohm, $\Gamma_{\mathrm{opt}}$ koefisien refleksi sumber optimum, dan $\Gamma_S$ koefisien refleksi sumber yang direalisasikan. Sumber: Gonzalez (1997), Bab 4; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $F=F_{\min}+\frac{4R_n}{Z_0}\frac{|\Gamma_S-\Gamma_{\mathrm{opt}}|^2}{(1-|\Gamma_S|^2)|1+\Gamma_{\mathrm{opt}}|^2}$. Tetapkan $Z_0=50\ \Omega$, ubah koefisien refleksi menjadi bentuk kompleks, hitung $F$, lalu konversikan ke dB. Pencocokan derau minimum terjadi ketika $\Gamma_S=\Gamma_{\mathrm{opt}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $NF_{\min}=0{,}70$ dB, $R_n=5\ \Omega$, dan $\Gamma_S=\Gamma_{\mathrm{opt}}=0{,}30\angle 0^\circ$, maka suku tambahan bernilai nol dan $NF=0{,}70$ dB. Latihan: untuk parameter yang sama, hitung $NF$ saat $\Gamma_S=0{,}20\angle 0^\circ$; nyatakan hasil dalam dB dengan dua angka di belakang koma.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas parameter derau masukan transistor dan sumber 50 ohm. Pemodelan perangkat semikonduktor terperinci serta rancangan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Hasilnya menjadi masukan bagi analisis gain pada Subbab 12B dan penentuan kompromi pencocokan pada Subbab 12C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai dB langsung dalam persamaan faktor derau menghasilkan perhitungan keliru. Fase $\Gamma_{\mathrm{opt}}$ juga tidak boleh diabaikan ketika menghitung selisih kompleks.</p>
</details>

<details>
<summary><h3>B. Gain Transduser dan Batas Pencocokan Daya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung gain transduser dari parameter S dan menentukan apakah jaringan masukan serta keluaran memenuhi sasaran gain LNA 20–30 dB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh pencocokan sumber dan beban terhadap daya yang ditransfer.</li>
<li>Perbedaan gain transduser, gain tersedia, dan gain operasional.</li>
<li>Penggunaan pendekatan unilateral serta batas validitasnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_T$ adalah rasio daya yang diterima beban terhadap daya yang tersedia dari sumber, dinyatakan sebagai rasio linear atau dB. $S_{ij}$ adalah parameter hamburan dua-port, sedangkan $\Gamma_S$ dan $\Gamma_L$ masing-masing koefisien refleksi sumber dan beban. Sumber: Gonzalez (1997), Bab 4; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan unilateral, $G_T\approx(1-|\Gamma_S|^2)|S_{21}|^2(1-|\Gamma_L|^2)/(|1-S_{11}\Gamma_S|^2|1-S_{22}\Gamma_L|^2)$. Hitung setiap faktor secara linear, kalikan, lalu gunakan $G_{T,\mathrm{dB}}=10\log_{10}(G_T)$. Jika $S_{12}$ tidak dapat diabaikan, gunakan persamaan gain dua-port penuh, bukan pendekatan unilateral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika gain intrinsik $|S_{21}|^2$ setara 15 dB dan ketidakcocokan sumber serta beban menurunkan transfer gabungan sebesar 1 dB, maka $G_T=14$ dB. Nilai ini belum memenuhi sasaran LNA 20–30 dB; latihan: tentukan gain tahap kedua minimum dalam dB agar gain total dua tahap mencapai 22 dB, jika tahap pertama memiliki gain 14 dB dan rugi antar-tahap 1 dB.</p>
<h4>Batas Cakupan</h4>
<p>Analisis berfokus pada gain dua-port LNA dan jaringan pencocokannya. Penguatan konversi mixer tidak dihitung sebagai gain RF LNA.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai notasi derau dari Subbab 12A dan menyediakan kendala gain untuk pemilihan titik pencocokan di Subbab 12C.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan rasio gain linear seolah-olah semuanya dalam dB memberikan hasil salah. Mengabaikan $S_{12}$ tanpa memeriksa isolasi balik dapat membuat estimasi gain tidak akurat.</p>
</details>

<details>
<summary><h3>C. Pencocokan Simultan melalui Kompromi Derau dan Gain</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih $\Gamma_S$ dan $\Gamma_L$ yang memenuhi batas noise figure dan gain dengan mengevaluasi kontur derau serta gain pada bidang Smith.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontur noise figure dan wilayah impedansi sumber yang diizinkan.</li>
<li>Kontur gain transduser dan pencarian irisan dengan wilayah derau.</li>
<li>Kondisi ketika pencocokan derau minimum dan pencocokan daya maksimum tidak dapat dipenuhi bersamaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontur derau adalah himpunan nilai $\Gamma_S$ dengan noise figure tetap; kontur gain adalah himpunan kondisi pencocokan dengan gain tetap. Pencocokan simultan berarti pemilihan sumber dan beban yang memenuhi spesifikasi derau, gain, kestabilan, serta port 50 ohm secara bersamaan. Sumber: Gonzalez (1997), Bab 4; Pozar (2011), Bab 12.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi $F(\Gamma_S)$ memakai persamaan pada Subbab 12A dan $G_T(\Gamma_S,\Gamma_L)$ memakai persamaan dua-port yang sesuai. Buat wilayah layak dari syarat $NF\lt 1$ dB dan $20\ \mathrm{dB}\leq G_{T,\mathrm{dB}}\leq30\ \mathrm{dB}$, kemudian pilih titik yang juga stabil dan dapat direalisasikan oleh jaringan pasif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan simulasi menghasilkan titik A dengan $NF=0{,}72$ dB dan gain 18 dB, serta titik B dengan $NF=0{,}88$ dB dan gain 24 dB. Titik A gagal terhadap batas gain, sedangkan titik B memenuhi kedua batas tersebut. Latihan: evaluasi titik C dengan $NF=1{,}05$ dB dan gain 27 dB, lalu tentukan spesifikasi mana yang dilanggar.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengajarkan pemilihan titik operasi dan jaringan pasif berdasarkan parameter dua-port. Optimasi tata letak fisik dan desain antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 12A dan 12B menyediakan metrik derau serta gain; hasil pemilihan titik layak menjadi sasaran jaringan pada Subbab 12D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $\Gamma_S=\Gamma_{\mathrm{opt}}$ otomatis menghasilkan gain maksimum dapat menggagalkan sasaran gain. Memilih irisan kontur tanpa pemeriksaan kestabilan juga berisiko menghasilkan penguat yang berosilasi.</p>
</details>

<details>
<summary><h3>D. Jaringan Pencocok 50 Ohm dan Return Loss</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang jaringan masukan dan keluaran yang mengubah impedansi 50 ohm menjadi impedansi sasaran sambil memenuhi batas return loss yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan koefisien refleksi dengan impedansi ternormalisasi.</li>
<li>Implementasi pencocokan dengan elemen reaktif dan saluran transmisi.</li>
<li>Pengaruh rugi jaringan terhadap noise figure dan gain terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0=50\ \Omega$ adalah impedansi acuan, $Z_L$ impedansi masukan port, dan $\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$. Return loss didefinisikan sebagai $RL=-20\log_{10}|\Gamma|$ dalam dB. Sumber: Pozar (2011), Bab 12; Gonzalez (1997), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk syarat $RL\geq10$ dB, harus dipenuhi $|\Gamma|\leq10^{-10/20}=0{,}316$. Normalisasikan impedansi terhadap 50 ohm, tentukan transformasi reaktif yang diperlukan, lalu verifikasi impedansi dan return loss pada frekuensi kerja. Masukkan rugi sisipan jaringan ke perhitungan gain dan derau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika beban kompleks $Z_L=65+j20\ \Omega$ dihubungkan ke sistem 50 ohm, maka $|\Gamma|=|15+j20|/|115+j20|\approx0{,}214$ dan $RL=-20\log_{10}(0{,}214)=13{,}38$ dB. Latihan: hitung return loss untuk $Z_L=40+j10\ \Omega$ pada $Z_0=50\ \Omega$, lalu tentukan apakah memenuhi batas 10 dB.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pencocokan port RF pada LNA dan jaringan pasif 50 ohm. Pencocokan antena serta analisis radiasi tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Impedansi sasaran berasal dari kompromi Subbab 12C. Verifikasi kinerja terintegrasi dilanjutkan pada Subbab 12E.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan return loss yang lebih besar sebagai pantulan yang lebih besar membalik makna metrik. Mengabaikan rugi jaringan masukan juga dapat membuat prediksi noise figure terlalu optimistis.</p>
</details>

<details>
<summary><h3>E. Verifikasi Terpadu LNA dan Antarmuka Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi noise figure, gain, dan return loss LNA pada kondisi sumber serta beban yang ditentukan, lalu memastikan antarmuka menuju mixer sesuai kebutuhan konversi frekuensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran noise figure dengan kalibrasi bidang acuan dan koreksi ketidakpastian.</li>
<li>Pengukuran gain serta return loss pada port 50 ohm.</li>
<li>Pemisahan spesifikasi LNA dari gain konversi dan kebutuhan pencocokan mixer.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{RF}}$ adalah daya sinyal RF, $P_{\mathrm{IF}}$ daya keluaran frekuensi antara, dan conversion gain mixer adalah rasio daya IF terhadap daya RF pada kondisi pengukuran yang dinyatakan. Mixer melakukan konversi frekuensi melalui interaksi sinyal RF dan osilator lokal; ia bukan bagian dari spesifikasi gain LNA. Sumber: Razavi (2012); Maas (1992); Keysight Technologies, AN 57-1 dan AN 5989-8056.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur $NF$ menggunakan metode noise-source yang terkalibrasi, ukur gain sebagai $G_{\mathrm{dB}}=10\log_{10}(P_{\mathrm{out}}/P_{\mathrm{in}})$ pada bidang acuan yang sama, dan hitung return loss dari koefisien refleksi terukur. Terima desain jika $NF\lt1$ dB, gain berada pada rentang 20–30 dB, dan return loss memenuhi batas yang ditetapkan; ukur conversion gain mixer secara terpisah pada frekuensi RF, osilator lokal, dan IF yang ditentukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil ukur $NF=0{,}85$ dB, gain LNA 24 dB, dan return loss masukan 12 dB memenuhi sasaran NF serta gain dan batas return loss 10 dB. Latihan: nilai hasil kedua dengan $NF=0{,}95$ dB, gain 31 dB, dan return loss 15 dB; nyatakan spesifikasi yang tidak terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi LNA dan pencocokan antarmuka RF menuju mixer untuk konversi frekuensi. Detail rangkaian inti mixer, sistem osilator lokal, dan antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Prosedur verifikasi menguji keputusan pencocokan pada Subbab 12C dan realisasi jaringan pada Subbab 12D, serta menghubungkan keluaran LNA dengan masukan mixer pada bab mixer.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan gain LNA dengan conversion gain mixer membuat anggaran gain tidak konsisten. Ketidakpastian kalibrasi, kabel, dan bidang acuan yang tidak dikoreksi dapat menggeser hasil noise figure maupun return loss.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Prinsip Dasar Mixer dan Konversi Frekuensi Heterodin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara mixer menghasilkan komponen frekuensi baru dan memindahkan sinyal RF ke frekuensi antara melalui proses heterodin. Materi ditempatkan dalam rantai penerima dengan impedansi acuan 50 ohm, LNA bergain 20–30 dB dan noise figure kurang dari 1 dB, tanpa membahas antena.</p>

<details>
<summary><h3>A. Fungsi Mixer dan Mekanisme Pencampuran</h3></summary>
<p><strong>Brief:</strong></p>
<p>Mixer adalah rangkaian nonlinear atau rangkaian yang parameternya berubah terhadap waktu, yang menggabungkan sinyal RF dan sinyal osilator lokal (LO) untuk menghasilkan komponen frekuensi jumlah dan selisih.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi masukan, keluaran, dan mekanisme pencampuran pada sebuah mixer dengan membedakan frekuensi RF, LO, dan IF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model pengali ideal sebagai pendekatan awal analisis konversi frekuensi.</li>
<li>Peran sinyal LO dalam menentukan frekuensi keluaran mixer.</li>
<li>Perbedaan mixer ideal dan rangkaian praktis yang menghasilkan komponen spektrum tambahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_\mathrm{RF}$ adalah frekuensi sinyal masukan RF dalam hertz, $f_\mathrm{LO}$ adalah frekuensi osilator lokal dalam hertz, dan $f_\mathrm{IF}$ adalah frekuensi antara dalam hertz. Model pengali ideal ditulis $v_\mathrm{out}(t)=k\,v_\mathrm{RF}(t)v_\mathrm{LO}(t)$, dengan $k$ sebagai konstanta konversi yang bergantung pada model rangkaian. Sumber: Maas (1992), Bab 1; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $v_\mathrm{RF}(t)=A_\mathrm{RF}\cos(2\pi f_\mathrm{RF}t)$ dan $v_\mathrm{LO}(t)=A_\mathrm{LO}\cos(2\pi f_\mathrm{LO}t)$, identitas hasil kali kosinus memberi $v_\mathrm{out}(t)=\frac{kA_\mathrm{RF}A_\mathrm{LO}}{2}\left[\cos(2\pi(f_\mathrm{RF}-f_\mathrm{LO})t)+\cos(2\pi(f_\mathrm{RF}+f_\mathrm{LO})t)\right]$. Tentukan kedua frekuensi keluaran dengan menghitung selisih mutlak dan jumlah frekuensi masukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_\mathrm{RF}=2{,}45\ \mathrm{GHz}$ dan $f_\mathrm{LO}=2{,}40\ \mathrm{GHz}$, keluaran ideal memuat komponen $50\ \mathrm{MHz}$ dan $4{,}85\ \mathrm{GHz}$. Latihan: hitung kedua komponen keluaran ketika $f_\mathrm{RF}=900\ \mathrm{MHz}$ dan $f_\mathrm{LO}=850\ \mathrm{MHz}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada prinsip pencampuran dan komponen frekuensi ideal; analisis rangkaian transistor terperinci serta implementasi LO dibahas di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan model yang digunakan pada Subbab 13B untuk menentukan frekuensi hasil konversi dan pada bab berikutnya untuk menganalisis realisasi rangkaian mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keluaran mixer hanya berisi frekuensi selisih, padahal komponen jumlah juga muncul pada model pengali ideal. Kesalahan lain ialah menyamakan frekuensi LO dengan frekuensi IF.</p>
</details>

<details>
<summary><h3>B. Hubungan Frekuensi RF, LO, dan IF</h3></summary>
<p><strong>Brief:</strong></p>
<p>Konversi heterodin memilih satu komponen hasil pencampuran sebagai frekuensi antara, sehingga kanal RF dapat diproses pada frekuensi IF yang tetap.</p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi IF atau LO yang diperlukan berdasarkan frekuensi RF dan pilihan injeksi LO.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan selisih frekuensi untuk konversi turun.</li>
<li>Injeksi LO sisi atas dan sisi bawah relatif terhadap RF.</li>
<li>Pemilihan IF berdasarkan hubungan frekuensi, tanpa mengasumsikan kinerja filter tertentu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konversi turun menggunakan $f_\mathrm{IF}=|f_\mathrm{RF}-f_\mathrm{LO}|$. Injeksi sisi bawah berarti LO berada di bawah RF, sedangkan injeksi sisi atas berarti LO berada di atas RF. Semua frekuensi dinyatakan dalam hertz atau kelipatannya. Sumber: Maas (1992), Bab 1–2; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk injeksi sisi bawah, $f_\mathrm{LO}=f_\mathrm{RF}-f_\mathrm{IF}$; untuk injeksi sisi atas, $f_\mathrm{LO}=f_\mathrm{RF}+f_\mathrm{IF}$. Langkah hitung: tetapkan RF dan IF, pilih sisi injeksi, lalu hitung LO dengan persamaan yang sesuai dan periksa bahwa $|f_\mathrm{RF}-f_\mathrm{LO}|=f_\mathrm{IF}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f_\mathrm{RF}=1{,}00\ \mathrm{GHz}$ dan $f_\mathrm{IF}=100\ \mathrm{MHz}$, injeksi sisi bawah memerlukan $f_\mathrm{LO}=900\ \mathrm{MHz}$, sedangkan sisi atas memerlukan $f_\mathrm{LO}=1{,}10\ \mathrm{GHz}$. Latihan: tentukan kedua pilihan LO untuk RF $2{,}10\ \mathrm{GHz}$ dan IF $150\ \mathrm{MHz}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas relasi aritmetika frekuensi heterodin; perencanaan kanal, sistem penyiaran, dan pemilihan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Persamaan pada Subbab 13A menjadi dasar perhitungan ini. Hasil pemilihan LO digunakan pada Subbab 13C untuk mengenali frekuensi RF lain yang juga dapat dikonversi ke IF yang sama.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tanda selisih yang tidak sesuai dengan pilihan injeksi sehingga LO berada pada sisi yang keliru. Frekuensi dalam GHz dan MHz juga kerap dijumlahkan tanpa penyamaan satuan.</p>
</details>

<details>
<summary><h3>C. Frekuensi Citra dan Komponen Spektrum</h3></summary>
<p><strong>Brief:</strong></p>
<p>Karena mixer merespons selisih frekuensi, sinyal RF yang berada di sisi berlawanan dari LO dapat menghasilkan IF yang sama. Frekuensi tersebut dikenal sebagai frekuensi citra.</p>
<h4>Tujuan</h4>
<p>Menentukan frekuensi citra untuk konfigurasi LO dan IF tertentu serta menjelaskan mengapa citra perlu dibedakan dari sinyal yang diinginkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesetaraan selisih frekuensi terhadap LO.</li>
<li>Jarak frekuensi citra dari sinyal RF yang diinginkan.</li>
<li>Perbedaan keluaran mixer yang diinginkan dan respons terhadap masukan RF tak diinginkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Frekuensi citra, $f_\mathrm{img}$, adalah frekuensi masukan selain sinyal yang diinginkan yang memenuhi $|f_\mathrm{img}-f_\mathrm{LO}|=f_\mathrm{IF}$. Untuk injeksi sisi bawah, $f_\mathrm{img}=f_\mathrm{LO}-f_\mathrm{IF}$; untuk injeksi sisi atas, $f_\mathrm{img}=f_\mathrm{LO}+f_\mathrm{IF}$. Sumber: Maas (1992), Bab 2; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan injeksi sisi bawah, $f_\mathrm{RF}=f_\mathrm{LO}+f_\mathrm{IF}$ dan citra berada pada $f_\mathrm{LO}-f_\mathrm{IF}$, sehingga jarak keduanya $2f_\mathrm{IF}$. Dengan injeksi sisi atas, sinyal yang diinginkan berada pada $f_\mathrm{LO}-f_\mathrm{IF}$ dan citra pada $f_\mathrm{LO}+f_\mathrm{IF}$. Hitung kedua frekuensi dari LO, lalu verifikasi bahwa selisih mutlak masing-masing terhadap LO sama dengan IF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f_\mathrm{RF}=2{,}45\ \mathrm{GHz}$, $f_\mathrm{LO}=2{,}40\ \mathrm{GHz}$, dan $f_\mathrm{IF}=50\ \mathrm{MHz}$, frekuensi citra adalah $2{,}35\ \mathrm{GHz}$; selisih terhadap LO juga $50\ \mathrm{MHz}$. Latihan: untuk LO $1{,}00\ \mathrm{GHz}$ dan IF $25\ \mathrm{MHz}$ dengan injeksi sisi atas, hitung frekuensi sinyal yang diinginkan dan frekuensi citranya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas asal matematis frekuensi citra dan letaknya dalam spektrum; rancangan filter penolak citra dan spesifikasi penekanan citra tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini menggunakan konfigurasi LO dari Subbab 13B dan mendasari evaluasi keluaran serta kinerja konversi pada Subbab 13D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira citra adalah komponen jumlah keluaran mixer; citra adalah frekuensi masukan alternatif yang menghasilkan IF sama. Kesalahan lain ialah menghitung jarak citra sebagai $f_\mathrm{IF}$, bukan $2f_\mathrm{IF}$ pada konfigurasi dasar.</p>
</details>

<details>
<summary><h3>D. Keluaran Mixer dan Rugi Konversi</h3></summary>
<p><strong>Brief:</strong></p>
<p>Kinerja mixer dinilai antara lain dari daya sinyal pada frekuensi IF dibandingkan dengan daya RF yang tersedia pada masukan. Besaran ini membantu menghubungkan pencampuran ideal dengan hasil pengukuran rangkaian nyata.</p>
<h4>Tujuan</h4>
<p>Menghitung rugi konversi dari daya RF dan IF dalam dBm serta membedakannya dari penguatan daya biasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi rugi konversi untuk mixer pasif atau mixer yang memiliki rugi daya.</li>
<li>Penggunaan skala dBm untuk membandingkan daya masukan dan keluaran.</li>
<li>Pengaruh produk pencampuran tak diinginkan terhadap spektrum keluaran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_\mathrm{RF}$ adalah daya RF pada bidang acuan masukan dan $P_\mathrm{IF}$ adalah daya IF pada bidang acuan keluaran; keduanya dapat dinyatakan dalam mW atau dBm. Rugi konversi didefinisikan sebagai $L_\mathrm{conv}=P_\mathrm{RF}(\mathrm{dBm})-P_\mathrm{IF}(\mathrm{dBm})$. Sumber: Maas (1992), Bab 1–2; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur atau tetapkan daya RF dan IF pada bidang acuan yang dinyatakan, lalu kurangkan daya IF dari daya RF dalam dBm. Jika $L_\mathrm{conv}$ positif, daya IF lebih kecil daripada daya RF sebesar nilai tersebut. Untuk pencampuran ideal, identitas trigonometri menentukan frekuensi produk, tetapi tidak menetapkan rugi konversi rangkaian nyata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika daya RF pada masukan adalah $-20\ \mathrm{dBm}$ dan daya IF pada keluaran adalah $-27\ \mathrm{dBm}$, maka $L_\mathrm{conv}=7\ \mathrm{dB}$. Latihan: hitung rugi konversi bila daya RF $-15\ \mathrm{dBm}$ dan daya IF $-22{,}5\ \mathrm{dBm}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi evaluasi pada definisi dan perhitungan rugi konversi serta pengenalan produk spektrum; karakterisasi kompresi, isolasi port, dan desain transistor mixer tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4>
<p>Subbab 13A menjelaskan pembentukan komponen keluaran, sedangkan subbab ini mengukur perubahan daya pada komponen IF yang dipilih. Subbab 13E mengaitkan rugi tersebut dengan antarmuka LNA dan impedansi sistem.</p>
<h4>Kesalahan umum</h4>
<p>Membalik urutan pengurangan sehingga rugi konversi dilaporkan dengan tanda yang salah. Kesalahan lain ialah membandingkan daya yang diukur pada titik rangkaian berbeda tanpa menyebut bidang acuannya.</p>
</details>

<details>
<summary><h3>E. Antarmuka LNA–Mixer dan Acuan 50 Ohm</h3></summary>
<p><strong>Brief:</strong></p>
<p>Mixer menerima sinyal yang telah diperkuat LNA dan mengonversinya ke IF. Impedansi acuan 50 ohm memberi dasar konsisten untuk menghubungkan serta mengukur blok RF, tetapi tidak menjamin bahwa setiap impedansi internal mixer tepat 50 ohm.</p>
<h4>Tujuan</h4>
<p>Menjelaskan aliran sinyal dari LNA ke mixer dan menghitung perubahan daya sinyal akibat penguatan LNA serta rugi konversi mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutan blok LNA, mixer, dan keluaran IF dalam rantai penerima.</li>
<li>Penggunaan impedansi acuan 50 ohm untuk spesifikasi dan pengukuran RF.</li>
<li>Perhitungan neraca daya sederhana dengan penguatan LNA dan rugi konversi mixer.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_\mathrm{LNA}$ adalah penguatan daya LNA dalam dB, $L_\mathrm{conv}$ adalah rugi konversi mixer dalam dB, dan $P_\mathrm{IF}$ adalah daya IF dalam dBm. Untuk neraca daya ideal antartahap, $P_\mathrm{IF}=P_\mathrm{in}+G_\mathrm{LNA}-L_\mathrm{conv}$. Spesifikasi rancangan dalam buku ini menargetkan penguatan LNA 20–30 dB, noise figure kurang dari 1 dB, dan impedansi acuan 50 ohm; nilai tersebut adalah sasaran blok, bukan jaminan kinerja keseluruhan penerima. Sumber: Razavi (2012), Bab 6; Maas (1992), Bab 1–2; Pozar (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan daya masukan pada bidang acuan, tambahkan penguatan LNA dalam dB, kemudian kurangi rugi konversi mixer dalam dB. Sebagai contoh umum, $P_\mathrm{IF}(\mathrm{dBm})=P_\mathrm{in}(\mathrm{dBm})+G_\mathrm{LNA}(\mathrm{dB})-L_\mathrm{conv}(\mathrm{dB})$. Persamaan ini mengabaikan ketidakcocokan impedansi, kompresi, dan perubahan daya akibat jaringan antartahap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $P_\mathrm{in}=-80\ \mathrm{dBm}$, $G_\mathrm{LNA}=25\ \mathrm{dB}$, dan $L_\mathrm{conv}=7\ \mathrm{dB}$, daya IF ideal adalah $-62\ \mathrm{dBm}$. Latihan: hitung daya IF bila daya masukan $-75\ \mathrm{dBm}$, penguatan LNA $22\ \mathrm{dB}$, dan rugi konversi $8\ \mathrm{dB}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup neraca daya antartahap, sasaran LNA, dan penggunaan impedansi acuan 50 ohm. Analisis noise figure kaskade secara lengkap, rancangan jaringan pencocokan, antena, serta propagasi sinyal berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum hasil frekuensi pada Subbab 13B, kewaspadaan terhadap citra pada Subbab 13C, dan rugi konversi pada Subbab 13D untuk menempatkan mixer dalam konteks rantai LNA–mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap impedansi acuan 50 ohm berarti semua titik internal rangkaian selalu memiliki impedansi 50 ohm. Kesalahan lain ialah menjumlahkan rugi konversi dengan penguatan LNA tanpa memperhatikan tanda aljabarnya.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Mixer Dioda Schottky: Single-Ended, Single-Balanced, dan Double-Balanced</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konversi frekuensi menggunakan mixer dioda Schottky serta pengaruh topologi terhadap rugi konversi, isolasi, dan produk spurius. Mixer ditempatkan sesudah LNA dengan sasaran gain LNA 20–30 dB, noise figure kurang dari 1 dB, dan antarmuka sistem berimpedansi 50 ohm; pembahasan tidak mencakup antena.</p>

<details>
<summary><h3>A. Prinsip Konversi Frekuensi dan Keluarga Produk Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi keluaran utama dan mengidentifikasi produk pencampuran orde rendah dari frekuensi RF dan LO yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencampuran sebagai proses taklinier yang menghasilkan komponen jumlah dan selisih frekuensi.</li>
<li>Hubungan frekuensi RF, LO, dan IF untuk konversi turun.</li>
<li>Produk spurius berbentuk kombinasi bilangan bulat frekuensi masukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{RF}}$ adalah frekuensi radio, $f_{\mathrm{LO}}$ frekuensi osilator lokal, dan $f_{\mathrm{IF}}$ frekuensi antara, semuanya dalam hertz. Untuk konversi dasar, $f_{\mathrm{IF}}=\lvert f_{\mathrm{RF}}-f_{\mathrm{LO}}\rvert$; produk orde lebih tinggi dapat muncul pada $f_{m,n}=\lvert m f_{\mathrm{RF}}\pm n f_{\mathrm{LO}}\rvert$, dengan $m,n$ bilangan bulat tak negatif. Sumber: Maas (1992), Bab 5; Pozar (2011), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan sisi injeksi terlebih dahulu, lalu hitung $f_{\mathrm{IF}}=\lvert f_{\mathrm{RF}}-f_{\mathrm{LO}}\rvert$. Untuk menilai produk spurius, hitung $f_{m,n}$ bagi pasangan orde rendah yang relevan dan bandingkan dengan pita IF. Perkalian dua sinyal sinusoidal menjelaskan komponen utama: $\cos(2\pi f_{\mathrm{RF}}t)\cos(2\pi f_{\mathrm{LO}}t)=\frac{1}{2}\cos(2\pi(f_{\mathrm{RF}}-f_{\mathrm{LO}})t)+\frac{1}{2}\cos(2\pi(f_{\mathrm{RF}}+f_{\mathrm{LO}})t)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_{\mathrm{RF}}=2{,}450$ GHz dan $f_{\mathrm{LO}}=2{,}400$ GHz, maka $f_{\mathrm{IF}}=50$ MHz dan komponen jumlah berada pada $4{,}850$ GHz. Latihan: hitung IF untuk RF 915 MHz dan LO 865 MHz, lalu periksa apakah produk $2f_{\mathrm{RF}}-f_{\mathrm{LO}}$ berada di pita IF 40–60 MHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi analisis pada frekuensi hasil pencampuran dan penapisan konseptual. Perancangan kanal komunikasi, antena, dan pemrosesan sinyal IF lanjutan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan dasar frekuensi bagi model dioda pada 14B; identifikasi produk spurius digunakan kembali saat membandingkan topologi pada 14C–14E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap mixer hanya menghasilkan satu frekuensi keluaran dan mengabaikan komponen jumlah serta produk orde lebih tinggi. Kesalahan lain ialah memakai tanda selisih tanpa nilai mutlak sehingga frekuensi IF ditulis negatif.</p>
</details>

<details>
<summary><h3>B. Model Taklinier Dioda Schottky dan Pemompaan LO</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana konduktansi taklinier dioda Schottky yang dipompa LO menghasilkan pencampuran dan menentukan parameter model yang diperlukan untuk analisis awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan arus-tegangan eksponensial dan kapasitansi sambungan dioda.</li>
<li>Pembiasan atau operasi tanpa bias serta pengaruh amplitudo LO terhadap konduksi.</li>
<li>Perbedaan model perangkat ideal dan model yang memasukkan resistansi seri serta parasitik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model arus ideal dapat ditulis $i_D=I_S[\exp(v_D/(nV_T))-1]$, dengan $I_S$ arus saturasi dalam ampere, $n$ faktor idealitas, dan $V_T=kT/q$ tegangan termal dalam volt. Model praktis menambahkan resistansi seri $R_s$ dalam ohm dan kapasitansi sambungan $C_j$ dalam farad. Sumber: Maas (1992), Bab 5; Pozar (2011), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis tegangan dioda sebagai $v_D(t)=V_{\mathrm{LO}}\cos(2\pi f_{\mathrm{LO}}t)+v_{\mathrm{RF}}(t)$, dengan amplitudo dinyatakan dalam volt. Uraikan arus dioda di sekitar tegangan LO menggunakan deret Taylor: $i_D(v_{\mathrm{LO}}+v_{\mathrm{RF}})\approx i_D(v_{\mathrm{LO}})+g_1(t)v_{\mathrm{RF}}+\frac{1}{2}g_2(t)v_{\mathrm{RF}}^2$. Komponen periodik $g_1(t)$ dan $g_2(t)$ mencampurkan spektrum RF dengan harmonik LO; validitas model ditentukan oleh amplitudo sinyal dan rentang tegangan kerja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $T=300$ K, $V_T=kT/q\approx25{,}9$ mV. Untuk dioda dengan $n=1{,}1$, skala $nV_T$ sekitar 28,5 mV; perubahan tegangan sebesar skala tersebut mengubah faktor eksponensial ideal sekitar $e$. Latihan: hitung $nV_T$ pada 350 K untuk $n=1{,}2$, lalu jelaskan mengapa model ideal saja tidak cukup untuk memperkirakan rugi konversi pada frekuensi gelombang mikro.</p>
<h4>Batas Cakupan</h4>
<p>Model ini digunakan untuk memahami mekanisme pencampuran dan parameter awal. Ekstraksi model perangkat khusus dan simulasi elektromagnetik detail berada di luar cakupan subbab.</p>
<h4>Keterkaitan</h4>
<p>Model taklinier menjadi dasar rangkaian single-ended pada 14C dan menjelaskan cara jaringan seimbang pada 14D–14E memanfaatkan pembalikan polaritas sinyal.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap amplitudo LO tidak memengaruhi konduksi dioda dan konversi. Mengabaikan $R_s$ atau $C_j$ juga dapat menghasilkan perkiraan rugi dan respons frekuensi yang terlalu optimistis.</p>
</details>

<details>
<summary><h3>C. Mixer Schottky Single-Ended</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rugi konversi terukur pada mixer single-ended dan menguraikan jalur dasar injeksi RF, LO, serta pengambilan IF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu elemen dioda sebagai inti taklinier mixer.</li>
<li>Jaringan diplexer atau filter untuk memisahkan jalur RF, LO, dan IF.</li>
<li>Rugi konversi, kecocokan 50 ohm, serta kebocoran LO dan RF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rugi konversi $L_c$ dalam dB didefinisikan sebagai $L_c=10\log_{10}(P_{\mathrm{RF,av}}/P_{\mathrm{IF,out}})$, dengan $P_{\mathrm{RF,av}}$ daya RF tersedia pada masukan dan $P_{\mathrm{IF,out}}$ daya IF yang disalurkan ke beban. Nilai positif menunjukkan rugi. Sumber: Maas (1992), Bab 5–6; Pozar (2011), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan beban dan sumber acuan 50 ohm. Ukur daya RF tersedia dan daya IF pada port yang telah dikalibrasi, lalu hitung $L_c=10\log_{10}(P_{\mathrm{RF,av}}/P_{\mathrm{IF,out}})$. Jika daya dinyatakan dalam dBm, bentuk ekuivalennya ialah $L_c=P_{\mathrm{RF,av,dBm}}-P_{\mathrm{IF,out,dBm}}$. Catat daya LO, frekuensi, dan kondisi beban karena semuanya memengaruhi hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika daya RF tersedia adalah $-20$ dBm dan daya IF terukur $-27$ dBm, rugi konversi adalah 7 dB. Latihan: untuk daya RF $-15$ dBm dan rugi konversi 8 dB, tentukan daya IF dalam dBm dengan asumsi definisi daya yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas struktur satu dioda dan pengukuran rugi konversi. Teknik kompensasi isolasi dengan pasangan dioda dan cincin empat dioda dibahas pada subbab berikutnya; perancangan antena tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab 14B menjelaskan sumber taklinieritas diodanya. Dibandingkan dengan mixer single-balanced pada 14D, konfigurasi ini tidak memperoleh pembatalan kebocoran melalui pasangan seimbang.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan daya RF yang tersedia dengan daya yang benar-benar diserap tanpa menyatakan bidang referensi. Kesalahan lain ialah menyebut rugi konversi sebagai penguatan karena tanda selisih daya dibalik.</p>
</details>

<details>
<summary><h3>D. Mixer Schottky Single-Balanced</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pembatalan salah satu kebocoran port pada mixer single-balanced dan mengidentifikasi syarat keseimbangan yang membatasi pembatalan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pasangan dioda dan jaringan hibrida atau transformator untuk membentuk sinyal diferensial.</li>
<li>Pembatalan komponen LO atau RF pada port tertentu bergantung pada pemilihan topologi.</li>
<li>Sensitivitas isolasi terhadap ketidakseimbangan amplitudo, fase, dan parasitik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Isolasi port dalam dB dinyatakan sebagai $I_{A\rightarrow B}=P_A-P_B$, dengan daya pada port A dan B dinyatakan dalam dBm pada bidang referensi yang sama. Keseimbangan ideal menuntut kesamaan amplitudo dan beda fase yang sesuai dengan jaringan pembagi atau hibrida; definisi topologi menentukan port mana yang memperoleh pembatalan. Sumber: Maas (1992), Bab 6; Pozar (2011), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua lintasan yang seharusnya saling meniadakan, misalkan rasio amplitudo lintasan $r$ dan galat fase terhadap pembatalan ideal $\phi$ radian. Rasio amplitudo sisa adalah $|1-r e^{j\phi}|$, sehingga isolasi relatif idealnya $I=-20\log_{10}|1-r e^{j\phi}|$ dB. Dalam pengukuran, injeksikan nada LO pada daya tetap, ukur kebocoran di port yang dituju, lalu ulangi untuk RF dan IF; jangan menyamakan pembatalan satu jalur dengan isolasi semua port.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk lintasan beramplitudo sama dan galat fase 5 derajat, $|1-e^{j\phi}|=2\sin(2{,}5^\circ)\approx0{,}0872$, sehingga pembatalan relatif ideal sekitar 21,2 dB. Latihan: hitung pembatalan ideal untuk galat fase 2 derajat dan tentukan pengaruh selisih amplitudo 1 dB terhadap asumsi keseimbangan.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada prinsip keseimbangan dan isolasi port. Model detail transformator, tata letak papan, serta optimasi elektromagnetik tidak dihitung secara menyeluruh.</p>
<h4>Keterkaitan</h4>
<p>Topologi ini memperluas mixer single-ended 14C dengan lintasan pasangan. Subbab 14E menerapkan keseimbangan ganda untuk menekan kebocoran pada lebih dari satu port.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim pembatalan LO dan RF sekaligus tanpa memeriksa topologi serta port yang diseimbangkan. Menganggap beda fase saja menentukan isolasi, padahal ketakseimbangan amplitudo dan parasitik juga menyisakan sinyal.</p>
</details>

<details>
<summary><h3>E. Mixer Schottky Double-Balanced</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis fungsi cincin empat dioda pada mixer double-balanced serta membandingkan manfaat isolasi dan kebutuhan penggerakannya dengan topologi yang lebih sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi cincin empat dioda dengan komutasi oleh LO.</li>
<li>Pembatalan ideal komponen LO dan RF pada port keluaran tertentu.</li>
<li>Trade-off antara isolasi, rugi konversi, tingkat LO, dan kompleksitas jaringan balun.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Double-balanced berarti kedua sinyal masukan diterapkan secara seimbang sehingga komponen tertentu dari LO dan RF idealnya saling meniadakan pada port lain. $P_{\mathrm{LO}}$ adalah daya LO dalam dBm pada bidang referensi mixer; rugi konversi tetap dihitung sebagai selisih daya RF tersedia dan daya IF keluaran dalam dB. Sumber: Maas (1992), Bab 6–7; Pozar (2011), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada pendekatan komutasi, LO mengubah polaritas jalur RF secara berkala. Perkalian ideal dengan gelombang persegi ternormalisasi $q(t)$ menghasilkan $v_{\mathrm{IF}}(t)\propto v_{\mathrm{RF}}(t)q(t)$, dengan $q(t)=\frac{4}{\pi}[\sin(\omega_{\mathrm{LO}}t)+\frac{1}{3}\sin(3\omega_{\mathrm{LO}}t)+\cdots]$. Karena itu, keluaran memuat konversi oleh harmonik ganjil LO selain komponen dasar; penapisan IF memilih pita yang diinginkan. Verifikasi rancangan dengan mengukur rugi konversi dan isolasi untuk tingkat LO serta terminasi 50 ohm yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk RF 1,000 GHz dan LO 900 MHz, produk dasar berada pada IF 100 MHz; harmonik ketiga LO berada pada 2,700 GHz dan dapat menghasilkan produk pencampuran tambahan. Jika daya RF tersedia $-10$ dBm dan daya IF keluaran $-17$ dBm, rugi konversinya 7 dB. Latihan: identifikasi IF dari pencampuran RF 1,050 GHz dengan harmonik ketiga LO 300 MHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip cincin dioda, respons harmonik, dan ukuran kinerja. Implementasi IC aktif, desain balun terperinci, serta analisis antena berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 14D memperkenalkan pembatalan melalui keseimbangan tunggal. Subbab 14F menyatukan pemilihan topologi dengan prosedur evaluasi pada antarmuka penerima 50 ohm.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keseimbangan ganda menghapus seluruh produk spurius dan kebocoran pada perangkat nyata. Mengabaikan kebutuhan tingkat LO yang cukup untuk komutasi dapat menyebabkan rugi konversi dan isolasi menyimpang dari sasaran.</p>
</details>

<details>
<summary><h3>F. Pemilihan Topologi, Integrasi, dan Verifikasi Kinerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun keputusan pemilihan mixer dan prosedur verifikasi yang menghubungkan kinerja topologi dengan anggaran penerima berimpedansi 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan single-ended, single-balanced, atau double-balanced berdasarkan isolasi dan kompleksitas.</li>
<li>Penempatan mixer sesudah LNA dan konsekuensi rugi konversi terhadap tingkat sinyal IF.</li>
<li>Pengukuran daya LO, rugi konversi, isolasi port, dan respons terhadap terminasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gain LNA $G_{\mathrm{LNA}}$ dinyatakan dalam dB, noise figure LNA $NF_{\mathrm{LNA}}$ dalam dB, dan rugi konversi mixer $L_c$ dalam dB. Untuk estimasi tingkat sinyal dengan rugi pasif ekuivalen, $P_{\mathrm{IF}}\approx P_{\mathrm{RF}}+G_{\mathrm{LNA}}-L_c$ dalam dBm, dengan semua daya dirujuk pada bidang antarmuka yang konsisten. Sumber: Maas (1992), Bab 5–7; Pozar (2011), Bab 13; Razavi (2012).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan sasaran LNA 20–30 dB dan noise figure kurang dari 1 dB, lalu catat rugi konversi mixer serta tingkat IF yang dibutuhkan. Sebagai perkiraan tingkat sinyal, gunakan $P_{\mathrm{IF}}\approx P_{\mathrm{RF}}+G_{\mathrm{LNA}}-L_c$; untuk analisis noise berantai, konversikan faktor noise dan gain ke skala linear sebelum menerapkan persamaan Friis. Verifikasi dengan sumber RF, sumber LO, beban 50 ohm, dan instrumen terkalibrasi; ukur rugi konversi, isolasi tiap pasangan port, serta kestabilan hasil terhadap frekuensi dan daya LO.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $P_{\mathrm{RF}}=-70$ dBm, gain LNA 25 dB, dan rugi konversi mixer 7 dB, tingkat IF perkiraan adalah $-52$ dBm. Angka tersebut merupakan estimasi tingkat sinyal, bukan perhitungan noise figure sistem. Latihan: hitung tingkat IF untuk gain LNA 20 dB dan rugi konversi 9 dB pada masukan RF $-65$ dBm, lalu sebutkan dua pengukuran port yang diperlukan untuk memeriksa isolasi mixer.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menghubungkan kinerja LNA dan mixer pada tingkat sistem dasar. Analisis noise figure terperinci, rancangan penguat LNA, antena, dan pemrosesan sinyal setelah IF tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab 14A–14E menyediakan dasar konversi, model dioda, dan perbandingan tiga topologi. Subbab ini menutup bab dengan prosedur pemilihan dan pengukuran yang dapat diteruskan ke pembahasan integrasi penerima.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan besaran dB secara langsung dalam persamaan Friis tanpa mengubahnya ke skala linear. Kesalahan lain ialah memperlakukan gain LNA sebagai pengurang rugi konversi tanpa menyamakan bidang referensi dan kondisi terminasi.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Mixer Pasif CMOS Berbasis Sakelar dan Arsitektur Current-Driven</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konversi frekuensi menggunakan mixer pasif CMOS berbasis sakelar, termasuk cara arsitektur current-driven menghubungkan keluaran LNA dengan jaringan komutasi. Perancangan ditempatkan dalam rantai penerima dengan antarmuka nominal 50 ohm, LNA bergain 20–30 dB, dan sasaran noise figure LNA kurang dari 1 dB; spesifikasi LNA tersebut tidak dengan sendirinya menjamin noise figure keseluruhan penerima.</p>

<details>
<summary><h3>A. Prinsip Komutasi pada Mixer Pasif CMOS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komponen frekuensi keluaran yang dihasilkan oleh pengalian sinyal RF dengan fungsi komutasi lokal pada mixer pasif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transistor MOS sebagai sakelar yang dikendalikan sinyal local oscillator (LO).</li>
<li>Perkalian sinyal RF dengan fungsi komutasi periodik dan pembentukan pita sisi.</li>
<li>Pengaruh amplitudo LO, resistansi on, serta waktu transisi terhadap komutasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{RF}}$ adalah frekuensi masukan RF, $f_{\mathrm{LO}}$ frekuensi LO, dan $f_{\mathrm{IF}}$ frekuensi keluaran antara, semuanya dalam hertz. $R_{\mathrm{on}}$ menyatakan resistansi kanal sakelar saat aktif dalam ohm. Model komutasi ideal menganggap sakelar berganti antara keadaan konduksi dan nonkonduksi secara periodik. Sumber: Razavi (2012), Bab 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Komponen konversi orde pertama muncul pada $f_{\mathrm{IF}}=\lvert f_{\mathrm{RF}}-f_{\mathrm{LO}}\rvert$ dan $f_{\mathrm{RF}}+f_{\mathrm{LO}}$. Untuk komutasi ideal gelombang persegi bipolar dengan amplitudo $+1$ dan $-1$, koefisien fundamental LO bernilai $4/\pi$ dalam representasi sinus. Prosedur: tentukan frekuensi RF dan LO, hitung selisih serta jumlahnya, lalu identifikasi pita yang dilewatkan oleh jaringan IF. Koefisien ideal tidak memasukkan rugi sakelar, impedansi sumber, maupun pembebanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_{\mathrm{RF}}=2{,}400$ GHz dan $f_{\mathrm{LO}}=2{,}350$ GHz, maka $f_{\mathrm{IF}}=50$ MHz dan komponen jumlah berada pada $4{,}750$ GHz. Soal latihan: untuk $f_{\mathrm{RF}}=915$ MHz dan $f_{\mathrm{LO}}=900$ MHz, hitung frekuensi selisih dan jumlah serta tentukan komponen yang sesuai dengan IF 15 MHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada mekanisme komutasi dan komponen frekuensi dasar. Rancangan osilator, sintesis frekuensi, serta pemilihan kanal sistem tidak dibahas; antena juga berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan model operasi bagi analisis faktor konversi pada Subbab 15B. Konsep komutasi menjadi dasar pembahasan derau dan linearitas pada Subbab 15C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap mixer pasif menghasilkan hanya frekuensi selisih, padahal produk jumlah juga terbentuk. Menggunakan koefisien komutasi ideal sebagai faktor konversi nyata tanpa memperhitungkan rugi dan impedansi.</p>
</details>

<details>
<summary><h3>B. Faktor Konversi, Rugi, dan Pembebanan Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rugi konversi dari rasio daya RF dan IF dengan kondisi impedansi ukur yang dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi conversion loss untuk mixer pasif.</li>
<li>Perbedaan daya tersedia, daya masuk, dan daya yang diterima beban.</li>
<li>Pengaruh resistansi sakelar serta jaringan pencocokan terhadap hasil konversi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{RF}}$ adalah daya RF yang digunakan sebagai acuan, sedangkan $P_{\mathrm{IF}}$ adalah daya pada keluaran IF, keduanya dalam watt atau dBm. Rugi konversi $L_{\mathrm{c}}$ dinyatakan dalam desibel dan didefinisikan positif ketika daya IF lebih kecil daripada daya RF acuan. Impedansi nominal port RF dalam konteks bab ini adalah 50 ohm; nilai tersebut tidak otomatis berlaku untuk node internal mixer. Sumber: Razavi (2012), Bab 6; Maas (1992), pembahasan mixer pasif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan daya terukur pada bidang acuan yang sama, $L_{\mathrm{c}}=10\log_{10}(P_{\mathrm{RF}}/P_{\mathrm{IF}})$. Jika kedua daya dinyatakan dalam dBm, $L_{\mathrm{c}}=P_{\mathrm{RF,dBm}}-P_{\mathrm{IF,dBm}}$. Tetapkan bidang acuan dan impedansi terlebih dahulu, ukur atau hitung daya RF yang masuk, kemudian hitung daya IF pada beban; jangan mencampur daya tersedia sumber dengan daya yang benar-benar diterima port.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $P_{\mathrm{RF}}=-20$ dBm dan $P_{\mathrm{IF}}=-27$ dBm, rugi konversi adalah $L_{\mathrm{c}}=7$ dB. Soal latihan: jika daya RF pada bidang acuan adalah $-15$ dBm dan rugi konversi terukur 6 dB, hitung daya IF pada bidang acuan keluaran yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Analisis difokuskan pada rugi konversi dan pembebanan port mixer. Rancangan jaringan pencocokan antena serta analisis detail saluran transmisi tidak dibahas; pencocokan 50 ohm hanya dipakai sebagai kondisi antarmuka RF bila sesuai.</p>
<h4>Keterkaitan</h4>
<p>Subbab 15A menjelaskan asal komponen keluaran yang diukur di sini. Nilai rugi konversi menjadi masukan bagi anggaran derau pada Subbab 15C dan pemilihan antarmuka current-driven pada Subbab 15D.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung selisih daya dBm dengan tanda terbalik sehingga rugi konversi tampak negatif. Membandingkan daya pada bidang acuan atau impedansi yang berbeda tanpa koreksi.</p>
</details>

<details>
<summary><h3>C. Derau, Linearitas, dan Isolasi pada Mixer Sakelar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kontribusi derau dan batas linearitas mixer dengan membedakan kinerja mixer dari spesifikasi LNA di depannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Derau termal resistansi kanal dan kontribusi rugi konversi pasif.</li>
<li>Komponen intermodulasi serta titik potong orde ketiga sebagai ukuran linearitas.</li>
<li>Kopling LO ke port RF atau IF dan konsekuensi isolasi yang terbatas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$T$ adalah suhu dalam kelvin, $k$ konstanta Boltzmann dalam joule per kelvin, dan $B$ lebar pita derau dalam hertz. $P_{\mathrm{IM3}}$ adalah daya produk intermodulasi orde ketiga; IIP3 adalah titik potong orde ketiga yang dirujuk ke masukan, dalam dBm. Noise figure (NF) menyatakan degradasi rasio signal-to-noise dalam dB. Sumber: Razavi (2012), Bab 6; Lee (2004), Bab 13; Keysight Technologies, AN 57-1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daya derau termal tersedia pada resistor dapat diperkirakan dengan $P_n=kTB$. Untuk mixer pasif yang dimodelkan sebagai jaringan pasif pada suhu acuan dan dengan definisi bidang acuan konsisten, rugi konversi menambah degradasi rasio signal-to-noise; evaluasi aktual tetap memerlukan konfigurasi port dan pengukuran yang tepat. Untuk uji dua nada, pendekatan ekstrapolasi orde ketiga memberi $\mathrm{IIP3}=P_{\mathrm{tone}}+\Delta/2$, dengan $\Delta$ selisih daya fundamental dan produk IM3 dalam dB pada keluaran. Ukur fundamental dan IM3 pada rentang kecil-sinyal sebelum ekstrapolasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $T=290$ K dan $B=1$ MHz, $P_n=kTB\approx4{,}00\times10^{-15}$ W, setara kira-kira $-114$ dBm. Dalam uji dua nada pada mixer pasif, jika tiap nada masukan bernilai $-25$ dBm dan produk IM3 36 dB di bawah fundamental, maka $\mathrm{IIP3}=-25+36/2=-7$ dBm. Soal latihan: hitung IIP3 jika selisih fundamental terhadap IM3 adalah 30 dB dan tiap nada masukan $-25$ dBm.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas derau, intermodulasi, dan kebocoran antarpelabuhan mixer. Syarat NF kurang dari 1 dB berlaku sebagai sasaran LNA dalam cakupan buku, bukan spesifikasi otomatis bagi mixer pasif atau keseluruhan penerima. Pengukuran NF rinci dibatasi pada prinsip bidang acuan dan ketidakpastian.</p>
<h4>Keterkaitan</h4>
<p>Rugi konversi dari Subbab 15B memengaruhi penilaian derau. Subbab 15D menggunakan pemahaman impedansi dan linearitas ini untuk menata antarmuka arus LNA–mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan NF LNA kurang dari 1 dB dengan NF rantai penerima, tanpa memasukkan rugi dan derau tahap berikutnya. Menghitung IIP3 dari satu titik ukur yang sudah memasuki kompresi atau tidak mengikuti kemiringan orde ketiga.</p>
</details>

<details>
<summary><h3>D. Arsitektur Current-Driven dan Antarmuka LNA–Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan hubungan arus masukan, transkonduktansi penggerak, dan beban mixer dalam perancangan antarmuka current-driven.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggerak transkonduktansi yang menyuplai arus RF ke pasangan sakelar CMOS.</li>
<li>Perbedaan node berimpedansi rendah untuk penggerak arus dan port eksternal nominal 50 ohm.</li>
<li>Pengaruh beban IF, resistansi sakelar, headroom tegangan, dan ayunan arus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$g_m$ adalah transkonduktansi penggerak dalam siemens, $v_{\mathrm{RF}}$ tegangan RF dalam volt, dan $i_{\mathrm{RF}}$ arus RF dalam ampere. $R_{\mathrm{L}}$ adalah impedansi beban efektif pada node yang dianalisis dalam ohm. Arsitektur current-driven berarti sinyal yang menggerakkan jaringan komutasi direpresentasikan terutama sebagai arus; istilah ini tidak menyatakan bahwa semua port sistem merupakan sumber arus ideal. Sumber: Razavi (2012), Bab 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan sinyal kecil, $i_{\mathrm{RF}}=g_m v_{\mathrm{RF}}$. Tegangan pada beban efektif diperkirakan dengan $v_{\mathrm{RF}}=i_{\mathrm{RF}}R_{\mathrm{L}}$ untuk model resistif sederhana. Prosedur desain: tetapkan impedansi sumber RF, tentukan arus yang diperlukan, pilih $g_m$ dan ayunan tegangan yang memenuhi headroom, lalu evaluasi pembagian arus melalui sakelar serta beban. Bila port RF harus melihat 50 ohm, verifikasi impedansi pada bidang port, bukan hanya impedansi internal node komutasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $v_{\mathrm{RF}}=10$ mV puncak dan $g_m=20$ mS, arus puncak penggerak adalah $i_{\mathrm{RF}}=0{,}20$ mA. Jika beban efektif node adalah 100 ohm, model sederhana memberi ayunan tegangan 20 mV puncak. Soal latihan: tentukan arus puncak untuk $g_m=15$ mS dan masukan 8 mV puncak, lalu hitung tegangan pada beban 80 ohm.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup antarmuka listrik LNA–mixer dan perilaku sinyal kecil. Detail transistor-level lengkap, stabilitas LNA, serta perancangan jaringan eksternal di luar antarmuka nominal 50 ohm dikecualikan; antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 15C memberi batas derau dan linearitas yang harus dipenuhi oleh antarmuka. Subbab 15E menyatukan pemilihan topologi, pencocokan, serta pemeriksaan kinerja dalam alur verifikasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap node internal berimpedansi rendah harus selalu bernilai 50 ohm, padahal 50 ohm merupakan kondisi antarmuka yang ditentukan pada bidang port. Mengabaikan headroom dan mengasumsikan penggerak arus ideal ketika ayunan tegangan membatasi komutasi.</p>
</details>

<details>
<summary><h3>E. Alur Perancangan dan Verifikasi Mixer CMOS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun urutan verifikasi mixer pasif CMOS dari kondisi port dan frekuensi hingga rugi konversi, derau, linearitas, dan isolasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan frekuensi RF, LO, IF, serta impedansi dan bidang acuan pengukuran.</li>
<li>Simulasi atau pengukuran rugi konversi, kebocoran LO, dan respons dua nada.</li>
<li>Integrasi hasil mixer dengan anggaran rantai penerima yang memuat LNA.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_{\mathrm{LNA}}$ adalah gain daya LNA dalam dB, dengan sasaran 20–30 dB dalam cakupan buku. $L_{\mathrm{c}}$ adalah rugi konversi mixer dalam dB, sedangkan $P_{\mathrm{LO}}$ adalah daya penggerak LO pada bidang port yang ditetapkan dalam dBm. NF rantai penerima harus dihitung atau diukur pada kondisi sistem yang dinyatakan, bukan disamakan dengan NF LNA. Sumber: Razavi (2012), Bab 6; Lee (2004), Bab 13; Keysight Technologies, AN 5989-8056.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pencatatan gain dan rugi dalam dB, perkiraan level keluaran IF adalah $P_{\mathrm{IF,dBm}}=P_{\mathrm{RF,dBm}}+G_{\mathrm{LNA,dB}}-L_{\mathrm{c,dB}}$, dengan asumsi level RF yang digunakan berada pada bidang keluaran LNA dan tidak ada rugi tambahan di antara tahap. Verifikasi berurutan: tetapkan bidang acuan 50 ohm pada port yang memang dirancang untuk itu; ukur kondisi LO dan frekuensi konversi; ukur rugi konversi serta kebocoran; lakukan uji dua nada; kemudian susun anggaran derau dengan memasukkan gain LNA, rugi mixer, dan kondisi pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika level pada keluaran LNA adalah $-40$ dBm dan rugi konversi mixer 8 dB, maka level IF diperkirakan $-48$ dBm sebelum rugi tambahan. Gain LNA 25 dB dari masukan $-65$ dBm menghasilkan level keluaran LNA $-40$ dBm, konsisten dengan perhitungan tersebut. Soal latihan: hitung level IF untuk masukan LNA $-70$ dBm, gain 22 dB, rugi konversi 7 dB, dan rugi antartahap 1 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan alur evaluasi rangkaian LNA–mixer dan metrik portnya. Perancangan antena, protokol komunikasi, pemilihan kanal, serta detail alat ukur di luar prinsip bidang acuan dan ketidakpastian tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 15A–15D menyediakan model komutasi, rugi, derau, linearitas, serta antarmuka arus yang diperlukan dalam verifikasi. Hasilnya menjadi masukan bagi bab berikutnya mengenai integrasi dan evaluasi rantai penerima RF.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan gain LNA dan rugi mixer tanpa mencatat rugi antartahap atau bidang acuan daya. Membandingkan hasil NF dari konfigurasi pengukuran berbeda tanpa memperhitungkan ketidakpastian dan impedansi terminasi.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Mixer Aktif Sel Gilbert: Topologi, Penguatan Konversi, dan Noise Figure</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan sel Gilbert sebagai mixer aktif untuk mengubah frekuensi sinyal RF menjadi frekuensi antara (IF), dengan perhatian pada penguatan konversi dan kontribusi noise. Perancangan dibahas sebagai bagian dari rantai penerima yang menggunakan antarmuka 50 ohm dan LNA dengan penguatan 20–30 dB serta noise figure kurang dari 1 dB; kinerja sistem bergantung pada pembagian penguatan dan anggaran noise di antara tahap-tahap tersebut.</p>

<details>
<summary><h3>A. Fungsi Pencampuran dan Hubungan Frekuensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi keluaran utama mixer dari frekuensi RF dan LO serta mengidentifikasi produk pencampuran yang perlu ditapis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Operasi perkalian sinyal RF dan LO pada mixer.</li>
<li>Produk jumlah dan selisih frekuensi serta pemilihan IF.</li>
<li>Perbedaan frekuensi yang diinginkan, harmonik, dan produk intermodulasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_\mathrm{RF}$ adalah frekuensi masukan RF, $f_\mathrm{LO}$ frekuensi osilator lokal, dan $f_\mathrm{IF}$ frekuensi keluaran yang dipilih, semuanya dalam hertz. Pencampuran ideal menghasilkan komponen pada $f_\mathrm{RF}+f_\mathrm{LO}$ dan $|f_\mathrm{RF}-f_\mathrm{LO}|$. Sumber: Razavi (2012), Bab 6; Maas (1992), pembahasan mixer dan produk pencampuran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemilihan injeksi LO di atas RF, gunakan $f_\mathrm{IF}=f_\mathrm{LO}-f_\mathrm{RF}$. Tentukan dahulu IF yang diperlukan, lalu hitung $f_\mathrm{LO}=f_\mathrm{RF}+f_\mathrm{IF}$. Periksa pula produk jumlah dan produk harmonik yang mungkin jatuh di dalam pita keluaran sebelum menetapkan tapis IF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_\mathrm{RF}=900\,\mathrm{MHz}$ dan $f_\mathrm{IF}=100\,\mathrm{MHz}$, injeksi LO di atas RF memerlukan $f_\mathrm{LO}=1000\,\mathrm{MHz}$; produk selisihnya 100 MHz dan produk jumlahnya 1900 MHz. Latihan: hitung frekuensi LO untuk $f_\mathrm{RF}=2{,}4\,\mathrm{GHz}$ dan $f_\mathrm{IF}=200\,\mathrm{MHz}$ pada injeksi LO di atas RF.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas hubungan frekuensi dan pemilihan produk keluaran, bukan sintesis LO, perancangan tapis terperinci, atau antena.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan sasaran frekuensi untuk topologi sel Gilbert pada 16B dan menjadi dasar penentuan penguatan konversi pada 16D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memilih tanda selisih frekuensi secara keliru atau mengabaikan produk jumlah yang dapat membebani tapis keluaran.</p>
</details>

<details>
<summary><h3>B. Struktur Sel Gilbert dan Aliran Sinyal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fungsi pasangan transkonduktansi, pasangan pensaklaran, dan beban dalam sel Gilbert diferensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pasangan diferensial masukan yang mengubah tegangan RF menjadi arus.</li>
<li>Empat transistor pensaklaran yang dikendalikan sinyal LO diferensial.</li>
<li>Beban keluaran yang mengubah arus hasil pencampuran menjadi tegangan IF.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$g_m$ menyatakan transkonduktansi pasangan masukan dalam siemens, $R_L$ beban efektif per sisi dalam ohm, dan $v_\mathrm{RF,d}$ tegangan RF diferensial dalam volt. Sel Gilbert menggabungkan transkonduktansi dan pembalikan arus oleh jaringan pensaklaran sehingga keluaran memuat hasil kali komponen RF dan LO. Sumber: Gilbert (1968), hlm. 365–373; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan sinyal kecil, pasangan masukan menghasilkan $i_\mathrm{RF,d}\approx g_m v_\mathrm{RF,d}$. Jaringan LO mengarahkan arus ini secara bergantian ke cabang keluaran. Untuk menganalisis sel, tentukan dahulu arus diferensial masukan, lalu tetapkan keadaan konduksi sakelar pada tiap polaritas LO, dan akhirnya hitung tegangan keluaran melalui beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $g_m=20\,\mathrm{mS}$ dan $v_\mathrm{RF,d}=10\,\mathrm{mV}$, amplitudo arus diferensial pendekatan adalah $0{,}20\,\mathrm{mA}$. Latihan: hitung arus diferensial untuk $g_m=12\,\mathrm{mS}$ dan masukan diferensial $8\,\mathrm{mV}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya ialah pembagian fungsi blok dan aliran arus dalam sel aktif. Detail tata letak transistor dan model proses CMOS berada di luar pembahasan.</p>
<h4>Keterkaitan</h4>
<p>Subbab 16A menetapkan produk frekuensi yang dicari; struktur pada subbab ini menjadi landasan untuk memahami pensaklaran LO pada 16C dan penguatan konversi pada 16D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan analisis yang umum ialah memperlakukan sel sebagai penguat RF biasa dan mengabaikan bahwa polaritas arus keluaran ditentukan oleh LO.</p>
</details>

<details>
<summary><h3>C. Penggerak LO dan Operasi Pensaklaran Diferensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai apakah amplitudo LO cukup untuk mengendalikan perpindahan arus pada pasangan sakelar secara efektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peran tegangan diferensial LO dalam memilih cabang arus.</li>
<li>Pengaruh amplitudo LO terhadap transisi dan kehilangan konversi.</li>
<li>Kompromi antara penggerak sakelar, daya LO, dan batas tegangan rangkaian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_\mathrm{LO,d}$ adalah tegangan LO diferensial puncak dalam volt, sedangkan $V_\mathrm{OV}$ menyatakan tegangan overdrive transistor dalam volt. Pensaklaran yang lebih tegas umumnya memerlukan ayunan LO yang memadai terhadap karakteristik sakelar, dengan tetap mematuhi batas tegangan perangkat. Sumber: Razavi (2012), Bab 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan pasangan diferensial, pembagian arus dipengaruhi oleh rasio $v_\mathrm{LO,d}/(2V_T)$, dengan $V_T=kT/q$ sebagai tegangan termal. Pada suhu ruang, $V_T$ sekitar $25{,}9\,\mathrm{mV}$. Evaluasi amplitudo diferensial LO terhadap tegangan termal dan overdrive, kemudian verifikasi melalui simulasi bahwa arus berpindah cukup jauh tanpa melampaui batas tegangan transistor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suhu ruang dengan $v_\mathrm{LO,d}=200\,\mathrm{mV}$ puncak, rasio $v_\mathrm{LO,d}/(2V_T)$ sekitar $3{,}86$, sehingga penggerak LO cukup kuat untuk menghasilkan perpindahan arus yang tajam dalam pendekatan pasangan diferensial. Latihan: hitung rasio tersebut untuk ayunan LO diferensial $120\,\mathrm{mV}$ pada suhu ruang.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup prinsip pengendalian sakelar, bukan desain osilator lokal, jaringan distribusi LO skala chip, atau teknik pembangkitan frekuensi.</p>
<h4>Keterkaitan</h4>
<p>Subbab 16B memperkenalkan jaringan sakelar; hasil evaluasi penggerak LO di sini menentukan seberapa dekat penguatan aktual pada 16D terhadap nilai ideal.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ayunan LO yang terlalu kecil dapat menyebabkan perpindahan arus tidak tuntas. Sebaliknya, ayunan berlebihan dapat melanggar batas tegangan perangkat atau meningkatkan konsumsi daya.</p>
</details>

<details>
<summary><h3>D. Penguatan Konversi Tegangan dan Pencocokan 50 Ohm</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penguatan konversi tegangan sel Gilbert dan menilai pengaruh beban terhadap antarmuka 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi penguatan konversi dari masukan RF ke keluaran IF.</li>
<li>Ketergantungan penguatan pada $g_m$ dan beban efektif.</li>
<li>Perbedaan beban internal sel dengan terminasi eksternal 50 ohm.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$A_\mathrm{conv}$ adalah rasio tegangan keluaran IF terhadap tegangan masukan RF pada kondisi impedansi yang dinyatakan, dan dapat dilaporkan dalam V/V atau dB. $R_L$ merupakan beban efektif per sisi; impedansi 50 ohm adalah acuan antarmuka RF, bukan nilai yang otomatis sama dengan beban kolektor atau drain. Sumber: Razavi (2012), Bab 6; Pozar (2011), pembahasan jaringan pencocokan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sakelar ideal yang menghasilkan fungsi pensaklaran persegi dan masukan RF sinusoidal, komponen fundamental fungsi pensaklaran memberi pendekatan $A_\mathrm{conv}\approx (2/\pi)g_mR_L$. Konversi ke desibel dilakukan dengan $G_\mathrm{conv,dB}=20\log_{10}|A_\mathrm{conv}|$. Nyatakan kondisi beban dan definisi tegangan diferensial sebelum membandingkan hasil ukur atau simulasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $g_m=20\,\mathrm{mS}$ dan $R_L=500\,\Omega$, diperoleh $A_\mathrm{conv}\approx(2/\pi)(0{,}020)(500)=6{,}37\,\mathrm{V/V}$, setara sekitar $16{,}1\,\mathrm{dB}$. Latihan: hitung penguatan konversi untuk $g_m=15\,\mathrm{mS}$ dan $R_L=400\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menilai penguatan konversi dan peran beban. Rincian desain jaringan pencocokan pita lebar dan analisis stabilitas penguat tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Nilai $g_m$ berasal dari struktur pada 16B, sementara kualitas pensaklaran LO pada 16C menentukan ketepatan pendekatan ideal. Penguatan ini menjadi masukan bagi perhitungan NF pada 16E.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan penguatan arus dengan penguatan tegangan dapat menghasilkan angka dB yang keliru. Kesalahan lain ialah menyamakan $R_L$ internal dengan terminasi 50 ohm tanpa menghitung transformasi impedansi.</p>
</details>

<details>
<summary><h3>E. Noise Figure Mixer dan Anggaran Noise</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung noise figure mixer dan kontribusinya terhadap noise figure total rantai penerima.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi noise figure sebagai degradasi rasio sinyal terhadap noise.</li>
<li>Kontribusi noise transistor masukan, sakelar, dan beban.</li>
<li>Pengaruh penguatan LNA sebelum mixer terhadap anggaran noise kaskade.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$F$ adalah faktor noise tak berdimensi dan $NF=10\log_{10}F$ dinyatakan dalam dB. $G_1$ dan $G_2$ adalah penguatan daya linear tahap pertama dan kedua; $F_1$ dan $F_2$ adalah faktor noise masing-masing tahap. Sumber: Razavi (2012), Bab 6; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua tahap yang tersusun berurutan, persamaan Friis adalah $F_\mathrm{total}=F_1+(F_2-1)/G_1$. Ubah nilai dB menjadi linear dengan $F=10^{NF/10}$ dan $G=10^{G_\mathrm{dB}/10}$ sebelum menghitung; konversikan kembali hasil akhir ke dB. Persamaan ini mengasumsikan faktor noise dan penguatan dinyatakan untuk kondisi impedansi serta pita yang konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LNA memiliki penguatan 25 dB dan $NF_1=0{,}8\,\mathrm{dB}$, sedangkan mixer memiliki $NF_2=10\,\mathrm{dB}$, maka $G_1=316{,}2$, $F_1=1{,}202$, dan $F_2=10$. Hasilnya $F_\mathrm{total}\approx1{,}230$, atau $NF_\mathrm{total}\approx0{,}90\,\mathrm{dB}$. Latihan: hitung NF total untuk LNA dengan penguatan 20 dB dan NF 0,9 dB diikuti mixer dengan NF 12 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup noise mixer dan kaskade LNA–mixer. Metode kalibrasi alat ukur noise secara terperinci serta noise antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Penguatan konversi pada 16D membantu menentukan kontribusi mixer sesudah LNA. Subbab 16F menghubungkan target NF dengan pilihan desain dan validasi pengukuran.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan nilai NF dalam dB secara langsung tidak sesuai dengan persamaan Friis. Kesalahan lainnya ialah memasukkan penguatan dB ke persamaan tanpa mengubahnya menjadi besaran linear.</p>
</details>

<details>
<summary><h3>F. Kompromi Desain, Validasi, dan Diagnosis Kinerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan desain sel Gilbert yang menghubungkan penguatan konversi, NF, kondisi pencocokan, dan hasil pengukuran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kompromi antara $g_m$, arus bias, beban, dan penguatan konversi.</li>
<li>Pemeriksaan konsistensi impedansi 50 ohm pada port masukan dan keluaran yang ditetapkan.</li>
<li>Pemisahan kerugian konversi intrinsik dari rugi jaringan dan ketidakpastian pengukuran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_\mathrm{RF}$ adalah daya RF masukan, $P_\mathrm{IF}$ daya IF keluaran, dan $L_\mathrm{conv}=P_\mathrm{RF}-P_\mathrm{IF}$ adalah rugi konversi bila keluaran lebih kecil daripada masukan, semuanya dalam dBm atau dB sesuai penggunaannya. Sumber: Maas (1992), pembahasan karakterisasi mixer; Keysight Technologies, Minimize Noise Figure Uncertainties (AN 5989-8056).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengukuran daya, hitung $G_\mathrm{conv,dB}=P_\mathrm{IF}-P_\mathrm{RF}$ setelah mengoreksi rugi kabel, tapis, dan jaringan yang berada di antara bidang kalibrasi dan perangkat. Untuk pemeriksaan desain: tetapkan frekuensi RF, LO, dan IF; ukur atau simulasi penguatan konversi; ukur NF dengan kondisi sumber yang sesuai; lalu ulangi pada beban dan bias yang ditetapkan. Catat daya LO, temperatur, lebar pita, serta bidang referensi pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika daya RF pada bidang masukan adalah $-30\,\mathrm{dBm}$ dan daya IF pada bidang keluaran adalah $-14\,\mathrm{dBm}$ setelah koreksi rugi, penguatan konversi daya ialah $16\,\mathrm{dB}$. Latihan: tentukan penguatan konversi bila daya masukan $-25\,\mathrm{dBm}$ dan keluaran IF $-11\,\mathrm{dBm}$, kemudian sebutkan dua rugi ukur yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada validasi mixer aktif dan integrasinya dengan LNA. Pembahasan tidak mencakup antena, sistem komunikasi lengkap, atau prosedur kalibrasi instrumen langkah demi langkah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum keputusan yang diperoleh dari topologi 16B, penggerak LO 16C, penguatan 16D, dan anggaran noise 16E, lalu mengaitkannya dengan spesifikasi rantai RF 50 ohm.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan rugi kabel dan tapis membuat penguatan konversi terukur tampak lebih rendah daripada nilai perangkat. Membandingkan NF dari pengukuran dengan bidang referensi atau lebar pita berbeda juga menghasilkan kesimpulan yang tidak konsisten.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Isolasi Port LO–RF, LO–IF, RF–IF, dan Analisis Spurious Mixer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan aliran sinyal yang diinginkan dan kebocoran antarp port pada mixer konversi frekuensi, serta cara mengidentifikasi produk spurious yang dapat mengganggu keluaran. Pembahasan memakai impedansi acuan 50 Ω dan mengaitkan kebocoran LO ke masukan RF dengan kebutuhan menjaga kinerja rantai penerima yang mencakup LNA bergain 20–30 dB dan noise figure kurang dari 1 dB.</p>

<details>
<summary><h3>A. Definisi dan Pengukuran Isolasi Antarp Port Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung isolasi antarp dua port mixer dari daya masukan dan daya bocor terukur, lalu menafsirkan hasilnya dalam dB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Port LO, RF, dan IF serta arah aliran sinyal konversi yang diinginkan.</li>
<li>Definisi isolasi sebagai perbandingan daya masukan terhadap daya bocor pada port lain.</li>
<li>Pengukuran berbasis parameter hamburan dengan impedansi acuan 50 Ω.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_i$ adalah daya yang diberikan ke port penggerak dan $P_j$ adalah daya bocor yang diterima pada port lain, keduanya dalam mW atau dBm. Isolasi positif $I_{i\to j}$ dinyatakan dalam dB. Untuk port yang diakhiri 50 Ω, parameter $S_{ji}$ menyatakan gelombang keluar di port $j$ akibat gelombang masuk di port $i$. Sumber: Maas (1992), Bab 2; Pozar (2011), pembahasan parameter hamburan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $I_{i\to j}=10\log_{10}(P_i/P_j)=P_i\text{(dBm)}-P_j\text{(dBm)}$. Untuk pengukuran dua-port terkalibrasi dengan port lain diterminasi 50 Ω, $I_{i\to j}=-20\log_{10}|S_{ji}|$. Tetapkan frekuensi uji, daya masukan, dan terminasi; ukur daya bocor pada port tujuan; kurangi tingkat daya bocor dari tingkat daya masukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Daya LO masukan 0 dBm dan kebocoran yang terukur pada port RF −32 dBm menghasilkan isolasi LO–RF sebesar 32 dB. Latihan: hitung isolasi jika daya RF masukan −10 dBm dan daya bocor pada IF −48 dBm.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas definisi dan pengukuran isolasi pada port mixer berimpedansi 50 Ω. Kalibrasi VNA secara rinci dan rancangan jaringan pencocokan dibatasi ke materi pengukuran dan matching pada bab lain; pembahasan antena tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan ukuran bersama untuk subbab 17B–17D; hasil isolasi tersebut menjadi masukan dalam penilaian kebocoran dan spurious pada subbab 17E.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan tanda isolasi positif dengan nilai $S_{ji}$ dalam dB yang lazimnya negatif. Kesalahan lain ialah membandingkan daya pada terminasi berbeda tanpa memperhitungkan perubahan kondisi pengukuran.</p>
</details>

<details>
<summary><h3>B. Kebocoran LO ke Port RF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan tingkat kebocoran LO pada port RF dan menilai pengaruhnya terhadap masukan penerima yang terhubung ke LNA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mekanisme kopling langsung dan ketakseimbangan sakelar atau rangkaian mixer.</li>
<li>Pengaruh kebocoran LO pada port RF terhadap spektrum dan risiko pemancaran balik di jalur masukan.</li>
<li>Pemeriksaan isolasi menggunakan terminasi 50 Ω dan daya LO yang ditetapkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{LO}}$ adalah daya LO yang diberikan ke port LO, $P_{\mathrm{RF,leak}}$ ialah daya LO terukur pada port RF, dan $I_{\mathrm{LO-RF}}$ ialah isolasi LO–RF dalam dB. Frekuensi LO dinyatakan $f_{\mathrm{LO}}$ dalam Hz. Sumber: Maas (1992), Bab 2 dan 7; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $I_{\mathrm{LO-RF}}=P_{\mathrm{LO}}\text{(dBm)}-P_{\mathrm{RF,leak}}\text{(dBm)}$. Ukur spektrum port RF pada $f_{\mathrm{LO}}$ dengan port RF diterminasi 50 Ω; pastikan tingkat dasar instrumen berada cukup rendah; hitung selisih daya sesuai persamaan. Jika nilai isolasi diketahui, perkiraan kebocoran ialah $P_{\mathrm{RF,leak}}=P_{\mathrm{LO}}-I_{\mathrm{LO-RF}}$ dalam dBm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $P_{\mathrm{LO}}=+7$ dBm dan isolasi LO–RF 35 dB, kebocoran terhitung $-28$ dBm. Latihan: untuk daya LO +10 dBm dan kebocoran terukur −24 dBm, hitung isolasi LO–RF serta jelaskan apakah tingkat kebocoran perlu dicatat sebagai sinyal pada $f_{\mathrm{LO}}$ di port RF.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah kebocoran LO pada port RF mixer dan implikasinya bagi masukan LNA dengan gain 20–30 dB serta noise figure kurang dari 1 dB. Analisis stabilitas LNA, rancangan pelindung tingkat sistem, dan perilaku antena tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Definisi isolasi pada 17A digunakan untuk mengukur LO–RF; kebocoran pada port RF kemudian dibandingkan dengan jalur LO–IF pada 17C dan dimasukkan ke daftar kandidat spurious pada 17E.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur komponen pada $f_{\mathrm{LO}}$ tanpa memastikan bahwa kebocoran tersebut bukan kebocoran kabel atau instrumen. Mengabaikan gain LNA saat menilai konsekuensi sinyal LO yang masuk ke rantai RF juga dapat menghasilkan perkiraan tingkat sinyal yang keliru.</p>
</details>

<details>
<summary><h3>C. Kebocoran LO ke Port IF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung isolasi LO–IF dan memisahkan komponen bocor pada $f_{\mathrm{LO}}$ dari komponen IF hasil konversi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kebocoran langsung LO pada keluaran IF akibat ketaksempurnaan isolasi internal mixer.</li>
<li>Perbedaan spektral antara kebocoran LO dan produk konversi yang berada pada frekuensi selisih.</li>
<li>Pengaruh frekuensi potong dan terminasi IF terhadap pengukuran kebocoran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{IF}}=|f_{\mathrm{RF}}-f_{\mathrm{LO}}|$ adalah frekuensi IF yang diinginkan; $P_{\mathrm{IF,LO}}$ adalah daya komponen pada $f_{\mathrm{LO}}$ yang terukur di port IF. Isolasi $I_{\mathrm{LO-IF}}$ dinyatakan dalam dB. Sumber: Maas (1992), Bab 2 dan 7; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $I_{\mathrm{LO-IF}}=P_{\mathrm{LO}}\text{(dBm)}-P_{\mathrm{IF,LO}}\text{(dBm)}$. Atur port LO pada frekuensi dan daya operasi; terminasi port RF 50 Ω; ukur spektrum port IF pada $f_{\mathrm{LO}}$ dan pada $f_{\mathrm{IF}}$ secara terpisah. Jangan menyamakan daya pada kedua frekuensi: yang pertama adalah kebocoran, sedangkan yang kedua merupakan keluaran konversi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika LO diberi +5 dBm dan komponen pada $f_{\mathrm{LO}}$ di port IF terukur −40 dBm, isolasi LO–IF ialah 45 dB. Latihan: dengan $f_{\mathrm{LO}}=1{,}000$ MHz dan $f_{\mathrm{RF}}=1{,}010$ MHz, tentukan $f_{\mathrm{IF}}$ serta hitung isolasi bila kebocoran LO pada IF terukur −37 dBm untuk daya LO +8 dBm.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membatasi analisis pada kebocoran LO di keluaran IF mixer. Pemilihan filter IF secara rinci dan analisis demodulator dikecualikan; tidak ada pembahasan antena.</p>
<h4>Keterkaitan</h4>
<p>Pengukuran mengikuti konvensi 17A dan melengkapi pengujian LO–RF pada 17B; komponen pada $f_{\mathrm{LO}}$ yang terukur menjadi salah satu garis spektrum untuk evaluasi 17E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua sinyal pada port IF sebagai produk konversi yang diinginkan. Kesalahan lain ialah menempatkan resolusi penganalisis spektrum terlalu lebar sehingga kebocoran LO dan keluaran IF tidak dapat dibedakan.</p>
</details>

<details>
<summary><h3>D. Kebocoran RF ke Port IF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur isolasi RF–IF dan membedakan kebocoran pada frekuensi RF dari hasil konversi pada frekuensi IF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kopling langsung sinyal RF dari masukan ke keluaran IF.</li>
<li>Kontras antara kebocoran RF dan komponen selisih yang dihasilkan mixer.</li>
<li>Ketergantungan hasil ukur pada frekuensi, tingkat penggerak, dan terminasi port.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{RF}}$ adalah daya masukan RF dan $P_{\mathrm{IF,RF}}$ adalah daya komponen pada frekuensi RF yang bocor ke port IF. $I_{\mathrm{RF-IF}}$ menyatakan isolasi RF–IF dalam dB. Frekuensi RF, LO, dan IF masing-masing ditulis $f_{\mathrm{RF}}$, $f_{\mathrm{LO}}$, dan $f_{\mathrm{IF}}$ dalam Hz. Sumber: Maas (1992), Bab 2 dan 7; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $I_{\mathrm{RF-IF}}=P_{\mathrm{RF}}\text{(dBm)}-P_{\mathrm{IF,RF}}\text{(dBm)}$. Berikan sinyal uji RF pada daya yang ditetapkan, matikan atau tetapkan kondisi LO sesuai prosedur uji, dan terminasi port yang tidak diukur pada 50 Ω. Catat komponen port IF pada $f_{\mathrm{RF}}$ untuk isolasi dan pada $|f_{\mathrm{RF}}-f_{\mathrm{LO}}|$ untuk keluaran konversi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $P_{\mathrm{RF}}=-10$ dBm dan komponen bocor pada IF sebesar −52 dBm di $f_{\mathrm{RF}}$, isolasi RF–IF adalah 42 dB. Latihan: jika $f_{\mathrm{RF}}=900$ MHz, $f_{\mathrm{LO}}=890$ MHz, dan komponen keluaran pada 900 MHz terukur −46 dBm saat masukan −6 dBm, hitung isolasi dan tentukan frekuensi IF yang diinginkan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup kopling langsung RF–IF dan pembedaan frekuensi terhadap hasil konversi. Linearitas mixer dan rancangan filter IF hanya disentuh sejauh diperlukan untuk interpretasi pengukuran; sistem antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 17D memakai definisi daya bocor dari 17A dan melengkapi pasangan jalur LO–RF serta LO–IF pada 17B–17C. Nilai isolasinya membantu menentukan komponen nonkonversi yang perlu diperiksa pada analisis spurious 17E.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur keluaran pada frekuensi IF lalu menyebutnya kebocoran RF–IF, padahal komponen itu dapat merupakan hasil konversi yang diinginkan. Mengubah kondisi LO di antara pengukuran tanpa mencatatnya juga membuat hasil tidak dapat dibandingkan.</p>
</details>

<details>
<summary><h3>E. Analisis Produk Spurious dan Respons Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kandidat frekuensi spurious mixer dari kombinasi harmonik RF dan LO, lalu membandingkannya dengan pita IF yang diamati.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Produk pencampuran berorde $m,n$ pada frekuensi kombinasi harmonik.</li>
<li>Perbedaan produk yang diinginkan, respons citra, kebocoran antarp port, dan spurious.</li>
<li>Prosedur pencatatan kandidat spektral serta pengukuran tingkat relatifnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$m$ dan $n$ adalah bilangan bulat tak negatif yang menyatakan orde harmonik RF dan LO; $f_{m,n}=|m f_{\mathrm{RF}}\pm n f_{\mathrm{LO}}|$ adalah kandidat frekuensi produk. $P_{m,n}$ adalah daya produk terukur dalam dBm. Orde yang lebih tinggi lazimnya menjadi kandidat pemeriksaan, tetapi tingkat aktual bergantung pada topologi dan kondisi penggerak. Sumber: Maas (1992), Bab 7; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buat daftar frekuensi dengan $f_{m,n}=|m f_{\mathrm{RF}}\pm n f_{\mathrm{LO}}|$, lalu bandingkan tiap kandidat dengan frekuensi IF yang ditetapkan dan rentang pengamatan. Untuk konversi fundamental, kandidat utama ialah $|f_{\mathrm{RF}}-f_{\mathrm{LO}}|$. Ukur spektrum keluaran dengan terminasi 50 Ω, catat frekuensi dan daya setiap garis, kemudian nyatakan tingkat relatif terhadap keluaran yang diinginkan sebagai $\Delta P=P_{m,n}-P_{\mathrm{IF}}$ dalam dBc.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f_{\mathrm{RF}}=100$ MHz dan $f_{\mathrm{LO}}=90$ MHz, IF fundamental adalah 10 MHz. Kandidat orde dua $|2f_{\mathrm{RF}}-2f_{\mathrm{LO}}|$ berada pada 20 MHz; jika keluaran IF 10 MHz terukur −12 dBm dan produk 20 MHz −48 dBm, produk tersebut berada 36 dBc di bawah keluaran IF. Latihan: untuk RF 915 MHz dan LO 905 MHz, hitung IF fundamental serta kandidat $|2f_{\mathrm{RF}}-f_{\mathrm{LO}}|$; nyatakan orde harmoniknya.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada pencampuran frekuensi, kebocoran, dan identifikasi spurious di port mixer. Analisis kompresi menyeluruh, intermodulasi tingkat sistem, dan perancangan filter diperdalam pada bab terkait; antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan hasil isolasi 17A–17D dengan frekuensi keluaran konversi. Temuannya dapat digunakan untuk menetapkan komponen mana yang harus dipantau ketika mengevaluasi rantai LNA bermatching 50 Ω dan mixer.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kandidat matematis pasti muncul dengan tingkat yang sama, tanpa mengukur spektrumnya. Kesalahan lain ialah melaporkan dBc tanpa menyebut produk acuan atau mengabaikan kemungkinan kebocoran LO dan RF pada keluaran.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Mixer Penolak Citra: Arsitektur Hartley dan Weaver</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penolakan frekuensi citra melalui kombinasi jalur kuadratur pada mixer konversi frekuensi, sebagai kelanjutan dari karakterisasi mixer dan rantai penerima RF. Perancangan dibatasi pada antarmuka 50 ohm, dengan LNA berpenguatan 20–30 dB dan NF kurang dari 1 dB sebagai konteks rantai penerima; pembahasan tidak mencakup antena.</p>

<details>
<summary><h3>A. Frekuensi Citra dan Pengukuran Penolakan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi citra dan rasio penolakan citra untuk satu pilihan frekuensi lokal osilator dan frekuensi antara.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan frekuensi RF, LO, dan IF pada konversi frekuensi.</li>
<li>Frekuensi citra sebagai masukan alternatif yang menghasilkan IF sama.</li>
<li>Image-rejection ratio (IRR) sebagai ukuran penekanan citra relatif terhadap sinyal yang diinginkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{RF}}$ adalah frekuensi sinyal yang diinginkan, $f_{\mathrm{LO}}$ frekuensi osilator lokal, dan $f_{\mathrm{IF}}$ frekuensi antara, semuanya dalam hertz. Untuk injeksi LO tinggi, frekuensi citra adalah $f_{\mathrm{img}}=f_{\mathrm{LO}}+f_{\mathrm{IF}}$, sedangkan sinyal yang diinginkan berada pada $f_{\mathrm{LO}}-f_{\mathrm{IF}}$. IRR adalah perbandingan daya keluaran IF akibat sinyal yang diinginkan terhadap daya akibat sinyal citra, dinyatakan sebagai rasio atau desibel. Sumber: Razavi (2012), Bab 4 dan 6; Maas (1992), bab tentang mixer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk konversi rendah-LO, $f_{\mathrm{IF}}=\lvert f_{\mathrm{RF}}-f_{\mathrm{LO}}\rvert$. Dengan injeksi LO tinggi, hitung $f_{\mathrm{IF}}=f_{\mathrm{LO}}-f_{\mathrm{RF}}$, lalu tentukan citra dari $f_{\mathrm{img}}=f_{\mathrm{LO}}+f_{\mathrm{IF}}$. IRR dalam desibel dihitung sebagai $\mathrm{IRR}_{\mathrm{dB}}=10\log_{10}(P_{\mathrm{IF,des}}/P_{\mathrm{IF,img}})$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_{\mathrm{RF}}=900$ MHz dan $f_{\mathrm{LO}}=950$ MHz, maka $f_{\mathrm{IF}}=50$ MHz dan $f_{\mathrm{img}}=1000$ MHz. Jika daya IF citra 30 dB di bawah daya IF yang diinginkan, IRR adalah 30 dB. Latihan: untuk sinyal 1,8 GHz dan IF 100 MHz dengan injeksi LO tinggi, tentukan $f_{\mathrm{LO}}$ dan $f_{\mathrm{img}}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas frekuensi citra dan metrik penolakannya pada mixer; selektivitas resonator masukan, filter kanal, dan perancangan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan masalah yang diselesaikan oleh arsitektur Hartley pada Subbab 18B dan Weaver pada Subbab 18C; konsepnya menggunakan hubungan konversi frekuensi dari pembahasan mixer sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menempatkan citra pada sisi frekuensi yang sama dengan sinyal yang diinginkan. Kesalahan lain ialah melaporkan rasio daya dengan $20\log_{10}$, padahal besaran yang dibandingkan adalah daya.</p>
</details>

<details>
<summary><h3>B. Arsitektur Hartley dan Pembatalan Kuadratur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun persamaan keluaran Hartley dan menentukan kondisi fase yang membatalkan komponen citra.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua jalur pencampuran dengan hubungan fase kuadratur.</li>
<li>Jaringan pergeser fase pada jalur RF atau IF dan penggabungan keluaran.</li>
<li>Pengaruh ketakseimbangan amplitudo dan fase terhadap IRR.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$g$ adalah rasio amplitudo efektif antara dua jalur, sedangkan $\delta$ adalah galat fase relatif dari kondisi kuadratur ideal, dalam radian atau derajat. IRR mengacu pada daya komponen yang diinginkan dibagi daya komponen citra setelah penggabungan. Sumber: Razavi (2012), Bab 4 dan 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam model ideal, sinyal di dua jalur digabung dengan tanda yang dipilih agar komponen citra saling menghapus dan komponen yang diinginkan saling menambah. Dengan galat amplitudo dan fase, pendekatan rasio penolakan ialah $\mathrm{IRR}=(1+g^2+2g\cos\delta)/(1+g^2-2g\cos\delta)$. Tentukan terlebih dahulu jalur yang menerima pergeseran fase, verifikasi tanda penjumlahan dari fasor sinyal dan citra, lalu hitung IRR dari ketakseimbangan aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $g=1$ dan galat fase $\delta=5^\circ$, $\mathrm{IRR}=1/\tan^2(2{,}5^\circ)\approx 524$, atau sekitar 27,2 dB. Latihan: hitung IRR jika $g=0{,}95$ dan $\delta=3^\circ$, lalu identifikasi apakah galat amplitudo atau fase yang paling dominan terhadap residu citra.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah pembatalan citra menggunakan jalur kuadratur Hartley. Sintesis rangkaian pergeser fase pita lebar dan desain filter RF untuk menekan citra sebelum mixer berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Persamaan IRR memakai metrik pada Subbab 18A. Konsep ketakseimbangan jalur menjadi dasar untuk membandingkan implementasi frekuensi rendah pada arsitektur Weaver di Subbab 18C.</p>
<h4>Kesalahan umum</h4>
<p>Menukar tanda penjumlahan tanpa memeriksa fasor dapat membuat sinyal yang diinginkan, bukan citra, yang terhapus. Menganggap pembatalan ideal tetap berlaku saat amplitudo kedua jalur berbeda juga menghasilkan prediksi IRR yang terlalu tinggi.</p>
</details>

<details>
<summary><h3>C. Arsitektur Weaver dengan Konversi Bertingkat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan urutan konversi dan kombinasi kuadratur Weaver untuk memperoleh keluaran yang menekan citra tanpa memerlukan pergeser fase pita lebar pada frekuensi RF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konversi bertingkat dengan dua frekuensi osilator lokal.</li>
<li>Penggunaan jalur kuadratur pada tahap konversi dan penggabungan.</li>
<li>Pemilihan frekuensi tahap antara dan dampaknya pada realisasi jaringan kuadratur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{LO1}}$ dan $f_{\mathrm{LO2}}$ adalah frekuensi osilator lokal tahap pertama dan kedua; $f_{\mathrm{IF1}}$ dan $f_{\mathrm{IF2}}$ adalah frekuensi antara tiap tahap. Fase kuadratur berarti beda fase nominal $90^\circ$. Sumber: Razavi (2012), Bab 4 dan 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk injeksi tinggi tahap pertama, $f_{\mathrm{IF1}}=\lvert f_{\mathrm{RF}}-f_{\mathrm{LO1}}\rvert$. Tahap berikutnya menghasilkan $f_{\mathrm{IF2}}=\lvert f_{\mathrm{IF1}}-f_{\mathrm{LO2}}\rvert$. Susun keluaran cabang kuadratur dengan polaritas yang mempertahankan kontribusi sinyal yang diinginkan dan mengurangi kontribusi citra; kemudian periksa frekuensi kedua produk sebelum menentukan kebutuhan penyaringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan sinyal RF 900 MHz dikonversi dengan $f_{\mathrm{LO1}}=950$ MHz menjadi $f_{\mathrm{IF1}}=50$ MHz, lalu dengan $f_{\mathrm{LO2}}=45$ MHz menjadi $f_{\mathrm{IF2}}=5$ MHz. Latihan: dengan $f_{\mathrm{IF1}}=70$ MHz dan $f_{\mathrm{LO2}}=60$ MHz, hitung $f_{\mathrm{IF2}}$ dan jelaskan data fase yang perlu dikendalikan pada kedua tahap.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip konversi bertingkat Weaver serta penggabungan kuadratur. Implementasi rangkaian transistor tingkat skematik dan desain filter kanal tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Weaver menerapkan prinsip pembatalan citra yang diperkenalkan pada Subbab 18B dengan konversi tambahan. Subbab 18D membandingkan pilihan arsitektur dan konsekuensi implementasinya.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tanda selisih frekuensi pada salah satu tahap dapat menghasilkan frekuensi keluaran yang keliru. Menganggap dua tahap konversi otomatis menghilangkan seluruh citra tanpa memperhitungkan fase cabang juga tidak tepat.</p>
</details>

<details>
<summary><h3>D. Perbandingan Hartley dan Weaver dalam Rantai Penerima</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih arsitektur Hartley atau Weaver berdasarkan frekuensi operasi, jumlah tahap konversi, dan toleransi ketakseimbangan jalur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kebutuhan jaringan kuadratur dan sensitivitas terhadap galat fase serta amplitudo.</li>
<li>Perbedaan konversi langsung kuadratur dan konversi bertingkat.</li>
<li>Interaksi rugi konversi mixer dengan anggaran penguatan dan derau rantai penerima.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rugi konversi $L_{\mathrm{conv}}$ adalah selisih daya masukan RF dan daya keluaran IF, dinyatakan dalam dB untuk definisi rugi positif. NF adalah angka derau tahap atau rantai, dinyatakan dalam dB. Antarmuka sistem diasumsikan 50 ohm; LNA dalam konteks buku ini memiliki penguatan 20–30 dB dan NF kurang dari 1 dB. Sumber: Razavi (2012), Bab 4 dan 6; Lee (2004), Bab 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua tahap kaskade, gunakan bentuk faktor derau Friis $F_{\mathrm{tot}}=F_1+(F_2-1)/G_1$, dengan $F$ sebagai faktor derau linear dan $G_1$ sebagai penguatan daya linear. Ubah besaran dB memakai $F=10^{\mathrm{NF}/10}$ dan $G=10^{G_{\mathrm{dB}}/10}$. Evaluasi kontribusi mixer setelah LNA, lalu bandingkan kebutuhan fase, jumlah konversi, dan penolakan citra kedua arsitektur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk LNA dengan penguatan 22 dB dan NF 0,75 dB, diikuti mixer dengan NF 12 dB, $G_1\approx158{,}5$, $F_1\approx1{,}189$, dan $F_2\approx15{,}85$. Maka $F_{\mathrm{tot}}\approx1{,}282$, setara NF sekitar 1,08 dB. Latihan: ulangi perhitungan dengan penguatan LNA 20 dB dan jelaskan perubahan kontribusi mixer terhadap NF total.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dibatasi pada arsitektur mixer, derau kaskade, penguatan, dan impedansi nominal 50 ohm. Anggaran kanal lengkap, penguat daya, serta jaringan antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan prinsip Hartley dan Weaver dari Subbab 18B–18C dengan spesifikasi LNA dan mixer yang menjadi batas rancangan buku. Parameter pembanding diterapkan dalam prosedur verifikasi Subbab 18E.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai NF dalam dB langsung ke persamaan Friis menyebabkan hasil salah; semua faktor harus dikonversi ke bentuk linear. Mengabaikan rugi konversi atau rugi jaringan antar tahap juga dapat meremehkan NF total.</p>
</details>

<details>
<summary><h3>E. Kalibrasi Ketakseimbangan dan Verifikasi Penolakan Citra</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun prosedur pengukuran IRR yang memisahkan residu citra dari ketakseimbangan amplitudo dan fase jalur kuadratur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran respons keluaran terhadap nada uji pada frekuensi sinyal dan citra.</li>
<li>Estimasi ketakseimbangan gain serta fase dari rasio keluaran cabang.</li>
<li>Verifikasi pengaruh kalibrasi pada IRR dan stabilitas hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{des}}$ dan $P_{\mathrm{img}}$ adalah daya keluaran IF saat nada uji diberikan pada frekuensi yang diinginkan dan frekuensi citra. $\epsilon$ menyatakan galat amplitudo relatif, dan $\delta$ galat fase terhadap kuadratur ideal. Sumber: Razavi (2012), Bab 4 dan 6; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements, AN 57-1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur nada uji pada level yang tidak memampatkan LNA atau mixer, ukur keluaran pada kondisi sinyal dan citra dengan pengaturan rantai yang sama, lalu hitung $\mathrm{IRR}_{\mathrm{dB}}=10\log_{10}(P_{\mathrm{des}}/P_{\mathrm{img}})$. Untuk ketakseimbangan kecil, pendekatan residu citra adalah $\mathrm{IRR}\approx4/(\epsilon^2+\delta^2)$, dengan $\delta$ dalam radian. Terapkan koreksi gain dan fase, kemudian ukur ulang pada kondisi frekuensi yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan galat amplitudo $\epsilon=0{,}02$ dan galat fase $\delta=2^\circ\approx0{,}0349$ rad, pendekatan memberi $\mathrm{IRR}\approx4/(0{,}0004+0{,}00122)\approx2470$, atau 33,9 dB. Latihan: ukur daya sinyal 2,0 mW dan daya citra 2,0 µW; hitung IRR dalam dB dan tentukan apakah target 30 dB tercapai.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur mencakup pengujian mixer dan jalur kuadratur pada tingkat rangkaian. Ketidakpastian alat ukur derau rinci, uji emisi sistem, dan karakterisasi antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Verifikasi ini menguji persamaan penolakan pada Subbab 18A–18B dan ketakseimbangan jalur Weaver pada Subbab 18C. Hasilnya menjadi masukan pemilihan arsitektur yang dibahas pada Subbab 18D.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan pengukuran pada level masukan atau pengaturan gain yang berbeda dapat membuat IRR tampak lebih baik atau lebih buruk dari nilai sebenarnya. Lantai derau instrumen yang terlalu tinggi juga dapat menyebabkan daya citra terukur tidak mewakili residu mixer.</p>
</details>

</details>

<details>
<summary><h2>Bab 19: Mixer Upconversion dan Persyaratan Driver Local Oscillator (LO)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan proses mixer menggeser sinyal ke frekuensi yang lebih tinggi dan kebutuhan sinyal Local Oscillator (LO) untuk mengendalikan proses tersebut. Rangkaian dibahas dalam konteks antarmuka 50 ohm, dengan LNA berpenguatan 20–30 dB dan noise figure kurang dari 1 dB sebagai tingkat sebelumnya dalam rantai penerima; pembahasan dibatasi pada frequency conversion dan tidak mencakup antena.</p>

<details>
<summary><h3>A. Prinsip dan Spektrum Upconversion</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi hasil upconversion dari frekuensi sinyal masukan dan LO, serta mengidentifikasi komponen spektrum utama pada keluaran mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perkalian sinyal masukan dengan sinyal LO menghasilkan komponen jumlah dan selisih frekuensi.</li>
<li>Upconversion memilih komponen jumlah sebagai frekuensi keluaran yang lebih tinggi.</li>
<li>Komponen RF masukan, LO, produk konversi, dan harmonik dapat muncul bersama pada spektrum nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{\mathrm{in}}$ adalah frekuensi sinyal masukan dalam hertz, $f_{\mathrm{LO}}$ adalah frekuensi LO dalam hertz, dan $f_{\mathrm{out}}$ adalah frekuensi produk konversi yang dipilih dalam hertz. Untuk upconversion produk jumlah, $f_{\mathrm{out}}=f_{\mathrm{in}}+f_{\mathrm{LO}}$. Sumber: Maas (1992), Bab 8; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk masukan sinusoidal, $v_{\mathrm{in}}(t)=A_{\mathrm{in}}\cos(2\pi f_{\mathrm{in}}t)$ dan LO $v_{\mathrm{LO}}(t)=A_{\mathrm{LO}}\cos(2\pi f_{\mathrm{LO}}t)$, model perkalian ideal memberi $v_{\mathrm{out}}(t)=k v_{\mathrm{in}}(t)v_{\mathrm{LO}}(t)=\frac{kA_{\mathrm{in}}A_{\mathrm{LO}}}{2}[\cos(2\pi(f_{\mathrm{in}}+f_{\mathrm{LO}})t)+\cos(2\pi(f_{\mathrm{in}}-f_{\mathrm{LO}})t)]$. Tentukan kedua frekuensi hasil, lalu pilih produk jumlah sebagai keluaran upconversion; komponen yang tidak dipilih memerlukan penekanan oleh jaringan seleksi frekuensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $f_{\mathrm{in}}=100\,\mathrm{MHz}$ dan $f_{\mathrm{LO}}=900\,\mathrm{MHz}$, produk jumlah berada pada $1000\,\mathrm{MHz}$ dan produk selisih pada $800\,\mathrm{MHz}$. Latihan: hitung kedua produk untuk masukan 70 MHz dan LO 930 MHz, lalu tentukan produk yang dipakai untuk keluaran 1 GHz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas hubungan frekuensi dan spektrum dasar mixer; rancangan filter keluaran terperinci dan pembangkitan sinyal sumber tidak dibahas. Tidak ada pembahasan antena.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai sinyal yang telah diperkuat oleh LNA pada bab sebelumnya dan menjadi landasan untuk membandingkan arsitektur mixer pada Subbab 19B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap mixer hanya menghasilkan frekuensi jumlah; produk selisih dan komponen kebocoran juga dapat muncul. Kesalahan lain ialah menyebut frekuensi keluaran tanpa menyatakan produk konversi yang dipilih.</p>
</details>

<details>
<summary><h3>B. Arsitektur Mixer dan Gain Konversi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mixer pasif dan aktif serta menghitung gain konversi daya dari tingkat masukan dan keluaran terukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mixer pasif, termasuk mixer dioda, umumnya memerlukan LO yang memadai dan dapat memiliki conversion loss.</li>
<li>Mixer aktif dapat memberikan conversion gain, tetapi memerlukan bias dan memiliki batas linearitas.</li>
<li>Conversion gain atau loss dinilai pada frekuensi masukan dan produk keluaran yang ditentukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{in}}$ adalah daya sinyal pada port masukan mixer dalam dBm, $P_{\mathrm{out}}$ adalah daya produk konversi pada port keluaran dalam dBm, dan $G_{\mathrm{conv}}$ adalah gain konversi dalam dB. Sumber: Maas (1992), Bab 8; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $G_{\mathrm{conv}}=P_{\mathrm{out}}-P_{\mathrm{in}}$ dengan kedua daya dinyatakan dalam dBm dan pengukuran mengacu pada impedansi serta frekuensi yang sama-sama ditentukan. Nilai positif menunjukkan conversion gain; nilai negatif menunjukkan conversion loss. Catat tingkat LO, frekuensi produk yang diukur, dan kondisi beban agar hasil dapat dibandingkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $P_{\mathrm{in}}=-10\,\mathrm{dBm}$ dan daya produk keluaran $P_{\mathrm{out}}=-7\,\mathrm{dBm}$, diperoleh $G_{\mathrm{conv}}=3\,\mathrm{dB}$. Latihan: jika masukan $-12\,\mathrm{dBm}$ dan keluaran produk terpilih $-15\,\mathrm{dBm}$, hitung conversion gain dan nyatakan apakah mixer mengalami gain atau loss.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dibatasi pada karakteristik konversi pasif dan aktif. Analisis transistor rinci dan rancangan bias tingkat perangkat tidak diuraikan; noise figure LNA tetap menjadi spesifikasi tahap sebelumnya, bukan spesifikasi yang otomatis dipenuhi oleh mixer.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan spektrum produk pada Subbab 19A dan menyiapkan pembahasan tentang tingkat LO yang diperlukan untuk mengoperasikan mixer pada Subbab 19C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan conversion gain dengan gain tegangan tanpa memperhitungkan impedansi port. Kesalahan lain ialah membandingkan daya masukan dan keluaran pada frekuensi atau kondisi beban yang berbeda.</p>
</details>

<details>
<summary><h3>C. Tingkat dan Bentuk Gelombang Penggerak LO</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah spesifikasi daya LO menjadi tegangan efektif pada beban 50 ohm dan menjelaskan kaitannya dengan pengoperasian mixer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Level LO yang diperlukan bergantung pada topologi mixer dan spesifikasi komponennya.</li>
<li>Pada mixer switching, amplitudo LO harus cukup untuk mengendalikan elemen switching sesuai rancangan.</li>
<li>Nilai daya, tegangan efektif, dan amplitudo puncak harus dinyatakan dengan impedansi acuan yang jelas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{LO}}$ adalah daya LO dalam watt atau dBm, $R_0$ adalah impedansi acuan 50 ohm, $V_{\mathrm{rms}}$ adalah tegangan efektif sinusoidal dalam volt, dan $V_{\mathrm{pk}}$ adalah tegangan puncak dalam volt. Sumber: Maas (1992), Bab 8; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk daya yang tersedia pada beban resistif 50 ohm, gunakan $V_{\mathrm{rms}}=\sqrt{P_{\mathrm{LO}}R_0}$ dan $V_{\mathrm{pk}}=\sqrt{2}V_{\mathrm{rms}}$. Konversi dBm ke watt dengan $P_{\mathrm{LO}}=10^{(P_{\mathrm{dBm}}-30)/10}\,\mathrm{W}$. Verifikasi bahwa spesifikasi level LO mixer merujuk pada daya yang benar-benar sampai di port mixer, bukan hanya keluaran nominal sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $P_{\mathrm{LO}}=+7\,\mathrm{dBm}$, daya setara dengan sekitar $5{,}01\,\mathrm{mW}$. Pada 50 ohm, $V_{\mathrm{rms}}\approx0{,}501\,\mathrm{V}$, $V_{\mathrm{pk}}\approx0{,}708\,\mathrm{V}$, dan tegangan puncak-ke-puncak sinusoidal sekitar $1{,}416\,\mathrm{V}$. Latihan: hitung $V_{\mathrm{rms}}$ pada 50 ohm untuk level LO $+10\,\mathrm{dBm}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas level listrik LO di port mixer dan konversi daya-tegangan. Detail rangkaian osilator dan sintesis frekuensi berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Nilai level LO yang dibutuhkan bergantung pada arsitektur yang dibahas di Subbab 19B; spesifikasi tersebut menjadi sasaran perancangan rantai driver pada Subbab 19E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus tegangan tanpa menyatakan beban 50 ohm. Kesalahan lain ialah mencampur tegangan puncak dan tegangan efektif saat menafsirkan spesifikasi LO.</p>
</details>

<details>
<summary><h3>D. Isolasi LO, Kebocoran, dan Produk Spuria</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan tingkat kebocoran LO pada port yang tidak diinginkan dari level LO dan nilai isolasi yang dinyatakan dalam dB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isolasi antarput berbeda menurut topologi mixer dan implementasi rangkaian.</li>
<li>Kebocoran LO dapat terukur pada port masukan maupun keluaran.</li>
<li>Harmonik LO dan produk intermodulasi perlu dibedakan dari produk konversi yang dikehendaki.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{LO,port}}$ adalah daya LO pada port penggerak dalam dBm, $I_{\mathrm{LO}}$ adalah isolasi LO-ke-port terkait dalam dB, dan $P_{\mathrm{leak}}$ adalah daya kebocoran pada port tersebut dalam dBm. Sumber: Maas (1992), Bab 8; Razavi (2012), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan definisi isolasi sebagai selisih daya, estimasi kebocoran adalah $P_{\mathrm{leak}}=P_{\mathrm{LO,port}}-I_{\mathrm{LO}}$. Ukur atau hitung tiap jalur kebocoran secara terpisah, nyatakan port dan frekuensi pengukuran, lalu bandingkan dengan batas sistem. Untuk spuria, identifikasi kombinasi harmonik LO dan sinyal masukan yang jatuh pada rentang frekuensi terukur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika level LO pada port penggerak adalah $+5\,\mathrm{dBm}$ dan isolasi menuju port keluaran 30 dB, estimasi kebocoran LO pada keluaran adalah $-25\,\mathrm{dBm}$. Latihan: untuk level LO $+7\,\mathrm{dBm}$ dan isolasi 38 dB, hitung daya kebocoran pada port yang diuji.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup estimasi isolasi dan identifikasi spuria mixer, bukan perancangan sistem elektromagnetik atau emisi produk secara keseluruhan. Antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi spesifikasi level LO pada Subbab 19C dengan batas kebocoran; hasilnya menjadi kriteria pemeriksaan driver dan tata letak pada Subbab 19E.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan nilai isolasi dari level LO tanpa memastikan keduanya memakai satuan dBm dan dB yang sesuai. Kesalahan lain ialah menyebut semua sinyal tak diinginkan sebagai harmonik, padahal sebagian merupakan produk pencampuran.</p>
</details>

<details>
<summary><h3>E. Anggaran dan Verifikasi Driver LO 50 Ohm</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung gain minimum driver LO dari level sumber, rugi jalur, dan target daya di port mixer, lalu menetapkan pemeriksaan dasar antarmuka 50 ohm.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anggaran daya memasukkan rugi kabel, konektor, dan jaringan pasif di antara driver dan mixer.</li>
<li>Gain driver harus memenuhi level LO target tanpa melampaui batas masukan mixer atau kompresi rangkaian.</li>
<li>Terminasi dan pencocokan 50 ohm mengurangi ketidakpastian level akibat pantulan pada jalur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{\mathrm{src}}$ adalah daya sumber LO dalam dBm, $L_{\mathrm{path}}$ adalah rugi jalur dalam dB, $P_{\mathrm{target}}$ adalah daya yang disyaratkan pada port mixer dalam dBm, dan $G_{\mathrm{drv}}$ adalah gain daya driver dalam dB. Sumber: Razavi (2012), Bab 6; Pozar (2011), pembahasan saluran transmisi dan pencocokan impedansi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan anggaran $P_{\mathrm{target}}=P_{\mathrm{src}}+G_{\mathrm{drv}}-L_{\mathrm{path}}$, sehingga $G_{\mathrm{drv}}=P_{\mathrm{target}}-P_{\mathrm{src}}+L_{\mathrm{path}}$. Setelah menghitung gain, periksa batas daya keluaran driver, rugi aktual jalur, serta terminasi 50 ohm pada port terkait. Verifikasi level dengan pengukuran pada bidang referensi port mixer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sumber menghasilkan $-10\,\mathrm{dBm}$, rugi jalur 2 dB, dan mixer memerlukan $+7\,\mathrm{dBm}$, driver harus menyediakan gain minimal $19\,\mathrm{dB}$: $7-(-10)+2=19\,\mathrm{dB}$. Latihan: hitung gain minimum untuk sumber $-4\,\mathrm{dBm}$, rugi jalur 3 dB, dan target mixer $+10\,\mathrm{dBm}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup anggaran daya dan verifikasi tingkat driver LO pada sistem 50 ohm. Rancangan osilator, jaringan antena, serta analisis tata letak elektromagnetik menyeluruh dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan memakai target penggerak dari Subbab 19C dan batas kebocoran dari Subbab 19D, lalu menghubungkan tahap konversi dengan spesifikasi port yang dapat diuji.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan rugi jalur sehingga daya di port mixer lebih rendah daripada target. Kesalahan lain ialah menghitung gain nominal tanpa memeriksa batas keluaran driver dan daya maksimum masukan mixer.</p>
</details>

</details>

<details>
<summary><h2>Bab 20: Integrasi Kaskade LNA–Mixer, Tata Letak PCB RF, dan Proteksi ESD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan kinerja LNA dan mixer dalam satu rantai penerima, lalu menerapkan prinsip kompatibilitas elektromagnetik dan perancangan saluran RF pada tata letak PCB. Sasaran desainnya adalah antarmuka 50 Ω, gain LNA 20–30 dB, noise figure LNA kurang dari 1 dB, serta konversi frekuensi oleh mixer; pembahasan tidak mencakup antena.</p>

<details>
<summary><h3>A. Perencanaan Anggaran Gain dan Noise Kaskade</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung gain total dan noise figure kaskade LNA–mixer dari parameter tiap tahap dalam satuan linear dan desibel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan gain daya dan noise figure dalam kaskade berdasarkan rumus Friis.</li>
<li>Pengaruh gain LNA 20–30 dB terhadap kontribusi noise mixer dan tahap berikutnya.</li>
<li>Konversi parameter desibel ke rasio linear sebelum perhitungan kaskade.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_i$ adalah gain daya tahap ke-$i$ sebagai rasio linear, $F_i$ adalah faktor noise linear, dan $NF_i=10\log_{10}(F_i)$ dinyatakan dalam dB. Untuk kaskade dua tahap, faktor noise total adalah $F_{\mathrm{tot}}=F_1+(F_2-1)/G_1$. Sumber: Pozar (2011), Bab 3; Keysight Technologies, Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah setiap gain dan NF dari dB menjadi linear dengan $G=10^{G_{\mathrm{dB}}/10}$ dan $F=10^{NF_{\mathrm{dB}}/10}$. Hitung $F_{\mathrm{tot}}$ memakai rumus Friis, lalu ubah kembali dengan $NF_{\mathrm{tot}}=10\log_{10}(F_{\mathrm{tot}})$. Gain total dalam desibel adalah jumlah gain tahap dikurangi rugi penyisipan antartahap dalam dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan LNA memiliki gain 25 dB dan NF 0,8 dB, sedangkan mixer memiliki gain konversi −7 dB dan NF 8 dB. Nilai linearnya adalah $G_1=316{,}2$, $F_1=1{,}202$, dan $F_2=6{,}310$. Maka $F_{\mathrm{tot}}=1{,}202+(6{,}310-1)/316{,}2=1{,}219$, sehingga $NF_{\mathrm{tot}}\approx0{,}86$ dB. Gain gabungan LNA–mixer adalah 18 dB. Latihan: hitung NF total jika gain LNA diturunkan menjadi 20 dB dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas perhitungan noise dan gain kaskade dari LNA hingga mixer. Model internal transistor, rancangan antena, dan analisis noise pada tahap sesudah mixer tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan parameter LNA dan mixer dari bab-bab sebelumnya. Hasil anggaran menjadi acuan penentuan antarmuka dan isolasi yang dibahas pada Subbab 20B.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menjumlahkan NF tahap secara langsung dalam dB dan memasukkan gain dalam dB ke rumus Friis yang mensyaratkan rasio linear.</p>
</details>

<details>
<summary><h3>B. Antarmuka 50 Ω dan Isolasi LNA–Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan kriteria antarmuka 50 Ω antara keluaran LNA dan masukan RF mixer berdasarkan impedansi, rugi, dan kopling yang terukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Impedansi karakteristik dan koefisien refleksi pada transisi antartahap.</li>
<li>Jaringan pencocok serta pengaruh rugi penyisipan terhadap gain kaskade dan NF.</li>
<li>Pemisahan jalur RF, LO, dan IF untuk mengurangi kebocoran antarpelabuhan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0$ adalah impedansi karakteristik saluran dalam ohm; nilai nominal sistem pada bab ini ialah 50 Ω. Koefisien refleksi masukan adalah $\Gamma=(Z_{\mathrm{in}}-Z_0)/(Z_{\mathrm{in}}+Z_0)$, dan return loss adalah $RL=-20\log_{10}|\Gamma|$ dB. Sumber: Pozar (2011), Bab 3; Razavi (2012), RF Microelectronics.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan impedansi sumber dan beban pada frekuensi kerja, lalu hitung $\Gamma$ terhadap $Z_0=50\ \Omega$. Untuk target return loss $RL_{\min}$, pastikan $|\Gamma|\leq10^{-RL_{\min}/20}$. Evaluasi jaringan pencocok pada rentang frekuensi yang diperlukan dan masukkan rugi penyisipannya sebagai rugi daya, bukan sebagai gain aktif. Verifikasi isolasi antara port RF, LO, dan IF dengan parameter transmisi atau pengukuran yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika impedansi keluaran LNA adalah $45+j5\ \Omega$ pada acuan $50\ \Omega$, maka $\Gamma=(-5+j5)/(95+j5)$ dan $|\Gamma|\approx0{,}074$. Return loss-nya sekitar 22,6 dB. Latihan: tentukan batas maksimum $|\Gamma|$ untuk target return loss 15 dB dan bandingkan dengan nilai contoh.</p>
<h4>Batas Cakupan</h4>
<p>Fokus bagian ini adalah sambungan elektrik antara LNA, mixer, dan saluran PCB 50 Ω. Pencocokan impedansi ke antena dan pembahasan sistem antena dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Nilai rugi dan mismatch yang diperoleh memperbarui anggaran pada Subbab 20A. Kriteria antarmuka ini menjadi dasar penempatan komponen dan perutean pada Subbab 20C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap port bertanda 50 Ω selalu cocok pada seluruh frekuensi kerja, atau mengabaikan rugi jaringan pencocok ketika menghitung NF total.</p>
</details>

<details>
<summary><h3>C. Tata Letak PCB untuk Jalur RF dan Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tata letak PCB yang mempertahankan jalur 50 Ω dan membatasi kopling parasit antara keluaran LNA, port RF mixer, serta jalur LO dan IF.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jalur mikrostrip atau stripline dengan bidang referensi kontinu dan lebar hasil kalkulasi stack-up.</li>
<li>Penempatan berdekatan LNA dan mixer untuk mengendalikan panjang interkoneksi, tanpa mengorbankan pemisahan port.</li>
<li>Via ground, celah, bidang balik arus, dan penghindaran stub yang tidak diperlukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Z_0$ menyatakan impedansi saluran, $\epsilon_r$ adalah permitivitas relatif substrat, $h$ adalah jarak antara jalur dan bidang referensi, dan $w$ adalah lebar jalur; $h$ dan $w$ dinyatakan dalam meter atau milimeter. Sumber: Ott (2009), Bab 11–13; Pozar (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih stack-up dan bahan PCB terlebih dahulu, kemudian hitung lebar jalur untuk memperoleh $Z_0=50\ \Omega$ dengan model saluran yang sesuai geometri. Tetapkan bidang ground kontinu di bawah jalur RF dan pastikan jalur balik tidak terpotong oleh celah atau perubahan bidang. Tempatkan komponen decoupling dekat pin catu, gunakan via ground dengan induktansi rendah, lalu verifikasi impedansi dan respons rangkaian melalui simulasi elektromagnetik atau pengukuran VNA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada substrat dengan $\epsilon_r=4{,}2$ dan ketebalan dielektrik $h=0{,}80$ mm, perhitungan awal perangkat lunak saluran dapat menghasilkan lebar mikrostrip sekitar 1,5 mm untuk mendekati 50 Ω; nilai akhir wajib dikoreksi menurut ketebalan tembaga, solder mask, dan stack-up aktual. Latihan: gunakan stack-up PCB yang ditentukan untuk menghitung ulang lebar jalur 50 Ω, lalu catat perubahan akibat solder mask.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas tata letak rangkaian LNA–mixer dan jaringan pendukung pada PCB. Perutean menuju antena, desain antena, serta pemrosesan sinyal setelah konversi frekuensi tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab 20B menetapkan sasaran impedansi dan isolasi; Subbab 20C menerjemahkannya menjadi geometri PCB. Praktik tata letak ini juga mendukung pengendalian gangguan yang dibahas pada Subbab 20D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengubah lebar jalur tanpa menghitung ulang impedansi setelah perubahan stack-up, serta memutus bidang ground tepat di bawah jalur RF.</p>
</details>

<details>
<summary><h3>D. Kopling Tak Diinginkan dan Pengendalian EMC pada Kaskade</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi jalur kopling yang dapat mengganggu operasi LNA–mixer dan menetapkan tindakan tata letak untuk menekan kopling konduktif, kapasitif, dan induktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kopling antara keluaran LNA berdaya relatif tinggi dan masukan RF mixer yang sensitif.</li>
<li>Kebocoran LO ke jalur RF atau IF serta dampaknya terhadap spektrum dan hasil konversi.</li>
<li>Pengaruh impedansi ground, arus balik, decoupling catu, dan pelindung lokal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{ind}}$ adalah tegangan terinduksi, $M$ adalah induktansi mutual dalam henry, dan $dI/dt$ adalah laju perubahan arus. Hubungan kopling induktif pendekatan adalah $V_{\mathrm{ind}}=M(dI/dt)$. Sumber: Ott (2009), Bab 11–13; Razavi (2012), RF Microelectronics.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Petakan sumber gangguan, jalur kopling, dan simpul penerima pada skematik serta tata letak. Untuk kopling induktif, estimasikan tegangan terinduksi memakai $V_{\mathrm{ind}}=M(dI/dt)$; untuk kopling kapasitif, gunakan $I_{\mathrm{ind}}=C_m(dV/dt)$, dengan $C_m$ dalam farad. Kurangi luas loop arus, pisahkan jalur LO dari simpul RF berimpedansi tinggi, sediakan jalur balik ground yang pendek, dan ukur kebocoran antarpelabuhan dalam kondisi operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kopling mutual adalah 1 nH dan arus LO berubah sebesar 10 mA dalam 1 ns, maka $dI/dt=10^7$ A/s dan tegangan terinduksi sekitar 10 mV. Latihan: hitung tegangan terinduksi jika perubahan arus yang sama terjadi dalam 0,5 ns dan jelaskan tindakan tata letak yang dapat menurunkan $M$.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini terbatas pada kopling elektromagnetik internal papan rangkaian LNA–mixer dan tindakan mitigasinya. Regulasi emisi perangkat, desain antena, dan analisis kanal komunikasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab 20C membahas geometri yang membentuk jalur kopling. Pengendalian EMC juga menjadi dasar proteksi masukan dan tata letak komponen pelindung pada Subbab 20E.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan bidang ground saja tanpa memeriksa jalur arus balik, atau menempatkan jalur LO sejajar panjang dengan jalur RF tanpa evaluasi kopling.</p>
</details>

<details>
<summary><h3>E. Proteksi ESD dan Verifikasi Kinerja Setelah Integrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih pendekatan proteksi ESD yang membatasi tegangan transien pada port rangkaian tanpa merusak pencocokan 50 Ω dan kinerja noise LNA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan komponen proteksi pada jalur masuk dan jalur yang dapat terpapar pelepasan muatan.</li>
<li>Kompromi antara kapasitansi parasit pelindung, rugi penyisipan, dan lebar pita RF.</li>
<li>Urutan verifikasi ESD, return loss, gain, NF, serta konversi mixer setelah pemasangan pelindung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_p$ adalah kapasitansi parasit pelindung dalam farad, $Z_0$ adalah impedansi sistem 50 Ω, dan $f$ adalah frekuensi dalam hertz. Reaktansi kapasitif ideal dinyatakan sebagai $|X_C|=1/(2\pi fC_p)$. Sumber: Ott (2009), Bab 11–13; Keysight Technologies, Minimize Noise Figure Uncertainties (AN 5989-8056).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa spesifikasi komponen pelindung, termasuk kapasitansi, tegangan kerja, dan kapasitas arus transien; pilih komponen sesuai batas listrik perangkat yang dilindungi. Hitung perkiraan $|X_C|$ pada frekuensi kerja untuk menilai beban shunt awal, kemudian evaluasi model parasit lengkap pada simulasi. Tempatkan jalur pembuangan ESD sedekat mungkin dengan titik masuk dan sediakan sambungan ground berinduktansi rendah. Setelah perakitan, ukur return loss, gain LNA, NF, dan gain konversi mixer sebelum serta sesudah proteksi dipasang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pelindung dengan kapasitansi 0,20 pF pada 2,4 GHz memiliki $|X_C|\approx332\ \Omega$. Nilai ini bukan impedansi port, tetapi menunjukkan bahwa kapasitansi shunt dapat memengaruhi respons RF dan perlu diverifikasi pada rangkaian nyata. Latihan: hitung $|X_C|$ untuk kapasitansi 0,35 pF pada frekuensi yang sama, lalu tentukan pengukuran yang diperlukan untuk memastikan NF LNA tetap kurang dari 1 dB.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas pemilihan dan tata letak proteksi ESD pada rangkaian RF serta pemeriksaan kinerja setelah integrasi. Prosedur uji kepatuhan produk lengkap, perlindungan sistem antena, dan desain proteksi pada tingkat sistem di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memanfaatkan anggaran kinerja pada Subbab 20A, pencocokan pada Subbab 20B, serta praktik tata letak dan EMC pada Subbab 20C–20D. Hasil verifikasi menjadi dasar penerimaan rancangan kaskade LNA–mixer.</p>
<h4>Kesalahan umum</h4>
<p>Memilih pelindung hanya berdasarkan rating ESD tanpa memeriksa kapasitansi parasit, atau menempatkannya jauh dari titik masuk sehingga jalur transien tetap panjang.</p>
</details>

</details>

<details>
<summary><h2>Bab 21: Verifikasi Laboratorium: VNA, Pengukuran NF Y-Factor, dan Uji Two-Tone</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan analisis LNA dan mixer dengan verifikasi kinerja melalui pengukuran laboratorium pada sistem berimpedansi 50 ohm. Prosedur yang dibahas menguji gain LNA 20–30 dB, noise figure kurang dari 1 dB, serta respons konversi dan linearitas mixer tanpa membahas antena.</p>

<details>
<summary><h3>A. Persiapan Alat Ukur dan Kalibrasi VNA</h3></summary>
<p><strong>Brief:</strong></p>
<p>Tetapkan bidang referensi pengukuran dan kondisi instrumen sebelum mengukur karakteristik rangkaian RF.</p>
<h4>Tujuan</h4>
<p>Menyiapkan VNA dua-port terkalibrasi pada rentang frekuensi kerja dengan bidang kalibrasi yang berimpit dengan konektor masukan dan keluaran DUT.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Impedansi acuan 50 ohm, rentang frekuensi, daya sumber, dan jumlah titik sapuan.</li>
<li>Kalibrasi SOLT atau metode lain yang sesuai dengan jenis konektor dan perlengkapan uji.</li>
<li>Pemeriksaan konektor, kabel, adaptor, kestabilan termal, serta status kalibrasi setelah pemasangan DUT.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DUT adalah perangkat yang diuji; bidang referensi adalah lokasi tempat parameter-S diukur setelah pengaruh kabel dan perlengkapan yang tercakup dalam kalibrasi dikoreksi. $Z_0$ menyatakan impedansi acuan, dalam ohm, dan pada pengukuran ini bernilai 50 ohm. Sumber: Keysight Technologies, AN 57-1 (5952-8255E); Pozar (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur rentang frekuensi, daya sumber, dan titik sapuan sesuai spesifikasi DUT; hubungkan standar kalibrasi pada bidang referensi, lalu jalankan urutan kalibrasi yang ditetapkan VNA. Setelah kalibrasi, verifikasi respons menggunakan beban atau standar pemeriksaan yang diketahui. Untuk daya gelombang kecil, koefisien refleksi terkait impedansi oleh $ \Gamma=(Z-Z_0)/(Z+Z_0) $; ketidakcocokan pada bidang referensi dapat memengaruhi hasil parameter-S.</p>
<h4>Contoh &amp; latihan</h4>
<p>VNA disetel pada 2,40–2,50 GHz dengan $Z_0=50$ ohm dan dikalibrasi di ujung kabel uji. Sebuah beban 50 ohm ideal menghasilkan $\Gamma=0$ pada bidang tersebut. Latihan: tentukan bagaimana bidang referensi berubah jika adaptor ditambahkan setelah kalibrasi, dan sebutkan satu langkah untuk memasukkan pengaruh adaptor ke pengukuran.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup persiapan VNA dan kalibrasi dasar untuk rangkaian 50 ohm; desain konektor, perancangan jig khusus, dan pengukuran antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyiapkan pengukuran gain dan pencocokan pada Subbab 21B; hasil kalibrasi juga menjadi prasyarat pengukuran NF pada Subbab 21C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengkalibrasi pada bidang yang berbeda dari bidang koneksi DUT atau mengubah kabel setelah kalibrasi tanpa memeriksa ulang responsnya.</p>
</details>

<details>
<summary><h3>B. Pengukuran Gain dan Pencocokan dengan VNA</h3></summary>
<p><strong>Brief:</strong></p>
<p>Gunakan parameter-S terkalibrasi untuk menilai penguatan maju dan kecocokan port LNA pada rentang operasi.</p>
<h4>Tujuan</h4>
<p>Mengukur $S_{21}$, $S_{11}$, dan $S_{22}$ LNA serta memastikan gain maju berada pada rentang rancangan 20–30 dB di frekuensi yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna penguatan transmisi $S_{21}$ dan koefisien refleksi masukan serta keluaran.</li>
<li>Pengaruh daya sumber, bias, kestabilan, dan kompresi terhadap hasil pengukuran gain.</li>
<li>Pembacaan kurva terhadap frekuensi dan pencatatan keadaan operasi DUT.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$S_{21}$ adalah parameter transmisi maju, sedangkan $S_{11}$ dan $S_{22}$ masing-masing menyatakan refleksi pada port masukan dan keluaran; parameter-S tak berdimensi dan biasanya ditampilkan dalam dB. Gain transduser dapat berbeda dari $|S_{21}|^2$ jika sumber atau beban tidak cocok dengan $Z_0$. Sumber: Pozar (2011), Bab 4; Gonzalez (1997).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan port-port beracuan sama dan terminasi 50 ohm, penguatan transmisi dalam dB adalah $G_{21,\mathrm{dB}}=20\log_{10}|S_{21}|$. Sambungkan LNA sesuai arah port, nyalakan bias dengan pembatas arus, lalu ukur parameter-S pada daya kecil yang tidak mendorong kompresi. Catat gain serta $S_{11}$ dan $S_{22}$ pada frekuensi tengah dan sepanjang rentang sapuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika VNA membaca $S_{21}=24$ dB pada frekuensi tengah, maka $|S_{21}|=10^{24/20}=15{,}85$, dan gain transmisi berada dalam rentang target 20–30 dB. Latihan: konversikan pembacaan $S_{11}=-12$ dB menjadi besar koefisien refleksi dan hitung return loss yang bersesuaian.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada parameter-S dan gain kecil-sinyal LNA berport 50 ohm; analisis kestabilan mendalam, desain jaringan pencocokan, serta karakterisasi antena berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Pengukuran ini menerapkan kalibrasi Subbab 21A dan menetapkan gain yang diperlukan untuk menafsirkan pengukuran NF pada Subbab 21C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $S_{21}$ selalu sama dengan gain transduser pada kondisi sumber dan beban sembarang, atau mengukur saat bias belum mencapai keadaan tunak, dapat menghasilkan interpretasi keliru.</p>
</details>

<details>
<summary><h3>C. Pengukuran Noise Figure dengan Metode Y-Factor</h3></summary>
<p><strong>Brief:</strong></p>
<p>Metode Y-factor mengestimasi noise figure dari perubahan daya derau keluaran saat sumber derau berpindah antara keadaan panas dan dingin.</p>
<h4>Tujuan</h4>
<p>Mengukur noise figure LNA pada frekuensi kerja dengan ketidakpastian yang dicatat dan membandingkan hasilnya dengan sasaran kurang dari 1 dB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rasio Y, ENR sumber derau, keadaan panas dan dingin, serta temperatur acuan.</li>
<li>Pengaturan bandwidth, waktu perataan, dan daya derau agar pembacaan stabil.</li>
<li>Sumber ketidakpastian, termasuk kalibrasi ENR, mismatch, rugi kabel, dan temperatur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$Y=P_\mathrm{hot}/P_\mathrm{cold}$ adalah rasio daya derau keluaran linear; ENR adalah excess noise ratio sumber derau yang dinyatakan sebagai rasio linear atau dB; $F$ adalah faktor derau linear dan $NF=10\log_{10}F$ dalam dB. Sumber: Keysight Technologies, AN 57-1 (5952-8255E) dan AN 5989-8056.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversikan ENR dari dB ke linear dengan $ENR_\mathrm{lin}=10^{ENR_\mathrm{dB}/10}$ dan Y dari selisih pembacaan dB dengan $Y=10^{Y_\mathrm{dB}/10}$. Untuk keadaan dingin pada temperatur acuan $T_0$, hitung $F=ENR_\mathrm{lin}/(Y-1)$, kemudian $NF=10\log_{10}F$. Hubungkan sumber derau ke masukan LNA, biarkan rangkaian stabil, ukur daya keluaran untuk keadaan panas dan dingin, lalu ulangi pengukuran untuk menilai sebaran hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk ENR 15 dB dan rasio Y terukur 14,45 dB, diperoleh $ENR_\mathrm{lin}=31{,}62$ dan $Y=27{,}85$. Maka $F=31{,}62/(27{,}85-1)=1{,}178$ dan $NF=0{,}71$ dB, memenuhi sasaran. Latihan: hitung NF jika ENR tetap 15 dB dan rasio Y terukur 13,0 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas metode Y-factor untuk pengukuran derau LNA; pemodelan derau transistor dan metode pengukuran NF alternatif tidak diuraikan, dan antena tidak digunakan sebagai objek ukur.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan bidang referensi dan kondisi port yang disiapkan pada Subbab 21A serta gain yang dicatat pada Subbab 21B; setelah karakterisasi derau, Subbab 21D membahas sumber ketidakpastian.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memasukkan ENR dalam dB langsung ke rumus linear atau mengabaikan rugi kabel di antara sumber derau dan bidang masukan DUT.</p>
</details>

<details>
<summary><h3>D. Evaluasi Ketidakpastian dan Keterulangan Pengukuran NF</h3></summary>
<p><strong>Brief:</strong></p>
<p>Nilai NF hasil ukur perlu disertai evaluasi pengaruh sumber dan jalur ukur agar keputusan terhadap batas spesifikasi dapat dipertanggungjawabkan.</p>
<h4>Tujuan</h4>
<p>Menyusun anggaran ketidakpastian NF yang mencakup kontribusi dominan dan melaporkan hasil beserta rentang ketidakpastiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontribusi ENR sumber derau, ketidakcocokan impedansi, rugi jalur, dan variasi pembacaan.</li>
<li>Pengulangan pengukuran, kestabilan temperatur, bias, serta konfigurasi koneksi.</li>
<li>Penyajian hasil, resolusi, kondisi ukur, dan batas keputusan terhadap spesifikasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$u_i$ menyatakan ketidakpastian baku komponen ke-$i$; jika kontribusinya tidak berkorelasi, ketidakpastian baku gabungan adalah $u_c$. Ketidakpastian diperluas dapat dilaporkan sebagai $U=k u_c$, dengan faktor cakupan $k$ yang dinyatakan bersama hasil. Sumber: Keysight Technologies, AN 5989-8056; Keysight Technologies, AN 57-1 (5952-8255E).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi kontribusi dari sertifikat ENR, spesifikasi penerima, variasi pengulangan, dan rugi jalur. Untuk komponen tak berkorelasi, hitung $u_c=\sqrt{\sum_i u_i^2}$; tentukan $U=k u_c$ sesuai kebijakan laboratorium. Ukur ulang setelah melepas dan menyambungkan kembali jalur untuk memperkirakan keterulangan, lalu dokumentasikan koreksi yang diterapkan dan asumsi korelasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tiga kontribusi baku NF ekuivalen adalah 0,10 dB dari ENR, 0,12 dB dari pengulangan, dan 0,08 dB dari jalur ukur, maka $u_c=\sqrt{0{,}10^2+0{,}12^2+0{,}08^2}=0{,}176$ dB. Dengan $k=2$, ketidakpastian diperluas adalah 0,352 dB. Latihan: hitung $u_c$ untuk kontribusi 0,06 dB, 0,09 dB, dan 0,12 dB.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi analisis pada ketidakpastian pengukuran NF dan keterulangan prosedur; pengembangan sistem metrologi tertelusur tingkat laboratorium tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi ini melengkapi hasil Y-factor pada Subbab 21C; pencatatan disiplin yang sama diterapkan saat mengukur respons two-tone pada Subbab 21E.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan ketidakpastian baku secara aritmetika tanpa alasan atau melaporkan NF sebagai angka tunggal tanpa kondisi ukur dapat memberi kesan presisi yang tidak didukung data.</p>
</details>

<details>
<summary><h3>E. Uji Two-Tone LNA dan Konversi Mixer</h3></summary>
<p><strong>Brief:</strong></p>
<p>Pengujian dua nada menilai produk intermodulasi LNA, sedangkan pada mixer pengukuran mencakup respons konversi dengan LO yang ditetapkan.</p>
<h4>Tujuan</h4>
<p>Mengukur jarak produk intermodulasi orde tiga dan mengestimasi titik potong orde tiga masukan atau keluaran, serta mengukur gain konversi mixer pada kondisi LO yang dicatat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan dua nada berdekatan, daya masukan, dan pemisahan komponen fundamental dari IM3.</li>
<li>Ekstrapolasi IIP3 dan OIP3 dari selisih daya fundamental dan produk intermodulasi.</li>
<li>Pengukuran gain konversi mixer dengan frekuensi RF, LO, dan IF yang dinyatakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta$ adalah selisih daya antara fundamental keluaran dan produk IM3 dalam dB; IIP3 dan OIP3 masing-masing adalah titik potong orde tiga yang dirujuk ke masukan dan keluaran dalam dBm. Gain konversi mixer adalah selisih daya IF keluaran dengan daya RF masukan, dalam dB, pada kondisi LO tertentu. Sumber: Maas (1992); Razavi (2012); Pozar (2011), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan dua nada RF dengan daya sama dan frekuensi berdekatan, ukur daya fundamental dan produk IM3, lalu pastikan DUT beroperasi di wilayah kecil-sinyal. Estimasi $IIP3=P_\mathrm{in}+\Delta/2$ dan $OIP3=P_\mathrm{out}+\Delta/2$, dengan semua daya dalam dBm dan $\Delta$ dalam dB. Untuk mixer, tetapkan frekuensi serta daya LO, ukur daya RF masukan dan IF keluaran, lalu hitung $G_\mathrm{conv}=P_\mathrm{IF}-P_\mathrm{RF}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada uji LNA, setiap nada masukan bernilai $-30$ dBm, fundamental keluaran $-10$ dBm, dan IM3 keluaran $-40$ dBm. Maka $\Delta=30$ dB, $IIP3=-30+30/2=-15$ dBm, dan $OIP3=-10+30/2=5$ dBm. Latihan: mixer menerima RF $-20$ dBm dan menghasilkan IF $-26$ dBm pada kondisi LO tetap; hitung gain konversinya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup linearitas LNA dan pengukuran konversi frekuensi mixer; desain osilator LO, analisis spektrum sistem, dan pengukuran antena tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Uji ini melengkapi pemeriksaan gain dan NF pada Subbab 21B–21D dengan karakterisasi linearitas dan konversi; hasilnya menjadi dasar pencatatan verifikasi kinerja rangkaian RF pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Pengukuran dapat keliru jika produk IM3 tertukar dengan spur instrumen atau jika level masukan dinaikkan hingga DUT mengalami kompresi sehingga ekstrapolasi IIP3 tidak lagi mewakili wilayah kecil-sinyal.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
<li>Razavi, B. (2012). RF Microelectronics (2nd ed.). Prentice Hall / Pearson Education. ISBN 978-0-13-713473-1.</li>
<li>Pozar, D. M. (2011). Microwave Engineering (4th ed.). John Wiley & Sons. ISBN 978-0-470-63155-3.</li>
<li>Gonzalez, G. (1997). Microwave Transistor Amplifiers: Analysis and Design (2nd ed.). Prentice Hall. ISBN 978-0-13-254335-4.</li>
<li>Lee, T. H. (2004). The Design of CMOS Radio-Frequency Integrated Circuits (2nd ed.). Cambridge University Press. ISBN 978-0-521-83539-8.</li>
<li>Maas, S. A. (1992). Microwave Mixers (2nd ed.). Artech House. ISBN 978-0-89006-605-8.</li>
<li>Gilbert, B. (1968). "A Precise Four-Quadrant Multiplier with Subnanosecond Response." IEEE Journal of Solid-State Circuits, Vol. 3, No. 4, pp. 365–373. DOI: 10.1109/JSSC.1968.1049925.</li>
<li>Ott, H. W. (2009). Electromagnetic Compatibility Engineering. John Wiley & Sons. ISBN 978-0-470-18930-6.</li>
<li>Keysight Technologies. Fundamentals of RF and Microwave Noise Figure Measurements (AN 57-1, 5952-8255E).</li>
<li>Keysight Technologies. Minimize Noise Figure Uncertainties (AN 5989-8056).</li>
</ul>
