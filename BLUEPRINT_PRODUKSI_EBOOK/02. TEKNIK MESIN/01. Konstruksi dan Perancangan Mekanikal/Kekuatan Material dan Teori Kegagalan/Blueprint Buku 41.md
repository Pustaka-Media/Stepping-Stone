<h1>Ketika Lurus Menjadi Bengkok: Tekuk Kolom dan Stabilitas</h1>
<h2>Daftar Bab Buku 41</h2>
<p><strong>Batas Cakupan:</strong> Fenomena tekuk; beban kritis Euler dan panjang efektif menurut kondisi ujung; koefisien kelangsingan; kolom menengah dengan rumus parabola Johnson; perbandingan Euler, Johnson, dan Rankine-Gordon; aplikasi pada batang penghubung, dongkrak ulir, tiang penyangga, dan batang piston hidrolik; imperfeksi awal, beban eksentris rumus Secant, penampang majemuk, bracing tengah, dan kelangsingan batang diagonal rangka mesin. TIDAK membahas tekuk torsional dan tekuk pelat/shell mendalam (di luar cakupan seri ini), serta tidak membahas stabilitas struktur dinamik (milik rumpun Getaran Mekanik).</p>

<details><summary><h2>Bab 1: Fenomena Tekuk Batang Tekan dan Perbedaannya dengan Luluh Tekan Murni</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedakan kegagalan stabilitas geometris (tekuk/buckling) dari kegagalan kekuatan material (luluh tekan).</p>
<details><summary><h3>A. Mengapa Batang Ramping Bengkok Jauh Sebelum Mencapai Batas Luluh</h3></summary>
<p><strong>Catatan:</strong> Fenomena bifurkasi keseimbangan saat gaya tekan aksial mencapai nilai kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan luluh tekan kolom pendek vs tekuk elastis kolom panjang.</p>
<h4>Poin bahasan</h4><ul><li>Batang pendek gagal karena sigma = P/A >= Sy.</li><li>Batang panjang gagal hilang stabilitas lateral meski sigma << Sy.</li><li>Kegagalan tekuk mendadak dengan deformasi samping besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tekuk (buckling) = perpindahan lateral mendadak batang tekan akibat ketidakstabilan keseimbangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas aktual ditentukan nilai terkecil antara P_luluh = Sy * A dan P_cr = pi^2*E*I / (K*L)^2.</p>
<h4>Contoh &amp; latihan</h4><p>Penggaris baja tipis 300 mm langsung melengkung jauh sebelum baja luluh. Latihan: sifat material pengendali tekuk elastis? (kunci: modulus E, bukan Sy).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas tekuk torsional atau pelat/shell mendalam.</p>
<h4>Keterkaitan</h4><p>Dasar bagi penurunan beban kritis Euler Bab 2.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), 10th ed., Sec. 13.1; Beer et al. (2020), 8th ed., Sec. 10.1.</p>
</details>
<details><summary><h3>B. Konsep Keseimbangan Stabil, Netral, dan Tidak Stabil</h3></summary>
<p><strong>Catatan:</strong> Analogi bola di mangkuk, bidang datar, dan kubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami arti fisik beban kritis P_cr.</p>
<h4>Poin bahasan</h4><ul><li>P < P_cr: gangguan samping kembali lurus (stabil).</li><li>P = P_cr: dapat bertahan sedikit melengkung (netral/bifurkasi).</li><li>P > P_cr: gangguan kecil memicu runtuh lateral (tidak stabil).</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_cr = beban kritis tekuk (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan beban kerja P terhadap P_cr untuk menilai rezim stabilitas.</p>
<h4>Contoh &amp; latihan</h4><p>Kolom terdorong kecil kembali lurus selama P < P_cr; di P = P_cr gaya pemulih bersih hilang. Latihan: status keseimbangan bila P = 1,05 * P_cr? (kunci: tidak stabil).</p>
<h4>Batas Cakupan</h4><p>Khusus sistem statik konservatif; dinamik di Getaran Mekanik.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke Bab 2.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); Gere & Goodno (2018), Sec. 11.2.</p>
</details>
<details><summary><h3>C. Parameter Kunci Pengendali Stabilitas (E, I, A, L, K)</h3></summary>
<p><strong>Catatan:</strong> Lima variabel utama pada seluruh persoalan kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peran jari-jari girasi r = sqrt(I/A) terhadap ketahanan tekuk.</p>
<h4>Poin bahasan</h4><ul><li>EI menahan pembengkokan.</li><li>KL memperlemah kapasitas sebanding 1/(KL)^2.</li><li>Kolom selalu menekuk ke arah sumbu I_min.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r = sqrt(I_min / A) (mm); lambda = KL/r = rasio kelangsingan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I_x dan I_y, pilih I_min.</p>
<h4>Contoh &amp; latihan</h4><p>Profil WF menekuk memutar terhadap sumbu lemah y-y bila tanpa pengaku. Latihan: hitung r_min persegi 40x80 mm (kunci: 11,55 mm).</p>
<h4>Batas Cakupan</h4><p>Tekuk torsi-lentur profil tipis terbuka di Bab 20 sekilas.</p>
<h4>Keterkaitan</h4><p>Dipakai hingga Bab 24.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.2; Budynas &amp; Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>D. Klasifikasi Tiga Rezim Kolom: Pendek, Menengah, dan Panjang</h3></summary>
<p><strong>Catatan:</strong> Hubungan tegangan kritis terhadap kelangsingan KL/r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rumus tepat (Luluh, Johnson, atau Euler).</p>
<h4>Poin bahasan</h4><ul><li>Pendek: luluh tekan murni (sigma_cr ~ Sy).</li><li>Menengah: parabola Johnson.</li><li>Panjang: tekuk elastis Euler.</li></ul>
<h4>Definisi &amp; notasi</h4><p>KL/r = rasio kelangsingan tak berdimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung batas transisi (KL/r)_1 = sqrt(2*pi^2*E / Sy) untuk memisahkan Euler dan Johnson.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy = 250 MPa, E = 200 GPa -> (KL/r)_1 = 125,7. Latihan: rezim kolom tersebut bila KL/r = 160? (kunci: kolom panjang/Euler).</p>
<h4>Batas Cakupan</h4><p>Batas bergantung jenis material.</p>
<h4>Keterkaitan</h4><p>Peta jalan Bab 4, 5, 6, dan 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), 11th ed., Sec. 4-11.</p>
</details>
<details><summary><h3>E. Contoh Nyata Kegagalan Tekuk dalam Teknik Mesin</h3></summary>
<p><strong>Catatan:</strong> Komponen mesin harian yang wajib diperiksa terhadap tekuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan teori kolom ke desain mesin aktual.</p>
<h4>Poin bahasan</h4><ul><li>Batang piston silinder hidrolik.</li><li>Connecting rod mesin bakar.</li><li>Tiang dongkrak ulir dan diagonal truss.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Komponen tekan ramping.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai komponen tekan dengan L/r >= 30 untuk pemeriksaan tekuk.</p>
<h4>Contoh &amp; latihan</h4><p>Batang piston hidrolik paling rawan tekuk pada langkah penuh (stroke maksimum). Latihan: posisi stroke paling rawan tekuk? (kunci: langkah penuh/terpanjang).</p>
<h4>Batas Cakupan</h4><p>Diperdalam pada Bab 8 dan Bab 14.</p>
<h4>Keterkaitan</h4><p>Memotivasi seluruh pembahasan stabilitas.</p>
<p><strong>Sumber:</strong> Norton (2020), 6th ed., Bab 4.</p>
</details>
</details>

