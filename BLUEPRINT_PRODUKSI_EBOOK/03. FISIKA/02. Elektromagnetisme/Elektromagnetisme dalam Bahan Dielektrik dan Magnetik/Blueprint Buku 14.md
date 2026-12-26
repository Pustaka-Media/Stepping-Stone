<h1>Histeresis dan Kerugian Inti: Efisiensi Transformator</h1>

<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> 02. Elektromagnetisme | <strong>Rumpun:</strong> Elektromagnetisme dalam Bahan Dielektrik dan Magnetik | <strong>Nomor / Berkas:</strong> No. 69 (Blueprint Buku 14.md)</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa sarjana fisika, teknik fisika, dan teknik elektro tingkat menengah–lanjut, serta praktisi rekayasa elektromagnetik yang mempelajari disipasi energi dalam inti magnetik lunak.</p>
<p><strong>Prasyarat:</strong> Persamaan Maxwell dan hukum Faraday dasar (Buku 02), konsep energi medan elektromagnetik (Buku 08), serta klasifikasi makroskopis bahan diamagnetik, paramagnetik, dan feromagnetik (Buku 13).</p>
<p><strong>Batas Cakupan:</strong> Kurva B–H; koersivitas (<em>coercivity</em>) dan remanensi (<em>remanence</em>); rugi histeresis dan rugi arus eddy; baja silikon (GOES/NGOES) dan ferit lunak; paduan amorf dan nanokristalin; laminasi tipis; karakterisasi rugi inti (Epstein, SST, toroid); perhitungan rugi total per kg dan per volume; efek termal; serta kompromi pemilihan material inti untuk efisiensi transformator. TIDAK membahas fisika bahan kuantum/domain secara mendalam dari sudut pandang Fisika Zat Padat dan Material, TIDAK membahas superkonduktor (Buku 15), TIDAK membahas penyimpanan energi induktor penuh (Buku 16), TIDAK membahas studi kasus desain komparatif penuh (Buku 17), dan TIDAK membahas desain listrik/mekanik transformator lengkap (Bidang 04 KELISTRIKAN).</p>

