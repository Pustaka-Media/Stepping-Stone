<h1>Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</h1>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &middot; <strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika &middot; <strong>Rumpun:</strong> Teori Sistem Kendali &middot; <strong>Buku:</strong> 70</p>
<p><strong>Deskripsi singkat:</strong> Blueprint produksi ebook ini membahas pemodelan matematis sistem dinamis untuk rekayasa kendali dalam dua paradigma utama (domain Laplace dan ruang keadaan): sistem LTI, kausalitas dan analogi lintas-domain, pemodelan mekanik (translasi, rotasi, roda gigi), elektrik/elektromekanik (RLC, op-amp, motor DC), fluida dan termal (tangki berinteraksi, kapasitas panas, dead time/Padé), aljabar diagram blok dan rumus Mason, linearisasi deret Taylor dan matriks Jacobian, transformasi Laplace, fungsi alih (pole/zero), pecahan parsial, teorema nilai akhir, sinyal uji baku (impulse, step, ramp, sinusoida), respons orde-1 dan orde-2, sistem orde tinggi dan pole dominan, galat tunak (Tipe 0/1/2), representasi ruang keadaan (A, B, C, D), konversi TF&harr;SS (CCF, OCF, modal), keterkendalian/keteramatan Kalman, serta studi kasus motor DC dan pendulum terbalik.</p>
<p><strong>Target pembaca:</strong> Mahasiswa teknik mesin/elektro/mekatronika/fisika teknik dan insinyur kendali pemula–menengah.</p>
<p><strong>Prasyarat:</strong> Kalkulus diferensial–integral dasar, persamaan diferensial biasa orde 1–2, dan aljabar matriks dasar.</p>
<p><strong>Struktur:</strong> 18 bab &middot; 91 subbab (Bab 1 memiliki 6 subbab; Bab 2–18 masing-masing 5 subbab).</p>
<details>
<summary><h2>Daftar Bab Buku 70</h2></summary>
<ol>
<li>Bab 1: Peta Pemodelan Sistem Dinamis dan Batas Cakupan</li>
<li>Bab 2: Pemodelan Matematis Sistem Mekanik</li>
<li>Bab 3: Sistem Elektrik dan Elektromekanik (Motor DC)</li>
<li>Bab 4: Pemodelan Sistem Fluida dan Termal</li>
<li>Bab 5: Diagram Blok, Aljabar Reduksi, dan Grafik Aliran Sinyal</li>
<li>Bab 6: Linearisasi Sistem Non-Linear di Sekitar Titik Kerja</li>
<li>Bab 7: Transformasi Laplace dan Fungsi Alih</li>
<li>Bab 8: Sinyal Uji Standar dan Impulse Response</li>
<li>Bab 9: Analisis Respons Sistem Orde-1</li>
<li>Bab 10: Analisis Respons Sistem Orde-2</li>
<li>Bab 11: Sistem Orde Tinggi, Pole Dominan, dan Efek Zero</li>
<li>Bab 12: Galat Keadaan Tunak (Steady-State Error) dan Tipe Sistem</li>
<li>Bab 13: Representasi Ruang Keadaan (State-Space)</li>
<li>Bab 14: Konversi Fungsi Alih ke Ruang Keadaan dan Sebaliknya</li>
<li>Bab 15: Keterkendalian, Keteramatan, dan Realisasi Minimal</li>
<li>Bab 16: Studi Kasus Terpadu: Pemodelan Motor DC &amp; Pendulum Terbalik</li>
<li>Bab 17: Sejarah dan Salah Tafsir Umum dalam Pemodelan Kendali</li>
<li>Bab 18: Sintesis Pemodelan dan Jembatan ke Buku Kendali Berikutnya</li>
</ol>
</details>
<details>
<summary><h2>Bab 1: Peta Pemodelan Sistem Dinamis dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab 1 menetapkan tujuan pemodelan matematis dalam rekayasa kendali, menyamakan notasi domain waktu–Laplace–ruang keadaan, dan mengunci batas terhadap buku PID/stabilitas.</p>
  <details>
  <summary><h3>A. Mengapa insinyur kendali memodelkan sistem fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran model diferensial sebagai jembatan antara hukum fisika (Newton, Kirchhoff) dan perancangan pengendali. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1A, pembaca dapat membedakan model fisika (white-box), model empiris (black-box), dan model hibrida (grey-box).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>White-box: diturunkan langsung dari hukum kekekalan massa, energi, dan momentum.</li>
    <li>Black-box: diidentifikasi dari data input–output eksperimen tanpa mengetahui struktur internal.</li>
    <li>Prinsip parsimoni: gunakan model paling sederhana yang masih menangkap dinamika dominan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plant: sistem fisik yang dikendalikan. Masukan u(t): sinyal kendali/eksitasi. Keluaran y(t): besaran terukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas sistem (system boundary). 2. Pilih variabel masukan u, keluaran y, dan gangguan d. 3. Tulis hukum fisika dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor DC dimodelkan cukup dengan orde-2 (listrik RL + mekanik J–b) sebelum memasukkan efek suhu gulungan. Latihan: mengapa model super-detail orde-20 sering kurang berguna untuk desain PID awal? Jawab: menyulitkan analisis intuitif dan parameter kecilnya sulit diukur akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1A: pengantar filosofi pemodelan; identifikasi sistem stokastik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka peta jalan seluruh Buku 70.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan model sebagai kenyataan mutlak tanpa menguji asumsi linearitas dan rentang operasinya. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Linearitas, time-invariance (LTI), dan prinsip superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua syarat dasar sistem LTI yang membuat transformasi Laplace dan fungsi alih sah diterapkan. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1B, pembaca dapat menguji secara aljabar apakah suatu persamaan diferensial bersifat linear dan time-invariant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogenitas &amp; aditivitas (superposisi): T[a u_1 + b u_2] = a T[u_1] + b T[u_2].</li>
    <li>Time-invariance: koefisien tidak bergantung waktu eksplisit t (geser input t_0 ⇒ output ikut bergeser t_0).</li>
    <li>Konsekuensi: hampir seluruh teknik klasik (fungsi alih, Bode, root locus) menuntut sistem LTI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LTI: Linear Time-Invariant. Superposisi: sifat tanggapan gabungan sama dengan jumlah tanggapan masing-masing komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan u = a u_1 + b u_2 untuk cek linearitas. 2. Geser waktu t → t − t_0 untuk cek time-invariance.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: m x'' + b x' + k x = F(t) bersifat LTI bila m, b, k konstan; persamaan pendulum sin(θ) bersifat non-linear. Latihan: apakah persamaan y' + 2t y = u(t) bersifat LTI? Jawab: Linear, tetapi TIDAK time-invariant karena ada koefisien 2t.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1B: sistem LTI waktu kontinu; sistem diskrit dibahas di buku kendali digital.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1A; menyiapkan teknik linearisasi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan transformasi Laplace langsung pada suku non-linear seperti x^2 atau sin(θ) tanpa linearisasi terlebih dahulu. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 70 di rumpun Teori Sistem Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas cakupan terhadap Buku 69 (pengantar kendali/umpan balik) serta buku lanjutan (PID, kestabilan Routh/Nyquist). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat membedakan fokus pemodelan Buku 70 dari perancangan pengendali di buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus Buku 70: penurunan persamaan diferensial (mekanik, elektrik, fluida, termal), transformasi Laplace, fungsi alih (zero/pole), impulse response, sinyal uji, linearisasi, dan ruang keadaan (konversi TF↔SS).</li>
    <li>Tidak dibahas mendalam di Buku 70: penalaan PID Ziegler–Nichols, Bode/Nyquist, serta penempatan pole (pole placement) — diserahkan ke buku berikutnya.</li>
    <li>Menjadi input matematis langsung bagi simulasi MIL/SIL (kaitan ke Buku 68).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas rumpun: Pemodelan (Buku 70) → Analisis Kestabilan &amp; Desain Pengendali (Buku 71+).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun model matematis terverifikasi di Buku 70 terlebih dahulu sebelum merancang kompensator atau PID.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah rangkaian RLC menjadi G(s) = 1/(LCs^2 + RCs + 1) = Buku 70; memilih Kp, Ki, Kd untuk rangkaian itu = buku PID. Latihan: ke buku mana topik konversi fungsi alih ke matriks A, B, C, D dimasukkan? Jawab: Buku 70.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1C: peta ruang lingkup seri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci cakupan seluruh Bab 2–18 Buku 70.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menala pengendali sebelum memahami orde dan konstanta waktu plant yang dimodelkan. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Glosarium inti, satuan SI, dan konvensi notasi buku</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol variabel domain waktu, domain Laplace (s), dan matriks ruang keadaan (A, B, C, D). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1D, pembaca dapat membaca konsisten notasi ODE, fungsi alih, dan ruang keadaan sepanjang buku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain waktu: huruf kecil x(t), u(t), y(t); turunan waktu ditulis x' atau dx/dt dan x'' atau d^2x/dt^2.</li>
    <li>Domain Laplace: huruf besar X(s), U(s), Y(s), dan fungsi alih G(s) = Y(s)/U(s) dengan syarat awal nol.</li>
    <li>Ruang keadaan: x' = A x + B u; y = C x + D u dengan dimensi n state, m input, p output.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kompleks s = σ + jω. Matriks sistem A (n×n), input B (n×m), output C (p×n), feedthrough D (p×m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa konsistensi satuan SI di setiap suku persamaan diferensial. 2. Pastikan dimensi perkalian matriks A x (n×1) dan B u (n×1) selalu cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pegas k = 200 N/m dan massa m = 2 kg, satuan rasio k/m = (N/m)/kg = s⁻² sehingga ω_n = √(200/2) = 10 rad/s. Latihan: apa dimensi matriks C bila sistem memiliki 3 state dan 1 keluaran? Jawab: 1 × 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1D: standar notasi Buku 70.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan konsisten pada Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan derajat dengan radian atau N/cm dengan kg pada persamaan gerak rotasi/translasi. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Sifat kausalitas, properness, dan syarat awal nol</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem proper, strictly proper, dan improper serta alasan sistem fisik nyata selalu bersifat kausal. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1E, pembaca dapat memeriksa derajat pembilang (m) dan penyebut (n) fungsi alih G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proper: derajat m &lt;= n (sistem fisik dapat memiliki direct feedthrough D != 0 bila m = n).</li>
    <li>Strictly proper: m &lt; n (umum pada hampir seluruh plant mekanik/termal karena inersia/kapasitansi).</li>
    <li>Improper: m &gt; n (seperti diferensiator murni G(s) = s; tak dapat diwujudkan secara fisik murni karena memperkuat noise tak hingga).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m = derajat polinomial pembilang B(s). n = derajat polinomial penyebut A(s) (orde sistem).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan m dan n pada G(s) = B(s)/A(s). 2. Jika m &gt; n, tandai sebagai non-realizable secara fisik tanpa filter tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 5 / (s^2 + 3s + 2) memiliki m = 0, n = 2 → strictly proper (D = 0). Latihan: apakah G(s) = (s + 2)/(s + 5) bersifat proper atau strictly proper? Jawab: Proper (biproper, karena m = n = 1, sehingga D = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1E: klasifikasi sistem rasional LTI.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat fungsi alih di Bab 7 dan konversi ruang keadaan di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengonversi fungsi alih improper (m &gt; n) menjadi matriks ruang keadaan standar (A, B, C, D). (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>F. Analogi lintas-domain: mekanik, elektrik, fluida, dan termal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesatuan struktur matematika di balik domain fisik yang berbeda (elemen effort–flow, penyimpan, dan disipasi). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1F, pembaca dapat memetakan elemen pegas–massa–peredam dengan elemen listrik RLC secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel penyimpan energi potensial/kinetik menghasilkan orde persamaan diferensial.</li>
    <li>Analogi tegangan–gaya (force–voltage): Gaya F ↔ Tegangan V; Kecepatan v ↔ Arus i; Massa m ↔ Induktansi L; Peredam b ↔ Resistansi R; Kekakuan pegas k ↔ 1/Kapasitansi (1/C).</li>
    <li>Manfaat: menguasai metode satu domain langsung mempermudah pemodelan tiga domain lainnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Across/effort variable: beda potensial pendorong (V, F, ΔP, ΔT). Through/flow variable: laju aliran (i, v, q_v, q_h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi dua elemen penyimpan energi bebas dalam sistem. 2. Jumlah elemen penyimpan bebas ≈ orde model n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rangkaian seri RLC dan sistem massa–pegas–peredam sama-sama menghasilkan polinomial karakteristik orde-2 identik: a s^2 + b s + c = 0. Latihan: dalam analogi gaya–tegangan, elemen mekanik apa yang sepadan dengan resistor R? Jawab: peredam viskos b.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1F: pengantar analogi lintas-domain; perancangan detail bond graph di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; mengantar ke pemodelan rinci mekanik (Bab 2) dan elektrik–fluida–termal (Bab 3–4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung orde sistem dari jumlah komponen total (termasuk resistor) alih-alih jumlah penyimpan energi independen. (Ogata, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Pemodelan Matematis Sistem Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab 2 menurunkan persamaan gerak sistem translasi (massa–pegas–peredam) dan rotasi (inersia–torsional–roda gigi) menggunakan Hukum Newton dan Euler.</p>
  <details>
  <summary><h3>A. Sistem translasi tunggal: massa–pegas–peredam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial orde-2 dari diagram benda bebas (FBD) satu derajat kebebasan. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2A, pembaca dapat menurunkan persamaan gerak dan fungsi alih X(s)/F(s) untuk sistem m–b–k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Newton II: ΣF = m a = m x''.</li>
    <li>Gaya pegas linear: F_k = k x; gaya peredam viskos: F_b = b x'.</li>
    <li>Persamaan akhir: m x'' + b x' + k x = F(t) ⇒ G(s) = 1 / (m s^2 + b s + k).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m (kg), b (N·s/m), k (N/m), x (m), F (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar FBD massa dan tentukan arah positif x. 2. Jumlahkan gaya lawan (−k x − b x') dan gaya luar (+F). 3. Terapkan Laplace dengan syarat awal nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: m = 2 kg, b = 6 N·s/m, k = 8 N/m → 2x'' + 6x' + 8x = F → G(s) = 1/(2s^2 + 6s + 8) = 0,5/(s^2 + 3s + 4). Latihan: jika gaya F = 8 N konstan diberikan lama (kondisi tunak), berapa perpindahan akhir x_ss? Jawab: x_ss = F/k = 8/8 = 1 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2A: pegas linear ideal (Hukum Hooke) dan redaman viskos; gesekan kering Coulomb dibahas di luar model LTI.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1; diperluas ke 2-DOF di 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda positif/negatif pada gaya pegas atau peredam di persamaan Newton. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Sistem translasi 2 derajat kebebasan (suspensi seperempat kendaraan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dua persamaan gerak terkopel pada dua massa yang dihubungkan pegas dan peredam seri. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2B, pembaca dapat menuliskan sistem ODE terkopel untuk model 2-DOF dalam bentuk matriks M x'' + B x' + K x = u.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap massa independen memiliki satu koordinat posisi (x_1, x_2) sehingga total sistem berorde 4 (2 × 2 = 4 state).</li>
    <li>Gaya elemen di antara dua massa bergantung pada selisih relatif (x_1 − x_2) dan (x_1' − x_2').</li>
    <li>Bentuk matriks mempermudah konversi ke ruang keadaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x_1, x_2: perpindahan massa 1 dan 2. Coupling force: k_2(x_1 − x_2) + b_2(x_1' − x_2').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar FBD terpisah untuk m_1 dan m_2. 2. Pastikan gaya aksi–reaksi elemen penghubung berlawanan tanda pada kedua FBD. 3. Susun ke bentuk matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suspensi kendaraan (m_b bodi, m_w roda), m_w merasakan gaya jalan k_t(r − x_w) dan gaya suspensi k_s(x_b − x_w) + b_s(x_b' − x_w'). Latihan: berapa orde ruang keadaan minimum untuk sistem 2 massa–pegas–peredam ini? Jawab: orde 4 (x_1, x_1', x_2, x_2').</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2B: model linier 2-DOF; dinamika ban non-linear tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A; langsung dipakai sebagai contoh multi-state di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis gaya pegas penghubung hanya k_2 x_1 tanpa mengurangkan posisi massa pasangannya x_2. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>C. Sistem rotasi: inersia, peredam torsional, dan pegas puntir</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gerak rotasi yang paralel penuh dengan sistem translasi. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat memodelkan poros berinersia J dengan torsi penggerak τ(t) menjadi Θ(s)/T(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Euler rotasi: Στ = J α = J θ''.</li>
    <li>Torsi pegas puntir: k_t θ; torsi redaman viskos: b_t θ'.</li>
    <li>Fungsi alih: Θ(s)/T(s) = 1 / (J s^2 + b_t s + k_t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J (kg·m²), b_t (N·m·s/rad), k_t (N·m/rad), θ (rad), τ (N·m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan arah rotasi positif (mis. berlawanan jarum jam). 2. Terapkan Στ = J θ''. 3. Ambil transformasi Laplace.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: J = 0,5 kg·m², b_t = 2 N·m·s/rad, k_t = 0 (poros bebas tanpa pegas) → G(s) = 1/(0,5s^2 + 2s) = 2/[s(s+4)]. Latihan: bila k_t = 0, mengapa sistem memiliki satu pole di s = 0? Jawab: karena merupakan integrator murni (kecepatan sudut ω diintegralkan menjadi posisi θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2C: poros kaku tunggal; fleksibilitas poros panjang diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A; menjadi dasar pemodelan roda gigi di 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi RPM atau derajat ke rad/s dan radian saat menghitung J dan τ. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Roda gigi (gear train) dan refleksi inersia ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mereduksi sistem dua poros ber-rasio gigi N ke satu poros motor ekuivalen. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2D, pembaca dapat menghitung inersia dan redaman beban yang direfleksikan ke sisi poros motor (N²).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan rasio gigi ideal (θ_motor / θ_beban = N_2 / N_1 = n): kecepatan turun n kali, torsi naik n kali.</li>
    <li>Inersia &amp; redaman refleksi dari sisi beban ke sisi motor dibagi n²: J_eq = J_m + J_L / n².</li>
    <li>Semakin besar reduksi gigi n, semakin kecil pengaruh variasi beban terhadap motor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n = N_2 / N_1 (rasio reduksi kecepatan &gt; 1). J_eq: inersia ekuivalen dilihat dari poros motor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio reduksi n = ω_m / ω_L. 2. Bagi J_L dan b_L dengan n² lalu tambahkan ke J_m dan b_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor J_m = 0,01 kg·m² memutar beban J_L = 1,0 kg·m² lewat gearbox 10:1 (n = 10) → J_eq = 0,01 + 1,0/100 = 0,02 kg·m². Latihan: jika rasio gigi 5:1 dan beban J_L = 0,5 kg·m², berapa inersia refleksinya? Jawab: 0,5 / 25 = 0,02 kg·m².</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2D: roda gigi ideal tanpa backlash dan efisiensi 100%.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2C; dipakai langsung pada model motor servo di 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi inersia beban hanya dengan n (bukan n²) sehingga ukuran motor salah hitung 10 kali lipat. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>E. Efek gravitasi dan pergeseran titik kesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghilangkan konstanta gaya gravitasi mg dari ODE pegas vertikal dengan memilih koordinat dari posisi setimbang statis. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2E, pembaca dapat membuktikan bahwa gaya gravitasi konstan saling meniadakan dengan regangan awal pegas k x_0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kondisi setimbang statis: k x_0 = m g.</li>
    <li>Saat diukur sebagai simpangan Δx dari titik setimbang (x = x_0 + Δx), suku −m g dan +k x_0 saling menghapus.</li>
    <li>Persamaan gerak tetap m Δx'' + b Δx' + k Δx = F_ext(t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Static equilibrium (x_0): posisi diam saat tidak ada gaya luar dinamis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung posisi diam x_0 = m g / k. 2. Definisikan koordinat simpangan z = x − x_0. 3. Substitusikan ke persamaan gerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 2 kg digantung pada pegas k = 200 N/m (g = 9,81 m/s²) meregang x_0 = 19,62/200 = 0,0981 m; osilasi di sekitar titik itu mengikuti persamaan bebas-mg. Latihan: apakah gravitasi mengubah frekuensi alami √(k/m) pegas vertikal linear? Jawab: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2E: pegas vertikal linear; pendulum sudut besar tetap non-linear (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; mengantar ke sistem elektrik &amp; elektromekanik di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku konstan m g lalu membingungkannya dengan respons terhadap sinyal masukan F(t). (Ogata, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Sistem Elektrik dan Elektromekanik (Motor DC)</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menurunkan fungsi alih rangkaian RLC, penguat operasional (op-amp), dan model terpadu motor arus searah (motor DC).</p>
  <details>
  <summary><h3>A. Rangkaian RC, RL, dan RLC seri dengan hukum Kirchhoff</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial dan impedansi Laplace Z(s) untuk elemen pasif R, L, dan C. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3A, pembaca dapat langsung menulis fungsi alih pembagi tegangan domain-s untuk rangkaian filter pasif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi Laplace (syarat awal nol): Z_R = R, Z_L = L s, Z_C = 1 / (C s).</li>
    <li>Filter RC orde-1: V_o(s)/V_i(s) = 1 / (R C s + 1) dengan konstanta waktu τ = R C.</li>
    <li>Rangkaian RLC seri orde-2: V_c(s)/V_i(s) = 1 / (L C s^2 + R C s + 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R (Ω), L (H), C (F), τ = R C (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti tiap komponen dengan impedansi Laplace. 2. Terapkan hukum pembagi tegangan/KVL/KCL. 3. Rapikan menjadi rasio polinomial s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = 10 kΩ, C = 10 µF → τ = 10⁴ × 10⁻⁵ = 0,1 s → G(s) = 1 / (0,1s + 1) = 10 / (s + 10). Latihan: hitung frekuensi alami ω_n = 1/√(LC) bila L = 1 H dan C = 0,25 F! Jawab: 1 / √0,25 = 2 rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3A: komponen linear ideal tanpa parasitik frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan analogi 1F; menjadi dasar rangkaian kendali analog 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan pembebanan (loading effect) saat menyambungkan dua tahap RC langsung tanpa buffer op-amp. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Penguat operasional (op-amp) ideal untuk rangkaian kendali</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi alih penguat inverting, integrator, dan kompensator analog berbasis op-amp ideal. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3B, pembaca dapat menghitung G(s) = −Z_2(s)/Z_1(s) untuk rangkaian op-amp inverting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan op-amp ideal: arus masuk pin = 0 dan beda tegangan antar pin (+) dan (−) = 0 (virtual ground).</li>
    <li>Inverting: V_o(s)/V_i(s) = −Z_f(s) / Z_in(s).</li>
    <li>Integrator analog: −1 / (R C s); rangkaian PI analog: −(R_2 + 1/(Cs)) / R_1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_in(s): impedansi masukan. Z_f(s): impedansi umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis KCL pada simpul inverting (virtual ground). 2. Sederhanakan menjadi −Z_f / Z_in.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: op-amp dengan R_in = 10 kΩ dan umpan balik paralel R_f = 100 kΩ &amp; C_f = 1 µF → G(s) = −10 / (0,1s + 1). Latihan: berapa penguatan DC (s = 0) dari rangkaian tersebut? Jawab: −10.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3B: op-amp ideal; saturasi rel tegangan dan slew rate di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3A; melengkapi blok elektromekanik 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus (pembalikan fasa 180°) pada topologi inverting. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Model motor DC berpengendali jangkar (armature-controlled)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan persamaan listrik (KVL + back-EMF) dan persamaan mekanik (torsi + inersia) ke satu fungsi alih Ω(s)/V_a(s). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat menurunkan fungsi alih kecepatan dan posisi motor DC secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan listrik: V_a = R_a i_a + L_a i_a' + K_e ω.</li>
    <li>Persamaan mekanik: J ω' + b ω = K_t i_a (dalam satuan SI, K_e = K_t).</li>
    <li>Fungsi alih kecepatan: Ω(s)/V_a(s) = K_t / [(J s + b)(L_a s + R_a) + K_t K_e].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_a (Ω), L_a (H), K_t (N·m/A), K_e (V·s/rad), J (kg·m²), b (N·m·s/rad).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil Laplace kedua persamaan. 2. Eliminasi arus I_a(s). 3. Untuk posisi Θ(s)/V_a(s), kalikan Ω(s)/V_a(s) dengan 1/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila J=0,01, b=0,1, R=1, L=0,5, K_t=K_e=0,01 → penyebut = (0,01s+0,1)(0,5s+1)+0,0001 = 0,005s²+0,06s+0,1001. Latihan: mengapa muncul satu pole tambahan di titik asal s=0 pada fungsi alih posisi? Jawab: karena posisi adalah integral dari kecepatan (1/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3C: motor DC magnet permanen linear tanpa saturasi magnetik maupun gesekan statis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2C dan 3A menjadi model mekatronika utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis motor DC selalu sebagai orde-1 padahal jika L_a signifikan terhadap R_a, efeknya menjadi orde-2. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>D. Penyederhanaan orde motor DC ketika induktansi L_a kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan L_a/R_a &lt;&lt; J/b sehingga model motor DC orde-2 dapat direduksi menjadi orde-1 praktis. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3D, pembaca dapat menghitung konstanta waktu mekanik ekuivalen τ_m dan penguatan DC K_dc motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta waktu listrik τ_e = L_a / R_a biasanya jauh lebih kecil (sub-ms) daripada konstanta waktu mekanik (puluhan–ratusan ms).</li>
    <li>Dengan mengabaikan L_a ≈ 0: Ω(s)/V_a(s) ≈ K_dc / (τ_m s + 1).</li>
    <li>Peredaman back-EMF efektif: b_eff = b + (K_t K_e / R_a).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_e = L_a/R_a. K_dc = K_t / (R_a b + K_t K_e). τ_m = (R_a J) / (R_a b + K_t K_e).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan τ_e dengan τ_m. 2. Bila τ_m / τ_e &gt;= 10, reduksi orde-1 sah untuk perancangan awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan τ_e = 0,5 ms dan τ_m = 25 ms memiliki rasio 50 → sangat akurat disederhanakan menjadi orde-1. Latihan: apa pengaruh back-EMF (K_t K_e / R_a) terhadap redaman mekanik? Jawab: menambah redaman listrik sehingga respons kecepatan lebih teredam.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3D: pendekatan frekuensi rendah–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3C; contoh utama reduksi orde di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan L_a pada loop kendali arus berfrekuensi sangat tinggi (kHz) tempat τ_e justru dominan. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>E. Konversi blok impedansi dan pemuatan kaskade</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan mengapa perkalian langsung G_1(s) × G_2(s) hanya sah bila tidak ada pembebanan arus antar-tahap. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3E, pembaca dapat memverifikasi kapan dua blok kaskade boleh dikalikan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua filter RC seri yang dihubungkan langsung tidak memiliki fungsi alih = [1/(RCs+1)]² karena arus tahap 2 membebani tahap 1.</li>
    <li>Penambahan buffer op-amp (unity gain follower) mengisolasi kedua tahap sehingga perkalian langsung menjadi sah.</li>
    <li>Aturan ini berlaku juga di domain mekanik dan fluida.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loading effect: perubahan fungsi alih subsistem hulu akibat penarikan energi/arus oleh subsistem hilir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek impedansi input blok kedua terhadap impedansi output blok pertama. 2. Bila Z_in2 &gt;&gt; Z_out1 (atau ada buffer), boleh kalikan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua RC identik tanpa buffer menghasilkan penyebut R²C²s² + 3RCs + 1 (bukan +2RCs+1!). Latihan: bagaimana cara menghilangkan suku 3RCs menjadi 2RCs tanpa mengubah nilai R dan C? Jawab: sisipkan buffer op-amp di antara kedua tahap RC.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3E: analisis dua blok dasar; aljabar diagram blok lengkap dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; mengantar ke sistem fluida dan termal di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua fungsi alih pasif yang disambung langsung tanpa memeriksa efek pembebanan. (Ogata, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Pemodelan Sistem Fluida dan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menurunkan model orde-1 dan orde-2 untuk sistem level cairan (tangki) serta perpindahan panas (ruang pemanas) yang lambat dan sering memiliki time delay.</p>
  <details>
  <summary><h3>A. Sistem tangki tunggal (resistansi katup &amp; kapasitansi luas penampang)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kekekalan massa cairan menjadi model orde-1 standar. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4A, pembaca dapat menghitung konstanta waktu pengosongan tangki τ = R C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitansi fluida C = A (luas penampang tangki, m²).</li>
    <li>Resistansi katup linear R = Δh / Δq (s/m²).</li>
    <li>Persamaan: R C h' + h = R q_in ⇒ H(s)/Q_in(s) = R / (R C s + 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>h (m): tinggi cairan. q_in (m³/s): debit masuk. A (m²): luas alas. R (s/m²): resistansi hidrolik linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kesetimbangan volume: C dh/dt = q_in − q_out. 2. Substitusi q_out = h/R (untuk aliran laminar/terlinearisasi). 3. Ubah ke domain Laplace.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki A = 2 m² dengan katup R = 5 s/m² memiliki konstanta waktu τ = R C = 10 s dan penguatan DC = 5 m/(m³/s). Latihan: bila debit masuk naik +0,2 m³/s secara konstan, berapa kenaikan tinggi cairan akhir? Jawab: Δh_ss = 5 × 0,2 = 1,0 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4A: aliran linear/terlinearisasi di sekitar tinggi operasi; aliran turbulen √h dibahas pada linearisasi Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan analogi 1F ke domain proses industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas penampang yang salah satuan (cm² vs m²) bersama debit m³/s. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Dua tangki berinteraksi vs tidak berinteraksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pasangan tangki seri di mana tangki kedua tidak memengaruhi aliran tangki pertama (luahan bebas) vs yang saling terhubung bawah. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4B, pembaca dapat menjelaskan mengapa tangki berinteraksi memiliki dua pole real yang berbeda dari perkalian sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-interacting: tangki 1 meluap bebas ke atas tangki 2 → G(s) = G_1(s) × G_2(s).</li>
    <li>Interacting: kedua tangki dihubungkan pipa bawah → q_1 = (h_1 − h_2)/R_1 sehingga muncul suku kopel silang.</li>
    <li>Respons tangki berinteraksi selalu lebih lambat dan tidak pernah berosilasi (overdamped).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interacting tanks: dua tangki terhubung di bawah sehingga tekanan balik tangki 2 memengaruhi debit keluar tangki 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah q_out1 bergantung pada h_2. 2. Jika tidak, kalikan langsung. 3. Jika ya, tulis dua ODE terkopel lalu eliminasi h_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tangki identik (R_1=R_2=R, C_1=C_2=C) berinteraksi memiliki penyebut R²C²s² + 3RCs + 1 (analog persis dua filter RC tanpa buffer!). Latihan: apakah mungkin dua tangki pasif berinteraksi mengalami overshoot? Jawab: Tidak, akar karakteristiknya selalu real negatif (ζ &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4B: fluida inkompresibel linear.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep pembebanan 3E di domain fluida.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua rangkaian 2 tangki seri cukup dikalikan G_1 × G_2 tanpa memeriksa sambungan pipa. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Sistem termal orde-1: kapasitas panas dan resistansi termal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kesetimbangan energi untuk oven, ruangan, atau heat sink elektronik. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat menghitung konstanta waktu termal τ = R_t C_t dari daya pemanas dan kenaikan suhu tunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitansi termal C_t = m c_p (J/K); resistansi termal R_t (K/W).</li>
    <li>Kesetimbangan energi: C_t dT/dt = Q_in − (T − T_amb)/R_t.</li>
    <li>Fungsi alih simpangan suhu ΔT(s)/Q_in(s) = R_t / (R_t C_t s + 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m (kg), c_p (J/(kg·K)), R_t (K/W), T_amb (°C/K), Q_in (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan suhu simpangan θ = T − T_amb. 2. Hitung C_t = m c_p. 3. Susun τ = R_t C_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: heat sink 0,5 kg aluminium (c_p = 900 J/kg·K) → C_t = 450 J/K; dengan R_t = 0,8 K/W → τ = 360 s (6 menit). Latihan: bila daya panas naik 50 W, berapa kenaikan suhu tunak di atas suhu ruang? Jawab: 50 × 0,8 = 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4C: model lumped-capacitance (suhu seragam dalam benda); valid bila bilangan Biot &lt; 0,1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan termal dengan studi kasus kontrol suhu Buku 68.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suhu lingkungan T_amb saat memodelkan sensor suhu ruangan. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Waktu tunda transportasi (dead time) dan pendekatan Padé</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan keterlambatan fisik aliran fluida/konveyor sebagai exp(−L s) dan mengubahnya menjadi rasio polinomial lewat Padé. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4D, pembaca dapat menuliskan pendekatan Padé orde-1 untuk waktu tunda L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi alih murni time delay: G_d(s) = e^(−Ls) (berdimensi tak hingga/transendental).</li>
    <li>Pendekatan Padé orde-1: e^(−Ls) ≈ (1 − Ls/2) / (1 + Ls/2).</li>
    <li>Perhatikan munculnya satu zero di sebelah kanan sumbu imajiner (RHP zero / non-minimum phase!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dead time (L): selang waktu antara perubahan masukan dan saat pertama kali efeknya tiba di keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak tempuh d dan kecepatan aliran v → L = d / v. 2. Substitusi e^(−Ls) dengan Padé orde-1 bila ingin memakai analisis polinomial rasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa air sepanjang 6 m dengan kecepatan 2 m/s memiliki dead time L = 3 s; Padé orde-1 = (1 − 1,5s)/(1 + 1,5s). Latihan: di mana letak zero dan pole pada Padé orde-1 untuk L = 2 s? Jawab: zero di s = +1 (RHP), pole di s = −1 (LHP).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4D: pendekatan akurat untuk frekuensi rendah (ωL &lt; 1 rad).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi realitas proses industri pada 4A–4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan dead time panjang menjadi pole tambahan biasa sehingga melewatkan batas pergeseran fasa ekstrem. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran empiris parameter orde-1 dari uji tangga (step test)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengekstrak K dan τ langsung dari grafik respons suhu atau tangki nyata. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4E, pembaca dapat membaca nilai konstanta waktu τ pada titik 63,2% respons tunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguatan DC K = Δy_ss / Δu.</li>
    <li>Konstanta waktu τ = waktu saat respons mencapai 63,2% dari nilai akhir (1 − e⁻¹ = 0,632).</li>
    <li>Dead time L = perpotongan garis singgung kurva dengan garis awal y_0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FOPDT (First-Order Plus Dead Time): G(s) = K e^(−Ls) / (τ s + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan langkah masukan Δu konstan. 2. Catat Δy_ss dan hitung K. 3. Baca waktu saat y mencapai y_0 + 0,632 Δy_ss (dikurangi L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya pemanas dinaikkan 100 W → suhu naik dari 25 °C ke 75 °C (Δy_ss = 50 °C, K = 0,5 °C/W). Titik 63,2% berada di 25 + 31,6 = 56,6 °C yang dicapai pada t = 120 s → τ ≈ 120 s. Latihan: pada t = 3τ, berapa persen respons akhir sudah dicapai? Jawab: 1 − e⁻³ ≈ 95,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4E: identifikasi grafis sederhana sistem orde-1.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; mengantar ke aljabar diagram blok di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca nilai τ di titik 50% (yang sebenarnya 0,693τ) alih-alih titik 63,2%. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Diagram Blok, Aljabar Reduksi, dan Grafik Aliran Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mengajarkan penyederhanaan sistem banyak subsistem menjadi satu fungsi alih loop-tertutup menggunakan aturan reduksi diagram blok dan rumus Mason.</p>
  <details>
  <summary><h3>A. Empat koneksi dasar: seri, paralel, umpan balik negatif, dan positif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aturan dasar menggabungkan blok-blok LTI tak terbebani. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5A, pembaca dapat menurunkan T(s) = G(s) / [1 + G(s)H(s)] dari sinyal galat E(s) = R(s) − H(s)Y(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri (kaskade): G_1 G_2. Paralel: G_1 ± G_2.</li>
    <li>Umpan balik negatif: T(s) = G / (1 + G H).</li>
    <li>Umpan balik positif: T(s) = G / (1 − G H) (sering muncul dalam model osilator atau sistem tak stabil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop gain L(s) = G(s) H(s). Closed-loop transfer function T(s) = Y(s) / R(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan di simpul jumlah: E = R − H Y. 2. Substitusi Y = G E. 3. Pecahkan untuk Y / R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 10/(s+2) dan unity feedback H(s) = 1 → T(s) = [10/(s+2)] / [1 + 10/(s+2)] = 10/(s+12). Latihan: berapa penguatan DC loop-tertutupnya? Jawab: 10/12 ≈ 0,833.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5A: sistem SISO linear tanpa efek pembebanan antar-blok.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 2–4; mendasari reduksi diagram kompleks di 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada penyebut ketika berhadapan dengan diagram umpan balik positif vs negatif. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Memindahkan titik cabang (take-off) dan simpul penjumlahan (summing point)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan manipulasi diagram blok agar loop bersilangan dapat diurai tanpa mengubah persamaan. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5B, pembaca dapat menggeser cabang ke depan/belakang blok dengan kompensasi G atau 1/G yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser summing point ke depan blok G: kalikan sinyal masuk lainnya dengan 1/G.</li>
    <li>Menggeser summing point ke belakang blok G: kalikan sinyal masuk lainnya dengan G.</li>
    <li>Menggeser titik cabang ke depan blok G: kalikan cabang dengan G.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Equivalent transformation: perubahan topologi diagram yang mempertahankan persamaan matematis input–output asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sinyal keluaran di kedua ujung setelah pergeseran. 2. Pastikan perkalian aljabarnya tetap identik 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cabang yang diambil sesudah blok G bernilai G·X; jika digeser ke sebelum G, cabang itu wajib diberi blok G agar tetap bernilai G·X. Latihan: bila summing point dipindah ke belakang blok G, blok kompensasi apa yang ditambahkan pada input cabang lain? Jawab: blok G.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5B: manipulasi aljabar blok SISO.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5A; dibandingkan dengan rumus Mason di 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan dua blok dengan summing point di antaranya tanpa menambahkan faktor kompensasi. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Sistem multi-masukan: referensi R(s) dan gangguan D(s)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip superposisi untuk mendapatkan fungsi alih terpisah terhadap referensi dan terhadap gangguan beban. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat menghitung fungsi sensitivitas S(s) = 1/(1 + G H) dan pengaruh gangguan pada keluaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk mencari Y/R, setel gangguan D(s) = 0.</li>
    <li>Untuk mencari Y/D, setel referensi R(s) = 0.</li>
    <li>Keluaran total: Y(s) = [PC/(1+PC)] R(s) + [1/(1+PC)] D(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivity function S(s) = 1 / (1 + L(s)). Complementary sensitivity T(s) = L(s) / (1 + L(s)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan input lain satu per satu. 2. Hitung rasio output terhadap input aktif. 3. Jumlahkan hasil akhirnya (S + T = 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila penguatan loop PC sangat besar pada frekuensi rendah, maka S ≈ 0 (gangguan tertolak baik!) dan T ≈ 1 (keluaran mengikuti referensi!). Latihan: buktikan secara aljabar bahwa S(s) + T(s) = 1! Jawab: 1/(1+L) + L/(1+L) = (1+L)/(1+L) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5C: analisis respons gangguan linier dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan inti keunggulan umpan balik dari Åström &amp; Murray (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penguatan tinggi mampu membuat S dan T sama-sama kecil di frekuensi yang sama (melanggar S + T = 1). (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Rumus penguatan Mason (Signal Flow Graph / SFG)</h3></summary>
  <p><strong>Catatan:</strong> Menawarkan metode langsung satu baris untuk menyelesaikan diagram rumit banyak loop tanpa menggeser blok. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5D, pembaca dapat mengidentifikasi forward path, loop tunggal, dan loop tak bersentuhan untuk menghitung Mason gain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Mason: T = (1/Δ) Σ P_k Δ_k.</li>
    <li>Δ = 1 − (jumlah loop tunggal) + (jumlah perkalian 2 loop tak bersentuhan) − ...</li>
    <li>Δ_k = determinan Δ dengan menghapus semua loop yang menyentuh forward path k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-touching loops: dua loop yang tidak berbagi satu pun simpul (node) bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar SFG. 2. Daftar semua forward path P_k dan semua loop L_i. 3. Hitung Δ dan Δ_k lalu substitusikan ke rumus Mason.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan 1 forward path G_1 G_2 dan 2 loop tak bersentuhan L_1, L_2 memiliki Δ = 1 − (L_1 + L_2) + L_1 L_2. Latihan: bila sebuah loop menyentuh seluruh simpul forward path P_1, berapa nilai Δ_1? Jawab: Δ_1 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5D: penyederhanaan topologi SISO.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif cepat bagi reduksi blok manual 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan tanda minus saat sebuah feedback bersifat negatif ke dalam L_i. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi silang diagram blok dengan substitusi numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan trik cepat memeriksa bebas-error aljabar diagram blok dengan memasukkan angka sederhana (mis. s = 1). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5E, pembaca dapat mengecek kebenaran hasil penyederhanaan rumus dalam waktu kurang dari satu menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih angka uji sederhana (s=1, atau nilai konstan G_1=2, G_2=3, H=1).</li>
    <li>Hitung persamaan asli vs persamaan hasil reduksi.</li>
    <li>Jika berbeda, pasti ada kesalahan tanda atau kompensasi geser.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sanity check aljabar: uji konsistensi numerik cepat untuk memvalidasi manipulasi simbolik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan nilai angka tak-nol berbeda ke diagram asli. 2. Substitusikan angka sama ke rumus akhir. 3. Pastikan hasilnya sama persis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T = G/(1+GH), jika G=2 dan H=1 maka T = 2/3. Jika hasil manipulasi panjang memberi 1/3, segera audit ulang. Latihan: mengapa jangan menguji hanya dengan G=0 atau H=0? Jawab: karena kesalahan tanda pada suku G·H tidak akan terlihat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5E: tips praktis pemeriksaan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; mengantar ke linearisasi sistem non-linear di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan rumus reduksi panjang tanpa mengecek konsistensi satuan dan uji angka sederhana. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Linearisasi Sistem Non-Linear di Sekitar Titik Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menjelaskan teknik deret Taylor orde-1 untuk mengubah model fisik non-linear nyata (pendulum, katup turbulen, suspensi) menjadi model LTI lokal yang sah.</p>
  <details>
  <summary><h3>A. Titik kesetimbangan (equilibrium point) dan koordinat deviasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik operasi diam (x*, u*) tempat seluruh turunan waktu bernilai nol sebelum melalukan linearisasi. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6A, pembaca dapat menyelesaikan persamaan f(x*, u*) = 0 untuk menemukan seluruh titik setimbang sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kesetimbangan: x' = 0 ⇒ f(x*, u*) = 0.</li>
    <li>Satu sistem non-linear bisa memiliki lebih dari satu titik setimbang (mis. pendulum bawah stabil vs atas tak stabil).</li>
    <li>Koordinat deviasi: δx = x − x*, δu = u − u*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operating point (x*, u*): kondisi kerja tunak di sekitar mana model linear berlaku akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setel seluruh turunan waktu ke 0. 2. Pecahkan persamaan aljabar untuk mencari x* sebagai fungsi u*. 3. Pilih titik kerja yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendulum m L² θ'' + m g L sin(θ) = τ memiliki titik diam di θ* = 0 (menggantung stabil) dan θ* = π (terbalik tak stabil) untuk τ* = 0. Latihan: apakah mungkin pendulum berdiam di θ* = 30° tanpa torsi? Jawab: Tidak, butuh torsi statis τ* = m g L sin(30°) = 0,5 m g L.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6A: titik setimbang statis sistem kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1B dan 5; mendasari ekspansi Taylor di 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan linearisasi di sekitar titik yang bukan merupakan titik kesetimbangan. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi deret Taylor orde-1 untuk fungsi satu dan dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pendekatan garis singgung f(x, u) ≈ f(x*, u*) + (∂f/∂x)|_* δx + (∂f/∂u)|_* δu. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6B, pembaca dapat melinierkan fungsi non-linear umum seperti sin(θ), √h, dan x·u.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku ke-0 f(x*, u*) bernilai nol pada titik kesetimbangan.</li>
    <li>Suku orde-2 dan lebih tinggi diabaikan dengan asumsi simpangan δx, δu cukup kecil.</li>
    <li>Contoh baku: sin(θ) ≈ θ (sekitar 0) dan sin(π + δθ) ≈ −δθ (sekitar terbalik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor orde-1: aproksimasi linear lokal dari fungsi mulus menggunakan turunan parsial di titik kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung turunan parsial terhadap tiap variabel. 2. Evaluasi nilai turunan di (x*, u*). 3. Susun persamaan linear dalam δx dan δu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: debit turbulen q = c √h di sekitar h* = 4 m (c = 1): dq/dh = 0,5/√4 = 0,25 ⇒ δq ≈ 0,25 δh (resistansi linear ekuivalen R = 1/0,25 = 4 s/m²). Latihan: berapa nilai linearisasi sin(θ) di sekitar θ* = 60° (π/3 rad)? Jawab: sin(π/3) + cos(π/3) δθ ≈ 0,866 + 0,5 δθ.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6B: hanya untuk fungsi terdiferensialkan (halus); tidak berlaku pada diskontinuitas seperti backlash/dead-zone.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6A; diaplikasikan ke matriks Jacobian di 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi sin(θ) ≈ θ ketika sudut simpangan sudah mencapai 60°–90° (galat &gt; 18%–36%!). (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Matriks Jacobian untuk sistem ruang keadaan non-linear</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh turunan parsial sistem multi-state x' = f(x, u) ke dalam matriks A, B, C, dan D. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat membentuk model ruang keadaan terlinearisasi dari persamaan non-linear berorde-2 atau lebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = ∂f/∂x |_(x*,u*), B = ∂f/∂u |_(x*,u*).</li>
    <li>C = ∂h/∂x |_(x*,u*), D = ∂h/∂u |_(x*,u*).</li>
    <li>Hasilnya langsung siap masuk ke analisis eigenvalue dan perancangan kendali modern.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian matrix: matriks berisi seluruh turunan parsial orde-1 dari fungsi vektor terhadap variabelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun vektor fungsi f(x, u) dan h(x, u). 2. Turunkan tiap baris terhadap tiap elemen x (untuk A) dan u (untuk B). 3. Substitusikan nilai numerik titik kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pendulum terbalik di θ* = π (sin(θ) ≈ −δθ), matriks A memiliki entri +g/L sehingga memiliki satu nilai eigen positif +√(g/L) (tak stabil terbuka!). Latihan: mengapa model linear pendulum bawah dan atas memiliki tanda berbeda pada elemen g/L? Jawab: karena cos(0) = +1 sedangkan cos(π) = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6C: linearisasi lokal Jacobian; analisis kestabilan Lyapunov non-linear di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju ruang keadaan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan nilai numerik titik kerja (x*, u*) sehingga matriks A masih mengandung variabel x. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Batas validitas model linear dan galat aproksimasi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi seberapa jauh simpangan dari titik kerja masih menghasilkan galat di bawah 5%. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6D, pembaca dapat menentukan jendela operasi aman model linearisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sin(θ) ≈ θ: galat &lt; 1% hingga ~14° (0,24 rad); galat ~5% pada ~31° (0,54 rad).</li>
    <li>Untuk √h di sekitar h*: galat membesar tajam bila h mendekati 0 (tangki hampir kosong).</li>
    <li>Solusi rentang lebar: gain scheduling (beberapa model linear di beberapa titik kerja).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Approximation error: |f(x) − f_lin(x)| / |f(x)| × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai fungsi asli vs fungsi linearisasi pada tepi rentang operasi yang diharapkan. 2. Bila galat &gt; 5–10%, persempit rentang atau pakai gain scheduling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada θ = 0,5 rad (28,6°), sin(0,5) = 0,4794 → galat aproksimasi |0,5 − 0,4794|/0,4794 = 4,3%. Latihan: hitung galat saat θ = 1 rad (57,3°), sin(1) = 0,8415! Jawab: (1 − 0,8415)/0,8415 = 18,8% (sangat besar!).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6D: evaluasi akurasi lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 6B–6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pengendali memakai satu model linear tunggal di sekitar titik diam padahal sistem beroperasi dari 10% sampai 90% rentang. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Non-linearitas keras yang tidak dapat dilinearisasi (dead-zone, saturasi, backlash)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tiga bentuk non-linearitas fisik yang sering merusak prediksi model linear di meja uji. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6E, pembaca dapat mendeteksi efek saturasi aktuator dan backlash roda gigi dari data input–output.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saturasi: aktuator mentok pada batas tegangan/gaya maksimum (mis. PWM 100%).</li>
    <li>Dead-zone: input kecil tidak menggerakkan aktuator akibat gesekan statis.</li>
    <li>Backlash: kelonggaran gigi yang menimbulkan jeda gerak saat arah putaran dibalik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hard nonlinearity: sifat tak mulus yang tidak memiliki turunan kontinu di titik transisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu cek apakah output aktuator sudah mentok batas atau terdapat jeda respons saat arah dibalik. 2. Tambahkan batas tersebut pada model simulasi SIL (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor servo yang didorong melampaui tegangan suplai 12 V mengalami saturasi sehingga waktu naik lebih lambat dari prediksi linear. Latihan: mengapa Taylor orde-1 gagal memodelkan saturasi? Jawab: karena terdapat sudut patah tajam (tak terdiferensialkan) dan daerah rata datar (turunan = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6E: pengenalan kualitatif non-linearitas keras.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; mengantar ke Transformasi Laplace dan Fungsi Alih di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah penguatan pengendali terus-menerus saat respons lambat akibat aktuator sebenarnya sudah mengalami saturasi. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Transformasi Laplace dan Fungsi Alih</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas sifat kunci transformasi Laplace, dekomposisi pecahan parsial, teorema nilai awal/akhir, serta makna fisis pole dan zero.</p>
  <details>
  <summary><h3>A. Sifat operasional Laplace: turunan, integral, dan pergeseran waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan diferensial linier berkoefisien tetap menjadi persamaan aljabar polinomial s. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7A, pembaca dapat mentransformasikan ODE orde-1 dan orde-2 lengkap dengan syarat awal ke domain-s.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan: L[x'(t)] = s X(s) − x(0); L[x''(t)] = s² X(s) − s x(0) − x'(0).</li>
    <li>Integral: L[∫ x(τ) dτ] = X(s) / s.</li>
    <li>Pergeseran waktu: L[f(t − L) u_s(t − L)] = e^(−Ls) F(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laplace satu-sisi: F(s) = ∫_0^∞ f(t) e^(−st) dt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan tiap suku ODE. 2. Kelompokkan X(s) di ruas kiri. 3. Pecahkan untuk respons bebas (syarat awal) + respons paksa (input).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' + 3x = 6 dengan x(0) = 2 → sX − 2 + 3X = 6/s → X(s) = 2/(s+3) + 6/[s(s+3)] = 2/s (respons konstan x(t) = 2!). Latihan: berapa Laplace dari fungsi ramp r(t) = t? Jawab: 1 / s².</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7A: transformasi satu-sisi untuk sistem kausal t &gt;= 0.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1–6; menjadi fondasi formal fungsi alih di 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan syarat awal negatif −x(0) ketika menyelesaikan respons bebas ODE. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Fungsi alih G(s), pole, zero, dan karakteristik respons</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan definisi pole (akar penyebut) dan zero (akar pembilang) beserta pengaruh lokasinya di bidang kompleks-s. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7B, pembaca dapat menentukan apakah sistem stabil, berosilasi, atau tidak stabil hanya dari peta pole-zero.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pole p_i: nilai s tempat G(s) → ∞ (akar persamaan karakteristik A(s) = 0); menentukan laju peluruhan dan frekuensi alami.</li>
    <li>Zero z_i: nilai s tempat G(s) = 0 (akar B(s) = 0); memengaruhi bobot/amplitudo tiap mode dan potensi undershoot.</li>
    <li>Kestabilan BIBO: semua pole wajib berada di paruh kiri bidang kompleks (Re(p_i) &lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pole-zero map: diagram bidang kompleks (sumbu nyata σ vs sumbu imajiner jω) dengan tanda × (pole) dan ○ (zero).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan pembilang B(s) dan penyebut A(s). 2. Tandai setiap zero (○) dan pole (×). 3. Periksa tanda bagian real seluruh pole.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (s + 4) / [(s + 1)(s + 5)] memiliki zero di −4 serta pole di −1 dan −5 (keduanya di kiri → stabil, mode dominan e^(−t)). Latihan: di mana lokasi pole sistem jika terdapat suku respons e^(−2t) cos(3t)? Jawab: s = −2 ± j3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7B: sistem LTI berdimensi hingga rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7A; diikuti dekomposisi pecahan parsial di 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira zero di bidang kanan (RHP zero) menyebabkan ketidakstabilan terbuka — padahal ia menyebabkan inverse response/undershoot. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi pecahan parsial (partial fraction expansion)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik memecah rasio polinomial kompleks menjadi suku sederhana yang ada di tabel invers Laplace. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat menghitung residu pole real berbeda, pole kembar, dan pasangan pole kompleks konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pole berbeda: G(s) = Σ r_i / (s − p_i) dengan r_i = lim_{s→p_i} (s − p_i) G(s).</li>
    <li>Pole kembar orde-k menghasilkan suku tambahan (s − p)^2, ..., (s − p)^k yang memunculkan faktor t e^(pt).</li>
    <li>Pasangan kompleks konjugat menghasilkan suku teredam e^(−σt) [a cos(ω_d t) + b sin(ω_d t)].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu (r_i): koefisien bobot mode e^(p_i t) dalam ekspansi pecahan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pecahan strictly proper (jika m &gt;= n, lakukan pembagian polinomial dulu). 2. Faktorkan penyebut. 3. Hitung tiap residu lalu balikkan ke domain waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Y(s) = 4 / [s(s+2)] = 2/s − 2/(s+2) ⇒ y(t) = 2(1 − e^(−2t)) untuk t &gt;= 0. Latihan: hitung residu di s = −1 dan s = −3 untuk F(s) = 6 / [(s+1)(s+3)]! Jawab: r_1 = 6/2 = +3; r_2 = 6/(−2) = −3 → f(t) = 3(e^(−t) − e^(−3t)).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7C: perhitungan analitik untuk polinomial derajat rendah (&lt;= 3–4).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan invers respons sinyal uji Bab 8–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus tutup-tangan (cover-up rule) pada pole kembar secara salah. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Teorema nilai akhir (Final Value Theorem / FVT) dan syaratnya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menghitung nilai tunak y_ss = lim_{t→∞} y(t) langsung dari s Y(s) tanpa invers Laplace. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7D, pembaca dapat memeriksa syarat keabsahan FVT agar tidak menghasilkan angka palsu pada sistem tak stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus FVT: lim_{t→∞} y(t) = lim_{s→0} s Y(s).</li>
    <li>SYARAT MUTLAK: seluruh pole dari fungsi s Y(s) harus memiliki bagian real negatif (kecuali paling banyak satu pole sederhana di s = 0 yang dicoret oleh s).</li>
    <li>Peringatan: FVT gagal total pada sistem berosilasi murni (sin(ωt)) atau tak stabil (e^(+t)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Final Value Theorem: jalan pintas menghitung nilai tunak sistem stabil langsung di s = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk s Y(s). 2. Periksa lokasi seluruh pole s Y(s). 3. Bila semua di kiri (LHP), evaluasi pada s = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Y(s) = 10 / [s(s + 2)] → s Y(s) = 10/(s+2) (pole −2 di kiri → sah!) → y_ss = 10/2 = 5. Latihan: bolehkah memakai FVT pada Y(s) = 1 / [s(s − 1)]? Jawab: Tidak boleh! Ada pole tak stabil di s = +1 (y(t) menuju ∞, bukan −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7D: hanya untuk sinyal yang memiliki limit tunak berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk analisis galat tunak (steady-state error) pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lim_{s→0} s Y(s) secara mekanis pada sistem dengan pole RHP lalu melaporkan nilai tunak negatif yang mustahil. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>E. Pole–zero cancellation dan bahaya tersembunyi mode tak stabil</h3></summary>
  <p><strong>Catatan:</strong> Membahas pencoretan faktor (s − a) bersama antara pembilang dan penyebut serta mengapa pencoretan di paruh kanan (RHP) dilarang keras. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7E, pembaca dapat membedakan pencoretan aman (pole stabil LHP) dari pencoretan berbahaya (RHP).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencoretan hanya menyembunyikan mode dari jalur input–output eksternal, tidak menghapusnya dari dinamika internal.</li>
    <li>Jika pole tak stabil (RHP) dicoret zero pengendali, ketidakcocokan sekecil 0,1% tetap membuat state internal meledak ke ∞.</li>
    <li>Juga terkait erat dengan sifat keterkendalian (controllability) dan keteramatan (observability).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal stability: kondisi semua state internal sistem tetap terbatas, bukan hanya keluaran y(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa lokasi faktor bersama yang dicoret. 2. Larang mutlak desain kompensator yang mencoret pole pada Re(s) &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plant G(s) = 1/(s − 2) dikalikan kompensator C(s) = (s − 2)/(s + 5) secara aljabar tampak menjadi 1/(s+5), tetapi secara internal tetap tidak stabil! Latihan: di sisi bidang kompleks mana pencoretan pole–zero masih dapat ditoleransi dalam praktik? Jawab: jauh di paruh kiri (Re(s) &lt;&lt; 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7E: konsep dasar pencoretan SISO; keterkaitan formal minimal realization dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; mengantar ke impulse response di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pencoretan aljabar (s−2)/(s−2) = 1 aman di sistem kendali fisik. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Sinyal Uji Standar dan Impulse Response</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mengulas empat sinyal eksitasi baku (impulse, step, ramp, sinusoida) beserta hubungan konvolusi terhadap impulse response g(t).</p>
  <details>
  <summary><h3>A. Fungsi impulse Dirac δ(t) dan respons impuls g(t)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana satu pulsa ideal berenergi satuan mengungkapkan identitas lengkap sistem LTI (G(s) = L[g(t)]). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8A, pembaca dapat menurunkan g(t) dari invers Laplace fungsi alih G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Dirac δ(t): bernilai 0 untuk t != 0, luas integral = 1, dan L[δ(t)] = 1.</li>
    <li>Karena U(s) = 1, keluaran Y(s) = G(s) sehingga g(t) = L⁻¹[G(s)].</li>
    <li>Syarat kestabilan BIBO ekuivalen dengan ∫_0^∞ |g(t)| dt &lt; ∞.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Impulse response g(t): tanggapan sistem LTI terhadap masukan δ(t) dari keadaan diam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari G(s). 2. Lakukan invers Laplace langsung untuk memperoleh g(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sistem orde-1 G(s) = 5/(s + 2), respons impulsnya g(t) = 5 e^(−2t) untuk t &gt;= 0. Latihan: berapa nilai awal g(0⁺) dan nilai akhirnya g(∞) dari fungsi tersebut? Jawab: g(0⁺) = 5; g(∞) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8A: impuls ideal matematis; di laboratorium didekati dengan pulsa pendek sempit.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 7; mendasari konvolusi di 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem stabil bila respons impuls menuju angka konstan tak-nol (sebenarnya harus menuju nol!). (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Integral konvolusi: jembatan input sembarang ke output</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rumus y(t) = ∫_0^t g(τ) u(t − τ) dτ sebagai padanan domain waktu dari perkalian Y(s) = G(s) U(s). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8B, pembaca dapat menghitung respons sistem terhadap masukan pulsa persegi memakai konvolusi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvolusi menjelaskan bahwa keluaran sekarang adalah superposisi seluruh respons impuls tertunda akibat input masa lalu.</li>
    <li>Untuk sistem memori panjang (τ besar), input lama masih berpengaruh kuat pada kondisi sekarang.</li>
    <li>Alasan insinyur lebih menyukai domain Laplace: perkalian polinomial jauh lebih ringan daripada integral konvolusi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvolusi (g * u)(t) = ∫_0^t g(t − τ) u(τ) dτ untuk sistem kausal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis fungsi g(t) dan u(t). 2. Evaluasi batas integral t &gt;= 0 (atau ubah ke Laplace, kalikan, lalu inverskan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika g(t) = e^(−t) dan u(t) = 1 (unit step), y(t) = ∫_0^t e^(−τ) dτ = 1 − e^(−t). Latihan: operasi aljabar apa di domain-s yang setara dengan konvolusi di domain waktu? Jawab: perkalian biasa Y(s) = G(s) U(s).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8B: konvolusi kontinu kausal.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8A; mengantar ke step, ramp, dan sinusoida di 8C–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan fungsi domain waktu g(t) × u(t) secara langsung alih-alih melakukan konvolusi. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Sinyal unit step u_s(t) dan unit ramp r(t)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran step test (mengevaluasi kecepatan &amp; overshoot) dan ramp test (mengevaluasi pelacakan kecepatan konstan). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat memilih sinyal uji yang tepat untuk memvalidasi jenis sistem posisi vs kecepatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit step: L[u_s(t)] = 1/s (menguji respons mendadak perubahan setpoint).</li>
    <li>Unit ramp: L[t] = 1/s² (menguji kemampuan pelacakan target bergerak berkecepatan tetap).</li>
    <li>Parabolik: L[t²/2] = 1/s³ (menguji pelacakan percepatan konstan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan turunan: impuls = d/dt(step); step = d/dt(ramp).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih step untuk menguji kestabilan transien dasar (t_r, t_s, %OS). 2. Pilih ramp untuk memeriksa galat pelacakan kecepatan (e_ss).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem kendali suhu oven diuji dengan step setpoint dari 25 °C ke 100 °C; antena pelacak satelit diuji dengan ramp sudut konstan 2°/detik. Latihan: jika respons step diketahui y_step(t), bagaimana cara memperoleh g(t)? Jawab: turunkan terhadap waktu: g(t) = d/dt[y_step(t)].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8C: sinyal uji deterministik klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis respons orde-1 (Bab 9) dan orde-2 (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sistem pelacak lintasan hanya memakai step konstan sehingga tidak melihat galat tertinggal saat target bergerak. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Sinyal sinusoida dan konsep respons frekuensi tunak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa input sinusoida ke sistem LTI stabil selalu menghasilkan output sinusoida berfrekuensi sama dengan perubahan amplitudo dan fasa. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8D, pembaca dapat menghitung penguatan |G(jω)| dan pergeseran fasa ∠G(jω) pada satu frekuensi ω tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input u(t) = A sin(ωt) menghasilkan keluaran tunak y_ss(t) = A |G(jω)| sin(ωt + ∠G(jω)).</li>
    <li>Sifat istimewa: frekuensi keluaran TIDAK berubah (hanya amplitudo dan fasa).</li>
    <li>Dasar dari diagram Bode yang dibahas lebih lanjut pada buku analisis frekuensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi s = jω: mengubah fungsi alih menjadi bilangan kompleks magnitudo dan fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti s dengan jω pada G(s). 2. Hitung |G(jω)| = √(Re² + Im²) dan ∠G(jω) = atan2(Im, Re).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk G(s) = 1/(s+1) pada ω = 1 rad/s: G(j1) = 1/(1+j1) → |G| = 1/√2 ≈ 0,707 (−3 dB) dan ∠G = −45°. Latihan: berapa magnitudo dan fasa G(s) = 1/(s+1) pada ω = 10 rad/s? Jawab: |G| = 1/√101 ≈ 0,0995; ∠G = −atan(10) ≈ −84,3°.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8D: pengantar titik tunggal respons frekuensi; plot Bode/Nyquist lengkap berada di buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kuartet sinyal uji Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fasa keluaran bisa positif atau melompat acak saat menguji sistem LTI orde-1 sederhana. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Memilih sinyal uji yang aman untuk sistem nyata di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengorbanan teknis saat menerapkan sinyal uji pada mesin fisik (step terlalu tajam bisa memicu saturasi). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8E, pembaca dapat memodifikasi amplitudo uji agar tetap dalam daerah linear tanpa membahayakan aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari impuls tinggi yang dapat merusak gear atau memicu arus lebih.</li>
    <li>Gunakan step kecil (5%–15% rentang kerja) di sekitar titik operasi untuk uji linear.</li>
    <li>Sinyal PRBS (pseudo-random binary sequence) atau chirp dapat digunakan bila ingin mengeksplorasi banyak frekuensi sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Excitation amplitude: besar perubahan sinyal uji untuk tetap di dalam zona linear sekaligus di atas level noise sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas arus/kecepatan aman aktuator. 2. Lakukan uji bertahap mulai dari amplitudo kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat mengidentifikasi fungsi alih tangki air yang beroperasi di tinggi 2 m, naikkan bukaan katup sebesar +10% (bukan 100%). Latihan: mengapa sinyal uji terlalu kecil (&lt; noise sensor) merusak hasil identifikasi? Jawab: rasio sinyal-terhadap-derau (SNR) terlalu rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8E: panduan eksperimental dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; mengantar ke respons sistem orde-1 di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan step 100% langsung pada motor besar sehingga hasil uji terdistorsi saturasi tegangan. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Analisis Respons Sistem Orde-1</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membedah karakteristik waktu sistem orde-1 baku G(s) = K / (τ s + 1) pada masukan step, impulse, dan ramp beserta makna konstanta waktu τ.</p>
  <details>
  <summary><h3>A. Bentuk baku G(s) = K/(τs + 1) dan respons step</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi analitik y(t) = K(1 − e^(−t/τ)) dan tabel persentase capaian pada kelipatan τ. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9A, pembaca dapat menghitung waktu tunak (settling time) dan rise time dari konstanta waktu τ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada t = 1τ: 63,2% | t = 2τ: 86,5% | t = 3τ: 95,0% | t = 4τ: 98,2% | t = 5τ: 99,3%.</li>
    <li>Rise time (10%→90%): t_r ≈ 2,2 τ.</li>
    <li>Settling time: t_s(2%) ≈ 4τ; t_s(5%) ≈ 3τ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K: penguatan DC (DC gain). τ: konstanta waktu (sekon), kebalikan jarak pole |p| = 1/τ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rapikan G(s) agar konstanta di penyebut bernilai 1. 2. Baca K dan τ. 3. Hitung t_r = 2,2τ dan t_s(2%) = 4τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 12 / (2s + 4) = 3 / (0,5s + 1) → K = 3, τ = 0,5 s, t_r = 1,1 s, t_s(2%) = 2,0 s. Latihan: bila τ = 0,25 s, berapa t_s(2%) dan t_s(5%)? Jawab: t_s(2%) = 1,0 s; t_s(5%) = 0,75 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9A: orde-1 murni tanpa zero maupun dead time.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 8; dibandingkan dengan orde-2 di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca K langsung sebagai 12 pada 12/(2s+4) tanpa membagi penyebut dengan 4 terlebih dahulu. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Kemiringan awal dan keterkaitan dengan energi tersimpan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interpretasi grafis bahwa garis singgung di t = 0 memotong garis tunak tepat di t = τ. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9B, pembaca dapat mengestimasi τ secara cepat dengan penggaris dari grafik respons step.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan di t = 0 adalah y'(0⁺) = K / τ.</li>
    <li>Jika laju awal tersebut dipertahankan konstan, respons mencapai K tepat di t = τ.</li>
    <li>Sistem orde-1 murni tak pernah mengalami overshoot (%OS = 0%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Initial slope: laju kenaikan maksimum kurva step tepat saat eksitasi dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik garis singgung pada t = 0. 2. Baca absis titik potong garis tersebut dengan garis horizontal y = K → itulah τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu naik dari 0 menuju 100 °C dengan laju awal 2 °C/s → τ = 100 / 2 = 50 s. Latihan: apakah sistem orde-1 murni tanpa zero mungkin mengalami overshoot pada masukan step? Jawab: Tidak pernah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9B: sistem orde-1 tanpa zero.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9A; melengkapi metode identifikasi 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem lambat pasti memiliki τ kecil padahal τ justru besar. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Respons impulse dan respons ramp sistem orde-1</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat tertinggal tetap sebesar K·τ saat sistem orde-1 mengejar masukan ramp. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat menghitung steady-state tracking error e_ss = τ untuk sistem unity gain K = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impulse: y(t) = (K/τ) e^(−t/τ).</li>
    <li>Ramp (K = 1): y(t) = t − τ + τ e^(−t/τ).</li>
    <li>Galat tunak ramp: e_ss = lim (t − y(t)) = τ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ramp lag error: ketertinggalan waktu konstan sebesar τ saat melacak sinyal linier t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan U(s) = 1/s² ke Y(s) = G(s)U(s). 2. Ambil selisih r(t) − y(t) saat t → ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: filter RC dengan τ = 0,2 s menerima ramp 1 V/s; tegangan kapasitor akan selalu tertinggal 0,2 V (selisih waktu 0,2 s) di belakang masukan. Latihan: berapa luas total di bawah kurva respons impuls y_imp(t) = (K/τ) e^(−t/τ)? Jawab: tepat sama dengan K (penguatan DC).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9C: orde-1 murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis error tunak di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan respons ramp sistem orde-1 dengan respons step. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh penambahan satu zero pada sistem orde-1 (lead/lag)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana G(s) = (s + z) / (s + p) memunculkan lonjakan awal seketika y(0⁺) = 1. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9D, pembaca dapat menentukan apakah respons melesat langsung ke nilai akhir (lead) atau tertinggal (lag).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem biproper G(s) = K (τ_z s + 1)/(τ_p s + 1) memiliki direct feedthrough D = K τ_z / τ_p.</li>
    <li>Jika τ_z &gt; τ_p (zero lebih dekat ke titik asal daripada pole): terjadi lonjakan awal &gt; K (overshoot!).</li>
    <li>Jika τ_z &lt; 0 (zero di kanan/RHP): respons turun dulu ke negatif sebelum naik (undershoot!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Undershoot (non-minimum phase): gerak awal respons ke arah berlawanan dari nilai tunak akibat RHP zero.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi y(0⁺) = lim_{s→∞} G(s) dan y(∞) = lim_{s→0} G(s). 2. Bandingkan keduanya untuk memprediksi bentuk awal kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (1 − 2s)/(1 + 2s) pada unit step melonjak awal ke y(0⁺) = −1 lalu naik meluruh menuju y(∞) = +1 (undershoot!). Latihan: berapa y(0⁺) untuk G(s) = (3s + 1)/(s + 1)? Jawab: 3/1 = 3 (langsung melompat ke 3 sebelum turun ke 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9D: sistem orde-1 biproper.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke efek Padé 4D dan efek zero di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya sistem orde-2 yang bisa melampaui nilai tunaknya. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>E. Koneksi pole tunggal s = −1/τ dengan kecepatan respons kendali</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan langsung posisi pole di sumbu real negatif terhadap bandwidth dan kebutuhan laju sampling digital. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9E, pembaca dapat memperkirakan frekuensi sampling minimum f_s berdasarkan jarak pole |p| = 1/τ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin jauh pole ke kiri (|p| besar), semakin kecil τ dan semakin cepat respons sistem.</li>
    <li>Bandwidth −3 dB sistem orde-1: ω_b = 1/τ rad/s.</li>
    <li>Pedoman praktis sampling digital: f_s sekitar 10×–20× bandwidth ω_b/(2π).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth (ω_b): frekuensi saat magnitudo |G(jω)| turun ke 1/√2 (−3 dB) dari nilai DC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ω_b = 1/τ rad/s. 2. Konversi ke Hz: f_b = ω_b / (2π). 3. Pilih f_s &gt;= 10 × f_b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan τ = 0,05 s memiliki ω_b = 20 rad/s (f_b ≈ 3,18 Hz) → laju sampling aman minimal ~32–64 Hz. Latihan: jika pole digeser dari s = −2 ke s = −10, bagaimana perubahan waktu tunak t_s? Jawab: menjadi 5× lebih cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9E: aturan praktis pemilihan sampling.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; menjadi jembatan menuju respons orde-2 di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih periode sampling 1 detik untuk plant dengan konstanta waktu 0,1 detik. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Analisis Respons Sistem Orde-2</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membedah bentuk baku orde-2 ω_n² / (s² + 2ζω_n s + ω_n²), empat rezim redaman, serta seluruh rumus spesifikasi transien (t_r, t_p, %OS, t_s).</p>
  <details>
  <summary><h3>A. Parameter alami ω_n, rasio redaman ζ, dan empat rezim respons</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan lokasi dua pole terhadap jenis respons (overdamped, critically damped, underdamped, undamped). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10A, pembaca dapat menghitung ω_n dan ζ dari polinomial s² + a s + b lalu mengklasifikasikan rezim redamannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: s² + 2ζω_n s + ω_n² = 0 ⇒ ω_n = √b, ζ = a / (2√b).</li>
    <li>ζ &gt; 1 (overdamped): 2 pole real berbeda.</li>
    <li>ζ = 1 (critically damped): 2 pole real kembar.</li>
    <li>0 &lt; ζ &lt; 1 (underdamped): 2 pole kompleks konjugat −σ ± jω_d dengan σ = ζω_n dan ω_d = ω_n √(1 − ζ²).</li>
    <li>ζ = 0 (undamped): pole di sumbu imajiner ±jω_n (osilasi terus-menerus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ω_n (rad/s): frekuensi alami tak teredam. ζ: rasio redaman (tak berdimensi). ω_d (rad/s): frekuensi osilasi teredam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Samakan koefisien penyebut s² + a s + b dengan s² + 2ζω_n s + ω_n². 2. Hitung ω_n = √b dan ζ = a/(2ω_n). 3. Tentukan rezim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s² + 6s + 25 = 0 ⇒ ω_n = 5 rad/s, ζ = 6/(2×5) = 0,6 (underdamped), σ = 3, ω_d = 5√(1−0,36) = 4 rad/s → pole di −3 ± j4. Latihan: tentukan ζ dan rezim untuk s² + 10s + 25! Jawab: ω_n = 5, ζ = 1,0 (critically damped).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10A: sistem orde-2 murni tanpa zero.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 9; mendasari spesifikasi transien 10B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara frekuensi alami ω_n dan frekuensi teredam ω_d saat membaca periode osilasi grafik. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi transien: rise time, peak time, overshoot, dan settling time</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar untuk merancang dan memverifikasi performa dinamik sistem underdamped (0 &lt; ζ &lt; 1). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10B, pembaca dapat menghitung t_p, %OS, dan t_s dari pasangan (ω_n, ζ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peak time: t_p = π / ω_d.</li>
    <li>Maximum percent overshoot: %OS = 100 × exp(−ζπ / √(1 − ζ²)) (hanya bergantung pada ζ!).</li>
    <li>Settling time: t_s(2%) ≈ 4 / (ζ ω_n); t_s(5%) ≈ 3 / (ζ ω_n).</li>
    <li>Nilai acuan cepat: ζ = 0,4 → %OS ≈ 25,4%; ζ = 0,5 → 16,3%; ζ = 0,707 → 4,3%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_p: waktu mencapai puncak pertama. %OS: persentase lonjakan maksimum di atas nilai tunak. t_s: waktu masuk dan bertahan di pita galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung σ = ζω_n dan ω_d = ω_n √(1−ζ²). 2. Masukkan ke rumus t_p, %OS, dan t_s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ω_n = 5, ζ = 0,6 (σ = 3, ω_d = 4): t_p = π/4 ≈ 0,785 s; %OS = 100×exp(−0,6π/0,8) ≈ 9,48%; t_s(2%) ≈ 4/3 ≈ 1,33 s. Latihan: berapa %OS bila ζ = 0,707? Jawab: 100 × exp(−0,707π/0,707) = 100 e^(−π) ≈ 4,32%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10B: akurat untuk orde-2 tanpa zero.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10A; dibalik untuk perancangan pole di 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ω_n saja dengan harapan bisa menurunkan persentase overshoot %OS. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Desain balik: memetakan spesifikasi (%OS, t_s) ke wilayah pole</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menerjemahkan keinginan insinyur ('overshoot &lt;= 10% dan t_s &lt;= 2 s') menjadi koordinat bidang-s. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat menghitung ζ minimum dan σ minimum dari target performa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas %OS menetapkan sudut garis radial θ = acos(ζ) (makin kecil %OS, makin besar ζ).</li>
    <li>Batas t_s menetapkan garis vertikal σ &gt;= 4 / t_s(2%) (makin cepat t_s, makin jauh ke kiri).</li>
    <li>Batas t_p menetapkan garis horizontal ω_d &gt;= π / t_p.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pole design region: irisan wilayah di paruh kiri bidang kompleks tempat seluruh kriteria transien terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ζ dari %OS: ζ = −ln(%OS/100) / √(π² + [ln(%OS/100)]²). 2. Hitung σ &gt;= 4/t_s. 3. Pilih ω_n &gt;= σ / ζ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target %OS &lt;= 4,3% (ζ &gt;= 0,707) dan t_s(2%) &lt;= 2 s (σ &gt;= 2) → ω_n &gt;= 2/0,707 ≈ 2,83 rad/s. Latihan: bila target t_s diperketat menjadi 1 s, berapa σ minimum yang dibutuhkan? Jawab: σ &gt;= 4 / 1 = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10C: pemetaan analitik orde-2 dominan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal langsung perancangan kompensator dan pole placement di buku selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah energi aktuator sanggup menggerakkan pole sangat jauh ke kiri bidang-s. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi geometris jarak pole pada bidang kompleks-s</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara visual hubungan antara jari-jari vektor, bagian real, bagian imajiner, dan sudut cos(θ) = ζ. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10D, pembaca dapat membaca performa sistem hanya dengan melihat posisi sepasang tanda × pada grafik pole-zero.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak dari titik asal (0,0) = frekuensi alami ω_n.</li>
    <li>Jarak horizontal ke sumbu imajiner = σ = ζω_n (pengendali settling time).</li>
    <li>Jarak vertikal ke sumbu real = ω_d (frekuensi osilasi).</li>
    <li>Cosinus sudut terhadap sumbu real negatif = rasio redaman ζ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Damping angle (θ): sudut antara sumbu real negatif dan garis ke pole kompleks; ζ = cos(θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur σ dan ω_d dari grafik. 2. Hitung ω_n = √(σ² + ω_d²) dan ζ = σ / ω_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sepasang pole di −4 ± j3 memiliki jarak ω_n = √(16+9) = 5 dan ζ = 4/5 = 0,8 (redaman sangat nyaman, %OS ≈ 1,5%). Latihan: pole mana yang lebih cepat meluruh: −1 ± j5 atau −4 ± j1? Jawab: −4 ± j1 (karena σ = 4 &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10D: geometri pole orde-2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi aproksimasi pole dominan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pole yang lebih jauh dari titik asal selalu lebih cepat meluruh padahal jarak ke sumbu imajiner (σ) yang menentukan. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas parameter terhadap variasi fisik (massa/gesekan berubah)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan beban massa ±20% menggeser ω_n dan ζ sistem mekanik. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10E, pembaca dapat mengevaluasi kekokohan model orde-2 terhadap ketidakpastian beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada massa–pegas–peredam: ω_n = √(k/m) dan ζ = b / (2√(km)).</li>
    <li>Bila massa m naik 4×, ω_n turun ½× dan ζ ikut turun ½× (respons makin lambat SEKALIGUS lebih berosilasi!).</li>
    <li>Pentingnya memverifikasi performa di beban minimum dan maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter uncertainty: perubahan nilai fisik komponen akibat variasi beban, suhu, atau keausan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan nilai m_min dan m_max ke rumus ω_n dan ζ. 2. Periksa %OS dan t_s pada kedua ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lift barang saat kosong vs penuh memiliki rasio massa besar sehingga ζ berubah signifikan jika tidak dikompensasi umpan balik. Latihan: jika kekakuan pegas k dinaikkan 4× (m, b tetap), bagaimana nasib ω_n dan ζ? Jawab: ω_n naik 2×, namun ζ turun ½×.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10E: analisis sensitivitas orde-2 dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; mengantar ke sistem orde tinggi &amp; reduksi orde di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pengendali hanya untuk satu nilai beban nominal tanpa mengecek kondisi kosong/penuh. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Sistem Orde Tinggi, Pole Dominan, dan Efek Zero</h2></summary>
<p><strong>Catatan:</strong> Bab 11 menjembatani sistem orde-3/4 nyata kembali ke intuisi orde-1/2 melalui konsep pole dominan dan analisis gangguan dari tambahan zero.</p>
  <details>
  <summary><h3>A. Aturan aproksimasi pole dominan (rasio 5× hingga 10×)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pole cepat jauh di kiri bidang-s meluruh begitu cepat sehingga respons didominasi oleh 1–2 pole paling dekat ke sumbu imajiner. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11A, pembaca dapat menyederhanakan G(s) orde-3 menjadi model orde-2 ekuivalen dengan mempertahankan penguatan DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika |Re(p_fast)| &gt;= 5 × |Re(p_dom)| (dan tidak ada zero dekat p_fast), pole cepat boleh diabaikan.</li>
    <li>WAJIB menjaga DC gain (G(0)) tetap sama saat membuang pole cepat: ganti (s + p_fast) dengan angka konstanta p_fast.</li>
    <li>Respons transien di awal t ≈ 0 sedikit berubah tetapi bentuk kurva keseluruhan tetap sangat akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dominant poles: sepasang pole terdekat ke sumbu imajiner yang mengontrol waktu peluruhan paling lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh pole berdasarkan |Re(p_i)|. 2. Jika p_fast &gt;= 5 × |σ_dom|, ganti faktor (s + p_fast) dengan nilai p_fast.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 200 / [(s + 20)(s² + 4s + 10)]. Karena 20 &gt;= 5 × 2 (=10), ganti (s + 20) dengan 20 ⇒ G_red(s) ≈ 10 / (s² + 4s + 10) (DC gain sama = 1,0!). Latihan: apakah boleh membuang pole di s = −4 saat pole dominan berada di −2 ± j3? Jawab: Tidak aman, karena rasionya hanya 2× (&lt; 5×).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11A: aproksimasi waktu-domain dasar; reduksi balanced truncation lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 10; menyambung ke efek zero di 11B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus faktor (s + 20) begitu saja tanpa membagi pembilang dengan 20 sehingga penguatan DC salah 20×. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh tambahan zero LHP terhadap lonjakan overshoot</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa menambah satu zero di paruh kiri dekat pole dominan mempercepat rise time sekaligus menaikkan overshoot. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11B, pembaca dapat menjelaskan efek aksi diferensial (PD) dari sudut pandang penambahan zero.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zero di s = −z menambah komponen turunan (1/z) × y_0'(t) pada respons step.</li>
    <li>Semakin dekat zero ke sumbu imajiner (z kecil), semakin besar lonjakan overshoot di atas prediksi rumus orde-2 murni.</li>
    <li>Bila z &gt;= 5 × |σ_dom|, pengaruh zero dapat diabaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero proximity ratio (α = z / |σ_dom|): pengukur seberapa kuat tambahan zero memengaruhi respons orde-2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan lokasi zero −z terhadap σ_dom. 2. Bila z dekat, gunakan simulasi komputer untuk membaca %OS aktual (bukan rumus 10B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem orde-2 murni dengan ζ = 0,707 punya %OS = 4,3%; jika ditambah zero sangat dekat di z = 0,5σ, overshoot bisa melonjak di atas 40%! Latihan: apa efek yang ditimbulkan oleh aksi pengendali PD (K_p + K_d s)? Jawab: menambah satu zero LHP yang mempercepat respons sekaligus berisiko menambah overshoot.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11B: analisis kualitatif/kuantitatif pengantar efek zero.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10B; dikontraskan dengan RHP zero di 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai tabel %OS orde-2 murni pada sistem yang memiliki zero sangat dekat dengan pole dominan. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>C. Zero paruh kanan (RHP zero) dan keterbatasan fundamental kendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem non-minimum phase (seperti pesawat naik/turun atau boiler) bergerak mundur dulu sebelum menuju setpoint. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat mengenali bahaya RHP zero dan mengetahui batas bandwidth maksimum pengendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RHP zero (s = +z) menimbulkan respons awal berlawanan arah (undershoot).</li>
    <li>Semakin lambat RHP zero (z kecil), semakin ketat batas atas kecepatan (bandwidth) kendali tertutup yang diizinkan.</li>
    <li>Tidak dapat dibatalkan oleh pole pengendali (dilarang mencoret RHP zero!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-minimum phase system: sistem yang memiliki satu atau lebih zero di paruh kanan bidang-s (Re(s) &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda koefisien polinomial pembilang. 2. Bila ada perubahan tanda, curigai RHP zero dan jaga target bandwidth ω_b &lt; z/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (1 − s) / [(s + 1)(s + 2)] memiliki RHP zero di s = +1 sehingga turun ke negatif dulu pada t awal. Latihan: bolehkah memaksa sistem ber-RHP zero di s = +1 bekerja super cepat pada ω_b = 10 rad/s? Jawab: Tidak, justru menyebabkan undershoot ekstrem dan ketidakstabilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11C: konsep batas fundamental; integrasi Bode berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali efek Padé 4D dan larangan pencoretan 7E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memperbesar gain proporsional pada sistem non-minimum phase saat melihat respons awalnya turun. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Tambahan pole lambat (efek lag) dan perlambatan settling time</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penambahan satu pole di dekat sumbu imajiner memperlambat t_s dan menaikkan redaman efektif. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11D, pembaca dapat membedakan efek visual tambahan pole vs tambahan zero pada respons step.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan pole memperlambat rise time dan cenderung menekan overshoot.</li>
    <li>Tambahan zero mempercepat rise time dan cenderung menaikkan overshoot.</li>
    <li>Keduanya melanggar keakuratan rumus sederhana orde-2 bila diletakkan dekat pole dominan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pole–zero trade-off: efek berlawanan arah antara penambahan dinamika lag (pole) dan lead (zero).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan posisi pole/zero ekstra terhadap σ_dom. 2. Simulasikan respons step gabungan bila berada dalam zona 5×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyisipkan filter low-pass lambat pada pembacaan sensor menambah pole dekat titik asal yang dapat memperburuk margin fasa dan memperlambat loop. Latihan: antara menambah pole lambat atau zero cepat, mana yang memperbesar %OS? Jawab: menambah zero LHP dekat pole dominan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11D: analisis kualitatif efek pole tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan dinamika orde tinggi sebelum galat tunak Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter sensor sangat lambat tanpa menyertakannya ke dalam model plant. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>E. Kapan wajib beralih dari hitungan tangan ke simulasi numerik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas praktis kapan analisis analitik berhenti efisien dan simulasi Python/MATLAB (control library) mengambil alih. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11E, pembaca dapat memutuskan secara rasional kombinasi intuisi analitik dan verifikasi komputasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde 1–2 murni: selesaikan analitik untuk membangun intuisi.</li>
    <li>Orde &gt;= 3 dengan beberapa zero/dead time: gunakan python-control/MATLAB/Octave untuk plot step dan pole-zero map.</li>
    <li>Selalu cocokkan hasil simulasi dengan perkiraan tangan (DC gain, arah awal, orde besar t_s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analytical–numerical balance: memakai hitungan tangan untuk kewarasan arah dan perangkat lunak untuk presisi numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek DC gain G(0) secara manual. 2. Plot step response di perangkat lunak. 3. Pastikan keduanya sepakat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung respons orde-4 dengan 2 zero cukup diverifikasi G(0) secara manual lalu diplot memakai scipy.signal.step(). Latihan: apa bahaya bila insinyur hanya mempercayai grafik komputer tanpa cek kewarasan DC gain manual? Jawab: salah ketik satu angka koefisien polinomial tidak akan pernah terdeteksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11E: pedoman praktik rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; mengantar ke galat keadaan tunak di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung pecahan parsial orde-5 dengan tangan sambil melewatkan simulasi numerik sederhana. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Galat Keadaan Tunak (Steady-State Error) dan Tipe Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mengajarkan klasifikasi Tipe Sistem (0, 1, 2) berdasarkan jumlah integrator murni di loop terbuka serta perhitungan konstanta galat K_p, K_v, dan K_a.</p>
  <details>
  <summary><h3>A. Definisi galat tunak e_ss dan hubungan dengan FVT</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus e_ss = lim_{s→0} [s R(s) / (1 + L(s))] untuk sistem umpan balik satuan (unity feedback). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12A, pembaca dapat menghitung galat tunak untuk sistem stabil menggunakan teorema nilai akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal galat: E(s) = R(s) − Y(s) = R(s) / [1 + L(s)].</li>
    <li>Dengan syarat sistem loop-tertutup STABIL: e_ss = lim_{s→0} s E(s).</li>
    <li>Bila loop-tertutup tidak stabil, perhitungan e_ss tak memiliki arti fisis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L(s) = G(s) H(s) (open-loop transfer function). e_ss: selisih sisa antara setpoint dan keluaran saat t → ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua pole loop-tertutup berada di kiri (stabil). 2. Evaluasi lim_{s→0} s R(s) / [1 + L(s)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 4/(s+2), H(s) = 1 (stabil, pole di −6), input unit step R(s) = 1/s ⇒ e_ss = 1 / [1 + 4/2] = 1/3 ≈ 0,333. Latihan: mengapa menaikkan penguatan 4 menjadi 18 mengecilkan galat tunak tersebut? Jawab: e_ss turun menjadi 1 / (1 + 9) = 0,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12A: umpan balik satuan (H(s) = 1); bila H != 1 gunakan perbandingan output terhadap input.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 7D (FVT); menjadi dasar tabel Tipe Sistem di 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung konstanta error sebelum memverifikasi bahwa loop-tertutupnya benar-benar stabil. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Tipe sistem (0, 1, 2) berdasarkan jumlah pole di titik asal</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan loop terbuka L(s) = K [∏(s+z)] / [s^N ∏(s+p)] menurut pangkat integrator N. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12B, pembaca dapat langsung menyebutkan tipe sistem dan kemampuan penolakan galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe 0 (N = 0, tanpa integrator): galat step berhingga, galat ramp ∞.</li>
    <li>Tipe 1 (N = 1, satu integrator 1/s): galat step = 0, galat ramp berhingga, galat parabola ∞.</li>
    <li>Tipe 2 (N = 2, dua integrator 1/s²): galat step = 0, galat ramp = 0, galat parabola berhingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>System Type (N): jumlah pole bebas di titik asal s = 0 pada fungsi alih loop terbuka L(s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan s^N keluar dari penyebut L(s). 2. Baca nilai N sebagai Tipe Sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor posisi Θ(s)/V(s) = K / [s(τs + 1)] adalah sistem Tipe 1 karena memiliki satu integrator murni (1/s) sehingga galat step posisi = 0! Latihan: berapa Tipe Sistem dari L(s) = 10(s+2) / [s²(s+5)]? Jawab: Tipe 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12B: sistem unity feedback SISO.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12A; dirangkum menjadi konstanta galat statis di 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Tipe Sistem sama dengan orde total polinomial penyebut. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Konstanta galat statis: K_p (posisi), K_v (kecepatan), dan K_a (percepatan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung angka kinerja pelacakan tunak secara cepat dari limit frekuensi nol loop terbuka. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat mengisi tabel K_p, K_v, K_a dan e_ss untuk tiga jenis sinyal uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>K_p = lim_{s→0} L(s) ⇒ e_ss(step) = 1 / (1 + K_p).</li>
    <li>K_v = lim_{s→0} s L(s) ⇒ e_ss(ramp) = 1 / K_v.</li>
    <li>K_a = lim_{s→0} s² L(s) ⇒ e_ss(parabola) = 1 / K_a.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K_p (position error constant), K_v (velocity error constant), K_a (acceleration error constant).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung K_p, K_v, K_a sesuai Tipe Sistem. 2. Gunakan rumus e_ss masing-masing (untuk input beramplitudo A, kalikan hasil dengan A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L(s) = 20 / [s(s + 4)] (Tipe 1): K_p = ∞ (e_ss step = 0), K_v = 20/4 = 5 (e_ss unit ramp = 1/5 = 0,2), K_a = 0 (e_ss parabola = ∞). Latihan: bila input ramp beramplitudo 3t, berapa e_ss? Jawab: 3 / 5 = 0,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12C: berlaku untuk unity feedback stabil.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12B; dipakai langsung merancang aksi integral di pengendali.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan konstanta galat dengan amplitudo input A saat inputnya bukan unit step/ramp. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Galat tunak akibat gangguan beban (disturbance rejection)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa lokasi integrator (sebelum vs sesudah titik masuk gangguan) menentukan apakah gangguan konstan berhasil ditolak menjadi nol. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12D, pembaca dapat membuktikan mengapa integrator harus berada di blok pengendali C(s) di depan plant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi alih dari gangguan D(s) ke keluaran Y(s) adalah P(s) / [1 + C(s) P(s)] (bila D masuk di input plant).</li>
    <li>Agar galat gangguan step = 0, suku integrator 1/s wajib ada di C(s), bukan hanya di P(s).</li>
    <li>Dasar lahirnya aksi Integral (I) dalam pengendali PI/PID.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Load disturbance: gaya atau beban luar tak terduga yang masuk di antara pengendali dan plant.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis Y/D dan E/D. 2. Ambil limit s → 0 untuk s × E_D(s) guna memeriksa apakah galat gangguan menjadi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pengendali hanya proporsional C = K_p dan plant motor memiliki beban torsi konstan D, tetap ada galat posisi sisa walaupun plant sendiri mengandung integrator 1/s! Latihan: di blok mana integrator wajib diletakkan agar gangguan torsi konstan dapat dihapus tuntas? Jawab: di blok pengendali C(s) (sebelum titik masuk gangguan).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12D: gangguan step konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis sensitivitas 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira plant Tipe 1 otomatis menolak gangguan beban konstan menjadi nol walau pengendali hanya proporsional. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Trade-off antara galat tunak kecil dan margin kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menambah penguatan besar atau banyak integrator untuk mengecilkan error dapat membuat sistem berosilasi atau tak stabil. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12E, pembaca mengenali keseimbangan klasik akurasi tunak vs respons transien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaikkan K_p mengecilkan e_ss tetapi mendorong pole kompleks ke wilayah osilasi atau melintasi sumbu imajiner.</li>
    <li>Menambahkan terlalu banyak integrator (Tipe 2/3) menyumbang lag fasa −180° hingga −270° yang sulit distabilkan.</li>
    <li>Kompensator lag atau PI menaikkan gain frekuensi rendah tanpa merusak fasa frekuensi tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Accuracy–stability trade-off: ketegangan mendasar antara memperbesar gain demi error nol dan menjaga kestabilan loop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Targetkan Tipe 1 (atau 1 integrator di C(s)) untuk sebagian besar aplikasi industri. 2. Gunakan uji kestabilan pada buku berikutnya sebelum menyetujui gain akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan K dari 2 ke 100 pada sistem orde-3 mengecilkan e_ss tetapi bisa memicu osilasi tak terbatas. Latihan: mengapa sistem Tipe 3 jarang dipakai di mesin industri umum? Jawab: karena sangat sulit dijaga stabil akibat sumbangan fasa −270° dari tiga integrator.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12E: prinsip konseptual perancangan; detail Bode/Nyquist berada di buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup domain Laplace (Bab 7–12); membuka domain ruang keadaan (Bab 13–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah dua–tiga integrator secara membabi buta hanya demi mencapai tabel e_ss serba nol. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Representasi Ruang Keadaan (State-Space)</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mengenalkan pemodelan modern domain waktu x' = A x + B u, y = C x + D u yang mampu menangani sistem MIMO, syarat awal tak-nol, dan sistem orde tinggi secara seragam.</p>
  <details>
  <summary><h3>A. Definisi state, vektor keadaan, dan empat matriks (A, B, C, D)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep state sebagai ringkasan minimum riwayat masa lalu yang cukup untuk menentukan masa depan sistem bersama input u(t). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13A, pembaca dapat mengubah ODE orde-n menjadi sistem n persamaan orde-1 berbentuk matriks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State biasanya dipilih dari variabel penyimpan energi (posisi, kecepatan, arus induktor, tegangan kapasitor).</li>
    <li>Persamaan keadaan: x'(t) = A x(t) + B u(t); persamaan keluaran: y(t) = C x(t) + D u(t).</li>
    <li>Keunggulan atas fungsi alih: mendukung banyak input/output (MIMO), syarat awal tak nol, dan analisis struktur internal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>State vector x ∈ R^n. A ∈ R^(n×n) (dinamika internal), B ∈ R^(n×m) (input), C ∈ R^(p×n) (output), D ∈ R^(p×m) (feedthrough).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih n variabel state fisik (x_1 = posisi, x_2 = kecepatan). 2. Turunkan tiap x_i'. 3. Susun koefisien ke matriks A, B, C, D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: m x'' + b x' + k x = F dengan x_1 = x, x_2 = x' menghasilkan: x_1' = x_2; x_2' = −(k/m)x_1 − (b/m)x_2 + (1/m)F. Jadi A = [[0, 1], [−k/m, −b/m]], B = [[0], [1/m]], C = [1, 0], D = [0]. Latihan: bila keluaran yang diukur adalah kecepatan (bukan posisi), apa isi matriks C? Jawab: C = [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13A: sistem LTI waktu kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka domain ruang keadaan setelah domain Laplace Bab 7–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih variabel state yang tidak independen sehingga matriks menjadi singular/berlebihan. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Ketidakunikan representasi ruang keadaan (transformasi keserupaan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu fungsi alih memiliki tak hingga banyaknya pasangan matriks (A, B, C, D) yang setara. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13B, pembaca dapat menerapkan transformasi koordinat z = T x untuk mengubah basis ruang keadaan tanpa mengubah input–output.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk matriks T invertibel (n×n): A_new = T A T⁻¹, B_new = T B, C_new = C T⁻¹, D_new = D.</li>
    <li>Nilai eigen (pole) dan fungsi alih G(s) TIDAK berubah oleh transformasi keserupaan.</li>
    <li>Memungkinkan pemilihan basis paling rapi (bentuk kanonik atau fisik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Similarity transformation: perubahan koordinat linier z = T x dengan det(T) != 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih matriks T invertibel. 2. Hitung T⁻¹. 3. Substitusikan ke rumus A_new, B_new, C_new.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menukar urutan state x_1 ↔ x_2 memakai matriks T = [[0, 1], [1, 0]] hanya membalik posisi baris/kolom tanpa mengubah pole sedikit pun. Latihan: apakah fungsi alih G(s) berubah bila state diubah satuan dari meter ke sentimeter? Jawab: tidak mengubah pole; hanya penskalaan matriks B dan C agar keluaran tetap konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13B: transformasi linear konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13A; mendasari bentuk kanonik di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka perbedaan angka di matriks A antara dua buku berarti salah satu modelnya keliru. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>C. Matriks transisi keadaan e^(At) dan solusi waktu domain</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi umum x(t) = e^(At) x(0) + ∫_0^t e^(A(t−τ)) B u(τ) dτ sebagai generalisasi orde-n dari solusi skalar e^(at). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat menghitung respons bebas sistem diagonal 2×2 memakai eksponensial matriks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku pertama e^(At) x(0) = respons keadaan nol-input (ZIR) akibat kondisi awal.</li>
    <li>Suku kedua = respons nol-keadaan (ZSR) akibat masukan u(t).</li>
    <li>Sifat penting: Φ(t) = e^(At) = L⁻¹[(sI − A)⁻¹].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>State transition matrix Φ(t) = e^(At): matriks n×n yang memetakan kondisi awal x(0) ke kondisi x(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk (sI − A). 2. Cari inversnya. 3. Ambil invers Laplace tiap elemen untuk mendapatkan Φ(t) = e^(At).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk matriks diagonal A = diag(−1, −3), e^(At) = diag(e^(−t), e^(−3t)). Jika x(0) = [2, 1]^T, maka x(t) = [2e^(−t), e^(−3t)]^T. Latihan: berapa nilai Φ(0) untuk matriks A sembarang? Jawab: matriks identitas I.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13C: matriks A diagonal/2×2 sederhana; orde tinggi dihitung numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13A; menyambung ke nilai eigen di 13D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira eksponensial matriks A dihitung cukup dengan mengambil e^(a_ij) pada tiap elemen matriks (hanya benar bila A diagonal!). (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Nilai eigen (eigenvalues) matriks A dan kestabilan internal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa nilai eigen matriks A adalah tepat pole-pole sistem yang menentukan kestabilan asimtotik. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13D, pembaca dapat menghitung det(sI − A) = 0 dan menilai kestabilan sistem dari bagian real seluruh nilai eigen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: det(sI − A) = 0.</li>
    <li>Stabil asimtotik: seluruh nilai eigen λ_i memenuhi Re(λ_i) &lt; 0.</li>
    <li>Vektor eigen v_i menggambarkan arah/pola gerak tiap mode alami di ruang keadaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eigenvalue (λ): akar skalar dari det(λI − A) = 0. Diagonalitas: sifat A yang memiliki n vektor eigen bebas linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis sI − A. 2. Hitung determinannya. 3. Cari akar-akar λ dan periksa tanda Re(λ_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = [[0, 1], [−4, −5]] ⇒ det([[s, −1], [4, s+5]]) = s² + 5s + 4 = (s+1)(s+4) = 0 ⇒ λ = −1, −4 (keduanya &lt; 0 → stabil asimtotik!). Latihan: apakah sistem stabil bila nilai eigennya adalah −2 dan +1? Jawab: Tidak stabil (ada pole di +1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13D: sistem LTI waktu kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kestabilan Bab 7B dengan aljabar linier ruang keadaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai eigen positif saat melihat salah satu keluaran y(t) tampak tenang. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan MIMO sederhana (2 input, 2 output)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan nyata ruang keadaan pada sistem multivariabel di mana fungsi alih tunggal tak lagi praktis. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13E, pembaca dapat menentukan ukuran keempat matriks A, B, C, D untuk sistem multi-motor/multi-tangki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sistem n state, m input, p output: A (n×n), B (n×m), C (p×n), D (p×m).</li>
    <li>Matriks fungsi alih menjadi G(s) berukuran p × m.</li>
    <li>Memudahkan analisis interaksi silang antar-kanal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MIMO (Multiple-Input Multiple-Output): sistem dengan lebih dari satu masukan dan/atau keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah state fisik n, input m, output p. 2. Verifikasi dimensi keempat matriks sesuai aturan perkalian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tangki terkopel dengan 2 pompa masuk (m=2) dan 2 sensor level (p=2) memiliki 2 state (n=2) ⇒ A (2×2), B (2×2), C (2×2), D (2×2). Latihan: bila sistem memiliki 4 state, 2 input, dan 1 output, berapa ukuran B dan C? Jawab: B berukuran 4×2, C berukuran 1×4.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13E: pengenalan struktur matriks MIMO; dekopel multivariabel lanjut di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; mengantar ke konversi TF↔SS di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara dimensi matriks B (n×m) dan C (p×n). (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Konversi Fungsi Alih ke Ruang Keadaan dan Sebaliknya</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mengajarkan prosedur mekanis bolak-balik antara G(s) dan (A, B, C, D) termasuk bentuk kanonik terkendali, teramati, dan diagonal.</p>
  <details>
  <summary><h3>A. Dari ruang keadaan ke fungsi alih: G(s) = C(sI − A)⁻¹B + D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jembatan tunggal dari model matriks (A, B, C, D) kembali ke bentuk rasio polinomial G(s). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14A, pembaca dapat menghitung G(s) untuk sistem 2×2 memakai invers matriks adjugate/determinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah Laplace dari x' = Ax + Bu (syarat awal 0): sX(s) = A X(s) + B U(s) ⇒ X(s) = (sI − A)⁻¹ B U(s).</li>
    <li>Substitusi ke Y(s) = C X(s) + D U(s) menghasilkan G(s) = C (sI − A)⁻¹ B + D.</li>
    <li>Untuk sistem strictly proper, D = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolvent matrix: (sI − A)⁻¹ = adj(sI − A) / det(sI − A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk (sI − A). 2. Hitung determinan dan invers 2×2. 3. Kalikan kiri dengan C dan kanan dengan B, lalu tambah D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A=[[0,1],[−2,−3]], B=[[0],[1]], C=[1,0], D=0 → det=s²+3s+2, elemen (1,2) dari (sI−A)⁻¹ = 1/(s²+3s+2) → G(s) = 1/(s²+3s+2). Latihan: jika C = [1, 4], berapa pembilang G(s) sistem tersebut? Jawab: (4s + 1)/(s² + 3s + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14A: perhitungan tangan untuk n = 2–3.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 13; diikuti konversi arah sebaliknya di 14B–14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan perkalian matriks menjadi B (sI−A)⁻¹ C (tidak terdefinisi secara dimensi!). (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk kanonik terkendali (Controllable Canonical Form / CCF)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks (A, B, C, D) langsung dari koefisien polinomial G(s) = (b_{n-1}s^{n-1}+...+b_0) / (s^n + a_{n-1}s^{n-1}+...+a_0). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14B, pembaca dapat mengisi matriks companion A, vektor B = [0..0, 1]^T, dan C dari koefisien pembilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks A berbentuk companion: superdiagonal bernilai 1, baris terbawah memuat negatif koefisien penyebut (−a_0, −a_1, ..., −a_{n-1}).</li>
    <li>B = [0, 0, ..., 1]^T.</li>
    <li>C = [b_0, b_1, ..., b_{n-1}] (urutan naik!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CCF (Controllable Canonical Form): realisasi standar yang menjamin keterkendalian untuk penempatan pole.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi pembilang dan penyebut agar koefisien s^n bernilai 1 (monik). 2. Bila biproper (m = n), pisahkan D = b_n terlebih dahulu. 3. Isi A, B, C sesuai pola companion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (3s + 5) / (s² + 6s + 8) ⇒ A = [[0, 1], [−8, −6]], B = [[0], [1]], C = [5, 3], D = 0. Latihan: berapa baris terbawah A untuk penyebut s³ + 2s² + 5s + 7? Jawab: [−7, −5, −2].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14B: realisasi strictly proper / biproper SISO.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14A; dibandingkan dengan OCF di 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi seluruh suku dengan koefisien s^n sehingga penyebut belum monik sebelum mengisi baris A. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk kanonik teramati (Observable Canonical Form / OCF)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bentuk dual transpose dari CCF yang memudahkan perancangan pengamat keadaan (observer). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat membentuk OCF dengan men-transpose struktur companion CCF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A_OCF = A_CCF^T, B_OCF = C_CCF^T, C_OCF = B_CCF^T, D_OCF = D_CCF.</li>
    <li>Kolom paling kanan matriks A memuat koefisien negatif penyebut (−a_0, ..., −a_{n-1}).</li>
    <li>Menjamin pasangan (A, C) selalu observable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Duality: hubungan simetri matematis di mana properti observability dari (A, C) setara dengan controllability dari (A^T, C^T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun CCF terlebih dahulu. 2. Ambil transpose A, tukar dan transpose B dan C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk G(s) = (3s + 5)/(s² + 6s + 8): A_OCF = [[0, −8], [1, −6]], B_OCF = [[5], [3]], C_OCF = [0, 1], D = 0. Latihan: apakah fungsi alih C_OCF(sI−A_OCF)⁻¹B_OCF identik dengan CCF? Jawab: Ya, persis sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14C: realisasi SISO standar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dualitas 14B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan elemen koefisien saat menyalin pembilang ke vektor B_OCF. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk kanonik modal / diagonal untuk pole real berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mengubah G(s) pecahan parsial menjadi matriks A diagonal sehingga setiap mode sistem terpisah sempurna. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14D, pembaca dapat membaca laju peluruhan tiap state secara mandiri dari diagonal utama A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah G(s) = D + Σ r_i / (s − p_i).</li>
    <li>A = diag(p_1, p_2, ..., p_n); B = [1, 1, ..., 1]^T; C = [r_1, r_2, ..., r_n].</li>
    <li>Memperlihatkan langsung keterkendalian/keteramatan tiap mode (bila r_i = 0, mode i tak teramati).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modal form: realisasi diagonal di mana setiap persamaan state independen satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan ekspansi pecahan parsial G(s). 2. Letakkan pole p_i di diagonal A dan residu r_i di vektor C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = 3/(s+1) − 2/(s+5) ⇒ A = diag(−1, −5), B = [[1], [1]], C = [3, −2], D = 0. Latihan: apakah state z_1 dan z_2 saling bergantung dalam bentuk diagonal ini? Jawab: Tidak, keduanya sepenuhnya terdekopel.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14D: khusus pole real berbeda (pole kembar memakai blok Jordan).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pecahan parsial 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan matriks diagonal murni pada sistem dengan pole kembar (yang tak selalu dapat didiagonalkan). (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Menangani biproper G(s) (pembagian polinomial untuk matriks D)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengekstrak feedthrough D != 0 saat derajat pembilang sama dengan penyebut (m = n). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14E, pembaca dapat menyelesaikan konversi fungsi alih biproper seperti lead/lag compensator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika G(s) = (b_n s^n + ... + b_0) / (s^n + ... + a_0), maka D = b_n.</li>
    <li>Sisa strictly proper: G_sp(s) = G(s) − D = Σ (b_k − b_n a_k) s^k / A(s).</li>
    <li>Susun matriks (A, B, C) dari G_sp(s) dan simpan D = b_n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Direct feedthrough (D): jalur langsung yang meneruskan input u(t) ke output y(t) tanpa melewati integrator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi pembilang dengan penyebut untuk memperoleh konstanta D. 2. Konversi sisa strictly proper ke (A, B, C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (2s + 7) / (s + 3) = 2 + 1/(s + 3) ⇒ D = 2, A = [−3], B = [1], C = [1]. Latihan: berapa nilai D dan sisa strictly proper untuk G(s) = (s + 1)/(s + 4)? Jawab: D = 1; sisa = −3/(s + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14E: sistem proper SISO rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; menyiapkan analisis properti struktural di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku D atau salah mengurangkan b_n·a_k sehingga fungsi alih hasil konversi balik meleset. (Franklin dkk., 2019).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Keterkendalian, Keteramatan, dan Realisasi Minimal</h2></summary>
<p><strong>Catatan:</strong> Bab 15 memperkenalkan dua sifat struktural paling penting dari ruang keadaan (Kalman): apakah input bisa menggerakkan seluruh state, dan apakah output bisa mengungkap seluruh state.</p>
  <details>
  <summary><h3>A. Keterkendalian (Controllability) dan matriks Kalman M_c</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan uji rank matriks controllability untuk mengetahui apakah setiap state dapat diarahkan oleh input u(t). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15A, pembaca dapat menghitung matriks M_c = [B  AB  ...  A^(n-1)B] dan menguji rank-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem orde-n terkendali (controllable) jika dan hanya jika rank(M_c) = n (untuk 2×2: det(M_c) != 0).</li>
    <li>Bila tak terkendali, ada mode internal yang tak pernah dapat dipengaruhi oleh aktuator.</li>
    <li>Menjadi syarat mutlak penempatan pole (pole placement) penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Controllability matrix M_c = [B, AB, ..., A^(n-1)B] berukuran n × (nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung AB, A²B, ..., A^(n-1)B. 2. Susun berdampingan menjadi M_c. 3. Periksa apakah rank(M_c) = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = diag(−1, −2), B = [[1], [0]] ⇒ M_c = [[1, −1], [0, 0]] → rank = 1 &lt; 2 (TIDAK terkendali karena state ke-2 tak pernah tersentuh input!). Latihan: apakah sistem terkendali jika B = [[1], [1]] pada A = diag(−1, −2)? Jawab: det([[1, −1], [1, −2]]) = −1 != 0 → YA, terkendali penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15A: sistem LTI berdimensi hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 14; didampingi konsep dual observability di 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keterkendalian hanya dari fungsi alih G(s) setelah pencoretan pole–zero terjadi. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Keteramatan (Observability) dan matriks Kalman M_o</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan uji rank matriks observability untuk mengetahui apakah seluruh state awal x(0) dapat direkonstruksi hanya dari rekaman sensor y(t). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15B, pembaca dapat membentuk M_o = [C; CA; ...; CA^(n-1)] dan menguji rank-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem orde-n teramati (observable) jika dan hanya jika rank(M_o) = n.</li>
    <li>Bila tak teramati, ada mode tersembunyi yang tak terlihat pada sensor mana pun.</li>
    <li>Menjadi syarat mutlak perancangan pengamat keadaan (Luenberger observer / Kalman filter).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Observability matrix M_o = [C; CA; ...; CA^(n-1)] berukuran (np) × n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung CA, CA², ..., CA^(n-1). 2. Tumpuk vertikal menjadi M_o. 3. Periksa apakah rank(M_o) = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem massa–pegas–peredam dengan C = [1, 0] (hanya sensor posisi) tetap observable karena kecepatan dapat diturunkan dari laju perubahan posisi! Namun bila C = [0, 1] (hanya sensor kecepatan) dengan pegas k = 0, posisi absolut tidak observable. Latihan: uji M_o untuk A=[[0,1],[0,−2]], C=[0,1]! Jawab: CA=[0,−2] → det([[0,1],[0,−2]])=0 → TIDAK observable (posisi hilang!).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15B: uji struktural ideal tanpa noise pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Dualitas langsung dari 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu sensor selalu gagal mengamati sistem orde-2 padahal sensor posisi pada m–b–k sangat teramati. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Realisasi minimal dan hubungannya dengan pole–zero cancellation</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fungsi alih SISO yang tidak memiliki faktor bersama bersifat minimal (sekaligus controllable dan observable). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat memahami kaitan erat antara pencoretan pole–zero (Bab 7E) dan hilangnya rank M_c / M_o.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Gilbert/Kalman: realisasi (A, B, C, D) bersifat minimal jika dan hanya jika controllable DAN observable.</li>
    <li>Jumlah state minimal sama dengan derajat penyebut G(s) setelah seluruh faktor bersama dicoret.</li>
    <li>Jika ada pole–zero cancellation di model 2-state, salah satu dari M_c atau M_o pasti kehilangan rank.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimal realization: model ruang keadaan berdimensi terkecil n yang menghasilkan fungsi alih input–output sama persis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa faktor bersama pada pembilang dan penyebut G(s). 2. Verifikasi rank(M_c) = n dan rank(M_o) = n pada model ruang keadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(s) = (s+2)/[(s+2)(s+5)] = 1/(s+5) memiliki realisasi minimal orde-1 (bukan orde-2). Latihan: bila sebuah sistem orde-3 memiliki rank(M_c)=3 tetapi rank(M_o)=2, apakah realisasi itu minimal? Jawab: Tidak, ada 1 mode yang tak teramati.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15C: teorema struktural pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 7E dan 15A–15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dimensi state selalu sama dengan ukuran matriks terbesar tanpa memeriksa minimalitas. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>D. Stabilizability dan detectability untuk sistem nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan syarat lebih longgar daripada controllability/observability penuh: cukup seluruh mode tak stabil saja yang terkendali dan teramati. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15D, pembaca memahami bahwa mode stabil tersembunyi (di paruh kiri) sering dapat ditoleransi dalam praktik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilizable: semua mode tak stabil (Re(λ) &gt;= 0) bersifat controllable.</li>
    <li>Detectable: semua mode tak stabil (Re(λ) &gt;= 0) bersifat observable.</li>
    <li>Menjadi dasar teoretis pengendali optimal LQR dan Kalman filter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Detectable: mode internal yang tak terlihat sensor semuanya meluruh sendiri menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi mode yang hilang rank. 2. Periksa tanda bagian real nilai eigennya. 3. Bila Re(λ) &lt; 0, sistem masih stabilizable/detectable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu motor yang pelan-pelan meluruh stabil meski tak diukur sensor masih membuat sistem detectable. Latihan: apakah sistem dengan mode tak teramati di λ = +2 bersifat detectable? Jawab: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15D: pengantar konseptual; desain LQR berada di buku kendali optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas 15A–15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak seluruh model sensor hanya karena satu mode pasif stabil sangat kecil tak teramati. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Dekomposisi konseptual Kalman menjadi empat subsistem</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran visual bagaimana ruang keadaan umum terbagi menjadi 4 kuadran menurut kombinasi (C/NC) dan (O/NO). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15E, pembaca memahami bahwa hanya kuadran controllable &amp; observable yang muncul dalam fungsi alih G(s).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran 1: Controllable &amp; Observable (tercermin penuh pada G(s)).</li>
    <li>Kuadran 2: Controllable, Unobservable.</li>
    <li>Kuadran 3: Uncontrollable, Observable.</li>
    <li>Kuadran 4: Uncontrollable &amp; Unobservable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalman decomposition: pemisahan struktural ruang keadaan ke empat subruang berdasarkan keterkaitan ke input dan output.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan intuisi kuadran saat membandingkan model matriks penuh dengan fungsi alih terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua buah pegas-massa simetris yang digerakkan gaya tengah simetris bisa memiliki mode antisimetris yang masuk kuadran tak terkendali. Latihan: kuadran mana saja yang muncul pada fungsi alih input–output G(s)? Jawab: hanya Kuadran 1 (controllable &amp; observable).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15E: pemahaman struktural tingkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; mengantar ke studi kasus terpadu di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi alih G(s) mampu menampilkan mode pada Kuadran 2, 3, dan 4. (Ogata, 2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Pemodelan Motor DC &amp; Pendulum Terbalik</h2></summary>
<p><strong>Catatan:</strong> Bab 16 merangkum keseluruhan Buku 70 melalui dua contoh ikonik mekatronika: validasi silang TF vs SS pada motor DC dan linearisasi pendulum terbalik.</p>
  <details>
  <summary><h3>A. Model ruang keadaan lengkap motor DC (posisi &amp; kecepatan)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan persamaan listrik dan mekanik Bab 3C menjadi sistem orde-3 [θ, ω, i_a]^T. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16A, pembaca dapat menurunkan matriks A (3×3), B (3×1), dan C (1×3) untuk motor DC lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State: x_1 = θ, x_2 = ω, x_3 = i_a; input u = V_a; output y = θ.</li>
    <li>x_1' = x_2; x_2' = −(b/J)x_2 + (K_t/J)x_3; x_3' = −(K_e/L)x_2 − (R/L)x_3 + (1/L)u.</li>
    <li>Verifikasi bahwa C(sI−A)⁻¹B menghasilkan fungsi alih identik dengan Bab 3C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-domain state model: penggabungan state mekanik (θ, ω) dan elektrik (i_a) dalam satu vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 3 persamaan orde-1. 2. Susun ke matriks A, B, C, D. 3. Periksa semua satuan baris demi baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan J=0,01, b=0,1, K_t=K_e=0,01, R=1, L=0,5 → A=[[0,1,0],[0,−10,1],[0,−0,02,−2]], B=[[0],[0],[2]], C=[1,0,0]. Latihan: berapa orde sistem bila hanya mengendalikan kecepatan ω (mengabaikan θ)? Jawab: orde 2 (state ω dan i_a).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16A: motor DC linear ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, 3, dan 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku back-EMF (−K_e/L) pada baris arus sehingga model kehilangan kopel listrik–mekanik. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>B. Uji nilai eigen, controllability, dan observability motor DC</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi sifat struktural model motor DC 16A sebelum diserahkan ke perancangan pengendali. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16B, pembaca dapat menilai kestabilan terbuka dan kelayakan sensor posisi pada motor DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen A: satu di λ = 0 (integrator posisi) dan dua di LHP (stabil).</li>
    <li>Dengan input tegangan V_a, seluruh 3 state controllable.</li>
    <li>Dengan sensor encoder posisi θ (C=[1,0,0]), ketiga state tetap observable!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Structural verification: pembuktian rank M_c = 3 dan rank M_o = 3 sebelum mendesain kontroler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung det(sI − A) = 0. 2. Cek rank M_c dan M_o. 3. Konfirmasi bahwa satu sensor encoder cukup untuk membangun pengamat arus &amp; kecepatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada motor 16A, penyebut s(s² + 12s + 20,02) memiliki pole di 0, −2,002, dan −9,998 (kestabilan marjinal karena pole di 0 untuk posisi). Latihan: jika hanya ada sensor kecepatan (C=[0,1,0]), state mana yang kehilangan observability? Jawab: state posisi θ (x_1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16B: verifikasi analitik/numerik model ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16A; dilanjutkan studi kasus non-linear di 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang observer posisi hanya dengan memasang sensor tachometer kecepatan. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Pendulum terbalik di atas kereta (cart–pole): ODE &amp; linearisasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sistem non-linear tak stabil diringkas menjadi model LTI lokal 4-state di sekitar θ = 0 (posisi tegak atas). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat menafsirkan arti fisis nilai eigen positif pada pendulum terbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>State: [p, p', θ, θ']^T (posisi kereta, kecepatan, sudut tegak, kecepatan sudut).</li>
    <li>Linearisasi sudut kecil (sin θ ≈ θ, cos θ ≈ 1, θ'² ≈ 0) menghasilkan persamaan matriks A (4×4) dan B (4×1).</li>
    <li>Mengandung tepat satu nilai eigen positif (pole RHP) → tidak stabil secara alami tanpa umpan balik!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cart–pole benchmark: sistem uji klasik kendali modern untuk stabilisasi sistem tak stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan Lagrange/Newton. 2. Terapkan aproksimasi sudut kecil di titik atas. 3. Cari nilai eigen untuk melihat pole tak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada batang sepanjang 1 m, laju jatuh tak stabil ditentukan oleh √(g/L) ≈ √9,81 ≈ 3,13 rad/s (pole di +3,13 → sudut berlipat ganda tiap ~0,22 detik!). Latihan: mengapa sistem pendulum terbalik tetap bisa distabilkan dengan 1 gaya kereta u(t)? Jawab: karena matriks controllability M_c memiliki rank penuh 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16C: model sudut kecil terlinearisasi; ayunan naik (swing-up) non-linear di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 (linearisasi) dan Bab 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada suku gravitasi sehingga pendulum terbalik keliru tampak stabil. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang model dengan simulasi numerik Python/Octave</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur verifikasi membandingkan respons step fungsi alih G(s) vs ruang keadaan (A, B, C, D) pada kode numerik. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16D, pembaca dapat mendeteksi kesalahan ketik matriks atau tanda negatif dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan `scipy.signal` atau `python-control` (`tf2ss`, `ss2tf`, `step_response`).</li>
    <li>Plot respons kedua representasi di satu grafik: wajib saling berimpit 100%.</li>
    <li>Bandingkan dengan kurva eksperimen fisik sederhana untuk kalibrasi parameter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-representation check: pengujian konsistensi keluaran TF terhadap SS memakai input identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan simulasi step TF dan SS. 2. Hitung selisih maksimum |y_tf − y_ss| (harus mendekati nol numerik ~10⁻¹²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah verifikasi silang motor DC 16A, selisih maksimum antara kurva posisi TF dan SS adalah 2×10⁻¹⁵ → model 100% konsisten. Latihan: bila kedua grafik berbeda jauh, langkah pemeriksaan paling cepat apa yang harus dilakukan? Jawab: cek nilai DC gain dan lokasi pole/eigenvalue keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16D: validasi konsistensi matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan uji back-to-back Buku 68 Bab 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model matriks A, B, C, D hasil penurunan tangan di kode mikrokontroler tanpa verifikasi silang numerik. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran penting: kapan memilih domain Laplace vs ruang keadaan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan pemilihan alat pemodelan berdasarkan jenis sistem yang dihadapi insinyur. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16E, pembaca dapat memilih representasi paling efisien untuk proyek barunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan Fungsi Alih (Laplace): untuk sistem SISO, desain PID/Bode/root locus, dan intuisi frekuensi.</li>
    <li>Gunakan Ruang Keadaan (A, B, C, D): untuk sistem MIMO, syarat awal tak nol, simulasi numerik ODE, observer, dan LQR.</li>
    <li>Keduanya adalah dua bahasa berbeda untuk objek fisika yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representation choice: pemilihan sudut pandang domain-s atau domain-t sesuai tugas analisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jumlah I/O (SISO vs MIMO) dan kebutuhan alat desain pengendali. 2. Konversi bolak-balik seperlunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oven suhu 1 pemanas 1 sensor sangat nyaman dengan FOPDT G(s); drone quadcopter 4 rotor 6 derajat kebebasan wajib memakai ruang keadaan. Latihan: metode mana yang secara alami menangani kondisi awal x(0) != 0 dengan paling bersih? Jawab: ruang keadaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16E: sintesis studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; membuka tinjauan sejarah &amp; salah tafsir di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan aljabar diagram blok SISO raksasa pada robot 6-DOF. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Sejarah dan Salah Tafsir Umum dalam Pemodelan Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab 17 meninjau evolusi dari kendali klasik (domain frekuensi) ke kendali modern (ruang keadaan Kalman) serta membongkar lima kesalahan berpikir umum.</p>
  <details>
  <summary><h3>A. Dari era klasik (Nyquist, Bode, Evans) ke era modern (Kalman, 1960)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks sejarah mengapa buku kendali selalu mengajarkan dua paradigma (Laplace dan ruang keadaan). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17A, pembaca memahami kekuatan historis masing-masing pendekatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1930–1950an: kendali klasik lahir dari kebutuhan penguat telekomunikasi dan radar (fokus domain frekuensi SISO).</li>
    <li>1960an: perlombaan antariksa (Apollo) menuntut pengendalian wahana MIMO di domain waktu → lahir teori ruang keadaan Kalman.</li>
    <li>1980an–kini: penggabungan keduanya (robust control, H∞, dan MPC).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Classical vs modern control: pergeseran dari analisis input–output domain-s ke deskripsi state internal domain-t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuasai kedua bahasa agar mampu membaca seluruh literatur teknik mesin dan robotika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panduan orbit Apollo menggunakan ruang keadaan dan filter Kalman untuk menggabungkan data giroskop dan optik. Latihan: siapa tokoh utama di balik formalisasi keterkendalian dan keteramatan tahun 1960? Jawab: Rudolf E. Kálmán.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17A: tinjauan sejarah ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan isi Buku 70 dalam konteks keilmuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap salah satu metode (Laplace atau ruang keadaan) sudah 'kuno dan tak berguna'. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Mitos 1: 'Orde tinggi berarti model jauh lebih bagus'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya overfitting parameter dan mengapa model sederhana yang tepat sasaran sering menang. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17B, pembaca dapat mengidentifikasi parameter fisik minor yang sebaiknya diabaikan pada model awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model terlalu rumit memiliki banyak parameter tak pasti yang sulit dikalibrasi.</li>
    <li>Selalu mulai dari orde 1 atau 2 (dominan) dan hanya naikkan orde bila data eksperimen jelas menyimpang.</li>
    <li>Prinsip: 'semua model salah, tetapi sebagian berguna'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parsimonious modeling: memilih kompleksitas model terendah yang memenuhi tujuan desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan konstanta waktu cepat vs lambat (rasio &gt;= 10×). 2. Sederhanakan dinamika parasitik di luar bandwidth kendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambahkan efek elastisitas mikroskopis poros motor 5 kHz ke dalam model kontrol posisi meja 2 Hz hanya memperumit perhitungan tanpa manfaat. Latihan: kapan konstanta waktu cepat memang wajib dimasukkan? Jawab: bila frekuensi kerjanya mendekati bandwidth kendali yang diinginkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17B: filosofi pemodelan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1A dan 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar kompleksitas persamaan hanya agar terlihat canggih secara akademis. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Mitos 2: 'Fungsi alih tetap sah bila syarat awal tak nol'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah mencampur respons keadaan nol-input dengan fungsi alih G(s) = Y(s)/U(s). (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat memisahkan solusi lengkap menjadi ZIR (syarat awal) + ZSR (input).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi baku G(s) = Y(s)/U(s) WAJIB mengasumsikan seluruh syarat awal bernilai nol.</li>
    <li>Jika syarat awal tak nol, selesaikan langsung memakai Laplace penuh (Bab 7A) atau ruang keadaan (Bab 13C).</li>
    <li>Pada sistem stabil, efek syarat awal akhirnya meluruh ke nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ZIR (Zero-Input Response) vs ZSR (Zero-State Response).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ZIR dari x(0) dengan u(t) = 0. 2. Hitung ZSR dari G(s)U(s) dengan x(0) = 0. 3. Jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitor bermuatan awal 5 V menghasilkan respons pelepasan muatan meski tegangan input 0 V (ZIR). Latihan: apakah rasio Y(s)/U(s) masih menghasilkan G(s) yang sama bila x(0) = 5? Jawab: Tidak, muncul suku tambahan x(0) pada pembilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17C: klarifikasi definisi matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 1D dan 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan syarat awal tak nol ke dalam fungsi alih blok. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Mitos 3: 'Pencoretan pole–zero selalu menyederhanakan sistem'</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali risiko internal instability saat faktor bersama berada di paruh kanan bidang-s. (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17D, pembaca dapat segera membedakan penyederhanaan model aman dari bahaya mode tak stabil tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam praktik, tak pernah ada dua nilai pole dan zero yang benar-benar identik 100%.</li>
    <li>Selalu cek kestabilan internal seluruh state sebelum menyetujui penyederhanaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hidden unstable mode: mode tak stabil yang tak terlihat dari keluaran y(t) akibat pencoretan pole–zero.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tanda bagian real setiap faktor yang dicoret. 2. Larang pencoretan bila Re(s) &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencoba membatalkan pole +3 pada G(s)=1/(s−3) menghasilkan sinyal kontrol yang membengkak menuju tak hingga. Latihan: mengapa mode tak stabil tetap meledak meski tak tampak di fungsi alih? Jawab: gangguan awal kecil memicu e^(+3t) di state internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17D: ringkasan kewaspadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 7E dan 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui desain kompensator otomatis yang asal mencoret pole plant. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>E. Mitos 4: 'Model linear yang lulus simulasi pasti bekerja sama di mesin asli'</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti celah antara dunia linear ideal dan dunia fisik (noise, delay, saturasi, gesekan kering). (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17E, pembaca tahu daftar pemeriksaan fisik sebelum memasang hasil pemodelan ke aktuator nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa efek dead time (sensor/komunikasi), saturasi aktuator, kuantisasi ADC, dan variasi beban.</li>
    <li>Lakukan uji tangga kecil di mesin nyata untuk mengkalibrasi ulang parameter (model validation).</li>
    <li>Jadikan simulasi sebagai penyaring awal, bukan pengganti uji fisik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model–reality gap: perbedaan perilaku antara prediksi model matematis dan sistem fisik nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kurva simulasi vs rekaman data uji nyata. 2. Perbarui parameter K, τ, ζ atau tambahkan delay/saturasi hingga cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model motor DC ideal memprediksi motor berputar pada 0,1 V, padahal motor asli baru mulai bergerak pada 0,8 V akibat gesekan statis. Latihan: sebutkan 2 non-linearitas keras yang paling sering menimbulkan selisih antara simulasi dan mesin nyata! Jawab: saturasi aktuator dan dead-zone/gesekan statis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17E: etika validasi rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; mengantar ke sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan perangkat keras atau sensor ketika hasil mesin berbeda dari simulasi ideal yang mengabaikan saturasi. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Pemodelan dan Jembatan ke Buku Kendali Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menyatukan seluruh alur pemodelan Buku 70 menjadi satu prosedur praktis dan memetakan arah belajar ke analisis kestabilan, PID, frekuensi, dan kendali modern.</p>
  <details>
  <summary><h3>A. Resep kerja 6 langkah memodelkan sistem fisik apa pun</h3></summary>
  <p><strong>Catatan:</strong> Merangkum urutan lengkap dari gambar skema fisik sampai model TF/SS tervalidasi. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18A, pembaca dapat memodelkan plant baru secara mandiri dengan alur sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Tentukan batas sistem, input u, output y, dan satuan SI.</li>
    <li>2. Tulis hukum kekekalan fisika (Newton/Kirchhoff/massa/energi).</li>
    <li>3. Tentukan titik setimbang dan linearisasi bila non-linear.</li>
    <li>4. Ubah ke G(s) atau (A, B, C, D) dan cek properness.</li>
    <li>5. Hitung pole/eigenvalue, parameter orde-1/2, serta controllability/observability.</li>
    <li>6. Validasi silang numerik dan kalibrasi terhadap uji step nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Six-step modeling workflow: prosedur standar terulang dari skema fisik hingga model terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ikuti keenam langkah berurutan. 2. Catat seluruh asumsi penyederhanaan di samping persamaan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemodelan lengan robot 1-sendi mengikuti 6 langkah ini dan menghasilkan model tervalidasi siap masuk ke perancangan PID. Latihan: langkah mana yang paling sering terlupakan saat terburu-buru? Jawab: langkah 6 (validasi terhadap data uji nyata) dan pencatatan asumsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18A: sintesis buku.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke langkah menebak angka koefisien G(s) tanpa menurunkan hukum fisika dasar. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>B. Menjembatani model kontinu ke implementasi diskrit mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran singkat mengapa model domain-s kontinu ini kelak didiskritisasi (Tustin/ZOH) untuk berjalan di firmware (Buku 63–64). (Franklin dkk., 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18B, pembaca memahami hubungan antara konstanta waktu τ, frekuensi alami ω_n, dan periode sampling T_s.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk menjaga perilaku mendekati kontinu, pilih f_s &gt;= 10–20 × bandwidth sistem.</li>
    <li>Transformasi Tustin (bilinear) dan Zero-Order Hold (ZOH) memetakan pole-s ke bidang-z.</li>
    <li>Periode sampling tetap (deterministik!) dijamin oleh disiplin interupsi/RTOS (Buku 63–64).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Discretization: konversi model kontinu domain-s/t ke persamaan beda domain-z/k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bandwidth ω_b dari model Buku 70. 2. Pilih T_s. 3. Pastikan CPU sanggup memenuhi deadline T_s (Buku 63).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan ω_b = 50 rad/s (~8 Hz) cocok dikendalikan pada f_s = 100–200 Hz (T_s = 5–10 ms). Latihan: mengapa model Buku 70 tetap dibutuhkan meski kode akhirnya berjalan digital di mikrokontroler? Jawab: karena fisika plant itu sendiri tetap bekerja secara kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18B: pengantar pendek diskritisasi; teori kendali digital penuh berada di buku khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumpun Teori Sistem Kendali kembali ke Sistem Tertanam (Buku 63–68).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih periode sampling sembarangan tanpa mengecek bandwidth model fisik. (Franklin dkk., 2019).</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan menuju analisis kestabilan (Routh, Root Locus, Bode, Nyquist)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana keluaran utama Buku 70 (G(s) dan lokasi pole/zero) langsung menjadi input buku kestabilan berikutnya. (Ogata, 2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca memiliki peta jalan jelas menuju perancangan kompensator domain frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial penyebut A(s) dipakai langsung pada uji kestabilan Routh–Hurwitz.</li>
    <li>Peta pole-zero (× dan ○) menjadi titik awal grafik Root Locus.</li>
    <li>Substitusi G(jω) membangun diagram Bode dan Nyquist untuk margin penguatan/fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Design pipeline: Pemodelan (Buku 70) → Analisis Kestabilan → Desain PID/Kompensator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan fungsi alih G(s) sudah diverifikasi DC gain dan letak pole-nya sebelum dibawa ke bab kestabilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model motor DC orde-2 dari Bab 16A langsung diumpankan ke kurva Root Locus untuk memilih penguatan proporsional optimal. Latihan: sifat mana dari G(s) yang menjadi input utama uji Routh–Hurwitz? Jawab: polinomial penyebut (persamaan karakteristik loop-tertutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18C: navigasi kurikulum lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 70 ke buku-buku lanjutan rumpun Teori Sistem Kendali.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari aturan Root Locus atau Bode secara mekanis tanpa memahami asal-usul fisis pole/zero plant. (Ogata, 2010).</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan menuju kendali modern (Pole Placement, Observer, LQR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana matriks (A, B, C, D) dan uji rank M_c / M_o membuka pintu ke kendali ruang keadaan modern. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18D, pembaca memahami prasyarat langsung untuk merancang umpan balik keadaan u = −K x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>rank(M_c) = n memungkinkan penempatan seluruh pole loop-tertutup ke lokasi mana pun.</li>
    <li>rank(M_o) = n memungkinkan membangun Luenberger observer untuk mengestimasi state yang tak diukur sensor.</li>
    <li>Integrasi optimalitas energi dan akurasi menghasilkan LQR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>State feedback: u = −K x (menggerakkan nilai eigen A − BK ke lokasi target yang stabil dan cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bawa model terverifikasi (A, B, C, D) beserta bukti rank M_c dan M_o dari Bab 15–16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pendulum terbalik 4-state dari Bab 16C langsung dapat distabilkan memakai kontroler LQR hanya dengan 1 gaya dorong kereta. Latihan: mengapa uji controllability wajib lulus sebelum menghitung matriks gain K pada pole placement? Jawab: karena bila tak terkendali, tidak semua pole bisa digeser oleh input.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18D: pratinjau materi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari matriks K tanpa memeriksa terlebih dahulu apakah pasangan (A, B) controllable. (Åström &amp; Murray, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Penutup: membangun intuisi fisik di balik setiap persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan tujuan akhir Buku 70: kemampuan membaca 'cerita fisik' di balik setiap pole, zero, konstanta waktu, dan nilai eigen. (Åström &amp; Murray, 2020).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18E, pembaca memiliki kematangan analitis untuk bergerak tenang antara skema fisik, domain Laplace, dan matriks ruang keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap angka dalam model mewakili sifat nyata: massa, pegas, redaman, resistansi, kapasitas panas.</li>
    <li>Angka yang tak masuk akal secara fisis hampir selalu menandakan kesalahan tanda atau satuan.</li>
    <li>Selamat melanjutkan estafet menuju buku analisis kestabilan dan perancangan pengendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Physical intuition: kemampuan memprediksi arah dan orde besar respons sistem bahkan sebelum perhitungan selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Biasakan menanyakan arti fisis tiap suku sebelum menyelesaikan aljabar panjang. 2. Selalu tutup pemodelan dengan validasi angka nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penutup: saat melihat fungsi alih G(s) = 4 / (s² + 2s + 4), pembaca langsung membaca DC gain = 1, ω_n = 2 rad/s, ζ = 0,5 (overshoot ≈ 16,3%, t_s ≈ 4 s) dalam hitungan detik. Latihan: tebak langsung DC gain dan rezim redaman dari G(s) = 18 / (s² + 6s + 9)! Jawab: DC gain = 2, ω_n = 3, ζ = 1,0 (critically damped).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18E: penutup Buku 70.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 70 secara utuh dan terintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan persamaan diferensial sebagai manipulasi simbol tanpa makna fisik. (Åström &amp; Murray, 2020).</p>
  </details>
</details>
<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Åström, K. J., &amp; Murray, R. M. (2020). Feedback Systems: An Introduction for Scientists and Engineers (v3.1.5). Princeton University Press. https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf</li>
  <li>Ogata, K. (2010). Modern Control Engineering (5th ed.). Prentice Hall / Pearson. https://www.pearson.com/en-us/subject-catalog/p/modern-control-engineering/P200000003521/9780137551064</li>
  <li>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). Feedback Control of Dynamic Systems (8th ed.). Pearson.</li>
</ul>
</details>