<details><summary><h2>Bab 2: Beban Kritis Euler dan Asumsi Batang Lurus Sempurna</h2></summary>
<p><strong>Catatan:</strong> Penurunan rumus Leonhard Euler (1744) untuk kolom sendi-sendi ideal.</p>
<details><summary><h3>A. Penurunan Persamaan Diferensial Euler (EI*y&#x27;&#x27; + P*y = 0)</h3></summary>
<p><strong>Catatan:</strong> Persamaan garis elastik Buku 40 dengan momen sekunder M(x) = -P*y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan nilai eigen pertama P_cr = pi^2*E*I / L^2.</p>
<h4>Poin bahasan</h4><ul><li>M(x) = -P*y.</li><li>y(x) = A*sin(kx) + B*cos(kx), k = sqrt(P/EI).</li><li>y(0)=y(L)=0 -> kL = n*pi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n = 1 (mode tekuk pertama); k = sqrt(P/EI).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi n = 1: P_cr = pi^2 * E * I / L^2.</p>
<h4>Contoh &amp; latihan</h4><p>Baja pejal d=30 mm, L=1500 mm, E=200 GPa -> P_cr = 34,88 kN. Latihan: bila L=3000 mm? (kunci: 8,72 kN, turun 4x).</p>
<h4>Batas Cakupan</h4><p>Mode n=2 butuh 4x beban kecuali ada pengaku tengah.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan Bab 1 Buku 40.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.2; Gere & Goodno (2018), Sec. 11.3.</p>
</details>
<details><summary><h3>B. Tegangan Kritis Euler (sigma_cr = pi^2 * E / (L/r)^2)</h3></summary>
<p><strong>Catatan:</strong> Substitusi I = A*r^2 untuk memperoleh tegangan tekan rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan sigma_cr terhadap batas luluh Sy.</p>
<h4>Poin bahasan</h4><ul><li>sigma_cr = pi^2 * E / (L/r)^2.</li><li>Hiperbola menurun curam saat L/r membesar.</li><li>Independen dari Sy selama sigma_cr <= Sy/2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_cr = tegangan kritis Euler (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila sigma_cr > Sy, rumus Euler TIDAK valid dan wajib beralih ke Johnson.</p>
<h4>Contoh &amp; latihan</h4><p>Baja E=200 GPa: L/r=150 -> 87,7 MPa; L/r=40 -> 1234 MPa (tidak valid!). Latihan: L/r=180? (kunci: 60,9 MPa).</p>
<h4>Batas Cakupan</h4><p>Batas atas elastis Euler diambil di sigma_cr <= Sy/2.</p>
<h4>Keterkaitan</h4><p>Landasan Bab 5 dan 6.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (4-43).</p>
</details>
<details><summary><h3>C. Lima Asumsi Ideal di Balik Rumus Euler</h3></summary>
<p><strong>Catatan:</strong> Syarat ketat akurasi rumus Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengapa kolom nyata selalu gagal di bawah prediksi ideal.</p>
<h4>Poin bahasan</h4><ul><li>Lurus sempurna.</li><li>Beban konsentris e=0.</li><li>Homogen elastis linear tanpa tegangan sisa.</li><li>Sendi bebas gesekan.</li><li>Tanpa tekuk lokal dinding tipis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kolom ideal Euler vs kolom nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan faktor keamanan besar (Bab 16) atau Johnson/Secant.</p>
<h4>Contoh &amp; latihan</h4><p>Tegangan sisa canai panas memicu luluh awal pada ~0,5–0,7*Sy. Latihan: dua asumsi Euler yang paling sering dilanggar di bengkel? (kunci: kelurusan sempurna dan beban tepat konsentris).</p>
<h4>Batas Cakupan</h4><p>Imperfeksi diulas di Bab 9 dan 18.</p>
<h4>Keterkaitan</h4><p>Kewaspadaan sebelum memakai Euler mentah.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); Beer et al. (2020).</p>
</details>
<details><summary><h3>D. Pengaruh Modulus Elastisitas E vs Kekuatan Luluh Sy pada Kolom Panjang</h3></summary>
<p><strong>Catatan:</strong> Mengapa naik grade baja tidak menaikkan P_cr kolom panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pemborosan biaya material.</p>
<h4>Poin bahasan</h4><ul><li>P_cr Euler tidak memuat Sy.</li><li>Semua baja memiliki E ~ 200–210 GPa.</li><li>Solusi: perbesar I atau perkecil KL.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks material tekuk panjang: E^(1/2) / rho.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rezim KL/r sebelum mengganti mutu baja.</p>
<h4>Contoh &amp; latihan</h4><p>A36 vs AISI 4340 pada KL/r=160 memiliki kapasitas Euler sama! Latihan: dua modifikasi geometri ampuh menaikkan P_cr? (kunci: perbesar I atau perkecil KL).</p>
<h4>Batas Cakupan</h4><p>Pada kolom pendek/menengah, Sy tetap menentukan.</p>
<h4>Keterkaitan</h4><p>Membedakan kekuatan vs stabilitas.</p>
<p><strong>Sumber:</strong> Ashby (2017); Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>E. Arah Tekuk Kritis pada Penampang Asimetris</h3></summary>
<p><strong>Catatan:</strong> Penampang persegi menekuk terhadap sumbu terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan bidang tekuk dari I_x dan I_y.</p>
<h4>Poin bahasan</h4><ul><li>I_min -> r_min -> KL/r terbesar.</li><li>Kecuali sumbu lemah ditahan lateral.</li><li>Pipa bulat memiliki I_x = I_y.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I_min = min(I_x, I_y).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan (K_x*L_x)/r_x vs (K_y*L_y)/r_y; ambil yang terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Persegi 5x30 mm menekuk di arah tebal 5 mm dengan beban 36x lebih kecil. Latihan: rasio P_cr kedua sumbu persegi 20x60 mm? (kunci: 9x).</p>
<h4>Batas Cakupan</h4><p>Kanal/siku memiliki sumbu utama miring.</p>
<h4>Keterkaitan</h4><p>Diperdalam di Bab 10.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3.</p>
</details>
</details>

<details><summary><h2>Bab 3: Panjang Efektif menurut Kondisi Ujung Jepit, Sendi, dan Bebas</h2></summary>
<p><strong>Catatan:</strong> Faktor panjang efektif K mengonversi kondisi tumpuan apa pun menjadi kolom sendi-sendi ekivalen L_e = K*L.</p>
<details><summary><h3>A. Empat Kondisi Ujung Klasik Euler dan Faktor K Teoretis</h3></summary>
<p><strong>Catatan:</strong> Jarak antar-titik belok untuk 4 tumpuan ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih K teoretis vs nilai desain AISC.</p>
<h4>Poin bahasan</h4><ul><li>Sendi-sendi: K_teor=1,0 (desain 1,0).</li><li>Jepit-jepit: K_teor=0,5 (desain 0,65).</li><li>Jepit-sendi: K_teor=0,7 (desain 0,80).</li><li>Jepit-bebas: K_teor=2,0 (desain 2,10).</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_e = K * L (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>P_cr = pi^2*E*I / (K*L)^2.</p>
<h4>Contoh &amp; latihan</h4><p>Jepit-jepit ideal menaikkan P_cr 4x (K desain 0,65 menaikkan 2,37x). Latihan: berapa kali lipat P_cr turun bila sendi dilepas bebas? (kunci: turun 4x).</p>
<h4>Batas Cakupan</h4><p>Nilai desain selalu lebih konservatif dari teoretis.</p>
<h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 12.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 4-2; AISC 360-22, Table C-A-7.1.</p>
</details>
<details><summary><h3>B. Konsep Fisik Faktor C (End-Condition Constant = 1/K^2)</h3></summary>
<p><strong>Catatan:</strong> Notasi alternatif Shigley P_cr = C*pi^2*E*I / L^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Konversi lancar antara K dan C.</p>
<h4>Poin bahasan</h4><ul><li>C = 1 / K^2.</li><li>Sendi-sendi: C=1; jepit-bebas: C=0,25.</li><li>Jepit-jepit/jepit-sendi: Shigley memakai C=1,2 konservatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C = konstanta ujung (Shigley Table 4-2).</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan memakai K dan C bersamaan dalam satu rumus!</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K=2,0, C=0,25. Latihan: C teoretis untuk jepit-sendi K=0,699? (kunci: 2,047).</p>
<h4>Batas Cakupan</h4><p>Periksa edisi buku yang dirujuk.</p>
<h4>Keterkaitan</h4><p>Mencegah salah konversi lintas buku.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>C. Mengapa K Desain Selalu Lebih Besar dari K Teoretis</h3></summary>
<p><strong>Catatan:</strong> Kelenturan fondasi dan baut melemahkan jepit nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih K rekomendasi AISC.</p>
<h4>Poin bahasan</h4><ul><li>Fondasi tak kaku tak hingga.</li><li>Sedikit rotasi menaikkan K dari 0,5 ke 0,65.</li><li>Sway frame dapat mencapai K > 2,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>K_desain >= K_teoritis.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan K_desain AISC kecuali kekakuan sambungan dihitung eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Memakai K=0,50 alih-alih 0,65 memberi kapasitas 69% terlalu optimistis. Latihan: rasio P_cr untuk K=0,80 vs K=0,70? (kunci: 0,766).</p>
<h4>Batas Cakupan</h4><p>Portal bertingkat rujuk nomogram AISC.</p>
<h4>Keterkaitan</h4><p>Diperdalam Bab 19.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 7.</p>
</details>
<details><summary><h3>D. Menghindari Salah Identifikasi Tumpuan pada Dua Sumbu Berbeda</h3></summary>
<p><strong>Catatan:</strong> Kolom terjepit di sumbu X namun bersendi di sumbu Y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung KL/r terpisah untuk XY dan XZ.</p>
<h4>Poin bahasan</h4><ul><li>Sambungan pelat ganda kaku satu arah saja.</li><li>K dievaluasi per bidang.</li><li>Ambil KL/r terbesar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_ex = K_x*L_x; L_ey = K_y*L_y.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua nilai KL/r lalu pilih terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Connecting rod bebas berputar di bidang pin (K=1,0) dan tertahan kaku di bidang samping (K~0,65). Latihan: cara menentukan arah tekuk kritis link mesin? (kunci: bandingkan kedua KL/r).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh batang mesin dan rangka.</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan di Bab 8 dan 14.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 4.</p>
</details>
<details><summary><h3>E. Visualisasi Titik Belok (Inflection Point) sebagai Cek Cepat K</h3></summary>
<p><strong>Catatan:</strong> Sketsa kurva tekuk untuk menaksir K secara visual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengecek kewajaran K dari jarak nol momen.</p>
<h4>Poin bahasan</h4><ul><li>Sendi-sendi: jarak L -> K=1.</li><li>Jepit-jepit: titik belok di L/4 & 3L/4 -> K=0,5.</li><li>Jepit-bebas: cermin gelombang 2L -> K=2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_e = jarak antar-titik belok berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Sketsa bentuk melengkung sesuai syarat tumpuan.</p>
<h4>Contoh &amp; latihan</h4><p>Tiang kantilever tak punya titik belok di dalam tinggi L karena kelengkungan berlanjut ke bayangan cermin. Latihan: nilai K jepit-sendi? (kunci: ~0,70).</p>
<h4>Batas Cakupan</h4><p>Alat cek intuisi visual.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 12.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 11.4.</p>
</details>
<details><summary><h3>F. Tabel Ringkas Perbandingan K Teoretis, K Desain, dan C Shigley</h3></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh konstanta ujung batang tekan agar tidak tertukar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi cepat nilai K AISC/Hibbeler ke C Shigley.</p>
<h4>Poin bahasan</h4><ul><li>Sendi-sendi: K_teor=1,0 | K_des=1,0 | C_Shigley=1,0.</li><li>Jepit-jepit: K_teor=0,5 | K_des=0,65 | C_Shigley=1,2.</li><li>Jepit-sendi: K_teor=0,7 | K_des=0,80 | C_Shigley=1,2.</li><li>Jepit-bebas: K_teor=2,0 | K_des=2,10 | C_Shigley=0,25.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C = 1 / K^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih satu konvensi secara konsisten dalam satu proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Pada jepit-sendi K_des=0,80, C ekuivalen = 1,56 (> 1,2 konservatif Shigley). Latihan: C ekuivalen untuk K_des=2,10? (kunci: 0,227).</p>
<h4>Batas Cakupan</h4><p>Verifikasi edisi standar yang diacu.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju kelangsingan Bab 4.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 4-2; AISC 360-22.</p>
</details>
</details>

<details><summary><h2>Bab 4: Rasio Kelangsingan dan Batas Keberlakuan Rumus Euler</h2></summary>
<p><strong>Catatan:</strong> Bilangan tak berdimensi KL/r dan batas peralihan dari tekuk elastis ke inelastis.</p>
<details><summary><h3>A. Definisi Rasio Kelangsingan lambda = K*L / r</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan L_e dan efisiensi bentuk ke satu bilangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lambda dalam satuan konsisten.</p>
<h4>Poin bahasan</h4><ul><li>lambda = KL / sqrt(I_min/A).</li><li>Tak berdimensi.</li><li>Nilai besar (> 120 baja) menandakan kolom langsing.</li></ul>
<h4>Definisi &amp; notasi</h4><p>lambda = KL/r.</p>
<h4>Rumus &amp; prosedur</h4><p>Bulat pejal: r = d/4; persegi: r = h_min/sqrt(12).</p>
<h4>Contoh &amp; latihan</h4><p>Poros d=40 mm (r=10), L=1200, K=1 -> lambda=120. Pipa D=50, d=30 mm (r=14,58 mm) -> lambda=82,3. Latihan: r bulat d=60 mm? (kunci: 15,0 mm).</p>
<h4>Batas Cakupan</h4><p>Batas praktis AISC batang tekan lambda <= 200.</p>
<h4>Keterkaitan</h4><p>Sumbu horizontal kurva Bab 5–6.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3; AISC 360-22, Sec. E2.</p>
</details>
<details><summary><h3>B. Penentuan Rasio Kelangsingan Kritis (L/r)_1 Batas Euler-Johnson</h3></summary>
<p><strong>Catatan:</strong> Titik singgung parabola Johnson dan hiperbola Euler di Sy/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ambang transisi sembarang material.</p>
<h4>Poin bahasan</h4><ul><li>Titik batas: sigma_cr = Sy/2.</li><li>(KL/r)_1 = sqrt(2*pi^2*E / Sy).</li><li>KL/r >= batas -> Euler; < batas -> Johnson.</li></ul>
<h4>Definisi &amp; notasi</h4><p>(KL/r)_1 = rasio kelangsingan transisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (KL/r)_1 sekali di awal untuk material kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=350, E=200 GPa -> 106,2. Alu 6061-T6 (276, 69 GPa) -> 70,2. Latihan: baja Sy=500 MPa? (kunci: 88,9).</p>
<h4>Batas Cakupan</h4><p>AISC memakai ambang 4,71*sqrt(E/Sy).</p>
<h4>Keterkaitan</h4><p>Kunci latihan Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (4-45).</p>
</details>
<details><summary><h3>C. Mengapa Rumus Euler Tidak Boleh Dipakai di Bawah (KL/r)_1</h3></summary>
<p><strong>Catatan:</strong> Lonjakan tak masuk akal sigma_cr saat KL/r kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi over-prediction kolom pendek/menengah.</p>
<h4>Poin bahasan</h4><ul><li>Pada KL/r=40, Euler memberi 1234 MPa pada baja Sy=250 MPa!</li><li>Melanggar batas proporsional.</li><li>Ukuran kolom terlalu kurus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Galat prediksi Euler saat KL/r < (KL/r)_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu cek sigma_cr Euler terhadap Sy/2 dan Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Jika laporan memberi sigma_cr = 600 MPa pada A36 (Sy=250 MPa), jelas salah rezim. Latihan: batas atas sigma_cr Euler menurut Johnson? (kunci: 0,5*Sy).</p>
<h4>Batas Cakupan</h4><p>Khusus material elastis-plastis.</p>
<h4>Keterkaitan</h4><p>Mengarahkan ke Johnson Bab 5.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 10.2.</p>
</details>
<details><summary><h3>D. Batas Kelangsingan Praktis Industri (KL/r &lt;= 200)</h3></summary>
<p><strong>Catatan:</strong> Aturan mencegah batang terlalu mudah bengkok saat diangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kelayakan fisik batang tekan panjang.</p>
<h4>Poin bahasan</h4><ul><li>AISC: batang tekan utama KL/r <= 200.</li><li>KL/r > 200 rawan bengkok saat transportasi.</li><li>Pertimbangan getaran alami.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas atas praktis lambda <= 200.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbesar penampang atau pasang pengaku tengah bila KL/r > 200.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa d=20 mm sepanjang 2 m (KL/r ~ 318) dilarang sebagai tiang utama walau beban ringan. Latihan: status KL/r=220 terhadap AISC? (kunci: melebihi batas 200).</p>
<h4>Batas Cakupan</h4><p>Batang tarik lebih longgar (<= 300).</p>
<h4>Keterkaitan</h4><p>Terkait Bab 24.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. E2.</p>
</details>
<details><summary><h3>E. Membandingkan Kurva Transisi Baja Lunak vs Baja Paduan Tinggi</h3></summary>
<p><strong>Catatan:</strong> Kenaikan Sy mempersempit zona Euler ke kiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Di mana baja kuat benar-benar menguntungkan.</p>
<h4>Poin bahasan</h4><ul><li>Makin tinggi Sy, makin kecil (KL/r)_1.</li><li>Baja kuat unggul di kolom pendek/menengah.</li><li>Di atas KL/r=130 semua baja berimpit di Euler.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pergeseran (KL/r)_1 ~ 1/sqrt(Sy).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva kedua material pada KL/r aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Di KL/r=70, Sy=500 unggul jauh atas Sy=250; di KL/r=160 keduanya identik (~77 MPa). Latihan: titik temu Sy=250 dan 500 di kurva Euler? (kunci: mulai KL/r >= 125,7).</p>
<h4>Batas Cakupan</h4><p>Asumsi E ~ 200 GPa konstan.</p>
<h4>Keterkaitan</h4><p>Memperjelas Bab 7.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. 4-25.</p>
</details>
</details>

<details><summary><h2>Bab 5: Kolom Menengah dan Rumus Parabola Johnson</h2></summary>
<p><strong>Catatan:</strong> Rumus desain mesin populer menjembatani batas luluh (pendek) dan Euler (panjang).</p>
<details><summary><h3>A. Persamaan Parabola Johnson (sigma_cr = Sy - (Sy/(2*pi))^2 * (KL/r)^2 / E)</h3></summary>
<p><strong>Catatan:</strong> Parabola mulus dari Sy di KL/r=0 hingga bersinggungan dengan Euler di Sy/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung beban kritis kolom menengah.</p>
<h4>Poin bahasan</h4><ul><li>sigma_cr = Sy - (1/E)*(Sy/(2*pi))^2 * (KL/r)^2.</li><li>P_cr = A * sigma_cr.</li><li>Transisi mulus di (KL/r)_1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sy = luluh tekan (MPa); E = modulus elastisitas (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai Johnson saat 0 < KL/r < (KL/r)_1.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=250, E=200 GPa, KL/r=80: sigma_cr = 199,3 MPa (Euler keliru 308,4 MPa). Latihan: KL/r=100? (kunci: 170,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Dipakai luas pada elemen mesin.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai latihan Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (4-46).</p>
</details>
<details><summary><h3>B. Verifikasi Kontinuitas di Titik Singgung (KL/r)_1</h3></summary>
<p><strong>Catatan:</strong> Bukti aljabar Johnson dan Euler bernilai sama di titik batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan kurva kontinu tanpa lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Substitusi (KL/r)^2 = 2*pi^2*E/Sy ke keduanya menghasilkan Sy/2.</li><li>Kemiringan keduanya juga sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik tangen kontinu (Sy/2).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan uji titik singgung memvalidasi spreadsheet.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=250, E=200 GPa, KL/r=125,66: keduanya tepat memberi 125,0 MPa. Latihan: alu 6061-T6 (276, 69 GPa, KL/r=70,2)? (kunci: 138,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kurva Johnson-Euler klasik.</p>
<h4>Keterkaitan</h4><p>Validasi lembar kerja desain.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 4.</p>
</details>
<details><summary><h3>C. Desain Penampang Kolom Menengah (Iterasi Diameter/Profil)</h3></summary>
<p><strong>Catatan:</strong> Menentukan ukuran minimum bila P dan L diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari jebakan salah tebak rezim awal.</p>
<h4>Poin bahasan</h4><ul><li>Tebak awal memakai Euler untuk d_0.</li><li>Hitung KL/r dari d_0.</li><li>Jika masuk Johnson, hitung ulang hingga konvergen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Iterasi 2 langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan kunci ukuran sebelum cek kecocokan rezim akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Jika d_0 memberi KL/r=85 (< 125,7), wajib hitung ulang memakai Johnson. Latihan: apakah perubahan d selalu mengubah KL/r? (kunci: ya, karena r berubah).</p>
<h4>Batas Cakupan</h4><p>Pendekatan analitik cepat.</p>
<h4>Keterkaitan</h4><p>Dipraktikkan di Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>D. Keunggulan Kolom Berlubang/Pipa pada Rezim Menengah</h3></summary>
<p><strong>Catatan:</strong> Menyebar luas ke luar menaikkan r drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi berat tanpa mengorbankan kapasitas.</p>
<h4>Poin bahasan</h4><ul><li>Pipa tipis memangkas KL/r.</li><li>Menggeser desain naik ke kurva Johnson.</li><li>Waspadai tekuk lokal (Bab 17).</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_pipa = sqrt(D^2 + d^2)/4.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P_cr pipa vs pejal pada luas A sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pejal d=40 (r=10) vs pipa D=60, d=44,7 mm (A sama, r=18,7 mm): r naik 1,87x! Latihan: rasio r_pipa/r_pejal? (kunci: 1,87x).</p>
<h4>Batas Cakupan</h4><p>Rasio D/t dinding tipis wajib dicek tekuk lokal.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 10.</p>
<p><strong>Sumber:</strong> Mott et al. (2018); Ashby (2017).</p>
</details>
<details><summary><h3>E. Kaitan Rumus Johnson dengan Standar Baja Struktural AISC</h3></summary>
<p><strong>Catatan:</strong> Kurva eksponensial AISC (0,658^(Fy/Fe))*Fy sejiwa dengan Johnson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kesamaan filosofi kode mesin dan bangunan.</p>
<h4>Poin bahasan</h4><ul><li>Menangani zona inelastis tegangan sisa.</li><li>Ambang AISC: 4,71*sqrt(E/Fy).</li><li>Johnson ringkas untuk komponen mesin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>F_cr AISC.</p>
<h4>Rumus &amp; prosedur</h4><p>Johnson untuk link/piston mesin; AISC 360 untuk kolom gedung.</p>
<h4>Contoh &amp; latihan</h4><p>Di KL/r=80 keduanya sejalan untuk baja struktural. Latihan: kode utama kolom gudang baja? (kunci: AISC 360).</p>
<h4>Batas Cakupan</h4><p>LRFD/ASD penuh di Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Menuju Rankine-Gordon Bab 6.</p>
<p><strong>Sumber:</strong> AISC 360-22, Chapter E.</p>
</details>
</details>

<details><summary><h2>Bab 6: Perbandingan Garis Euler, Johnson, dan Rankine-Gordon Sekilas</h2></summary>
<p><strong>Catatan:</strong> Membandingkan tiga model kurva kolom utama untuk memahami konservatisme masing-masing.</p>
<details><summary><h3>A. Rumus Empiris Rankine-Gordon (1/P_R = 1/P_c + 1/P_e)</h3></summary>
<p><strong>Catatan:</strong> Formula harmonik tunggal dari KL/r=0 hingga tak hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung beban kritis Rankine-Gordon.</p>
<h4>Poin bahasan</h4><ul><li>sigma_R = sigma_c / (1 + alpha*(KL/r)^2).</li><li>Di 0 mendekati sigma_c.</li><li>Di KL/r besar mendekati Euler.</li></ul>
<h4>Definisi &amp; notasi</h4><p>alpha ~ 1/7500 untuk baja lunak.</p>
<h4>Rumus &amp; prosedur</h4><p>Satu persamaan tanpa percabangan rezim.</p>
<h4>Contoh &amp; latihan</h4><p>W250x89 (A=11400, r=65,3 mm, L=10 m), sigma_c=320 MPa: P_R = 884,0 kN. Latihan: bila alpha=0? (kunci: sigma_c*A).</p>
<h4>Batas Cakupan</h4><p>alpha bergantung material.</p>
<h4>Keterkaitan</h4><p>Pembanding historis Johnson-Euler.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961), Theory of Elastic Stability; Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>B. Perbandingan Numerik Tiga Kurva pada Rentang KL/r 0–200</h3></summary>
<p><strong>Catatan:</strong> Konservatisme Rankine-Gordon vs Johnson-Euler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Di rentang mana Rankine berada di bawah Johnson/Euler.</p>
<h4>Poin bahasan</h4><ul><li>Rankine paling konservatif di area transisi.</li><li>Johnson tertinggi di KL/r=40–110.</li><li>Ketiganya sepakat di KL/r ekstrem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih konservatisme antar-kurva.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan pada KL/r = 40, 80, 120, 160.</p>
<h4>Contoh &amp; latihan</h4><p>Pada KL/r=100, Rankine ~15–20% lebih rendah dari Johnson. Latihan: model utama buku elemen mesin modern? (kunci: Johnson-Euler).</p>
<h4>Batas Cakupan</h4><p>Khusus kolom konsentris.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 15.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 10.2-10.3; Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>C. Pemakaian Praktis Rankine-Gordon pada Material Rapuh (Besi Cor)</h3></summary>
<p><strong>Catatan:</strong> Besi cor lebih cocok memakai Rankine dengan alpha khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari pemakaian Sy tarik untuk kolom tekan.</p>
<h4>Poin bahasan</h4><ul><li>Kuat tekan besi cor >> kuat tarik.</li><li>alpha besi cor ~ 1/1600.</li><li>Kurva halus tanpa titik patah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_c tekan besi cor.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih alpha spesifik material dari buku pegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Lama dipakai pada rangka mesin perkakas berat besi cor. Latihan: alasan Johnson berbasis Sy kurang pas untuk besi cor? (kunci: sifat getas dan asimetri tekan-tarik).</p>
<h4>Batas Cakupan</h4><p>Rujuk standar material untuk cor baru.</p>
<h4>Keterkaitan</h4><p>Terkait Bab 7.</p>
<p><strong>Sumber:</strong> Roark's Formulas, 9th ed.</p>
</details>
<details><summary><h3>D. Keunggulan Kurva Perry-Robertson sebagai Alternatif Eropa</h3></summary>
<p><strong>Catatan:</strong> Pendekatan Eurocode 3 berbasis imperfeksi awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Keluarga kurva tekuk majemuk a, b, c, d.</p>
<h4>Poin bahasan</h4><ul><li>Perry-Robertson memodelkan lengkungan awal.</li><li>Eurocode membagi profil berdasar proses produksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor imperfeksi alpha_EC3.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Eurocode 3 bila proyek di yurisdiksi Eropa.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung bundar canai panas mendapat kurva tertinggi karena tegangan sisa rendah. Latihan: beda filosofi Johnson vs Perry-Robertson? (kunci: parabola empiris vs imperfeksi awal).</p>
<h4>Batas Cakupan</h4><p>Pembanding internasional.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 9.</p>
<p><strong>Sumber:</strong> EN 1993-1-1 (Eurocode 3).</p>
</details>
<details><summary><h3>E. Ringkasan Pemilihan Model Kolom</h3></summary>
<p><strong>Catatan:</strong> Panduan satu baris pemilihan rumus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rumus sesuai standar proyek.</p>
<h4>Poin bahasan</h4><ul><li>Mesin KL/r >= batas: Euler.</li><li>Mesin KL/r < batas: Johnson.</li><li>Besi cor: Rankine-Gordon.</li><li>Gedung baja: AISC 360/Eurocode 3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta pemilihan rumus tekuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nama model di baris pertama laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang piston memakai Johnson-Euler; kolom gudang memakai AISC 360. Latihan: model untuk baja KL/r=170? (kunci: Euler).</p>
<h4>Batas Cakupan</h4><p>Wajib disertai faktor keamanan Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup teori dasar kolom konsentris.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); AISC 360-22.</p>
</details>
</details>

<details><summary><h2>Bab 7: Tegangan Kritis terhadap Kekuatan Luluh Material Kolom</h2></summary>
<p><strong>Catatan:</strong> Kapasitas tekan berbagai material sepanjang rentang kelangsingan.</p>
<details><summary><h3>A. Batas Atas Kapasitas Kolom: Kekuatan Luluh Tekan Sy,c</h3></summary>
<p><strong>Catatan:</strong> sigma_cr tidak boleh melebihi kekuatan luluh tekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Beda Sy tarik vs Sy tekan pada logam dan non-logam.</p>
<h4>Poin bahasan</h4><ul><li>Baja karbon: Sy_c ~ Sy_t.</li><li>Besi cor/kayu/beton: tekan != tarik.</li><li>Kurva berakhir di Sy saat KL/r=0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sy,c = kekuatan luluh tekan (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai Sy,c katalog bila tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Baja A36 pada KL/r=15 menahan hingga ~250 MPa*A. Latihan: nilai Johnson pada KL/r=0? (kunci: tepat Sy).</p>
<h4>Batas Cakupan</h4><p>Batas bawah sangat pendek di Bab 22.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 4 dan 5.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), Bab 6; Beer et al. (2020), Sec. 10.1.</p>
</details>
<details><summary><h3>B. Perbandingan Baja vs Aluminium pada Kolom Pendek dan Panjang</h3></summary>
<p><strong>Catatan:</strong> Rasio kapasitas-per-berat antara rezim pendek dan panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih material paling ringan sesuai KL/r.</p>
<h4>Poin bahasan</h4><ul><li>E_alu ~ 1/3 E_baja; rho_alu ~ 1/3 rho_baja.</li><li>Dimensi sama: alu jauh lebih lemah di Euler.</li><li>Berat sama pipa besar: alu kompetitif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks: E^(1/2)/rho (panjang) vs Sy/rho (pendek).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan pada berat sama, bukan dimensi luar sama.</p>
<h4>Contoh &amp; latihan</h4><p>Dimensi identik: baja menahan 2,9x beban Euler aluminium. Latihan: rasio E_baja/E_alu? (kunci: ~2,90).</p>
<h4>Batas Cakupan</h4><p>Periksa korosi dan biaya las.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab 2D.</p>
<p><strong>Sumber:</strong> Ashby (2017), 5th ed.</p>
</details>
<details><summary><h3>C. Pengaruh Suhu Operasi terhadap Modulus E dan Kekuatan Luluh Sy</h3></summary>
<p><strong>Catatan:</strong> Penurunan kapasitas tekuk di ruang panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan E(T) dan Sy(T) untuk kolom tungku/mesin panas.</p>
<h4>Poin bahasan</h4><ul><li>Di 400–500 C, E dan Sy baja turun signifikan.</li><li>Kurva Euler dan Johnson sama-sama turun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E(T), Sy(T) pada suhu T.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil data dari ASME BPVC Section II Part D untuk T > 100 C.</p>
<h4>Contoh &amp; latihan</h4><p>Bila E turun 20%, P_cr Euler langsung turun 20%. Latihan: efek turunnya Sy terhadap (KL/r)_1? (kunci: batas transisi naik ke kanan).</p>
<h4>Batas Cakupan</h4><p>Creep jangka panjang di Buku 45.</p>
<h4>Keterkaitan</h4><p>Cegah salah pakai sifat suhu ruang.</p>
<p><strong>Sumber:</strong> ASME BPVC Sec. II Part D.</p>
</details>
<details><summary><h3>D. Sensitivitas Kurva terhadap Perubahan Tegangan Sisa Manufaktur</h3></summary>
<p><strong>Catatan:</strong> Las/canai dingin meninggalkan tegangan sisa tekan lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penurunan kapasitas kolom menengah akibat tegangan sisa.</p>
<h4>Poin bahasan</h4><ul><li>Luluh dini menurunkan modulus tangen E_t.</li><li>Stress-relief memulihkan performa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E_t = tangent modulus.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai faktor keamanan konservatif pada kolom las berat tanpa stress relief.</p>
<h4>Contoh &amp; latihan</h4><p>Pengelasan tak simetris membengkokkan batang sekaligus menyuntikkan tegangan sisa. Latihan: proses pemulihan tegangan sisa baja? (kunci: stress-relief annealing).</p>
<h4>Batas Cakupan</h4><p>Teori Engesser penuh di luar lingkup.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 9.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); AISC 360-22.</p>
</details>
<details><summary><h3>E. Ringkasan Pertimbangan Pemilihan Material Kolom</h3></summary>
<p><strong>Catatan:</strong> Matriks bobot, E, Sy, dan biaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Optimasi material yang masuk akal.</p>
<h4>Poin bahasan</h4><ul><li>KL/r tinggi -> kejar E dan I.</li><li>KL/r rendah -> kejar Sy.</li><li>Korosif -> stainless/alu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Material vs rezim tekuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi KL/r sebelum ganti grade.</p>
<h4>Contoh &amp; latihan</h4><p>Baja kuat mubazir di zona langsing. Latihan: apakah CFRP unggul untuk kolom sangat panjang? (kunci: ya, E^(1/2)/rho sangat tinggi).</p>
<h4>Batas Cakupan</h4><p>Komposit butuh analisis laminat.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke Bab 8.</p>
<p><strong>Sumber:</strong> Ashby (2017).</p>
</details>
</details>

<details><summary><h2>Bab 8: Aplikasi Tekuk pada Batang Penghubung, Tiang Dongkrak, dan Kaki Penyangga</h2></summary>
<p><strong>Catatan:</strong> Penerapan Euler dan Johnson pada tiga komponen mekanik tekan utama.</p>
<details><summary><h3>A. Batang Penghubung (Connecting Rod / Link) Mesin</h3></summary>
<p><strong>Catatan:</strong> Stabilitas dua bidang ortogonal berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penampang efisien H/I mini untuk connecting rod.</p>
<h4>Poin bahasan</h4><ul><li>Pin-pin in-plane (K=1,0).</li><li>Tertahan lebar out-of-plane (K~0,5–0,65).</li><li>Cek KL/r kedua sumbu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>In-plane vs out-of-plane.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai beban puncak + kejut; cek P_cr >= n * P_max.</p>
<h4>Contoh &amp; latihan</h4><p>Desain ideal menyeimbangkan tekuk kedua bidang. Latihan: alasan connecting rod berprofil I/H? (kunci: memaksimalkan I_in-plane dengan bobot minimal).</p>
<h4>Batas Cakupan</h4><p>Kelelahan dinamik di Buku 42.</p>
<h4>Keterkaitan</h4><p>Contoh Subbab 3D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); Norton (2020).</p>
</details>
<details><summary><h3>B. Tiang Dongkrak Ulir (Power Screw / Jack Column)</h3></summary>
<p><strong>Catatan:</strong> Tekuk pada inti ulir saat terentang penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Wajib memakai minor diameter d_r.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan d_r bukan diameter nominal d.</li><li>L_max = jarak mur ke tumpuan atas.</li><li>K = 2,0 (jepit-bebas) atau 1,0 (terpandu).</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_r = minor diameter; I = pi*d_r^4/64.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kondisi terentang maksimum.</p>
<h4>Contoh &amp; latihan</h4><p>Dongkrak d_r=24 mm (r=6), L_max=450, K=2 -> KL/r=150 (Euler), P_cr = 39,69 kN. Latihan: KL/r bila L_max=300 mm? (kunci: 100, Johnson).</p>
<h4>Batas Cakupan</h4><p>Puntir torsi dicek terpisah di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Diperdalam Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 8-2.</p>
</details>
<details><summary><h3>C. Kaki Penyangga Meja Mesin dan Rak Gudang</h3></summary>
<p><strong>Catatan:</strong> Tiang vertikal beban mati dan hidup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan perlu palang pengaku horizontal (bracing).</p>
<h4>Poin bahasan</h4><ul><li>Brace tengah memotong L menjadi L/2 (P_cr naik 4x).</li><li>Cek ketidakrataan lantai.</li><li>Pelat kaki ber-baut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_eff = jarak antar-simpul brace.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang pengaku X dan Y bila KL/r > 100.</p>
<h4>Contoh &amp; latihan</h4><p>Palang tengah pada kaki siku 1,2 m melonjakkan P_cr 4x. Latihan: kenaikan bila L dibagi 3? (kunci: 9x).</p>
<h4>Batas Cakupan</h4><p>Rak gudang rujuk RMI/EN.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 11 dan 21.</p>
<p><strong>Sumber:</strong> AISC 360-22; Mott et al. (2018).</p>
</details>
<details><summary><h3>D. Batang Piston Silinder Hidrolik (Hydraulic Cylinder Rod)</h3></summary>
<p><strong>Catatan:</strong> L_eff saat langkah penuh dan pengaruh bushing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pendekatan ISO/NFPA pencegahan tekuk batang piston.</p>
<h4>Poin bahasan</h4><ul><li>Diameter batang < bore silinder.</li><li>Kritis di full stroke.</li><li>Tumpuan clevis (K=1,0) vs rigid guide.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_eff = K * L_full_extension.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung d_rod min untuk gaya dorong maksimum P_max = p * A_bore.</p>
<h4>Contoh &amp; latihan</h4><p>Bore 100 mm, 160 bar -> gaya dorong 125,7 kN. Latihan: efek mengganti clevis depan menjadi rigid guide? (kunci: K turun, kapasitas naik).</p>
<h4>Batas Cakupan</h4><p>Panduan khusus pabrikan silinder.</p>
<h4>Keterkaitan</h4><p>Contoh penting hidrolik industri.</p>
<p><strong>Sumber:</strong> ISO 3320.</p>
</details>
<details><summary><h3>E. Daftar Periksa Penerapan Tekuk pada Komponen Mesin</h3></summary>
<p><strong>Catatan:</strong> Empat pertanyaan wajib sebelum rilis gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pastikan kondisi terburuk tidak terlewat.</p>
<h4>Poin bahasan</h4><ul><li>Panjang terentang maksimum?</li><li>Pakai I_min dan d_r?</li><li>K realistis dua sumbu?</li><li>Faktor keamanan memadai?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist komponen tekan mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi keempat butir di tiap gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Memakai d=30 mm alih-alih d_r=24 mm melencengkan I sebesar (30/24)^4 = 2,44x. Latihan: cek rasio jika d=25 vs d_r=20 mm? (kunci: 2,44x).</p>
<h4>Batas Cakupan</h4><p>Cek ulang saat stroke berubah.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 9.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 4 & 8.</p>
</details>
</details>

<details><summary><h2>Bab 9: Ketaksempurnaan Awal Kelengkungan dan Beban Eksentris Kecil Sekilas</h2></summary>
<p><strong>Catatan:</strong> Mengapa tidak ada kolom nyata yang lurus sempurna.</p>
<details><summary><h3>A. Pengaruh Kelengkungan Awal (Initial Crookedness delta_0)</h3></summary>
<p><strong>Catatan:</strong> Model lendutan awal sinus y_0(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Amplifikasi y_total = delta_0 / (1 - P/P_cr).</p>
<h4>Poin bahasan</h4><ul><li>Defleksi tumbuh sejak P > 0.</li><li>Momen P*y mempercepat luluh.</li><li>Toleransi kelurusan pabrik L/1000–L/500.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta_0 = simpangan awal tengah bentang (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>y_max = delta_0 / (1 - P/P_cr).</p>
<h4>Contoh &amp; latihan</h4><p>delta_0 = 2 mm pada P = 0,5*P_cr membesar ke 4,0 mm. Latihan: bila P = 0,80*P_cr? (kunci: 10,0 mm).</p>
<h4>Batas Cakupan</h4><p>Rezim elastis sebelum luluh.</p>
<h4>Keterkaitan</h4><p>Dasar Secant Bab 18.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); Beer et al. (2020).</p>
</details>
<details><summary><h3>B. Beban Eksentris Kecil (e) dan Munculnya Momen Lentur Sekunder</h3></summary>
<p><strong>Catatan:</strong> Gaya P pada jarak e = P konsentris + momen M_0 = P*e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenaikan tajam tegangan tekan akibat e kecil.</p>
<h4>Poin bahasan</h4><ul><li>sigma = P/A + M*c/I.</li><li>Momen diperbesar P*y di kolom langsing.</li><li>Rasio e*c / r^2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>e = eksentrisitas beban (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pendekatan cepat pada P/P_cr rendah: P/A + P*e*c/I.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d=40 mm (c=20, r=10), e=2 mm -> e*c/r^2 = 0,40 (+40% tegangan lentur). Latihan: bila e=5 mm? (kunci: 1,00).</p>
<h4>Batas Cakupan</h4><p>Rumus eksak Secant di Bab 18.</p>
<h4>Keterkaitan</h4><p>Hubungan rakitan dengan keamanan.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.4.</p>
</details>
<details><summary><h3>C. Uji Kelurusan di Bengkel dan Dampak Pengangkutan</h3></summary>
<p><strong>Catatan:</strong> Pencegahan bengkok sebelum pemasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan toleransi kelurusan gambar kerja.</p>
<h4>Poin bahasan</h4><ul><li>Mistar presisi, benang tarik, atau laser.</li><li>Ganjal penyimpanan pipa panjang.</li><li>Tolak batang penyok.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Straightness ASME Y14.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan toleransi kelurusan pada batang piston dan tiang panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Penyok 1 mm di dinding pipa tipis memicu tekuk dini. Latihan: bahaya menumpuk beban di tengah pipa panjang di gudang? (kunci: menimbulkan lengkungan awal permanen).</p>
<h4>Batas Cakupan</h4><p>Aspek fabrikasi praktis.</p>
<h4>Keterkaitan</h4><p>Menjaga validitas Bab 2.</p>
<p><strong>Sumber:</strong> ASME Y14.5-2018.</p>
</details>
<details><summary><h3>D. Mengukur Sensitivitas Penurunan Kapasitas di Dekat Titik (KL/r)_1</h3></summary>
<p><strong>Catatan:</strong> Kolom menengah paling peka terhadap imperfeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Alasan faktor keamanan ekstra di zona transisi.</p>
<h4>Poin bahasan</h4><ul><li>Efek luluh dan tekuk saling memperkuat.</li><li>Hasil uji lab paling menyebar di sekitar KL/r=100.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Zona sensitivitas imperfeksi maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Waspadai KL/r sekitar 80–130 pada baja.</p>
<h4>Contoh &amp; latihan</h4><p>Kolom sangat panjang mengikuti Euler cukup rapi. Latihan: mengapa inspeksi kelurusan ketat wajib di zona transisi? (kunci: sensitivitas imperfeksi paling tinggi).</p>
<h4>Batas Cakupan</h4><p>Konsep sebaran kekuatan kolom.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 16.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); AISC 360-22.</p>
</details>
<details><summary><h3>E. Strategi Desain Tahan Imperfeksi</h3></summary>
<p><strong>Catatan:</strong> Tindakan murah kebal eksentrisitas tak terduga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Optimasi bentuk dan sambungan ujung.</p>
<h4>Poin bahasan</h4><ul><li>Profil simetris tertutup (SHS/pipa).</li><li>Sendi bola/spherical washer.</li><li>Ujung rata tegak lurus sumbu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Desain self-centering.</p>
<h4>Rumus &amp; prosedur</h4><p>Rancang permukaan kontak ujung rata tegak lurus.</p>
<h4>Contoh &amp; latihan</h4><p>Spherical washer di dongkrak menjaga gaya dekat pusat sumbu. Latihan: manfaat pipa bulat dibanding siku tunggal? (kunci: simetri penuh, r sama ke segala arah).</p>
<h4>Batas Cakupan</h4><p>Ringkasan mitigasi imperfeksi.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 10.</p>
<p><strong>Sumber:</strong> Norton (2020).</p>
</details>
</details>

<details><summary><h2>Bab 10: Kolom Berpenampang Majemuk dan Jari-Jari Girasi Minimumnya</h2></summary>
<p><strong>Catatan:</strong> Menghitung I_min dan r_min profil rakitan dengan teorema Steiner.</p>
<details><summary><h3>A. Menghitung r_min Profil Gabungan Menggunakan Teorema Sumbu Sejajar</h3></summary>
<p><strong>Catatan:</strong> Menjauhkan dua profil kecil dari sumbu pusat menaikkan r drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung I gabungan dan r_min.</p>
<h4>Poin bahasan</h4><ul><li>I = sum(I_ci + A_i * d_i^2).</li><li>A_total = sum(A_i).</li><li>r_min = sqrt(min(I_x, I_y) / A_total).</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_i = jarak ke sumbu netral gabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih I terkecil, bagi A_total, tarik akar.</p>
<h4>Contoh &amp; latihan</h4><p>Dua kanal C disusun box menaikkan I_y tajam tanpa tambah luas baja. Latihan: hitung r bila I_min=4e6 mm^4, A=2000 mm^2 (kunci: 44,72 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi pengikat kaku bekerja satu kesatuan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 2B Buku 40.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3.</p>
</details>
<details><summary><h3>B. Desain Kolom Seimbang (Balanced Section: I_x = I_y)</h3></summary>
<p><strong>Catatan:</strong> Spasi s dua kanal agar kekuatan kedua sumbu sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan kelemahan sumbu minor.</p>
<h4>Poin bahasan</h4><ul><li>Setel I_x = I_y.</li><li>Selesaikan spasi s dari persamaan Steiner.</li></ul>
<h4>Definisi &amp; notasi</h4><p>s = spasi bersih antar-punggung profil (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Samakan r_x = r_y bila KL kedua sumbu sama.</p>
<h4>Contoh &amp; latihan</h4><p>Box section memangkas KL/r sumbu lemah menyamai sumbu kuat. Latihan: mengapa WF tunggal kurang seimbang dibanding box untuk kolom bebas? (kunci: I_y jauh lebih kecil dari I_x).</p>
<h4>Batas Cakupan</h4><p>Bila KL berbeda, samakan rasio KL/r bukan I.</p>
<h4>Keterkaitan</h4><p>Efisiensi bobot tiang derek.</p>
<p><strong>Sumber:</strong> AISC Manual; Gere & Goodno (2018).</p>
</details>
<details><summary><h3>C. Peran Pelat Penghubung (Lacing / Batten Plates) dan Jarak Maksimum</h3></summary>
<p><strong>Catatan:</strong> Cegah profil tunggal menekuk sendiri-sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cek kelangsingan sub-batang antar-batten.</p>
<h4>Poin bahasan</h4><ul><li>a / r_individu <= 0,75 * (KL/r)_utuh.</li><li>Las penuh pada tiap titik.</li><li>Hindari ikat ujung saja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = jarak antar-pelat pengikat.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek ganda: global utuh dan lokal segmen.</p>
<h4>Contoh &amp; latihan</h4><p>Dua siku diikat tiap 400 mm jauh lebih kaku dari hanya dilas ujung. Latihan: bahaya jarak lacing terlalu lebar? (kunci: sub-batang menekuk lokal duluan).</p>
<h4>Batas Cakupan</h4><p>Detail penuh lacing di AISC Sec. E6.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 21.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. E6.</p>
</details>
<details><summary><h3>D. Sumbu Utama Miring pada Profil Siku Tunggal (Single Angle)</h3></summary>
<p><strong>Catatan:</strong> r_min siku sama kaki berada di sumbu diagonal z-z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cegah salah pakai r_x katalog untuk batang siku.</p>
<h4>Poin bahasan</h4><ul><li>r_z ~ 0,6 * r_x.</li><li>Wajib baca kolom r_z tabel.</li><li>Salah pakai r_x melencengkan P_cr ~2,4–3x!</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_z = jari-jari girasi diagonal minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu pakai r_z untuk siku tunggal tanpa penahan penuh.</p>
<h4>Contoh &amp; latihan</h4><p>L50x50x5: r_x=15 mm vs r_z=9,7 mm -> rasio (15/9,7)^2 = 2,39x terlalu optimistis! Latihan: persen over-prediction bila salah pakai r_x? (kunci: +139%).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada rangka mesin Bab 24.</p>
<h4>Keterkaitan</h4><p>Penting bagi rangka baja ringan.</p>
<p><strong>Sumber:</strong> Tabel Baja Siku SNI/JIS; AISC Manual.</p>
</details>
<details><summary><h3>E. Ringkasan Audit Jari-Jari Girasi Minimum</h3></summary>
<p><strong>Catatan:</strong> Checklist r_min sebelum menghitung KL/r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cegah kekeliruan sumbu lemah.</p>
<h4>Poin bahasan</h4><ul><li>Cek r_x, r_y, dan r_z.</li><li>Satuan r dan L sama-sama mm.</li><li>Cek kekakuan pengikat majemuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r_min = min(r_x, r_y, r_z).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat sumbu penentu di samping angka r_min.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'r_min = r_z = 9,7 mm (L50x50x5).' Latihan: profil tunggal yang memiliki r_x = r_y = r_z? (kunci: pipa bulat atau bulat pejal).</p>
<h4>Batas Cakupan</h4><p>Berlaku hingga Bab 24.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 11.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); AISC 360-22.</p>
</details>
</details>

<details><summary><h2>Bab 11: Pengaruh Titik Tahan Samping terhadap Panjang Tekuk Efektif</h2></summary>
<p><strong>Catatan:</strong> Cara paling hemat menaikkan kapasitas tekuk: memasang bracing lateral.</p>
<details><summary><h3>A. Pengaruh Satu Penahan Samping di Tengah Bentang (L -&gt; L/2)</h3></summary>
<p><strong>Catatan:</strong> Memaksa mode kedua (n=2) dengan beban 4x lipat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung ulang P_cr bila hanya satu sumbu ditahan.</p>
<h4>Poin bahasan</h4><ul><li>Arah tertahan: L_e = 0,5L.</li><li>Arah bebas: L_e = 1,0L.</li><li>Keduanya ditahan: P_cr naik 4x.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_ex vs L_ey terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi ulang KL/r kedua sumbu pasca-bracing.</p>
<h4>Contoh &amp; latihan</h4><p>Bracing sumbu lemah WF bisa menaikkan kapasitas y-y 4x menyamai x-x. Latihan: kenaikan dengan 2 brace sama jarak (L/3)? (kunci: 9x).</p>
<h4>Batas Cakupan</h4><p>Brace harus ditambatkan ke titik kaku.</p>
<h4>Keterkaitan</h4><p>Dasar Bab 21.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3.</p>
</details>
<details><summary><h3>B. Penahan Samping Asimetris (Jarak a dan b Tidak Sama)</h3></summary>
<p><strong>Catatan:</strong> Segmen terpanjang selalu menentukan tekuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tempatkan brace sedekat mungkin ke L/2.</p>
<h4>Poin bahasan</h4><ul><li>Brace di 0,3L memberi segmen kritis 0,7L.</li><li>P_cr hanya naik 2,04x alih-alih 4x.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_kritis = max(a, b).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan segmen terpanjang di antara dua simpul.</p>
<h4>Contoh &amp; latihan</h4><p>L=4 m ditahan di 1 m -> segmen kritis 3 m -> naik 1,78x saja. Latihan: bila satu brace dipasang di 1,6 m (membagi bentang 4 m menjadi 1,6 m dan 2,4 m)? (kunci: segmen kritis 2,4 m, naik 2,78x).</p>
<h4>Batas Cakupan</h4><p>Konservatif mengabaikan kontinuitas antar-segmen.</p>
<h4>Keterkaitan</h4><p>Panduan tata letak pengaku.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 10.3.</p>
</details>
<details><summary><h3>C. Syarat Kekakuan dan Gaya Minimum Batang Penahan Samping (Bracing)</h3></summary>
<p><strong>Catatan:</strong> Aturan praktis 2% beban aksial kolom untuk merancang brace.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pastikan brace cukup kaku menahan gaya lateral kecil.</p>
<h4>Poin bahasan</h4><ul><li>Gaya brace ~ 1–2% P_kolom.</li><li>Brace lembek gagal membentuk simpul.</li><li>Baut rapat tanpa slip.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_brace ~ 0,02 * P_kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>Rancang brace menahan minimal 2% beban kolom utama.</p>
<h4>Contoh &amp; latihan</h4><p>Kolom 200 kN butuh bracing kuat minimal 4 kN. Latihan: untuk kolom 500 kN? (kunci: 10 kN).</p>
<h4>Batas Cakupan</h4><p>Eksak rujuk AISC Appendix 6.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 21.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 6.</p>
</details>
<details><summary><h3>D. Menyeimbangkan Bracing dengan Kebutuhan Akses Ruang Mesin</h3></summary>
<p><strong>Catatan:</strong> Tradeoff efisiensi struktur vs kemudahan perawatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Sisi tertutup braced, sisi akses bebas berprofil lebih kuat.</p>
<h4>Poin bahasan</h4><ul><li>Brace diagonal menutup pintu servis.</li><li>Evaluasi dua sumbu independen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keseimbangan aksesibilitas vs stabilitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tata letak bracing bersamaan dengan jalur operator.</p>
<h4>Contoh &amp; latihan</h4><p>Rangka pengemas biasanya braced di 3 sisi dan portal terbuka di depan. Latihan: efek sisi depan tanpa bracing terhadap K? (kunci: K naik > 1, sway frame).</p>
<h4>Batas Cakupan</h4><p>Spesifik proyek.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori ke praktik rangka.</p>
<p><strong>Sumber:</strong> Mott et al. (2018).</p>
</details>
<details><summary><h3>E. Ringkasan Audit Simpul Penahan Samping</h3></summary>
<p><strong>Catatan:</strong> Tiga butir verifikasi efektivitas bracing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari penahan semu yang ikut bergoyang.</p>
<h4>Poin bahasan</h4><ul><li>Tertambat ke struktur kaku?</li><li>Tahan gaya ~2% P_kolom?</li><li>Cek segmen terpanjang L_kritis?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Verifikasi bracing nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Lacak jalur gaya lateral hingga ke fondasi.</p>
<h4>Contoh &amp; latihan</h4><p>Palang datar tanpa diagonal tetap bergoyang bersama (sway). Latihan: mengapa palang datar saja gagal mencegah sway? (kunci: tidak membentuk segitiga kaku).</p>
<h4>Batas Cakupan</h4><p>Menyiapkan Bab 12.</p>
<h4>Keterkaitan</h4><p>Mencegah salah hitung Bab 12.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. C2.</p>
</details>
</details>

<details><summary><h2>Bab 12: Kesalahan Memakai Panjang Fisik Batang sebagai Panjang Efektif</h2></summary>
<p><strong>Catatan:</strong> Kesalahan paling mematikan dalam kolom: mengabaikan faktor K.</p>
<details><summary><h3>A. Fatalnya Mengasumsikan K = 1,0 pada Kolom Jepit-Bebas (Tiang Kantilever)</h3></summary>
<p><strong>Catatan:</strong> Galat 4x lipat bila tiang kantilever dihitung sebagai sendi-sendi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan besarnya over-prediction akibat melupakan K=2,0.</p>
<h4>Poin bahasan</h4><ul><li>K=1 memberi P_cr 4x lebih besar dari kenyataan.</li><li>Cek apakah ujung atas bebas bergeser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio galat = K_benar^2 / 1^2 = 4,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertanyaan pertama: apakah ujung atas bisa bergeser ke samping?</p>
<h4>Contoh &amp; latihan</h4><p>Kanopi bebas L=3 m (K=2,0, L_e=6 m) yang dihitung L=3 m tampak 400 kN padahal hanya 100 kN! Latihan: galat bila K desain 2,10 diabaikan? (kunci: 4,41x).</p>
<h4>Batas Cakupan</h4><p>Khusus kolom tak tertumpu translasi.</p>
<h4>Keterkaitan</h4><p>Menguatkan Bab 3.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 4-2.</p>
</details>
<details><summary><h3>B. Memakai K = 0,50 pada Kolom Ber-jepit Semu (Baut Tipis)</h3></summary>
<p><strong>Catatan:</strong> Risiko menganggap sambungan baut tipis sebagai jepit sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari desain terlalu ramping pada sambungan berputar sebagian.</p>
<h4>Poin bahasan</h4><ul><li>Baut tunggal bekerja mendekati sendi.</li><li>K=0,5 alih-alih 1,0 melenceng 4x terlalu tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio galat = 1,0^2 / 0,5^2 = 4,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ragu, pakai K=1,0 sebagai batas aman.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat dasar tipis 2 baut mudah terangkat. Latihan: nilai K aman sambungan itu? (kunci: 1,0).</p>
<h4>Batas Cakupan</h4><p>Diperdalam Bab 19.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 13 Buku 40.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 7.</p>
</details>
<details><summary><h3>C. Mengabaikan Goyangan Samping (Sidesway) pada Portal Rangka</h3></summary>
<p><strong>Catatan:</strong> Portal braced (K<=1) vs sway (K>=1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan K > 2,0 pada rangka tanpa diagonal.</p>
<h4>Poin bahasan</h4><ul><li>Portal bebas goyang: K = 1,2 hingga > 3,0.</li><li>Diagonal silang turunkan K ke <= 1,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Braced vs sway frame.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek adanya diagonal/dinding geser sebelum membolehkan K <= 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Meja berat tanpa diagonal bergeser seperti jajar genjang. Latihan: cara termurah mengubah sway ke braced? (kunci: pasang cross-bracing diagonal).</p>
<h4>Batas Cakupan</h4><p>Nomogram portal di Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Menutup jebakan identifikasi K.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. C1.</p>
</details>
<details><summary><h3>D. Mencampur Panjang Bersih vs Panjang Pusat-ke-Pusat Sendi</h3></summary>
<p><strong>Catatan:</strong> Titik ukur L pada batang penghubung dan silinder hidrolik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cegah pengurangan L tidak konservatif.</p>
<h4>Poin bahasan</h4><ul><li>Batang pin: ukur pusat pin ke pusat pin.</li><li>Silinder hidrolik: ukur saat terentang penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_pin-ke-pin >= L_bersih.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur jarak antar-pusat sambungan nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Memakai 180 mm alih-alih 200 mm memberi P_cr +23,5% terlalu optimistis. Latihan: hitung galat (200/180)^2 (kunci: 1,235 atau +23,5%).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh link mekanik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 8 dan 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); ISO 3320.</p>
</details>
<details><summary><h3>E. Daftar Periksa Lima Poin Verifikasi Faktor K dan L_e</h3></summary>
<p><strong>Catatan:</strong> Audit diri cepat sebelum menghitung Euler/Johnson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan kesalahan manusia.</p>
<h4>Poin bahasan</h4><ul><li>Ujung bebas translasi?</li><li>Benar jepit atau sendi?</li><li>Ada diagonal anti-sway?</li><li>L pusat-ke-pusat?</li><li>Cek terpisah X dan Y?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist QA stabilitas kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan 5 poin ini pada laporan kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan baik: 'K=2,10 (jepit-bebas tak berpengaku, AISC desain).' Latihan: perbaiki 'P_cr pakai L=2 m' (kunci: wajib cantumkan nilai K dan kondisi ujung).</p>
<h4>Batas Cakupan</h4><p>Standar dokumentasi internal.</p>
<h4>Keterkaitan</h4><p>Menutup paruh pertama sebelum Bab 13.</p>
<p><strong>Sumber:</strong> AISC 360-22; ISO 9001:2015.</p>
</details>
</details>

<details><summary><h2>Bab 13: Hubungan Stabilitas Batang dengan Getaran Struktur Buku Rumpun Getaran Sekilas</h2></summary>
<p><strong>Catatan:</strong> Gaya tekan aksial menurunkan frekuensi alami hingga menuju nol tepat di beban tekuk P_cr.</p>
<details><summary><h3>A. Penurunan Frekuensi Alami Lentur akibat Gaya Tekan Aksial</h3></summary>
<p><strong>Catatan:</strong> Pendekatan f_n(P) = f_n0 * sqrt(1 - P/P_cr).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tekuk sebagai kondisi frekuensi alami sama dengan nol.</p>
<h4>Poin bahasan</h4><ul><li>Tarik menaikkan f_n; tekan menurunkan f_n.</li><li>Saat P=P_cr, f_n=0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n0 = frekuensi alami tanpa beban aksial (Hz).</p>
<h4>Rumus &amp; prosedur</h4><p>f_n / f_n0 = sqrt(1 - P/P_cr).</p>
<h4>Contoh &amp; latihan</h4><p>f_n0=40 Hz pada P=0,75*P_cr turun ke 20 Hz. Latihan: f_n bila P=0,36*P_cr, f_n0=50 Hz? (kunci: 40,0 Hz).</p>
<h4>Batas Cakupan</h4><p>Analisis modal penuh di rumpun Getaran Mekanik (Buku 31–35).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 41 ke rumpun Getaran.</p>
<p><strong>Sumber:</strong> Rao (2017), 6th ed.; Timoshenko & Gere (1961).</p>
</details>
<details><summary><h3>B. Konsep Beban Aksial pada Metode Pengukuran P_cr Tak Merusak</h3></summary>
<p><strong>Catatan:</strong> Estimasi P_cr tanpa merusak kolom via penurunan f_n^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Plot linear f_n^2 vs P memotong sumbu di P_cr.</p>
<h4>Poin bahasan</h4><ul><li>Aman karena berhenti jauh sebelum tekuk.</li><li>Mencakup kekakuan tumpuan aktual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n^2 = f_n0^2 * (1 - P/P_cr).</p>
<h4>Rumus &amp; prosedur</h4><p>Ekstrapolasi garis lurus dari data uji beban ringan.</p>
<h4>Contoh &amp; latihan</h4><p>Dua titik uji beban ringan memberi kemiringan langsung menuju P_cr. Latihan: alasan metode disebut tak merusak? (kunci: berhenti jauh di bawah P_cr).</p>
<h4>Batas Cakupan</h4><p>Wawasan konsep pengukuran.</p>
<h4>Keterkaitan</h4><p>Melengkapi validasi eksperimental.</p>
<p><strong>Sumber:</strong> Inman (2014), 4th ed.</p>
</details>
<details><summary><h3>C. Risiko Resonansi pada Tiang Mesin Bergetar Berbeban Tekan</h3></summary>
<p><strong>Catatan:</strong> Beban tekan membuat f_n turun masuk ke zona putaran motor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari resonansi akibat koreksi beban aksial terabaikan.</p>
<h4>Poin bahasan</h4><ul><li>Koreksi f_n0 dengan sqrt(1 - P/P_cr).</li><li>Jaga jarak aman >= 20% dari eksitasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio frekuensi kerja vs f_n(P).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek silang tim getaran bila P >= 0,25*P_cr.</p>
<h4>Contoh &amp; latihan</h4><p>Tiang kompresor f_n=35 Hz bisa turun tepat ke 25 Hz eksitasi. Latihan: rasio f_n pada P/P_cr=0,50? (kunci: 0,707).</p>
<h4>Batas Cakupan</h4><p>Getaran parametrik di luar lingkup.</p>
<h4>Keterkaitan</h4><p>Menutup batas cakupan stabilitas dinamik.</p>
<p><strong>Sumber:</strong> Rao (2017), 6th ed.</p>
</details>
<details><summary><h3>D. Peran Faktor Keamanan Tekuk dalam Menjaga Jarak Frekuensi</h3></summary>
<p><strong>Catatan:</strong> n_tekuk >= 2,5–3 otomatis membatasi turunnya f_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Manfaat tambahan faktor keamanan besar.</p>
<h4>Poin bahasan</h4><ul><li>n=3 -> f_n masih 81,6%.</li><li>n=1,2 -> f_n jatuh ke 40,8%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>f_n / f_n0 = sqrt(1 - 1/n).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek proporsi frekuensi tersisa dari n desain.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan n=4, f_n bertahan di 86,6%. Latihan: persen f_n tersisa bila n=2? (kunci: 70,7%).</p>
<h4>Batas Cakupan</h4><p>Khusus kolom ramping elastis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 16.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>E. Ringkasan Batas Antara Buku 41 dan Rumpun Getaran</h3></summary>
<p><strong>Catatan:</strong> Fokus Buku 41 pada stabilitas statik kuasi-tunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan analisis getaran terpisah wajib dilakukan.</p>
<h4>Poin bahasan</h4><ul><li>Beban tetap/lambat -> Buku 41.</li><li>Berdenyut/kejut periodik -> Getaran Mekanik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas statik vs dinamik.</p>
<h4>Rumus &amp; prosedur</h4><p>Keduanya berbagi EI dan L_e.</p>
<h4>Contoh &amp; latihan</h4><p>Tiang gudang cukup Buku 41; tiang press berdenyut butuh cek resonansi. Latihan: parameter geometri identik di kedua buku? (kunci: EI dan L_e).</p>
<h4>Batas Cakupan</h4><p>Menjaga fokus cakupan.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 14.</p>
<p><strong>Sumber:</strong> Rao (2017).</p>
</details>
</details>

<details><summary><h2>Bab 14: Studi Penutup: Batang Tekan Dongkrak Ulir dan Tiang Penyangga Kanopi Bengkel</h2></summary>
<p><strong>Catatan:</strong> Dua studi kasus nyata mempraktikkan K, KL/r, Euler/Johnson, dan faktor keamanan.</p>
<details><summary><h3>A. Kasus 1: Data Dongkrak Ulir dan Klasifikasi Rezim</h3></summary>
<p><strong>Catatan:</strong> Data inti ulir dongkrak terentang penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung KL/r berbasis d_r dan K=2,0.</p>
<h4>Poin bahasan</h4><ul><li>d_r=28, L_max=500 mm, K=2,0.</li><li>Baja E=200 GPa, Sy=350 MPa.</li><li>Beban kerja P=15 kN.</li></ul>
<h4>Definisi &amp; notasi</h4><p>r = 7,0 mm; L_e = 1000 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung KL/r vs (KL/r)_1.</p>
<h4>Contoh &amp; latihan</h4><p>KL/r = 142,9 > 106,2 (Euler). Latihan: luas inti A? (kunci: 615,8 mm^2).</p>
<h4>Batas Cakupan</h4><p>Tanpa beban samping horizontal.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab 8B.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 8-2.</p>
</details>
<details><summary><h3>B. Kasus 1: Beban Kritis dan Faktor Keamanan Dongkrak</h3></summary>
<p><strong>Catatan:</strong> P_cr Euler dan cek n >= 3,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Evaluasi kelayakan beban kerja 15 kN.</p>
<h4>Poin bahasan</h4><ul><li>I = 30.172 mm^4.</li><li>P_cr = pi^2*EI/L_e^2.</li><li>n = P_cr / 15 kN.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_target >= 3,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_cr lalu bagi P kerja.</p>
<h4>Contoh &amp; latihan</h4><p>P_cr = 59,56 kN -> n = 3,97 (>= 3,0, LULUS). Latihan: P_all bila n=3,5? (kunci: 17,02 kN).</p>
<h4>Batas Cakupan</h4><p>Tegangan geser dan torsi ulir dicek terpisah.</p>
<h4>Keterkaitan</h4><p>Pembanding Kasus 2.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 4 & 8.</p>
</details>
<details><summary><h3>C. Kasus 2: Tiang Penyangga Kanopi Bengkel (Pipa Bulat)</h3></summary>
<p><strong>Catatan:</strong> Tiang pipa kantilever D=100, d=90, L=3000 mm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pakai K desain AISC = 2,10.</p>
<h4>Poin bahasan</h4><ul><li>t=5 mm, E=200 GPa, Sy=250 MPa.</li><li>L_e = 6300 mm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A=1492 mm^2; I=1,69x10^6 mm^4; r=33,63 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek KL/r terhadap 125,7 dan batas 200.</p>
<h4>Contoh &amp; latihan</h4><p>KL/r = 187,3 (Euler, <= 200!). Latihan: rasio D/t? (kunci: 20, aman non-slender).</p>
<h4>Batas Cakupan</h4><p>Beban angin perlu cek lentur tambahan.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 3, 4, dan 8.</p>
<p><strong>Sumber:</strong> AISC 360-22; Budynas &amp; Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>D. Kasus 2: Kapasitas Kritis dan Manfaat Pemasangan Palang Pengaku</h3></summary>
<p><strong>Catatan:</strong> P_cr tiang kanopi dan lonjakan kapasitas bila ujung atas ditahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Dampak rekayasa perubahan faktor K.</p>
<h4>Poin bahasan</h4><ul><li>K=2,10 memberi P_cr terbatas.</li><li>Ikat ujung atas ke dinding turunkan K ke ~0,8–1,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kenaikan Euler = (2,10 / K_baru)^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sebelum dan sesudah diikat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada K=2,10, P_cr = 84,0 kN (P_all n=2,5: 33,6 kN). Ikat ke dinding (K=1,0) turunkan KL/r ke 89,2 (Johnson!). Latihan: kenaikan Euler jika K=2,10 ke 1,05? (kunci: 4,0x).</p>
<h4>Batas Cakupan</h4><p>Sambungan pengikat tahan gaya lateral bracing.</p>
<h4>Keterkaitan</h4><p>Menguatkan Bab 11 dan 12.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 7.</p>
</details>
<details><summary><h3>E. Pelajaran Utama dan Daftar Audit Dua Kasus</h3></summary>
<p><strong>Catatan:</strong> Poin kunci tiap proyek kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Evaluasi berurutan K -> r_min -> KL/r -> rezim -> n.</p>
<h4>Poin bahasan</h4><ul><li>Pakai d_r untuk ulir.</li><li>K desain konservatif.</li><li>Cek transisi sebelum rumus akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>5 langkah baku analisis kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>L_e -> r_min -> KL/r -> Euler/Johnson -> P_all.</p>
<h4>Contoh &amp; latihan</h4><p>K dan KL/r adalah penentu utama keberhasilan desain kolom. Latihan: langkah paling sering salah dilakukan pemula? (kunci: memakai K=1 atau memakai d nominal ulir).</p>
<h4>Batas Cakupan</h4><p>Menutup studi kasus utama.</p>
<h4>Keterkaitan</h4><p>Mengarah ke Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>F. Ringkasan Verifikasi Akhir Dua Kasus Studi Kolom</h3></summary>
<p><strong>Catatan:</strong> Checklist akhir sebelum hasil studi diteruskan ke produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pastikan tidak ada langkah K, r_min, D/t, atau rezim terlewat.</p>
<h4>Poin bahasan</h4><ul><li>Kasus 1: d_r=28, K=2,0, Euler, n=3,97 (LULUS).</li><li>Kasus 2: D/t=20 (non-slender), K=2,10, KL/r=187,3 <= 200 (Euler).</li><li>Rekomendasi: perkuat sambungan atas kanopi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lembar audit akhir studi kasus.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek ulang tiap angka P_cr dengan skrip independen.</p>
<h4>Contoh &amp; latihan</h4><p>Perubahan kecil K atau r bisa memindah rezim Euler-Johnson. Latihan: kesimpulan teknis bila beban atap kanopi naik 50%? (kunci: wajib perbesar pipa atau ikat ujung atas).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup desain angkur beton.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju Bab 15.</p>
<p><strong>Sumber:</strong> AISC 360-22; Budynas & Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 15: Latihan Menentukan Apakah Satu Batang Ditentukan oleh Euler atau Johnson</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu mengasah ketepatan memilih rumus pada berbagai material dan tumpuan.</p>
<details><summary><h3>A. Algoritma Tiga Langkah Penentu Rezim Kolom</h3></summary>
<p><strong>Catatan:</strong> Flowchart ringkas tanpa tebakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Klasifikasi sembarang kolom < 1 menit.</p>
<h4>Poin bahasan</h4><ul><li>1) (KL/r)_1 = sqrt(2*pi^2*E/Sy).</li><li>2) KL/r aktual.</li><li>3) >= batas -> Euler; < batas -> Johnson.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai batas bergantung E dan Sy.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kedua angka berdampingan sebelum memilih rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=400, E=200 GPa -> (KL/r)_1=99,3. Latihan: kuningan E=100 GPa, Sy=200 MPa? (kunci: 99,3).</p>
<h4>Batas Cakupan</h4><p>Kriteria transisi klasik Shigley/Johnson.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 4 dan 5.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>B. Latihan Kasus 1: Mengubah Kondisi Ujung pada Batang Identik</h3></summary>
<p><strong>Catatan:</strong> Satu batang berpindah rezim hanya karena ubah tumpuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Interaksi langsung antara K dan rumus.</p>
<h4>Poin bahasan</h4><ul><li>L=1200, r=10, Sy=250 (batas 125,7).</li><li>K=2,0 -> 240 (Euler).</li><li>K=1,0 -> 120 (Johnson).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perubahan rezim akibat ubah K.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang KL/r tiap kali tumpuan berubah.</p>
<h4>Contoh &amp; latihan</h4><p>K=0,65 turunkan KL/r ke 78 (Johnson). Latihan: rezim bila K=1,2? (kunci: KL/r=144, Euler).</p>
<h4>Batas Cakupan</h4><p>Pakai K desain untuk kapasitas akhir.</p>
<h4>Keterkaitan</h4><p>Menekankan Bab 3.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3.</p>
</details>
<details><summary><h3>C. Latihan Kasus 2: Mengganti Material pada Geometri Tetap</h3></summary>
<p><strong>Catatan:</strong> Perubahan Sy mengubah rezim tanpa mengubah E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung ulang (KL/r)_1 tiap ganti grade.</p>
<h4>Poin bahasan</h4><ul><li>KL/r=110 tetap.</li><li>A36 (batas 125,7): Johnson.</li><li>Sy=500 (batas 88,9): Euler.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pergeseran batas transisi akibat Sy.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbarui (KL/r)_1 sebelum hitung ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada KL/r=110: A36 memberi 154,2 MPa (Johnson) vs Sy=500 memberi 163,1 MPa (Euler). Latihan: beda persen keduanya? (kunci: hanya +5,8%).</p>
<h4>Batas Cakupan</h4><p>Baja kuat mubazir di zona langsing.</p>
<h4>Keterkaitan</h4><p>Memperjelas Subbab 4E.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. 4-25.</p>
</details>
<details><summary><h3>D. Latihan Kasus 3: Pemeriksaan Silang Kesalahan Memakai Rumus Terbalik</h3></summary>
<p><strong>Catatan:</strong> Magnitudo galat bila Euler keliru dipakai di KL/r=60.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bahaya fatal salah klasifikasi rezim.</p>
<h4>Poin bahasan</h4><ul><li>KL/r=60, Sy=250 MPa.</li><li>Johnson benar: 221,5 MPa.</li><li>Euler keliru: 548,3 MPa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbandingan sigma_Euler vs sigma_Johnson.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kewajaran akhir: sigma_cr <= Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Selisih di KL/r=60: Johnson 221,5 vs Euler 548,3 MPa. Latihan: persen over-prediction? (kunci: +147,5%).</p>
<h4>Batas Cakupan</h4><p>Cek akhir menangkap salah rezim.</p>
<h4>Keterkaitan</h4><p>Mencegah salah hitung Bab 12.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 10.2.</p>
</details>
<details><summary><h3>E. Latihan Mandiri Lima Soal Ringkas dengan Kunci</h3></summary>
<p><strong>Catatan:</strong> Bank latihan cepat mandiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penguasaan penuh transisi Euler-Johnson.</p>
<h4>Poin bahasan</h4><ul><li>E=200 GPa (baja), 69 GPa (alu).</li><li>Tentukan (KL/r)_1, KL/r, rezim, sigma_cr.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Latihan mandiri terukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Ikuti algoritma Subbab 15A.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=300, L=1800, r=15, K=1 -> batas 114,7, KL/r=120 -> Euler -> 137,1 MPa. Latihan: alu Sy=276, KL/r=60? (kunci: batas 70,2 -> Johnson -> 175,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Gunakan satuan MPa dan mm.</p>
<h4>Keterkaitan</h4><p>Menutup latihan penentu rezim.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
</details>

<details><summary><h2>Bab 16: Faktor Keamanan Tekuk dan Mengapa Lebih Besar dari Faktor Luluh Biasa</h2></summary>
<p><strong>Catatan:</strong> Alasan memilih n_tekuk jauh lebih tinggi daripada desain tarik/luluh statik.</p>
<details><summary><h3>A. Sifat Katastropik Tanpa Peringatan pada Kegagalan Tekuk</h3></summary>
<p><strong>Catatan:</strong> Luluh tarik memberi peringatan vs runtuh tekuk mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Filosofi n = 2,5–4,0 untuk kolom.</p>
<h4>Poin bahasan</h4><ul><li>Tarik liat memanjang perlahan.</li><li>Tekuk melengkung seketika.</li><li>Peka terhadap cacat kelurusan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_tekuk = P_cr / P_izin.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai n lebih tinggi untuk kolom dibanding batang tarik.</p>
<h4>Contoh &amp; latihan</h4><p>Tarik baja n=1,5 vs tekan utama n=2,5–3,5. Latihan: dua sumber ketidakpastian besar pada kolom? (kunci: kelurusan awal dan eksentrisitas beban).</p>
<h4>Batas Cakupan</h4><p>Nilai n spesifik mengikuti kode proyek.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 9 dan 13.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3; AISC 360-22.</p>
</details>
<details><summary><h3>B. Rekomendasi Faktor Keamanan Berdasarkan Aplikasi</h3></summary>
<p><strong>Catatan:</strong> Rentang n praktis struktur, mesin, dan alat angkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan n proporsional terhadap risiko.</p>
<h4>Poin bahasan</h4><ul><li>AISC ASD: ~1,67.</li><li>Mesin industri: 2,5–3,5.</li><li>Alat angkat: 3,5–5,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rentang n desain kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih n dari konsekuensi gagal dan mutu inspeksi.</p>
<h4>Contoh &amp; latihan</h4><p>Dongkrak/crane butuh n lebih tinggi dari kaki rak gudang. Latihan: P_all bila P_cr=120 kN, n=3,0? (kunci: 40,0 kN).</p>
<h4>Batas Cakupan</h4><p>Rujuk standar wajib untuk sertifikasi.</p>
<h4>Keterkaitan</h4><p>Dipakai pada Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); ASME BTH-1.</p>
</details>
<details><summary><h3>C. Konsep Desain dengan Ketidakpastian Variabel (Sensitivitas n)</h3></summary>
<p><strong>Catatan:</strong> Dampak ketidakpastian K dan beban terhadap sisa margin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Uji apakah n=2,0 cukup aman.</p>
<h4>Poin bahasan</h4><ul><li>Error K +20% menggerus P_cr Euler 30,6%.</li><li>Beban kejut +40% menghabiskan n=2,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Margin tersisa pasca-deviasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji skenario terburuk (K +15%, beban +20%).</p>
<h4>Contoh &amp; latihan</h4><p>P_cr=100, P=50 (n=2,0) dengan deviasi tersebut menyisakan n efektif 1,26. Latihan: sisa n bila P=30 kN dengan K +15% tanpa kenaikan beban? (kunci: 2,52; bila beban ikut +20% menjadi 36 kN maka n = 2,10).</p>
<h4>Batas Cakupan</h4><p>Pendekatan deterministik sederhana.</p>
<h4>Keterkaitan</h4><p>Cegah rasa aman semu.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 1.</p>
</details>
<details><summary><h3>D. Menghindari Pemakaian Faktor Keamanan Ganda yang Boros</h3></summary>
<p><strong>Catatan:</strong> ASD (faktor tunggal n) vs LRFD (faktor beban + phi_c).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jangan mencampur kedua filosofi.</p>
<h4>Poin bahasan</h4><ul><li>ASD: P <= P_cr / n.</li><li>LRFD: gamma*P <= phi_c*P_cr.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ASD vs LRFD.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih satu filosofi secara konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Beban sudah dikali 1,2D+1,6L jangan dibagi lagi n=1,67. Latihan: filosofi lazim buku Shigley? (kunci: faktor keamanan tunggal n).</p>
<h4>Batas Cakupan</h4><p>Rujuk kode struktur gedung.</p>
<h4>Keterkaitan</h4><p>Konsistensi disiplin desain.</p>
<p><strong>Sumber:</strong> AISC 360-22, Chapter B & E.</p>
</details>
<details><summary><h3>E. Ringkasan Pemilihan Faktor Keamanan Kolom</h3></summary>
<p><strong>Catatan:</strong> Dokumentasi alasan angka n dalam laporan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Prinsip konservatisme terukur.</p>
<h4>Poin bahasan</h4><ul><li>Cantumkan sumber standar n.</li><li>Catat apakah kejut sudah masuk.</li><li>Catat toleransi kelurusan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Justifikasi n.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis 1 kalimat alasan di samping n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'n=3,0 untuk alat angkat beban statik.' Latihan: apakah n=1,2 layak untuk dongkrak? (kunci: tidak, terlalu kecil).</p>
<h4>Batas Cakupan</h4><p>Menutup kolom konsentris standar.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 17.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 1 & 4.</p>
</details>
</details>

