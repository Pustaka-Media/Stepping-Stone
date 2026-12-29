<h1>Potensial Vektor Magnetik: Dipole dan Di Luar</h1>

<h2>Daftar Bab Buku 43</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 02. Elektromagnetisme / Magnetostatika dan Induksi</p>
<p><strong>Batas Cakupan:</strong> Potensial vektor magnetik A; hubungan B = nabla x A; kebebasan gauge dan gauge Coulomb; fluks magnetik dari integral garis A; kondisi batas potensial vektor; medan di luar solenoida panjang dan toroida; ekspansi multipol magnetik; momen dipol magnetik; gaya, torsi, serta energi dipol; model dipol Bumi dan pemandu kompas; serta magnet permanen sebagai himpunan dipol. TIDAK membahas vektor secara matematis penuh (bidang 01 Matematika) dan TIDAK membahas bahan magnetik, kurva B-H, serta histeresis secara penuh (milik rumpun EM dalam Bahan Dielektrik dan Magnetik).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (ed. ke-5). Cambridge University Press.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (ed. ke-3). Cambridge University Press.</li>
<li>Sadiku, M. N. O. (2018). <em>Elements of Electromagnetics</em> (ed. ke-7). Oxford University Press.</li>
<li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (ed. ke-3). John Wiley &amp; Sons.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Motivasi Fisis, dan Kedudukan Potensial Vektor Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menautkan ketiadaan monopol magnetik dengan munculnya potensial vektor A serta menyajikan struktur 18 bab.</p>
  <details>
  <summary><h3>A. Posisi Potensial Vektor dalam Seri Elektromagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan Buku 42 (Hukum Ampère) dengan formulasi potensial vektor A serta dipol magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan mengapa potensial vektor A melengkapi medan B untuk analisis distribusi arus umum dan medan jauh.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan potensial vektor ketika simetri Hukum Ampère tidak tersedia; kaitan langsung dengan mekanika kuantum (efek Aharonov-Bohm); transisi menuju medan dinamis Buku 44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial vektor A (T m atau Wb/m); medan magnet B = nabla x A (T); rapat arus sumber J (A/m^2); konstanta mu_0 = 4pi x 10^-7 N/A^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi pokok: periksa div B = 0, definisikan B = nabla x A, lalu gunakan persamaan integral A(r) = (mu_0 / 4pi) int J(r')/|r - r'| dtau'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sebuah kawat lurus panjang berarus I = 10 A sepanjang sumbu z, potensial vektor berbentuk A_z(s) = -(mu_0 I / 2pi) ln(s/s_0). Jika s_0 = 1 m dan s = 0,10 m, A_z = 4,605e-6 T m. Latihan: Turunkan B_phi dari A_z menggunakan curl silinder -dA_z/ds. Jawaban: B_phi = mu_0 I / (2pi s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pembuktian teorema Helmholtz dari bidang 01 Matematika secara penuh dan belum membahas bahan magnetik non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 memperkenalkan potensial vektor magnetik sebagai analog magnetostatik dari potensial skalar V; Buku 42 dan Buku 43.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap potensial vektor A sebagai besaran yang tidak dapat dipakai menghitung fluks magnetik secara langsung.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi Koordinat Bola, Silinder, dan Momen Dipol</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan penulisan koordinat bola (r, theta, phi) untuk ekspansi multipol dan silinder (s, phi, z) untuk solenoida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan jarak pengamatan r dari titik asal, jari-jari sumber r', dan vektor separasi script-r.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi r, r', |r - r'|; momen dipol magnetik m (A m^2); sudut polar theta diukur dari sumbu dipol z; satuan Wb/m untuk A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m = I a (A m^2) dengan a vektor luas loop; tau = m x B (N m); energi potensial dipol U = -m . B (J).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap ekspansi medan jauh, pastikan rasio r'/r &lt;&lt; 1 sebelum memotong deret Legendre di suku dipol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop arus lingkaran radius 0,05 m (luas 7,854e-3 m^2) dialiri I = 4,0 A memiliki momen dipol magnetik m = 3,142e-2 A m^2. Latihan: Hitung torsi maksimum jika dipol tersebut berada di medan seragam 0,50 T. Jawaban: tau_max = m B = 1,571e-2 N m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sifat polinomial Legendre dari awal karena merupakan prasyarat metode matematika fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.4-5.6 menetapkan notasi multipol magnetik standar yang konsisten dengan seluruh bab di buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara sudut polar theta (dari sumbu z) dan sudut azimut phi (di bidang xy) saat mengevaluasi momen dipol.</p>
  </details>
  <details>
  <summary><h3>C. Ketiadaan Monopol Magnetik (div B = 0) dan Makna Topologisnya</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan konsekuensi fisis tidak adanya kutub magnet tunggal terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana div B = 0 menjamin semua garis medan magnet membentuk lintasan tertutup tanpa sumber maupun muara.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan div E = rho/eps_0 vs div B = 0; percobaan pemotongan magnet batang menjadi dua dipol baru; batas eksperimental pencarian monopol magnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks magnetik tertutup int_S B . dA = 0 (Wb); permukaan tertutup Gauss magnetik S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan teorema divergensi: int_S B . dA = int_V (div B) dtau = 0 untuk setiap volume tertutup V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah solenoida menembus satu sisi kubus dengan fluks masuk -2,5 mWb; agar fluks total tertutup nol, total fluks yang keluar melalui lima sisi lain kubus wajib tepat +2,5 mWb. Latihan: Jika kutub utara magnet batang dipatahkan, apakah diperoleh muatan magnet utara bebas? Jawaban: Tidak, setiap pecahan membentuk pasangan kutub utara dan selatan baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hipotesis monopol Dirac dalam fisika partikel energi tinggi (ranah 05 Fisika Nuklir dan Partikel).</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4 menekankan peran div B = 0 dalam membangun potensial vektor A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis medan magnet yang berawal dari kutub utara lalu berakhir di kutub selatan di dalam badan magnet tanpa membentuk kurva tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Satuan A, Fluks Magnetik, dan Gaya Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan satuan weber per meter pada A dengan tesla serta momentum kanonis partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi dimensi persamaan B = nabla x A dan integral sirkulasi A terhadap fluks magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan [A] = T m = Wb/m = V s/m = kg m/(s^2 A); relasi fluks Phi_B = int_C A . dl; pengenalan singkat momentum kanonis p = mv + qA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Phi_B (Wb); A (Wb/m); q (C); energi potensial magnetik per satuan arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dimensi: [nabla x A] = (1/m)(T m) = T; sehingga integral garis A sepanjang keliling C langsung menghasilkan satuan weber (Wb).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida radius 0,04 m dengan medan dalam seragam B = 0,25 T, fluks magnetik adalah 1,257e-3 Wb; potensial vektor tepat di dinding (keliling 0,2513 m) bernilai A_phi = Phi_B / (2pi s) = 5,00e-3 T m. Latihan: Hitung A_phi di tengah jarak s = 0,02 m di dalam solenoida sama. Jawaban: A_phi = B s / 2 = 2,50e-3 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendalami dinamika kuantum penuh persamaan Schrödinger dengan potensial vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 7.7 menguraikan satuan dan relasi langsung antara fluks magnetik dan potensial vektor A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi A sama dengan tesla, padahal ada tambahan faktor panjang meter (T m).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Memilih antara Perhitungan Langsung B dan Potensial A</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pedoman praktis kapan potensial vektor A jauh lebih efisien dibandingkan Biot-Savart.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jalur analitik terpendek untuk berbagai distribusi arus melingkar, heliks, maupun medan jauh.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria perbandingan: simetri translasi/aksial, kebutuhan menentukan fluks tautan, ekspansi multipol pada r &gt;&gt; r', serta integrasi elemen arus kawat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kelayakan: apakah J memiliki satu komponen dominan (misalnya J_z atau J_phi)? Bila ya, A otomatis hanya memiliki komponen tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) jika simetri Hukum Ampère terpenuhi, gunakan Buku 42; (2) jika dibutuhkan medan jauh r &gt;&gt; r' atau fluks pada loop, hitung A dahulu; (3) ambil curl A untuk memperoleh B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cincin arus tipis radius a, A hanya memiliki komponen A_phi sehingga evaluasi integral satu dimensi jauh lebih ringkas daripada perkalian silang tiga komponen Biot-Savart. Latihan: Komponen vektor A apa yang muncul akibat arus lurus sepanjang sumbu y? Jawaban: Hanya komponen A_y.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas potensial terbelakang (retarded potential) untuk gelombang elektromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Bab 5.4.3 membandingkan kemudahan kalkulasi A versus B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengintegralkan Biot-Savart secara langsung untuk ekspansi multipol suku kuadrupol atau dipol.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan arsitektur kurikulum dari definisi curl A sampai magnet permanen sebagai dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menavigasi empat blok pembelajaran yang merangkai 18 bab dan 91 subbab secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Fondasi Potensial Vektor &amp; Gauge (Bab 1-5, 26 subbab); Blok II Potensial Geometri Kanonis &amp; Solenoida Luar (Bab 6-9, 20 subbab); Blok III Ekspansi Multipol &amp; Dipol Magnetik (Bab 10-14, 25 subbab); Blok IV Magnet Permanen, Aplikasi, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total isi: 18 bab dan 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Blok I untuk menguasai transformasi gauge Coulomb, Blok II untuk mengaplikasikan A pada solenoida dan toroida, serta Blok III-IV untuk medan dipol dan kompas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mahasiswa yang ingin memahami mengapa jarum kompas sejajar dengan medan Bumi dapat mengikuti alur Bab 1.B -&gt; Bab 11 -&gt; Bab 12 -&gt; Bab 16.A. Latihan: Di blok manakah medan A di luar solenoida panjang dihitung? Jawaban: Blok II (Bab 7-8).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat histeresis bahan feromagnetik (milik rumpun EM dalam Bahan Dielektrik dan Magnetik).</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4-6.7 selaras dengan progresi Blok I-IV.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati konsep kebebasan gauge pada Bab 3 sehingga bingung saat melihat dua bentuk rumus A yang berbeda untuk satu medan B sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Poisson Vektor dan Potensial A dari Distribusi Arus</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan diferensial pengatur A dan solusi integral volumenya untuk arus tunak.</p>
  <details>
  <summary><h3>A. Substitusi B = nabla x A ke Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.A: identitas curl(curl A) = grad(div A) - laplacian(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil substitusi b = nabla x a ke hukum ampère terhadap model persamaan poisson vektor dan potensial a dari distribusi arus.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 2.A membedah identitas curl(curl A) = grad(div A) - laplacian(A) beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun substitusi b = nabla x a ke hukum ampère.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 2.A: verifikasi gauge kemudian selesaikan identitas curl(curl A) = grad(div A) - laplacian(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memilih div A = 0, persamaan nabla x B = mu_0 J menyederhana menjadi laplacian(A) = -mu_0 J yang terurai menjadi tiga persamaan Poisson skalar independen. Latihan: Berapa jumlah persamaan skalar Poisson yang diperoleh dalam koordinat Kartesius? Jawaban: Tiga persamaan: satu untuk A_x, satu untuk A_y, dan satu untuk A_z.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 2.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 2.A, substitusi b = nabla x a ke hukum ampère).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di substitusi b = nabla x a ke hukum ampère.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Integral Volume A(r) di Ruang Hampa</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.B: integral (mu_0/4pi) int J(r') / |r - r'| dtau'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah solusi integral volume a(r) di ruang hampa dalam konteks persamaan poisson vektor dan potensial a dari distribusi arus.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 2.B mengangkat integral (mu_0/4pi) int J(r') / |r - r'| dtau' dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk solusi integral volume a(r) di ruang hampa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 2.B: substitusi koordinat guna memperoleh integral (mu_0/4pi) int J(r') / |r - r'| dtau'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk segmen kecil dtau' = 1e-6 m^3 berarus J = (0, 0, 5e4) A/m^2 pada jarak |r - r'| = 0,50 m, kontribusi potensial vektornya adalah dA_z = 1e-7 x 5e-2 / 0,50 = 1,00e-8 T m. Latihan: Apakah rumus integral volume tersebut sah bila J tidak menuju nol di tak hingga? Jawaban: Tidak selalu; untuk kawat tak hingga dipakai referensi radius s_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 2.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 2.B, solusi integral volume a(r) di ruang hampa).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di solusi integral volume a(r) di ruang hampa.</p>
  </details>
  <details>
  <summary><h3>C. Adaptasi untuk Arus Permukaan K dan Arus Garis I</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.C: penggantian J dtau' menjadi K dS' atau I dl'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi adaptasi untuk arus permukaan k dan arus garis i pada bahasan persamaan poisson vektor dan potensial a dari distribusi arus.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 2.C: penggantian J dtau' menjadi K dS' atau I dl' dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur adaptasi untuk arus permukaan k dan arus garis i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 2.C: periksa syarat r &gt;&gt; r' dalam penggantian J dtau' menjadi K dS' atau I dl'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elemen kawat pendek panjang dl = 0,02 m membawa arus I = 5,0 A sepanjang +x; pada jarak 0,40 m kontribusinya dA_x = 1e-7 x 0,10 / 0,40 = 2,50e-8 T m. Latihan: Ke arah mana dA mengarah dibandingkan elemen arus I dl'? Jawaban: Selalu sejajar arah elemen arus I dl'.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 2.C tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 2.C, adaptasi untuk arus permukaan k dan arus garis i).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam adaptasi untuk arus permukaan k dan arus garis i.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan A dengan Hukum Biot-Savart</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.D: pembuktian bahwa curl dari integral A menghasilkan Biot-Savart.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat hubungan a dengan hukum biot-savart untuk sistem persamaan poisson vektor dan potensial a dari distribusi arus.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 2.D membahas pembuktian bahwa curl dari integral A menghasilkan Biot-Savart lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan hubungan a dengan hukum biot-savart.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 2.D: evaluasi pembuktian bahwa curl dari integral A menghasilkan Biot-Savart lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil operator curl terhadap variabel observasi r hanya memengaruhi faktor 1/|r - r'|, memunculkan suku (r - r')/|r - r'|^3 x J(r') yang identik dengan hukum Biot-Savart. Latihan: Mengapa turunan curl hanya bekerja pada koordinat r dan bukan r'? Jawaban: Karena r' adalah variabel integrasi yang sudah dijumlahkan di seluruh sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 2.D pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 2.D, hubungan a dengan hukum biot-savart).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan hubungan a dengan hukum biot-savart.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Kehalusan dan Kontinuitas A di Batas Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 2.E: kontinuitas A di seluruh batas permukaan berarus K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode sifat kehalusan dan kontinuitas a di batas arus sepanjang kajian persamaan poisson vektor dan potensial a dari distribusi arus.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 2.E ialah kontinuitas A di seluruh batas permukaan berarus K serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi sifat kehalusan dan kontinuitas a di batas arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 2.E: terapkan curl atau integral pada kontinuitas A di seluruh batas permukaan berarus K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berbeda dengan medan B yang meloncat sebesar mu_0 K saat menyeberang lembaran arus, potensial vektor A bersifat kontinu di kedua sisi batas; turunan normalnya yang meloncat. Latihan: Besaran turunan apa yang mengalami diskontinuitas pada lembaran arus? Jawaban: Turunan normal dari komponen tangensial A.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 2.E mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 2.E, sifat kehalusan dan kontinuitas a di batas arus).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada sifat kehalusan dan kontinuitas a di batas arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kebebasan Gauge dan Kondisi Gauge Coulomb</h2></summary>
