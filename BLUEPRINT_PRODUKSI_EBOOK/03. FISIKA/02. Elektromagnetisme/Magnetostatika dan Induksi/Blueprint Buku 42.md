<h1>Hukum Ampère: Jalan Pintas Magnetostatika</h1>

<h2>Daftar Bab Buku 42</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 02. Elektromagnetisme / Magnetostatika dan Induksi</p>
<p><strong>Batas Cakupan:</strong> Sirkulasi medan magnet; hukum Ampère (integral dan diferensial); aplikasi simetri silindris dan planar; toroida dan solenoida; analogi dengan hukum Gauss; kondisi batas medan magnet; kesalahan umum penggunaan; serta batasan arus tidak simetris dan tidak tunak. TIDAK membahas penurunan lengkap hukum Biot-Savart (milik Buku 41), TIDAK membahas potensial vektor dan dipol magnetik penuh (milik Buku 43), dan TIDAK membahas induksi elektromagnetik dinamik maupun arus perpindahan Maxwell (milik Buku 44).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (ed. ke-5). Cambridge University Press.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (ed. ke-3). Cambridge University Press.</li>
<li>Sadiku, M. N. O. (2018). <em>Elements of Electromagnetics</em> (ed. ke-7). Oxford University Press.</li>
<li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (ed. ke-3). John Wiley &amp; Sons.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Prasyarat, dan Kedudukan Hukum Ampère dalam Magnetostatika</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan ruang lingkup seri elektromagnetisme, mengulas prasyarat kalkulus vektor, serta menyajikan peta blok 18 bab.</p>
  <details>
  <summary><h3>A. Kedudukan Hukum Ampère dalam Rumpun Magnetostatika</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 42 di antara hukum Biot-Savart (Buku 41) dan potensial vektor (Buku 43).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi Hukum Ampère sebagai relasi integral dan diferensial utama bagi medan magnet arus tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Peran arus listrik tunak sebagai sumber medan magnet; perbedaan pendekatan langsung Biot-Savart dan pendekatan simetri Hukum Ampère; kesinambungan menuju potensial vektor magnetik serta induksi Faraday.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan magnet statis B (T); rapat arus tunak J (A/m^2); syarat tunak dJ/dt = 0 dan div(J) = 0; permeabilitas ruang hampa mu_0 = 4pi x 10^-7 T m/A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) periksa syarat arus tunak; (2) identifikasi apakah konfigurasi memiliki simetri tinggi; (3) pilih metode Hukum Ampère bila B konstan secara tangensial pada kurva tertutup, atau alihkan ke Buku 41 bila simetri absen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel daya DC membawa arus konstan I = 15 A dengan jari-jari 2,0 mm. Karena dI/dt = 0 dan simetri aksial berlaku, Hukum Ampère menghasilkan medan di s = 5,0 cm sebesar B = mu_0 I / (2pi s) = 6,00 x 10^-5 T (60 uT). Latihan: Sebutkan dua syarat fisis agar suatu rangkaian diklasifikasikan magnetostatik. Jawaban: Arus listrik tunak (konstan terhadap waktu) dan muatan tidak menumpuk (div J = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ulang hukum Biot-Savart (milik Buku 41) dan tidak memodelkan arus perpindahan Maxwell (milik Buku 44).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.1-5.3.3 memosisikan Hukum Ampère sebagai pasangan integral dari curl B dalam magnetostatika; Buku 41 dan Buku 43.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Hukum Ampère hanya berlaku untuk kawat lurus, padahal persamaan umumnya valid untuk setiap arus tunak meski hanya praktis dihitung saat bersimetri tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Prasyarat Kalkulus Vektor: Integral Garis dan Operator Curl</h3></summary>
  <p><strong>Catatan:</strong> Meninjau perangkat matematis vektor yang dipakai berulang kali dari Bab 2 hingga Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan integral garis tertutup, elemen diferensial dl, dan operator rotasi nabla x B dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian titik B . dl pada lintasan tertutup; koordinat Kartesius, silinder (s, phi, z), dan bola; makna geometris curl sebagai sirkulasi per satuan luas; Teorema Stokes.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen panjang berarah dl (m); luas permukaan terbuka S yang dibatasi kurva tertutup C; operator curl nabla x B (T/m); vektor satuan normal n_hat sesuai aturan tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi Teorema Stokes: integral tertutup B . dl sepanjang C = integral permukaan (nabla x B) . n_hat dS atas S. Pastikan arah dl dan n_hat konsisten sebelum menyubstitusi komponen vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan medan uji B = (0, 3x, 0) mT dan persegi di bidang xy dengan sisi 0,20 m (x, y dari 0 sampai 0,20 m). Curl B = (0, 0, 3) mT/m. Fluks curl atas luas 0,04 m^2 adalah 0,12 mT m, sama dengan integral garis sepanjang tepi kanan (0,60 mT x 0,20 m = 0,12 mT m). Latihan: Hitung curl B jika B = (-2y, 2x, 0) T. Jawaban: nabla x B = (0, 0, 4) T/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Stokes dari definisi limit bidang 01 Matematika; hanya mengaplikasikannya untuk medan magnet.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3-6.5 menautkan integral garis sirkulasi dengan curl medan magnet secara fisis; prasyarat Matematika Vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasangkan arah normal permukaan dS dengan orientasi lintasan kurva C sehingga tanda integral garis berlawanan dengan tanda arus.</p>
  </details>
  <details>
  <summary><h3>C. Besaran, Satuan SI, dan Orde Besar Medan Magnet Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan satuan SI dan intuisi numerik medan magnet dari skala geofisika hingga laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi satuan tesla, gauss, dan mikrotesla serta memverifikasi homogenitas dimensi persamaan magnetostatik.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan 1 T = 10^4 G = 1 N/(A m) = 1 Wb/m^2; konstanta mu_0 dalam SI pascaredefinisi 2019; perbandingan medan magnet Bumi, kulkas, MRI, dan kabel transmisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tesla (T); gauss (G); ampere per meter (A/m); weber (Wb); konstanta mu_0 = 1,256637 x 10^-6 N/A^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dimensi: [mu_0 I / L] = (N/A^2)(A)/m = N/(A m) = T. Untuk konversi cepat, kalikan nilai tesla dengan 10^4 untuk memperoleh gauss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan di dekat rel konduktor DC 200 A pada jarak 0,10 m adalah B = (4pi x 10^-7 x 200)/(2pi x 0,10) = 4,00 x 10^-4 T = 4,0 G, sekitar delapan kali medan magnet Bumi (0,5 G). Latihan: Konversi 0,035 T ke gauss dan mikrotesla. Jawaban: 350 G dan 35.000 uT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai sistem satuan Gaussian CGS secara campuran dengan SI untuk menghindari faktor c yang keliru.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.1-7.2 menguraikan sistem satuan SI dan besaran magnetostatik standar; Bab 14 untuk metrologi Probe Hall.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan satuan sentimeter atau milimeter langsung ke dalam rumus mu_0 I/(2pi s) tanpa mengubahnya ke meter.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Notasi Arus, Geometri, dan Tanda Aljabar</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol di seluruh 18 bab agar tidak terjadi benturan antara jari-jari silinder dan jarak bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan notasi baku s (jari-jari silinder), R (jari-jari kawat/toroid), J (rapat arus), K (rapat arus permukaan), dan I_enc secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan simbol s (jarak radial tegak lurus sumbu z) dan r (jarak bola dari titik asal); simbol panah vektor vs nilai skalar; notasi titik (keluar bidang) dan silang (masuk bidang) untuk arus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I (A): arus total; J (A/m^2): rapat arus volume; K (A/m): rapat arus permukaan; I_enc (A): arus tertaut bertanda; N: jumlah lilitan; n = N/L (lilitan/m): kerapatan lilitan solenoida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih koordinat sesuai geometri: (1) silinder (s, phi, z) untuk kawat dan solenoida; (2) Kartesius (x, y, z) untuk lembaran arus; (3) silinder terpusat untuk toroida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pita tembaga selebar w = 0,04 m membawa arus merata I = 8,0 A. Rapat arus permukaannya adalah K = I/w = 200 A/m. Latihan: Jika ketebalan pita tersebut 0,5 mm, hitung rapat arus volume J. Jawaban: J = K/t = 200 / 0,0005 = 4,0 x 10^5 A/m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat magnetisasi bahan atau rapat arus terikat J_b dan K_b (dibahas di rumpun Bahan Magnetik).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.1.3 menetapkan konvensi J, K, s, dan I_enc yang diadopsi konsisten di seluruh buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dimensi K (A/m) dengan J (A/m^2) saat menghitung arus tertaut pada lembaran tipis atau dinding solenoida.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Baku Pemecahan Masalah Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan algoritma diagnostik lima langkah sebelum menurunkan rumus khusus di bab-bab berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur terstruktur untuk menentukan apakah suatu soal dapat diselesaikan dengan Hukum Ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi sumbu simetri; penentuan arah medan B melalui aturan tangan kanan; pemilihan kurva Amperian tertutup; evaluasi I_enc sesuai tanda normal; pemeriksaan limit asimtotik dan kontinuitas batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop Amperian C: kurva tertutup imajiner yang dipilih sedemikian rupa sehingga B . dl bernilai konstan atau nol pada setiap segmennya; I_enc = integral J . dS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5 langkah: (1) cek syarat tunak dan simetri; (2) sketsa arah B; (3) bangun loop C; (4) hitung integral garis B . dl = B L_eff; (5) hitung I_enc lalu selesaikan B = mu_0 I_enc / L_eff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kawat panjang radius R = 3 mm berarus 12 A merata, untuk loop lingkaran s = 1,5 mm, luas tertaut adalah seperempat luas penampang sehingga I_enc = 3,0 A. Maka B = mu_0 (3,0)/(2pi x 0,0015) = 4,00 x 10^-4 T. Latihan: Sebutkan alasan mengapa loop berbentuk persegi tidak cocok untuk kawat silinder tunggal. Jawaban: Jarak ke kawat dan sudut antara B dan dl berubah di sepanjang sisi persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas arus perpindahan maupun medan listrik berubah waktu (ranah Buku 44).</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 merinci strategi pemilihan lintasan Amperian pada geometri klasik; menjadi panduan Bab 7-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa integral garis menjadi B(2pi s) meskipun distribusi arus tidak memiliki simetri silinder aksial.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab dan Panduan Navigasi Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan antarblok materi dari fondasi sirkulasi sampai jembatan ke potensial vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pembagian 18 bab ke dalam empat blok belajar yang berurutan dan terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi Hukum Ampère (Bab 1-6, 31 subbab); Blok II Aplikasi Simetri Kanonis (Bab 7-12, 30 subbab); Blok III Kondisi Batas, Pengukuran, dan Batasan (Bab 13-16, 20 subbab); Blok IV Studi Kasus dan Sintesis (Bab 17-18, 10 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total cakupan: 18 bab dan 91 subbab (Bab 1 memuat 6 subbab A-F; Bab 2-18 masing-masing memuat 5 subbab A-E). Jalur cepat praktis: Bab 1, 4, 7, 9, 10, 11, 15.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai peta: selesaikan Blok I sebelum mencoba variasi arus non-uniform di Bab 8; verifikasi setiap jawaban akhir menggunakan kondisi batas Bab 13 dan daftar periksa kesalahan Bab 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang merancang induktor toroidal berinti udara dapat langsung memverifikasi jalur Bab 1.E -&gt; Bab 4 -&gt; Bab 11 -&gt; Bab 17.B dalam empat sesi belajar. Latihan: Jika suatu soal melibatkan pelat datar tak hingga dengan arus permukaan K, bab aplikasi manakah yang menjadi rujukan utama? Jawaban: Bab 9 (Lembaran Arus Planar Tak Hingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan topik dari Buku 41 (Biot-Savart murni) maupun Buku 45 (induktansi diri dan bersama secara lengkap).</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1-5.3 menyediakan kerangka lanjutan untuk menghubungkan Blok I-IV menuju ekspansi multipol Buku 43.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke rumus solenoida atau toroida tanpa memeriksa asumsi geometri ideal pada Blok I dan Blok III.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sirkulasi Medan Magnet dan Integral Garis Tertutup</h2></summary>
<p><strong>Catatan:</strong> Membangun intuisi geometris sirkulasi medan magnet sebagai besaran fisis inti sebelum memformalkan Hukum Ampère.</p>
  <details>
  <summary><h3>A. Definisi Fisis Sirkulasi Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.A: sirkulasi Gamma_B = int_C B . dl sepanjang kurva tertutup C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis definisi fisis sirkulasi medan magnet untuk sirkulasi medan magnet dan integral garis tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 2.A: sirkulasi Gamma_B = int_C B . dl sepanjang kurva tertutup C ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala definisi fisis sirkulasi medan magnet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 2.A: petakan geometri lalu terapkan sirkulasi Gamma_B = int_C B . dl sepanjang kurva tertutup C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan B seragam = 0,40 T sejajar sisi atas persegi panjang sepanjang L = 0,25 m; kontribusi satu sisi = 0,10 T m, sedangkan total sirkulasi tertutupnya 0 T m karena sisi bawah berlawanan arah. Latihan: Jika B = 0,50 T seragam menembus bidang persegi, berapa sirkulasi B pada keliling persegi tersebut? Jawaban: 0 T m, karena medan seragam bersifat konservatif lokal (curl B = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 2.A mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2; Purcell dan Morin (2013), Bab 6.3 (Bab 2.A, topik definisi fisis sirkulasi medan magnet).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada definisi fisis sirkulasi medan magnet.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Integral Garis Sepotong demi Sepotong</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.B: dekomposisi lintasan tertutup menjadi segmen kurva C_1 + C_2 + ... + C_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan evaluasi integral garis sepotong demi sepotong sepanjang topik sirkulasi medan magnet dan integral garis tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 2.B ialah dekomposisi lintasan tertutup menjadi segmen kurva C_1 + C_2 + ... + C_k serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk evaluasi integral garis sepotong demi sepotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 2.B: susun orientasi normal kemudian hitung dekomposisi lintasan tertutup menjadi segmen kurva C_1 + C_2 + ... + C_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi panjang lebar 0,10 m dan tinggi 0,05 m berada di medan B_x = 2y T; kontribusi sisi y = 0,05 m adalah 0,010 T m, sisi y = 0 adalah 0, dan sisi vertikal tegak lurus sehingga total sirkulasi searah jarum jam 0,010 T m. Latihan: Mengapa segmen tegak lurus arah B selalu bernilai nol dalam integral garis? Jawaban: Karena perkalian titik B . dl = B dl cos(90 derajat) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 2.B membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2; Purcell dan Morin (2013), Bab 6.3 (Bab 2.B, topik evaluasi integral garis sepotong demi sepotong).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan evaluasi integral garis sepotong demi sepotong.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaktergantungan Nilai Sirkulasi pada Ukuran Loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.C: invariansi integral garis bagi kurva yang mengelilingi arus sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi ketidaktergantungan nilai sirkulasi pada ukuran loop terhadap sirkulasi medan magnet dan integral garis tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 2.C menyoroti invariansi integral garis bagi kurva yang mengelilingi arus sama, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan ketidaktergantungan nilai sirkulasi pada ukuran loop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 2.C: cek simetri sebelum mengevaluasi invariansi integral garis bagi kurva yang mengelilingi arus sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kawat lurus I = 10 A, pada s_1 = 0,02 m medan B_1 = 1,00e-4 T dan keliling 0,1257 m sehingga produknya 1,257e-5 T m; pada s_2 = 0,08 m, B_2 = 2,50e-5 T dan keliling 0,5027 m, tetap memberi 1,257e-5 T m. Latihan: Berapa nilai sirkulasi B jika jari-jari lingkaran digandakan menjadi 0,16 m di sekitar kawat 10 A? Jawaban: Tetap mu_0 I = 1,257e-5 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 2.C merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2; Purcell dan Morin (2013), Bab 6.3 (Bab 2.C, topik ketidaktergantungan nilai sirkulasi pada ukuran loop).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus ketidaktergantungan nilai sirkulasi pada ukuran loop bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Medan Magnet Non-Konservatif dan Elektrostatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.D: perbandingan int E . dl = 0 versus int B . dl = mu_0 I_enc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan medan magnet non-konservatif dan elektrostatik dalam pembahasan sirkulasi medan magnet dan integral garis tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 2.D: perbandingan int E . dl = 0 versus int B . dl = mu_0 I_enc beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun perbedaan medan magnet non-konservatif dan elektrostatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 2.D: pecah segmen kurva guna memperoleh perbandingan int E . dl = 0 versus int B . dl = mu_0 I_enc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada elektrostatika muatan titik, int_C E . dl = 0 untuk semua lintasan tertutup; sebaliknya pada magnetostatika kawat 5 A, int_C B . dl = 6,283e-6 T m != 0 sehingga potensial skalar magnetik tunggal tidak ada di seluruh ruang. Latihan: Apakah medan magnet arus tunak dapat dinyatakan sebagai -grad(U) di seluruh ruang? Jawaban: Tidak, karena sirkulasinya tidak nol pada lintasan yang menaut arus.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 2.D mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2; Purcell dan Morin (2013), Bab 6.3 (Bab 2.D, topik perbedaan medan magnet non-konservatif dan elektrostatik).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada perbedaan medan magnet non-konservatif dan elektrostatik.</p>
  </details>
  <details>
  <summary><h3>E. Sirkulasi pada Lintasan Bukan Lingkaran di Sekitar Kawat</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.E: penggunaan koordinat polar B_phi s dphi untuk kurva sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan sirkulasi pada lintasan bukan lingkaran di sekitar kawat pada sistem sirkulasi medan magnet dan integral garis tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 2.E mengulas penggunaan koordinat polar B_phi s dphi untuk kurva sembarang dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada sirkulasi pada lintasan bukan lingkaran di sekitar kawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 2.E: konversi meter lalu selesaikan penggunaan koordinat polar B_phi s dphi untuk kurva sembarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kurva busur sudut delta phi = pi/3 pada jari-jari 0,05 m dan 0,10 m masing-masing menyumbang (mu_0 I / 2pi)(pi/3) = mu_0 I / 6; penjumlahan kurva tertutup selalu menghasilkan sudut total 2pi sehingga sirkulasi tetap mu_0 I. Latihan: Jika kurva tertutup tidak melingkupi kawat, berapa jumlah aljabar sudut sapuan delta phi? Jawaban: 0 radian, sehingga sirkulasi total bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 2.E tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2; Purcell dan Morin (2013), Bab 6.3 (Bab 2.E, topik sirkulasi pada lintasan bukan lingkaran di sekitar kawat).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam sirkulasi pada lintasan bukan lingkaran di sekitar kawat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konvensi Arah, Aturan Tangan Kanan, dan Orientasi Lintasan</h2></summary>
<p><strong>Catatan:</strong> Menetapkan aturan tanda yang bebas ambiguitas saat menentukan arah arus tertaut positif atau negatif.</p>
  <details>
  <summary><h3>A. Aturan Tangan Kanan untuk Kawat dan Loop Amperian</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.A: keterkaitan arah lipatan jari terhadap ibu jari normal permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan aturan tangan kanan untuk kawat dan loop amperian sepanjang topik konvensi arah, aturan tangan kanan, dan orientasi lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 3.A ialah keterkaitan arah lipatan jari terhadap ibu jari normal permukaan serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk aturan tangan kanan untuk kawat dan loop amperian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 3.A: susun orientasi normal kemudian hitung keterkaitan arah lipatan jari terhadap ibu jari normal permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika loop C dipilih berlawanan arah jarum jam pada bidang xy, vektor normal n_hat mengarah ke +z; arus I = 8 A ke arah +z bernilai positif (+8 A), sedangkan arus ke -z bernilai negatif (-8 A). Latihan: Sebuah loop diarahkan searah jarum jam pada bidang xy dan dilewati arus 4 A ke arah +z. Berapa I_enc? Jawaban: -4 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 3.A membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.2-6.3; Sadiku (2018), Bab 7.5 (Bab 3.A, topik aturan tangan kanan untuk kawat dan loop amperian).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus aturan tangan kanan untuk kawat dan loop amperian bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Simbol Grafis Arus Masuk dan Keluar Bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.B: notasi titik (keluar) dan silang (masuk) pada penampang lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi simbol grafis arus masuk dan keluar bidang terhadap konvensi arah, aturan tangan kanan, dan orientasi lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 3.B menyoroti notasi titik (keluar) dan silang (masuk) pada penampang lintang, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan simbol grafis arus masuk dan keluar bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 3.B: cek simetri sebelum mengevaluasi notasi titik (keluar) dan silang (masuk) pada penampang lintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penampang kabel yang memuat tiga arus: titik 6 A, titik 4 A, dan silang 7 A; dengan loop berlawanan jarum jam, I_enc = 6 + 4 - 7 = +3 A, memberi sirkulasi 3,770e-6 T m. Latihan: Jika orientasi loop dibalik menjadi searah jarum jam pada penampang yang sama, berapa sirkulasinya? Jawaban: -3,770e-6 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 3.B merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.2-6.3; Sadiku (2018), Bab 7.5 (Bab 3.B, topik simbol grafis arus masuk dan keluar bidang).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada simbol grafis arus masuk dan keluar bidang.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan Pembatas Tak Datar dan Arah Normal Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.C: konsistensi n_hat pada permukaan melengkung bertopi atau tabung terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami permukaan pembatas tak datar dan arah normal lokal dalam pembahasan konvensi arah, aturan tangan kanan, dan orientasi lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 3.C: konsistensi n_hat pada permukaan melengkung bertopi atau tabung terbuka beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun permukaan pembatas tak datar dan arah normal lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 3.C: pecah segmen kurva guna memperoleh konsistensi n_hat pada permukaan melengkung bertopi atau tabung terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Permukaan setengah bola yang bertepi sama dengan lingkaran radius 0,10 m menaut arus yang sama sebesar I = 12 A; fluks J . dS tetap 12 A sepanjang n_hat diukur keluar secara konsisten dari tepi C. Latihan: Apakah bentuk permukaan S memengaruhi nilai I_enc selama tepi C tidak berubah? Jawaban: Tidak, selama arus bersifat tunak (div J = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 3.C mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.2-6.3; Sadiku (2018), Bab 7.5 (Bab 3.C, topik permukaan pembatas tak datar dan arah normal lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam permukaan pembatas tak datar dan arah normal lokal.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Arah Medan B Akibat Distribusi Arus Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.D: prinsip superposisi vektor arah sebelum mengintegralkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan menentukan arah medan b akibat distribusi arus majemuk pada sistem konvensi arah, aturan tangan kanan, dan orientasi lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 3.D mengulas prinsip superposisi vektor arah sebelum mengintegralkan dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada menentukan arah medan b akibat distribusi arus majemuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 3.D: konversi meter lalu selesaikan prinsip superposisi vektor arah sebelum mengintegralkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kawat paralel berjarak 0,20 m membawa arus berlawanan 10 A; tepat di tengah (0,10 m dari masing-masing), kedua vektor medan searah sehingga B_total = 2 x 2,00e-5 T = 4,00e-5 T. Latihan: Berapa medan tepat di tengah jika kedua arus searah dan sama besar? Jawaban: 0 T, karena kedua vektor saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 3.D tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.2-6.3; Sadiku (2018), Bab 7.5 (Bab 3.D, topik menentukan arah medan b akibat distribusi arus majemuk).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada menentukan arah medan b akibat distribusi arus majemuk.</p>
  </details>
  <details>
  <summary><h3>E. Penghindaran Ambiguitas Tanda pada Multi-Lilitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.E: penghitungan N arus tertaut pada kumparan berpenampang rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis penghindaran ambiguitas tanda pada multi-lilitan untuk konvensi arah, aturan tangan kanan, dan orientasi lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 3.E: penghitungan N arus tertaut pada kumparan berpenampang rapat ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala penghindaran ambiguitas tanda pada multi-lilitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 3.E: petakan geometri lalu terapkan penghitungan N arus tertaut pada kumparan berpenampang rapat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah permukaan Amperian memotong N = 25 lilitan solenoida yang masing-masing membawa I = 1,2 A dengan arah masuk bidang yang seragam; total I_enc = 25 x 1,2 = 30 A. Latihan: Jika 5 lilitan tergulung terbalik arah, berapa arus tertaut bersihnya? Jawaban: (20 - 5) x 1,2 = 18 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 3.E mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.2-6.3; Sadiku (2018), Bab 7.5 (Bab 3.E, topik penghindaran ambiguitas tanda pada multi-lilitan).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan penghindaran ambiguitas tanda pada multi-lilitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bentuk Integral Hukum Ampère dan Arus Tertaut</h2></summary>
<p><strong>Catatan:</strong> Merumuskan bentuk integral Hukum Ampère secara formal dan menganalisis struktur arus tertaut I_enc.</p>
  <details>
  <summary><h3>A. Pernyataan Formal Bentuk Integral Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.A: persamaan int_C B . dl = mu_0 I_enc untuk arus tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi pernyataan formal bentuk integral hukum ampère terhadap bentuk integral hukum ampère dan arus tertaut.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 4.A menyoroti persamaan int_C B . dl = mu_0 I_enc untuk arus tunak, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan pernyataan formal bentuk integral hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 4.A: cek simetri sebelum mengevaluasi persamaan int_C B . dl = mu_0 I_enc untuk arus tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop tertutup menaut arus bersih 20 A sehingga nilai integral garis B . dl = 4pi x 10^-7 x 20 = 2,513e-5 T m terlepas dari distribusi detail arus di dalam loop. Latihan: Hitung mu_0 I_enc untuk arus tertaut I_enc = 7,5 A. Jawaban: 9,425e-6 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 4.A merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 4.A, topik pernyataan formal bentuk integral hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam pernyataan formal bentuk integral hukum ampère.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Arus Tertaut vs Arus Total</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.B: memilah arus yang menembus permukaan S dari arus di luar C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami konsep arus tertaut vs arus total dalam pembahasan bentuk integral hukum ampère dan arus tertaut.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 4.B: memilah arus yang menembus permukaan S dari arus di luar C beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun konsep arus tertaut vs arus total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 4.B: pecah segmen kurva guna memperoleh memilah arus yang menembus permukaan S dari arus di luar C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel multi-inti memuat arus +15 A, -9 A di dalam loop, dan +25 A di luar loop; hanya arus dalam loop yang berkontribusi sehingga I_enc = 6 A dan sirkulasi = 7,540e-6 T m. Latihan: Apakah arus +25 A di luar loop dapat memengaruhi medan B lokal di suatu titik pada loop? Jawaban: Ya, memengaruhi nilai B lokal tetapi tidak mengubah integral tertutupnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 4.B mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 4.B, topik konsep arus tertaut vs arus total).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada konsep arus tertaut vs arus total.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Ampère untuk Sekumpulan Kawat Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.C: penjumlahan aljabar I_enc = sum sigma_k I_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan hukum ampère untuk sekumpulan kawat diskrit pada sistem bentuk integral hukum ampère dan arus tertaut.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 4.C mengulas penjumlahan aljabar I_enc = sum sigma_k I_k dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada hukum ampère untuk sekumpulan kawat diskrit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 4.C: konversi meter lalu selesaikan penjumlahan aljabar I_enc = sum sigma_k I_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat kawat sejajar menembus loop dengan nilai +3 A, +5 A, -2 A, dan -6 A; jumlah aljabar I_enc = 0 A sehingga sirkulasi total B bernilai nol. Latihan: Apakah nolnya sirkulasi memastikan medan B = 0 di setiap titik loop? Jawaban: Tidak, medan lokal tetap bisa tak nol asal kontribusi positif dan negatif saling menghapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 4.C tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 4.C, topik hukum ampère untuk sekumpulan kawat diskrit).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan hukum ampère untuk sekumpulan kawat diskrit.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan dengan Definisi Ampere dan Gaya Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.D: kaitan sejarah nilai mu_0 dengan gaya antar dua kawat paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis hubungan dengan definisi ampere dan gaya magnetik untuk bentuk integral hukum ampère dan arus tertaut.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 4.D: kaitan sejarah nilai mu_0 dengan gaya antar dua kawat paralel ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala hubungan dengan definisi ampere dan gaya magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 4.D: petakan geometri lalu terapkan kaitan sejarah nilai mu_0 dengan gaya antar dua kawat paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kawat sepanjang 1,0 m terpisah d = 1,0 m berarus 1,0 A masing-masing menghasilkan medan 2,00e-7 T di kawat tetangga sehingga gaya per satuan panjang F/L = 2,00e-7 N/m. Latihan: Berapa F/L jika kedua arus dinaikkan menjadi 5,0 A pada jarak 0,50 m? Jawaban: F/L = mu_0 (25)/(2pi x 0,5) = 1,00e-5 N/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 4.D mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 4.D, topik hubungan dengan definisi ampere dan gaya magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus hubungan dengan definisi ampere dan gaya magnetik bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Silang dengan Pengukuran Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.E: aproksimasi penjumlahan Riemann sum B_k . delta l_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan pemeriksaan silang dengan pengukuran diskrit sepanjang topik bentuk integral hukum ampère dan arus tertaut.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 4.E ialah aproksimasi penjumlahan Riemann sum B_k . delta l_k serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk pemeriksaan silang dengan pengukuran diskrit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 4.E: susun orientasi normal kemudian hitung aproksimasi penjumlahan Riemann sum B_k . delta l_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enam segmen busur lingkaran radius 0,04 m masing-masing sepanjang 0,0419 m mengukur B_tangensial = 5,0e-5 T; jumlah Riemann 6 x 0,0419 x 5,0e-5 = 1,257e-5 T m, cocok dengan I_enc = 10 A. Latihan: Berapa galat relatif jika nilai B terukur sebenarnya 4,9e-5 T? Jawaban: Sekitar -2,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 4.E membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 4.E, topik pemeriksaan silang dengan pengukuran diskrit).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada pemeriksaan silang dengan pengukuran diskrit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rapat Arus J, Distribusi Arus Kontinu, dan Bentuk Diferensial</h2></summary>
<p><strong>Catatan:</strong> Mengubah Hukum Ampère dari bentuk integral ke bentuk diferensial lokal melalui Teorema Stokes.</p>
  <details>
  <summary><h3>A. Integrasi Rapat Arus Volume pada Penampang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.A: I_enc = int_S J . n_hat dS dalam koordinat silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami integrasi rapat arus volume pada penampang dalam pembahasan rapat arus j, distribusi arus kontinu, dan bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 5.A: I_enc = int_S J . n_hat dS dalam koordinat silinder beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun integrasi rapat arus volume pada penampang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 5.A: pecah segmen kurva guna memperoleh I_enc = int_S J . n_hat dS dalam koordinat silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat radius R = 4,0 mm memiliki rapat arus seragam J = 5,0e5 A/m^2; untuk s = 2,0 mm, I_enc = J pi s^2 = 5,0e5 x pi x 4e-6 = 6,283 A. Latihan: Hitung arus total pada kawat tersebut (s = R = 4,0 mm). Jawaban: 25,13 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 5.A mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2-5.3.3; Jackson (1999), Bab 5.3 (Bab 5.A, topik integrasi rapat arus volume pada penampang).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan integrasi rapat arus volume pada penampang.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Bentuk Diferensial nabla x B = mu_0 J</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.B: penerapan Teorema Stokes pada loop diferensial sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan penurunan bentuk diferensial nabla x b = mu_0 j pada sistem rapat arus j, distribusi arus kontinu, dan bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 5.B mengulas penerapan Teorema Stokes pada loop diferensial sembarang dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada penurunan bentuk diferensial nabla x b = mu_0 j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 5.B: konversi meter lalu selesaikan penerapan Teorema Stokes pada loop diferensial sembarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada titik dalam konduktor tempat J = (0, 0, 2,0e6) A/m^2, besar curl medan magnet lokal adalah |nabla x B| = mu_0 J = 2,513 T/m. Latihan: Jika di suatu wilayah vakum tidak ada arus (J = 0), berapa nilai nabla x B? Jawaban: 0 T/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 5.B tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2-5.3.3; Jackson (1999), Bab 5.3 (Bab 5.B, topik penurunan bentuk diferensial nabla x b = mu_0 j).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus penurunan bentuk diferensial nabla x b = mu_0 j bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konsistensi Divergensi dari Curl (div J = 0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.C: identitas vektor div(curl B) = 0 yang memaksakan arus tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis uji konsistensi divergensi dari curl (div j = 0) untuk rapat arus j, distribusi arus kontinu, dan bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 5.C: identitas vektor div(curl B) = 0 yang memaksakan arus tunak ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala uji konsistensi divergensi dari curl (div j = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 5.C: petakan geometri lalu terapkan identitas vektor div(curl B) = 0 yang memaksakan arus tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil divergensi pada kedua ruas nabla x B = mu_0 J memberikan 0 = mu_0 div(J), membuktikan bahwa bentuk magnetostatik Hukum Ampère hanya konsisten secara matematis jika div(J) = 0. Latihan: Apa arti fisis jika div(J) tidak nol pada suatu titik konduktor? Jawaban: Kerapatan muatan lokal sedang berubah terhadap waktu (drho/dt != 0), sehingga melanggar asumsi tunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 5.C mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2-5.3.3; Jackson (1999), Bab 5.3 (Bab 5.C, topik uji konsistensi divergensi dari curl (div j = 0)).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada uji konsistensi divergensi dari curl (div j = 0).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Rapat Arus dari Medan B yang Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.D: diferensiasi langsung komponen curl dalam koordinat silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan menghitung rapat arus dari medan b yang diketahui sepanjang topik rapat arus j, distribusi arus kontinu, dan bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 5.D ialah diferensiasi langsung komponen curl dalam koordinat silinder serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk menghitung rapat arus dari medan b yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 5.D: susun orientasi normal kemudian hitung diferensiasi langsung komponen curl dalam koordinat silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam kawat radius R, medan magnet berbentuk B = (mu_0 I s)/(2pi R^2) phi_hat; curl dalam silinder (1/s) d(s B_phi)/ds z_hat menghasilkan mu_0 I/(pi R^2) z_hat, sesuai J = I/(pi R^2). Latihan: Hitung J jika B = 0,20 s phi_hat T (s dalam meter). Jawaban: J = (0,40 / mu_0) = 3,183e5 A/m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 5.D membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2-5.3.3; Jackson (1999), Bab 5.3 (Bab 5.D, topik menghitung rapat arus dari medan b yang diketahui).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam menghitung rapat arus dari medan b yang diketahui.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Arus Permukaan K dan Loncatan Medan Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.E: formulasi limit lapisan tipis ketebalan delta -&gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi rapat arus permukaan k dan loncatan medan lokal terhadap rapat arus j, distribusi arus kontinu, dan bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 5.E menyoroti formulasi limit lapisan tipis ketebalan delta -&gt; 0, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan rapat arus permukaan k dan loncatan medan lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 5.E: cek simetri sebelum mengevaluasi formulasi limit lapisan tipis ketebalan delta -&gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus total 30 A mengalir merata di sepanjang dinding tabung keliling 0,15 m sehingga K = 200 A/m; loncatan komponen tangensial medan B melintasi dinding adalah mu_0 K = 2,513e-4 T. Latihan: Berapa ketebalan maksimum dinding agar pendekatan lapisan tipis sah saat mengamati jarak 10 cm? Jawaban: Jauh lebih kecil dari 10 cm, misalnya di bawah 1 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 5.E merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.2-5.3.3; Jackson (1999), Bab 5.3 (Bab 5.E, topik rapat arus permukaan k dan loncatan medan lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada rapat arus permukaan k dan loncatan medan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Syarat Simetri dan Analogi Hukum Ampère terhadap Hukum Gauss</h2></summary>
<p><strong>Catatan:</strong> Membandingkan strategi simetri pada elektrostatika (Hukum Gauss) dan magnetostatika (Hukum Ampère).</p>
  <details>
  <summary><h3>A. Matriks Analogi Hukum Gauss vs Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.A: perbandingan permukaan Gauss vs kurva Amperian dan q_enc vs I_enc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan matriks analogi hukum gauss vs hukum ampère pada sistem syarat simetri dan analogi hukum ampère terhadap hukum gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 6.A mengulas perbandingan permukaan Gauss vs kurva Amperian dan q_enc vs I_enc dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada matriks analogi hukum gauss vs hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 6.A: konversi meter lalu selesaikan perbandingan permukaan Gauss vs kurva Amperian dan q_enc vs I_enc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektrostatika: int E . dA = q_enc / eps_0 (memanfaatkan fluks), Magnetostatika: int B . dl = mu_0 I_enc (memanfaatkan sirkulasi); geometri valid utamanya sama: silinder panjang, bidang datar tak hingga, dan bola (khusus Gauss) atau toroida (khusus Ampère). Latihan: Sebutkan pasangan konstanta yang berperan analog di kedua hukum tersebut. Jawaban: 1/eps_0 pada Hukum Gauss berpasangan dengan mu_0 pada Hukum Ampère.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 6.A tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.4 (Bab 6.A, topik matriks analogi hukum gauss vs hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada matriks analogi hukum gauss vs hukum ampère.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Tipe Simetri untuk Solusi Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.B: simetri translasi aksial, simetri rotasi azimut, dan simetri planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis tiga tipe simetri untuk solusi tertutup untuk syarat simetri dan analogi hukum ampère terhadap hukum gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 6.B: simetri translasi aksial, simetri rotasi azimut, dan simetri planar ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala tiga tipe simetri untuk solusi tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 6.B: petakan geometri lalu terapkan simetri translasi aksial, simetri rotasi azimut, dan simetri planar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat lurus tak hingga memiliki simetri translasi z dan rotasi phi sehingga B hanya bergantung pada s dan berarah phi_hat; sebaliknya sebuah loop arus persegi tunggal tidak memiliki cukup simetri untuk loop Amperian analitik. Latihan: Apakah solenoida pendek dengan rasio L/D = 1 memenuhi syarat simetri translasi? Jawaban: Tidak, efek tepi mendominasi di sepanjang sumbu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 6.B mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.4 (Bab 6.B, topik tiga tipe simetri untuk solusi tertutup).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam tiga tipe simetri untuk solusi tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Absennya Simetri Bola pada Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.C: ketidakmungkinan arus tunak bersimetri bola sempurna tanpa sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan absennya simetri bola pada hukum ampère sepanjang topik syarat simetri dan analogi hukum ampère terhadap hukum gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 6.C ialah ketidakmungkinan arus tunak bersimetri bola sempurna tanpa sumber serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk absennya simetri bola pada hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 6.C: susun orientasi normal kemudian hitung ketidakmungkinan arus tunak bersimetri bola sempurna tanpa sumber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berdasarkan div(J) = 0, tidak mungkin membuat garis arus yang hanya memancar radial seperti muatan titik tanpa menumpuk muatan di pusat; oleh karena itu simetri bola tidak menghasilkan keluarga kurva Amperian klasik. Latihan: Apakah simetri toroida memiliki padanan langsung di Hukum Gauss? Jawaban: Tidak lazim dipakai pada Hukum Gauss.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 6.C membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.4 (Bab 6.C, topik absennya simetri bola pada hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada absennya simetri bola pada hukum ampère.</p>
  </details>
  <details>
  <summary><h3>D. Peran Argumen Paritas dan Invariansi Cermin</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.D: meniadakan komponen B_s dan B_z pada kawat lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi peran argumen paritas dan invariansi cermin terhadap syarat simetri dan analogi hukum ampère terhadap hukum gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 6.D menyoroti meniadakan komponen B_s dan B_z pada kawat lurus, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan peran argumen paritas dan invariansi cermin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 6.D: cek simetri sebelum mengevaluasi meniadakan komponen B_s dan B_z pada kawat lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kawat tak hingga direfleksikan terhadap bidang tegak lurus sumbu z, arus tidak berubah tetapi komponen B_z akan berbalik tanda, sehingga B_z wajib nol; demikian pula uji divergensi B = 0 memaksa B_s = 0. Latihan: Komponen vektor B mana saja yang tersisa pada kawat lurus berarus di sumbu z? Jawaban: Hanya komponen azimut B_phi(s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 6.D merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.4 (Bab 6.D, topik peran argumen paritas dan invariansi cermin).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan peran argumen paritas dan invariansi cermin.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Keputusan Cepat: Ampère atau Biot-Savart</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.E: alur pemilihan metode berdasar simetri distribusi arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kriteria keputusan cepat: ampère atau biot-savart dalam pembahasan syarat simetri dan analogi hukum ampère terhadap hukum gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 6.E: alur pemilihan metode berdasar simetri distribusi arus beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun kriteria keputusan cepat: ampère atau biot-savart.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 6.E: pecah segmen kurva guna memperoleh alur pemilihan metode berdasar simetri distribusi arus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung B di pusat loop lingkaran: gunakan Biot-Savart (Buku 41). Menghitung B di dalam solenoida panjang atau di luar kawat lurus panjang: gunakan Hukum Ampère (Buku 42). Latihan: Metode mana yang paling tepat untuk menghitung B di sumbu segmen kawat sepanjang 5 cm? Jawaban: Biot-Savart (Buku 41), karena simetri translasi hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 6.E mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.4 (Bab 6.E, topik kriteria keputusan cepat: ampère atau biot-savart).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus kriteria keputusan cepat: ampère atau biot-savart bila simetri gagal terpenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kawat Lurus Panjang Berarus Uniform dan Profil Medan Radial</h2></summary>
<p><strong>Catatan:</strong> Menerapkan Hukum Ampère secara lengkap pada geometri paling mendasar: kawat silinder panjang berarus merata.</p>
  <details>
  <summary><h3>A. Medan di Luar Kawat Lurus Panjang (s &gt;= R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.A: penurunan B(s) = mu_0 I / (2pi s) dari loop lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis medan di luar kawat lurus panjang (s &gt;= r) untuk kawat lurus panjang berarus uniform dan profil medan radial.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 7.A: penurunan B(s) = mu_0 I / (2pi s) dari loop lingkaran ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala medan di luar kawat lurus panjang (s &gt;= r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 7.A: petakan geometri lalu terapkan penurunan B(s) = mu_0 I / (2pi s) dari loop lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat berarus I = 25 A pada jarak s = 0,05 m menghasilkan B = (4pi x 10^-7 x 25)/(2pi x 0,05) = 1,00e-4 T (1,0 G) melingkar sesuai aturan tangan kanan. Latihan: Pada jarak berapa dari kawat 25 A medan magnet turun menjadi 2,00e-5 T? Jawaban: s = 0,25 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 7.A mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 7.A, topik medan di luar kawat lurus panjang (s &gt;= r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada medan di luar kawat lurus panjang (s &gt;= r).</p>
  </details>
  <details>
  <summary><h3>B. Medan di Dalam Kawat Konduktor Uniform (s &lt; R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.B: penurunan pertumbuhan linear B(s) = mu_0 I s / (2pi R^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan medan di dalam kawat konduktor uniform (s &lt; r) sepanjang topik kawat lurus panjang berarus uniform dan profil medan radial.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 7.B ialah penurunan pertumbuhan linear B(s) = mu_0 I s / (2pi R^2) serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk medan di dalam kawat konduktor uniform (s &lt; r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 7.B: susun orientasi normal kemudian hitung penurunan pertumbuhan linear B(s) = mu_0 I s / (2pi R^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat tembaga radius R = 4,0 mm membawa I = 20 A merata; di s = 2,0 mm, I_enc = 5,0 A dan B = 5,00e-4 T, tepat setengah dari nilai maksimum di permukaan (1,00e-3 T). Latihan: Hitung medan di sumbu pusat kawat (s = 0). Jawaban: 0 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 7.B membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 7.B, topik medan di dalam kawat konduktor uniform (s &lt; r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan medan di dalam kawat konduktor uniform (s &lt; r).</p>
  </details>
  <details>
  <summary><h3>C. Kontinuitas dan Puncak Maksimum di Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.C: penyambungan B_in(R) = B_out(R) = mu_0 I / (2pi R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi kontinuitas dan puncak maksimum di permukaan terhadap kawat lurus panjang berarus uniform dan profil medan radial.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 7.C menyoroti penyambungan B_in(R) = B_out(R) = mu_0 I / (2pi R), disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan kontinuitas dan puncak maksimum di permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 7.C: cek simetri sebelum mengevaluasi penyambungan B_in(R) = B_out(R) = mu_0 I / (2pi R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kawat R = 2,5 mm berarus I = 15 A, nilai batas dalam dan batas luar sama-sama 1,20e-3 T; tidak ada loncatan karena tidak ada arus permukaan K di batas konduktor pejal. Latihan: Mengapa kemiringan kurva B(s) berubah tanda dari positif menjadi negatif di s = R? Jawaban: Karena di dalam I_enc tumbuh sebagai s^2 sedangkan di luar I_enc konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 7.C merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 7.C, topik kontinuitas dan puncak maksimum di permukaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus kontinuitas dan puncak maksimum di permukaan bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Grafik B(s) untuk Dua Diameter Kawat</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.D: analisis sensitivitas nilai puncak terhadap radius R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbandingan grafik b(s) untuk dua diameter kawat dalam pembahasan kawat lurus panjang berarus uniform dan profil medan radial.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 7.D: analisis sensitivitas nilai puncak terhadap radius R beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun perbandingan grafik b(s) untuk dua diameter kawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 7.D: pecah segmen kurva guna memperoleh analisis sensitivitas nilai puncak terhadap radius R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kawat masing-masing membawa 10 A: kawat tipis R = 1,0 mm mencapai puncak 2,00e-3 T, sedangkan kawat tebal R = 2,0 mm hanya 1,00e-3 T, tetapi di luar s &gt;= 2,0 mm kedua kurva berimpit sempurna. Latihan: Faktor berapa penurunan medan puncak jika diameter kawat dilipatgandakan? Jawaban: Turun menjadi setengahnya (faktor 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 7.D mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 7.D, topik perbandingan grafik b(s) untuk dua diameter kawat).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada perbandingan grafik b(s) untuk dua diameter kawat.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Validitas Pendekatan Kawat Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.E: perkiraan galat ujung untuk kawat berpanjang terbatas L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan kriteria validitas pendekatan kawat tak hingga pada sistem kawat lurus panjang berarus uniform dan profil medan radial.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 7.E mengulas perkiraan galat ujung untuk kawat berpanjang terbatas L dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada kriteria validitas pendekatan kawat tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 7.E: konversi meter lalu selesaikan perkiraan galat ujung untuk kawat berpanjang terbatas L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kawat panjang L = 2,0 m yang diamati di titik tengah pada jarak s = 0,05 m (L/2s = 20), faktor koreksi panjang berhingga adalah 20/sqrt(401) = 0,9988, galat sekitar 0,12%. Latihan: Berapa galat pendekatan tak hingga saat s = 0,5 m untuk kawat L = 2,0 m? Jawaban: L/2s = 2, faktor 2/sqrt(5) = 0,8944, galat sekitar 10,6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 7.E tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 7.E, topik kriteria validitas pendekatan kawat tak hingga).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam kriteria validitas pendekatan kawat tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kabel Koaksial, Pipa Berongga, dan Arus Non-Uniform Simetris</h2></summary>
<p><strong>Catatan:</strong> Memperluas simetri silinder ke sistem banyak daerah, rongga dalam, dan rapat arus bergantung jari-jari J(s).</p>
  <details>
  <summary><h3>A. Pipa Konduktor Berongga Dinding Tebal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.A: medan nol di rongga (s &lt; a) dan profil parsial di dalam dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan pipa konduktor berongga dinding tebal sepanjang topik kabel koaksial, pipa berongga, dan arus non-uniform simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 8.A ialah medan nol di rongga (s &lt; a) dan profil parsial di dalam dinding serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk pipa konduktor berongga dinding tebal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 8.A: susun orientasi normal kemudian hitung medan nol di rongga (s &lt; a) dan profil parsial di dalam dinding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipa berjari-jari dalam a = 10 mm dan luar b = 20 mm membawa arus I = 40 A merata; di s = 5 mm medan B = 0 T, sedangkan di s = 15 mm, fraksi luas = (15^2 - 10^2)/(20^2 - 10^2) = 125/300 = 0,4167 sehingga B = 2,222e-4 T. Latihan: Berapa medan di s = 40 mm (di luar pipa)? Jawaban: B = mu_0(40)/(2pi x 0,04) = 2,00e-4 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 8.A membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5; Griffiths (2024), Bab 5.3.3 (Bab 8.A, topik pipa konduktor berongga dinding tebal).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus pipa konduktor berongga dinding tebal bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Kabel Koaksial Ideal pada Empat Wilayah Radial</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.B: analisis I_enc untuk konduktor inti, dielektrik, selubung, dan ruang luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi kabel koaksial ideal pada empat wilayah radial terhadap kabel koaksial, pipa berongga, dan arus non-uniform simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 8.B menyoroti analisis I_enc untuk konduktor inti, dielektrik, selubung, dan ruang luar, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan kabel koaksial ideal pada empat wilayah radial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 8.B: cek simetri sebelum mengevaluasi analisis I_enc untuk konduktor inti, dielektrik, selubung, dan ruang luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koaksial dengan inti a = 1 mm, selubung dalam b = 4 mm, luar c = 5 mm membawa +I = 6 A di inti dan -I = -6 A di selubung; di s = 2 mm (celah) B = 6,00e-4 T, sedangkan di luar s = 10 mm, I_enc = 0 sehingga B = 0 T. Latihan: Mengapa kabel koaksial meminimalkan interferensi magnetik ke perangkat luar? Jawaban: Karena arus balik yang sama besar meniadakan arus tertaut neto di luar selubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 8.B merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5; Griffiths (2024), Bab 5.3.3 (Bab 8.B, topik kabel koaksial ideal pada empat wilayah radial).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada kabel koaksial ideal pada empat wilayah radial.</p>
  </details>
  <details>
  <summary><h3>C. Kabel Koaksial dengan Arus Selubung Tidak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.C: kasus arus bocor atau ground loop I_selubung != -I_inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kabel koaksial dengan arus selubung tidak seimbang dalam pembahasan kabel koaksial, pipa berongga, dan arus non-uniform simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 8.C: kasus arus bocor atau ground loop I_selubung != -I_inti beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun kabel koaksial dengan arus selubung tidak seimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 8.C: pecah segmen kurva guna memperoleh kasus arus bocor atau ground loop I_selubung != -I_inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika inti koaksial membawa +10 A dan selubung hanya membawa -7 A, di luar kabel (s = 0,05 m) terdapat arus tertaut sisa +3 A sehingga timbul medan bocor B = 1,20e-5 T. Latihan: Berapa kuat arus balik agar medan luar tepat nol? Jawaban: -10 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 8.C mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5; Griffiths (2024), Bab 5.3.3 (Bab 8.C, topik kabel koaksial dengan arus selubung tidak seimbang).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam kabel koaksial dengan arus selubung tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>D. Rapat Arus Non-Uniform Berfungsi Pangkat J(s)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.D: integrasi elemen cincin dS = 2pi s ds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan rapat arus non-uniform berfungsi pangkat j(s) pada sistem kabel koaksial, pipa berongga, dan arus non-uniform simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 8.D mengulas integrasi elemen cincin dS = 2pi s ds dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada rapat arus non-uniform berfungsi pangkat j(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 8.D: konversi meter lalu selesaikan integrasi elemen cincin dS = 2pi s ds.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat radius R = 5,0 mm memiliki J(s) = J_0 (s/R) dengan arus total I = 15 A; integrasi J_0 (s/R) 2pi s ds memberi I = 2pi J_0 R^2 / 3 sehingga I_enc(s) = I (s/R)^3. Di s = 2,5 mm, B = 1,50e-4 T. Latihan: Bagaimana ketergantungan radial B(s) di dalam kawat jika J(s) = k s^n? Jawaban: B(s) sebanding dengan s^(n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 8.D tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5; Griffiths (2024), Bab 5.3.3 (Bab 8.D, topik rapat arus non-uniform berfungsi pangkat j(s)).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada rapat arus non-uniform berfungsi pangkat j(s).</p>
  </details>
  <details>
  <summary><h3>E. Rongga Silinder Tak Sepusat via Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.E: superposisi rongga arus negatif -J di dalam silinder pejal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis rongga silinder tak sepusat via superposisi untuk kabel koaksial, pipa berongga, dan arus non-uniform simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 8.E: superposisi rongga arus negatif -J di dalam silinder pejal ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala rongga silinder tak sepusat via superposisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 8.E: petakan geometri lalu terapkan superposisi rongga arus negatif -J di dalam silinder pejal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah silinder pejal berarus merata J dilubangi rongga silinder tak sepusat dengan pergeseran vektor d; superposisi arus +J dan -J menghasilkan medan di dalam rongga yang seragam bernilai B = (mu_0 / 2) J x d. Latihan: Untuk J = 1,0e6 A/m^2 dan pergeseran d = 2,0 mm tegak lurus sumbu, hitung besar medan di rongga. Jawaban: B = 0,5 x 4pi x 10^-7 x 1e6 x 0,002 = 1,257e-3 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 8.E mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5; Griffiths (2024), Bab 5.3.3 (Bab 8.E, topik rongga silinder tak sepusat via superposisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan rongga silinder tak sepusat via superposisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Lembaran Arus Planar Tak Hingga dan Medan Seragam</h2></summary>
<p><strong>Catatan:</strong> Menganalisis simetri planar di mana besar medan magnet bersifat konstan dan tidak bergantung jarak dari lembaran.</p>
  <details>
  <summary><h3>A. Loop Amperian Persegi Panjang Menembus Lembaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.A: integral garis 2 B L = mu_0 K L memberi B = mu_0 K / 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi loop amperian persegi panjang menembus lembaran terhadap lembaran arus planar tak hingga dan medan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 9.A menyoroti integral garis 2 B L = mu_0 K L memberi B = mu_0 K / 2, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan loop amperian persegi panjang menembus lembaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 9.A: cek simetri sebelum mengevaluasi integral garis 2 B L = mu_0 K L memberi B = mu_0 K / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembaran arus tak hingga pada bidang xy membawa K = 400 A/m ke arah +x; menggunakan loop persegi panjang sepanjang L di bidang yz, diperoleh B = mu_0 (400)/2 = 2,513e-4 T berarah -y di atas (z &gt; 0) dan +y di bawah (z &lt; 0). Latihan: Apakah besar medan berkurang jika jarak pengamatan diperbesar dari 1 cm ke 10 cm? Jawaban: Tidak, besar medan tetap 2,513e-4 T untuk lembaran ideal tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 9.A merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 9.A, topik loop amperian persegi panjang menembus lembaran).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam loop amperian persegi panjang menembus lembaran.</p>
  </details>
  <details>
  <summary><h3>B. Arah Medan di Kedua Sisi Lembaran Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.B: penentuan arah antisimetris dengan aturan tangan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arah medan di kedua sisi lembaran arus dalam pembahasan lembaran arus planar tak hingga dan medan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 9.B: penentuan arah antisimetris dengan aturan tangan kanan beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun arah medan di kedua sisi lembaran arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 9.B: pecah segmen kurva guna memperoleh penentuan arah antisimetris dengan aturan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila arus permukaan K mengarah ke +x di bidang xy, di sisi z &gt; 0 jari kanan melingkar menuju -y, sedangkan di sisi z &lt; 0 mengarah ke +y sehingga loncatan medan delta B_y = -mu_0 K. Latihan: Hitung delta B jika K = 1000 A/m. Jawaban: 1,257e-3 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 9.B mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 9.B, topik arah medan di kedua sisi lembaran arus).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada arah medan di kedua sisi lembaran arus.</p>
  </details>
  <details>
  <summary><h3>C. Dua Lembaran Arus Sejajar Berlawanan Arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.C: penguatan di ruang antara dua pelat (B = mu_0 K) dan pembatalan di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan dua lembaran arus sejajar berlawanan arah pada sistem lembaran arus planar tak hingga dan medan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 9.C mengulas penguatan di ruang antara dua pelat (B = mu_0 K) dan pembatalan di luar dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada dua lembaran arus sejajar berlawanan arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 9.C: konversi meter lalu selesaikan penguatan di ruang antara dua pelat (B = mu_0 K) dan pembatalan di luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pelat sejajar terpisah 1,0 cm membawa K = +250 A/m dan -250 A/m; di ruang di antara kedua pelat kedua medan searah sehingga B = mu_0 (250) = 3,142e-4 T, sedangkan di kedua ruang luar B = 0 T. Latihan: Mengapa struktur ini mirip kapasitor pelat sejajar? Jawaban: Keduanya mengurung medan seragam di celah dalam dan meniadakan medan di luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 9.C tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 9.C, topik dua lembaran arus sejajar berlawanan arah).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan dua lembaran arus sejajar berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>D. Dua Lembaran Arus Sejajar Searah</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.D: pembatalan medan di celah tengah dan penguatan di ruang luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis dua lembaran arus sejajar searah untuk lembaran arus planar tak hingga dan medan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 9.D: pembatalan medan di celah tengah dan penguatan di ruang luar ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala dua lembaran arus sejajar searah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 9.D: petakan geometri lalu terapkan pembatalan medan di celah tengah dan penguatan di ruang luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kedua pelat membawa K = +250 A/m searah, medan di ruang tengah saling meniadakan (B = 0 T), sedangkan di luar kedua pelat medan seragam B = mu_0 K = 3,142e-4 T. Latihan: Berapa medan di tengah jika salah satu pelat diperbesar menjadi 400 A/m? Jawaban: B = mu_0(400 - 250)/2 = 9,425e-5 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 9.D mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 9.D, topik dua lembaran arus sejajar searah).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus dua lembaran arus sejajar searah bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Pelat Konduktor Berketebalan Terhingga 2d</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.E: transisi linear B(z) = mu_0 J z di dalam pelat dan konstan di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan pelat konduktor berketebalan terhingga 2d sepanjang topik lembaran arus planar tak hingga dan medan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 9.E ialah transisi linear B(z) = mu_0 J z di dalam pelat dan konstan di luar serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk pelat konduktor berketebalan terhingga 2d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 9.E: susun orientasi normal kemudian hitung transisi linear B(z) = mu_0 J z di dalam pelat dan konstan di luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelat tebal total 2d = 6,0 mm membawa rapat arus merata J = 1,0e5 A/m^2; di z = 0 medan B = 0 T, di z = 1,5 mm B = 1,885e-4 T, dan di luar (|z| &gt;= 3 mm) B konstan 3,770e-4 T. Latihan: Hitung K ekuivalen dari pelat tersebut. Jawaban: K = J (2d) = 1,0e5 x 0,006 = 600 A/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 9.E membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 9.E, topik pelat konduktor berketebalan terhingga 2d).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada pelat konduktor berketebalan terhingga 2d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Solenoida Ideal Tak Hingga: Medan Dalam, Luar, dan Pendekatan Ujung</h2></summary>
<p><strong>Catatan:</strong> Menghitung medan magnet seragam di dalam solenoida panjang beserta verifikasi mengapa medan luar mendekati nol.</p>
  <details>
  <summary><h3>A. Penurunan Medan Dalam Solenoida B = mu_0 n I</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.A: loop persegi panjang melintasi dinding lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami penurunan medan dalam solenoida b = mu_0 n i dalam pembahasan solenoida ideal tak hingga: medan dalam, luar, dan pendekatan ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 10.A: loop persegi panjang melintasi dinding lilitan beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun penurunan medan dalam solenoida b = mu_0 n i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 10.A: pecah segmen kurva guna memperoleh loop persegi panjang melintasi dinding lilitan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida ideal memiliki N = 800 lilitan pada panjang L = 0,40 m (n = 2000 lilitan/m) dan dialiri arus I = 2,5 A; medan dalam seragam bernilai B = 4pi x 10^-7 x 2000 x 2,5 = 6,283e-3 T (6,28 mT). Latihan: Berapa arus yang diperlukan untuk memperoleh B = 10 mT? Jawaban: I = 3,98 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 10.A mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 10.A, topik penurunan medan dalam solenoida b = mu_0 n i).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan penurunan medan dalam solenoida b = mu_0 n i.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Medan Luar Solenoida Ideal Bernilai Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.B: argumen simetri loop di luar dan limit r -&gt; tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan bukti medan luar solenoida ideal bernilai nol pada sistem solenoida ideal tak hingga: medan dalam, luar, dan pendekatan ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 10.B mengulas argumen simetri loop di luar dan limit r -&gt; tak hingga dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada bukti medan luar solenoida ideal bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 10.B: konversi meter lalu selesaikan argumen simetri loop di luar dan limit r -&gt; tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi panjang yang seluruhnya berada di luar solenoida menaut arus neto 0 A sehingga B_luar(s_1) = B_luar(s_2); karena B harus menuju 0 saat s mendekati tak hingga, maka B_luar = 0 T di seluruh ruang luar. Latihan: Mengapa pada solenoida nyata medan luar tidak tepat nol? Jawaban: Karena panjangnya berhingga dan lilitannya memiliki komponen sudut pitch heliks.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 10.B tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 10.B, topik bukti medan luar solenoida ideal bernilai nol).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus bukti medan luar solenoida ideal bernilai nol bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>C. Solenoida Multi-Lapis dan Kerapatan Lilitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.C: penjumlahan n_total = N_total / L pada kawat berlapis rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis solenoida multi-lapis dan kerapatan lilitan untuk solenoida ideal tak hingga: medan dalam, luar, dan pendekatan ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 10.C: penjumlahan n_total = N_total / L pada kawat berlapis rapat ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala solenoida multi-lapis dan kerapatan lilitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 10.C: petakan geometri lalu terapkan penjumlahan n_total = N_total / L pada kawat berlapis rapat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida 3 lapis dengan masing-masing 400 lilitan pada panjang 0,25 m memiliki n_total = 4800 lilitan/m; dengan I = 0,80 A diperoleh B = 4,825e-3 T. Latihan: Jika lapisan ketiga dililit berlawanan arah dengan arus sama, berapa n efektifnya? Jawaban: n_efektif = (400 + 400 - 400)/0,25 = 1600 lilitan/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 10.C mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 10.C, topik solenoida multi-lapis dan kerapatan lilitan).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada solenoida multi-lapis dan kerapatan lilitan.</p>
  </details>
  <details>
  <summary><h3>D. Efek Ujung Solenoida (Medan Tepi Setengah Pusat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.D: perbandingan kualitatif dan rumus koreksi solenoida berpanjang L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan efek ujung solenoida (medan tepi setengah pusat) sepanjang topik solenoida ideal tak hingga: medan dalam, luar, dan pendekatan ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 10.D ialah perbandingan kualitatif dan rumus koreksi solenoida berpanjang L serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk efek ujung solenoida (medan tepi setengah pusat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 10.D: susun orientasi normal kemudian hitung perbandingan kualitatif dan rumus koreksi solenoida berpanjang L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di pusat solenoida panjang L = 0,50 m dengan B_ideal = 8,00 mT, besar medan di titik tepat di bibir ujung solenoida turun menjadi sekitar setengahnya yaitu 4,00 mT karena garis medan mulai melebar. Latihan: Pada rasio L/D berapa ketidakseragaman di pusat turun di bawah 1%? Jawaban: Sekitar L/D &gt;= 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 10.D membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 10.D, topik efek ujung solenoida (medan tepi setengah pusat)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam efek ujung solenoida (medan tepi setengah pusat).</p>
  </details>
  <details>
  <summary><h3>E. Medan Azimut Residual Akibat Pitch Lilitan Heliks</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.E: pemodelan kawat solenoida sebagai arus aksial I tunggal di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi medan azimut residual akibat pitch lilitan heliks terhadap solenoida ideal tak hingga: medan dalam, luar, dan pendekatan ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 10.E menyoroti pemodelan kawat solenoida sebagai arus aksial I tunggal di luar, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan medan azimut residual akibat pitch lilitan heliks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 10.E: cek simetri sebelum mengevaluasi pemodelan kawat solenoida sebagai arus aksial I tunggal di luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida sepanjang 0,40 m membawa I = 3,0 A; selain medan aksial dalam, komponen maju ke sumbu menghasilkan arus neto aksial 3,0 A sehingga pada jarak luar s = 0,05 m muncul medan azimut residual 1,20e-5 T. Latihan: Bagaimana cara meniadakan medan azimut residual tersebut secara praktis? Jawaban: Melilitkan lapisan balik secara koaksial kembali ke ujung awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 10.E merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 10.E, topik medan azimut residual akibat pitch lilitan heliks).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada medan azimut residual akibat pitch lilitan heliks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Toroida Berpenampang Persegi dan Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Menganalisis solenoida melingkar tertutup yang mengurung medan magnet secara penuh tanpa efek ujung.</p>
  <details>
  <summary><h3>A. Penurunan Medan Dalam Toroida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.A: loop Amperian lingkaran sepusat sumbu toroida memberi mu_0 N I / (2pi s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan penurunan medan dalam toroida pada sistem toroida berpenampang persegi dan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 11.A mengulas loop Amperian lingkaran sepusat sumbu toroida memberi mu_0 N I / (2pi s) dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada penurunan medan dalam toroida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 11.A: konversi meter lalu selesaikan loop Amperian lingkaran sepusat sumbu toroida memberi mu_0 N I / (2pi s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toroida N = 600 lilitan, jari-jari dalam a = 0,08 m, luar b = 0,12 m, dialiri I = 1,5 A; pada s = 0,10 m (tengah), B = (4pi x 10^-7 x 600 x 1,5)/(2pi x 0,10) = 1,800e-3 T. Latihan: Mengapa medan magnet tidak seragam secara radial di dalam toroida? Jawaban: Karena jarak keliling 2pi s lebih pendek di sisi dalam daripada di sisi luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 11.A tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 11.A, topik penurunan medan dalam toroida).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada penurunan medan dalam toroida.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Variasi Medan Jari-Jari Dalam dan Luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.B: perbandingan B_max / B_min = b / a dan syarat toroida tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis rasio variasi medan jari-jari dalam dan luar untuk toroida berpenampang persegi dan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 11.B: perbandingan B_max / B_min = b / a dan syarat toroida tipis ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala rasio variasi medan jari-jari dalam dan luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 11.B: petakan geometri lalu terapkan perbandingan B_max / B_min = b / a dan syarat toroida tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk toroida a = 0,08 m dan b = 0,12 m, B_max = 2,250e-3 T (di sisi dalam) dan B_min = 1,500e-3 T (di sisi luar), rasio B_max/B_min = 1,50. Latihan: Jika a = 0,19 m dan b = 0,21 m, berapa persen deviasi dari nilai rata-rata? Jawaban: Sekitar +/- 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 11.B mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 11.B, topik rasio variasi medan jari-jari dalam dan luar).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam rasio variasi medan jari-jari dalam dan luar.</p>
  </details>
  <details>
  <summary><h3>C. Medan di Luar dan Lubang Tengah Toroida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.C: verifikasi I_enc = 0 pada loop s &lt; a dan s &gt; b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan medan di luar dan lubang tengah toroida sepanjang topik toroida berpenampang persegi dan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 11.C ialah verifikasi I_enc = 0 pada loop s &lt; a dan s &gt; b serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk medan di luar dan lubang tengah toroida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 11.C: susun orientasi normal kemudian hitung verifikasi I_enc = 0 pada loop s &lt; a dan s &gt; b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di lubang tengah (s &lt; 0,08 m) tidak ada lilitan tertaut (I_enc = 0) sehingga B = 0 T; di luar toroida (s &gt; 0,12 m) arus masuk dan keluar saling meniadakan sehingga I_enc = 0 dan B = 0 T. Latihan: Mengapa pada toroida nyata terdapat sedikit medan luar kecil? Jawaban: Karena lilitan membentuk satu loop besar melingkar searah keliling toroida.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 11.C membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 11.C, topik medan di luar dan lubang tengah toroida).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada medan di luar dan lubang tengah toroida.</p>
  </details>
  <details>
  <summary><h3>D. Fluks Magnetik pada Toroida Penampang Persegi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.D: integrasi fluks Phi_B = (mu_0 N I h / 2pi) ln(b/a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi fluks magnetik pada toroida penampang persegi terhadap toroida berpenampang persegi dan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 11.D menyoroti integrasi fluks Phi_B = (mu_0 N I h / 2pi) ln(b/a), disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan fluks magnetik pada toroida penampang persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 11.D: cek simetri sebelum mengevaluasi integrasi fluks Phi_B = (mu_0 N I h / 2pi) ln(b/a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toroida tinggi h = 0,04 m, a = 0,08 m, b = 0,12 m, N = 600, I = 1,5 A memiliki fluks tiap lilitan Phi_B = (4pi x 10^-7 x 600 x 1,5 x 0,04)/(2pi) ln(1,5) = 2,919e-6 Wb. Latihan: Hitung fluks tautan total N Phi_B. Jawaban: 1,752e-3 Wb.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 11.D merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 11.D, topik fluks magnetik pada toroida penampang persegi).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan fluks magnetik pada toroida penampang persegi.</p>
  </details>
  <details>
  <summary><h3>E. Toroida Penampang Lingkaran dan Perbandingan Desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.E: pendekatan jari-jari rata-rata versus integrasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami toroida penampang lingkaran dan perbandingan desain dalam pembahasan toroida berpenampang persegi dan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 11.E: pendekatan jari-jari rata-rata versus integrasi penuh beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun toroida penampang lingkaran dan perbandingan desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 11.E: pecah segmen kurva guna memperoleh pendekatan jari-jari rata-rata versus integrasi penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penampang lingkaran jari-jari r_0 = 0,01 m pada jari-jari toroida R_0 = 0,10 m, pendekatan B(R_0) x pi r_0^2 berbeda kurang dari 0,3% dibandingkan integral analitik eksak. Latihan: Keunggulan utama toroida dibandingkan solenoida lurus untuk aplikasi elektronik daya? Jawaban: Kebocoran medan magnet ke komponen sekitar jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 11.E mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 11.E, topik toroida penampang lingkaran dan perbandingan desain).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus toroida penampang lingkaran dan perbandingan desain bila simetri gagal terpenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Superposisi Magnetostatik untuk Gabungan Geometri Simetris</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan solusi analitik tunggal dari Bab 7-11 untuk menangani konfigurasi rekayasa yang kompleks.</p>
  <details>
  <summary><h3>A. Kawat Lurus di Dalam Sumbu Solenoida Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.A: penjumlahan ortogonal B_z dan B_phi membentuk lintasan heliks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis kawat lurus di dalam sumbu solenoida panjang untuk superposisi magnetostatik untuk gabungan geometri simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 12.A: penjumlahan ortogonal B_z dan B_phi membentuk lintasan heliks ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala kawat lurus di dalam sumbu solenoida panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 12.A: petakan geometri lalu terapkan penjumlahan ortogonal B_z dan B_phi membentuk lintasan heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida menghasilkan B_z = 3,00e-4 T dan kawat aksial menghasilkan B_phi = 4,00e-4 T pada jarak s = 1,0 cm; karena saling tegak lurus, besar total |B| = 5,00e-4 T dengan sudut kemiringan arctan(4/3) = 53,1 derajat. Latihan: Apa bentuk garis medan magnet gabungan tersebut? Jawaban: Lintasan heliks yang melingkari sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 12.A mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 12.A, topik kawat lurus di dalam sumbu solenoida panjang).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada kawat lurus di dalam sumbu solenoida panjang.</p>
  </details>
  <details>
  <summary><h3>B. Dua Lembaran Arus Tegak Lurus Berpotongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.B: evaluasi medan pada empat kuadran bidang perpotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan dua lembaran arus tegak lurus berpotongan sepanjang topik superposisi magnetostatik untuk gabungan geometri simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 12.B ialah evaluasi medan pada empat kuadran bidang perpotongan serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk dua lembaran arus tegak lurus berpotongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 12.B: susun orientasi normal kemudian hitung evaluasi medan pada empat kuadran bidang perpotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembaran 1 di bidang xz (K_1 = 200 A/m ke +z) dan Lembaran 2 di bidang yz (K_2 = 200 A/m ke +z) masing-masing memberi 1,257e-4 T; di kuadran I vektornya membentuk sudut 90 derajat sehingga besar resultan = 1,777e-4 T. Latihan: Di kuadran mana komponen y saling meniadakan? Jawaban: Tergantung orientasi tanda K_1 dan K_2, karena tiap lembaran mengubah tanda saat melintasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 12.B membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 12.B, topik dua lembaran arus tegak lurus berpotongan).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan dua lembaran arus tegak lurus berpotongan.</p>
  </details>
  <details>
  <summary><h3>C. Solenoida Bersarang Searah dan Berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.C: dekomposisi wilayah dalam, celah antara, dan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi solenoida bersarang searah dan berlawanan terhadap superposisi magnetostatik untuk gabungan geometri simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 12.C menyoroti dekomposisi wilayah dalam, celah antara, dan luar, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan solenoida bersarang searah dan berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 12.C: cek simetri sebelum mengevaluasi dekomposisi wilayah dalam, celah antara, dan luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida dalam (n_1 = 1000 /m, I_1 = 2 A) dan luar (n_2 = 500 /m, I_2 = -2 A); di dalam terdalam B = mu_0(2000 - 1000) = 1,257e-3 T, di celah antara B = -1,257e-3 T, dan di luar B = 0 T. Latihan: Berapa I_2 agar medan di wilayah terdalam menjadi nol? Jawaban: I_2 = -4,0 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 12.C merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 12.C, topik solenoida bersarang searah dan berlawanan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus solenoida bersarang searah dan berlawanan bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>D. Kawat Lurus di Dekat Lembaran Arus Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.D: penentuan garis tempat medan total bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kawat lurus di dekat lembaran arus tak hingga dalam pembahasan superposisi magnetostatik untuk gabungan geometri simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 12.D: penentuan garis tempat medan total bernilai nol beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun kawat lurus di dekat lembaran arus tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 12.D: pecah segmen kurva guna memperoleh penentuan garis tempat medan total bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembaran K = 300 A/m menghasilkan medan seragam B_p = 1,885e-4 T; kawat paralel berarus I = 15 A membatalkan medan tersebut pada sisi yang berlawanan pada jarak s = I / (pi K) = 0,0159 m (1,59 cm). Latihan: Mengapa titik nol tidak muncul di kedua sisi lembaran? Jawaban: Karena medan lembaran berbalik arah saat menyeberang, sedangkan arah medan kawat tetap pada sisi sejajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 12.D mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 12.D, topik kawat lurus di dekat lembaran arus tak hingga).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada kawat lurus di dekat lembaran arus tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Linearitas dan Batas Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.E: syarat media linear tanpa saturasi feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan prinsip linearitas dan batas superposisi pada sistem superposisi magnetostatik untuk gabungan geometri simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 12.E mengulas syarat media linear tanpa saturasi feromagnetik dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada prinsip linearitas dan batas superposisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 12.E: konversi meter lalu selesaikan syarat media linear tanpa saturasi feromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam ruang hampa atau media paramagnetik lemah, B(I_1 + I_2) = B(I_1) + B(I_2) berlaku eksak; namun pada inti besi jenuh, menggandakan arus tidak lagi menggandakan medan B. Latihan: Sebutkan alasan utama mengapa Hukum Ampère tetap linear di vakum. Jawaban: Persamaan nabla x B = mu_0 J adalah persamaan diferensial linear terhadap B dan J.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 12.E tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Sadiku (2018), Bab 7.5 (Bab 12.E, topik prinsip linearitas dan batas superposisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam prinsip linearitas dan batas superposisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kondisi Batas Komponen Tangensial dan Normal Medan B</h2></summary>
<p><strong>Catatan:</strong> Menurunkan aturan sambungan medan magnet saat melintasi antarmuka arus permukaan K.</p>
  <details>
  <summary><h3>A. Kontinuitas Komponen Normal B_perp</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.A: penerapan kotak pil Gauss pada div B = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan kontinuitas komponen normal b_perp sepanjang topik kondisi batas komponen tangensial dan normal medan b.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 13.A ialah penerapan kotak pil Gauss pada div B = 0 serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk kontinuitas komponen normal b_perp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 13.A: susun orientasi normal kemudian hitung penerapan kotak pil Gauss pada div B = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika medan magnet menembus batas pelat dengan komponen normal B_1n = 0,35 T, maka tepat di sisi seberang komponen normal wajib tetap B_2n = 0,35 T tanpa loncatan. Latihan: Apakah keberadaan arus permukaan K mengubah kontinuitas komponen normal B? Jawaban: Tidak, karena tidak ada monopol magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 13.A membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 13.A, topik kontinuitas komponen normal b_perp).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus kontinuitas komponen normal b_perp bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Diskontinuitas Komponen Tangensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.B: loop Amperian tipis memberi B_atas - B_bawah = mu_0 K x n_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi diskontinuitas komponen tangensial terhadap kondisi batas komponen tangensial dan normal medan b.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 13.B menyoroti loop Amperian tipis memberi B_atas - B_bawah = mu_0 K x n_hat, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan diskontinuitas komponen tangensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 13.B: cek simetri sebelum mengevaluasi loop Amperian tipis memberi B_atas - B_bawah = mu_0 K x n_hat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di atas lembaran arus K = (0, 500, 0) A/m dengan normal n_hat = z_hat, loncatan vektor medan adalah mu_0 (K x n_hat) = (6,283e-4, 0, 0) T. Latihan: Komponen medan mana yang tidak mengalami perubahan saat melintasi K? Jawaban: Komponen sejajar arah K dan komponen normal terhadap permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 13.B merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 13.B, topik diskontinuitas komponen tangensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada diskontinuitas komponen tangensial.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kondisi Batas pada Dinding Solenoida Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.C: verifikasi B_dalam - B_luar = mu_0 n I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami uji kondisi batas pada dinding solenoida ideal dalam pembahasan kondisi batas komponen tangensial dan normal medan b.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 13.C: verifikasi B_dalam - B_luar = mu_0 n I beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun uji kondisi batas pada dinding solenoida ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 13.C: pecah segmen kurva guna memperoleh verifikasi B_dalam - B_luar = mu_0 n I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida n = 1500 /m dan I = 4,0 A, rapat arus permukaan ekuivalen K = n I = 6000 A/m; selisih medan tangensial mu_0 K = 7,540e-3 T tepat sama dengan B_dalam - 0. Latihan: Jika solenoida berinti udara ditempatkan pada sudut miring, apakah kondisi batas tetap berlaku? Jawaban: Ya, dievaluasi dalam kerangka normal dan tangensial dinding lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 13.C mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 13.C, topik uji kondisi batas pada dinding solenoida ideal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam uji kondisi batas pada dinding solenoida ideal.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Batas pada Permukaan Kawat Pejal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.D: penjelasan mengapa B_in(R) = B_out(R) saat K = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan kondisi batas pada permukaan kawat pejal pada sistem kondisi batas komponen tangensial dan normal medan b.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 13.D mengulas penjelasan mengapa B_in(R) = B_out(R) saat K = 0 dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada kondisi batas pada permukaan kawat pejal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 13.D: konversi meter lalu selesaikan penjelasan mengapa B_in(R) = B_out(R) saat K = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kawat pejal tembaga dengan arus volume terbatas J, tidak terdapat arus permukaan K (K = 0), sehingga kedua komponen B_n dan B_t wajib kontinu di s = R. Latihan: Kapan suatu konduktor dapat dimodelkan memiliki K tak nol? Jawaban: Pada arus berfrekuensi sangat tinggi di mana ketebalan kulit jauh lebih kecil dari jari-jari kawat.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 13.D tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 13.D, topik kondisi batas pada permukaan kawat pejal).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada kondisi batas pada permukaan kawat pejal.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi Medan Total di Sebelah Batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.E: perhitungan sudut pembiasan garis medan di permukaan berarus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis rekonstruksi medan total di sebelah batas untuk kondisi batas komponen tangensial dan normal medan b.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 13.E: perhitungan sudut pembiasan garis medan di permukaan berarus ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala rekonstruksi medan total di sebelah batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 13.E: petakan geometri lalu terapkan perhitungan sudut pembiasan garis medan di permukaan berarus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika B_bawah = (0,2, 0,3, 0,5) mT dan mu_0 K x n_hat = (0,4, 0, 0) mT, maka B_atas = (0,6, 0,3, 0,5) mT; besar medan berubah dari 0,616 mT menjadi 0,837 mT. Latihan: Apakah arah komponen tangensial selalu tetap saat ada K? Jawaban: Tidak, sudut azimut tangensial dapat berputar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 13.E mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 13.E, topik rekonstruksi medan total di sebelah batas).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan rekonstruksi medan total di sebelah batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengukuran Medan Magnet, Probe Hall, dan Verifikasi Hukum Ampère</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori magnetostatika dengan instrumentasi laboratorium untuk menguji B(s) dan I_enc.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Sensor Efek Hall</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.A: tegangan Hall V_H = I B / (n q t) untuk mengukur B lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi prinsip kerja sensor efek hall terhadap pengukuran medan magnet, probe hall, dan verifikasi hukum ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 14.A menyoroti tegangan Hall V_H = I B / (n q t) untuk mengukur B lokal, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan prinsip kerja sensor efek hall.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 14.A: cek simetri sebelum mengevaluasi tegangan Hall V_H = I B / (n q t) untuk mengukur B lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Probe Hall semikonduktor tebal t = 0,20 mm, I = 10 mA, n = 1,0e22 m^-3 dalam medan B = 0,15 T menghasilkan tegangan Hall V_H = (0,01 x 0,15)/(1e22 x 1,6e-19 x 0,0002) = 4,69 mV. Latihan: Mengapa arah bidang probe harus tegak lurus garis medan saat pengukuran? Jawaban: Agar fluks efektif dan tegangan Hall mencapai nilai maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 14.A merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.2; Purcell dan Morin (2013), Bab 6.1 (Bab 14.A, topik prinsip kerja sensor efek hall).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam prinsip kerja sensor efek hall.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Clamp Meter Berbasis Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.B: pengukuran sirkulasi tertutup langsung di sekitar kabel berarus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip clamp meter berbasis hukum ampère dalam pembahasan pengukuran medan magnet, probe hall, dan verifikasi hukum ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 14.B: pengukuran sirkulasi tertutup langsung di sekitar kabel berarus beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun prinsip clamp meter berbasis hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 14.B: pecah segmen kurva guna memperoleh pengukuran sirkulasi tertutup langsung di sekitar kabel berarus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tang ampere mengapit dua kabel yang membawa +8 A (fasa) dan -8 A (netral) secara bersamaan; karena I_enc = 0, pembacaan meter menjadi 0 A. Latihan: Bagaimana cara mengukur arus beban 8 A dengan tang ampere yang benar? Jawaban: Mengapit hanya satu konduktor (fasa atau netral saja).</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 14.B mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.2; Purcell dan Morin (2013), Bab 6.1 (Bab 14.B, topik prinsip clamp meter berbasis hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada prinsip clamp meter berbasis hukum ampère.</p>
  </details>
  <details>
  <summary><h3>C. Kumparan Rogowski untuk Pengukuran Arus Besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.C: prinsip toroida fleksibel tanpa inti feromagnetik jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan kumparan rogowski untuk pengukuran arus besar pada sistem pengukuran medan magnet, probe hall, dan verifikasi hukum ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 14.C mengulas prinsip toroida fleksibel tanpa inti feromagnetik jenuh dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada kumparan rogowski untuk pengukuran arus besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 14.C: konversi meter lalu selesaikan prinsip toroida fleksibel tanpa inti feromagnetik jenuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan Rogowski melingkari rel arus 2000 A; karena kerapatan lilitan seragam di sepanjang lintasan tertutup, sinyal proporsional terhadap I_enc dan tidak sensitif terhadap posisi kabel di dalam loop. Latihan: Mengapa bentuk melingkar yang benar-benar tertutup penting pada kumparan Rogowski? Jawaban: Agar aproksimasi integral tertutup Hukum Ampère tidak bocor.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 14.C tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.2; Purcell dan Morin (2013), Bab 6.1 (Bab 14.C, topik kumparan rogowski untuk pengukuran arus besar).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan kumparan rogowski untuk pengukuran arus besar.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Eksperimental Profil 1/s</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.D: regresi linear log(B) terhadap log(s) dengan kemiringan -1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis verifikasi eksperimental profil 1/s untuk pengukuran medan magnet, probe hall, dan verifikasi hukum ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 14.D: regresi linear log(B) terhadap log(s) dengan kemiringan -1 ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala verifikasi eksperimental profil 1/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 14.D: petakan geometri lalu terapkan regresi linear log(B) terhadap log(s) dengan kemiringan -1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data lab pada jarak s = 2, 4, 8 cm memberi B = 1,00, 0,51, 0,25 G; plot log-log menghasilkan gradien -0,998, memvalidasi prediksi Hukum Ampère dalam batas ketidakpastian alat 2%. Latihan: Apa sumber galat sistematis terbesar saat mengukur dekat kabel? Jawaban: Ketidakpastian posisi pusat sensor relatif terhadap sumbu kawat dan medan magnet Bumi latar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 14.D mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.2; Purcell dan Morin (2013), Bab 6.1 (Bab 14.D, topik verifikasi eksperimental profil 1/s).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus verifikasi eksperimental profil 1/s bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Medan Latar Bumi dan Pengukuran Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.E: pengurangan baseline B_0 sebelum arus diaktifkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan kalibrasi medan latar bumi dan pengukuran diferensial sepanjang topik pengukuran medan magnet, probe hall, dan verifikasi hukum ampère.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 14.E ialah pengurangan baseline B_0 sebelum arus diaktifkan serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk kalibrasi medan latar bumi dan pengukuran diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 14.E: susun orientasi normal kemudian hitung pengurangan baseline B_0 sebelum arus diaktifkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum arus dinyalakan, probe membaca B_latar = 42 uT; saat arus 12 A mengalir, pembacaan menjadi 122 uT (searah), sehingga medan murni kawat adalah 80 uT. Latihan: Mengapa membalik arah arus (+I lalu -I) meningkatkan akurasi eksperimen? Jawaban: Karena B_latar saling terhapus saat mengambil setengah selisih (B+ - B-)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 14.E membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.2; Purcell dan Morin (2013), Bab 6.1 (Bab 14.E, topik kalibrasi medan latar bumi dan pengukuran diferensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada kalibrasi medan latar bumi dan pengukuran diferensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Pemilihan Loop Amperian dan Tanda Arus</h2></summary>
<p><strong>Catatan:</strong> Mengaudit kekeliruan konseptual yang paling sering muncul dalam pemecahan soal dan laporan praktikum.</p>
  <details>
  <summary><h3>A. Salah Mengartikan Sirkulasi Nol sebagai Medan Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.A: membedakan int_C B . dl = 0 dari kondisi B = 0 titik demi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami salah mengartikan sirkulasi nol sebagai medan nol dalam pembahasan kesalahan umum dalam pemilihan loop amperian dan tanda arus.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 15.A: membedakan int_C B . dl = 0 dari kondisi B = 0 titik demi titik beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun salah mengartikan sirkulasi nol sebagai medan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 15.A: pecah segmen kurva guna memperoleh membedakan int_C B . dl = 0 dari kondisi B = 0 titik demi titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah persegi yang tidak melingkupi kawat lurus 10 A memiliki I_enc = 0 sehingga int_C B . dl = 0, namun nilai medan B di sisi terdekat kawat tetap besar (misalnya 2,0e-4 T). Latihan: Kapan I_enc = 0 menjamin B = 0 di setiap titik loop? Jawaban: Hanya jika simetri menjamin B konstan di seluruh loop.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 15.A mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 15.A, topik salah mengartikan sirkulasi nol sebagai medan nol).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan salah mengartikan sirkulasi nol sebagai medan nol.</p>
  </details>
  <details>
  <summary><h3>B. Loop Lingkaran pada Kawat Segmen Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.B: menunjukkan gagalnya asumsi B konstan dan ketiadaan komponen aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan loop lingkaran pada kawat segmen berhingga pada sistem kesalahan umum dalam pemilihan loop amperian dan tanda arus.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 15.B mengulas menunjukkan gagalnya asumsi B konstan dan ketiadaan komponen aksial dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada loop lingkaran pada kawat segmen berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 15.B: konversi meter lalu selesaikan menunjukkan gagalnya asumsi B konstan dan ketiadaan komponen aksial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kawat pendek L = 0,10 m berarus 5 A, di jarak s = 0,10 m integral garis B . dl tetap bernilai mu_0 I_enc jika loop diperbesar melewati kawat, tetapi kontribusi ujung merusak keseragaman medan. Latihan: Mengapa I_enc tidak berlaku untuk segmen kawat terputus? Jawaban: Arus terputus melanggar div(J) = 0; muatan menumpuk di ujung segmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 15.B tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 15.B, topik loop lingkaran pada kawat segmen berhingga).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus loop lingkaran pada kawat segmen berhingga bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Arus Balik pada Konduktor Multi-Inti</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.C: kesalahan menghitung I_enc pada koaksial dan kabel daya terpilin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis mengabaikan arus balik pada konduktor multi-inti untuk kesalahan umum dalam pemilihan loop amperian dan tanda arus.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 15.C: kesalahan menghitung I_enc pada koaksial dan kabel daya terpilin ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala mengabaikan arus balik pada konduktor multi-inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 15.C: petakan geometri lalu terapkan kesalahan menghitung I_enc pada koaksial dan kabel daya terpilin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kabel paralel berjarak 2 mm masing-masing membawa +10 A dan -10 A, siswa yang hanya menghitung +10 A memprediksi B terlalu besar jauh dari kabel; nilai I_enc yang benar adalah 0 A. Latihan: Sebutkan ciri utama medan kabel pasangan terpilin jauh dari kabel. Jawaban: Medan meluruh lebih cepat dari 1/s (skala dipol 1/s^2 atau lebih cepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 15.C mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 15.C, topik mengabaikan arus balik pada konduktor multi-inti).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada mengabaikan arus balik pada konduktor multi-inti.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Radius Integrasi pada Arus Non-Uniform</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.D: kekeliruan mengganti J(s) dengan J_rata-rata di s &lt; R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan kesalahan radius integrasi pada arus non-uniform sepanjang topik kesalahan umum dalam pemilihan loop amperian dan tanda arus.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 15.D ialah kekeliruan mengganti J(s) dengan J_rata-rata di s &lt; R serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk kesalahan radius integrasi pada arus non-uniform.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 15.D: susun orientasi normal kemudian hitung kekeliruan mengganti J(s) dengan J_rata-rata di s &lt; R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kawat J(s) = k s, menggunakan I_enc = I(s/R)^2 menghasilkan kesalahan faktor (R/s); pada s = 0,5 R kesalahan mencapai 100% lebih tinggi dari nilai eksak I(s/R)^3. Latihan: Apa langkah pencegahan utama sebelum menghitung I_enc? Jawaban: Selalu tulis ulang integral J(s') 2pi s' ds' dari 0 sampai s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 15.D membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 15.D, topik kesalahan radius integrasi pada arus non-uniform).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam kesalahan radius integrasi pada arus non-uniform.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Arus di Luar Loop pada Titik Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.E: memahami bahwa B lokal dipengaruhi semua arus sementara sirkulasinya hanya I_enc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi mengabaikan arus di luar loop pada titik lokal terhadap kesalahan umum dalam pemilihan loop amperian dan tanda arus.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 15.E menyoroti memahami bahwa B lokal dipengaruhi semua arus sementara sirkulasinya hanya I_enc, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan mengabaikan arus di luar loop pada titik lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 15.E: cek simetri sebelum mengevaluasi memahami bahwa B lokal dipengaruhi semua arus sementara sirkulasinya hanya I_enc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah kawat kedua membawa 50 A diletakkan 1 cm di dekat loop kawat pertama 5 A, nilai B di sisi loop yang berdekatan meningkat drastis, meski integral tertutup B . dl tetap 6,283e-6 T m. Latihan: Apakah B dapat ditarik keluar dari integral garis saat kawat kedua hadir? Jawaban: Tidak, karena simetri aksial telah rusak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 15.E merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.3.3; Purcell dan Morin (2013), Bab 6.3 (Bab 15.E, topik mengabaikan arus di luar loop pada titik lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada mengabaikan arus di luar loop pada titik lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Batas Keabsahan: Arus Tak Simetris dan Arus Tak Tunak</h2></summary>
<p><strong>Catatan:</strong> Menegaskan garis demarkasi di mana Hukum Ampère magnetostatik tidak lagi memadai tanpa modifikasi Maxwell.</p>
  <details>
  <summary><h3>A. Arus Tak Simetris: Sah namun Tidak Praktis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.A: membedakan keabsahan fisis persamaan dari kelayakan komputasi analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan arus tak simetris: sah namun tidak praktis pada sistem batas keabsahan: arus tak simetris dan arus tak tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 16.A mengulas membedakan keabsahan fisis persamaan dari kelayakan komputasi analitik dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada arus tak simetris: sah namun tidak praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 16.A: konversi meter lalu selesaikan membedakan keabsahan fisis persamaan dari kelayakan komputasi analitik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop arus berbentuk segitiga sama sisi tetap mematuhi int_C B . dl = mu_0 I_enc secara eksak, namun karena B(r) berubah arah dan besar sepanjang loop, nilai B tidak dapat diselesaikan langsung tanpa Biot-Savart atau simulasi numerik. Latihan: Bagaimana cara menyelesaikan medan untuk geometri tak simetris? Jawaban: Gunakan integrasi numerik hukum Biot-Savart (Buku 41) atau metode elemen hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 16.A tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1 dan 6.1; Griffiths (2024), Bab 7.3.2 (Bab 16.A, topik arus tak simetris: sah namun tidak praktis).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada arus tak simetris: sah namun tidak praktis.</p>
  </details>
  <details>
  <summary><h3>B. Paradoks Kapasitor yang Sedang Diisi Muatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.B: ketidakonsistenan pemilihan permukaan datar vs permukaan kantong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis paradoks kapasitor yang sedang diisi muatan untuk batas keabsahan: arus tak simetris dan arus tak tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 16.B: ketidakonsistenan pemilihan permukaan datar vs permukaan kantong ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala paradoks kapasitor yang sedang diisi muatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 16.B: petakan geometri lalu terapkan ketidakonsistenan pemilihan permukaan datar vs permukaan kantong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel pengisi kapasitor membawa arus konduksi I = 2,0 A; permukaan datar menembus kabel memberi I_enc = 2,0 A, tetapi permukaan kantong yang melintas di celah pelat kapasitor tidak menembus arus konduksi (I_enc = 0), menghasilkan kontradiksi nyata. Latihan: Besaran apa yang hilang dalam celah kapasitor pada persamaan magnetostatik? Jawaban: Laju perubahan fluks medan listrik (arus perpindahan Maxwell).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 16.B mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1 dan 6.1; Griffiths (2024), Bab 7.3.2 (Bab 16.B, topik paradoks kapasitor yang sedang diisi muatan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam paradoks kapasitor yang sedang diisi muatan.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kuasi-Statik dan Panjang Gelombang Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.C: perbandingan ukuran rangkaian D terhadap panjang gelombang lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan batas kuasi-statik dan panjang gelombang radiasi sepanjang topik batas keabsahan: arus tak simetris dan arus tak tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 16.C ialah perbandingan ukuran rangkaian D terhadap panjang gelombang lambda serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk batas kuasi-statik dan panjang gelombang radiasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 16.C: susun orientasi normal kemudian hitung perbandingan ukuran rangkaian D terhadap panjang gelombang lambda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi listrik rumah tangga f = 50 Hz, lambda = 6.000 km; kumparan 0,1 m memenuhi D/lambda = 1,7e-8 sehingga pendekatan tunak sangat akurat; pada 1 GHz (lambda = 0,3 m), pendekatan statik gagal total. Latihan: Kapan hukum magnetostatik aman dipakai untuk sinyal berubah lambat? Jawaban: Ketika ukuran fisik alat jauh lebih kecil dari panjang gelombang elektromagnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 16.C membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1 dan 6.1; Griffiths (2024), Bab 7.3.2 (Bab 16.C, topik batas kuasi-statik dan panjang gelombang radiasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada batas kuasi-statik dan panjang gelombang radiasi.</p>
  </details>
  <details>
  <summary><h3>D. Solenoida Berarus DC vs AC Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.D: induksi medan listrik Faraday yang melengkapi gambaran dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi solenoida berarus dc vs ac frekuensi tinggi terhadap batas keabsahan: arus tak simetris dan arus tak tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 16.D menyoroti induksi medan listrik Faraday yang melengkapi gambaran dinamik, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan solenoida berarus dc vs ac frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 16.D: cek simetri sebelum mengevaluasi induksi medan listrik Faraday yang melengkapi gambaran dinamik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida arus AC, perubahan B menginduksi medan listrik E sesuai hukum Faraday sehingga energi mengalir sebagai gelombang dan bukan sekadar energi statik murni. Latihan: Buku manakah yang mengambil alih pembahasan fenomena ini? Jawaban: Buku 44 (Induksi Faraday dan Hukum Lenz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 16.D merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1 dan 6.1; Griffiths (2024), Bab 7.3.2 (Bab 16.D, topik solenoida berarus dc vs ac frekuensi tinggi).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan solenoida berarus dc vs ac frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Batas Model Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.E: empat pertanyaan validasi sebelum menerbitkan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami daftar periksa validasi batas model rekayasa dalam pembahasan batas keabsahan: arus tak simetris dan arus tak tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 16.E: empat pertanyaan validasi sebelum menerbitkan perhitungan beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun daftar periksa validasi batas model rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 16.E: pecah segmen kurva guna memperoleh empat pertanyaan validasi sebelum menerbitkan perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daftar periksa: (1) apakah arus konstan atau berfrekuensi sangat rendah? (2) apakah div J = 0? (3) apakah media linear tanpa saturasi magnetik? (4) apakah efek ujung L/D dapat diabaikan? Latihan: Jika salah satu jawaban adalah tidak, apa tindakan insinyur yang benar? Jawaban: Menerapkan koreksi berhingga, menambahkan arus perpindahan, atau menggunakan perangkat lunak numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 16.E mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.1 dan 6.1; Griffiths (2024), Bab 7.3.2 (Bab 16.E, topik daftar periksa validasi batas model rekayasa).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus daftar periksa validasi batas model rekayasa bila simetri gagal terpenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Rekayasa: Kumparan Helmholtz, Induktor Toroidal, dan Perisai Koaksial</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep Hukum Ampère pada tiga rancangan perangkat elektromagnetik nyata.</p>
  <details>
  <summary><h3>A. Evaluasi Induktor Toroidal Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.A: penentuan N dan I untuk target medan maksimum di inti udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis evaluasi induktor toroidal daya untuk studi kasus rekayasa: kumparan helmholtz, induktor toroidal, dan perisai koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 17.A: penentuan N dan I untuk target medan maksimum di inti udara ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala evaluasi induktor toroidal daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 17.A: petakan geometri lalu terapkan penentuan N dan I untuk target medan maksimum di inti udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rancangan induktor toroidal berdiameter dalam 40 mm, luar 60 mm (a = 20 mm, b = 30 mm) harus menghasilkan minimal 4,0 mT di s = 30 mm saat arus 5,0 A; N = (2pi x 0,03 x 0,004)/(mu_0 x 5,0) = 120 lilitan. Latihan: Berapa medan puncak yang muncul di tepi dalam (s = 20 mm)? Jawaban: B_max = 4,0 x (30/20) = 6,0 mT.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 17.A mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 dan 8.6; Purcell dan Morin (2013), Bab 6.3 (Bab 17.A, topik evaluasi induktor toroidal daya).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada evaluasi induktor toroidal daya.</p>
  </details>
  <details>
  <summary><h3>B. Perisai Magnetostatik Lilitan Koaksial Ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.B: menekan kebocoran medan kabel transmisi arus tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan perisai magnetostatik lilitan koaksial ganda sepanjang topik studi kasus rekayasa: kumparan helmholtz, induktor toroidal, dan perisai koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 17.B ialah menekan kebocoran medan kabel transmisi arus tinggi serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk perisai magnetostatik lilitan koaksial ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 17.B: susun orientasi normal kemudian hitung menekan kebocoran medan kabel transmisi arus tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur busbar DC 500 A yang diletakkan di dalam selubung balik koaksial mengurangi medan luar pada jarak 0,5 m dari 2,00e-4 T (kabel tunggal) menjadi hampir 0 T secara teoretis. Latihan: Mengapa posisi konduktor dalam harus terjaga konsentris terhadap selubung? Jawaban: Agar efek perisai tetap optimal terhadap ketidakhomogenan celah lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 17.B membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 dan 8.6; Purcell dan Morin (2013), Bab 6.3 (Bab 17.B, topik perisai magnetostatik lilitan koaksial ganda).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan perisai magnetostatik lilitan koaksial ganda.</p>
  </details>
  <details>
  <summary><h3>C. Desain Batas Arus Solenoida Pendingin Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.C: menghitung lilitan per meter dan disipasi panas kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi desain batas arus solenoida pendingin udara terhadap studi kasus rekayasa: kumparan helmholtz, induktor toroidal, dan perisai koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 17.C menyoroti menghitung lilitan per meter dan disipasi panas kumparan, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan desain batas arus solenoida pendingin udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 17.C: cek simetri sebelum mengevaluasi menghitung lilitan per meter dan disipasi panas kumparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida lab target B = 20 mT memakai I = 10 A sehingga memerlukan n = B/(mu_0 I) = 1592 lilitan/m; jika panjang 0,50 m dibutuhkan N = 796 lilitan. Latihan: Berapa hambatan kawat jika diperlukan tegangan catu DC maksimal 12 V? Jawaban: R_max = V/I = 1,2 ohm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 17.C merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 dan 8.6; Purcell dan Morin (2013), Bab 6.3 (Bab 17.C, topik desain batas arus solenoida pendingin udara).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus desain batas arus solenoida pendingin udara bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Efisiensi Ruang: Solenoida vs Toroida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.D: rasio kebocoran fluks dan homogenitas medan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbandingan efisiensi ruang: solenoida vs toroida dalam pembahasan studi kasus rekayasa: kumparan helmholtz, induktor toroidal, dan perisai koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 17.D: rasio kebocoran fluks dan homogenitas medan inti beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun perbandingan efisiensi ruang: solenoida vs toroida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 17.D: pecah segmen kurva guna memperoleh rasio kebocoran fluks dan homogenitas medan inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada volume inti udara yang sama, solenoida L/D = 10 memberikan keseragaman medan lebih tinggi di bagian tengah dibandingkan toroida tebal, tetapi membutuhkan perisai tambahan untuk menekan medan bocor luar. Latihan: Pilih geometri terbaik untuk inti trafo instrumen dengan ruang sempit. Jawaban: Toroida, karena medan terkurung dan kerugian bocor minimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 17.D mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 dan 8.6; Purcell dan Morin (2013), Bab 6.3 (Bab 17.D, topik perbandingan efisiensi ruang: solenoida vs toroida).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada perbandingan efisiensi ruang: solenoida vs toroida.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Pasangan Kumparan Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.E: memahami kapan hukum Ampère cukup dan kapan Biot-Savart diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan validasi pasangan kumparan helmholtz pada sistem studi kasus rekayasa: kumparan helmholtz, induktor toroidal, dan perisai koaksial.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 17.E mengulas memahami kapan hukum Ampère cukup dan kapan Biot-Savart diperlukan dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada validasi pasangan kumparan helmholtz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 17.E: konversi meter lalu selesaikan memahami kapan hukum Ampère cukup dan kapan Biot-Savart diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan Helmholtz terdiri dari dua cincin tipis terpisah sejarak R; karena tidak memiliki simetri translasi z kontinu, medan pusatnya tidak bisa diturunkan murni dari Hukum Ampère melainkan menggunakan Biot-Savart (Buku 41). Latihan: Sebutkan alasan utama solenoida panjang sering dipilih untuk kalibrasi probe Hall. Jawaban: Keseragaman medan aksialnya dapat langsung dihitung tepat dengan B = mu_0 n I.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 17.E tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.5 dan 8.6; Purcell dan Morin (2013), Bab 6.3 (Bab 17.E, topik validasi pasangan kumparan helmholtz).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam validasi pasangan kumparan helmholtz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Strategi Pemecahan Masalah, dan Jembatan ke Potensial Vektor</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 42 dengan merangkum peta rumus utama serta membuka transisi menuju potensial vektor magnetik (Buku 43).</p>
  <details>
  <summary><h3>A. Tabel Sintesis Rumus Utama Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.A: kumpulan persamaan kanonis kawat, lembaran, solenoida, dan toroida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan tabel sintesis rumus utama hukum ampère sepanjang topik sintesis, strategi pemecahan masalah, dan jembatan ke potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Aspek pokok Bab 18.A ialah kumpulan persamaan kanonis kawat, lembaran, solenoida, dan toroida serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan B (T) dan konstanta mu_0 dipakai untuk tabel sintesis rumus utama hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan Bab 18.A: susun orientasi normal kemudian hitung kumpulan persamaan kanonis kawat, lembaran, solenoida, dan toroida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan nilai: kawat luar mu_0 I/(2pi s); kawat dalam mu_0 I s/(2pi R^2); lembaran mu_0 K/2; solenoida dalam mu_0 n I; toroida dalam mu_0 N I/(2pi s). Latihan: Hitung medan untuk kawat 10 A pada 2 cm dibandingkan solenoida 1000 /m berarus 1 A. Jawaban: Kawat: 1,00e-4 T; Solenoida: 1,257e-3 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya arus konstan DC; Bab 18.A membatasi kasus frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.3-5.4 (Bab 18.A, topik tabel sintesis rumus utama hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus tabel sintesis rumus utama hukum ampère bila simetri gagal terpenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Bentuk Integral dan Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.B: kesetaraan Teorema Stokes bagi semua arus tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan implikasi integrasi bentuk integral dan diferensial terhadap sintesis, strategi pemecahan masalah, dan jembatan ke potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 18.B menyoroti kesetaraan Teorema Stokes bagi semua arus tunak, disertai uji satuan SI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertaut I_enc (A) serta lintasan dl (m) mendefinisikan integrasi bentuk integral dan diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Bab 18.B: cek simetri sebelum mengevaluasi kesetaraan Teorema Stokes bagi semua arus tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk setiap lintasan tertutup C dan permukaan pembatas S, int_C B . dl = int_S (nabla x B) . dS = mu_0 int_S J . dS = mu_0 I_enc. Latihan: Apakah kesetaraan ini berlaku jika terdapat loncatan arus permukaan K? Jawaban: Ya, dinyatakan melalui kondisi batas limit delta B_t = mu_0 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa arus perpindahan Maxwell; Bab 18.B merujuk Buku 44 untuk dinamik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.3-5.4 (Bab 18.B, topik integrasi bentuk integral dan diferensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Periksa faktor 2pi dan satuan panjang pada integrasi bentuk integral dan diferensial.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu Lintas Geometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.C: soal kombinasi kabel koaksial dengan rapat arus non-uniform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami uji kompetensi terpadu lintas geometri dalam pembahasan sintesis, strategi pemecahan masalah, dan jembatan ke potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus utama Bab 18.C: soal kombinasi kabel koaksial dengan rapat arus non-uniform beserta pemeriksaan arah vektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus J atau K serta jarak radial s menyusun uji kompetensi terpadu lintas geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Bab 18.C: pecah segmen kurva guna memperoleh soal kombinasi kabel koaksial dengan rapat arus non-uniform.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kabel koaksial memiliki inti a = 3 mm dengan J(s) = J_0(s/a) membawa arus total +9 A dan selubung tipis b = 8 mm membawa -9 A; di s = 1,5 mm, B = 7,50e-5 T, di s = 5 mm, B = 3,60e-4 T, dan di s = 12 mm, B = 0 T. Latihan: Berapa nilai J_0 pada inti kabel tersebut? Jawaban: J_0 = 3I / (2pi a^2) = 4,775e5 A/m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ideal Bab 18.C mengabaikan penurunan Biot-Savart Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.3-5.4 (Bab 18.C, topik uji kompetensi terpadu lintas geometri).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur arah masuk/keluar bidang dalam uji kompetensi terpadu lintas geometri.</p>
  </details>
  <details>
  <summary><h3>D. Motivasi Potensial Vektor Magnetik A</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.D: motivasi matematis dari div B = 0 menuju B = nabla x A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai perhitungan motivasi potensial vektor magnetik a pada sistem sintesis, strategi pemecahan masalah, dan jembatan ke potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Inti kajian Bab 18.D mengulas motivasi matematis dari div B = 0 menuju B = nabla x A dan perbandingan kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan sudut phi (rad) hadir pada motivasi potensial vektor magnetik a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur Bab 18.D: konversi meter lalu selesaikan motivasi matematis dari div B = 0 menuju B = nabla x A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena divergensi B selalu nol (div B = 0), identitas vektor menjamin keberadaan potensial vektor A sehingga B = nabla x A; substitusi ke nabla x B = mu_0 J membuka persamaan Poisson vektor pada kondisi gauge Coulomb (div A = 0). Latihan: Apa keuntungan bekerja dengan A dibandingkan langsung dengan B? Jawaban: Pada sistem rumit, menghitung satu potensial vektor dan mengambil curl sering lebih mudah daripada menyusun simetri B.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada magnetostatika tunak; Bab 18.D tidak memuat efek gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.3-5.4 (Bab 18.D, topik motivasi potensial vektor magnetik a).</p>
  <h4>Kesalahan umum</h4>
  <p>Bedakan sirkulasi nol dengan medan nol pada motivasi potensial vektor magnetik a.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Konseptual Menuju Buku 43 dan 44</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.E: peta kesinambungan dalam cabang Elektromagnetisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah dasar fisis jembatan konseptual menuju buku 43 dan 44 untuk sintesis, strategi pemecahan masalah, dan jembatan ke potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian materi Bab 18.E: peta kesinambungan dalam cabang Elektromagnetisme ditambah evaluasi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lilitan N serta panjang L menentukan skala jembatan konseptual menuju buku 43 dan 44.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Bab 18.E: petakan geometri lalu terapkan peta kesinambungan dalam cabang Elektromagnetisme.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 42 menuntaskan magnetostatika arus tunak bersimetri. Langkah berikutnya pada Buku 43 memperdalam potensial vektor dan ekspansi dipol magnetik; sedangkan Buku 44 memperluas Hukum Ampère dan Faraday ke medan yang berubah terhadap waktu. Latihan: Sebutkan dua persamaan Maxwell magnetostatik yang menjadi fondasi menuju Buku 43. Jawaban: div B = 0 dan nabla x B = mu_0 J.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada vakum linear; Bab 18.E mengecualikan histeresis feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.3-5.4 (Bab 18.E, topik jembatan konseptual menuju buku 43 dan 44).</p>
  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tanda arus tertaut saat mengerjakan jembatan konseptual menuju buku 43 dan 44.</p>
  </details>
</details>