<details><summary><h2>Bab 17: Tekuk Lokal Dinding Tipis Profil Sekilas di Luar Rumus Kolom Utuh</h2></summary>
<p><strong>Catatan:</strong> Profil berdinding tipis dapat melipat lokal sebelum seluruh batang menekuk.</p>
<details><summary><h3>A. Perbedaan Tekuk Global (Kolom Utuh) vs Tekuk Lokal (Dinding/Flens)</h3></summary>
<p><strong>Catatan:</strong> Kerutan lokal pada kaleng atau sayap WF tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Euler/Johnson mengasumsikan penampang tak berubah bentuk.</p>
<h4>Poin bahasan</h4><ul><li>Global: sumbu batang bergeser utuh.</li><li>Lokal: dinding melipat setempat.</li><li>Terjadi pada b/t atau D/t sangat besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>b/t = rasio lebar terhadap tebal.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek b/t dan D/t terhadap AISC Table B4.1a.</p>
<h4>Contoh &amp; latihan</h4><p>Kaleng tipis remuk lokal saat satu lekukan kecil muncul. Latihan: dua profil rawan tekuk lokal? (kunci: pipa sangat tipis dan sayap kanal tipis).</p>
<h4>Batas Cakupan</h4><p>Lebar efektif penuh di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjaga batas Subbab 5D.</p>
<p><strong>Sumber:</strong> AISC 360-22, Table B4.1a.</p>
</details>
<details><summary><h3>B. Batas Rasio D/t pada Tabung Bulat Berongga (HSS)</h3></summary>
<p><strong>Catatan:</strong> Cek cepat menghindari kerutan dinding pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan pipa aman memakai Euler/Johnson.</p>
<h4>Poin bahasan</h4><ul><li>AISC: D/t <= 0,11*(E/Sy).</li><li>Baja Sy=250, E=200 GPa -> batas ~88.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D/t = rasio diameter luar terhadap tebal.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek D/t tiap pipa tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Sy=350, E=200 GPa -> batas D/t=62,9. Pipa 100x5 mm (D/t=20) aman. Latihan: pipa 200x2 mm? (kunci: D/t=100 > 62,9, rawan lokal).</p>
<h4>Batas Cakupan</h4><p>Aluminium memiliki batas berbeda.</p>
<h4>Keterkaitan</h4><p>Verifikasi kasus Bab 14C.</p>
<p><strong>Sumber:</strong> AISC 360-22, Table B4.1a.</p>
</details>
<details><summary><h3>C. Batas Rasio b/t pada Sayap dan Badan Profil I/WF serta Kotak</h3></summary>
<p><strong>Catatan:</strong> Elemen unstiffened vs stiffened.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Sisi kotak lebih tahan kerut dari ujung flens bebas.</p>
<h4>Poin bahasan</h4><ul><li>Unstiffened: batas b/t lebih ketat.</li><li>Stiffened: ditopang dua tepi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>lambda_r = batas kelangsingan elemen.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek status slender sebelum rumus kolom utuh.</p>
<h4>Contoh &amp; latihan</h4><p>Kotak las dari pelat sangat tipis rawan tekuk lokal sebelum P_cr global. Latihan: lebih tahan sisi kotak atau ujung sayap bebas? (kunci: sisi kotak).</p>
<h4>Batas Cakupan</h4><p>Reduksi AISC Sec. E7 di luar lingkup.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10A.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. B4 & E7.</p>
</details>
<details><summary><h3>D. Strategi Mencegah Tekuk Lokal dengan Rusuk dan Lipatan Tepi</h3></summary>
<p><strong>Catatan:</strong> Naikkan kekakuan dinding tipis tanpa menebalkan seluruh profil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Fungsi lip pada baja ringan C-channel.</p>
<h4>Poin bahasan</h4><ul><li>Lip menambah inersia tepi.</li><li>Diafragma internal/stiffener.</li><li>Perkecil lebar bebas b.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Stiffener / lip pengaku tepi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan tekukan bibir atau rusuk pada pelat b/t besar.</p>
<h4>Contoh &amp; latihan</h4><p>Profil baja ringan atap selalu berbibir tekuk di ujung sayap. Latihan: alasan bodi mobil berlekuk? (kunci: mencegah tekuk lokal pelat tipis).</p>
<h4>Batas Cakupan</h4><p>Cold-formed steel rujuk AISI S100.</p>
<h4>Keterkaitan</h4><p>Koneksi otomotif dan struktur ringan.</p>
<p><strong>Sumber:</strong> AISI S100; Ashby (2017).</p>
</details>
<details><summary><h3>E. Ringkasan Batas Verifikasi Elemen Dinding Tipis</h3></summary>
<p><strong>Catatan:</strong> Tiga cek cepat sebelum memercayai Euler/Johnson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari keruntuhan lokal tak terduga.</p>
<h4>Poin bahasan</h4><ul><li>D/t pipa.</li><li>b/t pelat/sayap.</li><li>Beralih ke AISC E7 atau tebalkan dinding bila lewat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prasyarat kolom utuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rasio D/t atau b/t di dekat A dan I.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan 'D/t=20 <= 88 (non-slender)' memastikan validitas. Latihan: risiko jika D/t=120 dipaksa Euler murni? (kunci: over-prediction, tekuk lokal duluan).</p>
<h4>Batas Cakupan</h4><p>Pengantar ringkas.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 18.</p>
<p><strong>Sumber:</strong> AISC 360-22, Chapter E.</p>
</details>
</details>