<h2>Daftar Bab Buku 14</h2>
<ol>
  <li>Bab 1: Peta Histeresis dan Kedudukan Rugi Inti (5 subbab)</li>
  <li>Bab 2: Besaran Medan Magnetik dalam Bahan dan Kurva Magnetisasi Awal (5 subbab)</li>
  <li>Bab 3: Anatomi Loop Histeresis B–H: Remanensi, Koersivitas, dan Saturasi (5 subbab)</li>
  <li>Bab 4: Hukum Warburg dan Geometri Energi Loop Histeresis (6 subbab)</li>
  <li>Bab 5: Rugi Histeresis Empiris dan Persamaan Steinmetz (5 subbab)</li>
  <li>Bab 6: Model Histeresis Fenomenologis: Preisach dan Jiles–Atherton (5 subbab)</li>
  <li>Bab 7: Rugi Arus Eddy Klasik dalam Pelat dan Silinder Konduktif (5 subbab)</li>
  <li>Bab 8: Kedalaman Kulit dan Rezim Frekuensi Tinggi (5 subbab)</li>
  <li>Bab 9: Teori Pemisahan Rugi Bertotti dan Rugi Ekses (5 subbab)</li>
  <li>Bab 10: Teknik Laminasi Tipis, Insulasi Antar-Pelat, dan Faktor Tumpuk (5 subbab)</li>
  <li>Bab 11: Baja Silikon Berorientasi dan Non-Berorientasi (GOES &amp; NGOES) (6 subbab)</li>
  <li>Bab 12: Ferit Lunak (MnZn dan NiZn) untuk Frekuensi Menengah–Tinggi (5 subbab)</li>
  <li>Bab 13: Paduan Amorf dan Nanokristalin sebagai Alternatif Rugi Rendah (5 subbab)</li>
  <li>Bab 14: Rugi Inti pada Eksitasi Non-Sinusoidal dan Bias DC (5 subbab)</li>
  <li>Bab 15: Karakterisasi Laboratorium: Rangka Epstein, SST, dan Toroid (5 subbab)</li>
  <li>Bab 16: Perhitungan Rugi Inti Spesifik per Kilogram dan per Volume (5 subbab)</li>
  <li>Bab 17: Efek Termal, Kenaikan Suhu, dan Batas Keamanan Inti (5 subbab)</li>
  <li>Bab 18: Rugi Inti dan Efisiensi Transformator: Pengantar Pemilihan Material (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Histeresis dan Kedudukan Rugi Inti</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi fisik fenomena histeresis dan rugi inti di antara cabang Elektromagnetisme, membedakannya dari teori mikroskopis zat padat maupun desain penuh transformator daya.</p>
  <details>
  <summary><h3>A. Fenomena Rugi Energi dalam Siklus Magnetisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bahan magnetik lunak tidak bersifat konservatif ketika dibebani medan bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membedakan bahan magnetik ideal bebas rugi dari inti feromagnetik nyata yang mendisipasikan energi menjadi panas dalam satu siklus arus bolak-balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan perilaku medan magnetik di ruang hampa dengan di dalam inti feromagnetik</li>
    <li>Sumber disipasi energi makroskopis: histeresis, arus eddy, dan rugi ekses</li>
    <li>Mengapa energi rugi muncul sebagai panas pada inti transformator saat tanpa beban</li>
    <li>Skala tipikal rugi inti baja silikon dibanding ferit pada frekuensi kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat fluks magnetik $B$ ($\mathrm{T}$), kuat medan magnetik $H$ ($\mathrm{A/m}$), rapat energi magnetik $w_m$ ($\mathrm{J/m^3}$), rugi daya spesifik massa $P_{\mathrm{sp}}$ ($\mathrm{W/kg}$), dan frekuensi eksitasi $f$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum kekekalan energi elektromagnetik menyatakan bahwa kerja listrik per satuan volume yang disuplai ke bahan magnetik adalah $dw = H\,dB$. Untuk bahan linear tanpa rugi ($B = \mu H$), integral satu siklus tertutup bernilai nol; sedangkan untuk bahan nyata, integral tertutup $\oint H\,dB &gt; 0$ berubah menjadi panas per siklus. Prosedur identifikasi awal: (1) catat bentuk gelombang eksitasi $f$; (2) tentukan apakah inti konduktif secara listrik; (3) pisahkan komponen energi statis (histeresis) dan dinamis (arus eddy serta ekses) (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja silikon bermassa $m = 10\,\mathrm{kg}$ memiliki rugi spesifik $P_{\mathrm{sp}} = 1{,}2\,\mathrm{W/kg}$ pada $50\,\mathrm{Hz}$ dan $1{,}5\,\mathrm{T}$. Daya rugi inti totalnya adalah $P_c = 10 \times 1{,}2 = 12\,\mathrm{W}$, yang setara energi panas $E = 12/50 = 0{,}24\,\mathrm{J}$ per siklus. Latihan: Hitung energi panas per siklus untuk inti seberat $4{,}0\,\mathrm{kg}$ dengan $P_{\mathrm{sp}} = 1{,}5\,\mathrm{W/kg}$ pada $60\,\mathrm{Hz}$. Jawaban: $P_c = 6{,}0\,\mathrm{W}$, sehingga $E = 6{,}0/60 = 0{,}10\,\mathrm{J/siklus}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menyajikan peta fenomena makroskopis. Penurunan kuantum momen dipol atomik diserahkan ke Buku 13 dan Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum Faraday dan gaya Lorentz dasar dari Buku 02 dan Buku 04. Mengarah langsung ke Subbab 1B tentang taksonomi rugi inti.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh panas pada transformator berasal dari rugi tembaga ($I^2 R$), padahal rugi inti bekerja terus-menerus selama inti diberi tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Tiga Komponen Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan rugi inti menjadi histeresis, arus eddy klasik, dan rugi ekses menurut ketergantungan frekuensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dekomposisi Bertotti tiga komponen dan menjelaskan mekanisme fisik masing-masing komponen secara ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi histeresis kuasi-statik $P_h$ yang sebanding dengan frekuensi $f$</li>
    <li>Rugi arus eddy klasik $P_{ec}$ yang sebanding dengan kuadrat frekuensi $f^2$</li>
    <li>Rugi ekses (anomali) $P_{ex}$ yang sebanding dengan $f^{3/2}$</li>
    <li>Alasan mengapa rasio ketiga komponen berubah drastis dari $50\,\mathrm{Hz}$ ke $100\,\mathrm{kHz}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi inti total $P_c = P_h + P_{ec} + P_{ex}$ dalam satuan $\mathrm{W/m^3}$ atau $\mathrm{W/kg}$, koefisien histeresis $k_h$, koefisien arus eddy klasik $k_e$, koefisien ekses $k_{ex}$, dan rapat fluks puncak $B_m$ ($\mathrm{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model pemisahan rugi Bertotti menuliskan $P_c = k_h f B_m^{\alpha} + k_e f^2 B_m^2 + k_{ex} f^{3/2} B_m^{3/2}$ pada eksitasi sinusoidal seragam (Bertotti, 1988). Langkah klasifikasi dominansi: (1) bagi persamaan dengan $f$ untuk memperoleh energi rugi per siklus $W_c = P_c/f$; (2) plot $W_c$ terhadap $f^{1/2}$ atau $f$; (3) identifikasi intersep nol sebagai rugi histeresis statis $W_h$ dan kemiringan sebagai kontribusi dinamis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inti memiliki $P_h = 0{,}60\,\mathrm{W/kg}$, $P_{ec} = 0{,}25\,\mathrm{W/kg}$, dan $P_{ex} = 0{,}15\,\mathrm{W/kg}$ pada $50\,\mathrm{Hz}$. Jika frekuensi dinaikkan menjadi $100\,\mathrm{Hz}$ pada $B_m$ tetap, maka $P_h' = 1{,}20\,\mathrm{W/kg}$, $P_{ec}' = 1{,}00\,\mathrm{W/kg}$, $P_{ex}' = 0{,}15 \times 2^{3/2} = 0{,}42\,\mathrm{W/kg}$, sehingga totalnya $2{,}62\,\mathrm{W/kg}$. Latihan: Hitung persentase kontribusi arus eddy klasik pada $100\,\mathrm{Hz}$ dari contoh di atas. Jawaban: $(1{,}00/2{,}62)\times 100\% = 38{,}2\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan persamaan difusi elektromagnetik pelat tipis atau parameter statistik objek magnetik aktif, yang dibahas rinci pada Bab 7 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja bersama bagi Bab 5 (Steinmetz), Bab 7 (eddy klasik), dan Bab 9 (Bertotti).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan seluruh rugi dinamis dengan rugi arus eddy klasik sehingga mengabaikan komponen ekses $P_{ex}$ yang bisa mencapai 20% hingga 40% pada baja silikon berorientasi.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Rugi Inti terhadap Efisiensi Transformator</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan rugi tanpa beban ($P_0$) yang berasal dari inti dengan kurva efisiensi beban penuh maupun beban ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi sesaat transformator dari data rugi inti $P_c$ dan rugi tembaga $P_{cu}$ serta menentukan titik efisiensi maksimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran rugi inti sebagai rugi tetap (independent terhadap arus beban)</li>
    <li>Hubungan rugi inti dan rugi tembaga pada kurva efisiensi $\eta(x)$</li>
    <li>Kondisi efisiensi maksimum ketika $P_c = x^2 P_{cu,n}$</li>
    <li>Signifikansi efisiensi beban ringan pada transformator distribusi yang jarang beroperasi 100% beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya semu pengenal $S_n$ ($\mathrm{VA}$), faktor daya beban $\cos\varphi$, faktor pembebanan $x = S/S_n$, rugi inti $P_c$ ($\mathrm{W}$), rugi tembaga beban penuh $P_{cu,n}$ ($\mathrm{W}$), dan efisiensi $\eta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi transformator dinyatakan oleh $\eta(x) = \frac{x S_n \cos\varphi}{x S_n \cos\varphi + P_c + x^2 P_{cu,n}}$ (Jiles, 2015). Untuk memaksimalkan $\eta$ terhadap $x$, turunkan $d\eta/dx = 0$ sehingga diperoleh syarat $x_{\mathrm{opt}} = \sqrt{P_c / P_{cu,n}}$. Prosedur evaluasi: (1) pastikan tegangan primer konstan agar $P_c$ tetap; (2) masukkan faktor pembebanan $x$; (3) hitung $\eta(x)$ dan $x_{\mathrm{opt}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $S_n = 100\,\mathrm{kVA}$, $\cos\varphi = 0{,}8$, $P_c = 200\,\mathrm{W}$, dan $P_{cu,n} = 1800\,\mathrm{W}$. Pada beban penuh ($x=1$), $\eta = 80\,000 / (80\,000 + 200 + 1800) = 97{,}56\%$. Efisiensi maksimum terjadi di $x_{\mathrm{opt}} = \sqrt{200/1800} = 0{,}333$ ($33{,}3\%$ beban). Latihan: Hitung efisiensi pada $x = 0{,}5$ dengan parameter sama. Jawaban: $P_{\mathrm{out}} = 40\,000\,\mathrm{W}$, $P_{cu} = 450\,\mathrm{W}$, $\eta = 40\,000/40\,650 = 98{,}40\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan efisiensi listrik dari sudut pandang rugi inti versus rugi tembaga; desain belitan, isolasi, pendinginan, dan tap-changer berada pada Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan motivasional ke Bab 16 (perhitungan rugi total per kg) dan Bab 18 (efisiensi transformator dan pemilihan awal material).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih material inti hanya berdasarkan harga beli awal tanpa menghitung rugi energi kumulatif $P_c \times 8760\,\mathrm{jam/tahun}$.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan terhadap Buku 13, 16, 17, dan Bidang 04</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas disiplin agar Buku 14 fokus pada histeresis, rugi inti, dan metrik efisiensi berbasis material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu persoalan desain atau fisika termasuk ranah Buku 14 atau harus dirujuk ke buku tetangga dan bidang kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan teori magnetisme atomik dan diamagnetisme (Buku 13)</li>
    <li>Pemisahan induktansi simpan energi dan catu daya switching (Buku 16)</li>
    <li>Pemisahan studi integrasi biaya-kinerja menyeluruh (Buku 17)</li>
    <li>Pemisahan desain mekanik, proteksi, dan regulasi jaringan (Bidang 04)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks batas cakupan berdasarkan variabel kendali utama: mikrostruktur domain kuantum (Fisika Zat Padat), respon $B(H)$ dasar (Buku 13), loop histeresis &amp; rugi $\mathrm{W/kg}$ (Buku 14), energi $1/2 LI^2$ (Buku 16), dan sistem daya listrik (Bidang 04).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi ruang lingkup: (1) periksa apakah pertanyaan menuntut model $B$–$H$ atau perhitungan rugi $\mathrm{W/kg}$ dan $\mathrm{W/m^3}$; (2) jika menuntut skematik penggerak MOSFET atau loop kendali tegangan, alihkan ke Buku 16 atau Bidang 04; (3) jika menuntut mekanika kuantum interaksi pertukaran Heisenberg, alihkan ke Buku 13 atau cabang Fisika Zat Padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertanyaan "Berapa rugi inti per kg pelat baja silikon $0{,}30\,\mathrm{mm}$ pada $50\,\mathrm{Hz}, 1{,}7\,\mathrm{T}$?" masuk ranah Buku 14. Sebaliknya, "Bagaimana merancang isolasi bushing $20\,\mathrm{kV}$ transformator distribusi?" masuk Bidang 04. Latihan: Klasifikasikan topik "perhitungan penurunan efisiensi akibat rugi arus eddy saat laminasi dihubung singkat". Jawaban: Ranah Buku 14 (Bab 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan detail konstruksi perangkat; berfokus murni pada kerangka taksonomi dan batas literatur seri.</p>
  <h4>Keterkaitan</h4>
  <p>Berkoordinasi langsung dengan `Daftar Bab Buku 13`, `Buku 16`, dan `Buku 17` pada rumpun yang sama. Sumber: Cullity &amp; Graham (2009); Jiles (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus impedansi rangkaian transformator ekivalen penuh (reaktansi bocor, regulasi tegangan) sebagai inti pembahasan Buku 14.</p>
  </details>
  <details>
  <summary><h3>E. Satuan SI, Konversi CGS, dan Konstanta Penting</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan penggunaan satuan SI dan konversi umum dari literatur klasik magnetisme yang masih memakai CGS-Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan $B$, $H$, energi per volume, dan rugi spesifik antara sistem SI dan CGS-Gauss tanpa kesalahan faktor $4\pi$ atau $10^4$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi satuan SI: tesla ($\mathrm{T}$), ampere per meter ($\mathrm{A/m}$), dan joule per meter kubik ($\mathrm{J/m^3}$)</li>
    <li>Konversi praktis: $1\,\mathrm{T} = 10^4\,\mathrm{G}$ dan $1\,\mathrm{Oe} = \frac{1000}{4\pi}\,\mathrm{A/m} \approx 79{,}58\,\mathrm{A/m}$</li>
    <li>Konversi kerapatan energi: $1\,\mathrm{erg/cm^3} = 0{,}1\,\mathrm{J/m^3}$</li>
    <li>Nilai konstanta permeabilitas vakum $\mu_0 = 4\pi \times 10^{-7}\,\mathrm{H/m}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas vakum $\mu_0 = 4\pi \times 10^{-7}\,\mathrm{T\cdot m/A}$ (aproksimasi standar rekayasa yang selaras hingga 9 digit dengan nilai CODATA 2022), gauss ($\mathrm{G}$), oersted ($\mathrm{Oe}$), dan $\mathrm{W/kg}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi aman dari CGS ke SI (Bozorth, 1993): (1) kalikan nilai $B$ dalam $\mathrm{G}$ dengan $10^{-4}$ untuk mendapat $\mathrm{T}$; (2) kalikan nilai $H$ dalam $\mathrm{Oe}$ dengan $79{,}5775$ untuk mendapat $\mathrm{A/m}$; (3) kalikan rapat energi dalam $\mathrm{erg/cm^3}$ dengan $0{,}1$ untuk mendapat $\mathrm{J/m^3}$; (4) periksa dimensi akhir sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah lembar data lama mencantumkan koersivitas $H_c = 0{,}50\,\mathrm{Oe}$ dan rugi histeresis $W_h = 1200\,\mathrm{erg/cm^3}$. Dalam SI, $H_c = 0{,}50 \times 79{,}58 = 39{,}8\,\mathrm{A/m}$ dan $W_h = 1200 \times 0{,}1 = 120\,\mathrm{J/m^3}$. Latihan: Konversikan $B_m = 15\,000\,\mathrm{G}$ dan $H_m = 10\,\mathrm{Oe}$ ke SI. Jawaban: $B_m = 1{,}50\,\mathrm{T}$ dan $H_m = 795{,}8\,\mathrm{A/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sejarah sistem satuan EMU/ESU secara rinci; hanya menyajikan konversi operasional yang diperlukan pada Bab 2–18.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh buku saat menafsirkan literatur klasik seperti Steinmetz (1892) dan Bozorth (1993).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $1\,\mathrm{Oe} = 1\,\mathrm{A/m}$ atau melupakan faktor $0{,}1$ saat mengubah $\mathrm{erg/cm^3}$ ke $\mathrm{J/m^3}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Besaran Medan Magnetik dalam Bahan dan Kurva Magnetisasi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun hubungan makroskopis antara H, M, B, permeabilitas, dan kurva magnetisasi awal (virgin curve) sebagai pijakan sebelum masuk ke loop histeresis tertutup.</p>
  <details>
  <summary><h3>A. Hubungan Konstitutif B, H, dan Magnetisasi M</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keterkaitan vektor antara rapat fluks, kuat medan magnetik, dan magnetisasi makroskopis bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung magnetisasi $M$ dan suseptibilitas $\chi_m$ dari pasangan terukur $(H, B)$ pada bahan magnetik lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik $H$ sebagai medan yang dikendalikan arus eksitasi bebas</li>
    <li>Arti fisik $M$ sebagai respons momen dipol per satuan volume</li>
    <li>Bentuk polarisasi magnetik $J = \mu_0 M$ dalam standar IEC 60404</li>
    <li>Dominansi kontribusi $\mu_0 M$ dibanding $\mu_0 H$ pada bahan feromagnetik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat fluks $B = \mu_0(H + M) = \mu_0 H + J$ ($\mathrm{T}$), kuat medan $H$ ($\mathrm{A/m}$), magnetisasi $M$ ($\mathrm{A/m}$), polarisasi magnetik $J$ ($\mathrm{T}$), dan suseptibilitas magnetik $\chi_m = M/H$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung $M$ dan $J$ dari data eksperimen $B$ dan $H$: (1) hitung bagian ruang hampa $\mu_0 H$; (2) kurangkan dari rapat fluks terukur, $J = B - \mu_0 H$; (3) bagi dengan $\mu_0$ untuk memperoleh $M = J/\mu_0$; (4) jika $\mu_r \gg 1$, berlaku pendekatan praktis $B \approx J$ kecuali menjelang saturasi dalam (Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja silikon terukur $B = 1{,}50\,\mathrm{T}$ saat $H = 100\,\mathrm{A/m}$. Maka $\mu_0 H = 1{,}257 \times 10^{-4}\,\mathrm{T}$, sehingga $J = 1{,}49987\,\mathrm{T} \approx 1{,}50\,\mathrm{T}$ dan $M = 1{,}194 \times 10^6\,\mathrm{A/m}$. Latihan: Pada daerah saturasi kuat dengan $H = 400\,000\,\mathrm{A/m}$ dan $J_s = 2{,}00\,\mathrm{T}$, hitung $B$ total. Jawaban: $\mu_0 H = 0{,}503\,\mathrm{T}$, sehingga $B = 2{,}503\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kuantum momen magnetik spin atau orbital atom besi, karena merupakan cakupan Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran polarisasi $J$ pada metode Epstein dan SST di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $B$ dengan $J$ pada medan sangat tinggi ($H &gt; 10^4\,\mathrm{A/m}$), yang menimbulkan galat nyata saat memplot pendekatan saturasi.</p>
  </details>
  <details>
  <summary><h3>B. Permeabilitas Awal, Maksimum, Diferensial, dan Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ragam definisi permeabilitas magnetik pada kurva non-linear bahan feromagnetik lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih definisi permeabilitas yang tepat sesuai rezim sinyal kecil, penguatan maksimum, maupun operasi transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permeabilitas awal $\mu_i$ di dekat titik asal ($H \to 0$)</li>
    <li>Permeabilitas amplitudo $\mu_a = B_m / (\mu_0 H_m)$ pada puncak eksitasi</li>
    <li>Permeabilitas diferensial $\mu_d = dB/dH$ yang menentukan induktansi inkremental</li>
    <li>Permeabilitas maksimum $\mu_{\max}$ pada bahu kurva magnetisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas relatif awal $\mu_{ri}$, permeabilitas amplitudo $\mu_{ra} = B_m/(\mu_0 H_m)$, permeabilitas diferensial relatif $\mu_{rd} = \frac{1}{\mu_0}\frac{dB}{dH}$, dan permeabilitas reversibel $\mu_{\mathrm{rev}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan keempat permeabilitas dari data kurva $(H_k, B_k)$: (1) hitung rasio $B_k/(\mu_0 H_k)$ di setiap titik untuk mendapatkan kurva $\mu_r(H)$ dan nilai puncaknya $\mu_{\max}$; (2) lakukan regresi linear di dekat asal untuk $\mu_i$; (3) hitung beda hingga $\Delta B / (\mu_0 \Delta H)$ sepanjang kurva naik untuk $\mu_{rd}$ (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kurva magnetisasi suatu inti memberikan titik $(H=10\,\mathrm{A/m}, B=0{,}10\,\mathrm{T})$, $(H=20\,\mathrm{A/m}, B=0{,}45\,\mathrm{T})$, dan $(H=50\,\mathrm{A/m}, B=1{,}20\,\mathrm{T})$. Permeabilitas amplitudo pada $H=50\,\mathrm{A/m}$ adalah $\mu_{ra} = 1{,}20/(4\pi\times 10^{-7}\times 50) = 19\,099$. Permeabilitas diferensial antara $10$ dan $20\,\mathrm{A/m}$ adalah $\mu_{rd} = 0{,}35/(4\pi\times 10^{-7}\times 10) = 27\,852$. Latihan: Hitung $\mu_{ra}$ pada titik pertama. Jawaban: $0{,}10/(4\pi\times 10^{-7}\times 10) = 7\,958$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas permeabilitas kompleks frekuensi tinggi untuk ferit, yang dikaji khusus pada Bab 8 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis ketidaklinearan arus magnetisasi pada Bab 14 dan efisiensi transformator Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\mu_{\max}$ dari katalog untuk menghitung arus magnetisasi di dekat titik asal maupun di daerah jenuh.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Daerah Kurva Magnetisasi Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mekanisme dominan pergerakan dinding domain dan rotasi momen pada kurva magnetisasi perawan (virgin curve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan perubahan kemiringan kurva $B$–$H$ awal dalam rezim Rayleigh, lompatan Barkhausen, dan pendekatan saturasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan awal terdemagnetisasi ($B=0, H=0$)</li>
    <li>Daerah I (medan rendah): pergeseran dinding domain reversibel</li>
    <li>Daerah II (medan menengah): pergeseran dinding irreversibel dan derau Barkhausen</li>
    <li>Daerah III (medan tinggi): rotasi vektor magnetisasi menuju saturasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva magnetisasi awal $B_{\mathrm{awal}}(H)$, konstanta Rayleigh $\alpha_R$, kemiringan awal $\mu_i$, dan magnetisasi saturasi $M_s$ ($\mathrm{A/m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rezim Rayleigh (medan lemah $H \ll H_c$), kurva awal mengikuti hubungan parabolik $B = \mu_i \mu_0 H + \alpha_R \mu_0 H^2$ (Bozorth, 1993). Langkah identifikasi rezim: (1) uji apakah perbandingan $B/H$ naik linear terhadap $H$ (ciri Rayleigh); (2) cari titik infleksi kemiringan maksimum sebagai batas masuk ke Daerah II; (3) identifikasi pelandaian asimtotik menuju $J_s$ pada Daerah III.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu baja lunak di medan lemah mengikuti $B = 0{,}001\,H + 5\times 10^{-5} H^2$ ($\mathrm{T}$, dengan $H$ dalam $\mathrm{A/m}$). Pada $H = 5\,\mathrm{A/m}$, suku linear menyumbang $5{,}0\,\mathrm{mT}$ dan suku Rayleigh menyumbang $1{,}25\,\mathrm{mT}$ ($20\%$ dari total $6{,}25\,\mathrm{mT}$). Latihan: Pada $H = 2\,\mathrm{A/m}$, tentukan rasio suku irreversibel terhadap total $B$. Jawaban: $B = 2{,}0 + 0{,}2 = 2{,}2\,\mathrm{mT}$; rasio $= 0{,}2/2{,}2 = 9{,}09\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan energi kristal magnetokristalin atau ketebalan dinding Bloch secara mikroskopis (ranah Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke pembentukan loop minor Rayleigh pada Bab 3 dan hukum Steinmetz pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva magnetisasi awal berimpit dengan cabang naik atau cabang turun loop histeresis utama setelah inti pernah dimagnetisasi.</p>
  </details>
  <details>
  <summary><h3>D. Efek Demagnetisasi Geometris pada Inti Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana celah udara atau ujung bebas menimbulkan medan demagnetisasi yang memiringkan kurva $B$–$H$ terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung medan internal sebenarnya $H_{\mathrm{int}}$ dari medan terapan $H_{\mathrm{app}}$ dan faktor demagnetisasi $N_d$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal kutub magnetik bebas pada permukaan celah udara</li>
    <li>Perbedaan kurva $B(H_{\mathrm{app}})$ terukur (sheared) dengan kurva intrinsik $B(H_{\mathrm{int}})$</li>
    <li>Mengapa inti toroid tertutup memiliki $N_d \approx 0$</li>
    <li>Dampak celah udara terhadap permeabilitas efektif inti transformator atau induktor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan internal $H_{\mathrm{int}} = H_{\mathrm{app}} - N_d M$ ($\mathrm{A/m}$), faktor demagnetisasi $N_d$ ($0 \le N_d \le 1$), panjang lintasan magnetik $l_e$ ($\mathrm{m}$), dan panjang celah udara $l_g$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk inti toroidal berpenampang seragam dengan celah udara kecil ($l_g \ll l_e$), berlaku $N_d \approx l_g / l_e$ sehingga permeabilitas relatif efektifnya adalah $\mu_{r,\mathrm{eff}} = \frac{\mu_r}{1 + \mu_r (l_g / l_e)}$ (Cullity &amp; Graham, 2009). Langkah koreksi: (1) ukur geometri celah efektif; (2) hitung $N_d$; (3) geser sumbu mendatar loop terukur sebesar $-N_d M$ untuk memperoleh sifat intrinsik bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti berpanjang lintasan $l_e = 0{,}20\,\mathrm{m}$ dengan $\mu_r = 5000$ diberi celah udara $l_g = 0{,}20\,\mathrm{mm}$ ($l_g/l_e = 10^{-3}$). Permeabilitas efektif turun menjadi $\mu_{r,\mathrm{eff}} = 5000 / (1 + 5) = 833$. Latihan: Jika $l_g$ diperbesar menjadi $1{,}0\,\mathrm{mm}$, hitung $\mu_{r,\mathrm{eff}}$ baru. Jawaban: $l_g/l_e = 5\times 10^{-3}$, sehingga $\mu_{r,\mathrm{eff}} = 5000 / (1 + 25) = 192$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung profil medan tepi (fringing flux) secara elemen hingga 3D; detail desain celah induktor daya berada di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa pengujian rangka Epstein dan SST pada Bab 15 wajib memakai kopling tumpang-tindih untuk menekan $N_d$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira celah udara mengubah koersivitas intrinsik $H_c$ bahan; celah hanya memiringkan loop sehingga $B_r$ tampak turun, tetapi $H_c$ intrinsik tidak berubah.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Sirkuit Magnetik dan Sumber Kesalahan Estimasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Ampère dalam bentuk sirkuit magnetik untuk menghubungkan arus eksitasi dengan $H$ dan fluks inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $H$ dari arus primer $i(t)$ dan $B$ dari tegangan sekunder $e(t)$ pada inti toroidal seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Ampère $\oint \mathbf{H}\cdot d\mathbf{l} = N_1 i$</li>
    <li>Hukum Faraday $e_2(t) = -N_2 A_e \frac{dB}{dt}$</li>
    <li>Asumsi kerapatan fluks seragam pada penampang $A_e$</li>
    <li>Koreksi panjang lintasan efektif $l_e$ untuk toroid berdinding tebal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan primer $N_1$ dan sekunder $N_2$, arus eksitasi $i_1(t)$ ($\mathrm{A}$), tegangan terinduksi $e_2(t)$ ($\mathrm{V}$), luas penampang efektif inti $A_e$ ($\mathrm{m^2}$), dan panjang lintasan magnetik efektif $l_e$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi sinyal listrik ke koordinat $(H, B)$: (1) hitung $H(t) = \frac{N_1 i_1(t)}{l_e}$; (2) integrasikan tegangan sekunder terbuka $B(t) = -\frac{1}{N_2 A_e}\int e_2(t)\,dt$ (tanda disesuaikan orientasi lilitan); (3) singkirkan komponen arus kapasitif atau tegangan offset DC integrator agar loop tidak bergeser (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah toroid memiliki $N_1 = 100$ lilitan, $l_e = 0{,}25\,\mathrm{m}$, dan puncak arus sinusoidal $I_m = 0{,}50\,\mathrm{A}$. Kuat medan puncak adalah $H_m = (100 \times 0{,}50)/0{,}25 = 200\,\mathrm{A/m}$. Bila $N_2 = 50$ lilitan, $A_e = 2{,}0\times 10^{-4}\,\mathrm{m^2}$, dan $f = 50\,\mathrm{Hz}$, tegangan efektif sekunder untuk $B_m = 1{,}20\,\mathrm{T}$ adalah $E_{\mathrm{rms}} = 4{,}44 \times 50 \times 50 \times 2{,}0\times 10^{-4} \times 1{,}20 = 2{,}66\,\mathrm{V}$. Latihan: Hitung $E_{\mathrm{rms}}$ jika $B_m = 1{,}50\,\mathrm{T}$. Jawaban: $3{,}33\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada inti tertutup seragam tanpa saturasi lokal berat di sudut-sudut inti berbingkai persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada setup eksperimen loop B–H di Bab 3 dan standar IEC 60404 pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan terminal primer (bukan sekunder tanpa beban) untuk menghitung $B(t)$, sehingga jatuh tegangan resistansi lilitan ikut masuk sebagai galat fluks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Anatomi Loop Histeresis B–H: Remanensi, Koersivitas, dan Saturasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah seluruh fitur geometris loop histeresis mayor dan minor, membedakan koersivitas B–H dari koersivitas intrinsik J–H, serta meninjau kondisi simetri siklis.</p>
  <details>
  <summary><h3>A. Remanensi ($B_r$) dan Retentivitas Bahan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rapat fluks sisa saat kuat medan magnetik eksternal dikembalikan ke nol dari keadaan jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan remanensi $B_r$ (dari loop minor) dengan retentivitas (dari loop mayor jenuh) serta implikasinya terhadap fluks sisa transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik tertahannya sebagian dinding domain pada situs jepitan (pinning sites)</li>
    <li>Perbedaan remanensi loop mayor dan remanensi loop minor</li>
    <li>Pengaruh faktor persegi $S = B_r / B_s$ pada kestabilan fluks</li>
    <li>Risiko arus lonjakan (inrush current) akibat fluks sisa saat transformator dinyalakan kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Remanensi $B_r$ ($\mathrm{T}$) pada $H=0$, rapat fluks saturasi $B_s$ ($\mathrm{T}$), dan rasio persegi (squareness ratio) $S = B_r / B_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan $B_r$ pada kurva loop simetris: (1) pastikan bahan telah mencapai keadaan stabil setelah minimal beberapa siklus; (2) temukan titik potong cabang turun dengan sumbu vertikal ($H=0$); (3) hitung rasio $S = B_r/B_m$ untuk menilai kecenderungan remanensi terhadap puncak operasi (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon GOES memiliki $B_m = 1{,}70\,\mathrm{T}$ dan $B_r = 1{,}36\,\mathrm{T}$, sehingga rasio perseginya $S = 1{,}36/1{,}70 = 0{,}80$. Saat transformator dimatikan pada puncak fluks dan dinyalakan lagi pada sudut tegangan nol, fluks teoritis bisa melonjak menuju $B_r + B_m = 3{,}06\,\mathrm{T}$, jauh melampaui saturasi $\approx 2{,}0\,\mathrm{T}$. Latihan: Untuk ferit MnZn dengan $B_m = 0{,}35\,\mathrm{T}$ dan $S = 0{,}45$, hitung $B_r$. Jawaban: $B_r = 0{,}45 \times 0{,}35 = 0{,}158\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan rangkaian pembatas arus lonjakan (pre-insertion resistor) pada sistem tenaga listrik (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan analisis bias DC pada Bab 14 dan pemilihan inti amorf/GOES pada Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $B_r$ adalah konstanta tunggal bahan yang tidak bergantung pada riwayat puncak $H_m$ maupun suhu operasi.</p>
  </details>
  <details>
  <summary><h3>B. Koersivitas ($H_c$) dan Pembedaan Bahan Lunak versus Keras</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kuat medan balik yang dibutuhkan untuk menghapus rapat fluks sisa menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan koersivitas normal $H_{cB}$ dengan koersivitas intrinsik $H_{cJ}$ dan mengklasifikasikan bahan magnetik lunak versus keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $H_{cB}$ saat $B = 0$ dan $H_{cJ}$ saat $J = 0$</li>
    <li>Mengapa untuk bahan lunak $H_{cB} \approx H_{cJ}$ sedangkan untuk magnet permanen keduanya sangat berbeda</li>
    <li>Rentang koersivitas: amorf/nanokristalin ($&lt; 10\,\mathrm{A/m}$), baja silikon ($5\text{–}50\,\mathrm{A/m}$), ferit lunak ($10\text{–}100\,\mathrm{A/m}$)</li>
    <li>Korelasi langsung antara koersivitas rendah dan lebar loop histeresis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koersivitas normal $H_{cB}$ ($\mathrm{A/m}$), koersivitas intrinsik $H_{cJ}$ ($\mathrm{A/m}$), dan klasifikasi IEC 60404-1 (bahan lunak umumnya $H_c &lt; 1000\,\mathrm{A/m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi koersivitas: (1) bawa sampel ke saturasi penuh agar diperoleh nilai koersivitas jenuh (bukan minor); (2) baca perpotongan cabang turun dengan sumbu $H$ saat $B=0$ untuk $H_{cB}$; (3) bila kurva $J$–$H$ tersedia, baca perpotongan $J=0$ untuk $H_{cJ}$ dan periksa selisihnya (Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu baja silikon berorientasi memiliki $H_c = 12\,\mathrm{A/m}$, sedangkan magnet neodymium memiliki $H_{cJ} \approx 10^6\,\mathrm{A/m}$ (rasio hampir $10^5$ kali lipat). Perkiraan kasar energi loop persegi untuk baja tersebut pada $B_m = 1{,}6\,\mathrm{T}$ adalah $W_h \approx 4 H_c B_m = 4 \times 12 \times 1{,}6 = 76{,}8\,\mathrm{J/m^3}$. Latihan: Hitung perkiraan kasar $W_h$ jika $H_c = 25\,\mathrm{A/m}$ dan $B_m = 1{,}5\,\mathrm{T}$. Jawaban: $4 \times 25 \times 1{,}5 = 150\,\mathrm{J/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koersivitas anisotropi kristal keras untuk motor magnet permanen (NdFeB, SmCo).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci penaksir rugi histeresis pada Bab 4 dan pembeda kelas material di Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai sebuah bahan bebas rugi hanya karena $H_c$ kecil tanpa memeriksa konduktivitas listriknya (risiko arus eddy tinggi pada frekuensi menengah).</p>
  </details>
  <details>
  <summary><h3>C. Saturasi Magnetik ($B_s$ dan $J_s$) serta Efek Lutut Kurva</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas atas polarisasi magnetik bahan dan konsekuensi fisik ketika transformator memasuki daerah lutut (knee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan saturasi polarisasi $J_s$ dari $B$ yang tetap naik secara linear ($\mu_0 H$), serta menghitung lonjakan arus eksitasi di atas titik lutut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku asimtotik $J \to J_s$ sementara $B = J_s + \mu_0 H$ tetap bertambah</li>
    <li>Nilai tipikal $J_s$: besi murni $\approx 2{,}15\,\mathrm{T}$, baja silikon 3% $\approx 2{,}0\,\mathrm{T}$, paduan amorf berbasis Fe $\approx 1{,}56\,\mathrm{T}$, ferit MnZn $\approx 0{,}45\text{–}0{,}55\,\mathrm{T}$</li>
    <li>Arti praktis titik lutut sebagai batas desain induksi kerja</li>
    <li>Distorsi harmonik ganjil pada arus magnetisasi di sekitar lutut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi saturasi $J_s$ ($\mathrm{T}$), magnetisasi saturasi $M_s = J_s/\mu_0$ ($\mathrm{A/m}$), dan kemiringan pasca-saturasi $dB/dH \to \mu_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan batas kerja aman: (1) identifikasi nilai $J_s$ pada suhu kerja maksimum (terutama kritis bagi ferit yang $J_s$-nya turun tajam mendekati $T_C$); (2) tentukan margin operasi di bawah titik lutut (misalnya $1{,}6\text{–}1{,}75\,\mathrm{T}$ untuk GOES dan $0{,}25\text{–}0{,}35\,\mathrm{T}$ untuk ferit daya); (3) periksa kenaikan $H_m$ bila tegangan primer naik $+10\%$ (Bozorth, 1993).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja silikon memiliki $J_s = 2{,}00\,\mathrm{T}$. Jika tegangan naik hingga memaksa $B_m$ melonjak dari $1{,}60\,\mathrm{T}$ ($H \approx 45\,\mathrm{A/m}$) ke $1{,}85\,\mathrm{T}$ ($H \approx 180\,\mathrm{A/m}$), arus magnetisasi melonjak $4$ kali lipat meskipun fluks hanya naik $15{,}6\%$. Latihan: Hitung rapat fluks $B$ saat baja tersebut benar-benar jenuh pada $H = 80\,000\,\mathrm{A/m}$. Jawaban: $B = 2{,}00 + 4\pi\times 10^{-7}\times 80\,000 = 2{,}10\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan saturasi dinamis transien hubung singkat secara penuh dalam domain waktu SPICE.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar batas validitas persamaan Steinmetz pada Bab 5 dan batas termal ferit pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fluks puncak transformator tidak bisa melampaui $B_s$; sesungguhnya $B$ tetap dapat melampaui $J_s$ karena suku $\mu_0 H$, dengan harga arus eksitasi sangat besar.</p>
  </details>
  <details>
  <summary><h3>D. Loop Minor, Simetri Siklis, dan Kondisi Aklimatisasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis loop yang tidak mencapai saturasi serta prosedur kondisioning magnetik sebelum pengambilan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa loop minor tidak simetris dapat bergeser (reptation) dan bagaimana mencapai kondisi stabil simetris sebelum pengukuran rugi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan geometris loop minor simetris (pusat di asal) dan asimetris (dengan bias DC)</li>
    <li>Fenomena akomodasi (accommodation/reptation) pada siklus awal</li>
    <li>Prosedur demagnetisasi AC menurun sebelum pengujian loop baru</li>
    <li>Ketergantungan luas loop minor terhadap riwayat magnetisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop mayor $(H_m \ge H_s)$, loop minor simetris $(H_m &lt; H_s)$, dan loop bias $(H = H_{\mathrm{DC}} + H_{\mathrm{AC}}\sin\omega t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyiapkan sampel agar loop minor stabil (Fiorillo, 2004): (1) terapkan medan AC awal di atas saturasi lalu turunkan amplitudonya secara halus menuju nol; (2) naikkan amplitudo ke titik uji $B_m$ yang diinginkan; (3) biarkan minimal 5–10 siklus berlangsung sebelum merekam satu periode penuh untuk integrasi luas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran loop minor baja silikon pada $B_m = 1{,}0\,\mathrm{T}$ yang langsung diambil pada siklus pertama setelah saturasi dapat memiliki deviasi luas loop hingga $5\text{–}10\%$ dibanding siklus ke-20 yang telah terakomodasi. Latihan: Mengapa titik awal dan titik akhir satu periode loop tertutup harus bertemu dengan selisih $&lt; 0{,}5\%$? Jawaban: Agar integral $\oint H\,dB$ tidak tercemar energi simpan residu non-siklis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kuantitatif loop minor dengan bias DC dibahas secara mendalam pada Bab 6 (Preisach) dan Bab 14 (bias DC).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat eksperimen wajib pada metode rangka Epstein dan toroid di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data dari siklus pertama tak terakomodasi ke dalam kurva katalog rugi inti tanpa demagnetisasi awal.</p>
  </details>
  <details>
  <summary><h3>E. Anisotropi Arah Penggulungan pada Loop B–H</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana arah eksitasi terhadap arah giling (RD vs TD) mengubah bentuk loop pada baja listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kurva B–H pada arah giling ($0^\circ$) dan arah melintang ($90^\circ$) serta menjelaskan efeknya terhadap rugi sudut transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tajam loop persegi GOES pada RD dibanding loop miring berkoersivitas tinggi pada TD</li>
    <li>Mengapa NGOES dirancang mendekati isotropik untuk mesin berputar</li>
    <li>Efek fluks berputar (rotational magnetization) di sambungan T (T-joint) inti tiga fasa</li>
    <li>Dampak kesalahan orientasi potongan laminasi sebesar $5^\circ\text{–}10^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah giling (<em>rolling direction</em>, RD, $\theta=0^\circ$), arah melintang (<em>transverse direction</em>, TD, $\theta=90^\circ$), dan sudut penyimpangan potong $\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi anisotropi (IEC 60404-2): (1) siapkan dua set strip uji—sejajar RD dan sejajar TD; (2) ukur rugi spesifik $P_{\mathrm{RD}}$ dan $P_{\mathrm{TD}}$ pada $B_m$ yang sama; (3) hitung rasio anisotropi $r_P = P_{\mathrm{TD}} / P_{\mathrm{RD}}$. Pada GOES, $r_P$ dapat melebihi $3\text{–}4$, sedangkan pada NGOES idealnya mendekati $1{,}0\text{–}1{,}2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu baja GOES memiliki $P_{\mathrm{RD}} = 0{,}85\,\mathrm{W/kg}$ dan $P_{\mathrm{TD}} = 3{,}10\,\mathrm{W/kg}$ pada $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$. Maka rasio anisotropinya $r_P = 3{,}10/0{,}85 = 3{,}65$. Latihan: Jika $10\%$ massa inti berada di area sudut yang terinduksi melintang dengan $P_{\mathrm{TD}} = 3{,}10\,\mathrm{W/kg}$ dan $90\%$ sejajar RD, hitung rugi spesifik rata-rata massa. Jawaban: $0{,}90(0{,}85) + 0{,}10(3{,}10) = 1{,}075\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan energi anisotropi magnetokristalin kubik $K_1$ dan tekstur Goss $\{110\}\langle 001\rangle$ secara kristalografi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penting untuk Bab 11 (perbandingan GOES vs NGOES) dan sambungan <em>step-lap</em>. Sumber: Bozorth (1993); IEC 60404-8-7:2020.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai rugi RD katalog GOES untuk seluruh massa inti tanpa faktor tambahan (<em>building factor</em>) akibat belokan fluks di sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hukum Warburg dan Geometri Energi Loop Histeresis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara makroskopis bahwa luas loop B–H sama dengan rapat energi yang terbuang per siklus serta memaparkan metode integrasi numerik yang akurat.</p>
  <details>
  <summary><h3>A. Penurunan Makroskopis Hukum Warburg dari Teorema Poynting</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa rapat daya yang masuk ke inti magnetik berintegrasi menjadi luas tertutup loop $B$–$H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $w_h = \oint H\,dB$ dari daya listrik input $p(t) = v(t)i(t)$ pada belitan inti tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya sesaat yang disuplai ke lilitan ideal $p(t) = N i \frac{d\Phi}{dt}$</li>
    <li>Substitusi $H = Ni/l_e$ dan $\Phi = B A_e$ menghasilkan rapat daya $H \frac{dB}{dt}$</li>
    <li>Interpretasi dua sisi: $\oint H\,dB = -\oint B\,dH$</li>
    <li>Kesetaraan numerik antara satuan $\mathrm{A/m \times T}$ dengan $\mathrm{J/m^3}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat energi per siklus $w_h = \oint H\,dB$ ($\mathrm{J/m^3}$), volume inti $V_e = A_e l_e$ ($\mathrm{m^3}$), massa jenis $\rho$ ($\mathrm{kg/m^3}$), dan energi per massa $w_{h,m} = w_h/\rho$ ($\mathrm{J/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Derivasi ringkas: (1) mulai dari $p(t) = e(t)i(t) = \left(N A_e \frac{dB}{dt}\right)\left(\frac{H l_e}{N}\right) = V_e H \frac{dB}{dt}$; (2) bagi dengan volume $V_e$ dan integrasikan satu periode $T$: $w_h = \int_0^T H \frac{dB}{dt}\,dt = \oint H\,dB$; (3) kalikan dengan frekuensi $f$ untuk memperoleh rapat daya rata-rata $P_h = f \oint H\,dB$ ($\mathrm{W/m^3}$) (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu loop kuasi-statik ($f=0{,}1\,\mathrm{Hz}$) memiliki luas $w_h = 240\,\mathrm{J/m^3}$ pada bahan bermassa jenis $\rho = 7650\,\mathrm{kg/m^3}$. Bila dioperasikan pada $50\,\mathrm{Hz}$ (asumsi rugi histeresis murni), rapat daya volumetriknya $P_h = 50 \times 240 = 12\,000\,\mathrm{W/m^3}$, atau $P_{h,m} = 12\,000/7650 = 1{,}57\,\mathrm{W/kg}$. Latihan: Hitung $P_{h,m}$ pada $60\,\mathrm{Hz}$. Jawaban: $1{,}57 \times (60/50) = 1{,}88\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim kuasi-statik agar arus eddy tidak ikut memperluas area loop yang diukur.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis Bab 5 (Steinmetz) dan pengukuran wattmeter/integrator Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda negatif pada $-\oint B\,dH$ berarti energi dihasilkan oleh inti; keduanya bernilai positif untuk lintasan berlawanan arah jarum jam pada bidang $(H,B)$.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Luas Loop terhadap Daya Rugi per Kilogram</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan luas loop $w_h$ langsung ke satuan industri $\mathrm{W/kg}$ menggunakan densitas material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi data grafik $B$–$H$ menjadi angka rugi spesifik $\mathrm{W/kg}$ dan sebaliknya untuk berbagai jenis inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan massa jenis baja silikon ($7650\,\mathrm{kg/m^3}$), ferit MnZn ($4800\,\mathrm{kg/m^3}$), dan paduan amorf ($7180\,\mathrm{kg/m^3}$)</li>
    <li>Konversi antara $\mathrm{mW/cm^3}$ (katalog ferit) dan $\mathrm{W/kg}$ (katalog baja listrik)</li>
    <li>Pengaruh suhu dan toleransi kerapatan curah pada ferit sinter</li>
    <li>Perbandingan volume versus massa inti pada aplikasi kedirgantaraan vs gardu induk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa jenis $\rho$ ($\mathrm{kg/m^3}$), rapat daya volumetrik $P_v$ ($\mathrm{W/m^3}$ atau $\mathrm{mW/cm^3}$), dan rugi spesifik massa $P_m = P_v / \rho$ ($\mathrm{W/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus praktis konversi satuan: $1\,\mathrm{mW/cm^3} = 1000\,\mathrm{W/m^3}$. Oleh karena itu, $P_m\,[\mathrm{W/kg}] = \frac{1000 \times P_v\,[\mathrm{mW/cm^3}]}{\rho\,[\mathrm{kg/m^3}]}$. Langkah pemeriksaan: (1) pastikan apakah katalog menyajikan $P_v$ dalam $\mathrm{kW/m^3}$ atau $\mathrm{mW/cm^3}$ (keduanya identik secara angka); (2) bagi dengan massa jenis bahan (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembar data ferit MnZn mencantumkan rugi inti $P_v = 300\,\mathrm{mW/cm^3}$ ($= 300\,\mathrm{kW/m^3}$) pada $100\,\mathrm{kHz}, 0{,}2\,\mathrm{T}$. Dengan $\rho = 4800\,\mathrm{kg/m^3}$, rugi spesifik massanya $P_m = 300\,000 / 4800 = 62{,}5\,\mathrm{W/kg}$. Latihan: Jika baja silikon memiliki $P_m = 0{,}90\,\mathrm{W/kg}$ dan $\rho = 7650\,\mathrm{kg/m^3}$, berapakah $P_v$ dalam $\mathrm{mW/cm^3}$? Jawaban: $(0{,}90 \times 7650)/1000 = 6{,}89\,\mathrm{mW/cm^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi volumetrik kawat tembaga atau bobin isolator transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konversi lintas satuan yang dipakai ekstensif pada Bab 12, 13, dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka $\mathrm{mW/cm^3}$ ferit secara langsung dengan angka $\mathrm{W/kg}$ baja silikon tanpa menyamakan basis volume atau massa.</p>
  </details>
  <details>
  <summary><h3>C. Metode Integrasi Numerik Loop B–H (Trapesium &amp; Simpson)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas loop diskret dari pasangan data pencacah digital $(H_k, B_k)$ dengan galat numerik terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium tertutup (<em>shoelace formula</em>) untuk menghitung luas loop histeresis dari tabel data eksperimen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi aturan trapesium siklis untuk $N$ titik sampel dalam satu periode</li>
    <li>Kebutuhan kepadatan sampling lebih tinggi di dekat lutut saturasi ($dB/dH$ berubah cepat)</li>
    <li>Dampak pergeseran fasa (phase skew) antara kanal arus dan tegangan</li>
    <li>Filter lolos rendah untuk meredam derau tinggi tanpa membulatkan sudut loop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik diskret $(H_k, B_k)$ untuk $k = 0, 1, \dots, N-1$ dengan $(H_N, B_N) = (H_0, B_0)$, dan luas loop $w_h = \frac{1}{2}\left|\sum_{k=0}^{N-1} (H_k + H_{k+1})(B_{k+1} - B_k)\right|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan numerik: (1) pastikan urutan titik berlanjut penuh satu siklus tertutup tanpa loncatan balik; (2) terapkan rumus trapesium siklis di atas; (3) periksa konvergensi dengan menghitung ulang menggunakan setengah jumlah titik (selisih harus $&lt; 1\%$); (4) verifikasi sensitivitas terhadap galat fasa $\Delta\phi$ pada kanal arus-tegangan (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi ideal disampling pada 4 titik sudut: $(-20, -1{,}5)$, $(20, -1{,}5)$, $(20, 1{,}5)$, $(-20, 1{,}5)$ (satuan $\mathrm{A/m}$ dan $\mathrm{T}$). Jumlah suku: $0 + (40)(3{,}0) + 0 + (-40)(-3{,}0) = 240$. Maka $w_h = \frac{1}{2}(240) = 120\,\mathrm{J/m^3}$, sesuai $40\,\mathrm{A/m} \times 3{,}0\,\mathrm{T}$. Latihan: Untuk loop genjang $(-10,-1), (30,-1), (10,1), (-30,1)$, hitung luasnya. Jawaban: $\frac{1}{2}|0 + 40(2) + 0 + (-40)(-2)| = 80\,\mathrm{J/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani integrasi pasca-akuisisi data diskret; perancangan filter analog atau ADC osiloskop tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada pengolahan data rangka Epstein dan toroid di Bab 15. Sumber: Cullity &amp; Graham (2009); Fiorillo (2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>phase skew</em> antar-probe; pada faktor daya magnetik sangat rendah (bahan berrugi ultra-kecil), selisih fasa $0{,}2^\circ$ saja dapat menghasilkan galat luas loop puluhan persen.</p>
  </details>
  <details>
  <summary><h3>D. Energi Tersimpan Reversibel versus Energi Terbuang Irreversibel</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan bagian energi yang dikembalikan ke sumber listrik (reaktif) dari energi yang hilang sebagai panas (aktif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi maksimum yang tersimpan lalu kembali ke sumber versus energi terbuang dalam seperempat siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran daerah di antara cabang naik kurva dan sumbu $B$ ($\int_0^{B_m} H_{\mathrm{naik}}\,dB$)</li>
    <li>Energi yang dikembalikan ke jaringan saat $B$ turun dari $B_m$ ke $B_r$</li>
    <li>Hubungan antara faktor daya magnetisasi tanpa beban dengan rasio energi rugi terhadap energi reaktif</li>
    <li>Makna fisis rasio $\tan\delta_m$ pada bahan magnetik lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi input seperempat siklus $w_{\mathrm{in}} = \int_0^{B_m} H\,dB$ ($\mathrm{J/m^3}$), energi kembali $w_{\mathrm{out}} = \int_{B_m}^{B_r} H\,dB &lt; 0$, dan sudut rugi magnetik $\delta_m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis neraca energi satu siklus (Jiles, 2015): (1) integrasikan kurva naik dari titik potong $H=0$ (bawah) ke puncak $B_m$ untuk memperoleh energi masuk; (2) integrasikan kurva turun dari $B_m$ ke $B_r$ untuk energi yang dikembalikan; (3) selisih bersih keduanya untuk satu siklus simetris tepat sama dengan $w_h$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti linear ideal tanpa rugi memiliki $B_m = 1{,}0\,\mathrm{T}$ dan $H_m = 100\,\mathrm{A/m}$, sehingga energi tersimpan maksimum $w_{\mathrm{in}} = \frac{1}{2} B_m H_m = 50\,\mathrm{J/m^3}$ dan seluruhnya kembali ($w_h = 0$). Jika ada loop sempit dengan $w_h = 20\,\mathrm{J/m^3}$ per siklus penuh ($5\,\mathrm{J/m^3}$ per seperempat siklus), hanya sekitar $10\%$ energi puncak yang terdisipasi tiap kuartal siklus. Latihan: Jika $w_{\mathrm{in}} = 80\,\mathrm{J/m^3}$ dan $w_{\mathrm{kembali}} = 65\,\mathrm{J/m^3}$ per kuartal siklus, hitung $w_h$ satu siklus penuh. Jawaban: $4 \times (80 - 65) = 60\,\mathrm{J/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan sudut rugi $\delta_m$ hanya presisi saat gelombang $B(t)$ dan $H(t)$ mendekati sinusoidal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung konseptual antara sifat magnetik dengan rugi sudut $\tan\delta$ dielektrik pada Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan energi magnetik puncak $\frac{1}{2}B_m H_m$ dengan rugi energi satu siklus; pada inti transformator yang baik, energi rugi jauh lebih kecil dari energi reaktif yang bolak-balik.</p>
  </details>
  <details>
  <summary><h3>E. Luas Loop Dinamis versus Luas Loop Kuasi-Statik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana arus eddy dan gerak dinding domain berkecepatan tinggi melebarkan loop $B$–$H$ seiring kenaikan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen area statis ($w_h$) dari perluasan area dinamis ($w_d$) dengan membandingkan loop pada dua frekuensi berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisis penggembungan loop pada frekuensi tinggi (keterlambatan fasa akibat arus eddy)</li>
    <li>Perbedaan bentuk loop lancip kuasi-statik vs loop oval dinamis</li>
    <li>Metode ekstrapolasi ke $f \to 0$ untuk memisahkan rugi histeresis murni</li>
    <li>Hubungan langsung antara luas loop dinamis total dengan bacaan wattmeter AC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas loop total pada frekuensi $f$: $w_{\mathrm{tot}}(f) = \oint H_{\mathrm{tot}}(t)\,dB = w_h + w_d(f)$, dengan $w_d(f) \to 0$ ketika $f \to 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemisahan eksperimental: (1) rekam loop $(H, B)$ pada $B_m$ tetap di frekuensi sangat rendah ($f_0 \le 1\,\mathrm{Hz}$) untuk memperoleh $w_h$; (2) ulangi pada frekuensi kerja $f_1$ (misalnya $50\,\mathrm{Hz}$ dan $400\,\mathrm{Hz}$); (3) hitung komponen dinamis $w_d(f_1) = w_{\mathrm{tot}}(f_1) - w_h$ (Bertotti, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja silikon $0{,}35\,\mathrm{mm}$ dengan $B_m = 1{,}5\,\mathrm{T}$, luas loop pada $0{,}5\,\mathrm{Hz}$ adalah $w_h = 120\,\mathrm{J/m^3}$. Pada $50\,\mathrm{Hz}$, luas loop naik menjadi $210\,\mathrm{J/m^3}$. Artinya, pada $50\,\mathrm{Hz}$, rugi histeresis statis menyumbang $120/210 = 57{,}1\%$ dan rugi dinamis menyumbang $90/210 = 42{,}9\%$. Latihan: Hitung daya rugi total volumetrik pada $50\,\mathrm{Hz}$. Jawaban: $50 \times 210 = 10\,500\,\mathrm{W/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan profil spasial medan di dalam ketebalan pelat; rinciannya dibahas pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori Bertotti pada Bab 9 dan kalibrasi wattmeter pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan luas loop yang diukur pada $50\,\mathrm{Hz}$ sebagai "energi histeresis murni", padahal sudah memuat kontribusi arus eddy dan rugi ekses.</p>
  </details>
  <details>
  <summary><h3>F. Estimasi Cepat Bentuk Loop Berbasis Faktor Bentuk</h3></summary>
  <p><strong>Catatan:</strong> Memberikan teknik aproksimasi cepat energi loop tanpa integrasi titik-demi-titik untuk pemeriksaan kewajaran data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan $w_h$ dari parameter ringkas katalog ($H_c, B_m$, dan faktor bentuk loop $k_f$) serta mendeteksi anomali grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi ideal: $w_h = 4 H_c B_m$ ($k_f = 1{,}0$)</li>
    <li>Elips sinusoidal: $w_h = \pi H_c B_m$ ($k_f \approx 0{,}785$)</li>
    <li>Loop miring tipikal baja listrik/ferit: $k_f \approx 0{,}60\text{–}0{,}85$</li>
    <li>Penggunaan batas atas $4 H_c B_m$ sebagai uji kewajaran numerik (sanity check)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor bentuk loop $k_f = \frac{w_h}{4 H_c B_m}$, dengan batas fisik untuk loop konveks cembung umum $k_f \le 1{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji kewajaran data: (1) baca $H_c$ dan $B_m$ dari grafik; (2) hitung kotak pembatas maksimum $w_{\max} = 4 H_c B_m$; (3) bandingkan dengan hasil integrasi numerik $w_h$; (4) bila $w_h &gt; 4 H_c B_m$ secara signifikan (selain sedikit efek bahu luar), curigai kesalahan skala sumbu atau <em>phase skew</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop baja silikon menunjukkan $H_c = 20\,\mathrm{A/m}$ dan $B_m = 1{,}5\,\mathrm{T}$. Kotak pembatasnya $4 \times 20 \times 1{,}5 = 120\,\mathrm{J/m^3}$. Jika hasil integrasi numerik memberi $w_h = 90\,\mathrm{J/m^3}$, faktor bentuknya $k_f = 90/120 = 0{,}75$ (wajar). Latihan: Bila program integrasi melaporkan $w_h = 310\,\mathrm{J/m^3}$ untuk parameter yang sama, apa kesimpulannya? Jawaban: $k_f = 2{,}58 &gt; 1$, menandakan kesalahan faktor skala satuan atau pergeseran fasa parah.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini murni untuk estimasi awal dan audit kewajaran, bukan pengganti integrasi presisi atau pengukuran standar.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu verifikasi hasil simulasi Jiles–Atherton pada Bab 6 dan pengolahan data laboratorium Bab 15. Sumber: Fiorillo (2004); Cullity &amp; Graham (2009).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus elips $\pi H_c B_m$ untuk material sangat persegi seperti paduan nanokristalin yang lebih dekat ke $4 H_c B_m$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rugi Histeresis Empiris dan Persamaan Steinmetz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hukum empiris Steinmetz (1892) dan variannya untuk eksitasi sinusoidal, cara ekstraksi parameter dari katalog, serta batas validitasnya.</p>
  <details>
  <summary><h3>A. Hukum Histeresis Klasik Steinmetz (1892)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan persamaan empiris orisinal Steinmetz untuk energi histeresis per siklus sebagai fungsi daya dari $B_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan hukum Steinmetz klasik untuk memprediksi rugi histeresis saat rapat fluks puncak berubah pada frekuensi tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konteks eksperimen Charles P. Steinmetz (1892) pada lembaran besi lunak</li>
    <li>Eksponen klasik $\eta_S \approx 1{,}6$ untuk rentang induksi menengah ($0{,}2\text{–}1{,}2\,\mathrm{T}$)</li>
    <li>Mengapa eksponen $\eta_S$ tidak universal dan dapat naik menjadi $2{,}0\text{–}2{,}5$ di dekat saturasi</li>
    <li>Perbedaan bentuk per siklus ($w_h$) dan bentuk daya ($P_h = f w_h$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien histeresis Steinmetz $\eta_h$ (atau $k_h$), eksponen Steinmetz $n$ (klasik $n \approx 1{,}6$), rapat fluks puncak $B_m$ ($\mathrm{T}$), dan $w_h = \eta_h B_m^n$ ($\mathrm{J/m^3}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formulasi asli dalam satuan SI: $P_h = k_h f B_m^n$ (Steinmetz, 1892). Langkah perbandingan dua kondisi operasi pada frekuensi dan material sama: (1) tulis rasio $P_{h,2}/P_{h,1} = (B_{m,2}/B_{m,1})^n$; (2) pastikan kedua titik berada dalam rentang fluks linier pada skala log-log; (3) hindari ekstrapolasi jauh melampaui lutut saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan eksponen klasik $n = 1{,}6$, jika $B_m$ diturunkan dari $1{,}20\,\mathrm{T}$ ke $0{,}90\,\mathrm{T}$ (turun $25\%$), maka rugi histeresis menjadi $(0{,}90/1{,}20)^{1{,}6} = 0{,}631$ kali lipat (turun $36{,}9\%$). Latihan: Hitung faktor penurunan rugi histeresis jika $B_m$ diturunkan dari $1{,}0\,\mathrm{T}$ ke $0{,}5\,\mathrm{T}$ dengan $n = 1{,}6$. Jawaban: $0{,}5^{1{,}6} = 0{,}330$ (turun $67{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk komponen histeresis kuasi-statik pada eksitasi sinusoidal simetris tanpa bias DC.</p>
  <h4>Keterkaitan</h4>
  <p>Berakar dari hukum Warburg (Bab 4) dan diperluas menjadi persamaan Steinmetz gabungan di Subbab 5B. Sumber: Steinmetz (1892), doi:10.1109/T-AIEE.1892.5570437; Bertotti (1988).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan eksponen $n = 1{,}6$ untuk ferit daya frekuensi tinggi atau baja silikon di $1{,}8\,\mathrm{T}$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Steinmetz Empiris Lengkap (SE) untuk Rugi Inti Total</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum Steinmetz menjadi bentuk dua pangkat $P_v = C_m f^{\alpha} B_m^{\beta}$ yang umum dicantumkan di katalog ferit dan inti daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rapat daya rugi inti total menggunakan parameter $(C_m, \alpha, \beta)$ serta memverifikasi rentang validitas katalog.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik rentang tipikal $\alpha \in [1{,}0, 2{,}0]$ (antara dominansi histeresis dan eddy)</li>
    <li>Rentang tipikal $\beta \in [1{,}8, 3{,}0]$ untuk ferit MnZn maupun baja silikon</li>
    <li>Keterbatasan bahwa satu pasang $(\alpha, \beta)$ hanya akurat pada jendela frekuensi dan suhu tertentu</li>
    <li>Mengapa $P_v$ pada SE harus selalu menyertakan rentang uji (misal $20\text{–}200\,\mathrm{kHz}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi volumetrik $P_v = C_m f^{\alpha} B_m^{\beta}$ ($\mathrm{W/m^3}$ atau $\mathrm{mW/cm^3}$), konstanta empiris $C_m$, eksponen frekuensi $\alpha$, dan eksponen fluks $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi katalog: (1) periksa satuan basis $C_m$ (sering memakai $f$ dalam $\mathrm{kHz}$ dan $B_m$ dalam $\mathrm{mT}$ atau $\mathrm{T}$); (2) samakan seluruh satuan input dengan basis pencocokan $C_m$; (3) hitung $P_v$; (4) konversi ke $\mathrm{W/kg}$ bila diperlukan (Venkatachalam et al., 2002).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu ferit MnZn memiliki parameter katalog $C_m = 3{,}2 \times 10^{-3}$ (untuk $P_v$ dalam $\mathrm{mW/cm^3}$, $f$ dalam $\mathrm{kHz}$, $B_m$ dalam $\mathrm{mT}$), $\alpha = 1{,}46$, $\beta = 2{,}75$. Pada $f = 100\,\mathrm{kHz}$ dan $B_m = 100\,\mathrm{mT}$ ($0{,}10\,\mathrm{T}$), $P_v = 3{,}2\times 10^{-3} \times 100^{1{,}46} \times 100^{2{,}75} = 3{,}2\times 10^{-3} \times 831{,}8 \times 316\,228 \approx 842\,\mathrm{mW/cm^3}$ — catatan: periksa selalu skala $C_m$ katalog! Pada $C_m = 3{,}2 \times 10^{-4}$ dengan skala sama, nilainya $84{,}2\,\mathrm{mW/cm^3}$. Latihan: Untuk $C_m = 1{,}0 \times 10^{-5}$ ($\mathrm{W/m^3}$ dengan $f$ dalam $\mathrm{Hz}$, $B_m$ dalam $\mathrm{T}$), $\alpha = 1{,}5$, $\beta = 2{,}5$, hitung $P_v$ pada $f = 10^4\,\mathrm{Hz}$ dan $B_m = 0{,}2\,\mathrm{T}$. Jawaban: $10^{-5} \times 10^6 \times 0{,}01789 = 0{,}179\,\mathrm{W/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat untuk gelombang kotak PWM, segitiga tak simetris, atau inti dengan bias DC besar (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Parameter $(C_m, \alpha, \beta)$ menjadi masukan langsung metode iGSE di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $f$ dalam $\mathrm{Hz}$ ke rumus katalog yang menuntut $f$ dalam $\mathrm{kHz}$, yang memicu galat faktor ribuan hingga jutaan kali.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Parameter $(C_m, \alpha, \beta)$ dengan Regresi Log-Log</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan parameter Steinmetz secara numerik dari sekumpulan titik data pengukuran rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melinierkan persamaan Steinmetz menggunakan logaritma dan mengekstraksi parameter dengan kuadrat terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi linier $\ln P_v = \ln C_m + \alpha \ln f + \beta \ln B_m$</li>
    <li>Minimal tiga titik uji non-kolinear untuk menyelesaikan 3 parameter tak diketahui</li>
    <li>Evaluasi residu relatif agar galat prediksi $&lt; 5\%$ pada rentang kerja</li>
    <li>Peringatan terhadap <em>overfitting</em> saat titik uji sangat sempit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel transformasi $y = \ln P_v$, $x_1 = \ln f$, $x_2 = \ln B_m$, parameter regresi $b_0 = \ln C_m$, $b_1 = \alpha$, $b_2 = \beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ekstraksi manual 3 titik: (1) pilih dua titik pada $B_m$ tetap ($f_1, f_2$) untuk memperoleh $\alpha = \frac{\ln(P_2/P_1)}{\ln(f_2/f_1)}$; (2) pilih dua titik pada $f$ tetap ($B_1, B_2$) untuk memperoleh $\beta = \frac{\ln(P_3/P_1)}{\ln(B_2/B_1)}$; (3) hitung $C_m = P_1 / (f_1^{\alpha} B_1^{\beta})$; (4) uji terhadap titik keempat untuk validasi silang (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data uji memberi titik 1: $(50\,\mathrm{Hz}, 1{,}0\,\mathrm{T}, 0{,}60\,\mathrm{W/kg})$, titik 2: $(100\,\mathrm{Hz}, 1{,}0\,\mathrm{T}, 1{,}45\,\mathrm{W/kg})$, titik 3: $(50\,\mathrm{Hz}, 1{,}5\,\mathrm{T}, 1{,}30\,\mathrm{W/kg})$. Maka $\alpha = \ln(1{,}45/0{,}60)/\ln(2) = 1{,}273$ dan $\beta = \ln(1{,}30/0{,}60)/\ln(1{,}5) = 1{,}907$. Latihan: Tentukan nilai $C_m$ (basis $\mathrm{Hz}, \mathrm{T}, \mathrm{W/kg}$). Jawaban: $C_m = 0{,}60 / (50^{1{,}273} \times 1^{1{,}907}) = 4{,}12 \times 10^{-3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi log-log meminimalkan galat relatif, bukan galat absolut; bobot titik rugi kecil sama besar dengan titik rugi besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat praktis saat mengolah data uji laboratorium dari Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstraksi $\alpha$ dan $\beta$ hanya dari dua titik data atau saat suhu inti berubah antar-pengukuran.</p>
  </details>
  <details>
  <summary><h3>D. Batas Validitas pada Induksi Tinggi dan Rentang Frekuensi Lebar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi di mana persamaan Steinmetz standar gagal memprediksi rugi inti dengan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala penyimpangan kurva Steinmetz di daerah lutut saturasi maupun di rezim <em>skin effect</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan tajam eksponen $\beta$ lokal ketika $B_m$ mendekati lutut baja silikon ($&gt; 1{,}6\,\mathrm{T}$)</li>
    <li>Kenaikan bertahap $\alpha$ menuju $2{,}0$ saat rugi arus eddy mulai mendominasi pada frekuensi tinggi</li>
    <li>Ketidakmampuan SE standar menangani gelombang non-sinusoidal dan harmonik</li>
    <li>Kebutuhan beralih ke pemisahan Bertotti (Bab 9) atau iGSE (Bab 14)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif prediksi $\varepsilon = \frac{P_{\mathrm{pred}} - P_{\mathrm{ukur}}}{P_{\mathrm{ukur}}} \times 100\%$ dan batas toleransi rekayasa umum $\pm 5\%$ hingga $\pm 10\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit validitas SE: (1) periksa rentang $f$ dan $B_m$ dari grafik log-log; (2) bila kemiringan $\ln P_v$ vs $\ln B_m$ melengkung ke atas di dekat saturasi, pecah menjadi dua segmen atau tambahkan suku polinomial; (3) bila rasio frekuensi kerja $f_{\max}/f_{\min} &gt; 10$, gunakan model tiga suku Bertotti (Bertotti, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekstrapolasi parameter baja silikon yang diekstraksi pada $0{,}5\text{–}1{,}2\,\mathrm{T}$ ($\beta = 1{,}8$) ke titik $1{,}7\,\mathrm{T}$ dapat menghasilkan prediksi $1{,}9\,\mathrm{W/kg}$, padahal pengukuran menunjukkan $2{,}5\,\mathrm{W/kg}$ (galat $-24\%$). Latihan: Hitung galat relatif bila $P_{\mathrm{pred}} = 1{,}80\,\mathrm{W/kg}$ dan $P_{\mathrm{ukur}} = 2{,}00\,\mathrm{W/kg}$. Jawaban: $(1{,}80-2{,}00)/2{,}00 \times 100\% = -10{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan modifikasi iGSE/MSE; topik tersebut difokuskan penuh pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan logis mengapa Bab 6–9 mempelajari model fisik (Jiles–Atherton, eddy, Bertotti).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu set parameter Steinmetz untuk memprediksi rugi inti dari $50\,\mathrm{Hz}$ sampai $50\,\mathrm{kHz}$ sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Ketergantungan Suhu pada Rugi Histeresis dan Koefisien Steinmetz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kurva rugi inti terhadap suhu berbeda antara logam feromagnetik dan ferit keramik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan faktor suhu pada estimasi rugi inti serta mengenali titik rugi minimum khas ferit MnZn.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan stabil rugi histeresis baja silikon seiring naiknya suhu akibat turunnya anisotropi</li>
    <li>Perilaku kurva U (minimum rugi di $80\text{–}100^\circ\mathrm{C}$) pada ferit daya MnZn</li>
    <li>Risiko <em>thermal runaway</em> jika inti ferit beroperasi di sebelah kanan titik minimum rugi</li>
    <li>Koreksi polinomial suhu sederhana pada persamaan Steinmetz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu operasi $T$ ($^\circ\mathrm{C}$), faktor koreksi suhu $c_T(T) = c_0 - c_1 T + c_2 T^2$, dan suhu minimum rugi $T_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi suhu kerja: (1) pastikan apakah kurva katalog dinyatakan pada $25^\circ\mathrm{C}$ atau $100^\circ\mathrm{C}$; (2) evaluasi $P_v(T) = P_v(T_{\mathrm{ref}}) \cdot \frac{c_T(T)}{c_T(T_{\mathrm{ref}})}$; (3) periksa apakah gradien $dP_v/dT &gt; 0$ pada suhu kerja untuk mencegah umpan balik termal tak stabil (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ferit MnZn memiliki rugi $450\,\mathrm{mW/cm^3}$ pada $25^\circ\mathrm{C}$, turun menjadi titik minimum $300\,\mathrm{mW/cm^3}$ pada $100^\circ\mathrm{C}$, lalu naik lagi ke $360\,\mathrm{mW/cm^3}$ pada $120^\circ\mathrm{C}$. Operasi ideal berada di sekitar $80\text{–}100^\circ\mathrm{C}$ untuk rugi terendah sekaligus margin aman sebelum <em>runaway</em>. Latihan: Hitung persentase kenaikan rugi jika suhu ferit tersebut naik dari $100^\circ\mathrm{C}$ ke $120^\circ\mathrm{C}$. Jawaban: $(360-300)/300 \times 100\% = +20{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung keseimbangan perpindahan panas konveksi dan radiasi wadah; dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat wajib saat membandingkan spesifikasi ferit pada Bab 12 dan uji termal Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain transformator switching memakai angka rugi ferit pada $100^\circ\mathrm{C}$ tetapi melupakan bahwa saat penyalaan dingin ($25^\circ\mathrm{C}$) rugi awalnya jauh lebih tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Model Histeresis Fenomenologis: Preisach dan Jiles–Atherton</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan dua kerangka matematis paling berpengaruh untuk merekonstruksi lintasan loop histeresis mayor dan minor secara kuantitatif.</p>
  <details>
  <summary><h3>A. Operator Histeron dan Kerangka Dasar Model Preisach (1935)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan unit dasar sakelar magnetik dua keadaan (<em>hysteron</em>) yang menjadi penyusun model Preisach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja operator $\hat{\gamma}_{\alpha\beta}[H(t)]$ dan menuliskannya dalam bentuk integral segitiga Preisach.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi histeron persegi dengan ambang turun $\alpha$ dan ambang naik $\beta$ ($\alpha \le \beta$)</li>
    <li>Superposisi berbobot menggunakan fungsi kerapatan distribusi $\mu(\alpha, \beta)$</li>
    <li>Interpretasi geometris bidang Preisach dan garis batas (<em>staircase line</em>) memori</li>
    <li>Perbedaan loop mayor dan loop minor sebagai bentuk potongan geometri segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator histeron $\hat{\gamma}_{\alpha\beta} \in \{-1, +1\}$, ambang batas $\alpha, \beta$ ($\mathrm{A/m}$), distribusi Preisach $\mu(\alpha, \beta)$, dan magnetisasi $M(t) = \iint_{\beta \ge \alpha} \mu(\alpha, \beta)\,\hat{\gamma}_{\alpha\beta}[H(t)]\,d\alpha\,d\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi grafis sederhana (Preisach, 1935): (1) gambarkan segitiga Preisach di bidang $(\alpha, \beta)$ dengan batas $-H_s \le \alpha \le \beta \le H_s$; (2) gerak naik $H(t)$ menggeser garis horizontal ke atas sehingga area di bawahnya bernilai $+1$; (3) gerak turun $H(t)$ menggeser garis vertikal ke kiri sehingga area di kanannya bernilai $-1$; (4) selisih integral area positif dan negatif memberi $M(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan distribusi $\mu(\alpha,\beta)$ konstan dengan nilai $c$ pada persegi kecil $\alpha \in [-20, 0]$ dan $\beta \in [0, 20]$ (luas segitiga valid di $\beta \ge \alpha$ adalah $200\,\mathrm{(A/m)^2}$ ditambah area kotak $= 400$—untuk persegi di kuadran II semua titik memenuhi $\beta \ge \alpha$ sehingga luas total $400\,\mathrm{(A/m)^2}$). Saat seluruh histeron berubah dari $-1$ ke $+1$, perubahan magnetisasi adalah $\Delta M = 2 c \times 400 = 800 c$. Latihan: Jika $c = 1000\,\mathrm{m/(A\cdot m^2)}$ (sehingga $c$ memberi $M$ dalam $\mathrm{A/m}$), hitung $M_s$. Jawaban: $400 \times 1000 = 4{,}0 \times 10^5\,\mathrm{A/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memaparkan model skalar klasik Preisach; versi vektor dinamis tingkat lanjut berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai model komplementer terhadap Jiles–Atherton (Subbab 6C) untuk simulasi loop minor ber-bias DC di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira parameter distribusi $\mu(\alpha, \beta)$ dapat diturunkan langsung tanpa kalibrasi data kurva pembalikan orde pertama (FORC).</p>
  </details>
  <details>
  <summary><h3>B. Sifat Penghapusan (Wiping-Out) dan Kekongruenan Loop Minor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua teorema syarat perlu dan cukup bagi kesesuaian bahan nyata dengan model Preisach klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji secara konseptual apakah suatu data loop eksperimen memenuhi sifat <em>wiping-out</em> dan kekongruenan vertikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti sifat <em>wiping-out</em>: puncak ekstrem baru menghapus riwayat puncak lokal yang lebih kecil</li>
    <li>Arti sifat kekongruenan: loop minor di rentang $[H_1, H_2]$ yang sama memiliki tinggi identik</li>
    <li>Mengapa bahan nyata terkadang menyimpang dari kekongruenan akibat interaksi medan rata-rata</li>
    <li>Gambaran singkat modifikasi <em>moving Preisach model</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrem input terdahulu $(H_1, H_2)$, tinggi loop minor $\Delta M = M(H_2) - M(H_1)$ pada cabang naik dan turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji validasi (Fiorillo, 2004): (1) terapkan dua lintasan magnetisasi berbeda yang sama-sama memicu dua loop minor pada rentang medan $[H_a, H_b]$ tetapi di level $M$ rata-rata berbeda; (2) bandingkan bentuk dan tinggi kedua loop minor; (3) jika bentuknya identik secara translasi vertikal, model Preisach klasik sah; jika tidak, pertimbangkan faktor interaksi <em>moving</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua loop minor baja silikon diambil di rentang $H \in [10, 40]\,\mathrm{A/m}$, satu di dekat asal ($M_{\mathrm{rata}} = 0{,}2\,\mathrm{MA/m}$) dan satu lagi dekat saturasi ($M_{\mathrm{rata}} = 1{,}0\,\mathrm{MA/m}$). Jika tingginya berturut-turut $0{,}25\,\mathrm{MA/m}$ dan $0{,}18\,\mathrm{MA/m}$, sifat kekongruenan tidak terpenuhi penuh sehingga diperlukan koreksi interaksi. Latihan: Apa konsekuensi praktis <em>wiping-out</em> saat mengukur loop minor setelah puncak ekstrem? Jawaban: Seluruh jejak siklus kecil di bawah puncak tersebut terhapus dari memori magnetik model.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian formal teorema representasi Mayergoyz.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pemahaman mengapa loop minor Bab 3 bersifat bergantung riwayat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Preisach klasik tanpa memeriksa sifat kekongruenan untuk memprediksi rugi inti di dekat saturasi berat.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Dasar Model Jiles–Atherton (1986)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan model persamaan diferensial biasa 5 parameter yang berakar pada mekanisme jepitan dinding domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menjelaskan arti fisik kelima parameter model Jiles–Atherton ($M_s, a, k, c, \alpha$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep medan efektif Weiss $H_e = H + \alpha M$</li>
    <li>Kurva anhisteretik ideal $M_{\mathrm{an}}(H_e) = M_s \mathcal{L}(H_e/a)$ dengan fungsi Langevin</li>
    <li>Pemisahan magnetisasi reversibel ($M_{\mathrm{rev}}$) dan irreversibel ($M_{\mathrm{irr}}$)</li>
    <li>Persamaan diferensial $dM/dH$ yang ringkas untuk simulasi numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Magnetisasi saturasi $M_s$ ($\mathrm{A/m}$), parameter bentuk anhisteretik $a$ ($\mathrm{A/m}$), parameter jepitan (pinning) $k$ ($\mathrm{A/m}$), koefisien reversibilitas $c$ (tak berdimensi, $0\le c\le 1$), parameter kopling antar-domain $\alpha$, dan faktor arah $\delta = \mathrm{sgn}(dH/dt)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan diferensial inti Jiles–Atherton (Jiles &amp; Atherton, 1986): $\frac{dM}{dH} = \frac{1}{1+c}\frac{M_{\mathrm{an}} - M}{\delta k - \alpha(M_{\mathrm{an}} - M)} + \frac{c}{1+c}\frac{dM_{\mathrm{an}}}{dH}$, dengan fungsi Langevin $\mathcal{L}(x) = \coth(x) - 1/x$. Langkah awal identifikasi: (1) pastikan tanda $\delta = +1$ saat $H$ naik dan $\delta = -1$ saat $H$ turun; (2) cegah nilai $dM/dH$ negatif tak fisik pada titik balik (<em>unphysical negative susceptibility</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk parameter awal bahan lunak $M_s = 1{,}6\times 10^6\,\mathrm{A/m}$, $a = 100\,\mathrm{A/m}$, dan $H_e = 100\,\mathrm{A/m}$, maka $x = H_e/a = 1{,}0$. Nilai fungsi Langevin $\mathcal{L}(1) = \coth(1) - 1 = 1{,}3130 - 1 = 0{,}3130$, sehingga $M_{\mathrm{an}} = 0{,}3130 \times 1{,}6\times 10^6 = 5{,}01 \times 10^5\,\mathrm{A/m}$. Latihan: Hitung $\mathcal{L}(x)$ untuk pendekatan medan sangat kecil ($x \ll 1$). Jawaban: Deret Taylor memberi $\mathcal{L}(x) \approx x/3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji bentuk skalar kuasi-statik; modifikasi dinamis berbasis kecepatan $dB/dt$ dirujuk ke literatur lanjutan dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perangkat simulasi alternatif terhadap persamaan empiris Steinmetz (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $x \to 0$ langsung pada $\coth(x) - 1/x$ di dalam skrip komputer tanpa penanganan limit $x/3$, sehingga memicu <em>division by zero</em>.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Parameter Jiles–Atherton dengan Fitur Loop Nyata</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana perubahan tiap parameter ($k, a, c, \alpha$) menggeser $H_c$, $B_r$, dan permeabilitas awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan estimasi awal parameter $k$ dan $c$ dari pembacaan grafik eksperimen tanpa optimasi buta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung $k \approx H_c$ pada bahan lunak dengan $\alpha$ kecil</li>
    <li>Hubungan parameter $c$ dengan rasio kemiringan awal terhadap kemiringan anhisteretik</li>
    <li>Peran $\alpha$ dalam mempercuram kurva dan menaikkan $B_r$</li>
    <li>Pengaruh $a$ terhadap kelebaran bahu menuju saturasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas diferensial awal $\chi_{\mathrm{in}}$, kemiringan anhisteretik awal $\chi_{\mathrm{an}} = M_s/(3a)$, dan estimasi awal $c = \frac{3a\chi_{\mathrm{in}}}{M_s - 3a\alpha\chi_{\mathrm{in}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tebakan awal (Jiles, 2015): (1) baca $M_s$ dari saturasi tinggi; (2) ukur koersivitas $H_c$ untuk mengeset $k \approx H_c$; (3) ukur $\chi_{\mathrm{in}}$ pada titik asal dan hitung $c$; (4) gunakan algoritma optimasi kuadrat terkecil untuk meminimalkan galat pada 4 titik jangkar ($H_c, B_r, \chi_{\max},$ dan titik puncak loop).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu baja silikon memiliki $H_c = 15\,\mathrm{A/m}$, $M_s = 1{,}5\times 10^6\,\mathrm{A/m}$, $a = 50\,\mathrm{A/m}$, $\alpha = 1\times 10^{-4}$, dan $\chi_{\mathrm{in}} = 1000$. Tebakan awal $k \approx 15\,\mathrm{A/m}$. Menggunakan $\chi_{\mathrm{an}} = M_s/(3a) = 10\,000$, bila $\alpha$ diabaikan sejenak maka $c \approx \chi_{\mathrm{in}}/\chi_{\mathrm{an}} = 0{,}10$. Latihan: Apa yang terjadi pada lebar loop bila $k$ digandakan menjadi $30\,\mathrm{A/m}$? Jawaban: Koersivitas $H_c$ dan rugi histeresis kira-kira berlipat dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini menghasilkan tebakan awal yang baik; penyetelan akhir tetap membutuhkan solver numerik (mis. Runge–Kutta orde 4).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca memahami arti fisik parameter katalog pada perangkat lunak simulasi transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih parameter $k$ terlalu kecil dibanding galat integrasi $\Delta H$ sehingga persamaan menjadi kaku (<em>stiff</em>) dan tidak konvergen.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Preisach versus Jiles–Atherton untuk Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menimbang kelebihan, keterbatasan, dan biaya komputasi kedua model dalam aplikasi analisis rugi transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model histeresis yang paling tepat berdasarkan ketersediaan data eksperimen dan jenis eksitasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah parameter: Jiles–Atherton hanya 5 parameter vs Preisach memerlukan matriks tabel/fungsi 2D</li>
    <li>Akurasi loop minor: Preisach unggul secara bawaan untuk riwayat kompleks; J–A klasik kurang akurat menutup loop minor</li>
    <li>Beban komputasi dan memori dalam simulasi waktu nyata</li>
    <li>Kapan persamaan empiris Steinmetz/iGSE justru lebih efisien daripada keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria seleksi berdasarkan metrik: jumlah parameter model, beban memori, kesesuaian penutupan loop minor, dan waktu komputasi per siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan pemilihan model: (1) bila hanya tersedia datasheet $(C_m, \alpha, \beta)$ dan fokusnya adalah daya rugi total, pilih SE/iGSE; (2) bila dibutuhkan kurva $B(H)$ waktu nyata dalam simulasi sirkuit ringan, pilih Jiles–Atherton; (3) bila dibutuhkan akurasi tinggi pada lintasan minor asimetris kompleks dan fasilitas ukur FORC tersedia, pilih Preisach (Bertotti, 1988; Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk merancang inti transformator daya $50\,\mathrm{Hz}$ dengan eksitasi sinusoidal, metode iGSE/Bertotti cukup dengan 3–4 parameter dan waktu hitung milidetik. Untuk memodelkan distorsi harmonik akibat arus lonjakan bias DC pada simulator FEM, Jiles–Atherton 5 parameter jauh lebih hemat memori dibanding tabel Preisach. Latihan: Mengapa J–A klasik dapat menghasilkan loop minor terbuka (tidak kembali ke titik awal)? Jawaban: Karena sifat memori geometrisnya hanya mengacu pada $(H, M)$ saat ini, bukan tumpukan ekstrem lokal seperti <em>staircase</em> Preisach.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi kode sumber model hibrida atau jaringan saraf tiruan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi statis histeresis (Bab 1–6) dan membuka pembahasan rugi dinamis (Bab 7–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan model Preisach lengkap saat tujuan analisis hanya membandingkan efisiensi dasar dua grade baja silikon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rugi Arus Eddy Klasik dalam Pelat dan Silinder Konduktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus rugi arus eddy klasik dari hukum Faraday dan hukum Ohm untuk geometri laminasi tipis dan kawat/batang silinder pada asumsi fluks seragam.</p>
  <details>
  <summary><h3>A. Asal Fisik Arus Pusar (Eddy Current) Menurut Hukum Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perubahan fluks magnetik di dalam inti logam menginduksi jalur arus tertutup internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan arah lintasan arus pusar menggunakan hukum Lenz dan menjelaskan mengapa konduktivitas listrik tinggi memperbesar panas Joule.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Faraday $\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$ di dalam bahan konduktif</li>
    <li>Kerapatan arus lokal $\mathbf{J}_e = \sigma \mathbf{E}$ menurut hukum Ohm</li>
    <li>Efek perisai fluks: medan arus eddy melawan perubahan fluks utama</li>
    <li>Hubungan rugi daya Joule $p_e = \mathbf{J}_e \cdot \mathbf{E} = \rho_e J_e^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik terinduksi $\mathbf{E}$ ($\mathrm{V/m}$), kerapatan arus eddy $\mathbf{J}_e$ ($\mathrm{A/m^2}$), konduktivitas listrik $\sigma$ ($\mathrm{S/m}$), dan resistivitas listrik $\rho_e = 1/\sigma$ ($\Omega\cdot\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis kualitatif: (1) tentukan arah sumbu fluks magnetik $\mathbf{B}(t)$; (2) gunakan kaidah tangan kanan hukum Lenz untuk menggambar lingkaran arus pusar pada bidang tegak lurus $\mathbf{B}$; (3) identifikasi bahwa mempersempit lebar jalur arus (dengan laminasi) atau menaikkan resistivitas $\rho_e$ menekan $p_e$ (Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan $3\%$ silikon ke besi murni menaikkan resistivitas dari $\rho_e \approx 0{,}10\,\mu\Omega\cdot\mathrm{m}$ menjadi $\rho_e \approx 0{,}48\,\mu\Omega\cdot\mathrm{m}$ ($4{,}8$ kali lebih besar), sehingga rugi arus eddy klasik langsung turun hampir seperlimanya pada ketebalan dan frekuensi yang sama. Latihan: Jika resistivitas digandakan pada $B_m, f, d$ tetap, bagaimana perubahan $P_{ec}$? Jawaban: Menjadi setengahnya ($0{,}5\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan domain magnetik diskret; bahan dimodelkan kontinu homogen secara elektrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan hukum Faraday dasar (Buku 02) menuju penurunan kuantitatif pelat tipis di Subbab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arus eddy hanya muncul di inti transformator frekuensi tinggi; pada $50\,\mathrm{Hz}$ inti baja padat tanpa laminasi akan mengalami rugi ekstrem dan panas berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rugi Arus Eddy Klasik pada Laminasi Pelat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik $P_{ec} = \frac{\pi^2}{6\rho_e} d^2 f^2 B_m^2$ untuk pelat tipis di bawah fluks sinusoidal seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan rumus rugi arus eddy klasik pelat tipis dalam basis volume maupun basis massa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi ketebalan $d$ jauh lebih kecil daripada lebar pelat ($d \ll w$) dan kedalaman kulit ($d \ll \delta$)</li>
    <li>Integrasi hukum Faraday simetris dari bidang tengah $x=0$ ke permukaan $x = \pm d/2$</li>
    <li>Integrasi daya Joule rata-rata satu siklus sinusoidal</li>
    <li>Ketergantungan kuadrat pada ketebalan ($d^2$), frekuensi ($f^2$), dan fluks puncak ($B_m^2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan laminasi $d$ ($\mathrm{m}$), resistivitas $\rho_e$ ($\Omega\cdot\mathrm{m}$), massa jenis $\rho$ ($\mathrm{kg/m^3}$), rugi volumetrik $P_{ec,v} = \frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e}$ ($\mathrm{W/m^3}$), dan rugi massa $P_{ec,m} = \frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e \rho}$ ($\mathrm{W/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Derivasi inti: (1) untuk $B(t) = B_m\sin(2\pi f t)$, simetri pelat memberi $E(x,t) = -x \frac{dB}{dt}$; (2) kerapatan daya lokal rata-rata $\langle p_e(x)\rangle = \frac{x^2}{\rho_e}\langle (dB/dt)^2\rangle = \frac{2\pi^2 f^2 B_m^2}{\rho_e} x^2$; (3) rata-ratakan pada $x \in [-d/2, d/2]$: $\frac{1}{d}\int_{-d/2}^{d/2} x^2\,dx = \frac{d^2}{12}$, sehingga menghasilkan faktor $\frac{\pi^2}{6\rho_e} d^2 f^2 B_m^2$ (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon 3% memiliki $d = 0{,}30\,\mathrm{mm}$, $\rho_e = 0{,}48\,\mu\Omega\cdot\mathrm{m}$, $\rho = 7650\,\mathrm{kg/m^3}$. Pada $f = 50\,\mathrm{Hz}$ dan $B_m = 1{,}50\,\mathrm{T}$: $P_{ec,v} = \frac{\pi^2 (3\times 10^{-4})^2 (50)^2 (1{,}50)^2}{6 \times 4{,}8\times 10^{-7}} = 1735\,\mathrm{W/m^3}$, atau $P_{ec,m} = 1735/7650 = 0{,}227\,\mathrm{W/kg}$. Latihan: Hitung $P_{ec,m}$ jika ketebalan dinaikkan menjadi $0{,}60\,\mathrm{mm}$ pada kondisi yang sama. Jawaban: $4 \times 0{,}227 = 0{,}908\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini tidak berlaku bila $d &gt; \delta$ (ketika perisai arus eddy membuat fluks tidak lagi seragam; dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen dinamis klasik dalam teori Bertotti (Bab 9) dan alasan laminasi tipis (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $d$ dalam $\mathrm{mm}$ tanpa mengonversinya ke meter, atau memasukkan nilai RMS $B_{\mathrm{rms}}$ alih-alih puncak $B_m$.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Arus Eddy Klasik pada Silinder dan Kawat Inti</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis ke inti berbentuk kawat, batang silinder, atau serbuk bulat pada frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus rugi arus eddy klasik untuk geometri silinder panjang berdiameter $D$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran arus eddy melingkar konsentris terhadap sumbu silinder</li>
    <li>Perbedaan faktor geometri: $1/6$ pada pelat vs $1/16$ pada silinder panjang</li>
    <li>Konsep inti kawat/serbuk magnetik lunak untuk frekuensi menengah</li>
    <li>Perbandingan efisiensi penekanan eddy antara pelat tebal $d$ dan kawat berdiameter $D$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter silinder $D$ ($\mathrm{m}$), rugi volumetrik silinder $P_{ec,v}^{\mathrm{sil}} = \frac{\pi^2 D^2 f^2 B_m^2}{16\rho_e}$ ($\mathrm{W/m^3}$), dan syarat $D \ll \delta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi geometri silinder: (1) periksa syarat jari-jari $D/2 \ll \delta$; (2) gunakan integral melingkar $E(r,t) = -\frac{r}{2}\frac{dB}{dt}$; (3) rata-ratakan $r^2/4$ pada luas lingkaran $\pi (D/2)^2$ sehingga diperoleh faktor $\frac{\pi^2}{16}$ (Bozorth, 1993).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang baja berdiameter $D = 1{,}0\,\mathrm{mm}$ dibanding pelat tebal $d = 1{,}0\,\mathrm{mm}$ pada $B_m, f, \rho_e$ identik memiliki rasio rugi eddy $\frac{1/16}{1/6} = \frac{6}{16} = 0{,}375$ ($62{,}5\%$ lebih kecil). Latihan: Hitung $P_{ec,v}$ silinder untuk $D = 0{,}50\,\mathrm{mm}$, $\rho_e = 0{,}50\,\mu\Omega\cdot\mathrm{m}$, $f = 50\,\mathrm{Hz}$, $B_m = 1{,}0\,\mathrm{T}$. Jawaban: $\frac{\pi^2 (5\times 10^{-4})^2 (50)^2 (1)^2}{16 \times 5\times 10^{-7}} = 771\,\mathrm{W/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi serbuk magnetik komposit (SMC) dengan partikel terisolasi tidak seragam; analisis statistiknya dirujuk ke katalog produsen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding geometris untuk memahami mengapa inti <em>powder</em> dan ferit digunakan pada frekuensi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor pembagi $6$ (pelat) untuk menghitung rugi kawat silinder atau partikel bulat.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Bentuk Gelombang Tegangan melalui Faktor Bentuk ($F_f$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana gelombang non-sinusoidal mengubah rugi arus eddy klasik melalui nilai efektif tegangan terinduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koreksi faktor bentuk $F_f$ pada rumus rugi arus eddy klasik untuk gelombang kotak dan segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktor bentuk $F_f = \frac{E_{\mathrm{rms}}}{E_{\mathrm{rata-abs}}}$ ($1{,}1107$ untuk sinusoidal murni)</li>
    <li>Hubungan langsung antara rugi arus eddy klasik dan $(dB/dt)_{\mathrm{rms}}^2$</li>
    <li>Nilai $F_f = 1{,}0$ untuk gelombang tegangan kotak (fluks segitiga)</li>
    <li>Koreksi $(F_f / 1{,}1107)^2$ untuk rugi arus eddy klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor bentuk $F_f = E_{\mathrm{rms}} / \bar{E}_{\mathrm{abs}}$, faktor koreksi rugi eddy $k_F = (F_f / 1{,}1107)^2$, dan $P_{ec} = \frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e} \left(\frac{F_f}{1{,}1107}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi bentuk gelombang (IEC 60404-2): (1) ukur tegangan sekunder $E_{\mathrm{rms}}$ dan tegangan rata-rata terinduksi $\bar{E}_{\mathrm{abs}}$; (2) hitung $F_f = E_{\mathrm{rms}}/\bar{E}_{\mathrm{abs}}$; (3) bila $F_f$ menyimpang dari $1{,}1107$ lebih dari $\pm 1\%$, koreksi bagian arus eddy klasik dengan faktor $(F_f/1{,}1107)^2$ atau gunakan persamaan umum $\frac{d^2}{12\rho_e}\langle (dB/dt)^2\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan kotak murni (fluks segitiga puncak $B_m$), $F_f = 1{,}0$. Faktor koreksinya $(1{,}0/1{,}1107)^2 = 0{,}8106$, sehingga rugi arus eddy klasik $18{,}9\%$ lebih rendah dibanding eksitasi sinusoidal dengan $B_m$ dan $f$ yang sama. Latihan: Jika suatu gelombang terdistorsi memiliki $F_f = 1{,}25$, berapakah kenaikan persentase rugi eddy klasiknya dibanding sinusoidal? Jawaban: $(1{,}25/1{,}1107)^2 - 1 = 0{,}2665$ ($+26{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi faktor bentuk hanya presisi untuk komponen arus eddy klasik ($P_{ec}$), bukan otomatis untuk rugi histeresis ($P_h$).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan eksitasi non-sinusoidal di Bab 14 dan toleransi bentuk gelombang IEC 60404-2 di Bab 15. Sumber: Fiorillo (2004); IEC 60404-2:1996+AMD1:2008.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor $(F_f/1{,}1107)^2$ untuk mengoreksi rugi total $P_c$ tanpa memisahkan rugi histeresis.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Suhu terhadap Resistivitas dan Rugi Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek suhu pada konduktivitas listrik inti logam maupun ferit semikonduktor terhadap besarnya rugi eddy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan rugi arus eddy klasik saat suhu inti naik dari $20^\circ\mathrm{C}$ ke $100^\circ\mathrm{C}$ untuk baja silikon vs ferit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku logam: resistivitas baja silikon naik seiring suhu (koefisien suhu positif $\alpha_T &gt; 0$)</li>
    <li>Dampak positif pada transformator daya: rugi arus eddy klasik baja silikon sedikit turun saat inti memanas</li>
    <li>Perilaku semikonduktor ferit MnZn: resistivitas turun eksponensial seiring kenaikan suhu</li>
    <li>Konsekuensi bahaya <em>thermal runaway</em> pada ferit frekuensi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien suhu resistivitas $\alpha_T$ ($\mathrm{K^{-1}}$), $\rho_e(T) = \rho_{e0}[1 + \alpha_T (T - T_0)]$, dan rasio rugi eddy $\frac{P_{ec}(T)}{P_{ec}(T_0)} = \frac{\rho_{e0}}{\rho_e(T)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi suhu: (1) identifikasi jenis konduktor (logam paduan vs ferit keramik); (2) hitung $\rho_e(T)$ pada suhu kerja; (3) perbarui $P_{ec}$ berbanding terbalik terhadap $\rho_e(T)$ (Snelling, 1988; Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon 3% memiliki $\rho_{e0} = 0{,}48\,\mu\Omega\cdot\mathrm{m}$ pada $20^\circ\mathrm{C}$ dan $\alpha_T \approx 1{,}0 \times 10^{-3}\,\mathrm{K^{-1}}$. Pada $100^\circ\mathrm{C}$, $\rho_e(100) = 0{,}48[1 + 0{,}08] = 0{,}518\,\mu\Omega\cdot\mathrm{m}$, sehingga $P_{ec}$ turun sebesar $1 - 0{,}48/0{,}518 = 7{,}3\%$. Latihan: Jika resistivitas ferit turun dari $5{,}0\,\Omega\cdot\mathrm{m}$ pada $25^\circ\mathrm{C}$ menjadi $1{,}0\,\Omega\cdot\mathrm{m}$ pada $100^\circ\mathrm{C}$, berapa kali lipat rugi eddy klasiknya naik? Jawaban: $5{,}0$ kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan domain magnetik atau pergeseran titik Curie.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan tren termal pada Bab 12 (ferit) dan stabilitas termal di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan resistivitas ferit MnZn tetap konstan dari suhu ruang hingga $100^\circ\mathrm{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kedalaman Kulit dan Rezim Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana medan magnetik terhalang masuk ke dalam bahan konduktif ketika frekuensi meningkat, sehingga asumsi fluks seragam runtuh.</p>
  <details>
  <summary><h3>A. Persamaan Difusi Magnetik dan Kedalaman Kulit ($\delta$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kedalaman penetrasi elektromagnetik dari persamaan Maxwell kuasi-statik dalam bahan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman kulit $\delta$ untuk baja silikon, paduan amorf, dan ferit pada rentang $50\,\mathrm{Hz}$ hingga $1\,\mathrm{MHz}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan difusi $\nabla^2 \mathbf{B} = \mu \sigma \frac{\partial \mathbf{B}}{\partial t}$</li>
    <li>Definisi kedalaman kulit $\delta = \sqrt{\frac{\rho_e}{\pi f \mu_0 \mu_r}}$</li>
    <li>Arti fisis: amplitudo medan meluruh menjadi $1/e \approx 36{,}8\%$ pada kedalaman $\delta$</li>
    <li>Alasan mengapa permeabilitas tinggi memperpendek kedalaman penetrasi secara drastis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman kulit $\delta$ ($\mathrm{m}$), frekuensi $f$ ($\mathrm{Hz}$), resistivitas $\rho_e$ ($\Omega\cdot\mathrm{m}$), permeabilitas relatif efektif $\mu_r$, dan parameter tak berdimensi $\gamma = d/\delta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi penetrasi: (1) pastikan nilai $\mu_r$ yang dipakai sesuai amplitudo fluks kerja; (2) hitung $\delta = \sqrt{\rho_e / (\pi f \mu_0 \mu_r)}$; (3) bandingkan ketebalan laminasi $d$ dengan $\delta$: jika $d \le \delta$, fluks hampir seragam; jika $d \ge 2\delta$, efek kulit sangat dominan (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon ($\rho_e = 0{,}48\,\mu\Omega\cdot\mathrm{m}$, $\mu_r = 2000$) pada $50\,\mathrm{Hz}$ memiliki $\delta = \sqrt{4{,}8\times 10^{-7}/(\pi \cdot 50 \cdot 4\pi\times 10^{-7}\cdot 2000)} = 1{,}10\,\mathrm{mm}$. Karena $d = 0{,}30\,\mathrm{mm} \ll 1{,}10\,\mathrm{mm}$, fluks seragam masih sah. Pada $400\,\mathrm{Hz}$, $\delta$ turun menjadi $0{,}39\,\mathrm{mm}$, mendekati $d$. Latihan: Hitung $\delta$ ferit MnZn ($\rho_e = 2{,}0\,\Omega\cdot\mathrm{m}$, $\mu_r = 2000$) pada $100\,\mathrm{kHz}$. Jawaban: $\delta = 50{,}3\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan $\mu_r$ linear dan konstan di seluruh ketebalan pelat; pada bahan non-linear berlaku gelombang saturasi (<em>step magnetization</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan batas validitas Bab 7 menuju solusi eksak rugi pelat tebal di Subbab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\delta$ tembaga untuk menghitung penetrasi fluks di inti baja; faktor $\mu_r$ ribuan kali lipat membuat $\delta$ baja jauh lebih tipis daripada perkiraan kasar.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Eksak Rugi Arus Eddy pada Pelat Konduktif (Efek Kulit)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus analitik hiperbolik/trigonometrik untuk rugi arus eddy pelat dengan sembarang rasio $\gamma = d/\delta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor koreksi <em>skin effect</em> pada $P_{ec}$ dan menunjukkan transisi hukum frekuensi dari $f^2$ menjadi $f^{1/2}$ (pada $H_m$ tetap) atau $f^{3/2}$ (pada $B_m$ tetap).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi spasial $B(x)$ yang lebih tinggi di tepi pelat dan turun di tengah</li>
    <li>Rumus eksak rugi daya pada fluks rata-rata $B_m$ tetap</li>
    <li>Limit frekuensi rendah ($\gamma \ll 1$) pulih menjadi $\frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e}$</li>
    <li>Limit frekuensi tinggi ($\gamma \gg 1$): inti bagian dalam menjadi tidak terpakai secara magnetik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $\gamma = d/\delta$, rugi eddy eksak $P_{ec} = \frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e} \cdot \frac{3}{\gamma} \frac{\sinh\gamma - \sin\gamma}{\cosh\gamma - \cos\gamma}$ (pada rata-rata $B_m$ tetap), dan faktor <em>skin</em> $K_s(\gamma)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) hitung $\gamma = d/\delta$; (2) jika $\gamma &lt; 1{,}0$, gunakan aproksimasi deret $K_s \approx 1 - \frac{\gamma^4}{315}$ (koreksi $&lt; 0{,}3\%$); (3) jika $\gamma \ge 1{,}0$, evaluasi fungsi hiperbolik penuh atau limit asimtotik $K_s \approx 3/\gamma$ untuk $\gamma &gt; 4$ (Fiorillo, 2004; Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pelat baja $d = 0{,}50\,\mathrm{mm}$ pada frekuensi di mana $\delta = 0{,}25\,\mathrm{mm}$, maka $\gamma = 2{,}0$. Evaluasi: $\sinh(2) - \sin(2) = 3{,}6269 - 0{,}9093 = 2{,}7176$; $\cosh(2) - \cos(2) = 3{,}7622 - (-0{,}4161) = 4{,}1783$. Maka faktor koreksi $K_s = \frac{3}{2} \cdot \frac{2{,}7176}{4{,}1783} = 0{,}9756$ (mulai menyimpang $2{,}4\%$ dari rumus klasik). Latihan: Berapa nilai aproksimasi $K_s$ pada $\gamma = 6$ (limit $\gamma \gg 1$)? Jawaban: $K_s \approx 3/6 = 0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi linear $\mu_r$ tetap dipakai; profil gelombang non-sinusoidal ditangani terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penentu ketebalan laminasi maksimum pada Bab 10 untuk aplikasi $400\,\mathrm{Hz}$ hingga $10\,\mathrm{kHz}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira turunnya faktor $K_s &lt; 1$ berarti inti menjadi lebih efisien pada frekuensi tinggi; sejatinya $P_{ec}$ absolut tetap naik tajam sebagai $f^{3/2}$ dan kapasitas fluks efektif inti merosot.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Frekuensi pada Permeabilitas Efektif Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perisai arus eddy menurunkan permeabilitas efektif riil ($\mu'$) dan menaikkan komponen rugi imajiner ($\mu''$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan grafik $\mu'(f)$ dan $\mu''(f)$ dari lembar data inti magnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permeabilitas kompleks $\hat{\mu} = \mu' - j\mu''$</li>
    <li>Penurunan $\mu'$ ketika ketebalan pelat melebihi $\delta$</li>
    <li>Puncak $\mu''$ yang menandai zona transisi ke rugi dinamis besar</li>
    <li>Hubungan $\tan\delta_m = \mu''/\mu'$ dengan faktor kualitas $Q$ induktor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas riil $\mu'$, permeabilitas imajiner $\mu''$, frekuensi relaksasi kulit $f_c = \frac{\rho_e}{\pi \mu_0 \mu_r d^2}$, dan sudut rugi magnetik $\delta_m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan grafik $\mu'(f), \mu''(f)$: (1) identifikasi batas frekuensi datar di mana $\mu'$ masih stabil ($f &lt; 0{,}2 f_c$); (2) catat titik di mana $\mu' = \mu''$ sebagai batas atas operasi inti transformator rendah rugi; (3) pada zona $f &gt; f_c$, bahan lebih cocok sebagai penekan EMI (manik ferit) daripada inti transformator (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu ferit MnZn memiliki $\mu' = 2000$ konstan hingga $1\,\mathrm{MHz}$, lalu turun tajam menuju $500$ pada $3\,\mathrm{MHz}$ bersamaan dengan memuncaknya $\mu''$. Oleh karena itu, ferit tersebut tidak efisien sebagai transformator daya di atas $1\,\mathrm{MHz}$ meskipun masih efektif sebagai <em>choke</em> peredam derau. Latihan: Hitung sudut rugi $\delta_m$ bila $\mu' = 2000$ dan $\mu'' = 100$. Jawaban: $\tan\delta_m = 100/2000 = 0{,}05$, sehingga $\delta_m = 2{,}86^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas resonansi feromagnetik (FMR) atomik pada GHz secara kuantum; hanya batas kerja makroskopis transformator/induktor.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan ferit MnZn versus NiZn pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\mu_i$ frekuensi rendah ($10\,\mathrm{kHz}$) untuk merancang transformator yang bekerja di atas frekuensi <em>roll-off</em> $f_c$.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Dimensional pada Inti Ferit Besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena gelombang berdiri elektromagnetik internal yang dapat melampaui batas kedalaman kulit pada ferit berpermitivitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi kritis resonansi dimensional $d_{\mathrm{res}}$ pada ferit MnZn berfrekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai permitivitas relatif tinggi ($\varepsilon_r \sim 10^4\text{–}10^5$) pada ferit MnZn</li>
    <li>Cepat rambat gelombang elektromagnetik yang sangat lambat di dalam ferit ($v = c/\sqrt{\mu_r \varepsilon_r}$)</li>
    <li>Terjadinya resonansi setengah panjang gelombang ($\lambda/2$) pada ketebalan kaki inti</li>
    <li>Dampak lonjakan rugi dielektrik dan arus perpindahan internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permitivitas relatif $\varepsilon_r$, permeabilitas relatif $\mu_r$, panjang gelombang internal $\lambda_m = \frac{c}{f\sqrt{\mu_r \varepsilon_r}}$, dan batas dimensi aman $w_{\mathrm{inti}} &lt; \lambda_m / 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan (Snelling, 1988): (1) ambil $\mu_r$ dan $\varepsilon_r$ ferit pada frekuensi kerja $f$; (2) hitung panjang gelombang internal $\lambda_m = \frac{3\times 10^8}{f\sqrt{\mu_r \varepsilon_r}}$; (3) pastikan dimensi melintang kaki inti terkecil $w_{\mathrm{inti}} &lt; 0{,}5\,\lambda_m$ (idealnya $&lt; 0{,}25\,\lambda_m$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ferit MnZn memiliki $\mu_r = 2500$ dan $\varepsilon_r = 5\times 10^4$ pada $f = 500\,\mathrm{kHz}$. Maka $\sqrt{\mu_r \varepsilon_r} = \sqrt{1{,}25\times 10^8} = 11\,180$, sehingga $\lambda_m = 3\times 10^8 / (5\times 10^5 \times 11\,180) = 53{,}7\,\mathrm{mm}$. Resonansi setengah gelombang terjadi di ketebalan $26{,}8\,\mathrm{mm}$! Latihan: Jika frekuensi dinaikkan menjadi $1\,\mathrm{MHz}$ dengan parameter sama, berapakah ketebalan kritis $\lambda_m/2$? Jawaban: $13{,}4\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan distribusi arus perpindahan 3D secara numerik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas ukuran fisik inti ferit MnZn pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ferit kebal terhadap efek dimensi tinggi hanya karena resistivitas DC-nya jauh lebih besar dari baja silikon.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Kedalaman Kulit terhadap Batas Operasi Baja Listrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas frekuensi praktis baja silikon, paduan amorf, dan nanokristalin akibat efek kulit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alasan kuantitatif mengapa tebal pita harus menyusut dari $0{,}35\,\mathrm{mm}$ hingga $20\,\mu\mathrm{m}$ ketika frekuensi naik dari $50\,\mathrm{Hz}$ ke $50\,\mathrm{kHz}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan ketebalan pita tipikal terhadap frekuensi kerja</li>
    <li>Posisi baja $0{,}30\text{–}0{,}35\,\mathrm{mm}$ ($50/60\,\mathrm{Hz}$), $0{,}10\,\mathrm{mm}$ ($400\,\mathrm{Hz}$), dan $0{,}05\,\mathrm{mm}$ (beberapa $\mathrm{kHz}$)</li>
    <li>Keunggulan pita amorf/nanokristalin ($18\text{–}25\,\mu\mathrm{m}$) di rezim $10\text{–}100\,\mathrm{kHz}$</li>
    <li>Peran ferit non-konduktif ketika $\delta$ logam menjadi terlalu tipis untuk digiling</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ketebalan terhadap kedalaman kulit $\gamma = d/\delta$, dengan aturan desain praktis $\gamma \le 1{,}0$ untuk rugi rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan ketebalan pita maksimum: (1) tetapkan target $\gamma_{\max} \le 1{,}0$; (2) hitung $d_{\max} = \sqrt{\frac{\rho_e}{\pi f \mu_0 \mu_r}}$; (3) pilih ketebalan komersial terdekat di bawah $d_{\max}$; (4) bila $d_{\max} &lt; 15\,\mu\mathrm{m}$, beralihlah ke material ferit atau <em>powder core</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon ($\rho_e = 0{,}48\,\mu\Omega\cdot\mathrm{m}, \mu_r = 2000$) pada $f = 20\,\mathrm{kHz}$ menuntut $d_{\max} = \delta = 55\,\mu\mathrm{m}$. Pada $100\,\mathrm{kHz}$, $d_{\max}$ turun menjadi $24{,}6\,\mu\mathrm{m}$, di mana pemrosesan laminasi baja konvensional menjadi sangat mahal dibanding pita amorf atau ferit. Latihan: Hitung $d_{\max}$ paduan amorf ($\rho_e = 1{,}3\,\mu\Omega\cdot\mathrm{m}, \mu_r = 5000$) pada $20\,\mathrm{kHz}$. Jawaban: $\delta = \sqrt{1{,}3\times 10^{-6}/(\pi\cdot 2\times 10^4\cdot 4\pi\times 10^{-7}\cdot 5000)} = 57{,}4\,\mu\mathrm{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung biaya penggulungan foil tipis (dirujuk ke Bab 10 dan Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori efek kulit (Bab 8) ke rekayasa laminasi tipis (Bab 10) serta material Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai baja laminasi $0{,}35\,\mathrm{mm}$ untuk transformator inverter $2\,\mathrm{kHz}$ hanya karena harganya murah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teori Pemisahan Rugi Bertotti dan Rugi Ekses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tuntas teori pemisahan rugi tiga komponen Giorgio Bertotti (1988) yang menjelaskan selisih antara rugi dinamis terukur dan rugi arus eddy klasik.</p>
  <details>
  <summary><h3>A. Anomali Rugi dan Kelemahan Model Dua Komponen Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan bukti eksperimen bahwa rugi inti aktual baja silikon selalu lebih besar daripada jumlah $P_h + P_{ec}$ klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor anomali $\eta_a = (P_c - P_h)/P_{ec}$ dan menjelaskan mengapa asumsi magnetisasi seragam gagal di tingkat domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kurva rugi dinamis terukur dengan garis lurus klasik $P_{ec}/f \propto f$</li>
    <li>Bukti historis bahwa faktor anomali baja GOES bisa mencapai $2$ hingga $4$</li>
    <li>Asal fisik: arus eddy lokal terkonsentrasi di sekitar dinding domain yang bergerak</li>
    <li>Peran lebar domain $2L$ terhadap intensitas rugi ekses (Pry &amp; Bean model)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor anomali $\eta_a = \frac{P_c - P_h}{P_{ec}}$, rugi dinamis $P_d = P_{ec} + P_{ex}$, dan energi per siklus $W_c(f) = P_c(f)/f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi rugi ekses dari data uji (Bertotti, 1988): (1) ukur $P_c(f)$ pada beberapa frekuensi dengan $B_m$ tetap; (2) bagi dengan $f$ untuk memperoleh $W_c(f)$; (3) ekstrapolasikan ke $f\to 0$ guna mendapat $W_h$; (4) hitung $W_d(f) = W_c(f) - W_h$ dan bandingkan dengan nilai teoritis klasik $W_{ec}(f) = \frac{\pi^2 d^2 B_m^2}{6\rho_e} f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja GOES $0{,}30\,\mathrm{mm}$ pada $50\,\mathrm{Hz}, 1{,}5\,\mathrm{T}$ memiliki $P_c = 0{,}85\,\mathrm{W/kg}$, $P_h = 0{,}35\,\mathrm{W/kg}$, dan hasil hitung klasik $P_{ec} = 0{,}23\,\mathrm{W/kg}$. Maka rugi eksesnya $P_{ex} = 0{,}85 - 0{,}35 - 0{,}23 = 0{,}27\,\mathrm{W/kg}$, dengan faktor anomali $\eta_a = (0{,}85-0{,}35)/0{,}23 = 2{,}17$. Latihan: Berapakah persentase $P_{ex}$ terhadap rugi total pada contoh ini? Jawaban: $(0{,}27/0{,}85)\times 100\% = 31{,}8\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model Pry–Bean untuk susunan dinding $180^\circ$ periodik secara penuh; fokus pada rumusan umum Bertotti di Subbab 9B.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7 (eddy klasik) menuju rumus Bertotti di Subbab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih $P_c - P_h - P_{ec}$ sebagai galat pengukuran wattmeter, padahal itu adalah komponen fisika nyata (rugi ekses).</p>
  </details>
  <details>
  <summary><h3>B. Formulasi Statistik Objek Magnetik Aktif (Bertotti 1988)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan $P_{ex} \propto f^{3/2} B_m^{3/2}$ dari konsep objek magnetik aktif ($n_0, V_0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan rugi ekses Bertotti serta menafsirkan parameter statistik $G, S, \sigma, V_0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>Magnetic Object</em> (MO) yang menyatukan sekelompok dinding domain berkorelasi</li>
    <li>Pertambahan jumlah objek aktif $n = n_0 + H_{ex}/V_0$ seiring naiknya medan ekses</li>
    <li>Munculnya pangkat $3/2$ secara alami dari solusi kuadratik $H_{ex}$</li>
    <li>Persamaan final $P_{ex} = 8\sqrt{\sigma G S V_0}\,(f B_m)^{3/2}$ pada eksitasi sinusoidal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas $\sigma = 1/\rho_e$ ($\mathrm{S/m}$), konstanta tak berdimensi $G \approx 0{,}1356$, luas penampang laminasi $S$ ($\mathrm{m^2}$), parameter medan internal statistik $V_0$ ($\mathrm{A/m}$), dan koefisien ekses $k_{ex} = 8\sqrt{\sigma G S V_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi parameter Bertotti (Bertotti, 1988): (1) hitung rugi ekses per siklus $W_{ex}(f) = W_c(f) - W_h - W_{ec}(f)$; (2) plot $W_{ex}(f)$ terhadap $\sqrt{f}$; (3) kemiringan garis lurus melewati titik asal sama dengan $8{,}76\sqrt{\sigma G S V_0}\,B_m^{3/2}$ (untuk sinusoidal puncak $B_m$, faktor numerik akuratnya $8{,}76$ berdasarkan integral rata-rata $|\cos\omega t|^{3/2}$); (4) pecahkan nilai $V_0$ untuk karakterisasi kualitas mikrostruktur bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah baja listrik memiliki $P_{ex} = 0{,}27\,\mathrm{W/kg}$ pada $50\,\mathrm{Hz}$ dan $B_m = 1{,}5\,\mathrm{T}$. Jika frekuensi dinaikkan ke $200\,\mathrm{Hz}$ ($4\times$ lipat) pada $B_m$ sama, maka $P_{ex}' = 0{,}27 \times 4^{3/2} = 0{,}27 \times 8 = 2{,}16\,\mathrm{W/kg}$. Bandingkan dengan $P_{ec}$ yang naik $16\times$ lipat! Latihan: Hitung $P_{ex}$ jika $B_m$ diturunkan dari $1{,}5\,\mathrm{T}$ ke $1{,}0\,\mathrm{T}$ pada $50\,\mathrm{Hz}$. Jawaban: $0{,}27 \times (1{,}0/1{,}5)^{3/2} = 0{,}147\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk ini berlaku saat jumlah objek aktif $n \gg n_0$ dan efek kulit makroskopis belum parah ($d \le \delta$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti dari dekomposisi tiga suku yang dipakai pada Bab 11, Bab 14, dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan faktor numerik $8$ (untuk gelombang fluks segitiga) dengan $8{,}76$ (untuk sinusoidal) tanpa mencatat bentuk gelombangnya.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Koefisien $(k_h, k_e, k_{ex})$ dengan Plot Bertotti ($W_c$ vs $\sqrt{f}$)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan metode grafis dan regresi kuadrat terkecil untuk memisahkan ketiga koefisien rugi inti dari data multi-frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan $P_h, P_{ec},$ dan $P_{ex}$ menggunakan persamaan garis $W_c(f) - W_{ec}(f) = W_h + C_{ex}\sqrt{f}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan mengapa plot $W_c$ terhadap $f$ melengkung cekung ke bawah (ciri adanya $\sqrt{f}$)</li>
    <li>Pengurangan komponen klasik $W_{ec}$ yang sudah diketahui dari data $d$ dan $\rho_e$</li>
    <li>Linierisasi $W_c - W_{ec}$ terhadap $\sqrt{f}$ untuk mendapatkan intersep $W_h$ dan kemiringan $C_{ex}$</li>
    <li>Uji validitas: $W_h$ yang didapat harus mendekati hasil uji kuasi-statik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi rugi total per siklus $W_c(f) = P_c(f)/f$ ($\mathrm{J/kg}$), energi histeresis $W_h = k_h B_m^{\alpha}$, dan konstanta kemiringan $C_{ex} = k_{ex} B_m^{3/2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemisahan praktis (Fiorillo, 2004): (1) ukur $P_c$ minimal pada 4 frekuensi (misal $20, 50, 100, 200\,\mathrm{Hz}$) pada $B_m$ tetap; (2) hitung $W_c = P_c/f$ dan $W_{ec} = \frac{\pi^2 d^2 B_m^2}{6\rho_e \rho} f$; (3) definisikan $y_i = W_{c,i} - W_{ec,i}$ dan $x_i = \sqrt{f_i}$; (4) lakukan regresi linear $y = W_h + C_{ex} x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $B_m = 1{,}5\,\mathrm{T}$, data setelah dikurangi $W_{ec}$ memberi $(x=\sqrt{25}=5, y=0{,}0108)$, $(x=\sqrt{100}=10, y=0{,}0138)$, dan $(x=\sqrt{225}=15, y=0{,}0168)\,\mathrm{J/kg}$. Kemiringan konstan: $C_{ex} = (0{,}0138-0{,}0108)/5 = 6{,}0\times 10^{-4}\,\mathrm{J/(kg\cdot Hz^{1/2})}$, dan intersep $W_h = 0{,}0078\,\mathrm{J/kg}$. Pada $50\,\mathrm{Hz}$, $P_h = 50\times 0{,}0078 = 0{,}39\,\mathrm{W/kg}$ dan $P_{ex} = 50\times 6{,}0\times 10^{-4}\sqrt{50} = 0{,}212\,\mathrm{W/kg}$. Latihan: Hitung $P_h + P_{ex}$ pada $100\,\mathrm{Hz}$. Jawaban: $100 \times 0{,}0138 = 1{,}38\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila data memiliki efek kulit kuat pada frekuensi tinggi, koreksi $K_s(\gamma)$ dari Bab 8 wajib dimasukkan ke $W_{ec}$.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk mengolah hasil pengukuran Epstein dan SST di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot $W_c$ langsung terhadap $f$ dan memaksa regresi linear (mengabaikan $\sqrt{f}$), yang selalu membuat nilai intersep $W_h$ terlalu tinggi dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Rugi Ekses dengan Lebar Domain dan Proses Domain Refinement</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori Bertotti dengan teknik industri modern seperti <em>laser scribing</em> pada baja GOES.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kualitatif dan kuantitatif bagaimana pemecahan lebar domain menekan rugi ekses $P_{ex}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran domain yang lebar pada baja berbutir besar menghasilkan kecepatan gerak dinding tinggi</li>
    <li>Hubungan $V_0$ dan konstanta $k_{ex}$ dengan jarak antar-dinding domain</li>
    <li>Prinsip <em>laser scribing</em> dan <em>plasma etching</em> untuk memperhalus domain tanpa merusak tekstur</li>
    <li>Penurunan rugi inti total baja GOES generasi baru hingga $10\text{–}15\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar domain rata-rata $2L$ ($\mathrm{mm}$), kecepatan dinding domain $v_w$, dan persentase penurunan rugi ekses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi teknik pemecahan domain: (1) bandingkan parameter $P_h, P_{ec},$ dan $P_{ex}$ sebelum dan sesudah <em>scribing</em>; (2) amati bahwa $P_{ec}$ relatif tetap karena $d$ dan $\rho_e$ tidak berubah; (3) penurunan utama berasal dari turunnya $P_{ex}$ (dan sedikit perubahan $P_h$ akibat tegangan mikro) (IEC 60404-8-7; Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja GOES $0{,}23\,\mathrm{mm}$ sebelum <em>laser scribing</em> memiliki $P_h = 0{,}30, P_{ec} = 0{,}15, P_{ex} = 0{,}35\,\mathrm{W/kg}$ (total $0{,}80\,\mathrm{W/kg}$). Setelah <em>scribing</em>, $P_{ex}$ turun $25\%$ menjadi $0{,}26\,\mathrm{W/kg}$ sementara $P_h$ dan $P_{ec}$ tetap; total turun menjadi $0{,}71\,\mathrm{W/kg}$ ($-11{,}3\%$). Latihan: Berapakah total rugi baru bila $P_{ex}$ turun $30\%$? Jawaban: $0{,}30 + 0{,}15 + 0{,}245 = 0{,}695\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan detail optika laser atau proses metalurgi anil pabrik (ranah Teknik Material/Fisika Zat Padat).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan fisika menuju klasifikasi grade baja GOES modern pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>laser scribing</em> bekerja dengan memotong pelat menjadi lebih tipis atau menaikkan resistivitas baja.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Model Bertotti pada Bentuk Gelombang Umum</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus tiga komponen Bertotti ke domain waktu untuk fluks non-sinusoidal sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk sesaat rugi dinamis $p_e(t)$ dan $p_{ex}(t)$ sebagai fungsi dari $|dB/dt|$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk domain waktu $P_{ec} = \frac{\sigma d^2}{12}\frac{1}{T}\int_0^T \left(\frac{dB}{dt}\right)^2 dt$</li>
    <li>Bentuk domain waktu $P_{ex} = \sqrt{\sigma G S V_0}\frac{1}{T}\int_0^T \left|\frac{dB}{dt}\right|^{3/2} dt$</li>
    <li>Kelebihan: tidak terbatas pada sinyal sinusoidal selama tidak ada loop minor tersarang</li>
    <li>Pengintegrasian numerik untuk gelombang PWM dan inverter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan rapat fluks $dB/dt$ ($\mathrm{T/s}$), periode sinyal $T = 1/f$ ($\mathrm{s}$), dan operator nilai rata-rata satu periode $\langle \cdot \rangle$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan domain waktu: (1) definisikan segmen $B(t)$ dalam satu periode $T$; (2) hitung turunan $dB/dt$ pada tiap segmen; (3) integrasikan $(dB/dt)^2$ dan $|dB/dt|^{3/2}$ sepanjang $[0, T]$ lalu bagi dengan $T$; (4) tambahkan komponen histeresis statis $f W_h$ (Bertotti, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang segitiga simetris puncak $B_m$ dan frekuensi $f$, $|dB/dt| = 4 f B_m$ konstan sepanjang periode. Maka $P_{ec} = \frac{\sigma d^2}{12}(4 f B_m)^2 = \frac{4}{3}\sigma d^2 f^2 B_m^2$ dan $P_{ex} = \sqrt{\sigma G S V_0}(4 f B_m)^{3/2} = 8\sqrt{\sigma G S V_0}(f B_m)^{3/2}$. Bandingkan faktor $4/3 = 1{,}333$ dengan $\pi^2/6 = 1{,}645$ pada sinusoidal! Latihan: Hitung rasio $P_{ec,\mathrm{segitiga}}/P_{ec,\mathrm{sinus}}$. Jawaban: $(4/3)/(\pi^2/6) = 8/\pi^2 = 0{,}8106$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada gelombang yang memiliki loop minor internal, bagian histeresis $P_h$ wajib dihitung per loop minor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembandingan langsung terhadap metode iGSE pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai rata-rata $dB/dt$ tanpa tanda nilai mutlak untuk integral $|dB/dt|^{3/2}$, yang menyebabkan hasil nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teknik Laminasi Tipis, Insulasi Antar-Pelat, dan Faktor Tumpuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rekayasa praktis penyusunan lembaran tipis untuk menekan arus eddy, pengaruh lapisan insulasi, serta penalti ruang akibat faktor tumpuk (stacking factor).</p>
  <details>
  <summary><h3>A. Pengaruh Ketebalan Laminasi terhadap Rugi Arus Eddy dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan rugi arus eddy saat ketebalan pelat diperkecil beserta kompromi biaya pemotongan dan perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan rugi arus eddy klasik antar-ketebalan standar ($0{,}50; 0{,}35; 0{,}30; 0{,}23; 0{,}18\,\mathrm{mm}$) dan menghitung rasio peningkatan jumlah lembar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum kuadratik $P_{ec} \propto d^2$ dari Bab 7</li>
    <li>Peningkatan jumlah lembar dan luas permukaan terlapisi berbanding terbalik dengan $d$</li>
    <li>Kompromi <em>stacking factor</em> yang turun ketika pelat makin tipis</li>
    <li>Aplikasi tipikal tiap ketebalan dari motor $50\,\mathrm{Hz}$ hingga transformator daya ultra-efisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan nominal $d$ ($\mathrm{mm}$), jumlah lembar $N_L = H_{\mathrm{tumpuk}}/d$, dan rasio rugi eddy $(d_2/d_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi penurunan ketebalan: (1) hitung rasio pengurangan rugi eddy $(d_2/d_1)^2$; (2) hitung penambahan jumlah lembar $d_1/d_2$; (3) periksa apakah total rugi inti turun signifikan (karena $P_h$ bisa sedikit naik akibat tegangan geser potong yang lebih sering) (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti baja silikon $0{,}35\,\mathrm{mm}$ dengan $0{,}23\,\mathrm{mm}$ menurunkan rugi arus eddy klasik menjadi $(0{,}23/0{,}35)^2 = 0{,}432$ kali lipat (turun $56{,}8\%$), namun menambah jumlah lembar sebanyak $0{,}35/0{,}23 = 1{,}52$ kali lebih banyak. Latihan: Hitung persentase penurunan $P_{ec}$ bila berpindah dari $0{,}50\,\mathrm{mm}$ ke $0{,}30\,\mathrm{mm}$. Jawaban: $1 - (0{,}30/0{,}50)^2 = 0{,}64$ ($64{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung harga pasar gulungan baja atau waktu kerja pabrik perakitan inti.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Bab 7 dan Bab 8 ke praktik konstruksi inti baja listrik (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan menurunkan ketebalan laminasi selalu menurunkan rugi total dengan faktor $d^2$, padahal rugi histeresis $P_h$ tidak berkurang dengan hukum $d^2$.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Tumpuk (Stacking Factor) dan Kerapatan Fluks Aktual</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurangan luas penampang besi bersih akibat lapisan insulasi, kekasaran permukaan, dan celah udara mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas penampang efektif $A_{\mathrm{Fe}}$ dan koreksi kenaikan $B_m$ aktual akibat faktor tumpuk $k_s &lt; 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>stacking factor</em> (atau <em>lamination factor</em>) $k_s = A_{\mathrm{Fe}}/A_{\mathrm{bruto}}$</li>
    <li>Nilai tipikal: baja silikon $0{,}30\,\mathrm{mm}$ ($0{,}96\text{–}0{,}97$), pita amorf $25\,\mu\mathrm{m}$ ($0{,}80\text{–}0{,}86$), baja tebal $0{,}50\,\mathrm{mm}$ ($0{,}97\text{–}0{,}98$)</li>
    <li>Konsekuensi: jika fluks $\Phi$ tetap, maka $B_{\mathrm{aktual}} = \Phi/(k_s A_{\mathrm{bruto}})$ meningkat!</li>
    <li>Pengaruh kenaikan $B_{\mathrm{aktual}}$ terhadap lonjakan rugi inti via hukum Steinmetz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor tumpuk $k_s$ ($0 &lt; k_s \le 1$), luas geometris bruto $A_g$, luas besi efektif $A_{\mathrm{Fe}} = k_s A_g$, dan induksi aktual $B_{\mathrm{act}} = B_{\mathrm{nom}} / k_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan koreksi (IEC 60404-13): (1) ukur massa tumpukan $m$ dan volume bruto $V_g$ untuk memperoleh $k_s = m/(\rho V_g)$; (2) hitung $B_{\mathrm{act}} = B_{\mathrm{nom}}/k_s$; (3) evaluasi ulang rugi spesifik menggunakan $B_{\mathrm{act}}$ bukan $B_{\mathrm{nom}}$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti pita amorf memiliki faktor tumpuk $k_s = 0{,}82$ (jauh lebih rendah dari GOES $k_s = 0{,}96$). Untuk fluks yang menghasilkan $B_{\mathrm{nom}} = 1{,}20\,\mathrm{T}$ pada luas bruto sama, besi sebenarnya merasakan $B_{\mathrm{act}} = 1{,}20/0{,}82 = 1{,}46\,\mathrm{T}$, yang sudah sangat dekat dengan titik saturasi amorf ($\sim 1{,}56\,\mathrm{T}$)! Latihan: Jika inti GOES memiliki $A_g = 100\,\mathrm{cm^2}$ dan $k_s = 0{,}96$, berapakah $A_{\mathrm{Fe}}$ dan $B_{\mathrm{act}}$ bila $\Phi = 15{,}36\,\mathrm{mWb}$? Jawaban: $A_{\mathrm{Fe}} = 96\,\mathrm{cm^2}$, $B_{\mathrm{act}} = 15{,}36\times 10^{-3} / (96\times 10^{-4}) = 1{,}60\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengepresan mekanis atau rangka penjepit inti transformator (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi faktor wajib pada perhitungan dimensi inti di Bab 13 (amorf) dan Bab 16 (rugi total). Sumber: IEC 60404-8-7:2020; Fiorillo (2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan ukuran inti amorf dan baja silikon secara langsung berdasarkan $B_s$ tanpa memasukkan penalti $k_s$ pita tipis amorf.</p>
  </details>
  <details>
  <summary><h3>C. Lapisan Insulasi Antar-Pelat dan Risiko Hubung Singkat Laminasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fungsi lapisan oksida/fosfat/vernis antar-lembaran dan dampak dramatis bila dua atau lebih pelat terhubung listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan rugi arus eddy lokal ketika $N$ lembar laminasi mengalami hubung singkat di tepi akibat geram potong (<em>burr</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis lapisan insulasi: anorganik (C5/Carlité pada GOES), semi-organik, dan oksida tipis</li>
    <li>Nilai resistivitas permukaan (<em>surface insulation resistance</em>, SIR) menurut standar IEC</li>
    <li>Mekanisme geram potong (<em>burr</em>) yang menjembatani insulasi antar-pelat</li>
    <li>Hukum $N^2$: bila $N$ pelat terhubung sempurna menjadi satu blok tebal, rugi eddy lokal naik $N^2$ kali lipat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal efektif terhubung $d_{\mathrm{eff}} = N d$, rasio lonjakan rugi eddy lokal $P_{ec,\mathrm{short}}/P_{ec,\mathrm{normal}} = N^2$, dan resistansi permukaan $R_s$ ($\Omega\cdot\mathrm{cm^2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi bahaya hubung singkat: (1) identifikasi berapa lembar ($N$) yang terhubung listrik akibat geram tepi atau baut inti tak terisolasi; (2) hitung faktor lonjakan rugi lokal $N^2$; (3) nilai risiko <em>hot spot</em> lokal yang dapat membakar lapisan insulasi pelat tetangganya (Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 5 lembar laminasi baja $0{,}30\,\mathrm{mm}$ saling terhubung singkat di kedua tepi akibat pemotongan tumpul, kelompok tersebut berlaku seperti pelat tunggal $d_{\mathrm{eff}} = 1{,}50\,\mathrm{mm}$. Rugi arus eddy di segmen tersebut melonjak $5^2 = 25$ kali lipat! Latihan: Hitung lonjakan rugi eddy bila 10 lembar tersambung sempurna menjadi satu blok. Jawaban: $10^2 = 100$ kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan kimia polimer pelapis fosfat/silikat secara detail (ranah Teknik Material).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan praktik kontrol mutu dan uji Epstein di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu goresan insulasi di satu sisi pelat saja langsung memicu arus eddy besar; diperlukan minimal dua titik kontak pada sisi berbeda agar terbentuk lintasan arus tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi Magnetik akibat Pemotongan, Penekukan, dan Stres Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa proses pabrikasi mekanis (gunting, <em>punching</em>, pembengkokan) memperlebar loop histeresis di sekitar tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan kenaikan rugi histeresis akibat zona tegangan sisa tepi (<em>damaged edge zone</em>) dan kebutuhan anil pelepas tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan struktur mikroskopik dan kepadatan dislokasi akibat tegangan geser potong</li>
    <li>Lebar tipikal zona rusak tepi ($1\text{–}3\,\mathrm{mm}$ dari garis potong)</li>
    <li>Mengapa dampak <em>punching</em> jauh lebih parah pada strip sempit daripada inti lebar</li>
    <li>Peran proses anil (<em>stress-relief annealing</em>) sekitar $750\text{–}850^\circ\mathrm{C}$ dalam atmosfer protektif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar strip $w$, lebar zona terdegradasi tiap tepi $w_d$, fraksi volume rusak $f_d = 2 w_d / w$, dan faktor degradasi rugi $k_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi degradasi tepi: (1) ukur atau asumsikan lebar zona terdegradasi $w_d$ (umumnya $1\text{–}2\,\mathrm{mm}$); (2) hitung fraksi terpengaruh $f_d = \frac{2 w_d}{w}$; (3) hitung rugi rata-rata efektif $P_{\mathrm{eff}} = (1 - f_d) P_{\mathrm{utuh}} + f_d P_{\mathrm{rusak}}$ (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah strip memiliki lebar $w = 20\,\mathrm{mm}$ dan zona rusak $w_d = 2\,\mathrm{mm}$ di tiap sisi ($f_d = 4/20 = 20\%$). Jika rugi spesifik zona rusak naik $50\%$ dibanding $1{,}0\,\mathrm{W/kg}$ (menjadi $1{,}5\,\mathrm{W/kg}$), maka rugi efektif strip naik menjadi $0{,}80(1{,}0) + 0{,}20(1{,}5) = 1{,}10\,\mathrm{W/kg}$ ($+10\%$). Latihan: Hitung kenaikan rugi untuk strip lebar $100\,\mathrm{mm}$ dengan kondisi kerusakan sama. Jawaban: $f_d = 4/100 = 4\%$, sehingga $P_{\mathrm{eff}} = 1{,}02\,\mathrm{W/kg}$ ($+2\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan detail desain pisau <em>laser cutting</em> vs <em>stamping</em> produksi massal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa hasil pengujian strip kecil bisa sedikit lebih tinggi dari nilai gulungan induk (<em>coil</em>) di katalog Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memukul atau menekuk inti GOES dan mengira sifat magnetik awalnya akan kembali utuh tanpa anil pelepas tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Sambungan Sudut (Mitered &amp; Step-Lap) dan Building Factor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri susunan laminasi di sudut inti dengan rasio rugi inti nyata terhadap rugi bahan ideal (<em>building factor</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi inti aktual dari nilai rugi katalog menggunakan faktor bangun (<em>building factor</em>, BF).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran fluks tegak lurus arah giling (TD) dan fluks antar-pelat di sambungan tumpang (<em>butt/lap joint</em>)</li>
    <li>Keunggulan sambungan <em>mitered</em> $45^\circ$ dan <em>step-lap</em> dibanding sambungan <em>butt</em> $90^\circ$</li>
    <li>Rentang tipikal BF: $1{,}08\text{–}1{,}20$ (<em>step-lap</em> baik) hingga $1{,}30\text{–}1{,}50$ (sambungan $90^\circ$ sederhana)</li>
    <li>Hubungan langsung BF dengan tambahan panas tanpa beban di sudut inti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor bangun (<em>building factor</em>) $\mathrm{BF} = \frac{P_{c,\mathrm{inti}}}{m \cdot P_{\mathrm{sp,katalog}}}$, dengan $\mathrm{BF} \ge 1{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi realistis rugi inti transformator: (1) hitung rugi ideal $P_{\mathrm{ideal}} = m \cdot P_{\mathrm{sp,katalog}}$ pada $B_{\mathrm{act}}$; (2) pilih nilai BF sesuai jenis sambungan dan ketelitian potongan; (3) hitung $P_{c,\mathrm{aktual}} = \mathrm{BF} \cdot P_{\mathrm{ideal}}$ (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti transformator 3-fasa bermassa $m = 500\,\mathrm{kg}$ menggunakan baja GOES dengan $P_{\mathrm{sp,katalog}} = 0{,}85\,\mathrm{W/kg}$ pada $1{,}7\,\mathrm{T}$. Jika dirakit dengan sambungan <em>step-lap</em> ($\mathrm{BF} = 1{,}12$), rugi intinya $P_{c,\mathrm{aktual}} = 1{,}12 \times 500 \times 0{,}85 = 476\,\mathrm{W}$. Latihan: Berapa penghematan daya jika desain diubah dari $\mathrm{BF} = 1{,}30$ ke $\mathrm{BF} = 1{,}12$? Jawaban: $(1{,}30 - 1{,}12) \times 425 = 76{,}5\,\mathrm{W}$ terus-menerus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan distribusi fluks sudut 3D dengan metode elemen hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada perhitungan rugi total transformator di Bab 16 dan efisiensi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan rugi tanpa beban transformator hanya dari $m \times P_{\mathrm{sp,katalog}}$ tanpa faktor bangun (biasanya meremehkan rugi nyata sebesar $10\%\text{–}30\%$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Baja Silikon Berorientasi dan Non-Berorientasi (GOES &amp; NGOES)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kelas material tulang punggung frekuensi daya $50/60\,\mathrm{Hz}$: baja listrik berorientasi butir (GOES) untuk transformator dan non-berorientasi (NGOES) untuk mesin berputar.</p>
  <details>
  <summary><h3>A. Peran Silikon (Si) dalam Menurunkan Rugi dan Efek Kerapuhan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan elektromagnetik penambahan silikon ($1\text{–}6{,}5\%$) beserta batas mekanis penggilingan dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan kadar silikon dengan resistivitas listrik, magnetostriksi, saturasi $B_s$, dan keuletan baja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan resistivitas $\rho_e$ dari $\sim 0{,}10$ ke $\sim 0{,}48\,\mu\Omega\cdot\mathrm{m}$ pada $3\%$ Si</li>
    <li>Penurunan magnetostriksi (mendekati nol di $6{,}5\%$ Si) yang meredam dengung transformator</li>
    <li>Sedikit penurunan polarisasi saturasi $J_s$ sekitar $0{,}05\,\mathrm{T}$ per $1\%$ Si</li>
    <li>Batas kerapuhan mekanis di atas $3{,}5\%$ Si untuk proses <em>cold rolling</em> konvensional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar massa silikon $\%\mathrm{Si}$, resistivitas $\rho_e$ ($\mu\Omega\cdot\mathrm{m}$), polarisasi saturasi $J_s$ ($\mathrm{T}$), dan koefisien magnetostriksi saturasi $\lambda_s$ ($\times 10^{-6}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi trade-off kadar Si: (1) bandingkan penurunan $P_{ec}$ akibat kenaikan $\rho_e$; (2) periksa penurunan $J_s$ terhadap kebutuhan luas inti; (3) periksa batas kemampuan potong/stamping agar tidak retak pada mesin pabrik (Bozorth, 1993).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja silikon $3{,}0\%$ memiliki $J_s \approx 2{,}00\,\mathrm{T}$ dan $\rho_e \approx 0{,}48\,\mu\Omega\cdot\mathrm{m}$, sedangkan baja $6{,}5\%$ Si (dibuat melalui proses CVD khusus) memiliki $\rho_e \approx 0{,}82\,\mu\Omega\cdot\mathrm{m}$ dan $J_s \approx 1{,}80\,\mathrm{T}$. Jika ketebalan sama, rugi arus eddy baja $6{,}5\%$ Si turun menjadi $0{,}48/0{,}82 = 0{,}585$ ($-41{,}5\%$). Latihan: Berapakah perkiraan penurunan $J_s$ jika kadar Si naik dari $1\%$ ke $3\%$? Jawaban: Sekitar $2 \times 0{,}05 = 0{,}10\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan termodinamika diagram fasa Fe–Si (ranah Teknik Metalurgi/Fisika Zat Padat).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman struktur GOES dan NGOES pada Subbab 11B–11F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah kadar silikon selalu menaikkan saturasi magnetik baja; nyatanya silikon bersifat non-magnetik dan justru menurunkan $J_s$ secara bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Baja Silikon Berorientasi Butir (GOES) dan Tekstur Goss</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa arah mudah magnetisasi $\langle 001\rangle$ yang sejajar arah giling membuat GOES unggul di inti transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan penamaan standar grade GOES (mis. `M120-27S` atau `23ZDKH85`) dan sifat magnetiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi butir Goss $\{110\}\langle 001\rangle$ sejajar arah penggulungan (RD)</li>
    <li>Permeabilitas sangat tinggi dan rugi sangat rendah hanya di sepanjang RD</li>
    <li>Sistem penamaan IEC 60404-8-7: angka rugi maksimum pada $1{,}7\,\mathrm{T}, 50\,\mathrm{Hz}$ dan ketebalan ($0{,}23; 0{,}27; 0{,}30\,\mathrm{mm}$)</li>
    <li>Perbedaan GOES konvensional (CGO) dan <em>High-Permeability</em> GOES (HGO)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi spesifik jaminan $P_{1{,}7/50}$ ($\mathrm{W/kg}$ pada $1{,}7\,\mathrm{T}, 50\,\mathrm{Hz}$), polarisasi $J_{800}$ (induksi pada $H = 800\,\mathrm{A/m}$, ciri HGO adalah $J_{800} \ge 1{,}88\,\mathrm{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembacaan kode grade IEC 60404-8-7 (contoh `M100-27P`): (1) `M` = baja magnetik; (2) `100` = rugi spesifik maksimum $1{,}00\,\mathrm{W/kg}$ pada $1{,}7\,\mathrm{T}, 50\,\mathrm{Hz}$; (3) `27` = ketebalan nominal $0{,}27\,\mathrm{mm}$; (4) `P` = grade <em>high permeability</em> (IEC 60404-8-7:2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan `M120-27S` ($P_{1{,}7/50} = 1{,}20\,\mathrm{W/kg}$) dengan `M085-23P` ($P_{1{,}7/50} = 0{,}85\,\mathrm{W/kg}$): untuk inti seberat $1000\,\mathrm{kg}$, penghematan rugi tanpa beban adalah $1000 \times (1{,}20 - 0{,}85) = 350\,\mathrm{W}$, atau $350 \times 8760 / 1000 = 3066\,\mathrm{kWh/tahun}$. Latihan: Tafsirkan arti kode `M110-30P`. Jawaban: Rugi maksimum $1{,}10\,\mathrm{W/kg}$ pada $1{,}7\,\mathrm{T}, 50\,\mathrm{Hz}$, tebal $0{,}30\,\mathrm{mm}$, jenis <em>high permeability</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan mekanisme metalurgi rekristalisasi sekunder inhibitor MnS/AlN.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep anisotropi Bab 3E dan menjadi patokan utama transformator daya Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai baja GOES pada stator motor berputar tempat fluks bergerak memutar $360^\circ$, sehingga rugi melonjak di arah melintang.</p>
  </details>
  <details>
  <summary><h3>C. Baja Silikon Non-Berorientasi (NGOES) dan Sifat Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan baja NGOES dari GOES serta meninjau kapan NGOES dipilih untuk aplikasi elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kode grade NGOES (IEC 60404-8-4) pada acuan $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$ dan menjelaskan keunggulan isotropinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi butir acak sehingga sifat magnetik hampir seragam di segala arah bidang lembaran</li>
    <li>Rugi lebih tinggi dibanding GOES di sepanjang RD, tetapi jauh lebih rendah di arah TD</li>
    <li>Sistem penamaan acuan $P_{1{,}5/50}$ (contoh `M270-35A` = $2{,}70\,\mathrm{W/kg}$ pada $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$, tebal $0{,}35\,\mathrm{mm}$)</li>
    <li>Aplikasi: transformator kecil EI hemat biaya, motor, dan generator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi spesifik $P_{1{,}5/50}$ ($\mathrm{W/kg}$ pada $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$), ketebalan standar $0{,}35; 0{,}50; 0{,}65\,\mathrm{mm}$, dan kadar silikon tipikal $0{,}5\text{–}3{,}2\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembacaan kode: (1) pastikan apakah spesifikasi diukur pada $1{,}5\,\mathrm{T}$ (standar NGOES) atau $1{,}7\,\mathrm{T}$ (standar GOES) sebelum membandingkan angka; (2) perhatikan huruf akhiran (`A` = <em>fully processed</em>, `E` = <em>semi-processed</em> yang wajib dianil pembeli); (3) periksa nilai uji rata-rata $50\%$ RD + $50\%$ TD (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grade `M400-50A` ($4{,}00\,\mathrm{W/kg}$ pada $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$, tebal $0{,}50\,\mathrm{mm}$) vs `M250-35A` ($2{,}50\,\mathrm{W/kg}$ pada $1{,}5\,\mathrm{T}, 50\,\mathrm{Hz}$, tebal $0{,}35\,\mathrm{mm}$). Mengganti material pada inti $20\,\mathrm{kg}$ menghemat $20 \times 1{,}50 = 30\,\mathrm{W}$. Latihan: Mengapa tidak adil membandingkan langsung angka $P_{1{,}5/50}$ NGOES dengan $P_{1{,}7/50}$ GOES? Jawaban: Karena diukur pada rapat fluks puncak berbeda ($1{,}5\,\mathrm{T}$ vs $1{,}7\,\mathrm{T}$); pada $1{,}7\,\mathrm{T}$ rugi NGOES jauh lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain slot rotor/stator motor induksi (ranah Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan dengan GOES pada Subbab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka rugi katalog NGOES ($1{,}5\,\mathrm{T}$) dan GOES ($1{,}7\,\mathrm{T}$) seolah keduanya diuji pada kondisi fluks identik.</p>
  </details>
  <details>
  <summary><h3>D. Baja Silikon Tipis untuk Frekuensi Menengah ($400\,\mathrm{Hz}$–$5\,\mathrm{kHz}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji grade baja listrik ultra-tipis ($0{,}05\text{–}0{,}20\,\mathrm{mm}$) yang digunakan pada transformator pesawat terbang dan inverter daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ketebalan baja silikon frekuensi menengah dan menghitung perbandingan rugi terhadap baja $50\,\mathrm{Hz}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan ketebalan $0{,}10\,\mathrm{mm}$ ($400\,\mathrm{Hz}$ aviasi) dan $0{,}05\,\mathrm{mm}$ ($1\text{–}5\,\mathrm{kHz}$)</li>
    <li>Spesifikasi IEC 60404-8-8 pada $1{,}0\,\mathrm{T}, 400\,\mathrm{Hz}$ ($P_{1{,}0/400}$)</li>
    <li>Alasan baja silikon tetap dipilih di $400\,\mathrm{Hz}$ karena $B_s$ tinggi ($\sim 2{,}0\,\mathrm{T}$) dibanding ferit ($\sim 0{,}45\,\mathrm{T}$)</li>
    <li>Penurunan <em>stacking factor</em> ke rentang $0{,}88\text{–}0{,}93$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi spesifik frekuensi menengah $P_{1{,}0/400}$ ($\mathrm{W/kg}$ pada $1{,}0\,\mathrm{T}, 400\,\mathrm{Hz}$), ketebalan $d \in [0{,}05, 0{,}20]\,\mathrm{mm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi kelayakan: (1) hitung kedalaman kulit $\delta$ pada $400\,\mathrm{Hz}$ atau $1\,\mathrm{kHz}$ (dari Bab 8); (2) pastikan $d \le \delta$; (3) evaluasi $P_c$ pada kondisi $B_m$ desain; (4) bandingkan kerapatan daya terhadap ferit/amorf (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grade NGOES $0{,}10\,\mathrm{mm}$ memiliki rugi tipikal $P_{1{,}0/400} \approx 10\text{–}13\,\mathrm{W/kg}$. Jika dibandingkan dengan baja $0{,}35\,\mathrm{mm}$ pada $400\,\mathrm{Hz}$ yang ruginya bisa melampaui $40\,\mathrm{W/kg}$ akibat dominansi eddy ($f^2 d^2$), pita $0{,}10\,\mathrm{mm}$ memangkas rugi lebih dari $70\%$. Latihan: Hitung rasio rugi eddy klasik antara tebal $0{,}10\,\mathrm{mm}$ dan $0{,}35\,\mathrm{mm}$. Jawaban: $(0{,}10/0{,}35)^2 = 0{,}0816$ ($8{,}16\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi pendinginan minyak/udara paksa transformator pesawat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke perbandingan paduan amorf/nanokristalin di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira baja $0{,}10\,\mathrm{mm}$ memiliki rugi per kg serendah baja $0{,}35\,\mathrm{mm}$ saat sama-sama dioperasikan pada $50\,\mathrm{Hz}$; pada $400\,\mathrm{Hz}$ rugi per kg tetap lebih tinggi karena frekuensi $8\times$ lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Magnetostriksi dan Rugi Akustik (Dengung Transformator)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara getaran magnetostriksi baja silikon dengan frekuensi dengung $100\,\mathrm{Hz}$ (atau $120\,\mathrm{Hz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa suara dengung transformator muncul pada dua kali frekuensi jaringan ($2f$) dan bagaimana kualitas baja menekannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan dimensi fisik kecil ($\Delta l/l \sim 10^{-6}$) saat baja dimagnetisasi</li>
    <li>Karena regangan bergantung simetris pada $B^2$ (bukan tanda $B$), frekuensi getaran dasar adalah $2f$</li>
    <li>Pengaruh stres penjepit inti dan penyimpangan sudut potong terhadap lonjakan magnetostriksi</li>
    <li>Perbedaan magnetostriksi baja GOES biasa, HGO, dan baja $6{,}5\%$ Si</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien magnetostriksi $\lambda = \Delta l / l$ (tak berdimensi, sering dalam $\mu\mathrm{m/m}$ atau $\mathrm{ppm}$), frekuensi akustik dasar $2f$ ($100\,\mathrm{Hz}$ pada jaringan $50\,\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan kualitatif dengung: (1) pastikan apakah inti dioperasikan terlalu dekat saturasi (harmonisa $4f, 6f$ ikut memicu bunyi nyaring); (2) periksa kualitas <em>stress-relief</em> dan kekencangan klem; (3) pilih baja HGO atau <em>domain-refined</em> jika spesifikasi kebisingan lingkungan ketat (Bozorth, 1993).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja dengan panjang kaki $l = 1{,}0\,\mathrm{m}$ mengalami magnetostriksi $\lambda = 1{,}5\times 10^{-6}$ ($1{,}5\,\mathrm{ppm}$). Amplitudo perubahan panjangnya hanya $\Delta l = 1{,}5\,\mu\mathrm{m}$, tetapi karena bergetar $100$ kali per detik pada luas permukaan besar, sudah cukup memancarkan dengung terdengar. Latihan: Bila transformator bekerja pada jaringan $60\,\mathrm{Hz}$, berapakah frekuensi dengung fundamental dan harmonik pertamanya akibat magnetostriksi? Jawaban: Fundamental $120\,\mathrm{Hz}$, harmonik berikutnya $240\,\mathrm{Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tingkat tekanan suara (dBA) akustik tangki transformator penuh (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi karakteristik fisik baja silikon pada Bab 11 sebelum beralih ke ferit Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi dengung transformator $50\,\mathrm{Hz}$ berasal dari getaran $50\,\mathrm{Hz}$; seharusnya fundamentalnya adalah $2f = 100\,\mathrm{Hz}$.</p>
  </details>
  <details>
  <summary><h3>F. Pembacaan Kurva Katalog Rugi Baja Silikon (50 Hz vs 60 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi dan pembacaan kurva rugi spesifik $\mathrm{W/kg}$ terhadap $B_m$ antar-frekuensi jaringan $50\,\mathrm{Hz}$ dan $60\,\mathrm{Hz}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan rugi spesifik baja silikon pada $60\,\mathrm{Hz}$ dari data katalog $50\,\mathrm{Hz}$ (dan sebaliknya) menggunakan dekomposisi rasio frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan standar frekuensi jaringan dunia ($50\,\mathrm{Hz}$ di Indonesia/Eropa vs $60\,\mathrm{Hz}$ di Amerika)</li>
    <li>Faktor konversi kasar $P_{60}/P_{50}$ (sekitar $1{,}27\text{–}1{,}33$, lebih besar dari $60/50 = 1{,}20$ karena adanya $f^{3/2}$ dan $f^2$)</li>
    <li>Penggunaan pemisahan Bertotti untuk konversi presisi</li>
    <li>Pembacaan kurva $B$–$H$ puncak dan arus eksitasi spesifik ($\mathrm{VA/kg}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio frekuensi $r_f = 60/50 = 1{,}20$, rugi $50\,\mathrm{Hz}$ ($P_{50} = P_h + P_{ex} + P_{ec}$), dan rugi $60\,\mathrm{Hz}$ ($P_{60} = 1{,}20 P_h + 1{,}20^{3/2} P_{ex} + 1{,}20^2 P_{ec}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi akurat: (1) bagi $P_{50}$ menjadi tiga fraksi ($f_h, f_{ex}, f_{ec}$ dengan jumlah $1{,}0$); (2) kalikan tiap fraksi berturut-turut dengan $1{,}20$, $1{,}3145$, dan $1{,}44$; (3) jumlahkan untuk mendapat faktor pengali eksak $P_{60}/P_{50}$ (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja GOES pada $50\,\mathrm{Hz}, 1{,}7\,\mathrm{T}$ memiliki $P_{50} = 1{,}00\,\mathrm{W/kg}$ dengan proporsi $50\%$ histeresis, $25\%$ ekses, dan $25\%$ eddy klasik. Maka $P_{60} = 0{,}50(1{,}20) + 0{,}25(1{,}3145) + 0{,}25(1{,}44) = 0{,}600 + 0{,}329 + 0{,}360 = 1{,}289\,\mathrm{W/kg}$ ($+28{,}9\%$). Latihan: Hitung $P_{60}$ jika proporsi baja $0{,}50\,\mathrm{mm}$ adalah $40\%$ histeresis, $10\%$ ekses, dan $50\%$ eddy klasik ($P_{50} = 3{,}00\,\mathrm{W/kg}$). Jawaban: Faktor $= 0{,}4(1{,}2) + 0{,}1(1{,}3145) + 0{,}5(1{,}44) = 1{,}331$; $P_{60} = 3{,}99\,\mathrm{W/kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada $B_m$ tetap (perhatikan bahwa pada tegangan terminal tetap di $60\,\mathrm{Hz}$, $B_m$ justru turun menjadi $50/60 = 0{,}833$ kali lipat!).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data input yang bersih bagi perhitungan rugi per kg di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengoperasikan transformator $50\,\mathrm{Hz}$ di jaringan $60\,\mathrm{Hz}$ pada tegangan sama akan menaikkan rugi inti; nyatanya $B_m$ turun $16{,}7\%$ sehingga rugi inti total justru turun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ferit Lunak (MnZn dan NiZn) untuk Frekuensi Menengah–Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik magnetik, resistivitas tinggi, suhu Curie rendah, dan mekanisme rugi khas ferit keramik lunak sebagai pasangan frekuensi tinggi baja silikon.</p>
  <details>
  <summary><h3>A. Struktur Keramik Oksida dan Resistivitas Tinggi Ferit Lunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ferit spinel bertipe $\mathrm{MO\cdot Fe_2O_3}$ menekan arus eddy secara alami tanpa perlu laminasi tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan resistivitas listrik dan polarisasi saturasi ferit MnZn serta NiZn terhadap baja silikon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan resistivitas: MnZn ($0{,}1\text{–}10\,\Omega\cdot\mathrm{m}$), NiZn ($10^5\text{–}10^7\,\Omega\cdot\mathrm{m}$), vs baja silikon ($4{,}8\times 10^{-7}\,\Omega\cdot\mathrm{m}$)</li>
    <li>Konsekuensi kerapatan fluks saturasi rendah ($J_s \approx 0{,}35\text{–}0{,}55\,\mathrm{T}$)</li>
    <li>Kemampuan dicetak menjadi bentuk geometri E, ETD, PQ, dan toroid utuh tanpa pemotongan lembar</li>
    <li>Sifat mekanis getas dan sensitivitas terhadap kejut termal serta retak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistivitas listrik DC $\rho_e$ ($\Omega\cdot\mathrm{m}$), massa jenis sinter $\rho \approx 4800\,\mathrm{kg/m^3}$, saturasi $B_s$ ($\mathrm{T}$), dan suhu Curie $T_C$ ($^\circ\mathrm{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan cepat keluarga ferit: (1) untuk frekuensi daya switching $20\,\mathrm{kHz}\text{–}1\,\mathrm{MHz}$, pilih <strong>MnZn</strong> ($B_s$ lebih tinggi dan rugi inti lebih rendah); (2) untuk frekuensi di atas $1\text{–}2\,\mathrm{MHz}$ atau aplikasi RF/EMI isolasi tinggi, pilih <strong>NiZn</strong> (resistivitas sangat tinggi dan $\mu'$ stabil lebih jauh) (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan resistivitas ferit MnZn ($2\,\Omega\cdot\mathrm{m}$) terhadap baja silikon ($4{,}8\times 10^{-7}\,\Omega\cdot\mathrm{m}$) menunjukkan rasio lebih dari $4 \times 10^6$ kali lipat! Oleh sebab itu, inti ferit padat setebal $10\,\mathrm{mm}$ pada $100\,\mathrm{kHz}$ masih memiliki rugi arus eddy klasik jauh lebih kecil daripada pelat baja $0{,}30\,\mathrm{mm}$ pada $50\,\mathrm{Hz}$. Latihan: Hitung massa sebuah inti toroid ferit bervolume $V = 25\,\mathrm{cm^3}$ dengan $\rho = 4800\,\mathrm{kg/m^3}$. Jawaban: $m = 25\times 10^{-6} \times 4800 = 0{,}120\,\mathrm{kg}$ ($120\,\mathrm{g}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses metalurgi serbuk dan sintering keramik di tanur (ranah Teknik Material).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan konsep kedalaman kulit (Bab 8) dan memperjelas posisi ferit vs baja silikon (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoperasikan inti ferit pada $B_m = 1{,}0\,\mathrm{T}$ layaknya baja silikon; inti akan langsung jenuh parah.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Inti Ferit Daya: Histeresis, Eddy, dan Rugi Residual</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga komponen rugi khas pada ferit frekuensi tinggi ($10\,\mathrm{kHz}$ hingga beberapa $\mathrm{MHz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pergeseran dominansi dari rugi histeresis ke rugi eddy/residual saat frekuensi ferit naik melewati $300\text{–}500\,\mathrm{kHz}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi histeresis tetap dominan di rentang $20\text{–}200\,\mathrm{kHz}$</li>
    <li>Peran batas butir (<em>grain boundary</em>) beresistivitas tinggi dalam membatasi arus eddy makroskopis</li>
    <li>Rugi residual (relaksasi dan resonansi dinding domain) yang melonjak di atas $500\,\mathrm{kHz}$</li>
    <li>Representasi katalog ferit dalam bentuk grafik $P_v$ ($\mathrm{kW/m^3}$ atau $\mathrm{mW/cm^3}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi volumetrik ferit $P_v = P_h + P_e + P_{\mathrm{res}}$, frekuensi crossover histeresis–eddy $f_x$, dan grade ferit daya tipikal (mis. N87, N97, 3C95, 3F3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis spektrum rugi ferit (Snelling, 1988): (1) baca grafik $P_v(B_m)$ pada beberapa kurva frekuensi dari katalog produsen; (2) perhatikan kemiringan log-log terhadap $B_m$ ($\beta \approx 2{,}4\text{–}2{,}9$ untuk ferit daya); (3) pilih grade rugi ultra-rendah (seperti seri frekuensi tinggi 3F3/N49) jika $f &gt; 300\,\mathrm{kHz}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ferit MnZn grade daya pada $100\,\mathrm{kHz}$ dan $0{,}10\,\mathrm{T}$ ($100^\circ\mathrm{C}$) memiliki $P_v \approx 80\,\mathrm{kW/m^3}$ ($80\,\mathrm{mW/cm^3}$). Jika $B_m$ dinaikkan ke $0{,}20\,\mathrm{T}$ dengan $\beta = 2{,}6$, maka $P_v' = 80 \times 2^{2{,}6} = 485\,\mathrm{kW/m^3}$ (naik lebih dari $6\times$ lipat!). Latihan: Jika $B_m$ diturunkan ke $0{,}05\,\mathrm{T}$ pada kondisi sama, berapakah $P_v$? Jawaban: $80 \times 0{,}5^{2{,}6} = 13{,}2\,\mathrm{kW/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan impedansi gulungan Litz atau <em>proximity effect</em> kawat tembaga (ranah Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Parameter $(C_m, \alpha, \beta)$ ferit menjadi masukan utama perhitungan non-sinusoidal di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksponen Steinmetz klasik baja ($\beta \approx 1{,}6$) untuk memprediksi rugi ferit MnZn ($\beta \approx 2{,}5\text{–}2{,}9$).</p>
  </details>
  <details>
  <summary><h3>C. Suhu Curie Rendah dan Penurunan $B_s$ Ferit terhadap Suhu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis batas suhu operasi kritis ferit yang jauh lebih rendah dibanding baja silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung margin fluks aman terhadap saturasi panas pada $100^\circ\mathrm{C}$ dan $120^\circ\mathrm{C}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu Curie tipikal ferit MnZn daya ($T_C \approx 200\text{–}250^\circ\mathrm{C}$) vs besi ($770^\circ\mathrm{C}$)</li>
    <li>Penurunan drastis $B_s$ ferit dari $\sim 0{,}50\,\mathrm{T}$ pada $25^\circ\mathrm{C}$ menjadi $\sim 0{,}38\text{–}0{,}40\,\mathrm{T}$ pada $100^\circ\mathrm{C}$</li>
    <li>Puncak Hopkinson pada permeabilitas awal sebelum jatuh ke $\mu_r = 1$ di $T_C$</li>
    <li>Aturan desain praktis membatasi suhu operasi maksimum inti ferit di $100\text{–}120^\circ\mathrm{C}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu Curie $T_C$ ($^\circ\mathrm{C}$), rapat fluks saturasi panas $B_s(T)$, dan margin saturasi $\Delta B = B_s(T_{\max}) - B_{\mathrm{pk}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan saturasi termal: (1) tentukan suhu inti maksimum terburuk $T_{\max}$ (misal $100^\circ\mathrm{C}$ atau $120^\circ\mathrm{C}$); (2) baca $B_s(T_{\max})$ dari lembar data (bukan nilai $25^\circ\mathrm{C}$!); (3) jaga puncak fluks $B_{\mathrm{pk}} \le 0{,}75\,B_s(T_{\max})$ untuk menghindari saturasi saat transien beban (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ferit MnZn memiliki $B_s = 0{,}51\,\mathrm{T}$ pada $25^\circ\mathrm{C}$ dan turun menjadi $0{,}39\,\mathrm{T}$ pada $100^\circ\mathrm{C}$. Bila perancang memakai $B_{\mathrm{pk}} = 0{,}35\,\mathrm{T}$ karena mengacu angka $25^\circ\mathrm{C}$, margin saturasi pada $100^\circ\mathrm{C}$ tinggal $0{,}04\,\mathrm{T}$ ($10\%$), sangat rawan jenuh! Batas aman $75\%$ pada $100^\circ\mathrm{C}$ adalah $0{,}29\,\mathrm{T}$. Latihan: Hitung margin persentase bila $B_{\mathrm{pk}} = 0{,}25\,\mathrm{T}$ dan $B_s(100^\circ\mathrm{C}) = 0{,}39\,\mathrm{T}$. Jawaban: $(0{,}39-0{,}25)/0{,}39 = 35{,}9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi fase magnetik orde kedua kritis di sekitar $T_C$ secara statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat batas desain termal pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $B_s$ ruang ($25^\circ\mathrm{C}$) dalam perancangan transformator yang bekerja panas di dalam penutup catu daya.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan Rugi Inti terhadap Suhu dan Fenomena Thermal Runaway</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme umpan balik positif ketika suhu ferit melampaui titik minimum rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kondisi stabilitas termal antara gradien daya rugi $dP_c/dT$ dan laju pembuangan panas $1/R_{\mathrm{th}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk parabola terbalik kurva $P_v(T)$ ferit MnZn dengan titik minimum sekitar $80\text{–}100^\circ\mathrm{C}$</li>
    <li>Area stabil ($dP_c/dT &lt; 0$): kenaikan suhu menurunkan rugi</li>
    <li>Area berisiko ($dP_c/dT &gt; 0$): kenaikan suhu menaikkan rugi</li>
    <li>Syarat stabilitas termal: $dP_c/dT &lt; 1/R_{\mathrm{th}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal inti ke lingkungan $R_{\mathrm{th}}$ ($\mathrm{K/W}$), laju pendinginan $G_{\mathrm{th}} = 1/R_{\mathrm{th}}$ ($\mathrm{W/K}$), dan gradien termal rugi $dP_c/dT$ ($\mathrm{W/K}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji stabilitas termal: (1) hitung volume inti $V_e$ dan kalikan kurva $P_v(T)$ dengan $V_e$ untuk mendapat $P_c(T)$; (2) hitung kemiringan $dP_c/dT$ pada suhu kerja yang diperkirakan; (3) bandingkan dengan $1/R_{\mathrm{th}}$; jika $dP_c/dT \ge 1/R_{\mathrm{th}}$, <em>thermal runaway</em> pasti terjadi dan pendinginan wajib ditingkatkan (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti ferit bervolume $50\,\mathrm{cm^3}$ memiliki $R_{\mathrm{th}} = 10\,\mathrm{K/W}$ ($G_{\mathrm{th}} = 0{,}10\,\mathrm{W/K}$). Pada $115^\circ\mathrm{C}$, kemiringan rugi volumetrik adalah $+5\,\mathrm{mW/(cm^3\cdot K)}$, sehingga $dP_c/dT = 50 \times 0{,}005 = 0{,}25\,\mathrm{W/K} &gt; 0{,}10\,\mathrm{W/K}$. Titik ini <strong>tidak stabil</strong> dan akan memanas terus hingga jenuh/rusak! Latihan: Berapa nilai $R_{\mathrm{th}}$ maksimum agar titik tersebut stabil? Jawaban: $R_{\mathrm{th}} &lt; 1/0{,}25 = 4{,}0\,\mathrm{K/W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis termal transien dengan kapasitas panas dibahas lebih lanjut pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 5E (suhu Steinmetz) ke analisis kestabilan sistem inti.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan suhu operasi ferit selalu menurunkan rugi inti; hanya benar sampai titik minimum ($80\text{–}100^\circ\mathrm{C}$).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ferit MnZn versus NiZn pada Berbagai Pita Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta komparasi terstruktur agar perancang tidak salah memilih sub-keluarga ferit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara MnZn dan NiZn berdasarkan frekuensi kerja, target permeabilitas, dan risiko arus eddy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang frekuensi optimal MnZn ($10\,\mathrm{kHz}\text{–}1\,\mathrm{MHz}$) vs NiZn ($1\,\mathrm{MHz}\text{–}100\,\mathrm{MHz}$)</li>
    <li>Permeabilitas awal MnZn ($1000\text{–}10\,000$) vs NiZn ($10\text{–}1000$)</li>
    <li>Risiko kapasitansi parasitik antar-lilitan bila lilitan menyentuh langsung inti MnZn yang semi-konduktif</li>
    <li>Kebutuhan isolasi tambahan pada MnZn vs kemudahan lilitan langsung pada NiZn</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas awal $\mu_i$, frekuensi puncak kerugian, resistivitas $\rho_e$, dan tegangan tembus isolasi inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan cepat: (1) periksa frekuensi fundamental $f$: bila $f &lt; 500\,\mathrm{kHz}$, hampir selalu pilih MnZn; (2) bila $f &gt; 2\,\mathrm{MHz}$ dan daya rendah–menengah, pilih NiZn; (3) di zona abu-abu ($0{,}5\text{–}2\,\mathrm{MHz}$), bandingkan produk rugi $P_v$ pada $B_m$ kerja dan kebutuhan isolasi tegangan tinggi (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator <em>isolated gate driver</em> $200\,\mathrm{kHz}$ membutuhkan rugi rendah dan permeabilitas tinggi ($\mu_i \approx 2500$), maka MnZn (mis. N87) unggul dengan memakai bobin isolasi. Sebaliknya, balun RF $15\,\mathrm{MHz}$ membutuhkan resistivitas ultra-tinggi agar tidak membebani saluran, maka NiZn (mis. 4C65, $\mu_i \approx 125$) menjadi pilihan tepat. Latihan: Mengapa MnZn tidak aman dililiti kawat berenamel tipis tanpa pelapis ekstra untuk aplikasi tegangan tinggi? Jawaban: Karena resistivitasnya relatif rendah ($0{,}1\text{–}10\,\Omega\cdot\mathrm{m}$), sehingga inti bertindak seperti elektroda semi-konduktif yang dapat memicu peluahan korona atau tembus isolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ferit heksagonal keras (magnet permanen barium/strontium ferit).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan lintas kelas dengan amorf/nanokristalin di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan inti MnZn permeabilitas $10\,000$ untuk trafo RF $10\,\mathrm{MHz}$ dengan harapan induktansi besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Paduan Amorf dan Nanokristalin sebagai Alternatif Rugi Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan sifat rugi inti ultra-rendah dari pita kaca logam amorf berbasis Fe dan paduan nanokristalin, beserta trade-off mekanis dan faktor tumpuknya.</p>
  <details>
  <summary><h3>A. Struktur Amorf (Metallic Glass) dan Koersivitas Ultra-Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketiadaan batas butir kristal dan ketebalan pita $25\,\mu\mathrm{m}$ memangkas rugi histeresis maupun arus eddy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan koersivitas, resistivitas, dan rugi inti paduan amorf berbasis Fe (`Fe-Si-B`) terhadap baja GOES.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembekuan cepat (<em>melt spinning</em>) menghasilkan pita tipis $20\text{–}30\,\mu\mathrm{m}$ tanpa struktur kristal panjang</li>
    <li>Ketiadaan anisotropi magnetokristalin menekan $H_c$ hingga $2\text{–}5\,\mathrm{A/m}$</li>
    <li>Resistivitas tinggi ($\sim 1{,}3\,\mu\Omega\cdot\mathrm{m}$, hampir $3\times$ baja silikon)</li>
    <li>Rugi inti $50\,\mathrm{Hz}$ hanya $\sim 0{,}20\text{–}0{,}25\,\mathrm{W/kg}$ pada $1{,}35\,\mathrm{T}$ (sekitar $70\text{–}75\%$ lebih rendah dari GOES standar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan pita amorf $d \approx 25\,\mu\mathrm{m}$, massa jenis $\rho \approx 7180\,\mathrm{kg/m^3}$, saturasi $B_s \approx 1{,}56\,\mathrm{T}$, dan faktor tumpuk $k_s \approx 0{,}82\text{–}0{,}86$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan langsung terhadap GOES: (1) perhatikan batas saturasi amorf lebih rendah ($1{,}56\,\mathrm{T}$ vs $2{,}0\,\mathrm{T}$), sehingga $B_m$ operasi biasanya dibatasi di $1{,}30\text{–}1{,}35\,\mathrm{T}$; (2) masukkan penalti faktor tumpuk $k_s \approx 0{,}82$; (3) hitung kenaikan luas penampang bruto inti yang diperlukan untuk fluks sama (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fluks yang sama, mengganti baja GOES ($B_m = 1{,}65\,\mathrm{T}, k_s = 0{,}96$) dengan paduan amorf ($B_m = 1{,}32\,\mathrm{T}, k_s = 0{,}82$) memerlukan rasio luas bruto $\frac{A_{\mathrm{amorf}}}{A_{\mathrm{GOES}}} = \frac{1{,}65 \times 0{,}96}{1{,}32 \times 0{,}82} = 1{,}46$ ($46\%$ lebih besar secara geometris). Latihan: Jika massa inti amorf $100\,\mathrm{kg}$ memiliki $P_{\mathrm{sp}} = 0{,}22\,\mathrm{W/kg}$, bandingkan rugi intinya dengan inti GOES $100\,\mathrm{kg}$ berrugi $0{,}90\,\mathrm{W/kg}$. Jawaban: Amorf $22\,\mathrm{W}$ vs GOES $90\,\mathrm{W}$ (hemat $68\,\mathrm{W}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan detail metalurgi pembekuan cepat $10^6\,\mathrm{K/s}$ (ranah Ilmu Material).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan konsep faktor tumpuk (Bab 10B) dan menyiapkan bahan perbandingan awal untuk studi kasus penuh Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan rugi per kg amorf dengan GOES pada $B_m = 1{,}7\,\mathrm{T}$; amorf sudah masuk saturasi dalam pada $1{,}7\,\mathrm{T}$.</p>
  </details>
  <details>
  <summary><h3>B. Paduan Nanokristalin (Finemet / Fe-Cu-Nb-Si-B) untuk Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan gabungan antara $B_s$ tinggi ($\sim 1{,}25\,\mathrm{T}$) dan permeabilitas ultra-tinggi paduan nanokristalin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memposisikan paduan nanokristalin sebagai jembatan antara amorf berbasis Fe dan ferit MnZn pada rentang $1\text{–}100\,\mathrm{kHz}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur butir ultra-halus ($10\text{–}15\,\mathrm{nm}$) tertanam dalam matriks amorf</li>
    <li>Perataan anisotropi acak menghasilkan koersivitas sangat rendah ($&lt; 1\,\mathrm{A/m}$) dan $\mu_r$ hingga $10^5$</li>
    <li>Rugi inti jauh lebih rendah dari ferit pada $20\text{–}50\,\mathrm{kHz}$ dengan $B_s \approx 1{,}25\,\mathrm{T}$</li>
    <li>Aplikasi khas: <em>common-mode choke</em> dan transformator daya frekuensi menengah yang ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi saturasi $J_s \approx 1{,}25\,\mathrm{T}$, resistivitas $\rho_e \approx 1{,}15\,\mu\Omega\cdot\mathrm{m}$, ketebalan pita $18\text{–}22\,\mu\mathrm{m}$, dan suhu Curie $T_C \approx 570^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi terhadap ferit MnZn (Jiles, 2015): (1) periksa apakah volume inti ferit terlalu besar akibat batas $B_s(100^\circ\mathrm{C}) \approx 0{,}39\,\mathrm{T}$; (2) di rentang $10\text{–}50\,\mathrm{kHz}$, nanokristalin sanggup bekerja di $0{,}3\text{–}0{,}6\,\mathrm{T}$ sehingga ukuran inti bisa jauh lebih ringkas; (3) di atas $100\,\mathrm{kHz}$, periksa kenaikan rugi arus eddy pita $18\,\mu\mathrm{m}$ dibanding ferit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $20\,\mathrm{kHz}$ dan $B_m = 0{,}30\,\mathrm{T}$, inti nanokristalin dapat bekerja jauh di bawah $B_s = 1{,}25\,\mathrm{T}$ dengan rugi spesifik sekitar $15\text{–}25\,\mathrm{W/kg}$ ($110\text{–}180\,\mathrm{kW/m^3}$), sedangkan ferit MnZn biasa sudah sangat dekat dengan saturasi termalnya pada $100^\circ\mathrm{C}$. Latihan: Hitung kedalaman kulit $\delta$ pita nanokristalin ($\rho_e = 1{,}15\,\mu\Omega\cdot\mathrm{m}, \mu_r = 20\,000$) pada $f = 20\,\mathrm{kHz}$. Jawaban: $\delta = \sqrt{1{,}15\times 10^{-6}/(\pi\cdot 2\times 10^4\cdot 4\pi\times 10^{-7}\cdot 2\times 10^4)} = 27{,}0\,\mu\mathrm{m}$ (lebih tebal dari pita $18\,\mu\mathrm{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model anisotropi acak Herzer ($K_{\mathrm{eff}} \propto D^6$) secara mikroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum material dari baja silikon (Bab 11) dan ferit (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai inti nanokristalin murni tanpa celah udara untuk induktor ber-bias DC tinggi; permeabilitasnya yang sangat tinggi membuatnya mudah jenuh oleh komponen DC kecil.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Stres Mekanis dan Kerapuhan Pita Amorf/Nanokristalin</h3></summary>
  <p><strong>Catatan:</strong> Mengulas tantangan praktis pemrosesan mekanis inti pita ultra-tipis dalam fabrikasi transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi risiko degradasi rugi inti dan pematahan pita akibat gaya penjepit atau getaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapuhan pita pasca-anil akibat relaksasi struktur dan ketipisan $20\,\mu\mathrm{m}$</li>
    <li>Sensitivitas magnetostriksi positif tinggi ($\lambda_s \approx 27\,\mathrm{ppm}$) pada amorf berbasis Fe</li>
    <li>Kenaikan rugi inti hingga $20\text{–}50\%$ bila inti amorf dijepit terlalu kencang</li>
    <li>Penggunaan rumah pelindung (epoxy coating / <em>protective core box</em>) dan konstruksi inti gulung (<em>wound core</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Magnetostriksi saturasi $\lambda_s$ ($\mathrm{ppm}$), sensitivitas stres $\Delta P_c / \Delta \sigma_m$, dan gaya tekan perakitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perlindungan inti pita tipis: (1) gunakan inti dalam bentuk toroid atau <em>C-core</em> terimpregnasi ringan di dalam kotak plastik; (2) hindari baut tekan langsung pada muka pita; (3) periksa kesesuaian koefisien ekspansi termal wadah terhadap inti agar tidak menjepit saat suhu naik (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti distribusi amorf yang awalnya memiliki $P_0 = 80\,\mathrm{W}$ saat tanpa beban dapat melonjak menjadi $108\,\mathrm{W}$ ($+35\%$) bila belitan lilitan kawat tembaga terlalu ketat menekan dinding inti. Latihan: Mengapa nanokristalin ($\lambda_s \approx 0$) jauh kurang peka terhadap stres penjepit dibandingkan amorf berbasis Fe ($\lambda_s \approx 27\,\mathrm{ppm}$)? Jawaban: Karena energi magnetoelastik sebanding dengan $\lambda_s \sigma_m$, sehingga $\lambda_s \approx 0$ meniadakan pergeseran loop akibat tekanan mekanis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan tegangan sisa pembekuan pita secara kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan praktis yang membatasi adopsi amorf pada inti transformator sangat besar (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan inti amorf setangguh baja silikon $0{,}30\,\mathrm{mm}$ saat pemotongan dan pengencangan mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kualitatif Rugi Inti Lintas Empat Kelas Material</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan peta posisi baja silikon, amorf, nanokristalin, dan ferit berdasarkan frekuensi kerja dan kerapatan fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan empat kelas material inti ke dalam wilayah frekuensi optimalnya tanpa tumpang tindih dengan studi kasus penuh Buku 17.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominansi baja GOES pada $50/60\,\mathrm{Hz}$ ($B_m = 1{,}5\text{–}1{,}7\,\mathrm{T}$, biaya rendah, $B_s$ tinggi)</li>
    <li>Keunggulan amorf pada transformator distribusi $50/60\,\mathrm{Hz}$ berbeban ringan (rugi tanpa beban sangat kecil)</li>
    <li>Keunggulan nanokristalin pada $1\text{–}50\,\mathrm{kHz}$ ($B_m = 0{,}2\text{–}0{,}6\,\mathrm{T}$)</li>
    <li>Dominansi ferit MnZn/NiZn di atas $50\,\mathrm{kHz}$ hingga puluhan $\mathrm{MHz}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan ringkas: $B_s$ ($\mathrm{T}$), $\rho_e$ ($\mu\Omega\cdot\mathrm{m}$), $k_s$, ketebalan tipikal, dan rentang frekuensi ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan awal: (1) kunci frekuensi fundamental sistem; (2) eliminasi kelas material yang memiliki $d_{\mathrm{komersial}} &gt; 2\delta$; (3) periksa apakah $B_s(T_{\max})$ memenuhi target kerapatan daya; (4) serahkan perhitungan <em>trade-off</em> biaya penuh ke Buku 17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inti harus bekerja pada $50\,\mathrm{Hz}$ dengan target rugi tanpa beban serendah mungkin dan beban harian rata-rata hanya $25\%$. Amorf unggul secara efisiensi energi atas GOES. Untuk konverter DC–DC $250\,\mathrm{kHz}$, ferit MnZn unggul secara biaya dan kepraktisan dibanding nanokristalin. Latihan: Kelas material manakah yang memiliki resistivitas DC paling tinggi? Jawaban: Ferit NiZn ($10^5\text{–}10^7\,\Omega\cdot\mathrm{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat analisis finansial <em>total cost of ownership</em> (TCO) lintas 20 tahun; detail integrasi penuh berada pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 11, 12, dan 13 sebelum masuk ke eksitasi non-sinusoidal Bab 14. Sumber: Cullity &amp; Graham (2009); Snelling (1988); Jiles (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih satu material "terbaik mutlak" tanpa menyebutkan frekuensi dan rapat fluks kerjanya.</p>
  </details>
  <details>
  <summary><h3>E. Penuaan Termal dan Stabilitas Jangka Panjang Amorf/Nanokristalin</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji potensi pergeseran sifat magnetik jika pita kaca logam dioperasikan terlalu dekat suhu kristalisasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas suhu operasi kontinu inti amorf ($\sim 150^\circ\mathrm{C}$) terhadap suhu kristalisasi ($\sim 500^\circ\mathrm{C}$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda suhu kristalisasi ($T_x \approx 500\text{–}550^\circ\mathrm{C}$) dengan batas operasi kontinu ($120\text{–}150^\circ\mathrm{C}$)</li>
    <li>Stabilisasi stres dan perubahan permeabilitas akibat penuaan suhu rendah</li>
    <li>Pentingnya suhu operasi maksimum insulasi lilitan sebagai batas pertama sistem</li>
    <li>Perbandingan stabilitas jangka panjang terhadap penuaan baja silikon (efek karbida/nitrida)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu kristalisasi $T_x$ ($^\circ\mathrm{C}$), suhu operasi kontinu maksimum $T_{\mathrm{op,\max}}$ ($^\circ\mathrm{C}$), dan laju kenaikan rugi penuaan $\Delta P_c / P_c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan keandalan: (1) pastikan suhu inti <em>hot-spot</em> selalu $\le T_{\mathrm{op,\max}}$ katalog (biasanya $150^\circ\mathrm{C}$ untuk amorf/nanokristalin dan $100\text{–}120^\circ\mathrm{C}$ untuk ferit daya); (2) pastikan baja silikon bebas kotoran karbon/nitrogen berlebihan agar tidak mengalami <em>magnetic aging</em> (Bozorth, 1993).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti transformator distribusi amorf dioperasikan pada suhu rata-rata $90^\circ\mathrm{C}$ dan puncak $115^\circ\mathrm{C}$. Nilai ini masih memiliki margin sangat lebar di bawah $T_C \approx 415^\circ\mathrm{C}$ dan $T_x \approx 510^\circ\mathrm{C}$ sehingga struktur amorfnya stabil selama $&gt; 30$ tahun. Latihan: Apa yang akan terjadi jika inti amorf tak sengaja dipanaskan hingga $550^\circ\mathrm{C}$ selama beberapa menit? Jawaban: Terjadi kristalisasi tak terkendali yang membuat pita sangat getas dan rugi intinya melonjak drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kinetika kristalisasi Arrhenius atau uji percepatan umur (ALT).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter batas aman suhu pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas suhu operasi inti amorf sama dengan suhu kristalisasinya ($500^\circ\mathrm{C}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Rugi Inti pada Eksitasi Non-Sinusoidal dan Bias DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas perhitungan rugi inti ke kondisi nyata konverter daya dan transformator modern: gelombang tegangan kotak/PWM, harmonik jaringan, serta offset arus searah (bias DC).</p>
  <details>
  <summary><h3>A. Generalized Steinmetz Equation (GSE) dan Improved GSE (iGSE)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode modern Venkatachalam et al. (2002) untuk memprediksi rugi inti gelombang non-sinusoidal hanya dari parameter katalog $(C_m, \alpha, \beta)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus <strong>iGSE</strong> pada gelombang fluks segitiga simetris dan asimetris (dengan <em>duty cycle</em> $D$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan kegagalan Steinmetz standar (SE) dan <em>Modified Steinmetz Equation</em> (MSE) pada gelombang dengan <em>dead time</em></li>
    <li>Formulasi <strong>iGSE</strong>: $P_v = \frac{1}{T}\int_0^T k_i \left|\frac{dB}{dt}\right|^{\alpha} (\Delta B)^{\beta - \alpha}\,dt$</li>
    <li>Konstanta $k_i = \frac{C_m}{(2\pi)^{\alpha - 1}\int_0^{2\pi} |\cos\theta|^{\alpha} 2^{\beta - \alpha}\,d\theta}$</li>
    <li>Pembagian gelombang kompleks menjadi loop mayor dan loop minor tersarang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Steinmetz sinusoidal $(C_m, \alpha, \beta)$, ayunan fluks puncak-ke-puncak $\Delta B = B_{\max} - B_{\min}$ ($\mathrm{T}$), laju fluks $|dB/dt|$ ($\mathrm{T/s}$), dan <em>duty cycle</em> $D$ ($0 &lt; D &lt; 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan iGSE untuk gelombang tegangan kotak tak simetris (fluks segitiga dengan waktu naik $D T$ dan waktu turun $(1-D)T$) (Venkatachalam et al., 2002): (1) hitung $k_i$ dari $(\alpha, \beta)$ (pendekatan numerik praktis tersedia di literatur atau Python); (2) pada segmen naik $|dB/dt| = \frac{\Delta B}{D T}$ dan pada segmen turun $|dB/dt| = \frac{\Delta B}{(1-D)T}$; (3) integrasikan rata-rata periode sehingga diperoleh $P_v = k_i f^{\alpha} (\Delta B)^{\beta} [D^{1-\alpha} + (1-D)^{1-\alpha}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk gelombang segitiga simetris ($D=0{,}5$) dengan $\alpha = 1{,}5$, faktor kurung $[0{,}5^{-0{,}5} + 0{,}5^{-0{,}5}] = 2{,}8284$. Jika <em>duty cycle</em> menjadi ekstrem ($D=0{,}2$), faktor kurungnya melonjak menjadi $[0{,}2^{-0{,}5} + 0{,}8^{-0{,}5}] = 2{,}2361 + 1{,}1180 = 3{,}3541$, atau naik $18{,}6\%$ pada $f$ dan $\Delta B$ yang persis sama! Latihan: Hitung faktor kurung untuk $D = 0{,}1$ dengan $\alpha = 1{,}5$. Jawaban: $0{,}1^{-0{,}5} + 0{,}9^{-0{,}5} = 3{,}1623 + 1{,}0541 = 4{,}2164$ ($+49{,}1\%$ dibanding $D=0{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan efek relaksasi fluks selama periode tegangan nol (<em>dead time</em>) yang ditangani oleh $\mathrm{i^2GSE}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan parameter $(C_m, \alpha, \beta)$ dari Bab 5 dan menyiapkan kasus konverter pada Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Steinmetz sinusoidal murni untuk memprediksi rugi inti transformator <em>flyback</em> dengan <em>duty cycle</em> kecil ($D = 0{,}1\text{–}0{,}2$).</p>
  </details>
  <details>
  <summary><h3>B. Rugi Inti Akibat Harmonik Tegangan pada Jaringan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak harmonik orde ke-$h$ (khususnya $h=3, 5, 7$) pada transformator daya di jaringan non-linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan faktor rugi inti akibat distorsi harmonik total (THD) tegangan primer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan amplitudo fluks harmonik $B_h = B_1 \cdot (V_h / (h V_1))$ dari hukum Faraday</li>
    <li>Mengapa harmonik tegangan kecil menghasilkan fluks harmonik jauh lebih kecil (karena dibagi $h$)</li>
    <li>Namun, laju perubahan fluks $dB_h/dt$ sebanding dengan $V_h$ sehingga rugi arus eddy tetap terdongkrak</li>
    <li>Perbedaan drastis antara efek harmonik <strong>tegangan</strong> (pada inti) dan harmonik <strong>arus</strong> (pada tembaga)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde harmonik $h$, komponen tegangan $V_h$ ($\mathrm{V}$), rapat fluks harmonik $B_h = \frac{V_h}{h V_1} B_1$, dan faktor rugi harmonik arus eddy $F_{ec} = \sum_{h=1}^H (V_h/V_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi (IEC TR 62383): (1) uraikan spektrum tegangan primer menjadi komponen fundamental $V_1$ dan harmonik $V_h$; (2) hitung $B_h = B_1 (V_h/(h V_1))$; (3) evaluasi tambahan rugi arus eddy klasik via $\sum (V_h/V_1)^2$ karena $h^2 B_h^2 \propto V_h^2$; (4) jika gelombang memicu loop minor baru pada $B(t)$, hitung kontribusi histeresis ekstra.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator mendapat tegangan dengan harmonik ke-5 sebesar $V_5/V_1 = 10\%$ ($0{,}10$) dan harmonik ke-7 sebesar $V_7/V_1 = 7\%$ ($0{,}07$). Fluks harmonik ke-5 hanya $0{,}10/5 = 2{,}0\%$ dari $B_1$, dan ke-7 hanya $1{,}0\%$. Namun tambahan rugi arus eddy klasiknya adalah $(0{,}10^2 + 0{,}07^2) = 1{,}49\%$. Latihan: Jika $V_3/V_1 = 20\%$, berapakah $B_3/B_1$ dan persentase tambahan rugi eddy klasiknya? Jawaban: $B_3/B_1 = 6{,}67\%$; tambahan eddy $= 0{,}20^2 = 4{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung faktor K (<em>K-factor</em>) untuk rugi belitan tembaga akibat harmonik arus beban (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung konsep faktor bentuk $F_f$ pada Bab 7D. Sumber: Fiorillo (2004); Venkatachalam et al. (2002).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus <em>K-factor</em> arus harmonik untuk memperkirakan rugi inti; rugi inti ditentukan oleh spektrum tegangan (fluks), bukan arus beban.</p>
  </details>
  <details>
  <summary><h3>C. Efek Bias Arus Searah (DC Bias) pada Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana komponen medan DC kecil menggeser loop minor ke daerah saturasi asimetris dan melipatgandakan rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah perubahan rugi inti saat inti mengalami bias DC ($H_{\mathrm{DC}}$) dan mengenali batas aman $H_{\mathrm{DC}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal bias DC: ketidakseimbangan arus primer inverter, arus geomagnetik (GIC), atau topologi konverter searah</li>
    <li>Pergeseran loop minor dari pusat asal ke bahu kurva saturasi</li>
    <li>Kenaikan tajam arus magnetisasi dan lonjakan harmonik genap ($2f, 4f$)</li>
    <li>Fenomena naiknya rugi histeresis per siklus meskipun $\Delta B$ AC tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat medan bias DC $H_{\mathrm{DC}}$ ($\mathrm{A/m}$), ayunan fluks AC $\Delta B_{\mathrm{AC}}$, dan faktor pengali rugi bias DC $k_{\mathrm{DC}}(H_{\mathrm{DC}}) = P_v(H_{\mathrm{DC}})/P_v(0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi (Fiorillo, 2004; Venkatachalam et al., 2002): (1) hitung $H_{\mathrm{DC}} = N_1 I_{\mathrm{DC}} / l_e$; (2) periksa apakah $B(H_{\mathrm{DC}}) + \frac{1}{2}\Delta B_{\mathrm{AC}}$ mendekati atau melewati lutut saturasi; (3) bila masuk zona lutut, kalikan rugi AC dengan faktor empiris $k_{\mathrm{DC}}$ dari kurva uji produsen atau simulasikan loop minor via model Preisach.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja GOES pada $50\,\mathrm{Hz}$ diuji pada $B_{\mathrm{AC}} = 1{,}5\,\mathrm{T}$. Saat ditambahkan bias kecil $H_{\mathrm{DC}} = 20\,\mathrm{A/m}$, puncak fluks setengah siklus naik mendekati $1{,}85\,\mathrm{T}$ sehingga arus puncak magnetisasi dapat melonjak $&gt; 3\times$ dan rugi inti naik $25\text{–}60\%$. Latihan: Jika $N_1 = 200$ lilitan dan $l_e = 0{,}40\,\mathrm{m}$, berapa $H_{\mathrm{DC}}$ yang ditimbulkan arus DC kecil $I_{\mathrm{DC}} = 0{,}10\,\mathrm{A}$? Jawaban: $H_{\mathrm{DC}} = (200 \times 0{,}10)/0{,}40 = 50\,\mathrm{A/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan sistem kompensasi bias DC aktif berbasis elektronik daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas praktis loop minor asimetris dari Bab 3D dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bias DC tidak menimbulkan rugi inti tambahan karena $dB_{\mathrm{DC}}/dt = 0$; secara tidak langsung ia menggeser titik kerja ke zona rugi non-linear jauh lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Relaksasi Magnetik selama Dead Time (i2GSE)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa jeda tegangan nol (<em>dead time</em>) pada sinyal switching dapat menambah rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi kapan metode iGSE perlu diperluas ke $\mathrm{i^2GSE}$ akibat relaksasi domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku tegangan nol pada konverter <em>half-bridge/full-bridge</em> dan <em>phase-shift</em></li>
    <li>Pelepasan sebagian energi domain saat $dB/dt = 0$ selama jeda waktu $t_{\mathrm{off}}$</li>
    <li>Penyempitan celah teori antara iGSE standar dan pengukuran kalorimetrik</li>
    <li>Suku koreksi relaksasi tambahan pada $\mathrm{i^2GSE}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi <em>dead time</em> $t_r$ ($\mathrm{s}$), konstanta waktu relaksasi $\tau$ ($\mathrm{s}$), dan suku koreksi $P_{rl}$ ($\mathrm{W/m^3}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi awal: (1) periksa apakah siklus kerja memiliki jeda tegangan nol panjang ($t_r$ sebanding dengan waktu pulsa aktif); (2) hitung rugi dengan iGSE standar; (3) tambahkan margin desain $+10\%\text{–}20\%$ jika data konstanta relaksasi $\tau$ bahan tidak tersedia di katalog (Venkatachalam et al., 2002; literatur lanjutan Mühlethaler et al.).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator switching bekerja di $100\,\mathrm{kHz}$ (periode $10\,\mu\mathrm{s}$) dengan pulsa aktif $+V$ selama $2\,\mu\mathrm{s}$, jeda nol $3\,\mu\mathrm{s}$, pulsa $-V$ selama $2\,\mu\mathrm{s}$, dan jeda nol $3\,\mu\mathrm{s}$. Pada jeda nol tersebut, fluks tidak benar-benar diam tanpa rugi pada ferit MnZn; uji eksperimen menunjukkan rugi bisa $5\text{–}15\%$ lebih tinggi dari prediksi iGSE murni. Latihan: Berapa persentase durasi total jeda tegangan nol pada satu periode contoh tersebut? Jawaban: $(3+3)/10 \times 100\% = 60\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan konstanta relaksasi empiris spesifik tiap grade ferit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan iGSE pada Subbab 14A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap segmen waktu dengan $dB/dt = 0$ pasti menyumbang rugi tepat nol pada semua bahan ferit daya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Metode Prediksi Rugi Non-Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, kebutuhan data, dan kemudahan implementasi dari pendekatan SE, MSE, GSE, iGSE, dan Bertotti domain waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat hitung rugi non-sinusoidal yang paling sesuai dengan jenis bahan dan bentuk gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan input: parameter Steinmetz $(C_m, \alpha, \beta)$ vs parameter Bertotti $(k_h, k_e, k_{ex})$</li>
    <li>Kesesuaian untuk ferit (iGSE unggul) vs baja silikon laminasi (Bertotti domain waktu unggul)</li>
    <li>Penanganan loop minor tersarang dengan algoritma pemisahan rekursif</li>
    <li>Verifikasi akhir wajib dengan uji laboratorium jika toleransi rugi $&lt; \pm 10\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat akurasi relatif, kebutuhan parameter katalog, dan kompatibilitas terhadap gelombang dengan <em>duty cycle</em> ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemilihan metode: (1) bahan ferit + data Steinmetz → gunakan <strong>iGSE</strong>; (2) baja silikon/amorf + data pemisahan Bertotti → gunakan <strong>Bertotti domain waktu</strong>; (3) jika terdapat bias DC besar atau loop asimetris kompleks → verifikasi langsung dengan metode kalorimetrik/wattmeter (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memprediksi rugi inti ferit pada konverter <em>buck</em> $150\,\mathrm{kHz}, D=0{,}35$, gunakan iGSE karena hanya butuh $(C_m, \alpha, \beta)$ dari lembar data. Untuk inti baja silikon $0{,}30\,\mathrm{mm}$ di bawah inverter PWM $4\,\mathrm{kHz}$, Bertotti domain waktu memisahkan $P_{ec}$ dan $P_{ex}$ lebih akurat. Latihan: Mengapa MSE (<em>Modified Steinmetz Equation</em>) kurang disukai dibanding iGSE untuk tegangan nol lama? Jawaban: Karena frekuensi ekuivalen $f_{\mathrm{eq}}$ pada MSE dapat jatuh terlalu jauh dan tidak konsisten saat gelombang memiliki jeda nol panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan sintesis metodologi Bab 14 sebelum masuk ke karakterisasi laboratorium Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan verifikasi silang terhadap alat ukur nyata di Bab 15. Sumber: Venkatachalam et al. (2002); Bertotti (1988).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu rumus pendekatan tanpa pernah memeriksa apakah gelombang memiliki loop minor tersarang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Karakterisasi Laboratorium: Rangka Epstein, SST, dan Toroid</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metode pengukuran baku internasional seri IEC 60404 untuk menentukan kurva B–H dan rugi inti spesifik ($\mathrm{W/kg}$), lengkap dengan sumber galatnya.</p>
  <details>
  <summary><h3>A. Pengukuran Standar dengan Rangka Epstein 25 cm (IEC 60404-2)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi, ukuran sampel, dan prinsip kerja rangka Epstein sebagai acuan global baja listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa efektif sampel dan panjang lintasan magnetik konvensional pada rangka Epstein $25\,\mathrm{cm}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan 4 kumparan persegi membentuk jalur magnetik tertutup dengan sudut tumpang-tindih (<em>double-lapped corners</em>)</li>
    <li>Dimensi standar strip uji: lebar $30\,\mathrm{mm}$ dan panjang $280\text{–}320\,\mathrm{mm}$</li>
    <li>Konvensi panjang lintasan magnetik efektif baku $l_m = 0{,}94\,\mathrm{m}$</li>
    <li>Batas toleransi faktor bentuk gelombang tegangan sekunder ($F_f = 1{,}111 \pm 1\%$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa total sampel $m$ ($\mathrm{kg}$), panjang strip $l_s$ ($\mathrm{m}$), panjang lintasan efektif konvensional $l_m = 0{,}94\,\mathrm{m}$, dan massa efektif $m_e = m \cdot \frac{l_m}{4 l_s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan standar (IEC 60404-2:1996+AMD1:2008): (1) timbang massa total seluruh strip $m$ (kelipatan 4 lembar, mis. 24 atau 28 lembar); (2) hitung massa efektif $m_e = m \frac{0{,}94}{4 l_s}$; (3) ukur daya aktif total $P_w$ pada wattmeter (dikurangi daya kumparan tegangan sekunder); (4) hitung rugi spesifik $P_{\mathrm{sp}} = P_w / m_e$ ($\mathrm{W/kg}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian memakai 24 strip panjang $l_s = 0{,}30\,\mathrm{m}$ dengan massa total $m = 0{,}50\,\mathrm{kg}$. Panjang total jalur strip adalah $4 \times 0{,}30 = 1{,}20\,\mathrm{m}$, sehingga massa efektifnya $m_e = 0{,}50 \times (0{,}94/1{,}20) = 0{,}3917\,\mathrm{kg}$. Jika daya aktif bersih wattmeter adalah $P_w = 0{,}47\,\mathrm{W}$, maka $P_{\mathrm{sp}} = 0{,}47 / 0{,}3917 = 1{,}20\,\mathrm{W/kg}$. Latihan: Hitung $m_e$ bila panjang strip adalah $l_s = 0{,}28\,\mathrm{m}$ dan $m = 0{,}56\,\mathrm{kg}$. Jawaban: $m_e = 0{,}56 \times (0{,}94/1{,}12) = 0{,}470\,\mathrm{kg}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi penguat umpan balik digital pengontrol bentuk gelombang sinus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar acuan pembacaan data katalog baja silikon di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi daya terukur wattmeter dengan massa total $m$, bukan massa efektif $m_e$, sehingga hasil rugi spesifik salah hingga $\sim 20\%$.</p>
  </details>
  <details>
  <summary><h3>B. Single Sheet Tester (SST) menurut IEC 60404-3:2022</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan keunggulan uji lembaran tunggal dibanding rangka Epstein dalam efisiensi waktu potong dan sampel baja GOES modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan geometri, ukuran sampel ($500\,\mathrm{mm}\times 500\,\mathrm{mm}$), dan koreksi kalibrasi SST terhadap Epstein.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi dua <em>yoke</em> magnetik berpenampang besar di atas dan bawah satu lembaran tunggal</li>
    <li>Keuntungan: tidak memerlukan pemotongan puluhan strip sempit sehingga efek rusak tepi berkurang drastis</li>
    <li>Ketidakseragaman kecil panjang jalur efektif yang memerlukan kalibrasi silang dengan Epstein</li>
    <li>Pembaruan edisi <strong>IEC 60404-3:2022</strong> (termasuk kompensasi fluks udara numerik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi standar lembar SST $500\,\mathrm{mm} \times 500\,\mathrm{mm}$, panjang jalur magnetik nominal $l_m = 0{,}45\,\mathrm{m}$, dan luas penampang $A = m/(\rho l_s)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi (IEC 60404-3:2022): (1) pastikan lembaran datar bebas tekukan; (2) letakkan di antara dua <em>yoke</em> C ganda dengan celah minimal; (3) aktifkan kompensasi fluks udara pada lilitan sekunder (karena ruang dalam kumparan jauh lebih besar daripada tebal lembaran); (4) catat $P_{\mathrm{sp}}$ pada $F_f = 1{,}111 \pm 1\%$ dan bandingkan dengan kurva referensi Epstein.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu lembaran baja $0{,}30\,\mathrm{mm}$ berukuran $0{,}50\,\mathrm{m} \times 0{,}50\,\mathrm{m}$ bermassa jenis $7650\,\mathrm{kg/m^3}$ memiliki massa $m = 0{,}50 \times 0{,}50 \times 0{,}0003 \times 7650 = 0{,}574\,\mathrm{kg}$. Pengujian SST jauh lebih cepat daripada memotong dan menyusun 24 strip Epstein untuk inspeksi produksi gulungan baja. Latihan: Mengapa kompensasi fluks udara jauh lebih penting pada SST dibanding toroid rapat? Jawaban: Karena luas jendela kumparan sekunder jauh lebih besar daripada luas penampang tipis satu lembar baja, sehingga porsi fluks udara $\mu_0 H (A_{\mathrm{coil}} - A_{\mathrm{Fe}})$ cukup besar pada medan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan kalibrasi sensor kumparan-H (<em>H-coil</em>) khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode Epstein (Subbab 15A) untuk kendali mutu baja listrik modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sedikit perbedaan sistematis (biasnya beberapa persen) saat membandingkan angka katalog SST langsung dengan Epstein.</p>
  </details>
  <details>
  <summary><h3>C. Metode Toroid dan Inti Cincin Tertutup untuk Ferit &amp; Pita Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan setup pengujian standar bagi ferit, inti serbuk, dan pita amorf/nanokristalin dalam bentuk cincin tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung parameter $H$, $B$, dan rugi spesifik pada sampel toroid dengan lilitan primer dan sekunder terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan toroid: tidak memiliki celah udara/sudut tumpang ($N_d \approx 0$)</li>
    <li>Pemisahan lilitan eksitasi (primer) dan lilitan ukur tegangan (sekunder) agar jatuh tegangan $I_1 R_1$ tereliminasi</li>
    <li>Distribusi fluks radial yang tidak seragam pada toroid berdinding tebal ($D_{\mathrm{out}}/D_{\mathrm{in}} &gt; 1{,}25$)</li>
    <li>Penggunaan panjang lintasan efektif $l_e$ dan luas efektif $A_e$ sesuai IEC 60205</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter luar $D_{\mathrm{out}}$, diameter dalam $D_{\mathrm{in}}$, tinggi $h$, panjang lintasan logaritmik $l_e = \frac{\pi(D_{\mathrm{out}} - D_{\mathrm{in}})}{\ln(D_{\mathrm{out}}/D_{\mathrm{in}})}$, dan luas penampang $A_e = \frac{h(D_{\mathrm{out}}-D_{\mathrm{in}})}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji toroid (Fiorillo, 2004): (1) gunakan toroid berasio $D_{\mathrm{out}}/D_{\mathrm{in}} \le 1{,}25$ untuk fluks mendekati seragam; (2) lilit primer dan sekunder merata $360^\circ$ untuk menekan fluks bocor; (3) ukur daya aktif dengan fungsi perkalian digital $\frac{N_1}{N_2}\frac{1}{T}\int_0^T i_1(t) v_2(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah toroid ferit memiliki $D_{\mathrm{out}} = 30\,\mathrm{mm}$, $D_{\mathrm{in}} = 20\,\mathrm{mm}$, dan $h = 10\,\mathrm{mm}$. Maka $l_e = \frac{\pi(0{,}010)}{\ln(1{,}5)} = 77{,}5\,\mathrm{mm}$ (bandingkan dengan keliling rata-rata sederhana $\pi \times 25 = 78{,}5\,\mathrm{mm}$, selisih $1{,}3\%$). Luas $A_e = 50\,\mathrm{mm^2}$, volume efektif $V_e = 3{,}875\,\mathrm{cm^3}$. Latihan: Jika daya inti terukur $1{,}55\,\mathrm{W}$, berapakah $P_v$ dalam $\mathrm{mW/cm^3}$? Jawaban: $1550 / 3{,}875 = 400\,\mathrm{mW/cm^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk toroid sangat tebal ($D_{\mathrm{out}}/D_{\mathrm{in}} &gt; 1{,}5$), diperlukan koreksi distribusi fluks non-uniform di dekat jari-jari dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke pengolahan numerik loop Bab 4C dan pengujian ferit Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan terminal primer pada wattmeter biasa sehingga rugi tembaga primer ($I_1^2 R_1$) terhitung sebagai rugi inti.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Pergeseran Fasa (Phase Skew) dan Metode Kalorimetrik</h3></summary>
  <p><strong>Catatan:</strong> Membahas sumber galat terbesar pada pengujian rugi inti frekuensi tinggi ($&gt; 100\,\mathrm{kHz}$) dan solusi termalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat pengukuran rugi daya akibat pergeseran fasa kecil $\Delta\phi$ ketika faktor daya magnetik sangat rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensitivitas wattmeter saat sudut fasa $\phi$ mendekati $90^\circ$ (reaktif murni)</li>
    <li>Rumus galat relatif $\frac{\Delta P}{P} \approx \tan\phi \cdot \Delta\phi$ (dalam radian)</li>
    <li>Teknik <em>capacitive cancellation</em> untuk menggeser fasa beban mendekati $0^\circ$</li>
    <li>Metode kalorimetrik sebagai penentu kebenaran mutlak pada frekuensi MHz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut fasa tegangan–arus $\phi$, pergeseran fasa instrumen (<em>phase skew</em>) $\Delta\phi$ ($\mathrm{rad}$), dan faktor kualitas inti $Q = \tan\phi$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit instrumen frekuensi tinggi: (1) hitung sudut fasa sampel $\phi = \arccos(\mathrm{PF})$; (2) kalikan $\tan\phi$ dengan selisih <em>time skew</em> probe arus–tegangan $\Delta\phi = 2\pi f \Delta t$; (3) bila estimasi galat $&gt; 5\%$, lakukan <em>deskewing</em> presisi, kompensasi kapasitif seri, atau beralih ke uji kalorimetri termal (Fiorillo, 2004).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti ferit rugi ultra-rendah pada $200\,\mathrm{kHz}$ memiliki faktor daya magnetik $\mathrm{PF} = 0{,}02$ ($\tan\phi \approx 50$). Jika probe arus tertinggal hanya $\Delta t = 2\,\mathrm{ns}$, maka $\Delta\phi = 2\pi (2\times 10^5)(2\times 10^{-9}) = 2{,}51\times 10^{-3}\,\mathrm{rad}$. Galat relatif daya terukur mencapai $50 \times 2{,}51\times 10^{-3} = 12{,}6\%$! Latihan: Hitung galat relatif bila $\Delta t$ ditekan menjadi $0{,}5\,\mathrm{ns}$. Jawaban: $3{,}14\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail konstruksi kalorimeter isotermal tidak dibahas secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan <em>phase skew</em> pada Bab 4C dan melengkapi validasi iGSE Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur rugi inti ferit $500\,\mathrm{kHz}$ memakai osiloskop biasa tanpa melakukan <em>deskew</em> probe tegangan dan probe arus.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian Pengukuran dan Dokumentasi Uji Standar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pelaporan hasil uji rugi inti yang dapat direproduksi dan dibandingkan antar-laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketidakpastian gabungan sederhana untuk rugi spesifik $P_{\mathrm{sp}}$ dari ketelitian massa, daya, dan suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber ketidakpastian utama: daya wattmeter, massa/dimensi, suhu sampel, dan faktor bentuk gelombang $F_f$</li>
    <li>Perambatan ketidakpastian relatif kuadratik (<em>RSS</em>)</li>
    <li>Kebutuhan mencatat suhu inti, arah potong (RD/TD), status anil, dan frekuensi uji</li>
    <li>Ambang toleransi umum industri ($\pm 2\%$ pada Epstein standar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian relatif massa $u_m$, daya $u_P$, dimensi $u_A$, dan ketidakpastian gabungan $u_c = \sqrt{u_P^2 + u_m^2 + u_{\mathrm{form}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit pelaporan uji: (1) pastikan semua metadata wajib tertulis (nama grade, tebal, suhu uji, $F_f$, $B_m$, $f$, jenis alat); (2) hitung $u_c$ secara kuadratik; (3) cantumkan rentang kepercayaan ($k=2$ untuk $95\%$) bila membandingkan dua kandidat material yang selisih ruginya tipis (IEC 60404-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran Epstein memiliki $u_P = 1{,}0\%$, $u_m = 0{,}2\%$, dan $u_{\mathrm{form}} = 0{,}8\%$. Ketidakpastian gabungan baku $u_c = \sqrt{1{,}0^2 + 0{,}2^2 + 0{,}8^2} = 1{,}30\%$. Pada $k=2$, ketidakpastian diperluasnya adalah $\pm 2{,}6\%$. Latihan: Jika dua sampel melaporkan $0{,}90$ dan $0{,}91\,\mathrm{W/kg}$ (selisih $1{,}1\%$), apakah perbedaannya bermakna secara statistik pada $U = \pm 2{,}6\%$? Jawaban: Tidak bermakna karena selisihnya masih di dalam rentang ketidakpastian ukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anggaran ketidakpastian ISO/IEC Guide 98-3 (GUM) secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data terpercaya untuk Bab 16 (perhitungan rugi total per kg). Sumber: IEC 60404-2:1996+AMD1:2008; IEC 60404-3:2022; Fiorillo (2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keunggulan satu grade material dari selisih $1\%$ tanpa memeriksa ketidakpastian alat ukur dan suhu ruangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perhitungan Rugi Inti Spesifik per Kilogram dan per Volume</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh koreksi fisik dari Bab 1–15 ke dalam alur kerja perhitungan terstruktur untuk menentukan rugi inti total suatu transformator.</p>
  <details>
  <summary><h3>A. Alur Kerja Lengkap Perhitungan Rugi Inti Baja Silikon (50/60 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur 6 langkah terpadu dari geometri bruto hingga daya rugi inti aktual dalam watt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi inti total transformator 1-fasa dan 3-fasa berinti baja silikon dengan semua faktor koreksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung $A_{\mathrm{Fe}} = k_s A_{\mathrm{bruto}}$</li>
    <li>Langkah 2: Hitung $B_{\mathrm{act}} = \frac{V_{\mathrm{rms}}}{4{,}44 f N A_{\mathrm{Fe}}}$</li>
    <li>Langkah 3: Hitung massa bersih $m = \rho A_{\mathrm{Fe}} l_{\mathrm{total}}$</li>
    <li>Langkah 4–6: Ambil $P_{\mathrm{sp}}(B_{\mathrm{act}}, f)$, kalikan $m$ dan faktor bangun BF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan primer RMS $V_1$ ($\mathrm{V}$), jumlah lilitan $N_1$, faktor tumpuk $k_s$, massa jenis $\rho$, faktor bangun $\mathrm{BF}$, dan rugi total $P_c = \mathrm{BF} \cdot m \cdot P_{\mathrm{sp}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan baku (Cullity &amp; Graham, 2009): (1) selalu hitung $B_{\mathrm{act}}$ memakai luas efektif $A_{\mathrm{Fe}}$; (2) bila frekuensi berbeda dari katalog (mis. $60\,\mathrm{Hz}$ dari kurva $50\,\mathrm{Hz}$), terapkan konversi Bertotti Subbab 11F; (3) masukkan faktor bangun $\mathrm{BF} = 1{,}10\text{–}1{,}25$ untuk inti <em>step-lap</em> atau <em>mitered</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti 1-fasa `M100-27P` memiliki $A_g = 120\,\mathrm{cm^2}$, $k_s = 0{,}96$ ($A_{\mathrm{Fe}} = 115{,}2\,\mathrm{cm^2}$), panjang jalur rata-rata $l_{\mathrm{tot}} = 1{,}50\,\mathrm{m}$, $\rho = 7650\,\mathrm{kg/m^3}$. Massa inti $m = 0{,}01152 \times 1{,}50 \times 7650 = 132{,}2\,\mathrm{kg}$. Pada $B_{\mathrm{act}} = 1{,}65\,\mathrm{T}, 50\,\mathrm{Hz}$ dengan $P_{\mathrm{sp}} = 0{,}92\,\mathrm{W/kg}$ dan $\mathrm{BF} = 1{,}12$, rugi total $P_c = 1{,}12 \times 132{,}2 \times 0{,}92 = 136{,}2\,\mathrm{W}$. Latihan: Hitung arus aktif rugi inti bila $V_1 = 230\,\mathrm{V}$. Jawaban: $I_c = 136{,}2 / 230 = 0{,}592\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung dimensi jendela belitan tembaga (ranah Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan rumus Bab 4B, Bab 10B, Bab 10E, dan Bab 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas bruto $A_g$ alih-alih $A_{\mathrm{Fe}}$ dalam persamaan EMF Faraday sehingga $B_{\mathrm{act}}$ dihitung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Alur Kerja Perhitungan Rugi Inti Ferit pada Transformator Switching</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur perhitungan rugi inti berbasis volume ($V_e$) dan ayunan fluks ($\Delta B$) untuk konverter daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya rugi total inti ferit E/ETD/PQ dari tegangan kotak primer dan parameter iGSE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan ayunan fluks $\Delta B = \frac{V_{\mathrm{in}} D}{N_1 A_e f_s}$</li>
    <li>Pengecekan batas saturasi termal $\frac{1}{2}\Delta B \le 0{,}75 B_s(100^\circ\mathrm{C})$</li>
    <li>Evaluasi $P_v$ pada suhu kerja ($100^\circ\mathrm{C}$) memakai iGSE atau grafik katalog</li>
    <li>Perkalian $P_c = P_v \cdot V_e$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan input DC $V_{\mathrm{in}}$ ($\mathrm{V}$), <em>duty cycle</em> $D$, frekuensi switching $f_s$ ($\mathrm{Hz}$), volume efektif inti $V_e$ ($\mathrm{m^3}$), dan luas efektif $A_e$ ($\mathrm{m^2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur langkah demi langkah (Snelling, 1988): (1) ambil $A_e$ dan $V_e$ dari katalog inti standar; (2) hitung $\Delta B$ untuk konverter bipolar atau unipolar; (3) periksa batas $B_{\mathrm{pk}}$ pada $100^\circ\mathrm{C}$; (4) evaluasi $P_v$ dalam $\mathrm{W/m^3}$ lalu kalikan dengan $V_e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti `ETD39` memiliki $A_e = 125\,\mathrm{mm^2}$ dan $V_e = 11{,}5\,\mathrm{cm^3}$. Pada $f_s = 100\,\mathrm{kHz}$ dengan $B_m = 0{,}15\,\mathrm{T}$ ($\Delta B = 0{,}30\,\mathrm{T}$ bipolar), ferit N87 pada $100^\circ\mathrm{C}$ memiliki $P_v \approx 180\,\mathrm{mW/cm^3}$. Maka rugi inti total $P_c = 180 \times 11{,}5 = 2070\,\mathrm{mW} = 2{,}07\,\mathrm{W}$. Latihan: Jika $B_m$ diturunkan menjadi $0{,}10\,\mathrm{T}$ dengan $\beta = 2{,}6$, berapakah $P_c$? Jawaban: $2{,}07 \times (0{,}10/0{,}15)^{2{,}6} = 0{,}72\,\mathrm{W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung rugi kawat primer/sekunder akibat <em>skin effect</em> dan <em>proximity effect</em> (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 12 dan Bab 14A secara langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\Delta B = 2 B_m$ pada konverter <em>flyback</em> unipolar; pada operasi unipolar tanpa ayunan negatif, $B_{\mathrm{pk}} = B_{\mathrm{dc}} + \frac{1}{2}\Delta B$.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Rugi Kaki (Limb) versus Yoke pada Inti Tak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menangani inti transformator yang memiliki luas penampang berbeda antara kaki vertikal dan palang horizontal (<em>yoke</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi inti total secara terpisah untuk segmen massa yang memiliki rapat fluks $B_m$ berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan desain memperbesar luas <em>yoke</em> $10\text{–}15\%$ untuk menekan rugi sudut dan tinggi suara</li>
    <li>Perhitungan $B_{\mathrm{limb}}$ dan $B_{\mathrm{yoke}}$ dari fluks bersama $\Phi$</li>
    <li>Penjumlahan $P_c = \sum_i \mathrm{BF}_i \cdot m_i \cdot P_{\mathrm{sp}}(B_i)$</li>
    <li>Contoh penerapan pada inti 3-kaki maupun inti <em>shell-type</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas penampang segmen $A_i$, massa segmen $m_i$, rapat fluks segmen $B_i = \Phi / A_i$, dan rugi spesifik segmen $P_{\mathrm{sp}}(B_i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur segmentasi (Fiorillo, 2004): (1) pecah inti menjadi segmen kaki (<em>limb</em>), <em>yoke</em> atas/bawah, dan sudut; (2) hitung $B_i$ masing-masing segmen berdasarkan kontinuitas fluks; (3) cari $P_{\mathrm{sp}}(B_i)$ untuk tiap segmen; (4) jumlahkan daya rugi seluruh segmen lalu terapkan BF sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti memiliki massa kaki $m_L = 300\,\mathrm{kg}$ pada $B_L = 1{,}70\,\mathrm{T}$ ($P_{\mathrm{sp}} = 1{,}00\,\mathrm{W/kg}$) dan massa <em>yoke</em> $m_Y = 220\,\mathrm{kg}$ yang diperlebar sehingga $B_Y = 1{,}50\,\mathrm{T}$ ($P_{\mathrm{sp}} = 0{,}72\,\mathrm{W/kg}$). Rugi sebelum BF adalah $300(1{,}00) + 220(0{,}72) = 300 + 158{,}4 = 458{,}4\,\mathrm{W}$. Latihan: Hitung rugi total jika BF rata-rata sambungan sebesar $1{,}10$. Jawaban: $1{,}10 \times 458{,}4 = 504{,}2\,\mathrm{W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung fluks bocor di sekitar belitan tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus perhitungan tunggal di Subbab 16A untuk geometri inti nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $B_L$ kaki untuk seluruh massa inti ketika <em>yoke</em> sebenarnya bekerja di induksi lebih rendah.</p>
  </details>
  <details>
  <summary><h3>D. Energi Rugi Tahunan dan Biaya Operasional Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi daya rugi inti ($\mathrm{W}$) menjadi energi tahunan ($\mathrm{kWh/tahun}$) untuk evaluasi efisiensi ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi rugi kumulatif selama 8760 jam per tahun serta nilai selisih efisiensi antar-dua grade material.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator jaringan bekerja terus-menerus selama $8760\,\mathrm{jam/tahun}$</li>
    <li>Rumus energi $E_{\mathrm{tahun}} = \frac{P_c \times 8760}{1000}\,\mathrm{kWh}$</li>
    <li>Perbandingan biaya energi kumulatif selama masa pakai $20\text{–}30$ tahun</li>
    <li>Konsep kapitalisasi rugi tanpa beban ($A$-factor) secara pengantar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya rugi inti $P_c$ ($\mathrm{W}$), jam kerja tahunan $t = 8760\,\mathrm{jam}$, energi rugi $E_c$ ($\mathrm{kWh/tahun}$), dan tarif listrik energi $c_E$ (per $\mathrm{kWh}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi energi: (1) pastikan apakah transformator terenergisasi penuh sepanjang tahun atau memiliki jadwal <em>standby</em>; (2) hitung $E_c = 8{,}76 \cdot P_c$; (3) hitung penghematan energi tahunan $\Delta E_c = 8{,}76 \cdot (P_{c1} - P_{c2})$ (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti grade baja dari $P_c = 600\,\mathrm{W}$ menjadi $P_c = 420\,\mathrm{W}$ menghemat $180\,\mathrm{W}$ secara kontinu. Energi yang dihemat per tahun adalah $180 \times 8{,}76 = 1576{,}8\,\mathrm{kWh/tahun}$. Selama 25 tahun umur pakai, total penghematannya mencapai $39\,420\,\mathrm{kWh}$! Latihan: Hitung energi yang dibuang selama satu tahun oleh transformator kecil berrugi inti $15\,\mathrm{W}$. Jawaban: $15 \times 8{,}76 = 131{,}4\,\mathrm{kWh/tahun}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis nilai kini bersih (NPV) dan suku bunga diskonto lengkap diserahkan ke Buku 17 dan rekayasa ekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metrik fisika $\mathrm{W/kg}$ ke keputusan pembelian material di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan rugi inti dengan jam beban puncak (mis. 2000 jam/tahun), padahal rugi inti aktif penuh selama trafo terhubung ke sumber tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Perhitungan Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol verifikasi mandiri untuk menangkap kesalahan umum sebelum data diserahkan ke desain termal atau laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil perhitungan rugi inti secara cepat dari dimensi satuan, faktor tumpuk, suhu, dan batas fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji satuan: pastikan $\mathrm{mm}\to\mathrm{m}$, $\mathrm{cm^3}\to\mathrm{m^3}$, $\mathrm{mW/cm^3} = \mathrm{kW/m^3}$</li>
    <li>Uji batas: pastikan $B_{\mathrm{act}} &lt; B_s(T_{\max})$ dan $\mathrm{BF} \ge 1{,}0$</li>
    <li>Uji bentuk gelombang: cek $F_f$ dan jenis konverter (sinusoidal vs switching)</li>
    <li>Uji konsistensi: bandingkan $P_{\mathrm{sp}}$ hitung dengan katalog standar pada titik uji yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa 7 butir verifikasi numerik dan fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit silang: (1) periksa ulang $A_{\mathrm{Fe}} = k_s A_g$; (2) hitung ulang rasio $P_c/m$ dan bandingkan terhadap kisaran wajar kelas bahan (amorf $\approx 0{,}2$, GOES $\approx 0{,}8\text{–}1{,}2$, NGOES $\approx 2\text{–}4\,\mathrm{W/kg}$ pada $50\,\mathrm{Hz}$); (3) periksa kesesuaian suhu katalog terhadap suhu kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah perhitungan melaporkan rugi inti baja GOES $0{,}27\,\mathrm{mm}$ pada $50\,\mathrm{Hz}, 1{,}6\,\mathrm{T}$ sebesar $12{,}0\,\mathrm{W/kg}$, segera curigai kesalahan faktor $10\times$ (kemungkinan lupa mengonversi $\mathrm{cm^2}$ ke $\mathrm{m^2}$ atau $d$ dalam $\mathrm{mm}$). Latihan: Rentang wajar apakah yang harus diuji bila hasil ferit MnZn pada $100\,\mathrm{kHz}, 0{,}1\,\mathrm{T}$ dilaporkan sebesar $0{,}08\,\mathrm{W/kg}$? Jawaban: Terlalu kecil (sekitar $100\times$ kekecilan); ferit MnZn lazimnya sekitar $15\text{–}20\,\mathrm{W/kg}$ ($\approx 80\,\mathrm{mW/cm^3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan validasi eksperimental laboratorium (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok kuantifikasi rugi (Bab 15–16) dan mengantar ke analisis termal Bab 17. Sumber: Bertotti (1988); Fiorillo (2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai hasil spreadsheet tanpa melakukan uji kewajaran <em>order of magnitude</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Termal, Kenaikan Suhu, dan Batas Keamanan Inti</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana daya rugi inti berubah menjadi kenaikan suhu di dalam inti, model resistansi termal sederhana, serta batas keselamatan material.</p>
  <details>
  <summary><h3>A. Model Resistansi Termal Tunak ($\Delta T = P_c R_{\mathrm{th}}$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan suhu rata-rata inti pada kondisi tunak akibat disipasi rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan suhu operasi akhir inti dari suhu lingkungan $T_{\mathrm{amb}}$, rugi inti $P_c$, dan resistansi termal permukaan $R_{\mathrm{th}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi hukum Ohm termal: $\Delta T = P_{\mathrm{tot}} R_{\mathrm{th}}$</li>
    <li>Hubungan empiris cepat untuk inti konveksi alami: $\Delta T \approx (P_{\mathrm{tot}}[\mathrm{mW}] / A_s[\mathrm{cm^2}])^{0{,}833}$</li>
    <li>Kontribusi terpisah dari rugi inti $P_c$ dan panas belitan tembaga $P_{cu}$</li>
    <li>Perbedaan gradien suhu di inti logam (konduktivitas tinggi) vs ferit keramik (konduktivitas rendah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu lingkungan $T_{\mathrm{amb}}$ ($^\circ\mathrm{C}$), kenaikan suhu $\Delta T$ ($\mathrm{K}$), luas permukaan pelepas panas $A_s$ ($\mathrm{cm^2}$), dan resistansi termal $R_{\mathrm{th}}$ ($\mathrm{K/W}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi cepat (Snelling, 1988): (1) hitung total daya disipasi $P_{\mathrm{tot}} = P_c + P_{cu}$; (2) hitung luas permukaan luar yang terpapar udara $A_s$; (3) terapkan rumus empiris konveksi alami $\Delta T = \left(\frac{P_{\mathrm{tot}}[\mathrm{mW}]}{A_s[\mathrm{cm^2}]}\right)^{0{,}833}$; (4) pastikan $T_{\mathrm{amb}} + \Delta T$ masih aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti ferit berluas permukaan $A_s = 60\,\mathrm{cm^2}$ membuang rugi inti $P_c = 2{,}0\,\mathrm{W}$ dan rugi kawat $P_{cu} = 2{,}5\,\mathrm{W}$ ($P_{\mathrm{tot}} = 4500\,\mathrm{mW}$). Maka $\Delta T \approx (4500/60)^{0{,}833} = 75^{0{,}833} = 36{,}5\,\mathrm{K}$. Pada $T_{\mathrm{amb}} = 40^\circ\mathrm{C}$, suhu permukaan mencapai $76{,}5^\circ\mathrm{C}$ (aman untuk ferit MnZn!). Latihan: Jika $P_{\mathrm{tot}}$ naik menjadi $9{,}0\,\mathrm{W}$ pada inti yang sama, hitung $\Delta T$. Jawaban: $(9000/60)^{0{,}833} = 65{,}0\,\mathrm{K}$ ($T = 105^\circ\mathrm{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan estimasi orde pertama untuk udara tenang; desain sirip radiator dan tangki minyak penuh berada di Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan $P_c$ dari Bab 16 dan menyiapkan analisis titik panas di Subbab 17B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan rugi inti $P_c$ ke rumus kenaikan suhu dan melupakan panas dari belitan tembaga di sekelilingnya.</p>
  </details>
  <details>
  <summary><h3>B. Konduktivitas Termal Rendah dan Gradien Titik Panas (Hot Spot)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan besar suhu antara permukaan luar inti dan pusat bagian dalam, terutama pada ferit dan laminasi tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan gradien suhu internal inti baja laminasi arah sejajar vs tegak lurus serta inti ferit padat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas termal baja silikon: $\sim 20\text{–}30\,\mathrm{W/(m\cdot K)}$ sejajar bidang, tetapi hanya $\sim 1\text{–}2\,\mathrm{W/(m\cdot K)}$ tegak lurus lapisan insulasi!</li>
    <li>Konduktivitas termal ferit MnZn sangat rendah: $\sim 3{,}5\text{–}5\,\mathrm{W/(m\cdot K)}$</li>
    <li>Rumus kenaikan suhu pusat pelat berembang panas seragam: $\Delta T_{\mathrm{int}} = \frac{P_v L^2}{2 k_{\mathrm{th}}}$</li>
    <li>Risiko suhu pusat melebihi batas $T_C$ atau merusak isolasi meski permukaan tampak hangat normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas termal $k_{\mathrm{th}}$ ($\mathrm{W/(m\cdot K)}$), setengah tebal inti $L$ ($\mathrm{m}$), rapat daya $P_v$ ($\mathrm{W/m^3}$), dan beda suhu pusat-ke-permukaan $\Delta T_{\mathrm{int}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan <em>hot spot</em>: (1) gunakan $k_{\mathrm{th}}$ efektif pada arah jalur panas terpendek; (2) hitung $\Delta T_{\mathrm{int}} = \frac{P_v L^2}{2 k_{\mathrm{th}}}$ (pendekatan pelat datar 1D); (3) tambahkan ke suhu permukaan terukur untuk mengestimasi suhu pusat inti (Cullity &amp; Graham, 2009).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tumpukan laminasi baja setebal $0{,}10\,\mathrm{m}$ ($L = 0{,}05\,\mathrm{m}$) memiliki $k_{\mathrm{th,\perp}} = 1{,}5\,\mathrm{W/(m\cdot K)}$ dan rapat rugi $P_v = 10\,000\,\mathrm{W/m^3}$. Jika panas hanya dibuang tegak lurus lapisan, $\Delta T_{\mathrm{int}} = \frac{10\,000 \times 0{,}05^2}{2 \times 1{,}5} = 8{,}3\,\mathrm{K}$. Pada ferit daya berfrekuensi tinggi dengan $P_v = 500\,000\,\mathrm{W/m^3}$, $L = 0{,}01\,\mathrm{m}$, $k_{\mathrm{th}} = 4\,\mathrm{W/(m\cdot K)}$, maka $\Delta T_{\mathrm{int}} = \frac{5\times 10^5 \times 10^{-4}}{8} = 6{,}25\,\mathrm{K}$. Latihan: Hitung $\Delta T_{\mathrm{int}}$ jika tebal kaki ferit digandakan ($L = 0{,}02\,\mathrm{m}$). Jawaban: $4 \times 6{,}25 = 25{,}0\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung aliran konveksi saluran pendingin minyak (<em>oil ducts</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya pemantauan suhu puncak ferit di Bab 12C–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu permukaan luar inti ferit $95^\circ\mathrm{C}$ dan berasumsi bagian dalam inti juga $95^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan Transien dan Konstanta Waktu Termal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana suhu inti naik bertahap saat transformator baru dihidupkan atau menerima beban lebih sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu yang dibutuhkan inti untuk mencapai keadaan tunak termal menggunakan kapasitas panas $C_{\mathrm{th}} = m c_p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan neraca panas transien $C_{\mathrm{th}} \frac{dT}{dt} + \frac{T - T_{\mathrm{amb}}}{R_{\mathrm{th}}} = P_{\mathrm{tot}}$</li>
    <li>Solusi eksponensial $\Delta T(t) = \Delta T_{\infty}(1 - e^{-t/\tau_{\mathrm{th}}})$ dengan $\tau_{\mathrm{th}} = R_{\mathrm{th}} C_{\mathrm{th}}$</li>
    <li>Kapasitas panas spesifik baja ($\sim 460\,\mathrm{J/(kg\cdot K)}$) dan ferit ($\sim 750\,\mathrm{J/(kg\cdot K)}$)</li>
    <li>Implikasi bahwa uji kenaikan suhu pendek ($5$ menit) belum menunjukkan suhu tunak sebenarnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas panas termal $C_{\mathrm{th}} = m c_p$ ($\mathrm{J/K}$), konstanta waktu termal $\tau_{\mathrm{th}} = R_{\mathrm{th}} C_{\mathrm{th}}$ ($\mathrm{s}$), dan waktu menuju $95\%$ tunak $t_{95} \approx 3\tau_{\mathrm{th}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan transien: (1) hitung $C_{\mathrm{th}} = m c_p$; (2) kalikan dengan $R_{\mathrm{th}}$ untuk memperoleh $\tau_{\mathrm{th}}$; (3) estimasi durasi uji kenaikan suhu minimum $\ge 3\tau_{\mathrm{th}}$ agar pembacaan valid (Jiles, 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti ferit bermassa $m = 0{,}20\,\mathrm{kg}$ ($c_p = 750\,\mathrm{J/(kg\cdot K)}$) memiliki $C_{\mathrm{th}} = 150\,\mathrm{J/K}$. Jika $R_{\mathrm{th}} = 8\,\mathrm{K/W}$, maka $\tau_{\mathrm{th}} = 1200\,\mathrm{s}$ ($20\,\mathrm{menit}$). Suhu baru mencapai $95\%$ nilai tunaknya setelah $3 \times 20 = 60\,\mathrm{menit}$! Latihan: Hitung suhu pada $t = 20\,\mathrm{menit}$ bila $T_{\mathrm{amb}} = 30^\circ\mathrm{C}$ dan $\Delta T_{\infty} = 50\,\mathrm{K}$. Jawaban: $T = 30 + 50(1 - e^{-1}) = 30 + 31{,}6 = 61{,}6^\circ\mathrm{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi <em>lumped capacitance</em> berlaku bila bilangan Biot internal kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur keamanan uji kenaikan suhu di laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan uji coba <em>prototype</em> transformator setelah 5 menit dan mengira suhu inti sudah aman.</p>
  </details>
  <details>
  <summary><h3>D. Derating Fluks dan Frekuensi pada Suhu Lingkungan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan cara menurunkan rapat fluks kerja $B_m$ ketika inti harus bekerja di lingkungan panas ($T_{\mathrm{amb}} &gt; 40^\circ\mathrm{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan $B_m$ yang diperlukan agar daya rugi inti turun cukup banyak untuk menjaga suhu maksimum aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan anggaran daya rugi maksimum $P_{c,\max} = (T_{\max} - T_{\mathrm{amb}})/R_{\mathrm{th}}$</li>
    <li>Faktor penurunan fluks berdasarkan eksponen Steinmetz $\beta$</li>
    <li>Dampak positif penurunan $B_m$ terhadap margin saturasi termal ferit</li>
    <li>Trade-off penambahan jumlah lilitan $N$ saat $B_m$ diturunkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu aman $T_{\max}$, suhu lingkungan baru $T_{\mathrm{amb}}'$, rasio anggaran rugi $r_P = \frac{T_{\max} - T_{\mathrm{amb}}'}{T_{\max} - T_{\mathrm{amb}}}$, dan faktor derating fluks $r_B = r_P^{1/\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur <em>derating</em>: (1) hitung margin suhu lama $\Delta T_1 = T_{\max} - T_{\mathrm{amb},1}$ dan margin baru $\Delta T_2 = T_{\max} - T_{\mathrm{amb},2}$; (2) hitung rasio daya $r_P = \Delta T_2 / \Delta T_1$; (3) hitung fluks kerja baru $B_m' = B_m \cdot r_P^{1/\beta}$ (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inti dirancang untuk $T_{\max} = 100^\circ\mathrm{C}$ pada $T_{\mathrm{amb},1} = 40^\circ\mathrm{C}$ ($\Delta T_1 = 60\,\mathrm{K}$) dengan $\beta = 2{,}5$. Bila ditempatkan di ruang mesin bersuhu $T_{\mathrm{amb},2} = 60^\circ\mathrm{C}$ ($\Delta T_2 = 40\,\mathrm{K}$), anggaran rugi turun menjadi $40/60 = 0{,}667$. Fluks kerja harus diturunkan menjadi $r_B = 0{,}667^{1/2{,}5} = 0{,}850$ ($-15{,}0\%$). Latihan: Hitung $r_B$ bila suhu lingkungan naik lagi menjadi $70^\circ\mathrm{C}$ ($\Delta T_2 = 30\,\mathrm{K}$). Jawaban: $0{,}5^{0{,}4} = 0{,}758$ ($-24{,}2\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kenaikan resistansi kawat tembaga akibat suhu yang juga mempersempit anggaran daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan jangka panjang transformator dari <em>thermal runaway</em> Bab 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fluks kerja $B_m$ tidak perlu dikurangi di ruang bersuhu tinggi selama masih di bawah $B_s$ ruang.</p>
  </details>
  <details>
  <summary><h3>E. Batas Keselamatan Material, Insulasi, dan Pencegahan Risiko Termal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan batas keselamatan suhu operasional bagi tiga kelompok utama inti beserta lapisan insulasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek kesesuaian kelas insulasi termal sistem terhadap suhu permukaan maksimum inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas insulasi termal IEC 60085: Kelas A ($105^\circ\mathrm{C}$), B ($130^\circ\mathrm{C}$), F ($155^\circ\mathrm{C}$), dan H ($180^\circ\mathrm{C}$)</li>
    <li>Batas praktis inti ferit ($100\text{–}120^\circ\mathrm{C}$ karena $T_C$ dan rugi minimum) vs baja silikon (dibatasi kelas insulasi/minyak)</li>
    <li>Risiko degradasi lapisan insulasi organik/vernis dan bahaya kebakaran bila terjadi <em>hot spot</em> hubung singkat laminasi</li>
    <li>Pentingnya proteksi termal/sekering termal pada inti daya kompak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu batas kelas insulasi $T_{\mathrm{ins}}$, margin keselamatan minimal ($10\text{–}20\,\mathrm{K}$), dan suhu <em>hot spot</em> $T_{\mathrm{hs}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan keselamatan: (1) identifikasi batas terendah dari tiga elemen (inti ferit/amorf, lapisan insulasi antar-pelat, dan insulasi kawat/bobin); (2) pastikan $T_{\mathrm{hs}} \le T_{\mathrm{batas}} - 10\,\mathrm{K}$ pada kondisi terburuk; (3) cantumkan kondisi uji beban penuh dalam laporan (IEC 60085).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja silikon memiliki $T_C = 740^\circ\mathrm{C}$, namun bila direkatkan dengan perekat epoksi atau bobin Kelas B ($130^\circ\mathrm{C}$), maka batas keselamatan sistem ditentukan oleh perekat/bobin ($\le 120^\circ\mathrm{C}$), bukan titik Curie baja. Latihan: Elemen manakah yang paling dulu membatasi suhu pada transformator switching ferit MnZn dengan kawat Kelas H ($180^\circ\mathrm{C}$)? Jawaban: Inti ferit MnZn ($\le 100\text{–}120^\circ\mathrm{C}$) karena batas rugi minimum dan penurunan tajam $B_s$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar pengujian kelayakan kebakaran UL/IEC untuk produk komersial akhir (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat batas aman sebelum sintesis efisiensi di Bab 18. Sumber: Snelling (1988); Cullity &amp; Graham (2009).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa titik Curie $T_C$ bahan inti tanpa memeriksa batas suhu bobin, vernis, maupun perekat inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rugi Inti dan Efisiensi Transformator: Pengantar Pemilihan Material</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum kaitan langsung antara rugi inti berbasis material dengan efisiensi transformator dan membuka jalan ke studi kasus penuh di Buku 17.</p>
  <details>
  <summary><h3>A. Pengaruh Rugi Inti terhadap Efisiensi Harian (All-Day Efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana profil beban sepanjang 24 jam mengubah prioritas antara rugi inti ($P_c$) dan rugi tembaga ($P_{cu}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi harian (<em>all-day efficiency</em>) transformator distribusi dari kurva beban berjenjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan efisiensi sesaat (Subbab 1C) vs efisiensi energi 24 jam</li>
    <li>Rumus $\eta_{\mathrm{harian}} = \frac{\sum P_{\mathrm{out},i} t_i}{\sum P_{\mathrm{out},i} t_i + 24 P_c + \sum x_i^2 P_{cu,n} t_i}$</li>
    <li>Mengapa penurunan $P_c$ sangat menguntungkan bagi transformator berfaktor beban rendah</li>
    <li>Hubungan dengan standar efisiensi energi modern (seperti IEC 60076-20 / Tier 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi tiap tingkat beban $t_i$ ($\sum t_i = 24\,\mathrm{jam}$), faktor beban $x_i$, daya keluar $P_{\mathrm{out},i}$, energi rugi inti tetap $24 P_c$ ($\mathrm{Wh}$), dan $\eta_{\mathrm{harian}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi (Jiles, 2015): (1) kelompokkan siklus beban 24 jam menjadi beberapa blok $(x_i, t_i)$; (2) hitung total energi keluaran $\sum x_i S_n \cos\varphi \cdot t_i$; (3) tambahkan $24 P_c$ dan $\sum x_i^2 P_{cu,n} t_i$; (4) bandingkan dua pilihan inti (mis. GOES vs amorf).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo $S_n = 100\,\mathrm{kVA}, \cos\varphi = 1$ melayani beban $25\%$ ($25\,\mathrm{kW}$) selama 16 jam dan beban $100\%$ ($100\,\mathrm{kW}$) selama 8 jam ($E_{\mathrm{out}} = 1200\,\mathrm{kWh}$). Opsi A (GOES): $P_c = 200\,\mathrm{W}, P_{cu,n} = 1500\,\mathrm{W}$ → rugi inti $4{,}8\,\mathrm{kWh}$, rugi tembaga $16(0{,}0625)(1{,}5) + 8(1)(1{,}5) = 13{,}5\,\mathrm{kWh}$ ($\eta = 98{,}50\%$). Opsi B (Amorf): $P_c = 70\,\mathrm{W}, P_{cu,n} = 1500\,\mathrm{W}$ → rugi inti $1{,}68\,\mathrm{kWh}$ ($\eta = 98{,}75\%$). Latihan: Hitung penghematan energi harian Opsi B dibanding Opsi A. Jawaban: $4{,}8 - 1{,}68 = 3{,}12\,\mathrm{kWh/hari}$ ($1139\,\mathrm{kWh/tahun}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup harmonik beban kompleks atau penalti daya reaktif jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep efisiensi Bab 1C dengan memasukkan siklus energi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua transformator hanya dari efisiensi beban penuh ($100\%$), padahal transformator distribusi umumnya menghabiskan mayoritas waktu pada beban ringan ($20\text{–}40\%$).</p>
  </details>
  <details>
  <summary><h3>B. Menyeimbangkan Rugi Inti dan Rugi Tembaga dalam Pilihan Awal Inti</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep keseimbangan rugi (<em>loss balance</em>) untuk mengerti mengapa menaikkan $B_m$ menurunkan rugi tembaga tetapi menaikkan rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tren berlawanan antara $P_c(B_m)$ dan $P_{cu}(B_m)$ untuk mencari daerah desain optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $B_m$ diperbesar: jumlah lilitan $N$ berkurang sehingga $P_{cu}$ turun, tetapi $P_c \propto B_m^{\beta}$ naik tajam</li>
    <li>Jika $B_m$ diperkecil: $P_c$ turun drastis, tetapi $N$ bertambah dan $P_{cu}$ (atau volume kawat) naik</li>
    <li>Kondisi optimum total rugi minimum terjadi di dekat keseimbangan turunan $dP_c/dB_m = -dP_{cu}/dB_m$</li>
    <li>Batas atas mutlak tetap ditentukan oleh saturasi termal dan batas kebisingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi total $P_{\mathrm{tot}}(B_m) = P_c(B_m) + P_{cu}(B_m)$, titik optimum $B_{m,\mathrm{opt}}$, dan faktor $k_r = P_c / P_{cu}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur optimasi dasar dua variabel: (1) kunci frekuensi dan geometri inti; (2) nyatakan $P_{cu}(B_m) \propto N^2 \propto B_m^{-2}$ (untuk luas jendela kawat penuh) dan $P_c(B_m) \propto B_m^{\beta}$; (3) cari minimum $P_{\mathrm{tot}}$ dengan $dP_{\mathrm{tot}}/dB_m = 0$, menghasilkan syarat rasio optimal $P_c / P_{cu} = 2/\beta$ (Snelling, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada inti ferit switching dengan eksponen Steinmetz $\beta = 2{,}5$, rugi total minimum tercapai saat $P_c / P_{cu} = 2/2{,}5 = 0{,}80$ (rugi inti sekitar $44{,}4\%$ dan rugi tembaga $55{,}6\%$ dari total rugi). Pada eksponen $\beta = 2{,}0$, optimum terjadi tepat pada $P_c = P_{cu}$ ($50\%/50\%$). Latihan: Hitung rasio optimal $P_c/P_{cu}$ bila $\beta = 2{,}8$. Jawaban: $2/2{,}8 = 0{,}714$ ($41{,}7\%$ inti / $58{,}3\%$ tembaga).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mengabaikan efek <em>proximity</em> frekuensi tinggi yang dapat mengubah eksponen $P_{cu}$ (ranah Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman praktis yang menghubungkan fisika rugi inti (Buku 14) dengan perancangan lilitan (Buku 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi maksimum konstruksi tercapai selalu di $P_c = P_{cu}$ untuk semua nilai eksponen Steinmetz $\beta$.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Seleksi Cepat Material Inti dari Sudut Pandang Rugi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pohon keputusan ringkas berdasarkan frekuensi, kerapatan fluks, dan target rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kandidat awal yang masuk akal untuk rentang $50\,\mathrm{Hz}$ hingga $10\,\mathrm{MHz}$ dalam kurang dari 5 menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita $50/60\,\mathrm{Hz}$ efisiensi standar → GOES `0,27–0,30 mm`</li>
    <li>Pita $50/60\,\mathrm{Hz}$ rugi tanpa beban ultra-rendah → Amorf berbasis Fe atau GOES `0,23 mm` <em>laser-scribed</em></li>
    <li>Pita $400\,\mathrm{Hz}\text{–}5\,\mathrm{kHz}$ → Baja silikon tipis `0,05–0,10 mm` atau amorf</li>
    <li>Pita $10\,\mathrm{kHz}\text{–}50\,\mathrm{kHz}$ daya padat → Nanokristalin; $50\,\mathrm{kHz}\text{–}1\,\mathrm{MHz}$ → Ferit MnZn; $&gt; 1\,\mathrm{MHz}$ → Ferit NiZn</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel masukan seleksi: frekuensi $f$, bentuk gelombang, $B_m$ target, suhu $T_{\max}$, dan sensitivitas biaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur 4 langkah seleksi: (1) tentukan pita frekuensi $f$ dan jenis gelombang; (2) persempit ke 2 kandidat material sesuai aturan di atas; (3) hitung rugi spesifik $\mathrm{W/kg}$ (atau $\mathrm{mW/cm^3}$) dan kenaikan suhu $\Delta T$ (Bab 16–17); (4) lanjutkan perbandingan biaya–kinerja menyeluruh di Buku 17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk transformator isolasi audio/aviasi $400\,\mathrm{Hz}$, kandidat utama adalah NGOES/GOES $0{,}10\,\mathrm{mm}$ dibanding amorf $25\,\mu\mathrm{m}$. Untuk transformator charger gallium-nitrida $300\,\mathrm{kHz}$, kandidat utama adalah ferit MnZn rugi rendah (mis. 3F36/N95). Latihan: Mengapa baja GOES $0{,}23\,\mathrm{mm}$ bukan kandidat untuk konverter $100\,\mathrm{kHz}$? Jawaban: Karena kedalaman kulitnya hanya $\sim 25\,\mu\mathrm{m}$, jauh lebih tipis daripada $0{,}23\,\mathrm{mm}$, sehingga rugi arus eddynya ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat penyaringan awal teknis; studi perbandingan akhir biaya dan produksi dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 11–17 ke dalam satu kerangka operasional. Sumber: Cullity &amp; Graham (2009); Snelling (1988); Jiles (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih material hanya dari harga per kilogram tanpa menghitung perbedaan massa inti dan biaya energi rugi.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Parameter dan Rumus Kunci Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar referensi terpadu bagi semua notasi dan persamaan yang dipakai berulang di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi makna, satuan SI, dan persamaan rujukan dari seluruh variabel inti buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar notasi dasar: $B, H, M, J, B_r, H_c, B_s, \mu_i, \mu_a, \mu_d, \delta_m$</li>
    <li>Ringkasan persamaan energi &amp; rugi: Warburg, Steinmetz (SE &amp; iGSE), Eddy klasik pelat/silinder, Skin depth, dan Bertotti 3 komponen</li>
    <li>Ringkasan koreksi praktis: $k_s$ (<em>stacking factor</em>), $\mathrm{BF}$ (<em>building factor</em>), $F_f$ (<em>form factor</em>), dan $\Delta T$</li>
    <li>Konversi cepat CGS ke SI dan $\mathrm{mW/cm^3}$ ke $\mathrm{W/kg}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel notasi terpadu (SI) yang konsisten dengan Bab 1–17.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar ini sebagai alat periksa cepat saat mengolah katalog produsen maupun menurunkan soal latihan dari bab-bab sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi dimensi: pada rumus $P_{ec,v} = \frac{\pi^2 d^2 f^2 B_m^2}{6\rho_e}$, dimensi adalah $\frac{\mathrm{m^2\cdot s^{-2}\cdot (V\cdot s/m^2)^2}}{\Omega\cdot\mathrm{m}} = \frac{\mathrm{V^2}}{\Omega\cdot\mathrm{m^3}} = \mathrm{W/m^3}$ (valid!). Latihan: Verifikasi dimensi rumus Warburg $P_h = f \oint H\,dB$. Jawaban: $\mathrm{s^{-1}\cdot (A/m)\cdot (V\cdot s/m^2) = V\cdot A/m^3 = W/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berisi ringkasan persamaan makroskopis yang telah diturunkan di bab sebelumnya tanpa memperkenalkan materi baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup referensi praktis untuk seluruh seri Buku 14. Sumber: Jiles (2015); Bertotti (1988); Venkatachalam et al. (2002).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai konstanta tanpa mengecek apakah rumusnya memakai basis volume ($\mathrm{W/m^3}$) atau massa ($\mathrm{W/kg}$).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 15, Buku 16, Buku 17, dan Bidang 04</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan peta kelanjutan belajar setelah pembaca menguasai histeresis dan rugi inti transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan buku rujukan lanjutan yang tepat sesuai kebutuhan fisika maupun rekayasa sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 15 (<em>Superkonduktor: Mengusir Medan Magnet</em>): diamagnetisme sempurna dan aplikasi medan tinggi tanpa rugi ohmik</li>
    <li>Buku 16 (<em>Penyimpanan Energi: Induktor Inti dan Transformator</em>): $1/2 LI^2$, induktansi mutual, dan catu daya switching</li>
    <li>Buku 17 (<em>Studi Kasus Bahan Magnetik: Memilih Inti Transformator</em>): perbandingan penuh dan trade-off biaya–kinerja</li>
    <li>Bidang 04 (<em>KELISTRIKAN</em>): perancangan mekanik, isolasi tegangan tinggi, pendinginan minyak, dan proteksi jaringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan lintas buku dalam Rumpun <em>Elektromagnetisme dalam Bahan Dielektrik dan Magnetik</em> dan lintas bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kelanjutan studi: (1) bila fokus Anda adalah perancangan konverter daya dan induktor, lanjutkan ke Buku 16; (2) bila fokus Anda adalah pengadaan dan komparasi menyeluruh empat material inti untuk satu spesifikasi proyek, lanjutkan ke Buku 17; (3) bila fokus Anda adalah desain transformator distribusi PLN lengkap, lanjutkan ke Bidang 04 KELISTRIKAN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan modal hitungan rugi inti dari Buku 14, pembaca siap membandingkan total rugi + biaya investasi inti GOES vs amorf pada trafo distribusi $250\,\mathrm{kVA}$ di Buku 17 secara utuh. Latihan: Ke buku manakah Anda harus merujuk jika ingin mempelajari induktansi bocor dan <em>skin effect</em> pada kawat tembaga Litz? Jawaban: Buku 16 (<em>Penyimpanan Energi: Induktor Inti dan Transformator</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memulai pembahasan materi baru milik buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 14 secara runtut dan harmonis dengan peta rumpun di Bab 1D. Sumber: Cullity &amp; Graham (2009); Jiles (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selesainya perhitungan rugi inti sudah cukup untuk langsung membangun transformator tegangan tinggi tanpa analisis isolasi dan proteksi Bidang 04.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan berikut telah diverifikasi dari literatur ilmiah primer, buku teks otoritatif, dan standar internasional yang relevan dengan cakupan Buku 14.</p>
<ol>
  <li><strong>Bertotti, G. (1988).</strong> General properties of power losses in soft ferromagnetic materials. <em>IEEE Transactions on Magnetics</em> 24(1), 621–630. doi:10.1109/20.43994.</li>
  <li><strong>Bozorth, R. M. (1993).</strong> Ferromagnetism (edisi cetak ulang klasik 1951). <em>Wiley-IEEE Press.</em> ISBN 978-0-780-31032-2.</li>
  <li><strong>Cullity, B. D., &amp; Graham, C. D. (2009).</strong> Introduction to Magnetic Materials (ed. ke-2). <em>John Wiley &amp; Sons.</em> ISBN 978-0-471-47741-9.</li>
  <li><strong>Fiorillo, F. (2004).</strong> Measurement and Characterization of Magnetic Materials. <em>Elsevier / Academic Press.</em> ISBN 978-0-12-257251-7.</li>
  <li><strong>IEC 60404-2:1996+AMD1:2008.</strong> Magnetic materials — Part 2: Methods of measurement of the magnetic properties of electrical steel sheet and strip by means of an Epstein frame. <em>International Electrotechnical Commission.</em> Standar internasional.</li>
  <li><strong>IEC 60404-3:2022.</strong> Magnetic materials — Part 3: Methods of measurement of the magnetic properties of electrical steel strip and sheet by means of a single sheet tester. <em>International Electrotechnical Commission.</em> Standar internasional.</li>
  <li><strong>IEC 60404-8-7:2020.</strong> Magnetic materials — Part 8-7: Specifications for individual materials — Cold-rolled grain-oriented electrical steel strip and sheet delivered in the fully-processed state. <em>International Electrotechnical Commission.</em> Standar internasional.</li>
  <li><strong>Jiles, D. C. (2015).</strong> Introduction to Magnetism and Magnetic Materials (ed. ke-3). <em>CRC Press.</em> ISBN 978-1-4822-3887-7.</li>
  <li><strong>Jiles, D. C., &amp; Atherton, D. L. (1986).</strong> Theory of ferromagnetic hysteresis. <em>Journal of Magnetism and Magnetic Materials</em> 61(1–2), 48–60. doi:10.1016/0304-8853(86)90066-1.</li>
  <li><strong>Preisach, F. (1935).</strong> Über die magnetische Nachwirkung. <em>Zeitschrift für Physik</em> 94, 277–302. doi:10.1007/BF01349418.</li>
  <li><strong>Snelling, E. C. (1988).</strong> Soft Ferrites: Properties and Applications (ed. ke-2). <em>Butterworths.</em> ISBN 978-0-408-02760-1.</li>
  <li><strong>Steinmetz, C. P. (1892).</strong> On the law of hysteresis. <em>Transactions of the American Institute of Electrical Engineers</em> 9(2), 3–64. doi:10.1109/T-AIEE.1892.5570437.</li>
  <li><strong>Venkatachalam, K., Sullivan, C. R., Abdallah, T., &amp; Tacca, H. (2002).</strong> Accurate prediction of ferrite core loss with nonsinusoidal waveforms using only Steinmetz parameters. <em>2002 IEEE Workshop on Computers in Power Electronics (COMPEL)</em> 36–41. doi:10.1109/CIPE.2002.1196712.</li>
</ol>
</details>