<p><strong>Catatan:</strong> Menganalisis non-keunikan potensial vektor A dan cara menetapkannya agar solusi menjadi tunggal.</p>
  <details>
  <summary><h3>A. Transformasi Gauge A' = A + grad(lambda)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.A: invariansi medan fisis B karena curl(grad lambda) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi transformasi gauge a' = a + grad(lambda) pada bahasan kebebasan gauge dan kondisi gauge coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 3.A: invariansi medan fisis B karena curl(grad lambda) = 0 dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur transformasi gauge a' = a + grad(lambda).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 3.A: periksa syarat r &gt;&gt; r' dalam invariansi medan fisis B karena curl(grad lambda) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A = (0, B_0 x, 0) dengan B_0 = 0,20 T dan kita tambahkan grad(lambda) di mana lambda = -0,5 B_0 x y, diperoleh A' = (-0,10 y, 0,10 x, 0) T m yang memberi medan B_z = 0,20 T identik. Latihan: Apakah penambahan fungsi skalar lambda mengubah gaya Lorentz pada muatan uji? Jawaban: Tidak, selama lambda fungsi skalar halus.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 3.A tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 3.A, transformasi gauge a' = a + grad(lambda)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan transformasi gauge a' = a + grad(lambda).</p>
  </details>
  <details>
  <summary><h3>B. Syarat Gauge Coulomb div(A) = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.B: pemilihan lambda agar memenuhi persamaan Poisson laplacian(lambda) = -div(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat syarat gauge coulomb div(a) = 0 untuk sistem kebebasan gauge dan kondisi gauge coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 3.B membahas pemilihan lambda agar memenuhi persamaan Poisson laplacian(lambda) = -div(A) lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan syarat gauge coulomb div(a) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 3.B: evaluasi pemilihan lambda agar memenuhi persamaan Poisson laplacian(lambda) = -div(A) lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Potensial uji A = (3x, 0, 2x) memiliki div A = 3; untuk mengembalikan ke gauge Coulomb tanpa mengubah B, cukup tambahkan grad(-1,5 x^2) sehingga A' = (0, 0, 2x) dengan div A' = 0. Latihan: Berapa nilai curl A' pada contoh tersebut? Jawaban: (0, -2, 0), tetap sama dengan curl A.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 3.B pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 3.B, syarat gauge coulomb div(a) = 0).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada syarat gauge coulomb div(a) = 0.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Banyak Bentuk A Sah untuk Medan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.C: perbandingan gauge Landau dan gauge simetrik pada B_0 z_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode mengapa banyak bentuk a sah untuk medan seragam sepanjang kajian kebebasan gauge dan kondisi gauge coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 3.C ialah perbandingan gauge Landau dan gauge simetrik pada B_0 z_hat serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi mengapa banyak bentuk a sah untuk medan seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 3.C: terapkan curl atau integral pada perbandingan gauge Landau dan gauge simetrik pada B_0 z_hat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan seragam B_0 = 0,50 T z_hat dapat diwakili gauge Landau A_1 = (0, 0,50 x, 0) atau gauge simetrik A_2 = (-0,25 y, 0,25 x, 0); keduanya memenuhi div A = 0 dan menghasilkan curl = 0,50 z_hat. Latihan: Gauge mana yang mempertahankan simetri rotasi terhadap sumbu z? Jawaban: Gauge simetrik A = 0,5 (B x r).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 3.C mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 3.C, mengapa banyak bentuk a sah untuk medan seragam).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di mengapa banyak bentuk a sah untuk medan seragam.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Potensial Vektor Nyata dan Pengukur Fisis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.D: diskusi singkat bahwa B terukur langsung sementara A tidak tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil perbedaan potensial vektor nyata dan pengukur fisis terhadap model kebebasan gauge dan kondisi gauge coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 3.D membedah diskusi singkat bahwa B terukur langsung sementara A tidak tunggal beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun perbedaan potensial vektor nyata dan pengukur fisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 3.D: verifikasi gauge kemudian selesaikan diskusi singkat bahwa B terukur langsung sementara A tidak tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam eksperimen klasik, dua konfigurasi A berbeda gauge tidak dapat dibedakan oleh jarum kompas maupun probe Hall karena keduanya hanya sensitif terhadap curl A. Latihan: Besaran fisis apa dari A yang tetap invarian terhadap transformasi gauge? Jawaban: Integral tertutup int_C A . dl (sama dengan fluks magnetik Phi_B).</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 3.D, perbedaan potensial vektor nyata dan pengukur fisis).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di perbedaan potensial vektor nyata dan pengukur fisis.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan Gauge Coulomb dengan Syarat Arus Tunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 3.E: pengecekan div(A) = 0 dari solusi integral volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah keterkaitan gauge coulomb dengan syarat arus tunak dalam konteks kebebasan gauge dan kondisi gauge coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 3.E mengangkat pengecekan div(A) = 0 dari solusi integral volume dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk keterkaitan gauge coulomb dengan syarat arus tunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 3.E: substitusi koordinat guna memperoleh pengecekan div(A) = 0 dari solusi integral volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil divergensi dari integral Poisson volume memunculkan suku div'(J(r')) yang tepat bernilai nol pada arus tunak, sehingga solusi integral otomatis memenuhi gauge Coulomb. Latihan: Apakah gauge Coulomb juga digunakan dalam elektrodinamika radiasi cepat? Jawaban: Lebih sering digunakan gauge Lorenz yang melibatkan waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Jackson (1999), Bab 5.4 (Bab 3.E, keterkaitan gauge coulomb dengan syarat arus tunak).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam keterkaitan gauge coulomb dengan syarat arus tunak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fluks Magnetik dari Integral Garis Potensial Vektor</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan Teorema Stokes untuk menghitung fluks magnetik secara langsung tanpa mengintegralkan B di atas permukaan.</p>
  <details>
  <summary><h3>A. Penurunan Relasi Phi_B = int_C A . dl</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.A: substitusi B = nabla x A ke dalam definisi fluks permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode penurunan relasi phi_b = int_c a . dl sepanjang kajian fluks magnetik dari integral garis potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 4.A ialah substitusi B = nabla x A ke dalam definisi fluks permukaan serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi penurunan relasi phi_b = int_c a . dl.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 4.A: terapkan curl atau integral pada substitusi B = nabla x A ke dalam definisi fluks permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkaran radius 0,10 m terletak dalam daerah di mana A_phi = 0,04 T m bernilai seragam; integral garis A_phi(2pi x 0,10) langsung memberi fluks Phi_B = 2,513e-2 Wb. Latihan: Berapa nilai B rata-rata pada penampang lingkaran tersebut? Jawaban: B_avg = Phi_B / (pi x 0,01) = 0,80 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 4.A mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4; Griffiths (2024), Bab 5.4.1 (Bab 4.A, penurunan relasi phi_b = int_c a . dl).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di penurunan relasi phi_b = int_c a . dl.</p>
  </details>
  <details>
  <summary><h3>B. Independensi Fluks terhadap Bentuk Permukaan Pembatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.B: konsekuensi langsung bahwa dua topi berbeda tepi sama berfluks identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil independensi fluks terhadap bentuk permukaan pembatas terhadap model fluks magnetik dari integral garis potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 4.B membedah konsekuensi langsung bahwa dua topi berbeda tepi sama berfluks identik beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun independensi fluks terhadap bentuk permukaan pembatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 4.B: verifikasi gauge kemudian selesaikan konsekuensi langsung bahwa dua topi berbeda tepi sama berfluks identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah cincin datar dan sebuah selaput bola yang bertepi sama pada cincin radius 0,05 m pasti dilintasi fluks magnetik yang sama persis selama B = nabla x A berlaku mulus. Latihan: Kapan teknik ini menghemat langkah kerja dibandingkan integrasi B . dA? Jawaban: Saat geometri permukaan terbuka melengkung rumit tetapi keliling tepinya sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 4.B.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4; Griffiths (2024), Bab 5.4.1 (Bab 4.B, independensi fluks terhadap bentuk permukaan pembatas).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam independensi fluks terhadap bentuk permukaan pembatas.</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Gauge dari Fluks Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.C: buktikan int_C grad(lambda) . dl = 0 untuk lintasan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah invariansi gauge dari fluks tertutup dalam konteks fluks magnetik dari integral garis potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 4.C mengangkat buktikan int_C grad(lambda) . dl = 0 untuk lintasan tertutup dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk invariansi gauge dari fluks tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 4.C: substitusi koordinat guna memperoleh buktikan int_C grad(lambda) . dl = 0 untuk lintasan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan gradien skalar bernilai tunggal ke A tidak mengubah fluks karena integral tertutup sebuah diferensial eksak d(lambda) selalu nol. Latihan: Apakah syarat 'bernilai tunggal' pada lambda penting? Jawaban: Ya, jika fungsi memiliki lompatan sudut seperti arctan(y/x), integral tertutupnya tidak nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 4.C.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4; Griffiths (2024), Bab 5.4.1 (Bab 4.C, invariansi gauge dari fluks tertutup).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan invariansi gauge dari fluks tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung A dari Simetri Fluks Silindris</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.D: membalik hubungan Phi_B = 2pi s A_phi(s) untuk solenoida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi menghitung a dari simetri fluks silindris pada bahasan fluks magnetik dari integral garis potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 4.D: membalik hubungan Phi_B = 2pi s A_phi(s) untuk solenoida dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur menghitung a dari simetri fluks silindris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 4.D: periksa syarat r &gt;&gt; r' dalam membalik hubungan Phi_B = 2pi s A_phi(s) untuk solenoida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam solenoida panjang berarus dengan B = 0,02 T, fluks dalam lingkaran radius s = 0,03 m adalah 5,655e-5 Wb sehingga A_phi = 3,00e-4 T m. Latihan: Berapa nilai A_phi tepat di sumbu pusat solenoida (s = 0)? Jawaban: 0 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 4.D tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4; Griffiths (2024), Bab 5.4.1 (Bab 4.D, menghitung a dari simetri fluks silindris).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada menghitung a dari simetri fluks silindris.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Praktis pada Perhitungan Fluks Tautan Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 4.E: evaluasi cepat pada lilitan sekunder koaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat penerapan praktis pada perhitungan fluks tautan kumparan untuk sistem fluks magnetik dari integral garis potensial vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 4.E membahas evaluasi cepat pada lilitan sekunder koaksial lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan penerapan praktis pada perhitungan fluks tautan kumparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 4.E: evaluasi evaluasi cepat pada lilitan sekunder koaksial lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan sekunder N = 200 lilitan melilit tepat di luar solenoida primer yang membawa fluks 1,5e-4 Wb; fluks tautan total = 200 x int A . dl = 3,00e-2 Wb. Latihan: Apakah perubahan jari-jari lilitan sekunder di luar solenoida ideal mengubah fluks tautan? Jawaban: Tidak, selama seluruh fluks tetap terkurung di dalam inti primer.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 4.E pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.4; Griffiths (2024), Bab 5.4.1 (Bab 4.E, penerapan praktis pada perhitungan fluks tautan kumparan).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di penerapan praktis pada perhitungan fluks tautan kumparan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kondisi Batas Potensial Vektor Magnetik</h2></summary>
<p><strong>Catatan:</strong> Menurunkan aturan penyambungan A dan turunannya saat melintasi antarmuka arus permukaan K.</p>
  <details>
  <summary><h3>A. Kontinuitas Vektor A di Sepanjang Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.A: pembuktian A_atas = A_bawah melalui integral fluks celah tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah kontinuitas vektor a di sepanjang antarmuka dalam konteks kondisi batas potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 5.A mengangkat pembuktian A_atas = A_bawah melalui integral fluks celah tipis dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk kontinuitas vektor a di sepanjang antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 5.A: substitusi koordinat guna memperoleh pembuktian A_atas = A_bawah melalui integral fluks celah tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil loop tipis melintasi dinding solenoida sehingga luasnya menuju nol; karena medan B tetap terhingga, fluks menuju nol sehingga komponen tangensial A kontinu; gauge Coulomb menjaga komponen normal juga kontinu. Latihan: Mengapa B boleh meloncat sementara A tetap kontinu? Jawaban: Karena B adalah turunan pertama dari A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 5.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 5.A, kontinuitas vektor a di sepanjang antarmuka).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada kontinuitas vektor a di sepanjang antarmuka.</p>
  </details>
  <details>
  <summary><h3>B. Loncatan Turunan Normal dA/dn = -mu_0 K</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.B: diferensiasi batas tangensial terhadap arah normal antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi loncatan turunan normal da/dn = -mu_0 k pada bahasan kondisi batas potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 5.B: diferensiasi batas tangensial terhadap arah normal antarmuka dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur loncatan turunan normal da/dn = -mu_0 k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 5.B: periksa syarat r &gt;&gt; r' dalam diferensiasi batas tangensial terhadap arah normal antarmuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di permukaan lembaran arus K = 500 A/m sepanjang x, dA_x/dz meloncat dari +mu_0 K/2 menjadi -mu_0 K/2 sehingga besar lompatan total adalah mu_0 K = 6,283e-4 T. Latihan: Apa nilai turunan normal dA/dn jika K = 0 pada antarmuka vakum? Jawaban: Kontinu tanpa loncatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 5.B tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 5.B, loncatan turunan normal da/dn = -mu_0 k).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di loncatan turunan normal da/dn = -mu_0 k.</p>
  </details>
  <details>
  <summary><h3>C. Uji Batas pada Dinding Kawat Silinder Berarus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.C: mencocokkan nilai A_in(R) dan A_out(R) beserta turunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat uji batas pada dinding kawat silinder berarus untuk sistem kondisi batas potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 5.C membahas mencocokkan nilai A_in(R) dan A_out(R) beserta turunannya lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan uji batas pada dinding kawat silinder berarus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 5.C: evaluasi mencocokkan nilai A_in(R) dan A_out(R) beserta turunannya lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kawat radius R = 2 mm berarus I = 10 A, dengan memilih A(R) = 0 diperoleh A_in(s) = mu_0 I (R^2 - s^2)/(4pi R^2) dan A_out(s) = -(mu_0 I / 2pi) ln(s/R); di s = R keduanya bernilai 0 dan turunannya sama-sama -1,00e-3 T. Latihan: Hitung B_phi di s = 2 mm dari turunan tersebut. Jawaban: 1,00e-3 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 5.C pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 5.C, uji batas pada dinding kawat silinder berarus).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di uji batas pada dinding kawat silinder berarus.</p>
  </details>
  <details>
  <summary><h3>D. Uji Batas pada Dinding Solenoida Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.D: mencocokkan A_phi = B s / 2 di dalam dan B R^2 / (2s) di luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode uji batas pada dinding solenoida ideal sepanjang kajian kondisi batas potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 5.D ialah mencocokkan A_phi = B s / 2 di dalam dan B R^2 / (2s) di luar serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi uji batas pada dinding solenoida ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 5.D: terapkan curl atau integral pada mencocokkan A_phi = B s / 2 di dalam dan B R^2 / (2s) di luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida R = 0,05 m dengan B = 0,10 T di dalam memiliki A_phi(R) = 0,0025 T m dari kedua sisi; turunan dA_phi/ds berubah nilai melintasi s = R sehingga menghasilkan loncatan B sebesar 0,10 T. Latihan: Apakah A_phi di luar solenoida ideal bernilai nol? Jawaban: Tidak! Meski B = 0 di luar, A_phi tetap tak nol (sebanding 1/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 5.D mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 5.D, uji batas pada dinding solenoida ideal).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam uji batas pada dinding solenoida ideal.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi Masalah Nilai Batas Magnetostatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 5.E: penyusunan kondisi batas Dirichlet dan Neumann untuk simulasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil rekonstruksi masalah nilai batas magnetostatik terhadap model kondisi batas potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 5.E membedah penyusunan kondisi batas Dirichlet dan Neumann untuk simulasi numerik beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun rekonstruksi masalah nilai batas magnetostatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 5.E: verifikasi gauge kemudian selesaikan penyusunan kondisi batas Dirichlet dan Neumann untuk simulasi numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam simulasi elemen hingga 2D aksisimetri, operator cukup menetapkan A_z = 0 pada batas jauh domain dan kontinuitas A_z di batas konduktor untuk memperoleh peta garis fluks. Latihan: Apa arti fisik kurva kontur konstan s A_phi pada koordinat silinder? Jawaban: Garis medan magnet itu sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.2; Jackson (1999), Bab 5.3 (Bab 5.E, rekonstruksi masalah nilai batas magnetostatik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan rekonstruksi masalah nilai batas magnetostatik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Potensial Vektor Kawat Lurus dan Lembaran Arus Planar</h2></summary>
<p><strong>Catatan:</strong> Menghitung bentuk eksplisit A untuk distribusi arus tak hingga klasik yang paling sederhana.</p>
  <details>
  <summary><h3>A. Potensial Vektor Kawat Lurus Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.A: bentuk logaritmik A(s) = -(mu_0 I / 2pi) ln(s/s_0) z_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat potensial vektor kawat lurus panjang untuk sistem potensial vektor kawat lurus dan lembaran arus planar.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 6.A membahas bentuk logaritmik A(s) = -(mu_0 I / 2pi) ln(s/s_0) z_hat lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan potensial vektor kawat lurus panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 6.A: evaluasi bentuk logaritmik A(s) = -(mu_0 I / 2pi) ln(s/s_0) z_hat lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat membawa I = 20 A sepanjang sumbu z dengan referensi s_0 = 1,0 m; di s = 0,01 m, A_z = +1,842e-5 T m, dan di s = 0,10 m, A_z = +9,210e-6 T m. Latihan: Mengapa konstanta acuan s_0 tidak memengaruhi medan magnet B? Jawaban: Karena s_0 hanya menambah suku konstan yang hilang saat didiferensialkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 6.A pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Sadiku (2018), Bab 7.7 (Bab 6.A, potensial vektor kawat lurus panjang).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam potensial vektor kawat lurus panjang.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Vektor di Dalam Kawat Berarus Uniform</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.B: bentuk kuadratik A_z(s) = -(mu_0 I s^2)/(4pi R^2) + C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode potensial vektor di dalam kawat berarus uniform sepanjang kajian potensial vektor kawat lurus dan lembaran arus planar.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 6.B ialah bentuk kuadratik A_z(s) = -(mu_0 I s^2)/(4pi R^2) + C serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi potensial vektor di dalam kawat berarus uniform.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 6.B: terapkan curl atau integral pada bentuk kuadratik A_z(s) = -(mu_0 I s^2)/(4pi R^2) + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam kawat radius R = 5 mm dengan I = 10 A, A_z(s) turun secara parabolik dari pusat s = 0 ke permukaan s = 5 mm dengan selisih 1,00e-6 T m. Latihan: Berapa turunan -dA_z/ds di s = 2,5 mm? Jawaban: 2,00e-4 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 6.B mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Sadiku (2018), Bab 7.7 (Bab 6.B, potensial vektor di dalam kawat berarus uniform).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan potensial vektor di dalam kawat berarus uniform.</p>
  </details>
  <details>
  <summary><h3>C. Kabel Koaksial Menggunakan Potensial Vektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.C: perhitungan A_z kontinu tanpa divergensi di tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil kabel koaksial menggunakan potensial vektor terhadap model potensial vektor kawat lurus dan lembaran arus planar.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 6.C membedah perhitungan A_z kontinu tanpa divergensi di tak hingga beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun kabel koaksial menggunakan potensial vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 6.C: verifikasi gauge kemudian selesaikan perhitungan A_z kontinu tanpa divergensi di tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kabel koaksial inti a = 1 mm dan selubung b = 4 mm dengan arus +I dan -I, kontribusi logaritmik saling membatalkan di luar s &gt; b sehingga A_z(s) konstan (dapat dipilih 0) di luar kabel. Latihan: Keunggulan potensial vektor koaksial dibandingkan kawat tunggal? Jawaban: Tidak memerlukan radius referensi s_0 untuk berkonvergensi di tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Sadiku (2018), Bab 7.7 (Bab 6.C, kabel koaksial menggunakan potensial vektor).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada kabel koaksial menggunakan potensial vektor.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Vektor Lembaran Arus Planar Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.D: bentuk linear A(z) = -(mu_0 K / 2) |z| x_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah potensial vektor lembaran arus planar tak hingga dalam konteks potensial vektor kawat lurus dan lembaran arus planar.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 6.D mengangkat bentuk linear A(z) = -(mu_0 K / 2) |z| x_hat dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk potensial vektor lembaran arus planar tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 6.D: substitusi koordinat guna memperoleh bentuk linear A(z) = -(mu_0 K / 2) |z| x_hat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembaran pada z = 0 dengan K = 400 A/m ke arah +x memberi A_x(z) = -2,513e-4 |z| T m; di z = +0,10 m, A_x = -2,513e-5 T m. Latihan: Ambil curl dari A_x(z) untuk memeriksa B di atas dan di bawah bidang. Jawaban: B_y = dA_x/dz = -2,513e-4 T untuk z &gt; 0 dan +2,513e-4 T untuk z &lt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Sadiku (2018), Bab 7.7 (Bab 6.D, potensial vektor lembaran arus planar tak hingga).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di potensial vektor lembaran arus planar tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Dua Lembaran Arus Berlawanan sebagai Pandu Medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 6.E: bentuk A piecewise linear konstan di luar dan miring di celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi dua lembaran arus berlawanan sebagai pandu medan pada bahasan potensial vektor kawat lurus dan lembaran arus planar.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 6.E: bentuk A piecewise linear konstan di luar dan miring di celah dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur dua lembaran arus berlawanan sebagai pandu medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 6.E: periksa syarat r &gt;&gt; r' dalam bentuk A piecewise linear konstan di luar dan miring di celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pelat di z = -d dan z = +d membawa +K dan -K; di dalam celah (-d &lt; z &lt; d), B = mu_0 K seragam sehingga A_x(z) = -mu_0 K z, sedangkan di ruang luar A_x konstan. Latihan: Mengapa kemiringan A_x tepat nol di luar pelat? Jawaban: Karena medan magnet total di luar pelat bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 6.E tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Sadiku (2018), Bab 7.7 (Bab 6.E, dua lembaran arus berlawanan sebagai pandu medan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di dua lembaran arus berlawanan sebagai pandu medan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Potensial Vektor di Dalam dan di Luar Solenoida Panjang</h2></summary>
<p><strong>Catatan:</strong> Membongkar fenomena mengejutkan bahwa A tetap tak nol di luar solenoida ideal meski medan B lenyap.</p>
  <details>
  <summary><h3>A. Potensial Vektor di Dalam Solenoida (s &lt;= R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.A: pertumbuhan linear A_phi(s) = (mu_0 n I s)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil potensial vektor di dalam solenoida (s &lt;= r) terhadap model potensial vektor di dalam dan di luar solenoida panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 7.A membedah pertumbuhan linear A_phi(s) = (mu_0 n I s)/2 beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun potensial vektor di dalam solenoida (s &lt;= r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 7.A: verifikasi gauge kemudian selesaikan pertumbuhan linear A_phi(s) = (mu_0 n I s)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida radius R = 0,04 m menghasilkan medan dalam B = 0,05 T; di s = 0,02 m diperoleh A_phi = 5,00e-4 T m, dan di s = 0,04 m mencapai puncak 1,00e-3 T m. Latihan: Cek curl A_phi = (1/s) d(s A_phi)/ds di dalam solenoida. Jawaban: Menghasilkan tepat B_z = 0,05 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 7.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Purcell dan Morin (2013), Bab 6.4 (Bab 7.A, potensial vektor di dalam solenoida (s &lt;= r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di potensial vektor di dalam solenoida (s &lt;= r).</p>
  </details>
  <details>
  <summary><h3>B. Potensial Vektor di Luar Solenoida (s &gt; R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.B: peluruhan 1/s yaitu A_phi(s) = (mu_0 n I R^2)/(2s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah potensial vektor di luar solenoida (s &gt; r) dalam konteks potensial vektor di dalam dan di luar solenoida panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 7.B mengangkat peluruhan 1/s yaitu A_phi(s) = (mu_0 n I R^2)/(2s) dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk potensial vektor di luar solenoida (s &gt; r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 7.B: substitusi koordinat guna memperoleh peluruhan 1/s yaitu A_phi(s) = (mu_0 n I R^2)/(2s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida yang sama (R = 0,04 m, B_dalam = 0,05 T), di luar pada jarak s = 0,08 m potensial vektornya A_phi = 5,00e-4 T m dan di s = 0,20 m masih 2,00e-4 T m. Latihan: Mengapa curl A_phi bernilai nol di luar padahal A_phi tak nol? Jawaban: Karena produk s A_phi = B R^2/2 bernilai konstan sehingga turunannya terhadap s nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 7.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Purcell dan Morin (2013), Bab 6.4 (Bab 7.B, potensial vektor di luar solenoida (s &gt; r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di potensial vektor di luar solenoida (s &gt; r).</p>
  </details>
  <details>
  <summary><h3>C. Uji Kontinuitas dan Visualisasi Garis Vektor A</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.C: lingkaran konsentris melingkari solenoida di seluruh ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi uji kontinuitas dan visualisasi garis vektor a pada bahasan potensial vektor di dalam dan di luar solenoida panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 7.C: lingkaran konsentris melingkari solenoida di seluruh ruang dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur uji kontinuitas dan visualisasi garis vektor a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 7.C: periksa syarat r &gt;&gt; r' dalam lingkaran konsentris melingkari solenoida di seluruh ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di s = R = 0,04 m, limit dalam dan limit luar sama-sama 1,00e-3 T m; garis-garis vektor A membentuk lingkaran konsentris baik di dalam maupun di luar tabung solenoida. Latihan: Berapa integral garis A pada lingkaran radius 0,50 m mengelilingi solenoida? Jawaban: Tetap sama dengan fluks dalam solenoida Phi_B = 2,513e-4 Wb.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 7.C tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Purcell dan Morin (2013), Bab 6.4 (Bab 7.C, uji kontinuitas dan visualisasi garis vektor a).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam uji kontinuitas dan visualisasi garis vektor a.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Medan Nol Lokal vs Fluks Terkurung Non-Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.D: makna fisis mengapa lintasan luar tetap 'mengetahui' fluks dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat perbedaan medan nol lokal vs fluks terkurung non-lokal untuk sistem potensial vektor di dalam dan di luar solenoida panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 7.D membahas makna fisis mengapa lintasan luar tetap 'mengetahui' fluks dalam lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan perbedaan medan nol lokal vs fluks terkurung non-lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 7.D: evaluasi makna fisis mengapa lintasan luar tetap 'mengetahui' fluks dalam lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua lintasan yang mengapit solenoida dari kiri dan kanan masing-masing menerima beda fase proporsional terhadap Phi_B = int A . dl meskipun keduanya berada di zona B = 0. Latihan: Jika arus solenoida dihentikan hingga B = 0, apa yang terjadi pada A_phi luar? Jawaban: A_phi luar ikut turun menjadi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 7.D pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Purcell dan Morin (2013), Bab 6.4 (Bab 7.D, perbedaan medan nol lokal vs fluks terkurung non-lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan perbedaan medan nol lokal vs fluks terkurung non-lokal.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Singkat Efek Aharonov-Bohm</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 7.E: peran fisik potensial vektor dalam interferensi elektron kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode pengantar singkat efek aharonov-bohm sepanjang kajian potensial vektor di dalam dan di luar solenoida panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 7.E ialah peran fisik potensial vektor dalam interferensi elektron kuantum serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi pengantar singkat efek aharonov-bohm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 7.E: terapkan curl atau integral pada peran fisik potensial vektor dalam interferensi elektron kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam eksperimen celah ganda dengan solenoida mikroskopis di belakang celah, pergeseran fase gelombang elektron adalah delta phi = (q/hbar) Phi_B, membuktikan makna fisik langsung dari potensial vektor A. Latihan: Apakah penjelasan klasik gaya Lorentz dapat memprediksi pergeseran fase ini? Jawaban: Tidak, karena elektron hanya melewati wilayah dengan medan B = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 7.E mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1; Purcell dan Morin (2013), Bab 6.4 (Bab 7.E, pengantar singkat efek aharonov-bohm).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada pengantar singkat efek aharonov-bohm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Medan Magnet di Luar Solenoida Panjang Nyata dan Toroida</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan bentuk ideal Bab 7 dengan kebocoran medan nyata akibat panjang berhingga dan sudut lilitan.</p>
  <details>
  <summary><h3>A. Solenoida Panjang Berhingga sebagai Susunan Dipole</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.A: perkiraan medan balik di luar dekat bidang ekuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi solenoida panjang berhingga sebagai susunan dipole pada bahasan medan magnet di luar solenoida panjang nyata dan toroida.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 8.A: perkiraan medan balik di luar dekat bidang ekuator dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur solenoida panjang berhingga sebagai susunan dipole.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 8.A: periksa syarat r &gt;&gt; r' dalam perkiraan medan balik di luar dekat bidang ekuator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoida panjang L = 0,40 m dan radius R = 0,02 m membawa arus I = 2 A dengan n = 1000 /m memiliki momen dipol total m = N I pi R^2 = 1,005 A m^2; pada jarak r = 0,50 m di bidang tengah, medan balik sekitar 4,0e-7 T. Latihan: Bandingkan nilai itu dengan medan dalam solenoida. Jawaban: Sekitar 0,016% dari medan dalam 2,513e-3 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 8.A tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3; Jackson (1999), Bab 5.5 (Bab 8.A, solenoida panjang berhingga sebagai susunan dipole).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan solenoida panjang berhingga sebagai susunan dipole.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Bocor Melalui Dinding Solenoida Pendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.B: analisis garis medan kembali dari kutub utara ke selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat fluks bocor melalui dinding solenoida pendek untuk sistem medan magnet di luar solenoida panjang nyata dan toroida.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 8.B membahas analisis garis medan kembali dari kutub utara ke selatan lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan fluks bocor melalui dinding solenoida pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 8.B: evaluasi analisis garis medan kembali dari kutub utara ke selatan lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solenoida pendek L/D = 1, sekitar setengah fluks yang dibangkitkan di bidang tengah keluar sebelum mencapai ujung kumparan. Latihan: Langkah desain paling efektif untuk menekan rasio fluks bocor di luar solenoida? Jawaban: Memperbesar rasio L/D atau menutup lintasan fluks dengan inti magnetik toroidal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 8.B pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3; Jackson (1999), Bab 5.5 (Bab 8.B, fluks bocor melalui dinding solenoida pendek).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada fluks bocor melalui dinding solenoida pendek.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Vektor di Luar Toroida Tipis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.C: hubungan dengan komponen loop arus satu lilitan keliling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode potensial vektor di luar toroida tipis sepanjang kajian medan magnet di luar solenoida panjang nyata dan toroida.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 8.C ialah hubungan dengan komponen loop arus satu lilitan keliling serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi potensial vektor di luar toroida tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 8.C: terapkan curl atau integral pada hubungan dengan komponen loop arus satu lilitan keliling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toroida rata-rata radius R_0 = 0,10 m berarus I = 3 A tanpa lilitan balik bertindak di ruang luar sebagai satu lingkaran arus radius 0,10 m dengan momen dipol m = pi R_0^2 I = 0,0942 A m^2. Latihan: Bagaimana cara menghilangkan dipol luar parasit tersebut? Jawaban: Menarik kabel balik menyusuri lingkaran keliling toroida ke arah berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 8.C mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3; Jackson (1999), Bab 5.5 (Bab 8.C, potensial vektor di luar toroida tipis).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di potensial vektor di luar toroida tipis.</p>
  </details>
  <details>
  <summary><h3>D. Perisai Medan Bocor Menggunakan Kaleng Mu-Metal (Konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.D: pengalihan garis medan menuju jalur reluktansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil perisai medan bocor menggunakan kaleng mu-metal (konseptual) terhadap model medan magnet di luar solenoida panjang nyata dan toroida.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 8.D membedah pengalihan garis medan menuju jalur reluktansi rendah beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun perisai medan bocor menggunakan kaleng mu-metal (konseptual).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 8.D: verifikasi gauge kemudian selesaikan pengalihan garis medan menuju jalur reluktansi rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk instrumen sensitif di luar solenoida panjang, perisai permeabilitas tinggi mereduksi medan bocor sisa dari orde mikrotesla ke puluhan nanotesla. Latihan: Apakah buku ini membahas kurva saturasi dan histeresis perisai mu-metal? Jawaban: Tidak, detail bahan magnetik dibahas di rumpun EM dalam Bahan Magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3; Jackson (1999), Bab 5.5 (Bab 8.D, perisai medan bocor menggunakan kaleng mu-metal (konseptual)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di perisai medan bocor menggunakan kaleng mu-metal (konseptual).</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Eksperimental Medan Luar Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 8.E: pengukuran menggunakan magnetometer fluxgate atau Hall sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah pemeriksaan eksperimental medan luar solenoida dalam konteks medan magnet di luar solenoida panjang nyata dan toroida.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 8.E mengangkat pengukuran menggunakan magnetometer fluxgate atau Hall sensitif dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk pemeriksaan eksperimental medan luar solenoida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 8.E: substitusi koordinat guna memperoleh pengukuran menggunakan magnetometer fluxgate atau Hall sensitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di luar solenoida L = 1,0 m berarus 1 A (B_dalam = 1,257 mT), probe Hall pada jarak s = 0,10 m di tengah mencatat B_luar &lt; 0,01 mT, mengonfirmasi prediksi pendekatan ideal dalam batas sensitivitas alat. Latihan: Mengapa posisi tepat di ujung solenoida memberikan B_luar jauh lebih besar? Jawaban: Karena garis medan membelok tajam keluar di daerah kutub.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.3; Jackson (1999), Bab 5.5 (Bab 8.E, pemeriksaan eksperimental medan luar solenoida).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam pemeriksaan eksperimental medan luar solenoida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Potensial Vektor Cincin Arus Lingkaran dan Solusi Eksak</h2></summary>
<p><strong>Catatan:</strong> Menghitung potensial vektor satu loop arus lingkaran secara analitik penuh sebagai pintu masuk ekspansi multipol.</p>
  <details>
  <summary><h3>A. Simetri Aksial dan Integral Lengkap A_phi(r, theta)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.A: formulasi integral eliptik dari keliling cincin radius a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode simetri aksial dan integral lengkap a_phi(r, theta) sepanjang kajian potensial vektor cincin arus lingkaran dan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 9.A ialah formulasi integral eliptik dari keliling cincin radius a serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi simetri aksial dan integral lengkap a_phi(r, theta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 9.A: terapkan curl atau integral pada formulasi integral eliptik dari keliling cincin radius a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cincin radius a membawa arus tunak I di bidang xy; karena simetri azimut, A hanya memiliki komponen A_phi(r, theta) yang ditulis dalam fungsi integral eliptik lengkap K(k) dan E(k). Latihan: Di sumbu z (theta = 0), berapa nilai A_phi? Jawaban: 0 T m karena jarak semua elemen arus simetris saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 9.A mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.5; Griffiths (2024), Bab 5.4.3 (Bab 9.A, simetri aksial dan integral lengkap a_phi(r, theta)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di simetri aksial dan integral lengkap a_phi(r, theta).</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Medan Dekat Pusat Cincin (r &lt;&lt; a)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.B: deret Taylor menghasilkan A_phi ~ (mu_0 I r sin theta)/(4a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil aproksimasi medan dekat pusat cincin (r &lt;&lt; a) terhadap model potensial vektor cincin arus lingkaran dan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 9.B membedah deret Taylor menghasilkan A_phi ~ (mu_0 I r sin theta)/(4a) beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun aproksimasi medan dekat pusat cincin (r &lt;&lt; a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 9.B: verifikasi gauge kemudian selesaikan deret Taylor menghasilkan A_phi ~ (mu_0 I r sin theta)/(4a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cincin radius a = 0,10 m berarus I = 5,0 A, medan pusat B_0 = mu_0 I/(2a) = 3,142e-5 T; pada r = 0,01 m di bidang xy (sin theta = 1), A_phi ~ 1,571e-7 T m. Latihan: Berapa galat orde kuadrat jika r/a = 0,1? Jawaban: Sekitar orde (r/a)^2 = 1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.5; Griffiths (2024), Bab 5.4.3 (Bab 9.B, aproksimasi medan dekat pusat cincin (r &lt;&lt; a)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam aproksimasi medan dekat pusat cincin (r &lt;&lt; a).</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Medan Jauh Cincin (r &gt;&gt; a)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.C: pengurangan ke bentuk potensial dipol m = I pi a^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah aproksimasi medan jauh cincin (r &gt;&gt; a) dalam konteks potensial vektor cincin arus lingkaran dan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 9.C mengangkat pengurangan ke bentuk potensial dipol m = I pi a^2 dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk aproksimasi medan jauh cincin (r &gt;&gt; a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 9.C: substitusi koordinat guna memperoleh pengurangan ke bentuk potensial dipol m = I pi a^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cincin yang sama (a = 0,10 m, I = 5,0 A, m = 0,1571 A m^2), pada jarak r = 1,0 m di bidang ekuator (theta = 90 derajat), A_phi = (mu_0 m)/(4pi r^2) = 1,571e-8 T m. Latihan: Berapa besar medan B di titik tersebut? Jawaban: B_theta = (mu_0 m)/(4pi r^3) = 1,571e-8 T.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.5; Griffiths (2024), Bab 5.4.3 (Bab 9.C, aproksimasi medan jauh cincin (r &gt;&gt; a)).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan aproksimasi medan jauh cincin (r &gt;&gt; a).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung B_r dan B_theta dari Curl A_phi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.D: turunan parsial bola (1/r sin theta) d(A_phi sin theta)/dtheta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi menghitung b_r dan b_theta dari curl a_phi pada bahasan potensial vektor cincin arus lingkaran dan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 9.D: turunan parsial bola (1/r sin theta) d(A_phi sin theta)/dtheta dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur menghitung b_r dan b_theta dari curl a_phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 9.D: periksa syarat r &gt;&gt; r' dalam turunan parsial bola (1/r sin theta) d(A_phi sin theta)/dtheta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menerapkan curl koordinat bola pada A_phi(r, theta) menghasilkan dua komponen B_r dan B_theta yang memetakan pola garis medan cincin secara eksak di seluruh ruang. Latihan: Mengapa komponen B_phi selalu nol pada cincin arus tunggal? Jawaban: Karena A_phi tidak bergantung sudut phi dan komponen A_r, A_theta bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 9.D tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.5; Griffiths (2024), Bab 5.4.3 (Bab 9.D, menghitung b_r dan b_theta dari curl a_phi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada menghitung b_r dan b_theta dari curl a_phi.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Kontur Equipotensial s A_phi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 9.E: plot garis medan magnet cincin arus sebagai kurva tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat visualisasi kontur equipotensial s a_phi untuk sistem potensial vektor cincin arus lingkaran dan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 9.E membahas plot garis medan magnet cincin arus sebagai kurva tingkat lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan visualisasi kontur equipotensial s a_phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 9.E: evaluasi plot garis medan magnet cincin arus sebagai kurva tingkat lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kurva dengan nilai r sin(theta) A_phi konstan langsung membentuk garis medan magnet tertutup yang menembus cincin dan kembali melalui ruang luar. Latihan: Apa nama fungsi skalar psi = s A_phi dalam dinamika fluida dan magnetohydrodinamika? Jawaban: Fungsi fluks magnetik Stokes.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 9.E pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Jackson (1999), Bab 5.5; Griffiths (2024), Bab 5.4.3 (Bab 9.E, visualisasi kontur equipotensial s a_phi).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di visualisasi kontur equipotensial s a_phi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ekspansi Multipol Potensial Vektor Magnetik</h2></summary>
<p><strong>Catatan:</strong> Menguraikan A(r) pada jarak jauh r &gt;&gt; r' menjadi deret teratur: monopol, dipol, kuadrupol, dan seterusnya.</p>
  <details>
  <summary><h3>A. Deret Polinomial Legendre untuk 1/|r - r'|</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.A: ekspansi 1/|r - r'| = sum (r'^n / r^(n+1)) P_n(cos alpha).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah deret polinomial legendre untuk 1/|r - r'| dalam konteks ekspansi multipol potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 10.A mengangkat ekspansi 1/|r - r'| = sum (r'^n / r^(n+1)) P_n(cos alpha) dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk deret polinomial legendre untuk 1/|r - r'|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 10.A: substitusi koordinat guna memperoleh ekspansi 1/|r - r'| = sum (r'^n / r^(n+1)) P_n(cos alpha).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jarak observasi r = 1,0 m dari sumber berdiameter 0,04 m (r'/r = 0,02), suku monopol sebanding 1/r, dipol 1/r^2 (~0,02), dan kuadrupol 1/r^3 (~0,0004). Latihan: Suku orde ke berapa yang biasanya cukup untuk akurasi 1% pada r/r' = 50? Jawaban: Suku dipol (n = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 10.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Jackson (1999), Bab 5.6 (Bab 10.A, deret polinomial legendre untuk 1/|r - r'|).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada deret polinomial legendre untuk 1/|r - r'|.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Suku Monopol Magnetik Selalu Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.B: pembuktian int_C dl' = 0 untuk setiap loop arus tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi bukti suku monopol magnetik selalu nol pada bahasan ekspansi multipol potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 10.B: pembuktian int_C dl' = 0 untuk setiap loop arus tertutup dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur bukti suku monopol magnetik selalu nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 10.B: periksa syarat r &gt;&gt; r' dalam pembuktian int_C dl' = 0 untuk setiap loop arus tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suku n = 0 dari ekspansi potensial vektor sebanding dengan I int_C dl'; karena integral perpindahan vektor sepanjang lintasan tertutup selalu nol, suku monopol magnetik lenyap secara eksak. Latihan: Bagaimana pembuktian yang sama berlaku untuk distribusi arus volume J? Jawaban: Melalui syarat div J = 0 sehingga integral volume J dtau' = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 10.B tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Jackson (1999), Bab 5.6 (Bab 10.B, bukti suku monopol magnetik selalu nol).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di bukti suku monopol magnetik selalu nol.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Suku Dipol A_dip(r)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.C: rumus universal A_dip = (mu_0 / 4pi) (m x r_hat) / r^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat penurunan suku dipol a_dip(r) untuk sistem ekspansi multipol potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 10.C membahas rumus universal A_dip = (mu_0 / 4pi) (m x r_hat) / r^2 lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan penurunan suku dipol a_dip(r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 10.C: evaluasi rumus universal A_dip = (mu_0 / 4pi) (m x r_hat) / r^2 lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap loop arus datar berbentuk lingkaran, persegi, maupun segitiga menghasilkan potensial vektor medan jauh identik selama momen dipol m = I a sama. Latihan: Sebuah persegi sisi 0,10 m berarus 2 A memiliki m berapa? Jawaban: m = 2 x 0,01 = 0,02 A m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 10.C pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Jackson (1999), Bab 5.6 (Bab 10.C, penurunan suku dipol a_dip(r)).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di penurunan suku dipol a_dip(r).</p>
  </details>
  <details>
  <summary><h3>D. Suku Kuadrupol dan Kapan Dipol Menjadi Nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.D: konfigurasi dua loop berlawanan arah (kumparan anti-Helmholtz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode suku kuadrupol dan kapan dipol menjadi nol sepanjang kajian ekspansi multipol potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 10.D ialah konfigurasi dua loop berlawanan arah (kumparan anti-Helmholtz) serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi suku kuadrupol dan kapan dipol menjadi nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 10.D: terapkan curl atau integral pada konfigurasi dua loop berlawanan arah (kumparan anti-Helmholtz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua loop sejajar terpisah kecil dengan arus sama besar dan berlawanan arah memiliki m_total = m_1 - m_2 = 0; medan jauhnya didominasi suku kuadrupol dengan peluruhan A ~ 1/r^3 dan B ~ 1/r^4. Latihan: Sebutkan aplikasi laboratorium utama kumparan anti-Helmholtz. Jawaban: Pembentukan gradien medan magnet untuk perangkap atom magnetik (MOT).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 10.D mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Jackson (1999), Bab 5.6 (Bab 10.D, suku kuadrupol dan kapan dipol menjadi nol).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam suku kuadrupol dan kapan dipol menjadi nol.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Multipol Listrik vs Multipol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 10.E: ketiadaan suku 1/r pada potensial vektor magnetostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil perbandingan multipol listrik vs multipol magnetik terhadap model ekspansi multipol potensial vektor magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 10.E membedah ketiadaan suku 1/r pada potensial vektor magnetostatik beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun perbandingan multipol listrik vs multipol magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 10.E: verifikasi gauge kemudian selesaikan ketiadaan suku 1/r pada potensial vektor magnetostatik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Potensial elektrostatik diawali suku monopol (V ~ 1/r), sedangkan potensial magnetostatik diawali suku dipol (A ~ 1/r^2, B ~ 1/r^3). Latihan: Berapa laju peluruhan medan magnet dipol terhadap jarak? Jawaban: Berbanding terbalik dengan pangkat tiga jarak (1/r^3).</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 10.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Jackson (1999), Bab 5.6 (Bab 10.E, perbandingan multipol listrik vs multipol magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan perbandingan multipol listrik vs multipol magnetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Momen Dipol Magnetik dan Medan B dari Dipol Murni</h2></summary>
<p><strong>Catatan:</strong> Menganalisis secara lengkap struktur medan magnet dipol di seluruh sudut ruang.</p>
  <details>
  <summary><h3>A. Definisi Vektor Momen Dipol m untuk Loop Datar dan Tak Datar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.A: integral m = (1/2) I int r' x dl' untuk loop sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat definisi vektor momen dipol m untuk loop datar dan tak datar untuk sistem momen dipol magnetik dan medan b dari dipol murni.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 11.A membahas integral m = (1/2) I int r' x dl' untuk loop sembarang lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan definisi vektor momen dipol m untuk loop datar dan tak datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 11.A: evaluasi integral m = (1/2) I int r' x dl' untuk loop sembarang lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop segitiga siku-siku dengan alas 0,08 m dan tinggi 0,06 m (luas 2,4e-3 m^2) berarus 5,0 A memiliki m = 1,20e-2 A m^2 tegak lurus bidang segitiga. Latihan: Jika loop tertekuk tidak rata, bagaimana m ditentukan? Jawaban: Sebagai penjumlahan vektor luas proyeksi pada sumbu x, y, dan z.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 11.A pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Purcell dan Morin (2013), Bab 6.5 (Bab 11.A, definisi vektor momen dipol m untuk loop datar dan tak datar).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam definisi vektor momen dipol m untuk loop datar dan tak datar.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Medan Dipol B_dip dalam Koordinat Bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.B: B(r, theta) = (mu_0 m / 4pi r^3)(2 cos theta r_hat + sin theta theta_hat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode penurunan medan dipol b_dip dalam koordinat bola sepanjang kajian momen dipol magnetik dan medan b dari dipol murni.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 11.B ialah B(r, theta) = (mu_0 m / 4pi r^3)(2 cos theta r_hat + sin theta theta_hat) serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi penurunan medan dipol b_dip dalam koordinat bola.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 11.B: terapkan curl atau integral pada B(r, theta) = (mu_0 m / 4pi r^3)(2 cos theta r_hat + sin theta theta_hat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dipol m = 0,50 A m^2 pada jarak r = 0,20 m, di sumbu kutub (theta = 0) diperoleh B = 1,250e-5 T, sedangkan di ekuator (theta = 90 derajat) B = 6,250e-6 T. Latihan: Berapa rasio kuat medan di kutub terhadap di ekuator pada jarak sama? Jawaban: Tepat 2 banding 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 11.B mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Purcell dan Morin (2013), Bab 6.5 (Bab 11.B, penurunan medan dipol b_dip dalam koordinat bola).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan penurunan medan dipol b_dip dalam koordinat bola.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Bebas Koordinat Medan Dipol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.C: B_dip(r) = (mu_0 / 4pi r^3)[3(m . r_hat) r_hat - m].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil bentuk bebas koordinat medan dipol terhadap model momen dipol magnetik dan medan b dari dipol murni.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 11.C membedah B_dip(r) = (mu_0 / 4pi r^3)[3(m . r_hat) r_hat - m] beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun bentuk bebas koordinat medan dipol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 11.C: verifikasi gauge kemudian selesaikan B_dip(r) = (mu_0 / 4pi r^3)[3(m . r_hat) r_hat - m].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghindari singularitas koordinat bola di sumbu kutub; saat m = (0, 0, 1) A m^2 dan titik uji pada r_hat = (1, 0, 0), kurung bernilai -m sehingga B berarah -z. Latihan: Periksa besar vektor B ketika m sejajar dengan r_hat. Jawaban: 3m - m = 2m, cocok dengan komponen 2 cos(0) di sumbu kutub.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 11.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Purcell dan Morin (2013), Bab 6.5 (Bab 11.C, bentuk bebas koordinat medan dipol).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada bentuk bebas koordinat medan dipol.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Garis Medan Dipol r = r_max sin^2(theta)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.D: penurunan persamaan garis fluks melalui dr / (r dtheta) = B_r / B_theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah bentuk garis medan dipol r = r_max sin^2(theta) dalam konteks momen dipol magnetik dan medan b dari dipol murni.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 11.D mengangkat penurunan persamaan garis fluks melalui dr / (r dtheta) = B_r / B_theta dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk bentuk garis medan dipol r = r_max sin^2(theta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 11.D: substitusi koordinat guna memperoleh penurunan persamaan garis fluks melalui dr / (r dtheta) = B_r / B_theta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan r = R_eq sin^2(theta) menunjukkan bahwa garis medan meninggalkan kutub utara (theta = 0), memuncak di ekuator (theta = 90 derajat), dan masuk kembali ke kutub selatan. Latihan: Pada sudut polar berapa komponen B_r sama besar dengan B_theta? Jawaban: Saat tan(theta) = 2, yakni theta sekitar 63,4 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Purcell dan Morin (2013), Bab 6.5 (Bab 11.D, bentuk garis medan dipol r = r_max sin^2(theta)).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di bentuk garis medan dipol r = r_max sin^2(theta).</p>
  </details>
  <details>
  <summary><h3>E. Suku Delta Dirac di Titik Asal Dipol Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 11.E: penjelasan B_dip mengandung (2 mu_0 / 3) m delta^3(r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi suku delta dirac di titik asal dipol ideal pada bahasan momen dipol magnetik dan medan b dari dipol murni.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 11.E: penjelasan B_dip mengandung (2 mu_0 / 3) m delta^3(r) dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur suku delta dirac di titik asal dipol ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 11.E: periksa syarat r &gt;&gt; r' dalam penjelasan B_dip mengandung (2 mu_0 / 3) m delta^3(r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dipol fisik berjari-jari kecil, medan di dalam loop sangat kuat dan searah m; saat ukuran diambil nol, medan dalam menjadi fungsi delta Dirac yang penting pada interaksi hiperhalus atom hidrogen. Latihan: Di mana sifat medan dalam ini berperan krusial? Jawaban: Pada garis spektral 21 cm hidrogen dalam astrofisika.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 11.E tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.3; Purcell dan Morin (2013), Bab 6.5 (Bab 11.E, suku delta dirac di titik asal dipol ideal).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di suku delta dirac di titik asal dipol ideal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Gaya, Torsi, dan Energi Potensial Dipol Magnetik</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana kompas, motor sederhana, dan perangkap magnetik bekerja pada dipol m.</p>
  <details>
  <summary><h3>A. Torsi pada Dipol dalam Medan Seragam tau = m x B</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.A: keseimbangan stabil (theta = 0) dan tak stabil (theta = 180 derajat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil torsi pada dipol dalam medan seragam tau = m x b terhadap model gaya, torsi, dan energi potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 12.A membedah keseimbangan stabil (theta = 0) dan tak stabil (theta = 180 derajat) beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun torsi pada dipol dalam medan seragam tau = m x b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 12.A: verifikasi gauge kemudian selesaikan keseimbangan stabil (theta = 0) dan tak stabil (theta = 180 derajat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarum kompas bermomen m = 0,04 A m^2 berada pada sudut 30 derajat terhadap medan Bumi B = 5,0e-5 T; torsi pemulih yang bekerja adalah tau = 0,04 x 5e-5 x 0,5 = 1,0e-6 N m. Latihan: Pada orientasi mana torsi bernilai nol tetapi tidak stabil? Jawaban: Saat m berlawanan arah penuh dengan B (theta = 180 derajat).</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 12.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1.2; Sadiku (2018), Bab 8.5 (Bab 12.A, torsi pada dipol dalam medan seragam tau = m x b).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di torsi pada dipol dalam medan seragam tau = m x b.</p>
  </details>
  <details>
  <summary><h3>B. Energi Potensial Orientasi U = -m . B</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.B: usaha memutar dipol dari posisi sejajar ke tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah energi potensial orientasi u = -m . b dalam konteks gaya, torsi, dan energi potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 12.B mengangkat usaha memutar dipol dari posisi sejajar ke tegak lurus dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk energi potensial orientasi u = -m . b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 12.B: substitusi koordinat guna memperoleh usaha memutar dipol dari posisi sejajar ke tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 0,20 A m^2 di dalam B = 0,40 T, energi di posisi sejajar U = -0,08 J dan di posisi berlawanan U = +0,08 J; kerja yang diperlukan untuk membalik arah dipol adalah 0,16 J. Latihan: Di orientasi mana energi potensial dipol mencapai minimum? Jawaban: Saat sudut antara m dan B adalah 0 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1.2; Sadiku (2018), Bab 8.5 (Bab 12.B, energi potensial orientasi u = -m . b).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di energi potensial orientasi u = -m . b.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Neto pada Dipol di Medan Tak Seragam F = grad(m . B)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.C: mengapa dipol ditarik ke wilayah medan lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi gaya neto pada dipol di medan tak seragam f = grad(m . b) pada bahasan gaya, torsi, dan energi potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 12.C: mengapa dipol ditarik ke wilayah medan lebih kuat dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur gaya neto pada dipol di medan tak seragam f = grad(m . b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 12.C: periksa syarat r &gt;&gt; r' dalam mengapa dipol ditarik ke wilayah medan lebih kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gradien medan dB_z/dz = 20 T/m, sebuah dipol m_z = 0,05 A m^2 mengalami gaya neto F_z = 0,05 x 20 = 1,0 N ke arah peningkatan medan. Latihan: Mengapa magnet seragam sempurna tidak menarik sepotong jarum secara translasi? Jawaban: Karena gradien medan bernilai nol sehingga gaya neto translasi F = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 12.C tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1.2; Sadiku (2018), Bab 8.5 (Bab 12.C, gaya neto pada dipol di medan tak seragam f = grad(m . b)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam gaya neto pada dipol di medan tak seragam f = grad(m . b).</p>
  </details>
  <details>
  <summary><h3>D. Interaksi Gaya antara Dua Dipol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.D: ketergantungan gaya tarik/tolak sebagai 1/r^4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat interaksi gaya antara dua dipol magnetik untuk sistem gaya, torsi, dan energi potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 12.D membahas ketergantungan gaya tarik/tolak sebagai 1/r^4 lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan interaksi gaya antara dua dipol magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 12.D: evaluasi ketergantungan gaya tarik/tolak sebagai 1/r^4 lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dipol sejajar sepanjang sumbu sama menghasilkan gaya tarik-menarik F = 3 mu_0 m_1 m_2 / (2pi r^4); jika jarak dilipatgandakan dua kali, gaya menyusut menjadi seperenam belas. Latihan: Apa yang terjadi jika salah satu magnet dibalik 180 derajat? Jawaban: Gaya berubah menjadi tolak-menolak dengan besar sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 12.D pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1.2; Sadiku (2018), Bab 8.5 (Bab 12.D, interaksi gaya antara dua dipol magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan interaksi gaya antara dua dipol magnetik.</p>
  </details>
  <details>
  <summary><h3>E. Osilasi Harmonik Sederhana Jarum Kompas</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 12.E: periode osilasi T = 2pi sqrt(I_inersia / m B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode osilasi harmonik sederhana jarum kompas sepanjang kajian gaya, torsi, dan energi potensial dipol magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 12.E ialah periode osilasi T = 2pi sqrt(I_inersia / m B) serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi osilasi harmonik sederhana jarum kompas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 12.E: terapkan curl atau integral pada periode osilasi T = 2pi sqrt(I_inersia / m B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarum kompas dengan momen inersia 2,0e-6 kg m^2 dan m = 0,04 A m^2 di medan Bumi 5,0e-5 T berosilasi dengan periode T = 2pi sqrt(2e-6 / 2e-6) = 6,28 s. Latihan: Bagaimana cara mengukur kuat medan Bumi lokal dari periode osilasi jarum? Jawaban: Gunakan B = 4pi^2 I_inersia / (m T^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 12.E mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1.2; Sadiku (2018), Bab 8.5 (Bab 12.E, osilasi harmonik sederhana jarum kompas).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada osilasi harmonik sederhana jarum kompas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Model Dipol Magnetik Bumi dan Pemandu Kompas</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan rumus dipol Bab 11-12 untuk memetakan struktur medan geomagnetik Bumi.</p>
  <details>
  <summary><h3>A. Parameter Utama Dipol Geomagnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.A: momen dipol Bumi sekitar 8,0 x 10^22 A m^2 dan jari-jari 6371 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi parameter utama dipol geomagnetik pada bahasan model dipol magnetik bumi dan pemandu kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 13.A: momen dipol Bumi sekitar 8,0 x 10^22 A m^2 dan jari-jari 6371 km dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur parameter utama dipol geomagnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 13.A: periksa syarat r &gt;&gt; r' dalam momen dipol Bumi sekitar 8,0 x 10^22 A m^2 dan jari-jari 6371 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ekuator magnetik (r = 6,371e6 m), rumus B_eq = mu_0 m/(4pi r^3) menghasilkan sekitar 3,09e-5 T (30,9 uT), dan di kutub magnetik sekitar 61,8 uT. Latihan: Ke mana arah kutub selatan magnetik sejati dari Bumi? Jawaban: Berada di dekat kutub utara geografis Bumi.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 13.A tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.5; Griffiths (2024), Bab 5.4.3 (Bab 13.A, parameter utama dipol geomagnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan parameter utama dipol geomagnetik.</p>
  </details>
  <details>
  <summary><h3>B. Sudut Inklinasi dan Deklinasi Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.B: relasi sudut celup tan(I_dip) = 2 tan(lintang magnetik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat sudut inklinasi dan deklinasi magnetik untuk sistem model dipol magnetik bumi dan pemandu kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 13.B membahas relasi sudut celup tan(I_dip) = 2 tan(lintang magnetik) lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan sudut inklinasi dan deklinasi magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 13.B: evaluasi relasi sudut celup tan(I_dip) = 2 tan(lintang magnetik) lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintang magnetik 45 derajat utara, tan(I_dip) = 2 sehingga sudut inklinasi medan Bumi sekitar 63,4 derajat menunjuk ke bawah tanah. Latihan: Di mana nilai sudut inklinasi tepat 0 derajat? Jawaban: Di ekuator magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 13.B pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.5; Griffiths (2024), Bab 5.4.3 (Bab 13.B, sudut inklinasi dan deklinasi magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada sudut inklinasi dan deklinasi magnetik.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Jarum Kompas Hanya Membaca Komponen Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.C: efek pemberat dan poros vertikal terhadap komponen B_z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode mengapa jarum kompas hanya membaca komponen horizontal sepanjang kajian model dipol magnetik bumi dan pemandu kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 13.C ialah efek pemberat dan poros vertikal terhadap komponen B_z serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi mengapa jarum kompas hanya membaca komponen horizontal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 13.C: terapkan curl atau integral pada efek pemberat dan poros vertikal terhadap komponen B_z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintang tinggi dekat kutub, komponen horizontal B_h mengecil sehingga torsi pemulih kompas melemah drastis. Latihan: Apa peran deklinasi magnetik dalam navigasi peta? Jawaban: Mengoreksi selisih sudut antara utara magnetik dan utara geografis sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 13.C mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.5; Griffiths (2024), Bab 5.4.3 (Bab 13.C, mengapa jarum kompas hanya membaca komponen horizontal).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di mengapa jarum kompas hanya membaca komponen horizontal.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Medan Lokal dari Arus Listrik DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.D: superposisi medan kabel listrik kendaraan terhadap medan Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil gangguan medan lokal dari arus listrik dc terhadap model model dipol magnetik bumi dan pemandu kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 13.D membedah superposisi medan kabel listrik kendaraan terhadap medan Bumi beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun gangguan medan lokal dari arus listrik dc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 13.D: verifikasi gauge kemudian selesaikan superposisi medan kabel listrik kendaraan terhadap medan Bumi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel starter mobil berarus 100 A pada jarak 0,5 m menghasilkan medan 40 uT yang sebanding dengan medan Bumi sehingga dapat membelokkan kompas hingga 45 derajat. Latihan: Bagaimana meminimalkan kesalahan kompas di dalam pesawat atau kapal? Jawaban: Melakukan kalibrasi kompas dan menjauhkan sensor dari rel arus tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 13.D.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.5; Griffiths (2024), Bab 5.4.3 (Bab 13.D, gangguan medan lokal dari arus listrik dc).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di gangguan medan lokal dari arus listrik dc.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Model Dipol Murni untuk Geomagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 13.E: komponen non-dipol dan angin matahari di magnetosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah keterbatasan model dipol murni untuk geomagnetisme dalam konteks model dipol magnetik bumi dan pemandu kompas.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 13.E mengangkat komponen non-dipol dan angin matahari di magnetosfer dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk keterbatasan model dipol murni untuk geomagnetisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 13.E: substitusi koordinat guna memperoleh komponen non-dipol dan angin matahari di magnetosfer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model dipol terpusat menjelaskan sekitar 90% medan di permukaan Bumi; sisanya meliputi anomali regional dan pergeseran lambat kutub magnetik sepanjang waktu. Latihan: Apa yang terjadi pada garis medan Bumi saat berinteraksi dengan angin matahari? Jawaban: Tertekan di sisi siang dan memanjang menjadi ekor magnet di sisi malam.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 13.E.</p>
  <h4>Keterkaitan</h4>
  <p>Purcell dan Morin (2013), Bab 6.5; Griffiths (2024), Bab 5.4.3 (Bab 13.E, keterbatasan model dipol murni untuk geomagnetisme).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam keterbatasan model dipol murni untuk geomagnetisme.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Magnet Permanen sebagai Himpunan Dipol Mikroskopis</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan secara kualitatif dan kuantitatif bagaimana magnet batang berperilaku setara kumpulan arus ikatan.</p>
  <details>
  <summary><h3>A. Momen Magnetik Elektron dan Spin sebagai Sumber</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.A: magneton Bohr mu_B = 9,274e-24 A m^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode momen magnetik elektron dan spin sebagai sumber sepanjang kajian magnet permanen sebagai himpunan dipol mikroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 14.A ialah magneton Bohr mu_B = 9,274e-24 A m^2 serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi momen magnetik elektron dan spin sebagai sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 14.A: terapkan curl atau integral pada magneton Bohr mu_B = 9,274e-24 A m^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu elektron menyumbang momen magnetik orde 1 magneton Bohr; dalam 1 cm^3 besi (~8,5e28 atom) dengan rata-rata 2 elektron tak berpasangan, momen totalnya sekitar 1,58e-3 A m^2. Latihan: Hitung magnetisasi saturasi M = m/V untuk contoh besi tersebut. Jawaban: Sekitar 1,58e6 A/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 14.A mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1-6.2; Purcell dan Morin (2013), Bab 11.4 (Bab 14.A, momen magnetik elektron dan spin sebagai sumber).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di momen magnetik elektron dan spin sebagai sumber.</p>
  </details>
  <details>
  <summary><h3>B. Model Dipol untuk Magnet Batang Pendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.B: kesetaraan magnet batang di jarak jauh dengan kumparan arus ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil model dipol untuk magnet batang pendek terhadap model magnet permanen sebagai himpunan dipol mikroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 14.B membedah kesetaraan magnet batang di jarak jauh dengan kumparan arus ekuivalen beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun model dipol untuk magnet batang pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 14.B: verifikasi gauge kemudian selesaikan kesetaraan magnet batang di jarak jauh dengan kumparan arus ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnet silinder neodymium volume 1,0e-6 m^3 dengan magnetisasi merata M = 1,0e6 A/m memiliki momen total m = M V = 1,0 A m^2; pada jarak 0,20 m di sumbu kutub menghasilkan B = 2,50e-5 T. Latihan: Berapa arus permukaan ekuivalen K_b di dinding samping silinder? Jawaban: K_b = M = 1,0e6 A/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1-6.2; Purcell dan Morin (2013), Bab 11.4 (Bab 14.B, model dipol untuk magnet batang pendek).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam model dipol untuk magnet batang pendek.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Magnet Batang Setara Solenoida Berarus</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.C: saling meniadakannya arus batas internal di antara domain sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah mengapa magnet batang setara solenoida berarus dalam konteks magnet permanen sebagai himpunan dipol mikroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 14.C mengangkat saling meniadakannya arus batas internal di antara domain sejajar dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk mengapa magnet batang setara solenoida berarus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 14.C: substitusi koordinat guna memperoleh saling meniadakannya arus batas internal di antara domain sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam magnet seragam, arus ikatan mikroskopis di sisi bersebelahan saling menghapus sehingga menyisakan arus permukaan makroskopis K_b = M yang identik dengan dinding solenoida ideal. Latihan: Di mana medan magnet paling kuat di dalam atau di luar magnet batang? Jawaban: Di dekat kutub dan di bagian dalam inti magnet.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 14.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1-6.2; Purcell dan Morin (2013), Bab 11.4 (Bab 14.C, mengapa magnet batang setara solenoida berarus).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan mengapa magnet batang setara solenoida berarus.</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan Fluks dan Pengukuran Momen Dipol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.D: teknik penarikan kumparan dan metode jarak jauh B ~ 1/r^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi kesetaraan fluks dan pengukuran momen dipol magnetik pada bahasan magnet permanen sebagai himpunan dipol mikroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 14.D: teknik penarikan kumparan dan metode jarak jauh B ~ 1/r^3 dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur kesetaraan fluks dan pengukuran momen dipol magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 14.D: periksa syarat r &gt;&gt; r' dalam teknik penarikan kumparan dan metode jarak jauh B ~ 1/r^3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengukur medan magnet B pada sumbu magnet batang di jarak r = 0,15 m (B = 59,3 uT) dan r = 0,30 m (B = 7,41 uT), rasio 8:1 membuktikan domain dipol berlaku dan memberi m = 1,0 A m^2. Latihan: Mengapa pengukuran terlalu dekat magnet (r ~ panjang magnet) gagal mengikuti 1/r^3? Jawaban: Karena suku kuadrupol dan oktupol masih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 14.D tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1-6.2; Purcell dan Morin (2013), Bab 11.4 (Bab 14.D, kesetaraan fluks dan pengukuran momen dipol magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada kesetaraan fluks dan pengukuran momen dipol magnetik.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Bahan Feromagnetik dan Histeresis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 14.E: demarkasi tegas menuju rumpun EM dalam Bahan Dielektrik dan Magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat batas cakupan terhadap bahan feromagnetik dan histeresis untuk sistem magnet permanen sebagai himpunan dipol mikroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 14.E membahas demarkasi tegas menuju rumpun EM dalam Bahan Dielektrik dan Magnetik lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan batas cakupan terhadap bahan feromagnetik dan histeresis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 14.E: evaluasi demarkasi tegas menuju rumpun EM dalam Bahan Dielektrik dan Magnetik lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 43 memperlakukan magnet permanen dengan magnetisasi tetap M sebagai himpunan dipol statik; kurva B-H, permeabilitas relatif, dan loop histeresis dibahas pada buku rumpun bahan. Latihan: Apakah arus ikatan permukaan K_b memanaskan magnet batang seperti arus kabel biasa? Jawaban: Tidak, karena berasal dari gerak orbital dan spin elektron tanpa hamburan resistif.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 14.E pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 6.1-6.2; Purcell dan Morin (2013), Bab 11.4 (Bab 14.E, batas cakupan terhadap bahan feromagnetik dan histeresis).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di batas cakupan terhadap bahan feromagnetik dan histeresis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Elektromagnet dan Aktuator Berbasis Dipol</h2></summary>
<p><strong>Catatan:</strong> Menerapkan konsep potensial vektor dan gaya dipol pada perangkat pemandu serta aktuator sederhana.</p>
  <details>
  <summary><h3>A. Elektromagnet Inti Udara sebagai Dipol Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.A: mengatur momen m = N I A secara elektronik lewat arus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah elektromagnet inti udara sebagai dipol terkendali dalam konteks aplikasi elektromagnet dan aktuator berbasis dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 15.A mengangkat mengatur momen m = N I A secara elektronik lewat arus DC dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk elektromagnet inti udara sebagai dipol terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 15.A: substitusi koordinat guna memperoleh mengatur momen m = N I A secara elektronik lewat arus DC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan N = 150 lilitan, luas 2,0e-3 m^2, dialiri I = 0,50 A membangkitkan m = 0,15 A m^2; menggandakan arus langsung menggandakan gaya dan torsi pada sensor tetangga. Latihan: Keuntungan elektromagnet dibandingkan magnet permanen dalam eksperimen laboratorium? Jawaban: Besar dan arah momen dipolnya dapat diubah atau dimatikan secara instan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 15.A.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.5-8.6; Griffiths (2024), Bab 6.1 (Bab 15.A, elektromagnet inti udara sebagai dipol terkendali).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada elektromagnet inti udara sebagai dipol terkendali.</p>
  </details>
  <details>
  <summary><h3>B. Desain Magnetorquer pada Satelit Kecil (CubeSat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.B: pembangkitan torsi pengendali sikap tau = m x B_Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi desain magnetorquer pada satelit kecil (cubesat) pada bahasan aplikasi elektromagnet dan aktuator berbasis dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 15.B: pembangkitan torsi pengendali sikap tau = m x B_Bumi dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur desain magnetorquer pada satelit kecil (cubesat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 15.B: periksa syarat r &gt;&gt; r' dalam pembangkitan torsi pengendali sikap tau = m x B_Bumi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satelit CubeSat membawa kumparan magnetorquer dengan m = 0,20 A m^2 di orbit rendah dengan medan Bumi 3,0e-5 T; torsi maksimum yang tersedia adalah 6,0e-6 N m. Latihan: Mengapa torsi magnetorquer tidak bisa mengendalikan sumbu yang sejajar dengan medan Bumi? Jawaban: Karena perkalian silang m x B tidak memiliki komponen sejajar B.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 15.B tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.5-8.6; Griffiths (2024), Bab 6.1 (Bab 15.B, desain magnetorquer pada satelit kecil (cubesat)).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di desain magnetorquer pada satelit kecil (cubesat).</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Pemandu Kompas Elektronik dan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.C: pembacaan tiga komponen medan dipol Bumi dengan koreksi kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat prinsip kerja pemandu kompas elektronik dan sensor untuk sistem aplikasi elektromagnet dan aktuator berbasis dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 15.C membahas pembacaan tiga komponen medan dipol Bumi dengan koreksi kemiringan lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan prinsip kerja pemandu kompas elektronik dan sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 15.C: evaluasi pembacaan tiga komponen medan dipol Bumi dengan koreksi kemiringan lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Magnetometer tiga sumbu mengukur B_x, B_y, dan B_z sehingga arah utara tetap dapat dihitung akurat walaupun perangkat miring terhadap permukaan tanah. Latihan: Faktor kalibrasi penting apa yang harus dihilangkan dari struktur perangkat? Jawaban: Gangguan medan hard-iron (magnet permanen internal).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 15.C pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.5-8.6; Griffiths (2024), Bab 6.1 (Bab 15.C, prinsip kerja pemandu kompas elektronik dan sensor).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di prinsip kerja pemandu kompas elektronik dan sensor.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Tolak pada Levitasi Magnetik Dipol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.D: stabilitas terbatas dan implikasi Teorema Earnshaw statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode gaya tolak pada levitasi magnetik dipol sepanjang kajian aplikasi elektromagnet dan aktuator berbasis dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 15.D ialah stabilitas terbatas dan implikasi Teorema Earnshaw statik serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi gaya tolak pada levitasi magnetik dipol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 15.D: terapkan curl atau integral pada stabilitas terbatas dan implikasi Teorema Earnshaw statik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dipol magnet permanen m = 1,0 A m^2 yang disusun vertikal saling tolak pada jarak z; meski gaya mampu menahan berat ringan, orientasi bebasnya tidak stabil tanpa pemandu mekanik. Latihan: Mengapa magnet permanen diam tidak bisa melayang stabil di vakum tanpa bantuan? Jawaban: Sesuai perluasan Teorema Earnshaw bagi medan tanpa sumber arus lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 15.D mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.5-8.6; Griffiths (2024), Bab 6.1 (Bab 15.D, gaya tolak pada levitasi magnetik dipol).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam gaya tolak pada levitasi magnetik dipol.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Jarak Aman Medan Magnetik pada Perangkat Medis</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 15.E: estimasi batas 5 Gauss (0,5 mT) menggunakan peluruhan dipol 1/r^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil evaluasi jarak aman medan magnetik pada perangkat medis terhadap model aplikasi elektromagnet dan aktuator berbasis dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 15.E membedah estimasi batas 5 Gauss (0,5 mT) menggunakan peluruhan dipol 1/r^3 beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun evaluasi jarak aman medan magnetik pada perangkat medis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 15.E: verifikasi gauge kemudian selesaikan estimasi batas 5 Gauss (0,5 mT) menggunakan peluruhan dipol 1/r^3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu elektromagnet memiliki momen dipol efektif 100 A m^2, medan turun di bawah batas 0,5 mT pada jarak sumbu r = (2 mu_0 m / (4pi x 5e-4))^(1/3) = 0,342 m. Latihan: Pada jarak berapa medan turun di bawah 50 uT? Jawaban: Sekitar 0,737 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 15.E.</p>
  <h4>Keterkaitan</h4>
  <p>Sadiku (2018), Bab 8.5-8.6; Griffiths (2024), Bab 6.1 (Bab 15.E, evaluasi jarak aman medan magnetik pada perangkat medis).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan evaluasi jarak aman medan magnetik pada perangkat medis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Potensial Vektor pada Arus Berputar dan Bola Bermuatan Berotasi</h2></summary>
<p><strong>Catatan:</strong> Memperluas penggunaan A ke distribusi arus permukaan kontinu dalam koordinat bola.</p>
  <details>
  <summary><h3>A. Momen Dipol Bola Berkulit Muatan Berotasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.A: pengintegralan cincin lintang K(theta) = sigma omega R sin theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat momen dipol bola berkulit muatan berotasi untuk sistem potensial vektor pada arus berputar dan bola bermuatan berotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 16.A membahas pengintegralan cincin lintang K(theta) = sigma omega R sin theta lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan momen dipol bola berkulit muatan berotasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 16.A: evaluasi pengintegralan cincin lintang K(theta) = sigma omega R sin theta lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cangkang bola radius R = 0,10 m bermuatan total Q = 1,0e-6 C berputar dengan kecepatan sudut omega = 100 rad/s menghasilkan momen dipol m = Q omega R^2 / 3 = 3,33e-7 A m^2. Latihan: Berapa nilai m jika muatan tersebar merata di seluruh volume bola pejal? Jawaban: m = Q omega R^2 / 5 = 2,00e-7 A m^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 16.A pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Contoh 5.11; Jackson (1999), Bab 5.6 (Bab 16.A, momen dipol bola berkulit muatan berotasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam momen dipol bola berkulit muatan berotasi.</p>
  </details>
  <details>
  <summary><h3>B. Medan Magnet Seragam di Dalam Cangkang Bola Berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.B: hasil eksak B_dalam = (2/3) mu_0 sigma omega R z_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode medan magnet seragam di dalam cangkang bola berputar sepanjang kajian potensial vektor pada arus berputar dan bola bermuatan berotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 16.B ialah hasil eksak B_dalam = (2/3) mu_0 sigma omega R z_hat serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi medan magnet seragam di dalam cangkang bola berputar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 16.B: terapkan curl atau integral pada hasil eksak B_dalam = (2/3) mu_0 sigma omega R z_hat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan ekspansi polinomial Legendre orde n = 1, potensial vektor di dalam cangkang tumbuh linear A_phi = (mu_0 R omega sigma / 3) r sin theta sehingga menghasilkan medan magnet seragam murni. Latihan: Bagaimana profil potensial vektor di luar cangkang bola tersebut? Jawaban: Berbentuk medan dipol murni (1/r^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 16.B mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Contoh 5.11; Jackson (1999), Bab 5.6 (Bab 16.B, medan magnet seragam di dalam cangkang bola berputar).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan medan magnet seragam di dalam cangkang bola berputar.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kontinuitas A_phi pada Permukaan Bola r = R</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.C: penyambungan solusi dalam (r/R) dan luar (R/r)^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil uji kontinuitas a_phi pada permukaan bola r = r terhadap model potensial vektor pada arus berputar dan bola bermuatan berotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 16.C membedah penyambungan solusi dalam (r/R) dan luar (R/r)^2 beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun uji kontinuitas a_phi pada permukaan bola r = r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 16.C: verifikasi gauge kemudian selesaikan penyambungan solusi dalam (r/R) dan luar (R/r)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di r = R, baik A_in maupun A_out bernilai (mu_0 R^2 omega sigma / 3) sin theta, memastikan kontinuitas potensial vektor pada permukaan bermuatan berputar. Latihan: Apakah medan B bersifat kontinu di permukaan cangkang bola berputar? Jawaban: Tidak, komponen tangensial B meloncat sebesar mu_0 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 16.C.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Contoh 5.11; Jackson (1999), Bab 5.6 (Bab 16.C, uji kontinuitas a_phi pada permukaan bola r = r).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada uji kontinuitas a_phi pada permukaan bola r = r.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Bola Berputar dengan Solenoida Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.D: mencocokkan keseragaman medan dalam dan perbedaan medan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah perbandingan bola berputar dengan solenoida ideal dalam konteks potensial vektor pada arus berputar dan bola bermuatan berotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 16.D mengangkat mencocokkan keseragaman medan dalam dan perbedaan medan luar dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk perbandingan bola berputar dengan solenoida ideal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 16.D: substitusi koordinat guna memperoleh mencocokkan keseragaman medan dalam dan perbedaan medan luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keduanya menghasilkan medan dalam yang seragam penuh; tetapi di luar solenoida ideal B = 0 sedangkan di luar cangkang bola berputar terdapat medan dipol murni. Latihan: Mengapa hal ini berguna dalam pemodelan magnetisme benda langit? Jawaban: Planet bermuatan atau berarus terkonveksi sering memiliki medan luar mendekati dipol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Contoh 5.11; Jackson (1999), Bab 5.6 (Bab 16.D, perbandingan bola berputar dengan solenoida ideal).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di perbandingan bola berputar dengan solenoida ideal.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Giromagnetik Klasik pada Benda Berotasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 16.E: hubungan universal m = (Q / 2M) L untuk rasio muatan terhadap massa seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi rasio giromagnetik klasik pada benda berotasi pada bahasan potensial vektor pada arus berputar dan bola bermuatan berotasi.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 16.E: hubungan universal m = (Q / 2M) L untuk rasio muatan terhadap massa seragam dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur rasio giromagnetik klasik pada benda berotasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 16.E: periksa syarat r &gt;&gt; r' dalam hubungan universal m = (Q / 2M) L untuk rasio muatan terhadap massa seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bagi cangkang bola atau bola pejal homogen bermuatan Q dan bermassa M dengan momentum sudut L, rasio m/L selalu bernilai Q/(2M). Latihan: Mengapa faktor-g elektron bernilai mendekati 2 kali nilai klasik ini? Jawaban: Karena spin elektron bersifat mekanika kuantum relativistik (persamaan Dirac).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 16.E tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4.1 dan Contoh 5.11; Jackson (1999), Bab 5.6 (Bab 16.E, rasio giromagnetik klasik pada benda berotasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di rasio giromagnetik klasik pada benda berotasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Penggunaan Potensial Vektor dan Dipol</h2></summary>
<p><strong>Catatan:</strong> Mendeteksi kekeliruan teknis yang sering terjadi saat menghitung A, curl, dan ekspansi multipol.</p>
  <details>
  <summary><h3>A. Salah Mengira A = 0 di Tempat B = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.A: studi kasus ruang luar solenoida panjang dan toroida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil salah mengira a = 0 di tempat b = 0 terhadap model kesalahan umum dalam penggunaan potensial vektor dan dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 17.A membedah studi kasus ruang luar solenoida panjang dan toroida beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun salah mengira a = 0 di tempat b = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 17.A: verifikasi gauge kemudian selesaikan studi kasus ruang luar solenoida panjang dan toroida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di luar solenoida ideal B = 0 namun A_phi = B_0 R^2 / (2s) tetap besar; mahasiswa yang menyetel A = 0 di luar melanggar kontinuitas batas di dinding solenoida. Latihan: Apa bukti paling sederhana bahwa A tidak bisa nol di seluruh ruang luar solenoida? Jawaban: Integral tertutup A . dl wajib sama dengan fluks dalam Phi_B != 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 17.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4; Sadiku (2018), Bab 7.7 (Bab 17.A, salah mengira a = 0 di tempat b = 0).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di salah mengira a = 0 di tempat b = 0.</p>
  </details>
  <details>
  <summary><h3>B. Menjumlahkan Skalar Komponen Vektor pada Ekspansi Dipol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.B: pentingnya arah m = I a dan produk silang m x r_hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah menjumlahkan skalar komponen vektor pada ekspansi dipol dalam konteks kesalahan umum dalam penggunaan potensial vektor dan dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 17.B mengangkat pentingnya arah m = I a dan produk silang m x r_hat dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk menjumlahkan skalar komponen vektor pada ekspansi dipol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 17.B: substitusi koordinat guna memperoleh pentingnya arah m = I a dan produk silang m x r_hat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua loop arus tegak lurus masing-masing m = 3 A m^2 dan m = 4 A m^2 menghasilkan momen resultan 5 A m^2, bukan 7 A m^2. Latihan: Apa akibat langsung jika arah normal loop terbalik? Jawaban: Tanda komponen vektor m berubah menjadi negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4; Sadiku (2018), Bab 7.7 (Bab 17.B, menjumlahkan skalar komponen vektor pada ekspansi dipol).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di menjumlahkan skalar komponen vektor pada ekspansi dipol.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Rumus Dipol pada Jarak Dekat (r ~ a)</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.C: perbandingan kesalahan aproksimasi dipol di r = 2a versus r = 10a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi menggunakan rumus dipol pada jarak dekat (r ~ a) pada bahasan kesalahan umum dalam penggunaan potensial vektor dan dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 17.C: perbandingan kesalahan aproksimasi dipol di r = 2a versus r = 10a dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur menggunakan rumus dipol pada jarak dekat (r ~ a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 17.C: periksa syarat r &gt;&gt; r' dalam perbandingan kesalahan aproksimasi dipol di r = 2a versus r = 10a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di sumbu cincin radius a, medan eksak adalah B_eksak = mu_0 I a^2 / (2(a^2+z^2)^(3/2)); pada z = a, pendekatan dipol menghasilkan galat terlalu besar 2^1,5 = 2,83 kali nilai sebenarnya. Latihan: Berapa persen galat pendekatan dipol di sumbu cincin pada z = 10 a? Jawaban: Sekitar 1,5% terlalu tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 17.C tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4; Sadiku (2018), Bab 7.7 (Bab 17.C, menggunakan rumus dipol pada jarak dekat (r ~ a)).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam menggunakan rumus dipol pada jarak dekat (r ~ a).</p>
  </details>
  <details>
  <summary><h3>D. Salah Mengambil Turunan Curl dalam Koordinat Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.D: penggunaan faktor skala h_r, h_theta, h_phi yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat salah mengambil turunan curl dalam koordinat lengkung untuk sistem kesalahan umum dalam penggunaan potensial vektor dan dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 17.D membahas penggunaan faktor skala h_r, h_theta, h_phi yang tepat lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan salah mengambil turunan curl dalam koordinat lengkung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 17.D: evaluasi penggunaan faktor skala h_r, h_theta, h_phi yang tepat lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam koordinat silinder, curl A komponen z adalah (1/s) d(s A_phi)/ds, bukan sekadar dA_phi/ds; melupakan faktor s merusak hasil B di luar solenoida. Latihan: Apa hasil keliru jika orang memakai dA_phi/ds untuk A_phi = C/s? Jawaban: Diperoleh -C/s^2 alih-alih nilai benar 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 17.D pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4; Sadiku (2018), Bab 7.7 (Bab 17.D, salah mengambil turunan curl dalam koordinat lengkung).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan salah mengambil turunan curl dalam koordinat lengkung.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Syarat Gauge Saat Menyelesaikan Poisson</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 17.E: kapan laplacian(A) = -mu_0 J sah dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode mengabaikan syarat gauge saat menyelesaikan poisson sepanjang kajian kesalahan umum dalam penggunaan potensial vektor dan dipol.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 17.E ialah kapan laplacian(A) = -mu_0 J sah dipakai serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi mengabaikan syarat gauge saat menyelesaikan poisson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 17.E: terapkan curl atau integral pada kapan laplacian(A) = -mu_0 J sah dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan Poisson vektor hanya setara dengan nabla x B = mu_0 J jika div(A) = 0 telah dipastikan terlebih dahulu. Latihan: Langkah perbaikan jika suatu solusi uji memiliki div A != 0? Jawaban: Lakukan transformasi gauge A' = A + grad(lambda) dengan laplacian(lambda) = -div A.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 17.E mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4; Sadiku (2018), Bab 7.7 (Bab 17.E, mengabaikan syarat gauge saat menyelesaikan poisson).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada mengabaikan syarat gauge saat menyelesaikan poisson.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Persamaan, dan Transisi ke Induksi Faraday</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh perangkat potensial vektor serta membuka hubungan waktu dA/dt pada Buku 44.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Rumus Potensial Vektor dan Dipol</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.A: ringkasan kawat, lembaran, solenoida, bola berputar, dan dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan formulasi tabel sintesis rumus potensial vektor dan dipol pada bahasan sintesis, peta persamaan, dan transisi ke induksi faraday.</p>
  <h4>Poin bahasan</h4>
  <p>Sorotan Bab 18.A: ringkasan kawat, lembaran, solenoida, bola berputar, dan dipol dengan verifikasi dimensi weber.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks Phi_B (Wb) dan permeabilitas mu_0 mengatur tabel sintesis rumus potensial vektor dan dipol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja Bab 18.A: periksa syarat r &gt;&gt; r' dalam ringkasan kawat, lembaran, solenoida, bola berputar, dan dipol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan: A_kawat = -(mu_0 I/2pi) ln(s/s_0); A_solenoida_luar = B R^2/(2s); A_dip = (mu_0/4pi)(m x r_hat)/r^2; B_dip di kutub = 2x di ekuator. Latihan: Hitung A_dip pada theta = 90 derajat jika m = 1 A m^2 dan r = 1 m. Jawaban: 1,00e-7 T m.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi rezim magnetostatika vakum; Bab 18.A tidak membahas histeresis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4 dan Bab 7.2; Jackson (1999), Bab 5.4-5.15 (Bab 18.A, tabel sintesis rumus potensial vektor dan dipol).</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan kondisi gauge sudah cocok sebelum menyederhanakan tabel sintesis rumus potensial vektor dan dipol.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Konsistensi Tiga Representasi Medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.B: segitiga hubungan arus J &lt;-&gt; potensial A &lt;-&gt; medan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat verifikasi konsistensi tiga representasi medan untuk sistem sintesis, peta persamaan, dan transisi ke induksi faraday.</p>
  <h4>Poin bahasan</h4>
  <p>Materi Bab 18.B membahas segitiga hubungan arus J &lt;-&gt; potensial A &lt;-&gt; medan B lalu uji limit jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat arus K (A/m) atau J (A/m^2) mendefinisikan verifikasi konsistensi tiga representasi medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Bab 18.B: evaluasi segitiga hubungan arus J &lt;-&gt; potensial A &lt;-&gt; medan B lalu cek kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari J menuju A lewat integral Poisson, dari A menuju B lewat curl, dan kembali dari B menuju J lewat curl B / mu_0. Latihan: Sifat vektor mana yang menjamin keberadaan jembatan dari B kembali ke A? Jawaban: div B = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus Bab 18.B pada arus tunak; efek gelombang dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4 dan Bab 7.2; Jackson (1999), Bab 5.4-5.15 (Bab 18.B, verifikasi konsistensi tiga representasi medan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan A selalu nol saat B bernilai nol pada verifikasi konsistensi tiga representasi medan.</p>
  </details>
  <details>
  <summary><h3>C. Soal Integrasi Terpadu Dipol dan Fluks Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.C: kombinasi solenoida sebagai sumber dan loop uji miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode soal integrasi terpadu dipol dan fluks magnetik sepanjang kajian sintesis, peta persamaan, dan transisi ke induksi faraday.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus kajian Bab 18.C ialah kombinasi solenoida sebagai sumber dan loop uji miring serta keterbatasannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial A (Wb/m) dan medan B (T) melandasi soal integrasi terpadu dipol dan fluks magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap Bab 18.C: terapkan curl atau integral pada kombinasi solenoida sebagai sumber dan loop uji miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop persegi 0,04 m^2 dimiringkan 60 derajat terhadap sumbu solenoida B = 0,10 T sehingga fluksnya 2,0e-3 Wb; nilai tersebut sama dengan integral garis A . dl sepanjang keliling loop miring. Latihan: Jika arus solenoida dinaikkan 3 kali lipat, berapa nilai fluks barunya? Jawaban: 6,0e-3 Wb.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal Bab 18.C mengabaikan saturasi inti feromagnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4 dan Bab 7.2; Jackson (1999), Bab 5.4-5.15 (Bab 18.C, soal integrasi terpadu dipol dan fluks magnetik).</p>
  <h4>Kesalahan umum</h4>
  <p>Cek faktor skala koordinat lengkung sebelum mengambil curl di soal integrasi terpadu dipol dan fluks magnetik.</p>
  </details>
  <details>
  <summary><h3>D. Peran Potensial Vektor dalam Medan Listrik Induksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.D: petunjuk awal E_ind = -dA/dt ketika arus mulai berubah terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil peran potensial vektor dalam medan listrik induksi terhadap model sintesis, peta persamaan, dan transisi ke induksi faraday.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian Bab 18.D membedah petunjuk awal E_ind = -dA/dt ketika arus mulai berubah terhadap waktu beserta pemeriksaan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen dipol m (A m^2) serta sudut theta menyusun peran potensial vektor dalam medan listrik induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka Bab 18.D: verifikasi gauge kemudian selesaikan petunjuk awal E_ind = -dA/dt ketika arus mulai berubah terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat arus dalam solenoida berubah terhadap waktu, B = nabla x A juga berubah; hukum Faraday menghasilkan E = -dA/dt yang melingkari solenoida sejalan dengan arah A_phi. Latihan: Mengapa hubungan E = -dA/dt penting dalam Buku 44? Jawaban: Menjelaskan asal medan listrik non-konservatif tanpa melibatkan muatan statis.</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan matematis penuh vektor berada di bidang Matematika, bukan Bab 18.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4 dan Bab 7.2; Jackson (1999), Bab 5.4-5.15 (Bab 18.D, peran potensial vektor dalam medan listrik induksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari pemakaian rumus medan jauh bila rasio r/a kecil di peran potensial vektor dalam medan listrik induksi.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Konseptual Menuju Buku 44</h3></summary>
  <p><strong>Catatan:</strong> Fokus Bab 18.E: transisi lengkap dari magnetostatika ke induksi elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah jembatan konseptual menuju buku 44 dalam konteks sintesis, peta persamaan, dan transisi ke induksi faraday.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian Bab 18.E mengangkat transisi lengkap dari magnetostatika ke induksi elektromagnetik dan konsekuensi batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak observasi r dan elemen arus dl membentuk jembatan konseptual menuju buku 44.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema Bab 18.E: substitusi koordinat guna memperoleh transisi lengkap dari magnetostatika ke induksi elektromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 42 dan 43 menuntaskan magnetostatika tunak; Buku 44 selanjutnya melepaskan syarat tunak sehingga fluks magnetik berubah terhadap waktu dan membangkitkan GGL induksi. Latihan: Dua konsep dari Buku 43 yang paling banyak dipakai ulang di Buku 44? Jawaban: Fluks magnetik Phi_B dan potensial vektor A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku linear tanpa radiasi waktu berubah pada Bab 18.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths (2024), Bab 5.4 dan Bab 7.2; Jackson (1999), Bab 5.4-5.15 (Bab 18.E, jembatan konseptual menuju buku 44).</p>
  <h4>Kesalahan umum</h4>
  <p>Perhatikan arah vektor normal momen dipol dalam jembatan konseptual menuju buku 44.</p>
  </details>
</details>