<details><summary><h2>Bab 18: Kolom dengan Beban Eksentris dan Rumus Secan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Solusi analitik eksak kolom tekan P pada jarak eksentrisitas e.</p>
<details><summary><h3>A. Persamaan Secant untuk Tegangan Tekan Maksimum</h3></summary>
<p><strong>Catatan:</strong> Rumus klasik beban eksentris tanpa iterasi diferensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sigma_max di serat tertekan tengah bentang.</p>
<h4>Poin bahasan</h4><ul><li>sigma_max = (P/A)*[1 + (e*c/r^2)*sec((KL/(2r))*sqrt(P/(EA)))].</li><li>Suku sec menangkap amplifikasi P-delta.</li></ul>
<h4>Definisi &amp; notasi</h4><p>e = eksentrisitas; c = jarak serat terluar; r = jari-jari girasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Argumen fungsi sec (1/cos) WAJIB dalam RADIAN!</p>
<h4>Contoh &amp; latihan</h4><p>Salah mode DEG membuat cos~1 dan gagal menangkap amplifikasi. Latihan: e*c/r^2 persegi h=60 (c=30, r^2=300), e=5 mm? (kunci: 0,50).</p>
<h4>Batas Cakupan</h4><p>Berlaku elastis sebelum sigma_max = Sy.</p>
<h4>Keterkaitan</h4><p>Memperdalam Bab 9.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (4-50); Hibbeler (2017), Sec. 13.4.</p>
</details>
<details><summary><h3>B. Menghitung Beban Luluh Eksentris secara Iteratif</h3></summary>
<p><strong>Catatan:</strong> Solusi numerik P saat sigma_max = Sy.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pencarian P dengan goal-seek/biseksi.</p>
<h4>Poin bahasan</h4><ul><li>P selalu < P_cr Euler.</li><li>e*c/r^2 besar menurunkan kapasitas tajam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_y,ecc = beban pemicu luluh pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Tebak P < P_cr, sesuaikan hingga sigma_max = Sy.</p>
<h4>Contoh &amp; latihan</h4><p>e*c/r^2=0,5 dapat memangkas kapasitas menengah 30–40%. Latihan: apakah superposisi linear sah untuk P_y,ecc? (kunci: tidak, non-linear).</p>
<h4>Batas Cakupan</h4><p>Pasca-luluh tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 6.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3; Beer et al. (2020), Sec. 10.3.</p>
</details>
<details><summary><h3>C. Hubungan Rumus Secant dengan Kurva Desain Eksentrisitas</h3></summary>
<p><strong>Catatan:</strong> Keluarga kurva e*c/r^2 = 0, 0,1, 0,5, 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Estimasi cepat tanpa iterasi trigonometri.</p>
<h4>Poin bahasan</h4><ul><li>Mendekati Euler di KL/r tinggi.</li><li>Di KL/r pendek, eksentrisitas sangat merugikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keluarga kurva Secant.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca kurva sesuai e*c/r^2 aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Bahkan e*c/r^2=0,10 menurunkan kolom KL/r=40 sekitar 10%. Latihan: rezim paling terpengaruh e*c/r^2? (kunci: kolom pendek-menengah).</p>
<h4>Batas Cakupan</h4><p>Asumsi kedua ujung sendi.</p>
<h4>Keterkaitan</h4><p>Memperjelas Bab 9.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Fig. 13-17.</p>
</details>
<details><summary><h3>D. Pendekatan Interaksi Sederhana Aksial + Lentur</h3></summary>
<p><strong>Catatan:</strong> Alternatif praktis (P/P_all) + (M_max/M_all) <= 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Persamaan interaksi beban lateral + aksial.</p>
<h4>Poin bahasan</h4><ul><li>Sederhana tanpa iterasi secan.</li><li>Umumnya konservatif dengan faktor amplifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio interaksi <= 1,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan rasio pemanfaatan aksial dan lentur.</p>
<h4>Contoh &amp; latihan</h4><p>Rasio 0,40 + 0,50 = 0,90 <= 1,0 (aman). Latihan: 0,60 + 0,55? (kunci: 1,15 > 1,0, GAGAL).</p>
<h4>Batas Cakupan</h4><p>Interaksi penuh AISC H1-1 di Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Alternatif praktis lapangan.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. H1.</p>
</details>
<details><summary><h3>E. Cek Kewajaran Angka dan Satuan Radian pada Secan</h3></summary>
<p><strong>Catatan:</strong> Cegah jebakan mode derajat kalkulator/Excel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Argumen wajib di bawah pi/2 (1,5708 rad).</p>
<h4>Poin bahasan</h4><ul><li>Saat P -> P_cr, argumen -> pi/2 -> sec -> tak hingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>0 <= argumen < 1,5708 rad.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji P=0,9*P_cr: sec harus > 6.</p>
<h4>Contoh &amp; latihan</h4><p>Bila sec keluar 1,001 maka mode kalkulator salah (DEG). Latihan: nilai sec(pi/2*sqrt(0,9))? (kunci: ~12,4).</p>
<h4>Batas Cakupan</h4><p>Kesalahan paling sering pada secan.</p>
<h4>Keterkaitan</h4><p>Menutup beban eksentris.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
</details>

