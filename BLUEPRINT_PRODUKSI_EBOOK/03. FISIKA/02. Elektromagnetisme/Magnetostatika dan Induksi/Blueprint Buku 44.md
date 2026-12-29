<h1>Induksi Faraday dan Hukum Lenz: Listrik dari Gerakan</h1>

<h2>Daftar Bab Buku 44</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 02. Elektromagnetisme / Magnetostatika dan Induksi</p>
<p><strong>Batas Cakupan:</strong> Fluks magnetik dan fluks tautan (flux linkage); hukum induksi Faraday (integral dan diferensial); hukum Lenz dan kekekalan energi; konduktor bergerak dalam medan magnet (GGL motional); medan listrik induksi; generator sederhana (AC dan DC); transformator pengantar; arus eddy (arus pusar); GGL lawan (back EMF); neraca energi dan daya; serta aplikasi (dinamo, mikrofon dinamis, dan pengisian daya nirkabel). TIDAK membahas rangkaian AC penuh dan fasor impedansi (milik Buku 46) dan TIDAK membahas induktansi diri/bersama serta energi medan magnet lengkap (milik Buku 45).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (ed. ke-5). Cambridge University Press.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (ed. ke-3). Cambridge University Press.</li>
<li>Sadiku, M. N. O. (2018). <em>Elements of Electromagnetics</em> (ed. ke-7). Oxford University Press.</li>
<li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (ed. ke-3). John Wiley &amp; Sons.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Prasyarat, dan Lompatan ke Medan Berubah Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menjembatani magnetostatika (Buku 42-43) menuju elektrodinamika dasar melalui hukum induksi Faraday.</p>
  <details>
  <summary><h3>A. Kedudukan Induksi Faraday dalam Elektromagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 44 sebagai pintu keluar dari rezim statik menuju medan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana perubahan fluks magnetik membangkitkan GGL dan medan listrik non-konservatif.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi dari div/curl terpisah ke keterkopelan E dan B; perbedaan peran Buku 44 (Faraday/Lenz) vs Buku 45 (induktansi dan energi medan) vs Buku 46 (rangkaian AC penuh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GGL induksi emf (volt); fluks magnetik Phi_B (weber); fluks tautan lambda_m = N Phi_B (Wb lilitan); laju perubahan dPhi_B/dt (Wb/s = V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip utama: periksa apakah B(t), luas A(t), atau orientasi sudut theta(t) berubah terhadap waktu; setiap perubahan menghasilkan dPhi_B/dt tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fluks yang menembus kumparan tunggal berubah linear dari 0 menjadi 0,04 Wb dalam selang 0,02 s; besar GGL induksi adalah |emf| = 0,04/0,02 = 2,0 V. Latihan: Jika kumparan tersebut memiliki 50 lilitan identik, berapa GGL totalnya? Jawaban: 50 x 2,0 = 100 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian RLC fasor penuh (milik Buku 46) dan tidak menghitung induktansi diri maupun energi medan magnet lengkap (milik Buku 45).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1 membuka kajian elektrodinamika lewat percobaan induksi Faraday; Buku 42 dan Buku 43 sebagai prasyarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan medan magnet kuat statis saja sudah cukup menimbulkan arus induksi pada kumparan diam.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi Fluks, Orientasi Luas, dan Tanda Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan arah normal permukaan dA terhadap orientasi lintasan loop C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan tanda bebas galat pada persamaan emf = -N dPhi_B/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan tangan kanan untuk arah normal permukaan; makna fisis tanda negatif sebagai hukum Lenz; perbedaan tegangan elektrostatik V dan GGL induksi emf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor luas A = A n_hat (m^2); sudut theta antara B dan n_hat; elemen panjang loop dl (m); hambatan loop R (ohm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tanda: (1) pilih arah positif loop; (2) tentukan n_hat lewat tangan kanan; (3) hitung Phi_B = B A cos(theta); (4) evaluasi emf = -N dPhi_B/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan B menuju +z naik dari 0,10 T ke 0,30 T dalam 0,05 s pada loop luas 0,20 m^2 dengan n_hat = +z; dPhi_B/dt = +0,80 Wb/s sehingga emf = -0,80 V (berarah searah jarum jam jika dilihat dari +z). Latihan: Apa arti jika nilai emf bernilai positif? Jawaban: Arah GGL induksi searah dengan orientasi positif loop yang dipilih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan relativitas khusus dari transformasi Lorentz E dan B secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.1-7.2 menggarisbawahi konsistensi tanda fluks dan arah emf induksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif ketika menentukan polaritas tegangan induksi pada kumparan.</p>
  </details>
  <details>
  <summary><h3>C. Satuan SI, Verifikasi Dimensi, dan Orde Besar Praktis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi konversi volt, weber per detik, dan tesla meter persegi per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa homogenitas satuan pada GGL motional, GGL transformator, dan daya disipasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan 1 V = 1 Wb/s = 1 T m^2/s = 1 J/C; skala daya pada pengisian daya nirkabel, dinamo sepeda, dan trafo distribusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volt (V); ampere (A); watt (W); weber (Wb); tesla (T); ohm (ohm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dimensi emf motional: [B v L] = (N/(A m))(m/s)(m) = N m / (A s) = J/C = V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang logam L = 0,50 m bergerak v = 4,0 m/s tegak lurus medan B = 0,25 T membangkitkan GGL motional emf = B v L = 0,50 V. Latihan: Jika ujung batang dihubungkan ke resistor 2,5 ohm, berapa daya listrik yang didisipasi? Jawaban: P = V^2/R = 0,25/2,5 = 0,10 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan satuan CGS Gaussian secara tercampur dengan SI.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.1-9.2 merangkum besaran dan satuan dasar medan berubah waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung fluks dari diameter atau keliling tanpa mengonversi luas ke meter persegi.</p>
  </details>
  <details>
  <summary><h3>D. Tiga Eksperimen Historis Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori dengan tiga skenario klasik pengamatan Michael Faraday tahun 1831.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan setiap fenomena induksi ke dalam kategori loop bergerak, medan berubah, atau perubahan orientasi.</p>
  <h4>Poin bahasan</h4>
  <p>Menarik loop dari magnet; menggerakkan magnet mendekati kumparan; mengubah arus pada kumparan primer di sebelah kumparan sekunder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skenario 1 (B statis, loop bergerak); Skenario 2 (loop diam, sumber bergerak); Skenario 3 (keduanya diam, B(t) berubah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji klasifikasi: cek mana yang berubah terhadap waktu di kerangka laboratorium: geometri/posisi loop atau nilai medan magnet B(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggerakkan magnet batang menuju kumparan diam menghasilkan kenaikan fluks dan pulsa arus singkat; membalik arah gerakan magnet langsung membalik tanda pulsa arus. Latihan: Jika magnet dan kumparan bergerak bersama dengan kecepatan vektor identik, berapa GGL induksinya? Jawaban: 0 V karena tidak ada perubahan fluks relatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian sejarah dibatasi pada relevansi fisis model kerja Faraday.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1 membahas ketiga eksperimen sebagai dasar hukum universal fluks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan medan dari arus primer dan gerakan magnet merupakan dua hukum yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Medan Listrik Elektrostatik dan Medan Listrik Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan sifat non-konservatif medan listrik E_ind yang melingkar tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan medan E yang dihasilkan muatan diam dari E yang dihasilkan dB/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat konservatif int E_stat . dl = 0 vs non-konservatif int E_ind . dl = -dPhi_B/dt; alasan voltmeter dapat membaca nilai berbeda pada dua sisi loop induksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_ind (V/m atau N/C); curl(E) = -dB/dt (V/m^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memisahkan keduanya, periksa divergensi (sumber muatan) dan curl (perubahan medan magnet terhadap waktu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida silinder dengan dB/dt = 2,0 T/s dan radius R = 0,05 m, di dalam solenoida timbul E_ind melingkar dengan integral keliling di r = 0,02 m sebesar -2,513e-3 V. Latihan: Apakah beda potensial skalar tunggal V_ab terdefinisi unik pada medan induksi? Jawaban: Tidak, nilainya bergantung pada jalur pengukuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memodelkan gelombang elektromagnetik merambat bebas di vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4 menjelaskan mengapa voltmeter membaca hasil bergantung posisi kabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendefinisikan potensial elektrostatik tunggal bagi loop yang menembus medan dB/dt.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 44</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan urutan pembelajaran dari fluks tautan hingga aplikasi dinamo dan pengisian daya nirkabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan struktur empat blok materi agar pembaca dapat memilih jalur praktis maupun teoretis.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fluks, Faraday, &amp; Lenz (Bab 1-5, 26 subbab); Blok II GGL Motional &amp; Medan Listrik Induksi (Bab 6-9, 20 subbab); Blok III Generator, Transformator, &amp; Arus Eddy (Bab 10-14, 25 subbab); Blok IV Energi, Kesalahan Umum, Aplikasi, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur: 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur ringkas aplikasi: Bab 1.B -&gt; Bab 3 -&gt; Bab 4 -&gt; Bab 6 -&gt; Bab 10 -&gt; Bab 11 -&gt; Bab 17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang fokus pada prinsip dasar charger nirkabel dapat mengikuti Bab 1.F -&gt; Bab 3 -&gt; Bab 11 -&gt; Bab 17.B. Latihan: Bab manakah yang membahas gaya pengereman akibat arus eddy? Jawaban: Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan Buku 45 (induktansi dan energi medan magnet) maupun Buku 46 (analisis rangkaian AC kompleks).</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2-9.4 mendukung urutan topik dari hukum Faraday ke aplikasi transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempelajari persamaan transformator tanpa memahami hukum Lenz dan fluks tautan terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fluks Magnetik dan Fluks Tautan (Flux Linkage)</h2></summary>
<p><strong>Catatan:</strong> Menghitung secara akurat besaran dasar yang menjadi bahan baku hukum induksi Faraday.</p>
  <details>
  <summary><h3>A. Fluks Magnetik pada Permukaan Datar dan Medan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.A: Phi_B = B A cos(theta) untuk sudut kemiringan theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme fluks magnetik pada permukaan datar dan medan seragam untuk bahasan fluks magnetik dan fluks tautan (flux linkage).</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 2.A mengulas Phi_B = B A cos(theta) untuk sudut kemiringan theta serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi fluks magnetik pada permukaan datar dan medan seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 2.A: uji satuan volt sebelum memakai Phi_B = B A cos(theta) untuk sudut kemiringan theta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop seluas 0,05 m^2 berada dalam medan B = 0,40 T dengan normal membentuk sudut 60 derajat; fluks magnetiknya adalah 0,40 x 0,05 x 0,5 = 0,010 Wb. Latihan: Pada sudut theta berapa fluks magnetik bernilai tepat nol? Jawaban: theta = 90 derajat (bidang loop sejajar garis medan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 2.A.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 2.A, fluks magnetik pada permukaan datar dan medan seragam).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di fluks magnetik pada permukaan datar dan medan seragam.</p>
  </details>
  <details>
  <summary><h3>B. Fluks pada Medan Tak Seragam Menggunakan Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.B: integral permukaan Phi_B = int_S B . dA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip fluks pada medan tak seragam menggunakan integrasi pada lingkup fluks magnetik dan fluks tautan (flux linkage).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 2.B menyoroti integral permukaan Phi_B = int_S B . dA dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk fluks pada medan tak seragam menggunakan integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 2.B: evaluasi integral permukaan Phi_B = int_S B . dA, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi sisi a = 0,10 m terletak sejajar kawat lurus 10 A mulai jarak s_1 = 0,02 m ke s_2 = 0,12 m; integrasi (mu_0 I a/2pi) ln(s_2/s_1) memberi Phi_B = 3,584e-7 Wb. Latihan: Mengapa rumus sederhana B A gagal untuk loop di samping kawat lurus? Jawaban: Karena besar medan B turun sebagai 1/s melintasi luas loop.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 2.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 2.B, fluks pada medan tak seragam menggunakan integrasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada fluks pada medan tak seragam menggunakan integrasi.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Fluks Tautan lambda_m = N Phi_B</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.C: pengalian jumlah lilitan efektif untuk kumparan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi konsep fluks tautan lambda_m = n phi_b di dalam kajian fluks magnetik dan fluks tautan (flux linkage).</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 2.C ialah pengalian jumlah lilitan efektif untuk kumparan terpadu dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun konsep fluks tautan lambda_m = n phi_b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 2.C: turunkan fluks lalu terapkan pengalian jumlah lilitan efektif untuk kumparan terpadu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan solenoida N = 400 lilitan memotong fluks inti sebesar 2,5e-4 Wb per lilitan; total fluks tautan mencapai lambda_m = 0,10 Wb lilitan. Latihan: Jika 10% fluks hanya menaut setengah jumlah lilitan, bagaimana cara menghitung lambda_m? Jawaban: Jumlahkan fluks masing-masing lilitan secara individual: sum Phi_k.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 2.C, konsep fluks tautan lambda_m = n phi_b).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di konsep fluks tautan lambda_m = n phi_b.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Fluks karena Tiga Faktor Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.D: ekspansi d(B A cos theta)/dt menjadi tiga suku diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum perubahan fluks karena tiga faktor terpisah sepanjang bab fluks magnetik dan fluks tautan (flux linkage).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 2.D: ekspansi d(B A cos theta)/dt menjadi tiga suku diferensial beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di perubahan fluks karena tiga faktor terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 2.D: pilih normal permukaan pada ekspansi d(B A cos theta)/dt menjadi tiga suku diferensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk B = 0,20 T konstan, loop seluas 0,10 m^2 berputar dengan omega = 50 rad/s menghasilkan dPhi_B/dt = -B A omega sin(omega t) dengan amplitudo 1,00 Wb/s. Latihan: Suku mana yang dominan pada transformator diam berinti tetap? Jawaban: Suku A cos(theta) dB/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 2.D, perubahan fluks karena tiga faktor terpisah).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada perubahan fluks karena tiga faktor terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Fluks dengan Search Coil (Fluksmeter)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.E: integrasi tegangan terhadap waktu int emf dt = delta lambda_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan pengukuran fluks dengan search coil (fluksmeter) dalam topik fluks magnetik dan fluks tautan (flux linkage).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 2.E mencakup integrasi tegangan terhadap waktu int emf dt = delta lambda_m dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur pengukuran fluks dengan search coil (fluksmeter).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 2.E: gabungkan hukum Ohm bersama integrasi tegangan terhadap waktu int emf dt = delta lambda_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan uji 100 lilitan luas 1,0e-4 m^2 ditarik keluar dari medan homogen dalam waktu singkat; integral tegangan tercatat 0,025 V s, sehingga B = 0,025 / (100 x 1e-4) = 2,50 T. Latihan: Apakah kecepatan penarikan kumparan memengaruhi total integral tegangan? Jawaban: Tidak, hanya memengaruhi bentuk pulsa tegangan sesaat.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 2.E mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 2.E, pengukuran fluks dengan search coil (fluksmeter)).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung pengukuran fluks dengan search coil (fluksmeter).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hukum Induksi Faraday dalam Bentuk Integral dan Diferensial</h2></summary>
<p><strong>Catatan:</strong> Merumuskan hukum Faraday secara utuh beserta keterhubungannya dengan persamaan Maxwell.</p>
  <details>
  <summary><h3>A. Bentuk Integral Hukum Faraday emf = -N dPhi_B/dt</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.A: evaluasi GGL untuk fungsi B(t) linear, kuadratik, dan sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum bentuk integral hukum faraday emf = -n dphi_b/dt sepanjang bab hukum induksi faraday dalam bentuk integral dan diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 3.A: evaluasi GGL untuk fungsi B(t) linear, kuadratik, dan sinusoidal beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di bentuk integral hukum faraday emf = -n dphi_b/dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 3.A: pilih normal permukaan pada evaluasi GGL untuk fungsi B(t) linear, kuadratik, dan sinusoidal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika fluks mengikuti Phi_B(t) = 0,05 sin(100pi t) Wb pada kumparan N = 20 lilitan, maka emf(t) = -20 x 0,05 x 100pi cos(100pi t) = -314,2 cos(100pi t) V. Latihan: Pada saat Phi_B mencapai nilai maksimum, berapa besar GGL induksinya? Jawaban: 0 V, karena kemiringan dPhi_B/dt bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 3.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.15 (Bab 3.A, bentuk integral hukum faraday emf = -n dphi_b/dt).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung bentuk integral hukum faraday emf = -n dphi_b/dt.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Bentuk Diferensial nabla x E = -dB/dt</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.B: penerapan Teorema Stokes pada permukaan diam S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan penurunan bentuk diferensial nabla x e = -db/dt dalam topik hukum induksi faraday dalam bentuk integral dan diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 3.B mencakup penerapan Teorema Stokes pada permukaan diam S dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur penurunan bentuk diferensial nabla x e = -db/dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 3.B: gabungkan hukum Ohm bersama penerapan Teorema Stokes pada permukaan diam S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan magnet homogen memenuhi B(t) = (0, 0, 0,80 t^2) T, maka pada t = 2,0 s nilai curl E lokal adalah (0, 0, -3,20) V/m^2. Latihan: Apa arti fisis jika dB/dt bernilai nol di suatu ruang? Jawaban: Medan listrik di ruang itu kembali bersifat konservatif (curl E = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 3.B mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.15 (Bab 3.B, penurunan bentuk diferensial nabla x e = -db/dt).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di penurunan bentuk diferensial nabla x e = -db/dt.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Faraday pada Permukaan Tertutup dan Loop Bercabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.C: evaluasi Kirchhoff yang disesuaikan untuk rangkaian berinduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme hukum faraday pada permukaan tertutup dan loop bercabang untuk bahasan hukum induksi faraday dalam bentuk integral dan diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 3.C mengulas evaluasi Kirchhoff yang disesuaikan untuk rangkaian berinduksi serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi hukum faraday pada permukaan tertutup dan loop bercabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 3.C: uji satuan volt sebelum memakai evaluasi Kirchhoff yang disesuaikan untuk rangkaian berinduksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam loop dengan dua resistor berbeda R_1 = 2 ohm dan R_2 = 6 ohm mengelilingi solenoida ber-emf = 4,0 V, arus sirkulasi I = 4,0/8,0 = 0,50 A sehingga jatuh tegangan melintasi R_1 adalah 1,0 V dan R_2 adalah 3,0 V. Latihan: Mengapa dua voltmeter di luar loop yang mengukur titik sama bisa berbeda bacaan? Jawaban: Karena kabel probe membentuk loop tambahan yang menaut fluks dB/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 3.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.15 (Bab 3.C, hukum faraday pada permukaan tertutup dan loop bercabang).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada hukum faraday pada permukaan tertutup dan loop bercabang.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan dengan Potensial Vektor E_ind = -dA/dt</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.D: penurunan langsung dari substitusi B = nabla x A ke curl E = -dB/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip hubungan dengan potensial vektor e_ind = -da/dt pada lingkup hukum induksi faraday dalam bentuk integral dan diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 3.D menyoroti penurunan langsung dari substitusi B = nabla x A ke curl E = -dB/dt dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk hubungan dengan potensial vektor e_ind = -da/dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 3.D: evaluasi penurunan langsung dari substitusi B = nabla x A ke curl E = -dB/dt, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan B = nabla x A memberi curl(E + dA/dt) = 0, sehingga secara umum E = -grad(V) - dA/dt di mana suku kedua adalah medan listrik induksi murni. Latihan: Dalam gauge Coulomb di ruang tanpa muatan bebas, berapa besar V? Jawaban: 0, sehingga E = -dA/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.15 (Bab 3.D, hubungan dengan potensial vektor e_ind = -da/dt).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di hubungan dengan potensial vektor e_ind = -da/dt.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Kuantitatif antara dB/dt dan Arus Induksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.E: menggabungkan hukum Faraday dengan hukum Ohm I_ind = emf / R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi hubungan kuantitatif antara db/dt dan arus induksi di dalam kajian hukum induksi faraday dalam bentuk integral dan diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 3.E ialah menggabungkan hukum Faraday dengan hukum Ohm I_ind = emf / R dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun hubungan kuantitatif antara db/dt dan arus induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 3.E: turunkan fluks lalu terapkan menggabungkan hukum Faraday dengan hukum Ohm I_ind = emf / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan N = 50 lilitan, luas 0,02 m^2, hambatan total 4,0 ohm mengalami perubahan B dari 0,60 T ke 0,20 T dalam 0,10 s; GGL induksi = 4,0 V dan arus induksi I = 1,0 A. Latihan: Berapa muatan total yang mengalir melintasi kawat selama perubahan tersebut? Jawaban: Q = |delta lambda_m| / R = 0,40 / 4,0 = 0,10 C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.15 (Bab 3.E, hubungan kuantitatif antara db/dt dan arus induksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada hubungan kuantitatif antara db/dt dan arus induksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hukum Lenz dan Penentuan Arah Arus Induksi</h2></summary>
<p><strong>Catatan:</strong> Membangun intuisi konservasi energi melalui analisis arah medan induksi yang menentang perubahan fluks.</p>
  <details>
  <summary><h3>A. Pernyataan Fisis Hukum Lenz</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.A: arus induksi menghasilkan B_ind yang melawan perubahan fluks penyebabnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip pernyataan fisis hukum lenz pada lingkup hukum lenz dan penentuan arah arus induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 4.A menyoroti arus induksi menghasilkan B_ind yang melawan perubahan fluks penyebabnya dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk pernyataan fisis hukum lenz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 4.A: evaluasi arus induksi menghasilkan B_ind yang melawan perubahan fluks penyebabnya, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan masuk bidang (silang) semakin melemah, perubahan fluks mengarah keluar; arus induksi mengalir searah jarum jam guna membangkitkan medan masuk tambahan untuk menahan penurunan fluks. Latihan: Apakah hukum Lenz selalu melawan arah medan B awal? Jawaban: Tidak, melainkan melawan arah PERUBAHAN (dB/dt) medan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 4.A.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.2.1 (Bab 4.A, pernyataan fisis hukum lenz).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada pernyataan fisis hukum lenz.</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi Hukum Lenz terhadap Kekekalan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.B: uji kontradiksi bila tanda hukum Lenz positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi konsekuensi hukum lenz terhadap kekekalan energi di dalam kajian hukum lenz dan penentuan arah arus induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 4.B ialah uji kontradiksi bila tanda hukum Lenz positif dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun konsekuensi hukum lenz terhadap kekekalan energi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 4.B: turunkan fluks lalu terapkan uji kontradiksi bila tanda hukum Lenz positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika arus induksi justru memperkuat perubahan fluks, magnet yang dijatuhkan ke kumparan akan dipercepat sendiri dan menciptakan energi kinetik serta panas tak terbatas dari ketiadaan. Latihan: Bentuk energi apa yang diubah menjadi energi panas Joule pada loop konduktor? Jawaban: Kerja mekanik gaya luar yang menggerakkan magnet atau sumber daya arus primer.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 4.B.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.2.1 (Bab 4.B, konsekuensi hukum lenz terhadap kekekalan energi).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung konsekuensi hukum lenz terhadap kekekalan energi.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Empat Langkah Menentukan Arah Arus Induksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.C: metode cepat untuk magnet jatuh, kawat ditarik, dan saklar dibuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum prosedur empat langkah menentukan arah arus induksi sepanjang bab hukum lenz dan penentuan arah arus induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 4.C: metode cepat untuk magnet jatuh, kawat ditarik, dan saklar dibuka beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di prosedur empat langkah menentukan arah arus induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 4.C: pilih normal permukaan pada metode cepat untuk magnet jatuh, kawat ditarik, dan saklar dibuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet kutub utara dijatuhkan mendekati cincin mendatar dari atas; fluks ke bawah bertambah -&gt; B_ind mengarah ke atas -&gt; jari kanan melingkar berlawanan arah jarum jam dilihat dari atas. Latihan: Bagaimana arah arus saat kutub utara magnet menjauh ke bawah meninggalkan cincin? Jawaban: Searah jarum jam dilihat dari atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 4.C.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.2.1 (Bab 4.C, prosedur empat langkah menentukan arah arus induksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di prosedur empat langkah menentukan arah arus induksi.</p>
  </details>
  <details>
  <summary><h3>D. Cincin Logam Melompat (Eksperimen Thomson)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.D: gaya tolak magnetik kuat saat arus AC/pulsa diaktifkan di solenoida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan cincin logam melompat (eksperimen thomson) dalam topik hukum lenz dan penentuan arah arus induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 4.D mencakup gaya tolak magnetik kuat saat arus AC/pulsa diaktifkan di solenoida dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur cincin logam melompat (eksperimen thomson).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 4.D: gabungkan hukum Ohm bersama gaya tolak magnetik kuat saat arus AC/pulsa diaktifkan di solenoida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat solenoida vertikal dialiri arus naik cepat, cincin aluminium di atasnya dialiri arus induksi berlawanan sehingga timbul kutub sejenis yang menolak cincin melompat ke atas. Latihan: Apa yang terjadi jika cincin aluminium tersebut dibelah sedikit sehingga terbuka? Jawaban: Cincin tidak melompat karena arus induksi tertutup tidak bisa terbentuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 4.D mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.2.1 (Bab 4.D, cincin logam melompat (eksperimen thomson)).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada cincin logam melompat (eksperimen thomson).</p>
  </details>
  <details>
  <summary><h3>E. Hukum Lenz pada Saklar Rangkaian Induktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.E: kemunculan lonjakan tegangan (flyback) saat arus diputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme hukum lenz pada saklar rangkaian induktif untuk bahasan hukum lenz dan penentuan arah arus induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 4.E mengulas kemunculan lonjakan tegangan (flyback) saat arus diputus serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi hukum lenz pada saklar rangkaian induktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 4.E: uji satuan volt sebelum memakai kemunculan lonjakan tegangan (flyback) saat arus diputus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat saklar solenoida DC dibuka tiba-tiba, arus jatuh drastis sehingga GGL induksi besar berusaha mempertahankan arus searah arah semula dan menimbulkan percikan api pada kontak saklar. Latihan: Komponen apa yang lazim dipasang untuk melindungi transistor dari tegangan flyback ini? Jawaban: Dioda flyback (freewheeling diode) paralel terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.2.1 (Bab 4.E, hukum lenz pada saklar rangkaian induktif).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di hukum lenz pada saklar rangkaian induktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gaya, Torsi, dan Ketidakseragaman pada Konduktor Induksi</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan hukum Lenz dengan gaya pengereman Lorentz pada muatan arus induksi.</p>
  <details>
  <summary><h3>A. Gaya Pengereman Magnetik pada Loop Ditarik Keluar Medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.A: menghitung F_mag = B^2 L^2 v / R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan gaya pengereman magnetik pada loop ditarik keluar medan dalam topik gaya, torsi, dan ketidakseragaman pada konduktor induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 5.A mencakup menghitung F_mag = B^2 L^2 v / R dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur gaya pengereman magnetik pada loop ditarik keluar medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 5.A: gabungkan hukum Ohm bersama menghitung F_mag = B^2 L^2 v / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi lebar L = 0,20 m, hambatan R = 0,50 ohm ditarik dengan v = 2,0 m/s keluar dari medan B = 0,50 T; emf = 0,20 V, I = 0,40 A, gaya pengereman F = B I L = 0,040 N melawan kecepatan. Latihan: Berapa gaya tarik luar minimum untuk menjaga kecepatan tetap 2,0 m/s? Jawaban: 0,040 N.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 5.A mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Purcell dan Morin (2013), Bab 7.1 (Bab 5.A, gaya pengereman magnetik pada loop ditarik keluar medan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di gaya pengereman magnetik pada loop ditarik keluar medan.</p>
  </details>
  <details>
  <summary><h3>B. Kesetaraan Daya Mekanik dan Daya Disipasi Joule</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.B: pembuktian F v = I^2 R = B^2 L^2 v^2 / R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme kesetaraan daya mekanik dan daya disipasi joule untuk bahasan gaya, torsi, dan ketidakseragaman pada konduktor induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 5.B mengulas pembuktian F v = I^2 R = B^2 L^2 v^2 / R serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi kesetaraan daya mekanik dan daya disipasi joule.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 5.B: uji satuan volt sebelum memakai pembuktian F v = I^2 R = B^2 L^2 v^2 / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada contoh di atas, daya mekanik F v = 0,040 x 2,0 = 0,080 W, tepat sama dengan daya panas Joule I^2 R = (0,40)^2 x 0,50 = 0,080 W. Latihan: Apa yang terjadi pada daya tersebut jika hambatan R digandakan? Jawaban: Turun menjadi setengahnya (0,040 W).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Purcell dan Morin (2013), Bab 7.1 (Bab 5.B, kesetaraan daya mekanik dan daya disipasi joule).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada kesetaraan daya mekanik dan daya disipasi joule.</p>
  </details>
  <details>
  <summary><h3>C. Loop Jatuh Bebas Melalui Medan Magnet Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.C: analisis kecepatan terminal v_t = m g R / (B^2 L^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip loop jatuh bebas melalui medan magnet lokal pada lingkup gaya, torsi, dan ketidakseragaman pada konduktor induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 5.C menyoroti analisis kecepatan terminal v_t = m g R / (B^2 L^2) dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk loop jatuh bebas melalui medan magnet lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 5.C: evaluasi analisis kecepatan terminal v_t = m g R / (B^2 L^2), cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop bermassa m = 0,020 kg, lebar L = 0,20 m, R = 0,40 ohm jatuh ke tepi medan B = 0,50 T; kecepatan terminal tercapai saat gaya berat sama dengan gaya rem: v_t = (0,02 x 9,8 x 0,4)/(0,25 x 0,04) = 7,84 m/s. Latihan: Mengapa percepatan awal loop saat baru mulai masuk masih mendekati g? Jawaban: Karena saat v ~ 0, arus induksi dan gaya rem magnetik masih mendekati nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 5.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Purcell dan Morin (2013), Bab 7.1 (Bab 5.C, loop jatuh bebas melalui medan magnet lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung loop jatuh bebas melalui medan magnet lokal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Aturan Fluks untuk Loop Tak Kaku yang Berubah Bentuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.D: kasus loop kawat melingkar yang ditarik mengerut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi peran aturan fluks untuk loop tak kaku yang berubah bentuk di dalam kajian gaya, torsi, dan ketidakseragaman pada konduktor induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 5.D ialah kasus loop kawat melingkar yang ditarik mengerut dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun peran aturan fluks untuk loop tak kaku yang berubah bentuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 5.D: turunkan fluks lalu terapkan kasus loop kawat melingkar yang ditarik mengerut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat lentur keliling konstan dipersempit luasnya dari 0,04 m^2 menjadi 0,01 m^2 dalam 0,10 s di dalam medan homogen B = 0,30 T; emf rata-rata = 0,30 x 0,03 / 0,10 = 0,090 V. Latihan: Apakah GGL ini berasal dari dB/dt atau gaya Lorentz motional? Jawaban: Dari gaya Lorentz motional pada segmen kawat yang bergerak menyusut.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Purcell dan Morin (2013), Bab 7.1 (Bab 5.D, peran aturan fluks untuk loop tak kaku yang berubah bentuk).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di peran aturan fluks untuk loop tak kaku yang berubah bentuk.</p>
  </details>
  <details>
  <summary><h3>E. Analogi Mekanis Peredam Induksi pada Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.E: pemakaian bingkai aluminium di galvanometer untuk redaman kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum analogi mekanis peredam induksi pada instrumen sepanjang bab gaya, torsi, dan ketidakseragaman pada konduktor induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 5.E: pemakaian bingkai aluminium di galvanometer untuk redaman kritis beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di analogi mekanis peredam induksi pada instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 5.E: pilih normal permukaan pada pemakaian bingkai aluminium di galvanometer untuk redaman kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan jarum galvanometer dililit pada bingkai aluminium agar arus induksi langsung mengerem osilasi jarum tanpa gesekan mekanis. Latihan: Mengapa redaman elektromagnetik lebih awet dibanding bantalan gesek? Jawaban: Karena tidak ada keausan fisik antar permukaan yang bergesekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Purcell dan Morin (2013), Bab 7.1 (Bab 5.E, analogi mekanis peredam induksi pada instrumen).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada analogi mekanis peredam induksi pada instrumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: GGL Motional: Konduktor Bergerak dalam Medan Magnet</h2></summary>
<p><strong>Catatan:</strong> Menurunkan GGL induksi dari gaya magnetik v x B pada pembawa muatan di dalam konduktor.</p>
  <details>
  <summary><h3>A. Penurunan emf = int (v x B) . dl pada Batang Lurus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.A: keseimbangan gaya listrik qE dan gaya magnet q v B di keadaan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi penurunan emf = int (v x b) . dl pada batang lurus di dalam kajian ggl motional: konduktor bergerak dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 6.A ialah keseimbangan gaya listrik qE dan gaya magnet q v B di keadaan terbuka dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun penurunan emf = int (v x b) . dl pada batang lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 6.A: turunkan fluks lalu terapkan keseimbangan gaya listrik qE dan gaya magnet q v B di keadaan terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sayap pesawat logam rentang L = 30 m terbang v = 250 m/s memotong komponen vertikal medan Bumi B_z = 5,0e-5 T; beda potensial antar ujung sayap emf = 5e-5 x 250 x 30 = 0,375 V. Latihan: Mengapa pesawat tidak bisa menyalakan lampu dari ujung sayap ke badan pesawat melalui kabel paralel? Jawaban: Karena kabel penghubung ikut bergerak dan menghasilkan GGL yang saling menghapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 6.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Sadiku (2018), Bab 9.2 (Bab 6.A, penurunan emf = int (v x b) . dl pada batang lurus).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada penurunan emf = int (v x b) . dl pada batang lurus.</p>
  </details>
  <details>
  <summary><h3>B. Konduktor Meluncur di Atas Rel U Bermuatan Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.B: analisis arus, tegangan terminal, dan daya seiring posisi x(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum konduktor meluncur di atas rel u bermuatan beban sepanjang bab ggl motional: konduktor bergerak dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 6.B: analisis arus, tegangan terminal, dan daya seiring posisi x(t) beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di konduktor meluncur di atas rel u bermuatan beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 6.B: pilih normal permukaan pada analisis arus, tegangan terminal, dan daya seiring posisi x(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang sepanjang 0,40 m bergerak v = 5,0 m/s di atas rel tak berhambatan yang dihubungkan resistor R = 2,0 ohm di dalam B = 0,60 T; emf = 1,20 V dan I = 0,60 A. Latihan: Berapa energi yang terserap resistor selama batang bergeser 1,0 m? Jawaban: t = 0,20 s; energi = I^2 R t = 0,144 J.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Sadiku (2018), Bab 9.2 (Bab 6.B, konduktor meluncur di atas rel u bermuatan beban).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di konduktor meluncur di atas rel u bermuatan beban.</p>
  </details>
  <details>
  <summary><h3>C. Cakram Faraday (Generator Homopolar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.C: integrasi radial int_0^R omega r B dr = (1/2) B omega R^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan cakram faraday (generator homopolar) dalam topik ggl motional: konduktor bergerak dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 6.C mencakup integrasi radial int_0^R omega r B dr = (1/2) B omega R^2 dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur cakram faraday (generator homopolar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 6.C: gabungkan hukum Ohm bersama integrasi radial int_0^R omega r B dr = (1/2) B omega R^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cakram tembaga radius R = 0,15 m diputar omega = 100 rad/s tegak lurus medan seragam B = 0,40 T; GGL antara poros dan tepi adalah 0,5 x 0,40 x 100 x 0,0225 = 0,45 V. Latihan: Mengapa cakram Faraday menghasilkan tegangan DC murni tanpa komutator? Jawaban: Karena garis gaya yang dipotong setiap jari-jari konstan arahnya sepanjang putaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 6.C mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Sadiku (2018), Bab 9.2 (Bab 6.C, cakram faraday (generator homopolar)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada cakram faraday (generator homopolar).</p>
  </details>
  <details>
  <summary><h3>D. Bukti Aturan Fluks Konsisten dengan Gaya Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.D: pembuktian matematis bahwa dPhi/dt = -int (v x B) . dl pada loop bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme bukti aturan fluks konsisten dengan gaya lorentz untuk bahasan ggl motional: konduktor bergerak dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 6.D mengulas pembuktian matematis bahwa dPhi/dt = -int (v x B) . dl pada loop bergerak serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi bukti aturan fluks konsisten dengan gaya lorentz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 6.D: uji satuan volt sebelum memakai pembuktian matematis bahwa dPhi/dt = -int (v x B) . dl pada loop bergerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan identitas vektor pada elemen luas v dt x dl menunjukkan bahwa laju perubahan fluks karena perpindahan batas selalu tepat sama dengan negatif integral motional (v x B) . dl. Latihan: Apakah gaya magnet sendiri melakukan usaha total pada arus motional? Jawaban: Tidak, gaya luar mekanis yang memasok usaha sementara magnet hanya membelokkan arahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Sadiku (2018), Bab 9.2 (Bab 6.D, bukti aturan fluks konsisten dengan gaya lorentz).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung bukti aturan fluks konsisten dengan gaya lorentz.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Konduktor Bergerak Sejajar Medan atau Tak Tegak Lurus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.E: pengaruh sudut antara v, B, dan vektor batang L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip kasus konduktor bergerak sejajar medan atau tak tegak lurus pada lingkup ggl motional: konduktor bergerak dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 6.E menyoroti pengaruh sudut antara v, B, dan vektor batang L dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk kasus konduktor bergerak sejajar medan atau tak tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 6.E: evaluasi pengaruh sudut antara v, B, dan vektor batang L, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang L = 1,0 m bergerak v = 10 m/s membentuk sudut 30 derajat terhadap medan B = 0,20 T (dengan batang tegak lurus keduanya); emf = B v L sin(30 derajat) = 1,0 V. Latihan: Berapa emf jika kecepatan batang sejajar penuh dengan arah medan B? Jawaban: 0 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 6.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.1.3; Sadiku (2018), Bab 9.2 (Bab 6.E, kasus konduktor bergerak sejajar medan atau tak tegak lurus).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di kasus konduktor bergerak sejajar medan atau tak tegak lurus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Medan Listrik Induksi E_ind akibat dB/dt</h2></summary>
<p><strong>Catatan:</strong> Menghitung medan listrik non-konservatif yang muncul di sekitar wilayah medan magnet berubah terhadap waktu.</p>
  <details>
  <summary><h3>A. Analogi Formal Hukum Faraday dengan Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.A: pasangan int E . dl = -dPhi_B/dt versus int B . dl = mu_0 I_enc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme analogi formal hukum faraday dengan hukum ampère untuk bahasan medan listrik induksi e_ind akibat db/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 7.A mengulas pasangan int E . dl = -dPhi_B/dt versus int B . dl = mu_0 I_enc serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi analogi formal hukum faraday dengan hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 7.A: uji satuan volt sebelum memakai pasangan int E . dl = -dPhi_B/dt versus int B . dl = mu_0 I_enc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebagaimana arus I_enc membangkitkan B melingkar pada Hukum Ampère, laju perubahan fluks -dPhi_B/dt membangkitkan medan listrik E_ind melingkar di sekitar sumbu simetri silinder. Latihan: Apa perbedaan tanda pokok antara kedua analogi tersebut? Jawaban: Hukum Faraday memiliki tanda negatif yang mencerminkan hukum Lenz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 7.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.2; Purcell dan Morin (2013), Bab 7.4 (Bab 7.A, analogi formal hukum faraday dengan hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di analogi formal hukum faraday dengan hukum ampère.</p>
  </details>
  <details>
  <summary><h3>B. Medan E_ind di Dalam Solenoida Berubah Waktu (s &lt;= R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.B: pertumbuhan linear E_phi(s) = -(s/2) dB/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip medan e_ind di dalam solenoida berubah waktu (s &lt;= r) pada lingkup medan listrik induksi e_ind akibat db/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 7.B menyoroti pertumbuhan linear E_phi(s) = -(s/2) dB/dt dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk medan e_ind di dalam solenoida berubah waktu (s &lt;= r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 7.B: evaluasi pertumbuhan linear E_phi(s) = -(s/2) dB/dt, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida radius R = 0,04 m mengalami dB/dt = 5,0 T/s; di s = 0,02 m besar medan listrik induksi adalah E_phi = 0,5 x 0,02 x 5,0 = 0,050 V/m. Latihan: Berapa besar E_ind tepat di sumbu pusat solenoida (s = 0)? Jawaban: 0 V/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 7.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.2; Purcell dan Morin (2013), Bab 7.4 (Bab 7.B, medan e_ind di dalam solenoida berubah waktu (s &lt;= r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada medan e_ind di dalam solenoida berubah waktu (s &lt;= r).</p>
  </details>
  <details>
  <summary><h3>C. Medan E_ind di Luar Solenoida Berubah Waktu (s &gt; R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.C: peluruhan 1/s yaitu E_phi(s) = -(R^2 / 2s) dB/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi medan e_ind di luar solenoida berubah waktu (s &gt; r) di dalam kajian medan listrik induksi e_ind akibat db/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 7.C ialah peluruhan 1/s yaitu E_phi(s) = -(R^2 / 2s) dB/dt dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun medan e_ind di luar solenoida berubah waktu (s &gt; r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 7.C: turunkan fluks lalu terapkan peluruhan 1/s yaitu E_phi(s) = -(R^2 / 2s) dB/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida yang sama (R = 0,04 m, dB/dt = 5,0 T/s), di s = 0,08 m (luar tabung) E_phi = (0,0016 x 5,0)/(0,16) = 0,050 V/m, sama nilainya dengan di s = 0,02 m. Latihan: Mengapa E_ind tetap hadir di luar solenoida meski B = 0 di sana? Jawaban: Karena lintasan tertutup di luar tetap melingkupi dPhi_B/dt di dalam inti.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 7.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.2; Purcell dan Morin (2013), Bab 7.4 (Bab 7.C, medan e_ind di luar solenoida berubah waktu (s &gt; r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di medan e_ind di luar solenoida berubah waktu (s &gt; r).</p>
  </details>
  <details>
  <summary><h3>D. Percepatan Partikel Bermuatan oleh Medan Induksi (Betatron)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.D: prinsip kondisi betatron B_avg = 2 B_orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum percepatan partikel bermuatan oleh medan induksi (betatron) sepanjang bab medan listrik induksi e_ind akibat db/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 7.D: prinsip kondisi betatron B_avg = 2 B_orbit beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di percepatan partikel bermuatan oleh medan induksi (betatron).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 7.D: pilih normal permukaan pada prinsip kondisi betatron B_avg = 2 B_orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah elektron di orbit radius r = 0,50 m dipercepat oleh E_ind = 100 V/m; dalam 100 putaran (keliling pi m) energi elektron bertambah 31,4 keV. Latihan: Mengapa medan rata-rata dalam orbit harus dua kali medan di posisi orbit? Jawaban: Agar jari-jari orbit elektron tetap konstan selama momentum bertambah.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 7.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.2; Purcell dan Morin (2013), Bab 7.4 (Bab 7.D, percepatan partikel bermuatan oleh medan induksi (betatron)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada percepatan partikel bermuatan oleh medan induksi (betatron).</p>
  </details>
  <details>
  <summary><h3>E. Kontinuitas E_ind di Dinding Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.E: mencocokkan batas dalam dan batas luar di s = R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan kontinuitas e_ind di dinding solenoida dalam topik medan listrik induksi e_ind akibat db/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 7.E mencakup mencocokkan batas dalam dan batas luar di s = R dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur kontinuitas e_ind di dinding solenoida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 7.E: gabungkan hukum Ohm bersama mencocokkan batas dalam dan batas luar di s = R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada s = R = 0,04 m, baik rumus dalam maupun rumus luar sama-sama menghasilkan E_phi = 0,100 V/m tanpa lompatan. Latihan: Bagaimana arah garis medan E_ind ketika dB/dt bernilai negatif (B melemah)? Jawaban: Berbalik searah dengan arah arus lilitan solenoida untuk menahan pelemahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 7.E mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.2; Purcell dan Morin (2013), Bab 7.4 (Bab 7.E, kontinuitas e_ind di dinding solenoida).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung kontinuitas e_ind di dinding solenoida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Paradoks Pengukuran Tegangan pada Loop Induksi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mengapa hukum tegangan Kirchhoff sederhana gagal ketika terdapat fluks berubah di ruang pengukuran.</p>
  <details>
  <summary><h3>A. Dua Resistor Tidak Identik Mengapit Satu Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.A: mengapa dua voltmeter membaca angka berbeda di titik node sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum dua resistor tidak identik mengapit satu solenoida sepanjang bab paradoks pengukuran tegangan pada loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 8.A: mengapa dua voltmeter membaca angka berbeda di titik node sama beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di dua resistor tidak identik mengapit satu solenoida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 8.A: pilih normal permukaan pada mengapa dua voltmeter membaca angka berbeda di titik node sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop memiliki R_1 = 100 ohm dan R_2 = 900 ohm dengan arus induksi I = 1,0 mA (emf = 1,0 V); voltmeter di sisi R_1 membaca 0,10 V sedangkan di sisi R_2 membaca 0,90 V meski kedua probe dihubungkan ke simpul A dan B yang sama. Latihan: Faktor fisis apa yang menentukan bacaan masing-masing voltmeter? Jawaban: Lintasan kabel probe: sisi mana yang melingkupi solenoida dPhi_B/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 8.A.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4; Griffiths (2024), Bab 7.2.2 (Bab 8.A, dua resistor tidak identik mengapit satu solenoida).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung dua resistor tidak identik mengapit satu solenoida.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan Pembacaan Voltmeter sebagai int E . dl</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.B: memisahkan kontribusi tegangan induksi dari jatuh tegangan resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan menafsirkan pembacaan voltmeter sebagai int e . dl dalam topik paradoks pengukuran tegangan pada loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 8.B mencakup memisahkan kontribusi tegangan induksi dari jatuh tegangan resistif dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur menafsirkan pembacaan voltmeter sebagai int e . dl.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 8.B: gabungkan hukum Ohm bersama memisahkan kontribusi tegangan induksi dari jatuh tegangan resistif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kabel voltmeter ideal, arus hampir nol sehingga voltmeter mengukur integral garis E sepanjang kawat internalnya sendiri. Latihan: Bagaimana cara memperkecil gangguan induksi saat mengukur sinyal tegangan? Jawaban: Memilin rapat pasangan kabel probe (twisted pair) agar luas loop mendekati nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 8.B mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4; Griffiths (2024), Bab 7.2.2 (Bab 8.B, menafsirkan pembacaan voltmeter sebagai int e . dl).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di menafsirkan pembacaan voltmeter sebagai int e . dl.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Tegangan Kirchhoff yang Diperluas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.C: sum I R = -dPhi_B/dt pada rangkaian berfrekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme hukum tegangan kirchhoff yang diperluas untuk bahasan paradoks pengukuran tegangan pada loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 8.C mengulas sum I R = -dPhi_B/dt pada rangkaian berfrekuensi rendah serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi hukum tegangan kirchhoff yang diperluas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 8.C: uji satuan volt sebelum memakai sum I R = -dPhi_B/dt pada rangkaian berfrekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama panjang gelombang jauh melampaui ukuran rangkaian, suku dPhi_B/dt cukup dimodelkan terpusat pada elemen induktor/trafo. Latihan: Kapan suku induksi parasit pada jalur PCB menjadi signifikan? Jawaban: Saat frekuensi sinyal naik dan laju perubahan arus dI/dt sangat tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4; Griffiths (2024), Bab 7.2.2 (Bab 8.C, hukum tegangan kirchhoff yang diperluas).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada hukum tegangan kirchhoff yang diperluas.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Kesalahan Pengukuran Osiloskop pada Trafo</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.D: penempatan ground lead pendek untuk menekan ringing induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip menghindari kesalahan pengukuran osiloskop pada trafo pada lingkup paradoks pengukuran tegangan pada loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 8.D menyoroti penempatan ground lead pendek untuk menekan ringing induktif dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk menghindari kesalahan pengukuran osiloskop pada trafo.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 8.D: evaluasi penempatan ground lead pendek untuk menekan ringing induktif, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel ground buaya sepanjang 15 cm membentuk loop antena sekitar 10 cm^2 yang dengan mudah menangkap dB/dt switching sehingga menghasilkan osilasi semu puluhan milivolt. Latihan: Solusi praktis terbaik untuk menghilangkan noise tersebut? Jawaban: Menggunakan spring clip ground pendek langsung di ujung probe.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4; Griffiths (2024), Bab 7.2.2 (Bab 8.D, menghindari kesalahan pengukuran osiloskop pada trafo).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di menghindari kesalahan pengukuran osiloskop pada trafo.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Aturan Praktis Saat Fluks Berubah Hadir</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.E: memilih jalur pengukuran dan pemodelan rangkaian terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi ringkasan aturan praktis saat fluks berubah hadir di dalam kajian paradoks pengukuran tegangan pada loop induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 8.E ialah memilih jalur pengukuran dan pemodelan rangkaian terpadu dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun ringkasan aturan praktis saat fluks berubah hadir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 8.E: turunkan fluks lalu terapkan memilih jalur pengukuran dan pemodelan rangkaian terpadu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga langkah: (1) pastikan apakah ada dB/dt menembus loop ukur; (2) bila ada, perlakukan beda tegangan sebagai besaran bergantung lintasan; (3) laporkan spesifikasi geometri kabel uji. Latihan: Apakah arus dalam loop kawat tunggal tetap sama di seluruh titik seri meski V bergantung lintasan? Jawaban: Ya, sesuai kontinuitas muatan kuasi-statik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.4; Griffiths (2024), Bab 7.2.2 (Bab 8.E, ringkasan aturan praktis saat fluks berubah hadir).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada ringkasan aturan praktis saat fluks berubah hadir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Batas Antara Induksi Faraday dan Elektrodinamika Penuh</h2></summary>
<p><strong>Catatan:</strong> Memetakan posisi hukum Faraday sebagai salah satu dari empat persamaan Maxwell sebelum transisi ke Buku 44-46.</p>
  <details>
  <summary><h3>A. Induksi Magnetik vs Induksi Arus Perpindahan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.A: pasangan simetri curl E = -dB/dt dan suku baru mu_0 eps_0 dE/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip induksi magnetik vs induksi arus perpindahan maxwell pada lingkup batas antara induksi faraday dan elektrodinamika penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 9.A menyoroti pasangan simetri curl E = -dB/dt dan suku baru mu_0 eps_0 dE/dt dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk induksi magnetik vs induksi arus perpindahan maxwell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 9.A: evaluasi pasangan simetri curl E = -dB/dt dan suku baru mu_0 eps_0 dE/dt, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa suku arus perpindahan, dB/dt hanya memutar E tanpa menghasilkan gelombang merambat; penambahan suku Maxwell mengunci kopling dua arah antara E dan B. Latihan: Buku mana yang melanjutkan bahasan persamaan Maxwell penuh dan gelombang? Jawaban: Rumpun Gelombang Elektromagnetik dan Radiasi (Buku 34-39).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 9.A.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 6.1; Griffiths (2024), Bab 7.3 (Bab 9.A, induksi magnetik vs induksi arus perpindahan maxwell).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada induksi magnetik vs induksi arus perpindahan maxwell.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan Kuasi-Statik Magnetik (MQS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.B: kondisi mengabaikan arus perpindahan pada frekuensi daya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi pendekatan kuasi-statik magnetik (mqs) di dalam kajian batas antara induksi faraday dan elektrodinamika penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 9.B ialah kondisi mengabaikan arus perpindahan pada frekuensi daya rendah dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun pendekatan kuasi-statik magnetik (mqs).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 9.B: turunkan fluks lalu terapkan kondisi mengabaikan arus perpindahan pada frekuensi daya rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada motor dan trafo 50 Hz, rasio arus perpindahan terhadap arus konduksi berada jauh di bawah 10^-12 sehingga pendekatan MQS sangat akurat. Latihan: Besaran dominan apa yang menggerakkan energi di dalam rezim MQS? Jawaban: Fluks magnetik berubah waktu dPhi_B/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 6.1; Griffiths (2024), Bab 7.3 (Bab 9.B, pendekatan kuasi-statik magnetik (mqs)).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung pendekatan kuasi-statik magnetik (mqs).</p>
  </details>
  <details>
  <summary><h3>C. Kerusakan Aproksimasi Loop Tertutup pada Frekuensi Radio</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.C: radiasi antena dan ketidaksamaan arus sepanjang kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum kerusakan aproksimasi loop tertutup pada frekuensi radio sepanjang bab batas antara induksi faraday dan elektrodinamika penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 9.C: radiasi antena dan ketidaksamaan arus sepanjang kawat beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di kerusakan aproksimasi loop tertutup pada frekuensi radio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 9.C: pilih normal permukaan pada radiasi antena dan ketidaksamaan arus sepanjang kawat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika panjang kumparan mendekati seperempat panjang gelombang, arus tidak lagi seragam di setiap lilitan dan energi terlepas sebagai radiasi gelombang. Latihan: Hitung seperempat panjang gelombang untuk frekuensi 300 MHz. Jawaban: lambda = 1,0 m, sehingga lambda/4 = 0,25 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 6.1; Griffiths (2024), Bab 7.3 (Bab 9.C, kerusakan aproksimasi loop tertutup pada frekuensi radio).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di kerusakan aproksimasi loop tertutup pada frekuensi radio.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Medan Dekat Induktif dan Medan Jauh Radiatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.D: peluruhan 1/r^3 versus 1/r pada sistem pengisian nirkabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan perbedaan medan dekat induktif dan medan jauh radiatif dalam topik batas antara induksi faraday dan elektrodinamika penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 9.D mencakup peluruhan 1/r^3 versus 1/r pada sistem pengisian nirkabel dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur perbedaan medan dekat induktif dan medan jauh radiatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 9.D: gabungkan hukum Ohm bersama peluruhan 1/r^3 versus 1/r pada sistem pengisian nirkabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Charger nirkabel bekerja di zona medan dekat (jarak beberapa milimeter &lt;&lt; lambda) melalui kopling induktif murni sehingga sangat sedikit energi yang terpancar jauh. Latihan: Mengapa frekuensi pengisian nirkabel Qi biasanya di kisaran 100-200 kHz? Jawaban: Agar ukuran koil jauh lebih kecil dari panjang gelombang dan rugi radiasi minimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 9.D mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 6.1; Griffiths (2024), Bab 7.3 (Bab 9.D, perbedaan medan dekat induktif dan medan jauh radiatif).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada perbedaan medan dekat induktif dan medan jauh radiatif.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilahan Buku 44 vs Buku 45 vs Buku 46</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.E: batas materi tegas bagi penulis naskah seri Fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme kriteria pemilahan buku 44 vs buku 45 vs buku 46 untuk bahasan batas antara induksi faraday dan elektrodinamika penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 9.E mengulas batas materi tegas bagi penulis naskah seri Fisika serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi kriteria pemilahan buku 44 vs buku 45 vs buku 46.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 9.E: uji satuan volt sebelum memakai batas materi tegas bagi penulis naskah seri Fisika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 44 membahas GGL induksi, hukum Lenz, generator sederhana, trafo dasar, eddy current, dan back EMF. Buku 45 membahas L, M, dan energi 1/2 L I^2. Buku 46 membahas impedansi Z, fasor, dan resonansi RLC. Latihan: Di buku mana rumus induktansi solenoida L = mu_0 n^2 A l diturunkan secara lengkap? Jawaban: Buku 45 (Induktansi dan Medan Energi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 6.1; Griffiths (2024), Bab 7.3 (Bab 9.E, kriteria pemilahan buku 44 vs buku 45 vs buku 46).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di kriteria pemilahan buku 44 vs buku 45 vs buku 46.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Generator Sederhana (AC dan DC) Berbasis Rotasi Kumparan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan hukum Faraday secara langsung pada konversi energi mekanik menjadi energi listrik.</p>
  <details>
  <summary><h3>A. Penurunan GGL Sinusoidal emf(t) = N B A omega sin(omega t)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.A: kumparan persegi berputar konstan di medan homogen B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan penurunan ggl sinusoidal emf(t) = n b a omega sin(omega t) dalam topik generator sederhana (ac dan dc) berbasis rotasi kumparan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 10.A mencakup kumparan persegi berputar konstan di medan homogen B dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur penurunan ggl sinusoidal emf(t) = n b a omega sin(omega t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 10.A: gabungkan hukum Ohm bersama kumparan persegi berputar konstan di medan homogen B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator N = 100 lilitan, luas 0,04 m^2 berputar pada frekuensi f = 50 Hz (omega = 314,16 rad/s) di medan B = 0,25 T menghasilkan tegangan puncak emf_max = 314,2 V. Latihan: Berapa tegangan puncak jika kecepatan putar digandakan menjadi 100 Hz? Jawaban: 628,3 V (tumbuh linear terhadap frekuensi).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 10.A mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 10.A, penurunan ggl sinusoidal emf(t) = n b a omega sin(omega t)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di penurunan ggl sinusoidal emf(t) = n b a omega sin(omega t).</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Nilai Puncak dan Tegangan Efektif (RMS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.B: perhitungan V_rms = emf_max / sqrt(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme hubungan nilai puncak dan tegangan efektif (rms) untuk bahasan generator sederhana (ac dan dc) berbasis rotasi kumparan.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 10.B mengulas perhitungan V_rms = emf_max / sqrt(2) serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi hubungan nilai puncak dan tegangan efektif (rms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 10.B: uji satuan volt sebelum memakai perhitungan V_rms = emf_max / sqrt(2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada generator di atas dengan puncak 314,2 V, tegangan efektifnya adalah 314,2 / 1,414 = 222,2 V, mendekati standar tegangan jaringan rumah tangga Indonesia 220 V. Latihan: Berapa daya rata-rata yang disuplai ke beban resistif 100 ohm? Jawaban: P = V_rms^2 / R = 493,7 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 10.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 10.B, hubungan nilai puncak dan tegangan efektif (rms)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada hubungan nilai puncak dan tegangan efektif (rms).</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Cincin Belah (Komutator) pada Generator DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.C: pembalikan koneksi mekanis setiap setengah putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip prinsip cincin belah (komutator) pada generator dc pada lingkup generator sederhana (ac dan dc) berbasis rotasi kumparan.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 10.C menyoroti pembalikan koneksi mekanis setiap setengah putaran dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk prinsip cincin belah (komutator) pada generator dc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 10.C: evaluasi pembalikan koneksi mekanis setiap setengah putaran, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengganti dua cincin luncur penuh menjadi satu cincin belah, setengah siklus negatif dibalik menjadi pulsa positif sehingga keluaran berupa tegangan DC berdenyut |sin(omega t)|. Latihan: Bagaimana cara menghaluskan riak keluaran generator DC? Jawaban: Menambah jumlah kumparan yang terpisah sudut fase dan memakai kapasitor filter.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 10.C, prinsip cincin belah (komutator) pada generator dc).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung prinsip cincin belah (komutator) pada generator dc.</p>
  </details>
  <details>
  <summary><h3>D. Frekuensi Putaran Kutub Majemuk (f = p n / 120)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.D: relasi kecepatan mekanis RPM terhadap frekuensi listrik 50 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi frekuensi putaran kutub majemuk (f = p n / 120) di dalam kajian generator sederhana (ac dan dc) berbasis rotasi kumparan.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 10.D ialah relasi kecepatan mekanis RPM terhadap frekuensi listrik 50 Hz dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun frekuensi putaran kutub majemuk (f = p n / 120).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 10.D: turunkan fluks lalu terapkan relasi kecepatan mekanis RPM terhadap frekuensi listrik 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator pembangkit listrik dengan 4 kutub magnet harus diputar pada n = 120 x 50 / 4 = 1500 RPM untuk membangkitkan frekuensi tepat 50 Hz. Latihan: Berapa RPM yang diperlukan untuk generator 2 kutub pada frekuensi 50 Hz? Jawaban: 3000 RPM.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 10.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 10.D, frekuensi putaran kutub majemuk (f = p n / 120)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di frekuensi putaran kutub majemuk (f = p n / 120).</p>
  </details>
  <details>
  <summary><h3>E. Torsi Balik Beban saat Generator Melayani Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.E: konsekuensi hukum Lenz pada beban mekanik turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum torsi balik beban saat generator melayani arus sepanjang bab generator sederhana (ac dan dc) berbasis rotasi kumparan.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 10.E: konsekuensi hukum Lenz pada beban mekanik turbin beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di torsi balik beban saat generator melayani arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 10.E: pilih normal permukaan pada konsekuensi hukum Lenz pada beban mekanik turbin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat generator tidak dibebani (I = 0), turbin mudah diputar; ketika beban menarik I = 10 A pada tegangan 220 V (daya 2,2 kW) dengan omega = 314 rad/s, dibutuhkan torsi mekanik tambahan tau = 2200/314 = 7,0 N m. Latihan: Dari mana energi tambahan 2,2 kW itu berasal? Jawaban: Dari usaha mekanik turbin air, uap, atau angin.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 10.E.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 10.E, torsi balik beban saat generator melayani arus).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada torsi balik beban saat generator melayani arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transformator Pengantar: Prinsip Kopling Fluks Ideal</h2></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana dua kumparan diam saling memindahkan energi lewat fluks magnetik berubah waktu.</p>
  <details>
  <summary><h3>A. Persamaan Rasio Tegangan V_s / V_p = N_s / N_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.A: syarat fluks inti ideal sama pada lilitan primer dan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi persamaan rasio tegangan v_s / v_p = n_s / n_p di dalam kajian transformator pengantar: prinsip kopling fluks ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 11.A ialah syarat fluks inti ideal sama pada lilitan primer dan sekunder dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun persamaan rasio tegangan v_s / v_p = n_s / n_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 11.A: turunkan fluks lalu terapkan syarat fluks inti ideal sama pada lilitan primer dan sekunder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo penurun tegangan memiliki N_p = 1000 lilitan dan N_s = 100 lilitan; jika primer diberi tegangan 220 V RMS 50 Hz, tegangan sekunder idealnya V_s = 22 V RMS. Latihan: Mengapa transformator tidak dapat bekerja pada tegangan DC konstan? Jawaban: Karena dPhi_B/dt = 0 pada DC sehingga tidak ada GGL induksi di sekunder.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 11.A.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.5; Sadiku (2018), Bab 9.2 (Bab 11.A, persamaan rasio tegangan v_s / v_p = n_s / n_p).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada persamaan rasio tegangan v_s / v_p = n_s / n_p.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Arus dan Kekekalan Daya Ideal (V_p I_p = V_s I_s)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.B: penurunan I_p / I_s = N_s / N_p pada efisiensi 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum rasio arus dan kekekalan daya ideal (v_p i_p = v_s i_s) sepanjang bab transformator pengantar: prinsip kopling fluks ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 11.B: penurunan I_p / I_s = N_s / N_p pada efisiensi 100% beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di rasio arus dan kekekalan daya ideal (v_p i_p = v_s i_s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 11.B: pilih normal permukaan pada penurunan I_p / I_s = N_s / N_p pada efisiensi 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 220 V ke 22 V di atas, jika beban sekunder menarik arus I_s = 5,0 A (daya 110 W), maka arus yang ditarik dari jaringan primer idealnya I_p = 0,50 A. Latihan: Apa keuntungan menaikkan tegangan transmisi listrik jarak jauh? Jawaban: Arus transmisi turun drastis sehingga rugi panas kabel I^2 R jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 11.B.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.5; Sadiku (2018), Bab 9.2 (Bab 11.B, rasio arus dan kekekalan daya ideal (v_p i_p = v_s i_s)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di rasio arus dan kekekalan daya ideal (v_p i_p = v_s i_s).</p>
  </details>
  <details>
  <summary><h3>C. Hitung Fluks Puncak Inti Trafo (V_rms = 4,44 f N Phi_max)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.C: penurunan koefisien 4,44 = 2pi / sqrt(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan hitung fluks puncak inti trafo (v_rms = 4,44 f n phi_max) dalam topik transformator pengantar: prinsip kopling fluks ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 11.C mencakup penurunan koefisien 4,44 = 2pi / sqrt(2) dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur hitung fluks puncak inti trafo (v_rms = 4,44 f n phi_max).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 11.C: gabungkan hukum Ohm bersama penurunan koefisien 4,44 = 2pi / sqrt(2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk trafo 220 V, 50 Hz, N_p = 1000 lilitan, fluks puncak inti adalah Phi_max = 220 / (4,44 x 50 x 1000) = 9,91e-4 Wb. Latihan: Jika luas penampang inti 1,0e-3 m^2, berapa kerapatan fluks puncak B_max? Jawaban: 0,991 T (di bawah titik jenuh besi sekitar 1,5 T).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 11.C mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.5; Sadiku (2018), Bab 9.2 (Bab 11.C, hitung fluks puncak inti trafo (v_rms = 4,44 f n phi_max)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada hitung fluks puncak inti trafo (v_rms = 4,44 f n phi_max).</p>
  </details>
  <details>
  <summary><h3>D. Penyebab Rugi Energi Utama pada Trafo Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.D: fluks bocor, hambatan tembaga, arus eddy, dan histeresis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme penyebab rugi energi utama pada trafo nyata untuk bahasan transformator pengantar: prinsip kopling fluks ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 11.D mengulas fluks bocor, hambatan tembaga, arus eddy, dan histeresis serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi penyebab rugi energi utama pada trafo nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 11.D: uji satuan volt sebelum memakai fluks bocor, hambatan tembaga, arus eddy, dan histeresis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika daya masuk primer 100 W dan daya keluar sekunder 95 W, efisiensi trafo adalah 95%; kehilangan 5 W terdisipasi sebagai panas di kawat lilitan dan inti besi. Latihan: Mengapa inti trafo dilaminasi berlapis tipis terisolasi? Jawaban: Untuk memotong jalur melingkar arus eddy sehingga rugi panas inti turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.5; Sadiku (2018), Bab 9.2 (Bab 11.D, penyebab rugi energi utama pada trafo nyata).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung penyebab rugi energi utama pada trafo nyata.</p>
  </details>
  <details>
  <summary><h3>E. Batas Pembahasan Transformator di Buku 44</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.E: demarkasi menuju induktansi bersama M (Buku 45) dan rangkaian AC (Buku 46).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip batas pembahasan transformator di buku 44 pada lingkup transformator pengantar: prinsip kopling fluks ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 11.E menyoroti demarkasi menuju induktansi bersama M (Buku 45) dan rangkaian AC (Buku 46) dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk batas pembahasan transformator di buku 44.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 11.E: evaluasi demarkasi menuju induktansi bersama M (Buku 45) dan rangkaian AC (Buku 46), cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 44 hanya menggunakan hukum Faraday dan konservasi daya pada trafo pengantar; model rangkaian ekuivalen impedansi pantul dibahas pada Buku 46. Latihan: Apa langkah pertama jika ingin mendesain trafo frekuensi tinggi 50 kHz? Jawaban: Menggunakan inti ferit untuk menekan rugi arus eddy.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 11.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.5; Sadiku (2018), Bab 9.2 (Bab 11.E, batas pembahasan transformator di buku 44).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di batas pembahasan transformator di buku 44.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Back EMF (GGL Lawan) pada Motor Listrik DC</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mekanisme umpan balik otomatis elektromagnetik yang mengatur arus dan efisiensi motor.</p>
  <details>
  <summary><h3>A. Asal Fisik Back EMF saat Rotor Berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.A: hukum Lenz membangkitkan GGL berlawanan dengan tegangan sumber V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme asal fisik back emf saat rotor berputar untuk bahasan back emf (ggl lawan) pada motor listrik dc.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 12.A mengulas hukum Lenz membangkitkan GGL berlawanan dengan tegangan sumber V serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi asal fisik back emf saat rotor berputar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 12.A: uji satuan volt sebelum memakai hukum Lenz membangkitkan GGL berlawanan dengan tegangan sumber V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor DC dicatu V = 24 V memiliki hambatan jangkar R = 2,0 ohm; saat berputar normal menghasilkan back EMF 20 V sehingga arus operasi turun menjadi I = (24 - 20)/2,0 = 2,0 A. Latihan: Mengapa arus saat motor baru mulai berputar (start) jauh lebih tinggi? Jawaban: Karena kecepatan masih nol sehingga back EMF = 0 dan arus start mencapai 24/2 = 12 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 12.A.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Sadiku (2018), Bab 9.2 (Bab 12.A, asal fisik back emf saat rotor berputar).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di asal fisik back emf saat rotor berputar.</p>
  </details>
  <details>
  <summary><h3>B. Kesetimbangan Daya Masuk, Daya Mekanik, dan Rugi Panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.B: relasi V I = E_b I + I^2 R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip kesetimbangan daya masuk, daya mekanik, dan rugi panas pada lingkup back emf (ggl lawan) pada motor listrik dc.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 12.B menyoroti relasi V I = E_b I + I^2 R dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk kesetimbangan daya masuk, daya mekanik, dan rugi panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 12.B: evaluasi relasi V I = E_b I + I^2 R, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada operasi normal motor 24 V di atas (E_b = 20 V, I = 2,0 A), daya listrik masuk 48 W terbagi menjadi daya mekanik 40 W dan rugi panas kawat 8 W (efisiensi listrik 83,3%). Latihan: Hitung efisiensi listrik jika beban meningkat sehingga E_b turun ke 12 V. Jawaban: Efisiensi = E_b/V = 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Sadiku (2018), Bab 9.2 (Bab 12.B, kesetimbangan daya masuk, daya mekanik, dan rugi panas).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada kesetimbangan daya masuk, daya mekanik, dan rugi panas.</p>
  </details>
  <details>
  <summary><h3>C. Risiko Rotor Terkunci (Stall Condition)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.C: lonjakan arus dan pemanasan cepat saat E_b jatuh ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi risiko rotor terkunci (stall condition) di dalam kajian back emf (ggl lawan) pada motor listrik dc.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 12.C ialah lonjakan arus dan pemanasan cepat saat E_b jatuh ke nol dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun risiko rotor terkunci (stall condition).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 12.C: turunkan fluks lalu terapkan lonjakan arus dan pemanasan cepat saat E_b jatuh ke nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika poros motor macet saat terhubung ke 24 V, arus melonjak ke 12 A dan disipasi panas I^2 R naik dari 8 W menjadi 288 W (36 kali lipat!), berisiko membakar lilitan. Latihan: Komponen pengaman apa yang lazim digunakan menghadapi kondisi stall? Jawaban: Sekering arus lebih (overcurrent fuse) atau sensor arus pemutus.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 12.C.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Sadiku (2018), Bab 9.2 (Bab 12.C, risiko rotor terkunci (stall condition)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di risiko rotor terkunci (stall condition).</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Arah Aliran Energi saat Motor Direm (Regenerative)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.D: transisi otomatis motor menjadi generator ketika E_b &gt; V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum perubahan arah aliran energi saat motor direm (regenerative) sepanjang bab back emf (ggl lawan) pada motor listrik dc.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 12.D: transisi otomatis motor menjadi generator ketika E_b &gt; V beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di perubahan arah aliran energi saat motor direm (regenerative).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 12.D: pilih normal permukaan pada transisi otomatis motor menjadi generator ketika E_b &gt; V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kendaraan listrik yang menuruni bukit, kecepatan membuat back EMF melampaui tegangan baterai sehingga arus berbalik arah dan mengisi ulang baterai. Latihan: Keuntungan tambahan pengereman regeneratif pada mobil listrik? Jawaban: Mengurangi keausan kampas rem mekanik.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 12.D.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Sadiku (2018), Bab 9.2 (Bab 12.D, perubahan arah aliran energi saat motor direm (regenerative)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada perubahan arah aliran energi saat motor direm (regenerative).</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Konstanta Motor dari Data Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.E: menentukan K_e dari grafik tegangan versus kecepatan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan pengukuran konstanta motor dari data tanpa beban dalam topik back emf (ggl lawan) pada motor listrik dc.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 12.E mencakup menentukan K_e dari grafik tegangan versus kecepatan sudut dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur pengukuran konstanta motor dari data tanpa beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 12.E: gabungkan hukum Ohm bersama menentukan K_e dari grafik tegangan versus kecepatan sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor tanpa beban berputar 100 rad/s pada 12 V dengan arus sangat kecil 0,1 A (R = 2 ohm), maka E_b = 11,8 V dan konstanta GGL K_e = 0,118 V s/rad. Latihan: Jika tegangan dinaikkan ke 24 V tanpa beban, berapa perkiraan kecepatannya? Jawaban: Sekitar 200 rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 12.E mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Sadiku (2018), Bab 9.2 (Bab 12.E, pengukuran konstanta motor dari data tanpa beban).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung pengukuran konstanta motor dari data tanpa beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arus Eddy (Arus Pusar): Fisika, Kerugian, dan Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis arus induksi melingkar di dalam pelat atau balok konduktor pejal.</p>
  <details>
  <summary><h3>A. Mekanisme Terbentuknya Arus Pusar dalam Konduktor Pejal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.A: lingkaran arus tertutup di dalam volume logam akibat dB/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum mekanisme terbentuknya arus pusar dalam konduktor pejal sepanjang bab arus eddy (arus pusar): fisika, kerugian, dan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 13.A: lingkaran arus tertutup di dalam volume logam akibat dB/dt beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di mekanisme terbentuknya arus pusar dalam konduktor pejal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 13.A: pilih normal permukaan pada lingkaran arus tertutup di dalam volume logam akibat dB/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika pelat tembaga bergerak melewati kutub magnet atau berada di dalam medan AC, gaya induksi mendorong elektron bebas membentuk pusaran tertutup. Latihan: Mengapa arus eddy sangat kecil di bahan isolator seperti kayu atau kaca? Jawaban: Karena hambatan jenis isolator sangat tinggi sehingga arus hampir nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 13.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.18 (Bab 13.A, mekanisme terbentuknya arus pusar dalam konduktor pejal).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung mekanisme terbentuknya arus pusar dalam konduktor pejal.</p>
  </details>
  <details>
  <summary><h3>B. Penekanan Rugi Arus Eddy dengan Laminasi Inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.B: efek pembagian ketebalan d menjadi N lapisan (rugi turun ~ 1/N^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan penekanan rugi arus eddy dengan laminasi inti dalam topik arus eddy (arus pusar): fisika, kerugian, dan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 13.B mencakup efek pembagian ketebalan d menjadi N lapisan (rugi turun ~ 1/N^2) dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur penekanan rugi arus eddy dengan laminasi inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 13.B: gabungkan hukum Ohm bersama efek pembagian ketebalan d menjadi N lapisan (rugi turun ~ 1/N^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rugi daya arus eddy sebanding dengan kuadrat ketebalan laminasi dan kuadrat frekuensi (P_e ~ B_max^2 f^2 t^2); membagi inti padat menjadi 10 lapisan terisolasi memangkas rugi arus eddy sekitar 100 kali lipat. Latihan: Apakah menyusun laminasi tegak lurus garis fluks magnet efektif? Jawaban: Tidak, laminasi harus sejajar arah fluks magnet agar memotong lintasan pusaran arus.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 13.B mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.18 (Bab 13.B, penekanan rugi arus eddy dengan laminasi inti).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di penekanan rugi arus eddy dengan laminasi inti.</p>
  </details>
  <details>
  <summary><h3>C. Pengereman Arus Eddy pada Kereta Cepat dan Sepeda Statis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.C: gaya hambat halus tanpa kontak fisik sebanding dengan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme pengereman arus eddy pada kereta cepat dan sepeda statis untuk bahasan arus eddy (arus pusar): fisika, kerugian, dan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 13.C mengulas gaya hambat halus tanpa kontak fisik sebanding dengan kecepatan serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi pengereman arus eddy pada kereta cepat dan sepeda statis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 13.C: uji satuan volt sebelum memakai gaya hambat halus tanpa kontak fisik sebanding dengan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cakram logam berputar melewati celah magnet; pada kecepatan tinggi timbul arus pusar kuat yang mengerem cakram proporsional terhadap v tanpa keausan gesek. Latihan: Mengapa pengereman eddy tidak dapat menghentikan kendaraan tepat di v = 0? Jawaban: Karena saat v = 0 tidak ada perubahan fluks sehingga gaya rem menjadi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 13.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.18 (Bab 13.C, pengereman arus eddy pada kereta cepat dan sepeda statis).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada pengereman arus eddy pada kereta cepat dan sepeda statis.</p>
  </details>
  <details>
  <summary><h3>D. Pemanasan Induksi (Kompor Induksi dan Tungku Peleburan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.D: pemanfaatan sengaja disipasi I^2 R arus eddy di logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip pemanasan induksi (kompor induksi dan tungku peleburan) pada lingkup arus eddy (arus pusar): fisika, kerugian, dan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 13.D menyoroti pemanfaatan sengaja disipasi I^2 R arus eddy di logam dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk pemanasan induksi (kompor induksi dan tungku peleburan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 13.D: evaluasi pemanfaatan sengaja disipasi I^2 R arus eddy di logam, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompor induksi membangkitkan medan AC frekuensi ~25 kHz yang menembus kaca dan menginduksi arus pusar besar tepat di dasar panci baja/besi feromagnetik. Latihan: Mengapa panci aluminium murni kurang efisien dipakai di kompor induksi biasa? Jawaban: Karena konduktivitasnya terlalu tinggi dan tidak feromagnetik sehingga rugi panasnya rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 13.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.18 (Bab 13.D, pemanasan induksi (kompor induksi dan tungku peleburan)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di pemanasan induksi (kompor induksi dan tungku peleburan).</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Logam Daur Ulang (Eddy Current Separator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.E: gaya tolak horizontal berbeda berdasarkan rasio konduktivitas/massa jenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi pemisahan logam daur ulang (eddy current separator) di dalam kajian arus eddy (arus pusar): fisika, kerugian, dan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 13.E ialah gaya tolak horizontal berbeda berdasarkan rasio konduktivitas/massa jenis dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun pemisahan logam daur ulang (eddy current separator).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 13.E: turunkan fluks lalu terapkan gaya tolak horizontal berbeda berdasarkan rasio konduktivitas/massa jenis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kaleng aluminium di atas ban berjalan yang melintasi rotor magnet berkecepatan tinggi mengalami gaya tolak arus eddy sehingga terlontar lebih jauh daripada plastik atau kaca. Latihan: Apa peran sifat non-magnetik aluminium dalam proses pemisahan ini? Jawaban: Aluminium tidak tertarik ke drum magnet sehingga langsung terpental keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 13.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.1; Jackson (1999), Bab 5.18 (Bab 13.E, pemisahan logam daur ulang (eddy current separator)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada pemisahan logam daur ulang (eddy current separator).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Energi, Daya, dan Kekekalan Kerja pada Proses Induksi</h2></summary>
<p><strong>Catatan:</strong> Memverifikasi neraca energi lengkap tanpa mendahului penurunan energi medan magnet Buku 45.</p>
  <details>
  <summary><h3>A. Neraca Daya Sesaat pada Loop Konduktor Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.A: kesetaraan P_mekanik = P_listrik = P_panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip neraca daya sesaat pada loop konduktor bergerak pada lingkup energi, daya, dan kekekalan kerja pada proses induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 14.A menyoroti kesetaraan P_mekanik = P_listrik = P_panas dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk neraca daya sesaat pada loop konduktor bergerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 14.A: evaluasi kesetaraan P_mekanik = P_listrik = P_panas, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang bergerak pada rel berhambatan 4,0 ohm mengalami gaya tarik 0,25 N pada kecepatan 8,0 m/s; daya mekanik masuk = 2,0 W dan seluruhnya menjadi disipasi panas di resistor (2,0 W). Latihan: Jika hambatan rel diturunkan menjadi setengahnya dengan kecepatan sama, bagaimana daya yang dibutuhkan? Jawaban: Berlipat dua menjadi 4,0 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 14.A.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.1.3 (Bab 14.A, neraca daya sesaat pada loop konduktor bergerak).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada neraca daya sesaat pada loop konduktor bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Usaha Total untuk Memasukkan atau Mengeluarkan Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.B: integrasi P(t) dt terhadap waktu dan independensi jalur sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi usaha total untuk memasukkan atau mengeluarkan kumparan di dalam kajian energi, daya, dan kekekalan kerja pada proses induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 14.B ialah integrasi P(t) dt terhadap waktu dan independensi jalur sederhana dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun usaha total untuk memasukkan atau mengeluarkan kumparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 14.B: turunkan fluks lalu terapkan integrasi P(t) dt terhadap waktu dan independensi jalur sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menarik loop persegi panjang dari medan magnet dalam waktu 0,5 s membutuhkan daya lebih tinggi dan usaha lebih besar dibandingkan menariknya perlahan dalam 5,0 s. Latihan: Mengapa usaha total W berbanding terbalik dengan waktu penarikan? Jawaban: Karena gaya hambat proporsional terhadap kecepatan v = L/t.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.1.3 (Bab 14.B, usaha total untuk memasukkan atau mengeluarkan kumparan).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung usaha total untuk memasukkan atau mengeluarkan kumparan.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Daya pada Cincin Aluminium Melayang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.C: daya listrik AC suplai versus disipasi Joule pada cincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum konversi daya pada cincin aluminium melayang sepanjang bab energi, daya, dan kekekalan kerja pada proses induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 14.C: daya listrik AC suplai versus disipasi Joule pada cincin beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di konversi daya pada cincin aluminium melayang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 14.C: pilih normal permukaan pada daya listrik AC suplai versus disipasi Joule pada cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah cincin diam di atas kumparan AC mengonsumsi arus induksi efektif 15 A pada hambatan 0,02 ohm, daya panas yang timbul pada cincin adalah I^2 R = 4,5 W. Latihan: Dari mana suhu cincin itu meningkat secara terus-menerus? Jawaban: Dari pasokan daya AC sumber utama lewat kopling fluks magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 14.C.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.1.3 (Bab 14.C, konversi daya pada cincin aluminium melayang).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di konversi daya pada cincin aluminium melayang.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Transfer Daya pada Sistem Induksi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.D: pengaruh resistansi kawat dan rasio fluks terkopel k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan efisiensi transfer daya pada sistem induksi dasar dalam topik energi, daya, dan kekekalan kerja pada proses induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 14.D mencakup pengaruh resistansi kawat dan rasio fluks terkopel k dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur efisiensi transfer daya pada sistem induksi dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 14.D: gabungkan hukum Ohm bersama pengaruh resistansi kawat dan rasio fluks terkopel k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya 60% fluks primer yang berhasil menaut sekunder, rugi tembaga primer mendominasi sehingga efisiensi turun di bawah efisiensi transformator berinti besi. Latihan: Dua cara menaikkan efisiensi kopling induktif? Jawaban: Mendekatkan jarak antar kumparan dan memakai inti permeabilitas tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 14.D mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.1.3 (Bab 14.D, efisiensi transfer daya pada sistem induksi dasar).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada efisiensi transfer daya pada sistem induksi dasar.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Energi Tersimpan pada Medan Magnet (Buku 45)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.E: pengantar kualitatif bahwa perubahan arus memerlukan kerja melawan back EMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme jembatan ke energi tersimpan pada medan magnet (buku 45) untuk bahasan energi, daya, dan kekekalan kerja pada proses induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 14.E mengulas pengantar kualitatif bahwa perubahan arus memerlukan kerja melawan back EMF serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi jembatan ke energi tersimpan pada medan magnet (buku 45).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 14.E: uji satuan volt sebelum memakai pengantar kualitatif bahwa perubahan arus memerlukan kerja melawan back EMF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat arus dinyalakan dari 0 ke I pada solenoida, sumber daya melakukan kerja melawan GGL induksi diri; energi ini tidak hilang sebagai panas melainkan tersimpan dalam medan magnet (dibahas rinci di Buku 45). Latihan: Apa bentuk kerapatan energi magnetik yang akan diturunkan di Buku 45? Jawaban: u_B = B^2 / (2 mu_0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 14.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 7.2; Griffiths (2024), Bab 7.1.3 (Bab 14.E, jembatan ke energi tersimpan pada medan magnet (buku 45)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di jembatan ke energi tersimpan pada medan magnet (buku 45).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Soal Induksi Faraday dan Hukum Lenz</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi jebakan konseptual tersering terkait fluks, tanda negatif, dan GGL motional.</p>
  <details>
  <summary><h3>A. Menyamakan Fluks Besar dengan GGL Induksi Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.A: membedakan nilai Phi_B dari laju perubahannya dPhi_B/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan menyamakan fluks besar dengan ggl induksi besar dalam topik kesalahan umum dalam soal induksi faraday dan hukum lenz.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 15.A mencakup membedakan nilai Phi_B dari laju perubahannya dPhi_B/dt dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur menyamakan fluks besar dengan ggl induksi besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 15.A: gabungkan hukum Ohm bersama membedakan nilai Phi_B dari laju perubahannya dPhi_B/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fluks magnetik konstan 10 Wb menghasilkan emf = 0 V, sedangkan fluks kecil yang berubah 0,01 Wb dalam 1 ms menghasilkan emf = 10 V. Latihan: Pada grafik sinusoidal Phi_B(t), kapan |emf| mencapai nilai puncak? Jawaban: Saat kurva Phi_B(t) memotong sumbu nol (kemiringan paling curam).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 15.A mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2; Purcell dan Morin (2013), Bab 7.2 (Bab 15.A, menyamakan fluks besar dengan ggl induksi besar).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di menyamakan fluks besar dengan ggl induksi besar.</p>
  </details>
  <details>
  <summary><h3>B. Melupakan Faktor Jumlah Lilitan N pada Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.B: kesalahan mengevaluasi -dPhi_B/dt alih-alih -N dPhi_B/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme melupakan faktor jumlah lilitan n pada kumparan untuk bahasan kesalahan umum dalam soal induksi faraday dan hukum lenz.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 15.B mengulas kesalahan mengevaluasi -dPhi_B/dt alih-alih -N dPhi_B/dt serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi melupakan faktor jumlah lilitan n pada kumparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 15.B: uji satuan volt sebelum memakai kesalahan mengevaluasi -dPhi_B/dt alih-alih -N dPhi_B/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kumparan 500 lilitan, kelalaian mengalikan N menghasilkan jawaban GGL yang 500 kali terlalu kecil. Latihan: Apakah N memengaruhi arus induksi jika hambatan total R diketahui? Jawaban: Ya, I = (N / R) |dPhi_B/dt|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 15.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2; Purcell dan Morin (2013), Bab 7.2 (Bab 15.B, melupakan faktor jumlah lilitan n pada kumparan).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada melupakan faktor jumlah lilitan n pada kumparan.</p>
  </details>
  <details>
  <summary><h3>C. Mengira B_ind Selalu Berlawanan Arah dengan B_luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.C: kesalahan umum saat fluks justru sedang berkurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip mengira b_ind selalu berlawanan arah dengan b_luar pada lingkup kesalahan umum dalam soal induksi faraday dan hukum lenz.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 15.C menyoroti kesalahan umum saat fluks justru sedang berkurang dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk mengira b_ind selalu berlawanan arah dengan b_luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 15.C: evaluasi kesalahan umum saat fluks justru sedang berkurang, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat medan masuk bidang melemah dari 0,8 T ke 0,2 T, hukum Lenz memaksa B_ind mengarah MASUK bidang (searah B_luar) untuk mempertahankan fluks. Latihan: Kapan B_ind berlawanan arah dengan B_luar? Jawaban: Saat besar medan B_luar sedang bertambah.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 15.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2; Purcell dan Morin (2013), Bab 7.2 (Bab 15.C, mengira b_ind selalu berlawanan arah dengan b_luar).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung mengira b_ind selalu berlawanan arah dengan b_luar.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan Rumus B v L Saat Ada Sudut Kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.D: kelalaian menyertakan faktor sin(theta) atau proyeksi vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi menggunakan rumus b v l saat ada sudut kemiringan di dalam kajian kesalahan umum dalam soal induksi faraday dan hukum lenz.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 15.D ialah kelalaian menyertakan faktor sin(theta) atau proyeksi vektor dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun menggunakan rumus b v l saat ada sudut kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 15.D: turunkan fluks lalu terapkan kelalaian menyertakan faktor sin(theta) atau proyeksi vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika batang bergerak dengan kecepatan membentuk sudut 0 derajat (sejajar) terhadap garis medan, gaya magnet q(v x B) nol sehingga emf = 0, bukan B v L. Latihan: Operasi vektor mana yang otomatis mencegah kesalahan sudut ini? Jawaban: Perkalian skalar rangkap tiga int (v x B) . dl.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 15.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2; Purcell dan Morin (2013), Bab 7.2 (Bab 15.D, menggunakan rumus b v l saat ada sudut kemiringan).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di menggunakan rumus b v l saat ada sudut kemiringan.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Loop Tertutup Saat Memprediksi Arus Induksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.E: membedakan munculnya GGL induksi dari mengalirnya arus induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum mengabaikan loop tertutup saat memprediksi arus induksi sepanjang bab kesalahan umum dalam soal induksi faraday dan hukum lenz.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 15.E: membedakan munculnya GGL induksi dari mengalirnya arus induksi beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di mengabaikan loop tertutup saat memprediksi arus induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 15.E: pilih normal permukaan pada membedakan munculnya GGL induksi dari mengalirnya arus induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah cincin plastik yang dipotong celah masih mengalami GGL induksi sepanjang badannya saat magnet masuk, tetapi arus induksinya tetap 0 A karena rangkaian terbuka. Latihan: Mengapa tegangan tetap terukur di ujung celah cincin konduktor terbuka? Jawaban: Karena muatan bergeser sementara membentuk medan elektrostatik penyeimbang.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 15.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2; Purcell dan Morin (2013), Bab 7.2 (Bab 15.E, mengabaikan loop tertutup saat memprediksi arus induksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada mengabaikan loop tertutup saat memprediksi arus induksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Desain Eksperimen dan Verifikasi Hukum Faraday di Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori induksi dengan teknik pengukuran osiloskop dan analisis ketidakpastian.</p>
  <details>
  <summary><h3>A. Pengamatan Pulsa Tegangan Magnet Jatuh Melalui Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.A: analisis bentuk dua puncak asimetris saat magnet dipercepat gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi pengamatan pulsa tegangan magnet jatuh melalui kumparan di dalam kajian desain eksperimen dan verifikasi hukum faraday di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 16.A ialah analisis bentuk dua puncak asimetris saat magnet dipercepat gravitasi dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun pengamatan pulsa tegangan magnet jatuh melalui kumparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 16.A: turunkan fluks lalu terapkan analisis bentuk dua puncak asimetris saat magnet dipercepat gravitasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet yang dijatuhkan vertikal melewati kumparan menghasilkan pulsa positif lebih landai saat masuk dan pulsa negatif lebih tinggi serta lebih sempit saat keluar karena kecepatan meningkat akibat gravitasi. Latihan: Bagaimana perbandingan luas di bawah kedua pulsa tegangan tersebut? Jawaban: Sama besar dan berlawanan tanda, karena total perubahan fluks saat masuk dan keluar identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 16.A.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 16.A, pengamatan pulsa tegangan magnet jatuh melalui kumparan).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada pengamatan pulsa tegangan magnet jatuh melalui kumparan.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Linearitas emf terhadap Frekuensi pada Generator Mini</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.B: regresi linear emf_max vs omega dengan kemiringan N B A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum verifikasi linearitas emf terhadap frekuensi pada generator mini sepanjang bab desain eksperimen dan verifikasi hukum faraday di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 16.B: regresi linear emf_max vs omega dengan kemiringan N B A beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di verifikasi linearitas emf terhadap frekuensi pada generator mini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 16.B: pilih normal permukaan pada regresi linear emf_max vs omega dengan kemiringan N B A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran pada f = 10, 20, 30, 40 Hz memberi V_max = 1,2, 2,4, 3,7, 4,8 V; gradien garis lurus memberikan estimasi langsung medan magnet stator B. Latihan: Apa sumber penyimpangan non-linear pada kecepatan putar sangat tinggi? Jawaban: Reaktansi induktif kumparan dan hambatan gesek sikat komutator.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 16.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 16.B, verifikasi linearitas emf terhadap frekuensi pada generator mini).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di verifikasi linearitas emf terhadap frekuensi pada generator mini.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketergantungan Sudut Menggunakan Kumparan Pencari Putar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.C: pencocokan kurva kosinus terhadap teori fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan uji ketergantungan sudut menggunakan kumparan pencari putar dalam topik desain eksperimen dan verifikasi hukum faraday di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 16.C mencakup pencocokan kurva kosinus terhadap teori fluks dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur uji ketergantungan sudut menggunakan kumparan pencari putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 16.C: gabungkan hukum Ohm bersama pencocokan kurva kosinus terhadap teori fluks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan uji kecil diputar dalam medan homogen 0,05 T; amplitudo GGL maksimum muncul saat sumbu kumparan sejajar garis medan pada titik lewat nol dan maksimum tegangan saat tegak lurus. Latihan: Mengapa pengukuran dengan AC frekuensi tinggi lebih mudah dibaca daripada menarik magnet dengan tangan? Jawaban: Karena sinyalnya periodik dan stabil untuk diamati di osiloskop.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 16.C mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 16.C, uji ketergantungan sudut menggunakan kumparan pencari putar).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada uji ketergantungan sudut menggunakan kumparan pencari putar.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Efisiensi Transformator Mini di Meja Lab</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.D: pengukuran serentak tegangan, arus, dan faktor daya beban resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme pengukuran efisiensi transformator mini di meja lab untuk bahasan desain eksperimen dan verifikasi hukum faraday di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 16.D mengulas pengukuran serentak tegangan, arus, dan faktor daya beban resistif serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi pengukuran efisiensi transformator mini di meja lab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 16.D: uji satuan volt sebelum memakai pengukuran serentak tegangan, arus, dan faktor daya beban resistif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan beban resistor murni 50 ohm pada sisi sekunder 12 V (P_out = 2,88 W) dan daya input terukur 3,30 W, efisiensi trafo lab mencapai 87,3%. Latihan: Mengapa menggunakan resistor murni mempermudah perhitungan daya tanpa wattmeter? Jawaban: Karena arus dan tegangan sefase (cos phi = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 16.D, pengukuran efisiensi transformator mini di meja lab).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung pengukuran efisiensi transformator mini di meja lab.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Listrik Saat Bekerja dengan Tegangan Induksi Kejut</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.E: prosedur pelepasan muatan dan proteksi saklar kumparan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip keselamatan listrik saat bekerja dengan tegangan induksi kejut pada lingkup desain eksperimen dan verifikasi hukum faraday di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 16.E menyoroti prosedur pelepasan muatan dan proteksi saklar kumparan besar dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk keselamatan listrik saat bekerja dengan tegangan induksi kejut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 16.E: evaluasi prosedur pelepasan muatan dan proteksi saklar kumparan besar, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memutus arus 2 A secara mendadak pada kumparan berinti besi besar dapat memicu tegangan kejut ratusan hingga ribuan volt yang membahayakan alat ukur dan operator. Latihan: Langkah aman standar sebelum melepas kabel kumparan berarus DC? Jawaban: Turunkan tegangan catu daya perlahan hingga nol terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 16.E.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Purcell dan Morin (2013), Bab 7.2 (Bab 16.E, keselamatan listrik saat bekerja dengan tegangan induksi kejut).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di keselamatan listrik saat bekerja dengan tegangan induksi kejut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Modern: Dinamo, Mikrofon Dinamis, dan Pengisian Nirkabel</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan penerapan langsung hukum Faraday pada teknologi konsumen dan transportasi.</p>
  <details>
  <summary><h3>A. Dinamo Sepeda dan Generator Darurat Tangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.A: penyesuaian fluks magnet terhadap kecepatan kayuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme dinamo sepeda dan generator darurat tangan untuk bahasan aplikasi modern: dinamo, mikrofon dinamis, dan pengisian nirkabel.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 17.A mengulas penyesuaian fluks magnet terhadap kecepatan kayuh serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi dinamo sepeda dan generator darurat tangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 17.A: uji satuan volt sebelum memakai penyesuaian fluks magnet terhadap kecepatan kayuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dinamo hub sepeda menggunakan rotor magnet permanen 28 kutub sehingga pada kecepatan rendah 15 km/jam sudah menghasilkan tegangan cukup untuk menyalakan lampu LED 6 V, 3 W. Latihan: Mengapa lampu sepeda lama meredup saat sepeda berhenti di lampu merah? Jawaban: Karena kecepatan rotasi nol sehingga dPhi_B/dt = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 17.A.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 17.A, dinamo sepeda dan generator darurat tangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di dinamo sepeda dan generator darurat tangan.</p>
  </details>
  <details>
  <summary><h3>B. Pengisian Daya Nirkabel (Inductive Charging)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.B: prinsip trafo terpisah udara dengan koil datar tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip pengisian daya nirkabel (inductive charging) pada lingkup aplikasi modern: dinamo, mikrofon dinamis, dan pengisian nirkabel.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 17.B menyoroti prinsip trafo terpisah udara dengan koil datar tipis dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk pengisian daya nirkabel (inductive charging).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 17.B: evaluasi prinsip trafo terpisah udara dengan koil datar tipis, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada charger ponsel standar Qi, kumparan pemancar di alas dan penerima di ponsel terpisah sekitar 3 mm; sinyal AC ~120 kHz mentransfer daya 5 W hingga 15 W melintasi celah udara. Latihan: Mengapa pengisian nirkabel tidak bekerja menembus casing logam tebal? Jawaban: Karena logam memicu arus eddy besar yang menyaring fluks dan memanaskan casing.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 17.B, pengisian daya nirkabel (inductive charging)).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada pengisian daya nirkabel (inductive charging).</p>
  </details>
  <details>
  <summary><h3>C. Mikrofon Dinamis dan Pembaca Kartu Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.C: konversi getaran mekanik atau pita magnet menjadi sinyal tegangan mikrovolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi mikrofon dinamis dan pembaca kartu magnetik di dalam kajian aplikasi modern: dinamo, mikrofon dinamis, dan pengisian nirkabel.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 17.C ialah konversi getaran mekanik atau pita magnet menjadi sinyal tegangan mikrovolt dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun mikrofon dinamis dan pembaca kartu magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 17.C: turunkan fluks lalu terapkan konversi getaran mekanik atau pita magnet menjadi sinyal tegangan mikrovolt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mikrofon dinamis, diafragma menggerakkan kumparan ringan di celah magnet permanen sehingga menghasilkan GGL motional proporsional terhadap kecepatan getaran suara. Latihan: Mengapa kartu magnetik harus digesek dengan kecepatan cukup saat melewati head pembaca? Jawaban: Agar laju perubahan fluks dPhi_B/dt melampaui ambang deteksi rangkaian penguat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 17.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 17.C, mikrofon dinamis dan pembaca kartu magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di mikrofon dinamis dan pembaca kartu magnetik.</p>
  </details>
  <details>
  <summary><h3>D. Pickup Gitar Listrik (Magnetic Pickup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.D: modulasi fluks magnet akibat getaran senar baja feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum pickup gitar listrik (magnetic pickup) sepanjang bab aplikasi modern: dinamo, mikrofon dinamis, dan pengisian nirkabel.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 17.D: modulasi fluks magnet akibat getaran senar baja feromagnetik beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di pickup gitar listrik (magnetic pickup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 17.D: pilih normal permukaan pada modulasi fluks magnet akibat getaran senar baja feromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Senar nikel/baja bergetar di atas magnet kecil yang dililit ribuan kawat halus; gangguan garis fluks menghasilkan sinyal AC berfrekuensi nada senar (misalnya 440 Hz untuk nada A4). Latihan: Mengapa pickup magnetik tidak berfungsi pada senar nilon gitar klasik? Jawaban: Karena nilon non-feromagnetik dan tidak memodulasi fluks magnet.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 17.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 17.D, pickup gitar listrik (magnetic pickup)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada pickup gitar listrik (magnetic pickup).</p>
  </details>
  <details>
  <summary><h3>E. Kartu Pintar RFID dan NFC Pasif</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.E: pemanenan daya induktif dan modulasi beban pada 13,56 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan kartu pintar rfid dan nfc pasif dalam topik aplikasi modern: dinamo, mikrofon dinamis, dan pengisian nirkabel.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 17.E mencakup pemanenan daya induktif dan modulasi beban pada 13,56 MHz dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur kartu pintar rfid dan nfc pasif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 17.E: gabungkan hukum Ohm bersama pemanenan daya induktif dan modulasi beban pada 13,56 MHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu e-money tidak memiliki baterai; saat didekatkan ke pembaca, kumparan antena internal menangkap fluks AC 13,56 MHz dan menghasilkan GGL induksi untuk menyalakan cip mikro. Latihan: Mengapa jarak baca NFC dibatasi hanya beberapa sentimeter? Jawaban: Karena kopling fluks medan dekat meluruh sangat cepat terhadap jarak.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 17.E mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 9.2; Griffiths (2024), Bab 7.2.1 (Bab 17.E, kartu pintar rfid dan nfc pasif).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung kartu pintar rfid dan nfc pasif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Strategi Soal, dan Jembatan ke Buku 45 dan 46</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 44 dengan merangkum persamaan inti serta membuka gerbang ke induktansi dan rangkaian AC.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Persamaan Induksi Faraday dan Lenz</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.A: ringkasan fluks, GGL integral, GGL motional, E_ind, dan trafo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum tabel sintesis persamaan induksi faraday dan lenz sepanjang bab sintesis, strategi soal, dan jembatan ke buku 45 dan 46.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Bab 18.A: ringkasan fluks, GGL integral, GGL motional, E_ind, dan trafo beserta pemeriksaan hukum Lenz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan v (m/s) dan medan B (T) hadir di tabel sintesis persamaan induksi faraday dan lenz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja Bab 18.A: pilih normal permukaan pada ringkasan fluks, GGL integral, GGL motional, E_ind, dan trafo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan: Phi_B = int B . dA; emf = -N dPhi_B/dt; emf_motional = int (v x B) . dl; curl E = -dB/dt; V_s/V_p = N_s/N_p. Latihan: Hitung GGL pada loop 10 lilitan ketika dPhi_B/dt = 0,05 Wb/s. Jawaban: 0,50 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Radiasi antena gelombang cepat berada di luar lingkup Bab 18.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.3-7.2.4; Purcell dan Morin (2013), Bab 7.5-7.8 (Bab 18.A, tabel sintesis persamaan induksi faraday dan lenz).</p>
  <h4>Kesalahan umum</h4>
  <p>Sertakan faktor jumlah lilitan N saat menghitung tabel sintesis persamaan induksi faraday dan lenz.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Diagnosis Cepat untuk Soal Campuran Induksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.B: memilah kasus motional, transformator, generator, atau eddy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persoalan panduan diagnosis cepat untuk soal campuran induksi dalam topik sintesis, strategi soal, dan jembatan ke buku 45 dan 46.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok bahasan Bab 18.B mencakup memilah kasus motional, transformator, generator, atau eddy dan arah arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta hambatan R mengatur panduan diagnosis cepat untuk soal campuran induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 18.B: gabungkan hukum Ohm bersama memilah kasus motional, transformator, generator, atau eddy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek pertama: apakah ada bagian logam bergerak? Cek kedua: apakah sumber B bergantung waktu? Cek ketiga: apakah rangkaian tertutup atau terbuka? Cek keempat: terapkan hukum Lenz untuk arah. Latihan: Pada batang yang bergeser dalam medan yang juga berubah waktu, apa bentuk GGL totalnya? Jawaban: Penjumlahan suku motional dan suku dB/dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 18.B mengabaikan kurva histeresis non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.3-7.2.4; Purcell dan Morin (2013), Bab 7.5-7.8 (Bab 18.B, panduan diagnosis cepat untuk soal campuran induksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan sudut antara vektor gerak dan medan di panduan diagnosis cepat untuk soal campuran induksi.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu: Loop Berputar di Medan Berubah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.C: kombinasi theta(t) = omega t dan B(t) = B_0 + k t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mekanisme uji kompetensi terpadu: loop berputar di medan berubah untuk bahasan sintesis, strategi soal, dan jembatan ke buku 45 dan 46.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian Bab 18.C mengulas kombinasi theta(t) = omega t dan B(t) = B_0 + k t serta aspek daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut omega (rad/s) dan luas A melandasi uji kompetensi terpadu: loop berputar di medan berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 18.C: uji satuan volt sebelum memakai kombinasi theta(t) = omega t dan B(t) = B_0 + k t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop tunggal luas 0,10 m^2 berputar dengan omega = 10 rad/s di medan B(t) = 0,20 + 0,50 t T; dPhi_B/dt = 0,10 [0,50 cos(10t) - (0,20 + 0,50t)(10) sin(10t)]. Pada t = 0, emf = -0,050 V. Latihan: Berapa nilai emf pada saat sudut 90 derajat jika t ~ pi/20 s? Jawaban: Sekitar +0,278 V (dihitung dari suku sinus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fasor AC penuh (Buku 46) pada Bab 18.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.3-7.2.4; Purcell dan Morin (2013), Bab 7.5-7.8 (Bab 18.C, uji kompetensi terpadu: loop berputar di medan berubah).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan keberadaan GGL dari aliran arus tertutup pada uji kompetensi terpadu: loop berputar di medan berubah.</p>
  </details>
  <details>
  <summary><h3>D. Dari Fluks Induksi Menuju Induktansi Diri L dan Bersama M</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.D: jembatan konseptual bahwa I sendiri menghasilkan fluks penentangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan prinsip dari fluks induksi menuju induktansi diri l dan bersama m pada lingkup sintesis, strategi soal, dan jembatan ke buku 45 dan 46.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 18.D menyoroti jembatan konseptual bahwa I sendiri menghasilkan fluks penentangnya dan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan E_ind (V/m) dan laju dB/dt membentuk dari fluks induksi menuju induktansi diri l dan bersama m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap hitung Bab 18.D: evaluasi jembatan konseptual bahwa I sendiri menghasilkan fluks penentangnya, cek tanda negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hukum Faraday tidak hanya berlaku untuk medan luar, tetapi juga untuk medan yang dihasilkan arus kumparan itu sendiri: Phi_B = L I memberi emf = -L dI/dt. Latihan: Buku mana yang membahas penurunan L, M, dan rangkaian RL/LC secara penuh? Jawaban: Buku 45 (Induktansi dan Medan Energi).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis induktansi diri lengkap berada di Buku 45, bukan Bab 18.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.3-7.2.4; Purcell dan Morin (2013), Bab 7.5-7.8 (Bab 18.D, dari fluks induksi menuju induktansi diri l dan bersama m).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan fluks besar dengan laju perubahan besar di dari fluks induksi menuju induktansi diri l dan bersama m.</p>
  </details>
  <details>
  <summary><h3>E. Peta Kesinambungan ke Rangkaian AC dan Persamaan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.E: penutup cabang Magnetostatika dan Induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji prediksi peta kesinambungan ke rangkaian ac dan persamaan maxwell di dalam kajian sintesis, strategi soal, dan jembatan ke buku 45 dan 46.</p>
  <h4>Poin bahasan</h4>
  <p>Isi utama Bab 18.E ialah penutup cabang Magnetostatika dan Induksi dengan contoh terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan GGL emf (V) menyusun peta kesinambungan ke rangkaian ac dan persamaan maxwell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 18.E: turunkan fluks lalu terapkan penutup cabang Magnetostatika dan Induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memahami GGL sinusoidal Bab 10 dan transformator Bab 11, pembaca telah siap memasuki analisis fasor dan impedansi AC di Buku 46 serta sintesis Maxwell penuh. Latihan: Sebutkan dua sifat pokok medan listrik induksi yang membedakannya dari elektrostatika. Jawaban: Bersifat non-konservatif (curl E != 0) dan garis medannya membentuk loop tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendekatan kuasi-statik frekuensi rendah di Bab 18.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 7.2.3-7.2.4; Purcell dan Morin (2013), Bab 7.5-7.8 (Bab 18.E, peta kesinambungan ke rangkaian ac dan persamaan maxwell).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan arah medan induksi melawan perubahan fluks pada peta kesinambungan ke rangkaian ac dan persamaan maxwell.</p>
  </details>
</details>