<details><summary><h2>Bab 19: Batang Tekan Rangka Berujung Terjepit Sebagian dan K pada Rentang Sendi Jepit</h2></summary>
<p><strong>Catatan:</strong> Kasus nyata di antara sendi murni (K=1,0) dan jepit sempurna (K=0,5).</p>
<details><summary><h3>A. Konsep Sambungan Semi-Rigid dan Nilai K Antara 0,65 dan 1,0</h3></summary>
<p><strong>Catatan:</strong> Mayoritas sambungan mesin berada di antara sendi dan jepit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih K realistis tanpa ekstrem.</p>
<h4>Poin bahasan</h4><ul><li>Gusset las: K ~ 0,75–0,85.</li><li>Baut tunggal: K=1,0.</li><li>Balok ujung kaku menurunkan K -> 0,65.</li></ul>
<h4>Definisi &amp; notasi</h4><p>G_A, G_B = rasio kekakuan relatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Non-sway dengan balok ujung kaku: K ~ 0,70–0,85.</p>
<h4>Contoh &amp; latihan</h4><p>Las gusset rangka mesin umumnya memakai K=0,85. Latihan: ragu antara 0,80 dan 1,0, pilih mana? (kunci: 1,0).</p>
<h4>Batas Cakupan</h4><p>Nomogram alignment chart di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Bab 12B.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 7.</p>
</details>
<details><summary><h3>B. Rasio Kekakuan Balok-ke-Kolom pada Portal Tertahan</h3></summary>
<p><strong>Catatan:</strong> Kolom kaku di balok lentur hampir seperti sendi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengaruh ketebalan balok ujung terhadap K kolom.</p>
<h4>Poin bahasan</h4><ul><li>Balok tipis ikut berputar -> K -> 1,0.</li><li>Balok masif -> K -> 0,65.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio EI/L kolom vs balok.</p>
<h4>Rumus &amp; prosedur</h4><p>Tinjau kekakuan relatif kedua ujung A dan B.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa besar dilas ke pelat penutup tipis nyaris tak terjepit. Latihan: efek mempertebal balok atas terhadap K kolom? (kunci: K turun mendekati 0,65).</p>
<h4>Batas Cakupan</h4><p>Konseptual-praktis.</p>
<h4>Keterkaitan</h4><p>Cegah jepit semu.</p>
<p><strong>Sumber:</strong> Gere & Goodno (2018), Sec. 11.4.</p>
</details>
<details><summary><h3>C. Pengaruh Pelat Dasar (Base Plate) pada Kaki Kolom</h3></summary>
<p><strong>Catatan:</strong> 2 baut dekat sumbu vs 4 baut berjarak lebar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Apakah kaki kolom boleh dianggap jepit sebagian.</p>
<h4>Poin bahasan</h4><ul><li>2 baut di tengah = sendi.</li><li>4 baut sudut pelat tebal = tahan momen parsial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pinned vs fixed base.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai 4 angkur lebar bila ingin K < 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat tipis 2 baut tak menahan momen goyangan. Latihan: posisi angkur paling kuat menahan momen? (kunci: jarak terjauh dari sumbu netral).</p>
<h4>Batas Cakupan</h4><p>Desain beton/angkur di Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 14C.</p>
<p><strong>Sumber:</strong> AISC Design Guide 1.</p>
</details>
<details><summary><h3>D. Pendekatan Aman untuk Desain Awal Rangka Mesin</h3></summary>
<p><strong>Catatan:</strong> Aturan sederhana memakai K=1,0 pada rangka berpengaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempercepat desain dengan margin alami.</p>
<h4>Poin bahasan</h4><ul><li>Menghilangkan risiko over-prediction.</li><li>Turunkan ke 0,80 hanya setelah verifikasi kekakuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konservatisme terukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai tiap hitungan braced frame dengan K=1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Lulus di K=1,0 tak perlu membuang waktu membuktikan jepit parsial. Latihan: keuntungan audit K=1,0? (kunci: mudah disetujui tanpa pembuktian kekakuan sambungan).</p>
<h4>Batas Cakupan</h4><p>Khusus non-sway frame.</p>
<h4>Keterkaitan</h4><p>Efisiensi rekayasa.</p>
<p><strong>Sumber:</strong> AISC 360-22; Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>E. Ringkasan Rentang K Praktis untuk Rangka</h3></summary>
<p><strong>Catatan:</strong> Tabel singkat pin hingga jepit kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan detail sambungan ke kisaran K tepat.</p>
<h4>Poin bahasan</h4><ul><li>Pin/baut tunggal: 1,0.</li><li>Las gusset sedang: 0,80–0,90.</li><li>Jepit masif 4 angkur: 0,65–0,75.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kisaran K praktis.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat tipe fisik sambungan di samping angka K.</p>
<h4>Contoh &amp; latihan</h4><p>Tulis 'K=0,85 (las gusset non-sway)'. Latihan: rentang K tiang bebas atas? (kunci: 2,0–2,10).</p>
<h4>Batas Cakupan</h4><p>Sway frame: K >= 1,0.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 20.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 7.</p>
</details>
</details>

<details><summary><h2>Bab 20: Tekuk Batang Berpenampang Terbuka Tipis Sekilas Bahaya di Luar Rumus Euler</h2></summary>
<p><strong>Catatan:</strong> Profil C, Z, dan siku tipis dapat terpuntir sebelum menekuk murni.</p>
<details><summary><h3>A. Mekanisme Tekuk Torsional dan Lentur-Torsional</h3></summary>
<p><strong>Catatan:</strong> Profil terbuka ber-J kecil mudah terpuntir di bawah beban aksial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Beda tekuk lentur murni Euler vs tekuk terpuntir.</p>
<h4>Poin bahasan</h4><ul><li>GJ penampang terbuka sangat rendah.</li><li>Pusat geser != pusat berat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pusat geser vs pusat berat.</p>
<h4>Rumus &amp; prosedur</h4><p>Waspadai puntiran pada profil terbuka bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Kanal C tipis melengkung sekaligus memuntir. Latihan: lebih kebal puntir, kanal C atau kotak SHS? (kunci: kotak SHS).</p>
<h4>Batas Cakupan</h4><p>Warping C_w di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas cakupan awal.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); AISC 360-22, Sec. E4.</p>
</details>
<details><summary><h3>B. Perbandingan Kekakuan Puntir Penampang Terbuka vs Tertutup</h3></summary>
<p><strong>Catatan:</strong> Lompatan ratusan kali lipat konstanta J saat penampang ditutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih tabung/kotak untuk kolom rawan puntir.</p>
<h4>Poin bahasan</h4><ul><li>Terbuka: J ~ sum(b*t^3/3).</li><li>Tertutup: J ~ 4*A_m^2 / sum(s/t).</li></ul>
<h4>Definisi &amp; notasi</h4><p>J = konstanta torsi Saint-Venant (mm^4).</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai SHS/RHS/CHS pada kolom bebas tanpa penahan puntir.</p>
<h4>Contoh &amp; latihan</h4><p>Las penutup celah pipa menaikkan kekakuan puntir puluhan hingga ratusan kali. Latihan: alasan rangka pintu berprofil tertutup? (kunci: jauh lebih kaku terhadap puntiran).</p>
<h4>Batas Cakupan</h4><p>Rujuk AISC E4 untuk profil terbuka.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keunggulan pipa dan kotak.</p>
<p><strong>Sumber:</strong> Beer et al. (2020); AISC 360-22.</p>
</details>
<details><summary><h3>C. Kapan Rumus Euler Cukup Aman untuk Profil Terbuka</h3></summary>
<p><strong>Catatan:</strong> Simetri ganda WF umumnya cukup stabil terhadap puntiran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cek simetri penampang sebelum Euler murni.</p>
<h4>Poin bahasan</h4><ul><li>WF punya pusat geser tepat di pusat berat.</li><li>Kanal/siku tipis wajib waspada puntiran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simetri ganda vs tunggal vs asimetris.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan WF/SHS/CHS bila memakai Euler-Johnson sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Kolom WF gudang umumnya gagal lentur sumbu y duluan. Latihan: dua profil terbuka simetri tunggal? (kunci: kanal C dan profil T).</p>
<h4>Batas Cakupan</h4><p>Pengantar kualitatif.</p>
<h4>Keterkaitan</h4><p>Memperkuat Subbab 10D.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. E4.</p>
</details>
<details><summary><h3>D. Menambah Pengaku Puntir (Cross-Bracing / Tie-Rod)</h3></summary>
<p><strong>Catatan:</strong> Cegah rotasi sayap dengan pengikat tengah panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hentikan mode puntir secara murah.</p>
<h4>Poin bahasan</h4><ul><li>Mengunci rotasi memangkas K_z*L menjadi separuh.</li><li>Kapasitas torsional melonjak tajam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Torsional bracing.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang palang pengikat penahan putar sayap.</p>
<h4>Contoh &amp; latihan</h4><p>Sag rod di antara kanal C menahan puntiran sekaligus lendutan sumbu lemah. Latihan: efek menutup satu sisi kanal C dengan pelat? (kunci: berubah jadi penampang tertutup super kaku).</p>
<h4>Batas Cakupan</h4><p>Detail di luar lingkup.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 11.</p>
<p><strong>Sumber:</strong> AISC Design Guide 9; AISI S100.</p>
</details>
<details><summary><h3>E. Ringkasan Kewaspadaan Penampang Terbuka Tipis</h3></summary>
<p><strong>Catatan:</strong> Tiga rambu bahaya sebelum memakai Euler pada profil terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari kegagalan terpuntir mendadak.</p>
<h4>Poin bahasan</h4><ul><li>Profil C/Z/L/T tipis?</li><li>Beban di luar pusat geser?</li><li>Tanpa penahan puntir?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rambu bahaya tekuk torsional.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila >= 2 rambu menyala, ganti profil tertutup atau cek AISC E4.</p>
<h4>Contoh &amp; latihan</h4><p>Ganti siku tipis ke SHS langsung meniadakan risiko torsional. Latihan: keunggulan pipa bundar vs kanal C? (kunci: simetri penuh & torsi sangat tinggi).</p>
<h4>Batas Cakupan</h4><p>Menutup tekuk khusus.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 21.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); AISC 360-22.</p>
</details>
</details>

<details><summary><h2>Bab 21: Penguat Tengah Batang Tekan Panjang dan Pembagian Panjang Efektifnya</h2></summary>
<p><strong>Catatan:</strong> Membagi bentang panjang menjadi segmen pendek lewat cincin, gusset, atau palang pengikat.</p>
<details><summary><h3>A. Pembagian Sama Panjang: Menurunkan L_e ke L/2 dan L/3</h3></summary>
<p><strong>Catatan:</strong> Kenaikan kuadratik P_cr Euler terhadap jumlah segmen N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kenaikan saat dibagi N segmen sama.</p>
<h4>Poin bahasan</h4><ul><li>Fokus pada batas kejenuhan ketika N terus ditambah (transisi Euler ke Johnson).</li><li>Pembagian segmen dasar merujuk Subbab 11A.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N = jumlah segmen sama panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ulang KL/r dan cek perpindahan ke Johnson.</p>
<h4>Contoh &amp; latihan</h4><p>KL/r=240 dibagi 2 jadi 120 (naik besar); dibagi 4 jadi 60 tertahan Sy. Latihan: alasan penguat berlebih akhirnya jenuh? (kunci: dibatasi luluh tekan Sy).</p>
<h4>Batas Cakupan</h4><p>Batas fisik Bab 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5, 11, dan 22.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.3; Beer et al. (2020), Sec. 10.3.</p>
</details>
<details><summary><h3>B. Desain Cincin Pengarah (Guide Bushings) pada Batang Tekan Panjang</h3></summary>
<p><strong>Catatan:</strong> Bushing tengah mencegah tekuk batang ulir/poros panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Clearance cukup rapat agar menahan simpangan lateral.</p>
<h4>Poin bahasan</h4><ul><li>Bushing bertumpu di rangka kokoh.</li><li>Celah besar membiarkan batang melengkung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Clearance radial bushing pengarah.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasang tetap di dekat titik tengah bentang.</p>
<h4>Contoh &amp; latihan</h4><p>Penyangga tengah lipat CNC mencegah tekuk sekaligus whipping. Latihan: dampak clearance terlalu longgar? (kunci: gagal membentuk simpul tekuk tepat waktu).</p>
<h4>Batas Cakupan</h4><p>Periksa gesek dan keausan bushing.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 8B dan 8D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>C. Mengatur Jarak Penguat untuk Batang Berpenampang Tidak Simetris</h3></summary>
<p><strong>Catatan:</strong> Pasang penguat lebih rapat pada sumbu lemah y-y saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Samakan KL/r kedua sumbu hemat biaya.</p>
<h4>Poin bahasan</h4><ul><li>N_y >= r_x / r_y (bila L_x=L_y).</li><li>Hindari pengaku tak perlu di sumbu kuat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N_y = jumlah segmen sumbu lemah.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r_x/r_y untuk kebutuhan minimum pengaku.</p>
<h4>Contoh &amp; latihan</h4><p>r_x=60, r_y=20 (rasio 3) -> butuh 2 pengaku tengah (3 segmen). Latihan: r_x=50, r_y=25? (kunci: 2 segmen / 1 pengaku tengah).</p>
<h4>Batas Cakupan</h4><p>Perhatikan akses ruang Subbab 11D.</p>
<h4>Keterkaitan</h4><p>Optimasi bracing hemat material.</p>
<p><strong>Sumber:</strong> AISC 360-22, Chapter E.</p>
</details>
<details><summary><h3>D. Cek Kekakuan dan Stabilitas Batang Penguat Sendiri</h3></summary>
<p><strong>Catatan:</strong> Pastikan bracing tak menekuk duluan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Verifikasi stabilitas tekuk batang penguat mengacu aturan gaya 2% dari Subbab 11C.</p>
<h4>Poin bahasan</h4><ul><li>Palang juga batang tekan.</li><li>Jaga KL/r bracing <= 200.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gaya desain P_brace diambil dari Subbab 11C; fokus di sini adalah cek kelangsingan L_b/r_b <= 200.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek tekuk bracing terhadap 0,02*P_kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Palang siku L40x40x4 (r_z = 7,8 mm) sepanjang 1200 mm memberi L_b/r_z = 153,8 <= 200 (lulus kelangsingan). Latihan: mengapa kabel baja tipis hanya menahan tarik? (kunci: kekakuan lentur EI mendekati nol).</p>
<h4>Batas Cakupan</h4><p>Rujuk AISC Appendix 6.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 11C.</p>
<p><strong>Sumber:</strong> AISC 360-22, Appendix 6.</p>
</details>
<details><summary><h3>E. Evaluasi Biaya: Tebalkan Kolom vs Tambah Penguat Tengah</h3></summary>
<p><strong>Catatan:</strong> Perbandingan bobot baja dan biaya fabrikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih opsi termurah sesuai ruang.</p>
<h4>Poin bahasan</h4><ul><li>Penguat: hemat bahan, tambah biaya las.</li><li>Perbesar profil: cepat pasang, ruang terbuka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total biaya = material + fabrikasi + pasang.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua opsi sebelum membekukan gambar.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur tertutup pilih penguat; kaki terbuka pilih pipa lebih besar. Latihan: kapan perbesar pipa menang? (kunci: akses ruang terbuka wajib dan produksi satuan).</p>
<h4>Batas Cakupan</h4><p>Spesifik pabrik.</p>
<h4>Keterkaitan</h4><p>Menutup optimasi penguat tengah.</p>
<p><strong>Sumber:</strong> Ashby (2017); Boothroyd et al. (2011).</p>
</details>
</details>

<details><summary><h2>Bab 22: Kolom Pendek Gemuk yang Ditentukan Luluh Tekan Murni sebagai Batas Bawah Desain</h2></summary>
<p><strong>Catatan:</strong> Batas bawah kurva kolom saat KL/r sangat kecil dan gagal beralih ke luluh tekan murni.</p>
<details><summary><h3>A. Karakteristik Kolom Pendek (KL/r &lt;= 20–30)</h3></summary>
<p><strong>Catatan:</strong> Tidak ada fenomena tekuk pada penyangga gemuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kapasitas luluh murni P_y = Sy * A.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan merata P/A.</li><li>Pada Sy=250, KL/r=20 -> Johnson 98,7% dari Sy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_y = Sy,c * A (N).</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai P_all = Sy*A/n langsung bila KL/r <= 20.</p>
<h4>Contoh &amp; latihan</h4><p>Baja Sy=250, E=200 GPa, KL/r=20 -> Johnson 246,8 MPa. Latihan: selisih persen di KL/r=10? (kunci: ~0,3%).</p>
<h4>Batas Cakupan</h4><p>Beban konsentris tanpa takik tajam.</p>
<h4>Keterkaitan</h4><p>Menutup ujung kiri kurva Bab 4–5.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 13.1.</p>
</details>
<details><summary><h3>B. Batas Atas Desain: Tidak Ada Geometri yang Dapat Menembus Sy</h3></summary>
<p><strong>Catatan:</strong> P_y sebagai langit-langit mutlak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hindari pemborosan menambah pengaku di kolom pendek.</p>
<h4>Poin bahasan</h4><ul><li>Di bawah KL/r~30, tambah I tak menaikkan kapasitas.</li><li>Wajib tambah A atau Sy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas mutlak = Sy * A.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil nilai terkecil antara P_cr dan Sy*A.</p>
<h4>Contoh &amp; latihan</h4><p>Blok A=1000 mm^2 Sy=250 takkan melebihi 250 kN walau dikelilingi 10 pengaku. Latihan: dua cara menaikkan kapasitas? (kunci: tambah A atau naikkan Sy).</p>
<h4>Batas Cakupan</h4><p>Material rapuh gunakan Suc.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 7.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 4-11.</p>
</details>
<details><summary><h3>C. Pemendekan Elastis Aksial (delta = P*L / AE)</h3></summary>
<p><strong>Catatan:</strong> Pemendekan tinggi kolom pendek di bawah beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cek toleransi tinggi penyangga presisi.</p>
<h4>Poin bahasan</h4><ul><li>delta = P*L / (E*A).</li><li>Umumnya < 0,1% panjang pada baja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>delta = pemendekan aksial (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai satuan N dan mm.</p>
<h4>Contoh &amp; latihan</h4><p>Baja L=200, A=1000, P=100 kN memendek 0,10 mm. Latihan: jika diganti aluminium E=69 GPa? (kunci: 0,29 mm).</p>
<h4>Batas Cakupan</h4><p>Di bawah batas luluh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan stabilitas ke deformasi aksial.</p>
<p><strong>Sumber:</strong> Hibbeler (2017), Sec. 4.2.</p>
</details>
<details><summary><h3>D. Efek Tekanan Tumpu (Bearing) pada Pelat Tumpuan Ujung</h3></summary>
<p><strong>Catatan:</strong> Mencegah kaki kolom menghancurkan lantai beton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung ukuran minimum base plate.</p>
<h4>Poin bahasan</h4><ul><li>Beton jauh lebih lemah dari baja (~20–35 MPa).</li><li>A_base >= P / sigma_b,izin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>A_base = luas pelat dasar minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tegangan tumpu pada material terlemah di bawah kaki.</p>
<h4>Contoh &amp; latihan</h4><p>200 kN di beton batas 10 MPa butuh min 20.000 mm^2 (~150x150 mm). Latihan: bila beban 360 kN? (kunci: 190x190 mm).</p>
<h4>Batas Cakupan</h4><p>Tebal lentur pelat rujuk AISC DG1.</p>
<h4>Keterkaitan</h4><p>Aspek sambungan lantai.</p>
<p><strong>Sumber:</strong> AISC Design Guide 1.</p>
</details>
<details><summary><h3>E. Ringkasan Batas Bawah Kolom Pendek</h3></summary>
<p><strong>Catatan:</strong> Tiga cek blok/tiang gemuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup spektrum KL/r=0 hingga 200.</p>
<h4>Poin bahasan</h4><ul><li>Cek KL/r <= 20.</li><li>Cek P_all = Sy*A/n.</li><li>Cek tumpu lantai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Verifikasi kolom gemuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kegagalan dikendalikan luluh murni.</p>
<h4>Contoh &amp; latihan</h4><p>Blok 100 mm diameter 50 mm (KL/r=8) dirancang berdasar Sy*A dan tumpu. Latihan: batas KL/r ketika tekuk mulai nyata? (kunci: > 20–30).</p>
<h4>Batas Cakupan</h4><p>Menutup kolom pendek.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 23.</p>
<p><strong>Sumber:</strong> Beer et al. (2020), Sec. 10.2.</p>
</details>
</details>

<details><summary><h2>Bab 23: Pemeriksaan Batang Tekan Pipa Berisi Fluida Bertekanan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Pengaruh tekanan dalam pipa terhadap kestabilan tekuk pipa panjang.</p>
<details><summary><h3>A. Efek Stiffening Tekanan Dalam pada Kolom Pipa Tertutup Ujung</h3></summary>
<p><strong>Catatan:</strong> Konsep gaya tekan efektif P_eff pada pipa bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kontribusi tekanan fluida internal.</p>
<h4>Poin bahasan</h4><ul><li>P_eff = P_aksial + p*A_in.</li><li>Tinjau keseimbangan pipa bersama fluida.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P_eff = gaya tekan efektif pipa.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi P_eff terhadap P_cr pipa.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa lurus tertutup bertekanan tinggi bisa menekuk bila P_eff > P_cr. Latihan: komponen kedua dalam P_eff pipa fluida? (kunci: p * A_in).</p>
<h4>Batas Cakupan</h4><p>Flow-induced buckling di rumpun Fluida dan Getaran.</p>
<h4>Keterkaitan</h4><p>Aplikasi unik kolom pipa.</p>
<p><strong>Sumber:</strong> Timoshenko & Gere (1961); ASME B31.3.</p>
</details>
<details><summary><h3>B. Beban Tambahan akibat Berat Fluida dan Ekspansi Termal</h3></summary>
<p><strong>Catatan:</strong> Gaya tekan termal bila pipa panas dilarang memanjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bahaya tekuk termal pada pipa uap dan rel.</p>
<h4>Poin bahasan</h4><ul><li>P_termal = E*A*alpha*Delta_T.</li><li>Baja Delta_T=100 C -> 240 MPa!</li></ul>
<h4>Definisi &amp; notasi</h4><p>alpha = koefisien muai termal (1/C).</p>
<h4>Rumus &amp; prosedur</h4><p>Sediakan loop ekspansi atau sambungan geser.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa baja terkunci dipanaskan 100 C mengalami 240 MPa tekan. Latihan: untuk Delta_T=50 C? (kunci: 120 MPa).</p>
<h4>Batas Cakupan</h4><p>Fleksibilitas pipa rujuk ASME B31.3.</p>
<h4>Keterkaitan</h4><p>Contoh klasik tekuk termal.</p>
<p><strong>Sumber:</strong> ASME B31.3; Beer et al. (2020).</p>
</details>
<details><summary><h3>C. Tekuk Dinding Tipis akibat Tekanan Luar (Vacuum / Subsea)</h3></summary>
<p><strong>Catatan:</strong> Kolaps cincin akibat vakum luar vs tekuk kolom utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Fungsi stiffening rings pada tangki vakum.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan luar memipihkan dinding.</li><li>Tidak terprediksi rumus Euler batang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tekanan kolaps kritis p_cr.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ASME BPVC Sec. VIII Div. 1 UG-28.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki tipis bisa remuk saat dikosongkan tanpa katup udara. Latihan: satu alat pengaman vakum tangki? (kunci: vacuum breaker valve).</p>
<h4>Batas Cakupan</h4><p>Di luar cakupan kolom utuh.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas cakupan awal.</p>
<p><strong>Sumber:</strong> ASME BPVC Sec. VIII Div. 1.</p>
</details>
<details><summary><h3>D. Peran Penopang (Pipe Guides) untuk Menjaga Stabilitas Pipa</h3></summary>
<p><strong>Catatan:</strong> Guide mengizinkan muai aksial namun menahan gerak lateral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jarak maksimum antar-pipe guide.</p>
<h4>Poin bahasan</h4><ul><li>Memotong L_e mencegah tekuk.</li><li>Jangan menjepit aksial terlalu ketat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L_guide = jarak antar-guide.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jarak agar KL/r aman dari P_eff.</p>
<h4>Contoh &amp; latihan</h4><p>Guide rutin menjaga pipa uap tetap lurus saat memuai. Latihan: beda pipe anchor vs pipe guide? (kunci: anchor mengunci semua arah, guide izinkan geser aksial).</p>
<h4>Batas Cakupan</h4><p>Bellows rujuk EJMA.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 11 dan 21.</p>
<p><strong>Sumber:</strong> EJMA Standards; ASME B31.3.</p>
</details>
<details><summary><h3>E. Ringkasan Kewaspadaan Desain Pipa Tekan</h3></summary>
<p><strong>Catatan:</strong> Tiga cek kunci pipa bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kapan kode ASME B31 wajib dirujuk.</p>
<h4>Poin bahasan</h4><ul><li>Cek termal.</li><li>Cek D/t dan risiko vakum.</li><li>Pasang pipe guide.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Integrasi stabilitas dan perpipaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ASME B31 untuk pipa bertekanan tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Jangan perlakukan pipa uap panjang sebagai batang baja biasa. Latihan: kode standar utama perpipaan proses? (kunci: ASME B31.3).</p>
<h4>Batas Cakupan</h4><p>Pengantar sekilas.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 24.</p>
<p><strong>Sumber:</strong> ASME B31.3.</p>
</details>
</details>

<details><summary><h2>Bab 24: Pemeriksaan Kelangsingan Batang Diagonal Rangka Mesin</h2></summary>
<p><strong>Catatan:</strong> Praktik akhir kelangsingan dan stabilitas batang diagonal rangka mesin.</p>
<details><summary><h3>A. Pemetaan Gaya Aksial pada Batang Diagonal (Tarik vs Tekan)</h3></summary>
<p><strong>Catatan:</strong> Diagonal mana yang tertekan saat beban berbalik arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Evaluasi semua arah beban agar tak salah pilih batang kritis.</p>
<h4>Poin bahasan</h4><ul><li>Beban bolak-balik memaksa SEMUA diagonal dirancang tekan.</li><li>Kabel hanya menahan tarik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cross-bracing X: tekan vs tarik.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek semua kombinasi arah beban.</p>
<h4>Contoh &amp; latihan</h4><p>Siku kaku berbagi beban tarik-tekan. Latihan: keuntungan X-bracing vs satu diagonal tunggal? (kunci: mampu menahan beban bolak-balik secara simetris).</p>
<h4>Batas Cakupan</h4><p>Gaya batang di buku Statika.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke sistem rangka utuh.</p>
<p><strong>Sumber:</strong> Hibbeler (2017); AISC 360-22.</p>
</details>
<details><summary><h3>B. Menghitung KL/r Batang Diagonal dengan r_min (Termasuk Sumbu z)</h3></summary>
<p><strong>Catatan:</strong> Wajib pakai r_z pada siku tunggal diagonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Cek terhadap batas AISC 200.</p>
<h4>Poin bahasan</h4><ul><li>L_diag = sqrt(dx^2 + dy^2).</li><li>Las gusset: K = 0,85–1,0.</li><li>Siku tunggal wajib r_z.</li></ul>
<h4>Definisi &amp; notasi</h4><p>KL/r <= 200.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung L_diag / r_min * K.</p>
<h4>Contoh &amp; latihan</h4><p>L50x50x5 (r_z=9,7), L=1500, K=1 -> KL/r=154,6 (<= 200, Euler). Latihan: bila L=2100 mm? (kunci: 216,5 > 200, GAGAL).</p>
<h4>Batas Cakupan</h4><p>Pertimbangkan SHS bila akses las mudah.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab 10D.</p>
<p><strong>Sumber:</strong> AISC 360-22, Sec. E2.</p>
</details>
<details><summary><h3>C. Mengurangi KL/r Batang Diagonal Panjang dengan Titik Sambung Tengah</h3></summary>
<p><strong>Catatan:</strong> Perpotongan X sebagai simpul penahan lateral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Potong panjang tekuk separuhnya lewat baut/las tengah.</p>
<h4>Poin bahasan</h4><ul><li>Batang tarik menahan batang tekan di titik silang.</li><li>L_eff turun 0,5*L_diag (kapasitas 4x).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mid-point restraint X-bracing.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kedua diagonal benar-benar terikat di titik silang.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus L=2100 mm (216,5 gagal) turun menjadi 108,2 (lulus & masuk Johnson!). Latihan: apakah bersilang tanpa baut memberi tahanan? (kunci: tidak).</p>
<h4>Batas Cakupan</h4><p>Baut silang wajib kencang.</p>
<h4>Keterkaitan</h4><p>Aplikasi Bab 11 dan 21.</p>
<p><strong>Sumber:</strong> AISC 360-22; Mott et al. (2018).</p>
</details>
<details><summary><h3>D. Pemeriksaan Akhir Beban Kritis Diagonal dan Faktor Keamanan</h3></summary>
<p><strong>Catatan:</strong> Hitung P_cr diagonal dan verifikasi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tutup desain dengan bukti numerik lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Pilih Euler atau Johnson.</li><li>P_cr = sigma_cr * A.</li><li>n = P_cr / P_diag >= n_target.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_target >= 2,5.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun satu tabel verifikasi seluruh batang tekan rangka.</p>
<h4>Contoh &amp; latihan</h4><p>L50x50x5 (A=480, r_z=9,7), L=1500, KL/r=154,6 -> sigma_cr=82,6 MPa, P_cr=39,64 kN. Pada 12 kN, n=3,30. Latihan: P_all bila n=2,5? (kunci: 15,86 kN).</p>
<h4>Batas Cakupan</h4><p>Cek las/baut ujung diagonal terpisah.</p>
<h4>Keterkaitan</h4><p>Mengakhiri pemeriksaan praktis rangka.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020); AISC 360-22.</p>
</details>
<details><summary><h3>E. Peta Lanjut Estafet Pengetahuan Rumpun Kekuatan Material</h3></summary>
<p><strong>Catatan:</strong> Benang merah Buku 38–41 menuju kelelahan (Buku 42).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan seluruh alat statik pada peta keandalan mesin.</p>
<h4>Poin bahasan</h4><ul><li>Buku 38: kegagalan statik.</li><li>Buku 39: konsentrasi tegangan Kt.</li><li>Buku 40: defleksi balok.</li><li>Buku 41: tekuk kolom.</li><li>Selanjutnya Buku 42: kelelahan (fatigue).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Empat pilar statik desain mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan terpadu sebelum berlanjut ke beban siklik.</p>
<h4>Contoh &amp; latihan</h4><p>Poros transmisi lengkap dievaluasi dengan Buku 38, 39, 40, lalu Buku 42. Latihan: rujukan utama untuk jutaan siklus beban? (kunci: Buku 42).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh cakupan Buku 41.</p>
<h4>Keterkaitan</h4><p>Membuka transisi menuju Buku 42 (Kelelahan).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), 11th ed.; Hibbeler (2017), 10th ed.</p>
</details>
</details>
