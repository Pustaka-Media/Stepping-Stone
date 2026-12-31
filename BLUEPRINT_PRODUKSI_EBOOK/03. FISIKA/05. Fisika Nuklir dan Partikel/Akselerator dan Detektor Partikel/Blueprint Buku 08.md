<h1>Akselerator Plasma dan Laser-Plasma Wakefield</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip percepatan partikel berbasis plasma: frekuensi plasma dan batas wave-breaking, gaya ponderomotif, LWFA rezim bubble, beam-driven PWFA dan proton bunching (AWAKE), mekanisme injeksi, batas dephasing/deplesi/difraksi, beam loading, laser CPA, target plasma, diagnostik, sumber radiasi betatron, staging multi-tahap, serta prospek collider masa depan. Akselerator RF konvensional dibahas pada Buku 06.</p>

<details>
<summary><h2>Bab 1: Batas Akselerator RF Konvensional dan Lahirnya Plasma Wakefield</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan alasan fisika yang mendorong akselerasi plasma, prinsip dasar wakefield, dan batas pembahasan Buku 08 dibandingkan perlakuan akselerator RF konvensional di Buku 06.</p>
  <details>
  <summary><h3>A. Batas medan rusak permukaan logam (~100 MV/m) pada kaviti RF</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas medan listrik permukaan yang memicu emisi elektron, pemanasan lokal, dan kerusakan permukaan kaviti RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda potensial maksimum sepanjang celah tertentu dari nilai medan permukaan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Medan tinggi pada permukaan logam dapat memicu emisi elektron dan pelepasan listrik, sehingga membatasi gradien operasi kaviti RF. Nilai sekitar 100 MV/m adalah skala ilustratif, bukan batas universal karena batas aktual bergantung pada geometri, material, frekuensi, dan kondisi permukaan (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E ialah medan listrik dalam V/m; d ialah jarak dalam m; V ialah beda potensial dalam V; MV/m berarti 10^6 V/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>V = Ed. Langkah 1: ubah E ke V/m dan d ke m; langkah 2: kalikan E dengan d untuk memperoleh V.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E = 100 MV/m dan d = 1,00 cm = 0,0100 m, V = (100 × 10^6 V/m)(0,0100 m) = 1,00 × 10^6 V = 1,00 MV. Latihan: hitung V untuk E = 80,0 MV/m dan d = 5,00 mm (Jawaban: 400 kV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada motivasi batas medan permukaan dan tidak membahas desain, operasi, atau optimasi kaviti RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan alasan fisika yang dilanjutkan pada 1B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap 100 MV/m sebagai ambang kerusakan yang sama untuk semua kaviti dan kondisi permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Gagasan Tajima dan Dawson (1979) memakai gelombang plasma</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada usulan menggunakan gelombang plasma yang dibangkitkan laser untuk membentuk medan longitudinal pengakselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi hubungan antara penggerak, gelombang plasma, dan medan longitudinal yang mempercepat partikel.</p>
  <h4>Poin bahasan</h4><p>Tajima dan Dawson mengusulkan pemanfaatan gelombang plasma yang digerakkan laser sebagai struktur medan pengakselerasi, sehingga gradien tidak ditentukan langsung oleh ketahanan permukaan logam kaviti. Dalam gambaran dasar, elektron plasma berosilasi terhadap ion yang lebih berat dan membentuk medan longitudinal yang dapat dimanfaatkan partikel uji (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Wakefield ialah medan elektromagnetik plasma yang tertinggal di belakang penggerak; E_z ialah komponen medan longitudinal dalam V/m; laser ialah penggerak optik dalam skema yang diusulkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_p = √(n_e e²/(ε₀m_e)) dan λ_p = 2πc/ω_p. Langkah 1: masukkan kerapatan elektron n_e untuk memperoleh ω_p; langkah 2: hitung λ_p dari 2πc/ω_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e = 1,00 × 10^24 m^-3, ω_p ≈ 5,64 × 10^13 rad/s dan λ_p ≈ 33,4 μm. Latihan: jika n_e dinaikkan menjadi 4,00 × 10^24 m^-3, tentukan λ_p (Jawaban: sekitar 16,7 μm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas gagasan dan skala gelombang plasma, bukan rincian sistem laser atau kaviti RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 1A menjelaskan motivasi batas RF, sedangkan 1C menguraikan mengapa plasma tidak dibatasi breakdown permukaan logam dengan cara yang sama.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan frekuensi plasma dengan frekuensi laser tanpa menghitung skala masing-masing.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa plasma terionisasi tidak bisa mengalami breakdown listrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan breakdown permukaan padat dan pembentukan gelombang medan di medium plasma yang sudah terionisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa ketiadaan permukaan logam menghilangkan mekanisme breakdown permukaan yang membatasi kaviti RF, tanpa menyimpulkan bahwa plasma bebas dari semua batas.</p>
  <h4>Poin bahasan</h4><p>Dalam plasma yang telah terionisasi, tidak ada permukaan logam kaviti yang menjadi lokasi breakdown permukaan seperti pada struktur RF konvensional. Namun, amplitudo gelombang plasma tetap dibatasi oleh fenomena seperti wave breaking, gerak ion, dan ketidakstabilan, sehingga pernyataan bahwa plasma sama sekali tidak dapat mengalami batas atau kerusakan adalah keliru (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Breakdown permukaan ialah pelepasan listrik yang berawal pada permukaan material; wave breaking ialah kondisi gelombang plasma ketika elektron tidak lagi mengikuti fase gelombang secara teratur; n_e ialah kerapatan elektron dalam m^-3.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀ = m_ecω_p/e, dengan ω_p = √(n_ee²/(ε₀m_e)). Langkah 1: hitung ω_p dari n_e; langkah 2: substitusikan ω_p untuk memperoleh skala medan plasma E₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n_e = 1,00 × 10^23 m^-3, ω_p ≈ 1,78 × 10^13 rad/s dan E₀ ≈ 3,03 × 10^10 V/m = 30,3 GV/m. Latihan: jika n_e dinaikkan empat kali, tentukan E₀ (Jawaban: sekitar 60,6 GV/m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi klaim pada ketiadaan breakdown permukaan logam sebagai mekanisme pembatas yang sama dan tidak membahas detail kaviti RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B memperkenalkan gelombang plasma, sedangkan 1D membandingkan skala gradien plasma dengan gradien konvensional.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyimpulkan bahwa plasma tidak memiliki batas medan hanya karena tidak memiliki permukaan logam kaviti.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan gradien akselerasi GeV/m vs MeV/m konvensional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan orde besar gradien akselerasi plasma dan gradien akselerator konvensional sebagai motivasi, bukan jaminan kinerja perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio gradien dan panjang ideal untuk mencapai energi tertentu dengan asumsi gradien konstan.</p>
  <h4>Poin bahasan</h4><p>Gradien plasma dapat mencapai skala GeV/m pada kondisi tertentu, sedangkan contoh gradien konvensional berada pada skala puluhan MeV/m; angka aktual bergantung pada teknologi dan kondisi operasi. Perbandingan skala tidak otomatis menyatakan panjang perangkat eksperimen karena efisiensi, injeksi, dephasing, dan kendala transport turut menentukan (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>G ialah gradien akselerasi dalam eV/m; ΔW ialah perubahan energi dalam eV; L ialah panjang akselerasi dalam m; 1 GeV = 10^9 eV dan 1 MeV = 10^6 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔW = GL dan rasio R = G₁/G₂. Langkah 1: samakan satuan kedua gradien; langkah 2: bagi gradien untuk R atau bagi ΔW dengan G untuk memperoleh L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G₁ = 1,00 GeV/m = 1000 MeV/m dan G₂ = 20,0 MeV/m, R = 1000/20,0 = 50,0. Pada gradien ideal 1,00 GeV/m, kenaikan energi 1,00 GeV memerlukan L = 1,00 m; latihan: berapa panjang ideal untuk 2,00 GeV pada gradien yang sama (Jawaban: 2,00 m).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya menyajikan skala gradien dan tidak membahas rancangan atau perbandingan rinci akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menjelaskan dasar fisika batas medan, sedangkan 1E memperkenalkan dua cara membangkitkan wakefield.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap gradien puncak GeV/m selalu sama dengan gradien efektif sepanjang perangkat.</p>
  </details>
  <details>
  <summary><h3>E. Dua skema utama: Laser Wakefield (LWFA) dan Beam-Driven (PWFA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembeda penggerak wakefield, yaitu pulsa laser pada LWFA dan berkas partikel pada PWFA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan skema berdasarkan jenis penggerak dan menghitung panjang gelombang plasma dari kerapatan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada LWFA, pulsa laser intens membangkitkan wakefield dalam plasma; pada PWFA, berkas partikel berenergi tinggi menjadi penggerak wakefield. Skala panjang gelombang plasma bergantung pada kerapatan elektron melalui ω_p, sehingga kerapatan menentukan skala longitudinal karakteristik kedua skema (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>LWFA ialah laser wakefield acceleration; PWFA ialah plasma wakefield acceleration yang digerakkan berkas; n_e ialah kerapatan elektron dalam m^-3; λ_p ialah panjang gelombang plasma dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ_p = 2πc√(ε₀m_e/(n_ee²)). Langkah 1: substitusikan n_e dalam m^-3 dan konstanta SI; langkah 2: evaluasi akar dan kalikan dengan 2πc.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e = 1,00 × 10^24 m^-3, λ_p ≈ 3,34 × 10^-5 m = 33,4 μm. Latihan: untuk n_e = 2,00 × 10^24 m^-3, tentukan λ_p (Jawaban: sekitar 23,6 μm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membedakan penggerak dan skala plasma, bukan membahas teknologi laser atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D memberi konteks skala gradien, sedangkan 1F menetapkan batas pembagian materi buku.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut PWFA sebagai skema yang digerakkan laser, padahal penggeraknya ialah berkas partikel.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 08 terhadap Buku 06 (akselerator RF konvensional)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan materi agar Buku 08 membahas akselerasi plasma dan Buku 06 tetap menjadi rujukan akselerator RF konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan topik ke buku yang tepat berdasarkan medium akselerasi dan mekanisme pembangkit medan.</p>
  <h4>Poin bahasan</h4><p>Buku 08 membahas plasma sebagai medium akselerasi, pembentukan wakefield, serta skema LWFA dan PWFA. Buku 06 menjadi rujukan untuk kaviti RF konvensional dan aspek operasinya, sehingga pembahasan di sini cukup memakai RF sebagai pembanding motivasi (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Akselerasi RF konvensional ialah akselerasi oleh medan elektromagnetik frekuensi radio dalam struktur resonan; akselerasi plasma ialah akselerasi oleh medan wakefield dalam plasma; batas cakupan ialah keputusan editorial tentang materi yang ditempatkan dalam suatu buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔW = q∫E_z dz, yang untuk medan seragam menjadi ΔW = qE_zL. Langkah 1: tetapkan q, E_z, dan L dalam satuan konsisten; langkah 2: hitung integral atau gunakan bentuk seragam untuk perubahan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron dengan q = −e melintasi medan seragam E_z = 1,00 GV/m searah gerak sejauh L = 1,00 m, besar perubahan energi idealnya |ΔW| = eE_zL = 1,00 GeV. Latihan: tentukan besar perubahan energi ideal pada 0,500 m dengan gradien sama (Jawaban: 0,500 GeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan bahwa rincian akselerator RF konvensional tetap berada pada Buku 06 dan tidak mengulang pembahasan kaviti RF di buku ini.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menutup pengenalan skema wakefield, dan 1F menutup Bab 1 dengan menetapkan batas cakupan Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memasukkan uraian desain kaviti RF konvensional ke Buku 08 alih-alih merujuk pembahasan khususnya pada Buku 06.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Dasar Gelombang Plasma dan Frekuensi Plasma</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada respons longitudinal elektron dalam plasma dingin tak bertumbukan, skala panjang dan frekuensi plasma, pemisahan muatan, serta batas medan gelombang plasma non-relativistik.</p>
  <details>
  <summary><h3>A. Definisi frekuensi plasma elektron ωₚ dari kerapatan nₑ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan frekuensi sudut osilasi elektron yang timbul saat elektron bergeser terhadap latar ion yang dianggap diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ωₚ dalam rad/s dari nₑ dalam m⁻³ dan menjelaskan bahwa frekuensi meningkat sebanding dengan akar kerapatan.</p>
  <h4>Poin bahasan</h4><p>Dalam model plasma dingin tak bertumbukan, gaya pemulih Coulomb pada elektron menghasilkan ωₚ = √(nₑe²/ε₀mₑ), dengan frekuensi biasa fₚ = ωₚ/(2π). Besaran ωₚ menyatakan frekuensi sudut alami osilasi longitudinal elektron, bukan frekuensi gelombang elektromagnetik transversal (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ωₚ adalah frekuensi sudut plasma elektron dalam rad/s; nₑ adalah kerapatan jumlah elektron dalam m⁻³; e = 1,602176634 × 10⁻¹⁹ C adalah besar muatan elektron; ε₀ = 8,8541878128 × 10⁻¹² F/m adalah permitivitas vakum; mₑ = 9,1093837 × 10⁻³¹ kg adalah massa elektron.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₚ = √(nₑe²/ε₀mₑ). Langkah 1: ubah nₑ ke m⁻³ dan masukkan nilai e, ε₀, serta mₑ. Langkah 2: hitung akar kuadrat untuk memperoleh ωₚ dalam rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 1,00 × 10²⁴ m⁻³, ωₚ = √[(1,00 × 10²⁴)(1,602176634 × 10⁻¹⁹)²/((8,8541878128 × 10⁻¹²)(9,1093837 × 10⁻³¹))] ≈ 5,64 × 10¹³ rad/s. Latihan: hitung ωₚ untuk nₑ = 4,00 × 10²⁴ m⁻³ (Jawaban: 1,13 × 10¹⁴ rad/s).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak memasukkan koreksi suhu, tumbukan, relativitas, atau dinamika ion.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 2B, yang mengubah frekuensi plasma menjadi panjang gelombang plasma.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah melaporkan ωₚ dalam hertz tanpa membagi frekuensi sudut itu dengan 2π.</p>
  </details>
  <details>
  <summary><h3>B. Panjang gelombang plasma λₚ dalam skala mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan periode osilasi elektron dengan jarak yang ditempuh gelombang plasma dalam satu periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung λₚ dalam mikrometer dari kerapatan elektron dan memeriksa bahwa λₚ berbanding terbalik dengan √nₑ.</p>
  <h4>Poin bahasan</h4><p>Untuk gelombang plasma longitudinal dalam model dingin, panjang gelombang plasma didefinisikan sebagai λₚ = 2πc/ωₚ. Dengan nₑ dinyatakan dalam cm⁻³, bentuk praktisnya adalah λₚ ≈ 3,34 × 10¹⁰/√nₑ mikrometer (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>λₚ adalah panjang gelombang plasma dalam m atau μm; c = 299 792 458 m/s adalah laju cahaya dalam vakum; nₑ adalah kerapatan elektron, yang untuk bentuk praktis ini dinyatakan dalam cm⁻³; ωₚ adalah frekuensi sudut plasma dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>λₚ = 2πc/ωₚ = 2πc√(ε₀mₑ/nₑe²). Langkah 1: hitung ωₚ dari nₑ dengan satuan yang konsisten. Langkah 2: hitung 2πc/ωₚ dan konversikan meter ke mikrometer dengan mengalikan 10⁶.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 1,00 × 10¹⁸ cm⁻³ = 1,00 × 10²⁴ m⁻³, ωₚ ≈ 5,64 × 10¹³ rad/s sehingga λₚ = 2π(299 792 458)/(5,64 × 10¹³) ≈ 3,34 × 10⁻⁵ m = 33,4 μm. Latihan: hitung λₚ pada nₑ = 4,00 × 10¹⁸ cm⁻³ (Jawaban: 16,7 μm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas panjang gelombang osilasi plasma, bukan panjang gelombang laser penggerak.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai ωₚ dari 2A dan menyediakan skala panjang untuk pembahasan pemisahan muatan pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai λₚ = c/ωₚ dan menghilangkan faktor 2π dari definisi panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kerapatan plasma terhadap batas pemisahan muatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana kerapatan elektron menentukan rapat muatan dan medan pemulih ketika elektron bergeser terhadap latar ion seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rapat muatan dan medan listrik akibat pergeseran elektron kecil dalam model satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Untuk latar ion seragam dengan kerapatan nₑ dan pergeseran elektron kecil ξ, rapat muatan tak terkompensasi bermagnitudo |ρ| = enₑ. Dalam geometri satu dimensi dengan medan nol di bidang tak bergeser, hukum Gauss memberi medan pemulih bermagnitudo |E| = enₑ|ξ|/ε₀ (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah rapat muatan dalam C/m³; nₑ adalah kerapatan elektron dalam m⁻³; ξ adalah pergeseran elektron relatif terhadap latar ion dalam m; E adalah medan listrik dalam V/m; e dan ε₀ memiliki nilai SI yang telah ditetapkan pada 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>|ρ| = enₑ dan |E| = enₑ|ξ|/ε₀. Langkah 1: hitung |ρ| dengan mengalikan e dan nₑ. Langkah 2: kalikan |ρ| dengan |ξ| lalu bagi dengan ε₀ untuk memperoleh |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 1,00 × 10²⁴ m⁻³ dan |ξ| = 1,00 μm = 1,00 × 10⁻⁶ m, |ρ| = (1,602176634 × 10⁻¹⁹)(1,00 × 10²⁴) = 1,602176634 × 10⁵ C/m³ dan |E| = enₑ|ξ|/ε₀ ≈ 1,81 × 10¹⁰ V/m. Latihan: hitung |E| untuk kerapatan sama dan |ξ| = 0,50 μm (Jawaban: 9,05 × 10⁹ V/m).</p>
  <h4>Batas Cakupan</h4><p>Model ini hanya mencakup pergeseran kecil dalam geometri satu dimensi dengan latar ion seragam, bukan dinamika nonlinear atau profil plasma berhingga.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan kerapatan dari 2A dan memberi dasar fisik bagi batas gelombang pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan rapat muatan enₑ, yang bersatuan C/m³, dengan medan listrik E.</p>
  </details>
  <details>
  <summary><h3>D. Batas gelombang non-relativistik, cold wave-breaking limit E₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan batas medan gelombang plasma dingin ketika model gelombang linear tidak lagi dapat menggambarkan gerak elektron tanpa pemutusan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan skala medan wave-breaking dari kecepatan fase dan ωₚ serta menyebut asumsi berlakunya batas non-relativistik.</p>
  <h4>Poin bahasan</h4><p>Dalam model plasma dingin satu dimensi, skala medan wave-breaking diperoleh dengan membandingkan energi potensial elektron dalam gelombang dengan energi kinetik elektron yang bergerak pada kecepatan fase vφ. Untuk vφ ≈ c, skala batasnya adalah E₀ = mₑcωₚ/e; pendekatan non-relativistik mensyaratkan gerak elektron relatif terhadap kerangka gelombang tetap non-relativistik (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ adalah skala medan wave-breaking dalam V/m; mₑ adalah massa elektron dalam kg; c adalah laju cahaya dalam m/s; ωₚ adalah frekuensi sudut plasma dalam rad/s; e adalah besar muatan elektron dalam C; vφ adalah kecepatan fase gelombang dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀ = mₑcωₚ/e, dengan ωₚ = √(nₑe²/ε₀mₑ). Langkah 1: hitung ωₚ dari nₑ dalam m⁻³. Langkah 2: substitusikan ωₚ ke persamaan E₀ untuk memperoleh medan dalam V/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 1,00 × 10²⁴ m⁻³, ωₚ ≈ 5,64 × 10¹³ rad/s dan E₀ = (9,1093837 × 10⁻³¹)(299 792 458)(5,64 × 10¹³)/(1,602176634 × 10⁻¹⁹) ≈ 9,61 × 10¹⁰ V/m. Latihan: hitung E₀ pada nₑ = 4,00 × 10²⁴ m⁻³ (Jawaban: 1,92 × 10¹¹ V/m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi estimasi pada gelombang plasma dingin satu dimensi dan tidak membahas koreksi distribusi suhu atau relativistik penuh.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan skala kerapatan dan medan dari 2C, lalu menjadi dasar rumus praktis pada 2E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut E₀ sebagai batas universal tanpa menyatakan asumsi plasma dingin, satu dimensi, dan kecepatan fase yang digunakan.</p>
  </details>
  <details>
  <summary><h3>E. Rumus cepat E₀ (V/m) ≈ 96√(nₑ [cm⁻³])</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan bentuk numerik praktis medan wave-breaking yang langsung memakai kerapatan dalam cm⁻³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung E₀ dalam V/m dari nₑ dalam cm⁻³ dan memeriksa hasilnya terhadap skala medan 2D.</p>
  <h4>Poin bahasan</h4><p>Dengan konstanta SI dan vφ ≈ c, persamaan E₀ = mₑcωₚ/e menjadi E₀ (V/m) ≈ 96√(nₑ [cm⁻³]). Koefisien 96 berlaku untuk kerapatan yang dimasukkan sebagai nilai numerik dalam cm⁻³, bukan m⁻³ (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ adalah medan wave-breaking dalam V/m; nₑ [cm⁻³] berarti nilai numerik kerapatan elektron dalam cm⁻³; tanda √ menyatakan akar kuadrat; koefisien 96 merupakan pendekatan numerik berbasis konstanta SI.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀ (V/m) ≈ 96√(nₑ [cm⁻³]). Langkah 1: masukkan nilai nₑ dalam cm⁻³ tanpa mengubahnya ke m⁻³. Langkah 2: ambil akar kuadrat nilai itu lalu kalikan dengan 96 untuk memperoleh E₀ dalam V/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 2,50 × 10¹⁸ cm⁻³, √nₑ = 1,58113883 × 10⁹ dan E₀ ≈ 96(1,58113883 × 10⁹) = 1,51789 × 10¹¹ V/m. Latihan: hitung E₀ pada nₑ = 1,00 × 10¹⁶ cm⁻³ (Jawaban: 9,60 × 10⁹ V/m).</p>
  <h4>Batas Cakupan</h4><p>Rumus cepat ini hanya memperkirakan batas medan untuk model yang telah dinyatakan dan tidak menggantikan analisis nonlinear lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum bentuk praktis dari penurunan pada 2D dengan kerapatan yang sama seperti pada 2A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan nₑ dalam m⁻³ ke rumus berkoefisien 96, sehingga hasilnya salah satuan dan terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Gaya Ponderomotif dan Interaksi Laser Ultra-Intens</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada respons elektron terhadap medan laser ultra-intens, gaya ponderomotif, dan ambang self-focusing relativistik dalam plasma.</p>
  <details>
  <summary><h3>A. Definisi parameter potensial vektor ternormalisasi a₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi a₀ dari amplitudo medan laser dan frekuensi sudut laser untuk mengukur kuatnya interaksi laser-elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung a₀ dari intensitas puncak dan panjang gelombang laser, lalu mengklasifikasikan kuat medan berdasarkan nilai hasilnya.</p>
  <h4>Poin bahasan</h4><p>Parameter a₀ adalah besar potensial vektor ternormalisasi, setara dengan momentum osilasi elektron dalam medan laser dibagi momentum diam mₑc. Untuk gelombang bidang terpolarisasi linear, hubungan intensitas dan medan puncaknya menggunakan intensitas rata-rata satu siklus (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>a₀ = eE₀/(mₑcω₀), tanpa satuan; e adalah besar muatan elektron dalam C, E₀ amplitudo medan listrik dalam V/m, mₑ massa elektron dalam kg, c kecepatan cahaya dalam m/s, dan ω₀ frekuensi sudut laser dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>a₀ = eE₀/(mₑcω₀) ≈ 0,855√[I₀/(10¹⁸ W cm⁻²)] λ₀[μm]. Langkah 1: ubah intensitas ke satuan W/cm² dan panjang gelombang ke μm; langkah 2: substitusikan keduanya ke bentuk pendekatan untuk memperoleh a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I₀ = 1,00 × 10¹⁸ W/cm² dan λ₀ = 0,800 μm, a₀ = 0,855√(1,00 × 0,800²) = 0,684. Latihan: hitung a₀ untuk I₀ = 4,00 × 10¹⁸ W/cm² dan λ₀ = 0,800 μm (Jawaban: 1,368).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas definisi dan perhitungan a₀, bukan dinamika plasma atau rancangan sumber laser.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 3B, yang memakai a₀ untuk membedakan rezim interaksi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan panjang gelombang dalam nm ke rumus pendekatan yang mengharuskan satuan μm.</p>
  </details>
  <details>
  <summary><h3>B. Rezim linear (a₀  kurang dari  1) versus relativistik (a₀ ≥ 1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan respons elektron ketika momentum osilasinya kecil dibandingkan atau sebanding dengan mₑc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan laser ke dalam rezim linear atau relativistik dari a₀ dan menghitung energi ponderomotif rata-rata dalam pendekatan yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk a₀ jauh di bawah satu, gerak osilasi elektron bersifat nonrelativistik dan responsnya dapat didekati secara linear terhadap medan. Ketika a₀ mencapai atau melampaui satu, momentum osilasi sebanding dengan mₑc sehingga koreksi relativistik menjadi penting (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim linear berarti a₀  kurang dari  1, sedangkan rezim relativistik berarti a₀ ≥ 1; mₑc² adalah energi diam elektron, dengan mₑ = 9,1093837 × 10⁻³¹ kg dan c = 299792458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk polarisasi linear dan pendekatan energi ponderomotif rata-rata, Uₚ = mₑc²(√(1 + a₀²/2) − 1). Langkah 1: substitusikan a₀ dan hitung akar √(1 + a₀²/2); langkah 2: kurangi satu dan kalikan dengan mₑc² = 0,510999 MeV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a₀ = 2,00, Uₚ = 0,510999(√3 − 1) MeV = 0,3741 MeV, sehingga interaksi berada dalam rezim relativistik. Latihan: klasifikasikan a₀ = 0,60 dan hitung Uₚ dengan rumus yang sama (Jawaban: rezim linear; Uₚ = 0,0442 MeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menggunakan energi ponderomotif rata-rata untuk klasifikasi medan, bukan distribusi energi elektron hasil akselerasi.</p>
  <h4>Keterkaitan</h4><p>Subbab 3A mendefinisikan a₀ yang digunakan di sini, sedangkan 3C membahas konsekuensi spasial gaya ponderomotif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan batas klasifikasi a₀ = 1 dengan energi ponderomotif tepat 0,511 MeV.</p>
  </details>
  <details>
  <summary><h3>C. Gaya ponderomotif mendorong elektron keluar dari sumbu berkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan gaya rata-rata akibat gradien intensitas laser melintang yang mengarahkan elektron menjauhi sumbu berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah gaya ponderomotif dan menghitung besarnya untuk profil berkas Gaussian dalam pendekatan lemah.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan nonrelativistik dan polarisasi linear, potensial ponderomotif rata-rata sebanding dengan intensitas laser dan gaya rata-ratanya adalah negatif gradien potensial tersebut. Pada profil Gaussian yang intensitasnya terbesar di sumbu, gaya radial mengarah ke luar sumbu (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Uₚ adalah potensial ponderomotif dalam J, Fᵣ gaya radial dalam N, r jarak dari sumbu dalam m, dan w₀ jari-jari berkas Gaussian dalam m; a₀(r) adalah amplitudo ternormalisasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a₀ ≪ 1 dan profil a₀(r) = a₀₀ exp(−r²/w₀²), Uₚ(r) ≈ mₑc²a₀₀² exp(−2r²/w₀²)/4 dan Fᵣ = −dUₚ/dr = (mₑc²a₀₀²r/w₀²)exp(−2r²/w₀²). Langkah 1: hitung Uₚ(r) dari a₀₀, r, dan w₀; langkah 2: hitung gradien radial dengan rumus Fᵣ untuk memperoleh arah dan besar gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil a₀₀ = 0,500, w₀ = 20,0 μm, dan r = w₀/2 = 10,0 μm; maka Fᵣ = (8,1871058 × 10⁻¹⁴ × 0,500² × 10⁻⁵/(20,0 × 10⁻⁶)²)exp(−0,5) = 7,76 × 10⁻¹¹ N ke luar. Latihan: tentukan arah Fᵣ pada r = 5,00 μm untuk berkas yang sama (Jawaban: ke luar sumbu).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas gaya radial rata-rata pada elektron dalam profil Gaussian, bukan pembentukan kanal plasma atau dinamika ion.</p>
  <h4>Keterkaitan</h4><p>Subbab 3B menetapkan rezim pendekatan lemah yang digunakan pada rumus gaya ini, sedangkan 3D membahas perubahan respons relativistik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghilangkan tanda negatif pada Fᵣ = −dUₚ/dr sehingga arah gaya pada profil berkas Gaussian menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>D. Efek massa relativistik efektif dan self-focusing relativistik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan kenaikan faktor Lorentz elektron yang berosilasi dengan perubahan indeks bias plasma dan pemfokusan berkas laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor Lorentz quiver rata-rata untuk a₀ tertentu dan menjelaskan mengapa perubahan indeks bias dapat memusatkan berkas.</p>
  <h4>Poin bahasan</h4><p>Gerak quiver relativistik meningkatkan inersia efektif elektron, yang kerap dinyatakan sebagai massa relativistik γmₑ untuk faktor Lorentz γ. Karena intensitas dan γ lebih tinggi di sekitar sumbu berkas, perubahan respons plasma dapat menghasilkan indeks bias yang lebih besar di pusat dan mendorong self-focusing (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>γ adalah faktor Lorentz tanpa satuan; dalam model polarisasi linear untuk gerak quiver rata-rata, γ ≈ √(1 + a₀²/2), dan massa efektif yang terkait adalah m_eff = γmₑ dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ ≈ √(1 + a₀²/2) dan m_eff = γmₑ. Langkah 1: masukkan a₀ ke persamaan γ untuk menghitung faktor Lorentz; langkah 2: kalikan γ dengan mₑ untuk memperoleh massa efektif dalam kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a₀ = 1,00, γ = √1,5 = 1,2247449 dan m_eff = 1,2247449 × 9,1093837 × 10⁻³¹ kg = 1,116 × 10⁻³⁰ kg. Latihan: hitung γ untuk a₀ = 2,00 (Jawaban: γ = √3 = 1,7320508).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas mekanisme kualitatif indeks bias relativistik, bukan pemodelan lengkap propagasi berkas atau ketidakstabilan plasma.</p>
  <h4>Keterkaitan</h4><p>Subbab 3C menjelaskan perubahan intensitas melintang yang menjadi dasar gradien respons, sedangkan 3E memberikan ambang daya untuk self-focusing.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai γ = √(1 + a₀²) untuk gerak quiver rata-rata polarisasi linear tanpa menyatakan konvensi amplitudonya.</p>
  </details>
  <details>
  <summary><h3>E. Daya kritis relativistik P_c ≈ 17(ω₀/ωₚ)² GW</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan daya kritis relativistik sebagai ukuran ambang self-focusing untuk laser yang merambat dalam plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung P_c dari frekuensi laser dan frekuensi plasma serta membandingkan daya laser dengan nilai ambang tersebut.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan plasma kurang rapat dan model self-focusing relativistik, daya kritis diperkirakan oleh P_c ≈ 17(ω₀/ωₚ)² GW. Perbandingan P terhadap P_c memberi indikator apakah daya laser melampaui ambang tersebut, tetapi tidak dengan sendirinya menentukan hasil propagasi lengkap (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>P_c adalah daya kritis dalam GW, P daya laser, ω₀ = 2πc/λ₀ frekuensi sudut laser dalam rad/s, dan ωₚ = √(nₑe²/(ε₀mₑ)) frekuensi plasma elektron dalam rad/s; nₑ adalah rapat jumlah elektron dalam m⁻³ dan ε₀ permitivitas vakum dalam F/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_c ≈ 17(ω₀/ωₚ)² GW; untuk ωₚ ≪ ω₀, rasio kuadratnya juga sama dengan n_c/nₑ, dengan n_c = ε₀mₑω₀²/e². Langkah 1: hitung ω₀ dan ωₚ dari λ₀ serta nₑ, atau hitung n_c/nₑ; langkah 2: kalikan rasio kuadrat itu dengan 17 GW dan bandingkan P dengan P_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ₀ = 0,800 μm dan nₑ = 1,00 × 10¹⁸ cm⁻³ = 1,00 × 10²⁴ m⁻³, n_c = 1,742 × 10²⁷ m⁻³, sehingga P_c ≈ 17 × (1,742 × 10²⁷/1,00 × 10²⁴) GW = 29617 GW = 29,617 TW. Latihan: tentukan P_c pada rapat elektron yang sama bila panjang gelombang 1,00 μm (Jawaban: 17 × 1,115 × 10²¹/10¹⁸ GW = 18955 GW = 18,955 TW).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi ambang daya self-focusing relativistik di plasma, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 3D menerangkan mekanisme self-focusing relativistik, sedangkan 3A menyediakan parameter a₀ untuk menilai kuat interaksi laser.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai rasio ωₚ/ω₀, bukan ω₀/ωₚ, sehingga estimasi daya kritis menjadi terbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Laser-Plasma Wakefield Acceleration (LWFA) dan Rezim Bubble</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pembentukan bubble, medan dan pemfokusan dalam wakefield plasma, pencocokan ukuran spot laser, serta estimasi skala energi LWFA per tahap, tanpa merinci desain eksperimen atau sistem laser.</p>
  <details>
  <summary><h3>A. Pembentukan rongga ion (bubble/blowout regime) tanpa elektron</h3></summary>
  <p><strong>Catatan:</strong> Bahas pengusiran elektron plasma oleh pulsa laser kuat hingga tersisa rongga bermuatan ion yang dibatasi selubung elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jari-jari bubble dari kerapatan elektron plasma dan amplitudo ternormalisasi laser untuk satu kondisi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam rezim blowout, gaya ponderomotif pulsa laser mengusir elektron dari bagian dalam kanal, sementara ion yang jauh lebih berat tetap hampir diam selama durasi pulsa. Untuk estimasi bubble sferis, jari-jari rongga memenuhi R_b ≈ 2√a_0/k_p dengan k_p=ω_p/c (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>R_b adalah jari-jari bubble (m); a_0=eE_L/(m_ecω_0) adalah amplitudo ternormalisasi laser (tak berdimensi); k_p=ω_p/c adalah bilangan gelombang plasma (m⁻¹); ω_p=√(n_e e²/(ε₀m_e)) adalah frekuensi plasma elektron (rad s⁻¹); n_e adalah kerapatan elektron (m⁻³).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_b ≈ 2√a_0/k_p. Langkah 1: hitung ω_p=√(n_e e²/(ε₀m_e)) dan k_p=ω_p/c; langkah 2: substitusikan a_0 dan k_p untuk memperoleh R_b dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e=1,00×10²⁴ m⁻³ dan a_0=2,00, ω_p≈5,64×10¹³ rad s⁻¹, k_p≈1,88×10⁵ m⁻¹, sehingga R_b≈2√2/(1,88×10⁵)=1,50×10⁻⁵ m=15,0 µm. Latihan: berapa R_b jika a_0=1,00 pada kerapatan yang sama? (Jawaban: 10,6 µm)</p>
  <h4>Batas Cakupan</h4><p>Cakupan bagian ini berhenti pada model rongga ion ideal dan tidak membahas injeksi elektron, evolusi selubung, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Bagian ini menjadi dasar geometri bubble untuk 4B dan menyediakan jari-jari yang dipakai dalam syarat pencocokan di 4D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ion ikut terhembus keluar bersama elektron mengabaikan perbedaan skala waktu gerak ion dan elektron.</p>
  </details>
  <details>
  <summary><h3>B. Struktur medan akselerasi longitudinal di belakang pulsa laser</h3></summary>
  <p><strong>Catatan:</strong> Uraikan perubahan fase dan tanda medan longitudinal wakefield pada plasma di belakang pulsa laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas skala medan plasma dan beda potensial untuk segmen seperempat panjang gelombang plasma.</p>
  <h4>Poin bahasan</h4><p>Wakefield longitudinal berosilasi terhadap koordinat fase plasma, sehingga bagian akselerasi dan deselerasi bergantian di belakang pulsa laser. Skala medan plasma dingin linear adalah E_0=m_ecω_p/e, sedangkan medan aktual bergantung pada fase dan rezim nonliniernya (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>E_z adalah medan listrik longitudinal (V m⁻¹); E_0 adalah skala medan plasma (V m⁻¹); ξ adalah koordinat longitudinal relatif terhadap pulsa (m); λ_p=2π/k_p adalah panjang gelombang plasma (m); ΔV adalah beda potensial (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_0=m_ecω_p/e dan, untuk ilustrasi sinusoidal, E_z(ξ)=E_0 sin(k_pξ). Langkah 1: hitung E_0 dan k_p dari n_e; langkah 2: integralkan E_z terhadap ξ pada interval yang ditentukan untuk mendapatkan ΔV=−∫E_z dξ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e=1,00×10²⁴ m⁻³, E_0≈9,61×10¹⁰ V m⁻¹ dan λ_p≈33,4 µm; dari ξ=0 sampai ξ=λ_p/4, besar integral medan sinusoidal adalah E_0/k_p≈5,11×10⁵ V=0,511 MV. Latihan: berapa panjang λ_p/4 untuk kerapatan tersebut? (Jawaban: 8,35 µm)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membahas struktur longitudinal wakefield plasma saja, bukan rongga ion transversal atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Bagian 4A menetapkan geometri bubble yang menjadi konteks medan di 4B, sedangkan gaya pemfokusan dibahas pada 4C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan E_0 dengan medan aktual konstan sepanjang bubble mengabaikan variasi fase wakefield.</p>
  </details>
  <details>
  <summary><h3>C. Medan pemfokus transversal ion yang menjaga ukuran berkas</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan gaya pemfokus yang dialami elektron relativistik di kanal ion bubble dan kaitannya dengan simpangan radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar gaya radial pemulih pada elektron dari kerapatan plasma dan jarak radialnya.</p>
  <h4>Poin bahasan</h4><p>Di dalam kanal ion yang hampir kosong dari elektron, medan ion menghasilkan gaya radial pemulih pada elektron relativistik yang bergerak sepanjang sumbu kanal. Dalam pendekatan kanal ion seragam, besar gaya tersebut berbanding lurus dengan jarak radial r dan kuadrat frekuensi plasma (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>F_r adalah komponen gaya radial pada elektron (N); r adalah jarak dari sumbu (m); ω_p adalah frekuensi plasma elektron (rad s⁻¹); e adalah muatan elementer (C); ε₀ adalah permitivitas vakum (F m⁻¹); m_e adalah massa elektron (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk elektron ultrarelativistik dalam kanal ion ideal, F_r≈−m_eω_p²r/2, dengan tanda minus menunjukkan arah menuju sumbu. Langkah 1: hitung ω_p dari n_e; langkah 2: masukkan ω_p dan r ke persamaan untuk memperoleh gaya dalam newton.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n_e=1,00×10²⁴ m⁻³ dan r=1,00 µm, ω_p≈5,64×10¹³ rad s⁻¹, sehingga F_r≈−(9,109×10⁻³¹)(5,64×10¹³)²(1,00×10⁻⁶)/2≈−1,45×10⁻⁹ N. Latihan: berapa besar gaya pada r=2,00 µm dengan kerapatan sama? (Jawaban: 2,90×10⁻⁹ N, menuju sumbu)</p>
  <h4>Batas Cakupan</h4><p>Model ini terbatas pada kanal ion ideal dan tidak membahas emittance, ketidakseragaman kanal, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Bagian 4B menjelaskan medan longitudinal, sedangkan 4C beralih ke pemfokusan transversal dan 4D menetapkan ukuran spot yang cocok dengan bubble.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda pemulih pada gaya radial dapat keliru menafsirkan pemfokusan sebagai defokusing.</p>
  </details>
  <details>
  <summary><h3>D. Syarat matched laser spot size terhadap jari-jari bubble</h3></summary>
  <p><strong>Catatan:</strong> Hubungkan ukuran spot laser yang cocok dengan amplitudo laser dan skala bubble pada pendekatan blowout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan spot laser cocok dan intensitas terkait untuk panjang gelombang serta kerapatan plasma yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam estimasi bubble matched, ukuran spot laser w₀ memenuhi k_pw₀≈2√a₀, sehingga w₀ berada pada skala jari-jari bubble. Hubungan ini merupakan pendekatan rezim blowout, bukan syarat universal untuk semua profil laser atau kondisi plasma (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>w₀ adalah radius spot laser pada definisi intensitas Gaussian (m); k_p adalah bilangan gelombang plasma (m⁻¹); a₀ adalah amplitudo ternormalisasi (tak berdimensi); I adalah intensitas laser (W m⁻² atau W cm⁻²); λ₀ adalah panjang gelombang laser (m atau µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>k_pw₀≈2√a₀ dan a₀≈0,855√[I/(10¹⁸ W cm⁻²)]λ₀[µm]. Langkah 1: hitung k_p dari kerapatan plasma; langkah 2: gunakan a₀ untuk memperoleh w₀, atau balik persamaan intensitas untuk mencari I.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e=1,00×10²⁴ m⁻³, a₀=2,00, dan λ₀=0,800 µm, k_p≈1,88×10⁵ m⁻¹ dan w₀≈2√2/k_p≈15,0 µm. Intensitas yang sesuai dengan a₀ tersebut adalah I=[2,00/(0,855×0,800)]²×10¹⁸≈8,56×10¹⁸ W cm⁻². Latihan: berapa w₀ untuk a₀=1,00 pada kerapatan sama? (Jawaban: 10,6 µm)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini hanya menggunakan kriteria matched sederhana untuk bubble dan tidak membahas propagasi laser terperinci atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Bagian 4C membahas pemfokusan berkas di kanal ion, sedangkan 4D menghubungkan skala kanal dengan spot laser yang diperlukan sebelum estimasi energi pada 4E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan diameter spot dengan radius w₀ menghasilkan ukuran matched yang berbeda faktor dua.</p>
  </details>
  <details>
  <summary><h3>E. Skala energi per tahap pada laser petawatt modern</h3></summary>
  <p><strong>Catatan:</strong> Berikan estimasi ideal skala energi tahap LWFA dari medan wakefield dan panjang akselerasi, dengan menyatakan batas pendekatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas atas ideal pertambahan energi dari medan puncak dan panjang tahap yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Energi yang diperoleh dalam satu tahap bergantung pada integral medan longitudinal sepanjang lintasan, bukan hanya daya puncak laser. Perkalian medan puncak dengan panjang tahap memberi batas ideal sederhana dan tidak memprediksi efisiensi, dephasing, deplesi pulsa, atau performa eksperimen petawatt (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔW adalah pertambahan energi partikel (J atau eV); e adalah muatan elementer (C); E_0 adalah skala medan plasma (V m⁻¹); L is panjang tahap (m); n_e adalah kerapatan plasma (m⁻³); PW berarti petawatt, yaitu 10¹⁵ W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas ideal skala energi adalah ΔW_max≈eE_0L, dengan E_0=m_ecω_p/e. Langkah 1: hitung E_0 dari n_e; langkah 2: kalikan dengan L untuk memperoleh ΔW_max dalam joule, lalu bagi dengan e untuk menyatakan nilainya dalam eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi skala tahap untuk laser petawatt, ambil n_e=1,00×10²⁴ m⁻³ dan panjang tahap L=10,0 mm; E_0≈9,61×10¹⁰ V m⁻¹, sehingga ΔW_max/e≈E_0L≈9,61×10⁸ eV=0,961 GeV. Ini batas ideal medan puncak, bukan prediksi keluaran aktual; daya 1 PW saja tidak menetapkan energi tanpa kondisi plasma dan panjang interaksi. Latihan: berapa batas ideal jika L=5,00 mm pada kerapatan sama? (Jawaban: 0,481 GeV)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini tidak mencakup optimasi multi-tahap, efisiensi eksperimental, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Bagian 4D menetapkan skala spot yang mendukung bubble, dan 4E memakai skala medan plasma yang diperkenalkan pada 4B untuk estimasi energi tahap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil eE_0L sebagai energi eksperimen pasti mengabaikan variasi fase, dephasing, dan penurunan medan sepanjang tahap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Beam-Driven Plasma Wakefield (PWFA) dan Proton Bunching</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan dan penguatan gelombang plasma oleh berkas partikel relativistik, termasuk proton bunching pada skema AWAKE, tanpa menguraikan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <details>
  <summary><h3>A. Penggunaan berkas elektron/proton relativistik sebagai driver</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada syarat relativistik driver dan hubungan rapat elektron plasma dengan skala panjang gelombang wake yang dibangkitkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor Lorentz, frekuensi plasma, dan panjang gelombang plasma dari energi driver serta rapat plasma yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Driver relativistik dengan faktor Lorentz γ = E/(mc²) yang jauh lebih besar dari satu dapat melaju hampir secepat cahaya dan mengeksitasi wake longitudinal pada plasma. Skala panjang gelombang wake linear ditentukan oleh frekuensi plasma elektron, bukan langsung oleh massa driver (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>γ adalah faktor Lorentz tanpa satuan; E energi total dalam joule; m massa diam dalam kilogram; c kecepatan cahaya dalam m/s; nₑ rapat elektron dalam m⁻³; ωₚ frekuensi sudut plasma dalam rad/s; λₚ panjang gelombang plasma dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ = E/(mc²), ωₚ = √(nₑe²/(ε₀mₑ)), λₚ = 2πc/ωₚ. Langkah 1: hitung γ dari energi total dan energi diam. Langkah 2: masukkan nₑ ke persamaan ωₚ, lalu hitung λₚ.</p>
  <h4>Contoh &amp; latihan</h4><p>Elektron berenergi total 10 GeV melintas pada plasma dengan nₑ = 1,00 × 10²⁰ m⁻³; dengan mₑc² = 0,511 MeV diperoleh γ = 10.000 MeV/0,511 MeV = 19.569,47, ωₚ ≈ 5,64 × 10¹¹ rad/s, dan λₚ ≈ 3,34 mm. Latihan: jika energi total dinaikkan menjadi 20 GeV pada rapat plasma sama, berapa γ? (Jawaban: 39.138,94).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada driver berkas partikel dan respons plasma, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian 5A-5E dan menyiapkan skala plasma yang dipakai pada 5B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan energi kinetik dengan energi total saat menghitung γ, padahal rumus γ = E/(mc²) memakai energi total.</p>
  </details>
  <details>
  <summary><h3>B. Konsep transformer ratio pada berkas driver asimetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan medan akselerasi di belakang driver dengan medan perlambatan maksimum di dalam driver serta pengaruh bentuk berkas asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung transformer ratio dari dua nilai medan longitudinal dan menafsirkan nilai rasio yang lebih besar dari dua.</p>
  <h4>Poin bahasan</h4><p>Transformer ratio R didefinisikan sebagai besar medan akselerasi maksimum pada witness bunch dibagi besar medan perlambatan maksimum yang dialami driver. Dalam rezim linear ideal, driver simetris memiliki batas R ≤ 2, sedangkan profil longitudinal asimetris dapat melampaui batas tersebut (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah transformer ratio tanpa satuan; Eₐ adalah besar medan akselerasi maksimum di belakang driver dalam V/m; E_d adalah besar medan perlambatan maksimum di dalam driver dalam V/m; driver asimetris berarti profil arus longitudinalnya tidak simetris terhadap pusat berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = |Eₐ|/|E_d|. Langkah 1: ubah kedua medan ke satuan yang sama, misalnya GV/m. Langkah 2: bagi besar Eₐ dengan besar E_d untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |Eₐ| = 1,20 GV/m dan |E_d| = 0,400 GV/m, maka R = 1,20/0,400 = 3,00, sehingga medan akselerasi tiga kali medan perlambatan maksimum. Latihan: untuk |Eₐ| = 0,900 GV/m dan |E_d| = 0,300 GV/m, tentukan R. (Jawaban: 3,00).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada definisi dan interpretasi transformer ratio, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 5A menyediakan skala plasma untuk konteks medan wake, sedangkan 5C membahas pembentukan modulasi berkas proton.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membalik pembilang dan penyebut sehingga melaporkan medan perlambatan dibagi medan akselerasi, bukan transformer ratio.</p>
  </details>
  <details>
  <summary><h3>C. Self-modulation instability (SMI) pada berkas proton panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemecahan berkas proton panjang menjadi mikroberkas yang termodulasi pada skala panjang gelombang plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji apakah panjang berkas jauh melebihi λₚ dan menghitung periode spasial modulasi proton dari rapat plasma.</p>
  <h4>Poin bahasan</h4><p>Self-modulation instability adalah ketidakstabilan kolektif yang memodulasi berkas proton panjang menjadi mikroberkas dengan jarak karakteristik mendekati λₚ. Dalam pendekatan linear, λₚ ditentukan oleh nₑ, sementara pertumbuhan SMI juga dipengaruhi kondisi awal, ukuran berkas, dan evolusi sepanjang plasma (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>SMI adalah ketidakstabilan modulasi diri; σ_z adalah panjang longitudinal karakteristik berkas dalam meter; λₚ adalah panjang gelombang plasma dalam meter; nₑ adalah rapat elektron plasma dalam m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>λₚ = 2πc√(ε₀mₑ/(nₑe²)); kondisi berkas panjang ialah σ_z ≫ λₚ. Langkah 1: hitung λₚ dari nₑ. Langkah 2: bagi σ_z dengan λₚ untuk memperoleh perkiraan jumlah periode plasma yang tercakup sepanjang berkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 7,00 × 10²⁰ m⁻³ diperoleh λₚ ≈ 1,26 mm; jika panjang berkas proton σ_z = 12,0 cm = 120 mm, maka σ_z/λₚ ≈ 120/1,26 = 95,2, sehingga berkas mencakup sekitar 95 periode plasma dan memenuhi kondisi berkas panjang. Latihan: berapa σ_z/λₚ untuk σ_z = 60,0 mm pada rapat plasma sama? (Jawaban: sekitar 47,6).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada SMI berkas proton di plasma, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 5B memperkenalkan bentuk driver, sedangkan 5D menerapkan proton bunching pada eksperimen AWAKE.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan jarak mikroberkas sama dengan panjang berkas awal, padahal skala karakteristik modulasi ditentukan oleh λₚ.</p>
  </details>
  <details>
  <summary><h3>D. Contoh eksperimen AWAKE di CERN memakai proton SPS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada parameter proton SPS 400 GeV dan plasma AWAKE sebagai contoh penerapan proton bunching yang dipicu SMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor Lorentz proton SPS serta panjang gelombang plasma AWAKE dari parameter nominal yang diberikan.</p>
  <h4>Poin bahasan</h4><p>AWAKE di CERN menggunakan berkas proton 400 GeV dari Super Proton Synchrotron (SPS) sebagai driver dan plasma rubidium sebagai medium wakefield. Pada rapat plasma sekitar 7 × 10¹⁴ cm⁻³, skala panjang gelombang plasma sekitar 1,26 mm, yang menjadi acuan jarak modulasi proton (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>SPS adalah Super Proton Synchrotron; Eₚ adalah energi total proton dalam GeV; mₚc² ≈ 0,938272 GeV; nₑ adalah rapat plasma; γₚ adalah faktor Lorentz proton; λₚ adalah panjang gelombang plasma.</p>
  <h4>Rumus &amp; prosedur</h4><p>γₚ = Eₚ/(mₚc²), λₚ ≈ 3,34 mm × √[(1,00 × 10¹⁴ cm⁻³)/nₑ]. Langkah 1: hitung γₚ dengan energi total proton dibagi energi diamnya. Langkah 2: masukkan rapat plasma dalam cm⁻³ ke bentuk praktis λₚ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proton SPS dengan Eₚ = 400 GeV dan nₑ = 7,00 × 10¹⁴ cm⁻³, γₚ = 400/0,938272 ≈ 426,32 dan λₚ = 3,34 mm × √(1/7) ≈ 1,26 mm. Latihan: berapa γₚ untuk proton 200 GeV? (Jawaban: sekitar 213,16).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada parameter proton SPS dan skala plasma AWAKE, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 5C menjelaskan mekanisme SMI yang relevan bagi AWAKE, sedangkan 5E membandingkan driver proton dengan driver laser.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan 7 × 10¹⁴ cm⁻³ sebagai nilai dalam m⁻³ tanpa konversi, padahal nilainya setara dengan 7 × 10²⁰ m⁻³.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan driver laser vs driver berkas partikel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan sumber wake, parameter pencocokan durasi, dan sifat operasional driver laser serta driver berkas partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung durasi pulsa yang sebanding dengan periode plasma dan membedakan parameter utama pencocokan untuk kedua jenis driver.</p>
  <h4>Poin bahasan</h4><p>Driver laser mengeksitasi wake melalui gaya ponderomotif, sedangkan driver berkas partikel mengeksitasi wake melalui medan elektromagnetik berkas; keduanya dapat dicocokkan dengan skala waktu plasma τₚ = λₚ/c. Laser dicirikan antara lain oleh intensitas ternormalisasi a₀, sedangkan driver partikel dicirikan oleh energi, muatan, ukuran, dan profil longitudinal berkas (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>τₚ adalah periode plasma dalam sekon; λₚ adalah panjang gelombang plasma dalam meter; a₀ = eE_L/(mₑcω_L) adalah amplitudo ternormalisasi laser tanpa satuan; E_L adalah medan listrik laser dalam V/m; ω_L adalah frekuensi sudut laser dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>τₚ = λₚ/c dan λₚ ≈ 3,34 mm × √[(1,00 × 10¹⁴ cm⁻³)/nₑ]. Langkah 1: hitung λₚ dari rapat plasma. Langkah 2: bagi λₚ dengan c untuk memperoleh skala waktu plasma yang digunakan sebagai acuan durasi driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nₑ = 1,00 × 10¹⁷ cm⁻³, λₚ = 3,34 mm × √(10¹⁴/10¹⁷) = 0,10562 mm = 105,62 μm, sehingga τₚ = 105,62 × 10⁻⁶ m/(299.792.458 m/s) ≈ 352,31 fs. Latihan: berapa τₚ jika nₑ dinaikkan menjadi 4,00 × 10¹⁷ cm⁻³? (Jawaban: sekitar 176,16 fs).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada perbandingan fisika driver laser dan berkas partikel, bukan desain akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 5D memberi contoh driver proton SPS, sedangkan subbab ini menutup rangkaian 5A-5E dengan perbandingan terhadap driver laser.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap laser dan berkas partikel memiliki mekanisme penggerak wake yang identik, padahal laser berkopling melalui gaya ponderomotif dan berkas partikel melalui medan berkas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Mekanisme Injeksi Elektron ke dalam Wakefield</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat dan mekanisme injeksi elektron ke fase akselerasi pada wakefield plasma, termasuk kondisi awal, kendali lokasi injeksi, dan batas interpretasi hasil hitung.</p>
  <details>
  <summary><h3>A. Syarat penjebakan elektron ke fase akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria energi dan fase yang memungkinkan elektron tetap berada di belakang gelombang plasma yang bergerak hampir secepat cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ambang beda potensial wake ternormalisasi untuk elektron yang mula-mula diam pada rapat plasma dan panjang gelombang laser yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk wake yang bergerak dengan faktor Lorentz γφ dan elektron mula-mula diam, kriteria penjebakan ideal dapat ditulis Δψ ≤ −(1 − 1/γφ), dengan konvensi ψ = e(φ − vφAz)/(mec²) dan Δψ adalah perubahan ψ sepanjang lintasan elektron. Gaya yang mengubah momentum elektron tetap ditentukan oleh gaya Lorentz, sedangkan kriteria ini adalah bentuk ringkas untuk wake kuasistatik satu dimensi (Griffiths, 2008, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>e = muatan elementer, 1,602176634 × 10⁻¹⁹ C; me = massa elektron, 9,1093837 × 10⁻³¹ kg; c = 2,99792458 × 10⁸ m s⁻¹; φ = potensial listrik dalam V; Az = komponen potensial vektor dalam T m; vφ = kecepatan fase dalam m s⁻¹; γφ = (1 − vφ²/c²)⁻¹ᐟ²; ψ dan Δψ tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk wake plasma dengan kerapatan elektron ne dan laser berpanjang gelombang λ0, gunakan ωp = √(nee²/(ε0me)), ω0 = 2πc/λ0, γφ ≈ ω0/ωp, lalu Δψambang = −(1 − 1/γφ). Langkah 1: hitung ωp dan γφ dari ne serta λ0; langkah 2: substitusikan γφ ke kriteria ambang dan bandingkan dengan Δψ wake yang diperoleh dari model atau pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ne = 1,00 × 10¹⁸ cm⁻³ dan λ0 = 800 nm, ωp ≈ 5,64 × 10¹³ rad s⁻¹ dan ω0 ≈ 2,35 × 10¹⁵ rad s⁻¹, sehingga γφ ≈ 41,7 dan Δψambang ≈ −0,976. Jadi elektron mula-mula diam memenuhi kriteria ideal jika penurunan ψ-nya sekurang-kurangnya 0,976 dalam besarannya dengan tanda Δψ negatif. Latihan: hitung Δψambang untuk γφ = 20 (Jawaban: −0,950).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada kriteria penjebakan ideal wake plasma dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 6B, yang membahas bagaimana wave-breaking dapat menyediakan elektron untuk memenuhi kriteria penjebakan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap elektron terjebak hanya karena medan longitudinalnya besar, tanpa memeriksa tanda dan besar Δψ terhadap ambang.</p>
  </details>
  <details>
  <summary><h3>B. Self-injection akibat wave-breaking pada intensitas tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pelepasan elektron plasma ke orbit penjebakan ketika wake nonlinear kehilangan keteraturan gelombangnya pada amplitudo tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala medan gelombang plasma linear untuk menilai apakah suatu taksiran medan berada pada skala yang memungkinkan nonlinearitas kuat, tanpa menyamakan taksiran itu dengan bukti self-injection.</p>
  <h4>Poin bahasan</h4><p>Self-injection dapat terjadi ketika amplitudo wake cukup besar sehingga elektron plasma latar dipercepat ke fase yang memenuhi kriteria trapping; ambangnya bergantung pada amplitudo laser, geometri bubble, kerapatan, dan evolusi pulsa, sehingga tidak ada satu nilai a0 yang berlaku universal. Medan gelombang plasma linear memberi skala pembanding, tetapi bukan syarat cukup bagi wave-breaking atau injeksi mandiri (Griffiths, 2008, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>a0 = eE0laser/(me c ω0), parameter amplitudo laser tak berdimensi; ne = kerapatan elektron plasma dalam m⁻³; EWB = me c ωp/e, skala medan gelombang plasma dalam V m⁻¹; ωp = frekuensi plasma sudut dalam rad s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ωp = √(nee²/(ε0me)) dan EWB = me cωp/e, atau EWB ≈ 96 √(ne/(10¹⁸ cm⁻³)) GV m⁻¹. Langkah 1: ubah ne ke cm⁻³ bila memakai bentuk pendek; langkah 2: hitung EWB dan nyatakan bahwa penetapan self-injection memerlukan informasi nonlinear tambahan, bukan perbandingan medan saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ne = 4,00 × 10¹⁸ cm⁻³, EWB ≈ 96√4,00 = 192 GV m⁻¹. Angka ini adalah skala medan plasma linear pada kerapatan tersebut, bukan ramalan bahwa injeksi pasti terjadi. Latihan: hitung EWB pada ne = 9,00 × 10¹⁸ cm⁻³ (Jawaban: 288 GV m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas self-injection pada wake plasma laser dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 6A memberikan kriteria trapping yang diperlukan, sedangkan 6C membahas injeksi yang dipicu ionisasi dopan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut EWB sebagai medan ambang universal self-injection, padahal nilai ambang aktual dipengaruhi dinamika wake nonlinear.</p>
  </details>
  <details>
  <summary><h3>C. Ionization injection menggunakan gas dopan nitrogen atau helium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembebasan elektron kulit dalam dopan oleh medan laser di dalam wake dan pengaruh lokasi lahir elektron terhadap peluang trapping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung muatan elektron yang tersedia dari satu elektron terionisasi per atom dopan dalam volume tertentu serta membedakannya dari muatan yang benar-benar tertangkap.</p>
  <h4>Poin bahasan</h4><p>Pada ionization injection, elektron yang dilepaskan dari tingkat ionisasi tinggi dapat lahir pada fase wake yang menguntungkan untuk trapping; nitrogen sering dipakai sebagai dopan karena memiliki elektron kulit dalam, sedangkan helium juga dapat berperan bergantung keadaan ionisasi dan konfigurasi eksperimen. Perhitungan jumlah elektron yang tersedia tidak dengan sendirinya menentukan fraksi tertangkap, karena ionisasi bergantung pada medan laser dan trapping pada struktur wake (Griffiths, 2008, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>nd = kerapatan atom dopan dalam m⁻³; V = volume terionisasi dalam m³; N = jumlah atom dopan pada volume itu; Qavail = muatan elektron yang tersedia dalam C; e = 1,602176634 × 10⁻¹⁹ C; fraksi dopan dan jumlah elektron per atom adalah besaran tak berdimensi dan bilangan bulat, masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fraksi dopan fd dan satu elektron yang dilepaskan per atom, Qavail = e fd ne V. Langkah 1: hitung V dari geometri, misalnya V = πr²L untuk silinder; langkah 2: kalikan e, fd, ne, dan V, lalu nyatakan bahwa Qavail merupakan batas ketersediaan ideal sebelum efisiensi trapping.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil ne = 1,00 × 10¹⁸ cm⁻³ = 1,00 × 10²⁴ m⁻³, fd = 0,0100, r = 10,0 μm, dan L = 10,0 μm. V = πr²L = 3,14159265 × 10⁻¹⁵ m³, sehingga Qavail = e fd ne V = 5,032 × 10⁻¹² C = 5,032 pC untuk satu elektron per atom dopan. Latihan: jika fd menjadi 0,0200 dengan parameter lain tetap, berapa Qavail? (Jawaban: 10,06 pC).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip injeksi ionisasi dopan nitrogen atau helium dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 6B membahas self-injection dari plasma latar, sedangkan 6D membahas kendali injeksi dengan gradien kerapatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan seluruh muatan elektron yang terionisasi dengan muatan berkas tertangkap, padahal sebagian elektron tidak memenuhi kondisi fase trapping.</p>
  </details>
  <details>
  <summary><h3>D. Density down-ramp injection untuk menurunkan sebaran energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan panjang gelombang plasma dan kecepatan fase wake di gradien kerapatan menurun sebagai cara mengatur lokasi dan durasi injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gradien kerapatan lokal dan produk tak berdimensinya dengan bilangan gelombang plasma untuk membandingkan skala gradien dengan skala wake.</p>
  <h4>Poin bahasan</h4><p>Pada down-ramp, penurunan kerapatan mengubah skala panjang plasma dan dapat memperlambat kecepatan fase wake secara lokal sehingga elektron lebih mudah memenuhi kondisi trapping; pengaturan profil gradien dapat membatasi rentang lokasi injeksi dan berpotensi mengurangi sebaran energi. Besarnya pengurangan sebaran energi tidak dapat disimpulkan dari panjang gradien saja, karena juga bergantung pada evolusi wake dan durasi injeksi (Griffiths, 2008, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Lgrad = |ne/(dne/dz)| dalam m untuk gradien lokal; z = koordinat propagasi dalam m; kp = ωp/c dalam m⁻¹; kpLgrad tak berdimensi; ne = kerapatan elektron plasma dalam m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Lgrad = |ne/(dne/dz)| dan kp = √(nee²/(ε0me))/c. Langkah 1: hitung Lgrad dari profil kerapatan lokal, dengan gradien dinyatakan per meter; langkah 2: hitung kpLgrad untuk membandingkan panjang gradien terhadap skala panjang plasma kp⁻¹, tanpa menganggap satu nilai kpLgrad sebagai ambang universal injeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ne = 1,00 × 10¹⁸ cm⁻³, kp ≈ 1,88 × 10⁵ m⁻¹. Untuk Lgrad = 20,0 μm = 2,00 × 10⁻⁵ m, diperoleh kpLgrad ≈ 3,76. Nilai ini menyatakan skala relatif gradien terhadap kp⁻¹, bukan prediksi langsung sebaran energi. Latihan: hitung kpLgrad untuk Lgrad = 10,0 μm pada kerapatan yang sama (Jawaban: 1,88).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas injeksi dengan gradien kerapatan plasma menurun dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 6C membahas pemilihan elektron melalui ionisasi, sedangkan 6E membahas pengaturan fasa dengan dua pulsa laser.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan sebaran energi pasti mengecil hanya dari adanya down-ramp tanpa memeriksa durasi injeksi dan evolusi wake.</p>
  </details>
  <details>
  <summary><h3>E. Colliding-pulse injection dan presisi kontrol fasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pola beat dua pulsa laser berlawanan arah sebagai pengendali momentum awal dan fasa elektron yang dapat terjebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan kecepatan fase pola beat dari selisih frekuensi dua pulsa dan jumlah bilangan gelombangnya untuk panjang gelombang yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam colliding-pulse injection, dua pulsa berlawanan arah membentuk pola beat bergerak yang dapat memberi elektron tendangan momentum terkontrol sebelum elektron memasuki wake akselerasi. Kontrol fasa menuntut pengaturan frekuensi, waktu tunda, dan tumpang tindih spasial kedua pulsa; kecepatan pola beat saja tidak menentukan muatan atau efisiensi trapping (Griffiths, 2008, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ω1 dan ω2 = frekuensi sudut pulsa dalam rad s⁻¹; k1 dan k2 = besar bilangan gelombang dalam m⁻¹; vbeat = kecepatan pola beat dalam m s⁻¹; λ1 dan λ2 = panjang gelombang vakum dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa berlawanan arah, vbeat = |ω1 − ω2|/(k1 + k2), dengan ωi = 2πc/λi dan ki = 2π/λi. Langkah 1: hitung ω1, ω2, k1, dan k2 dari panjang gelombang; langkah 2: substitusikan ke rumus vbeat dan gunakan hasil hanya sebagai kecepatan pola beat, bukan kecepatan elektron terinjeksikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ1 = 800,0 nm dan λ2 = 800,1 nm, vbeat = c|1/λ1 − 1/λ2|/(1/λ1 + 1/λ2) ≈ 1,873 × 10⁴ m s⁻¹. Ini adalah kecepatan pola beat untuk pulsa ideal yang berlawanan arah, bukan prediksi kecepatan akhir elektron. Latihan: untuk λ1 = 800,0 nm dan λ2 = 800,2 nm, hitung vbeat (Jawaban: 3,746 × 10⁴ m s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas injeksi oleh dua pulsa laser berlawanan arah dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 6D membahas kontrol injeksi melalui profil kerapatan, sedangkan 6E menutup rangkaian mekanisme injeksi Bab 6 dengan kendali fasa berbasis pulsa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai selisih bilangan gelombang pada pulsa searah untuk kasus pulsa berlawanan arah, padahal penyebut kecepatan pola beat memuat jumlah besar bilangan gelombang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Batas Jarak Percepatan: Dephasing, Depletion, dan Difraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada skala panjang yang membatasi akselerasi plasma dan cara mencocokkannya, tanpa membahas desain akselerator RF konvensional.</p>
  <details>
  <summary><h3>A. Panjang defasa (dephasing length) saat elektron mendahului gelombang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan slip fase antara elektron relativistik dan gelombang plasma yang merambat dengan kecepatan grup laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang defasa pendekatan linear dan menjelaskan pengaruh kerapatan plasma terhadapnya.</p>
  <h4>Poin bahasan</h4><p>Dalam plasma kurang rapat, kecepatan fase gelombang plasma dapat melebihi kecepatan elektron sehingga elektron akhirnya bergeser dari fase percepatan ke fase perlambatan. Untuk pendekatan linear dan elektron ultrarelativistik, panjang defasa berskala sebagai λp³/λ0², dengan faktor numerik bergantung pada definisi panjang defasa dan rezim interaksi (Wilson, 2001, Ch. X).</p>
  <h4>Definisi &amp; notasi</h4><p>Ld adalah panjang defasa dalam meter, λp adalah panjang gelombang plasma dalam meter, dan λ0 adalah panjang gelombang laser dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ld ≈ λp³/λ0². Langkah 1: hitung λp dari kerapatan plasma. Langkah 2: substitusikan λp dan λ0 dalam satuan meter untuk memperoleh Ld.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λp = 10 μm dan λ0 = 0,8 μm, Ld ≈ (10 μm)³/(0,8 μm)² = 1.563 μm ≈ 1,56 mm. Latihan: hitung Ld untuk λp = 8 μm dan λ0 = 0,8 μm (Jawaban: 0,80 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemodelan lengkap fase pada rezim nonlinear atau RF konvensional Buku 06.</p>
  <h4>Keterkaitan</h4><p>Skala Ld dari 7A dibandingkan dengan Lpd pada 7B, ZR pada 7C, pemanduan pada 7D, dan pencocokan skala pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap elektron selalu tetap pada fase percepatan karena kecepatannya mendekati c.</p>
  </details>
  <details>
  <summary><h3>B. Panjang difraksi Rayleigh ZR dan kebutuhan pemandu gelombang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ukuran fokus laser dengan jarak rambat sebelum difraksi memperbesar berkas secara berarti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZR dari ukuran waist dan panjang gelombang laser serta menilai apakah pemanduan dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas Gaussian ideal dalam vakum, ZR bertambah sebanding dengan kuadrat waist fokus dan berbanding terbalik dengan panjang gelombang. Bila panjang interaksi sasaran jauh melebihi ZR, pemanduan dapat diperlukan untuk mempertahankan intensitas tinggi, dengan hasil nyata bergantung pada profil kanal dan kondisi berkas (Wilson, 2001, Ch. X).</p>
  <h4>Definisi &amp; notasi</h4><p>ZR adalah panjang Rayleigh dalam meter, w0 adalah radius waist berkas pada intensitas turun menjadi 1/e² dari nilai sumbu dalam meter, dan λ0 adalah panjang gelombang laser dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZR = πw0²/λ0. Langkah 1: konversi w0 dan λ0 ke meter. Langkah 2: hitung πw0²/λ0 lalu bandingkan ZR dengan panjang interaksi yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk w0 = 30 μm dan λ0 = 0,8 μm, ZR = π(30 μm)²/(0,8 μm) ≈ 3,53 mm. Latihan: hitung ZR untuk w0 = 20 μm pada λ0 yang sama (Jawaban: sekitar 1,57 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi difraksi pada model berkas Gaussian ideal dan tidak membahas RF konvensional Buku 06.</p>
  <h4>Keterkaitan</h4><p>ZR pada 7C dibandingkan dengan Ld pada 7A dan Lpd pada 7B, sementara solusi pemanduan dibahas pada 7D dan pencocokan skala pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan diameter berkas sebagai w0 tanpa membaginya dua.</p>
  </details>
  <details>
  <summary><h3>C. Pemandu plasma kapiler (capillary discharge waveguide)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi kapiler pelepasan listrik dalam membentuk kanal plasma yang membantu menahan difraksi laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyebutkan parameter utama yang perlu dicocokkan saat memilih kapiler untuk panjang interaksi yang ditargetkan.</p>
  <h4>Poin bahasan</h4><p>Pelepasan listrik dalam kapiler dapat menghasilkan profil kerapatan plasma radial yang membentuk kanal pemandu bagi pulsa laser. Pemilihan radius kapiler, kondisi pelepasan, dan pencocokan waist perlu mempertimbangkan stabilitas kanal, kopling masuk, serta panjang interaksi yang diperlukan (Wilson, 2001, Ch. X).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapiler adalah saluran sempit tempat plasma dibentuk; radius kapiler dinyatakan dalam meter, panjang kapiler dalam meter, dan kerapatan elektron plasma dalam m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat skala dasar ialah Lkap ≥ Lint dan ZR bebas ≪ Lint bila pemanduan memang dibutuhkan. Langkah 1: tetapkan panjang interaksi Lint dari batas akselerasi yang relevan. Langkah 2: pilih panjang kapiler Lkap yang mencakup Lint, lalu evaluasi pencocokan waist dan kestabilan kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Lint yang ditargetkan 20 mm dan ZR bebas berkas hanya 3,5 mm, pilih kapiler dengan panjang aktif sekurangnya 20 mm; panjang 25 mm memberi margin geometris 5 mm untuk evaluasi eksperimen. Latihan: tentukan margin untuk kapiler 30 mm pada target 20 mm (Jawaban: 10 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pemanduan kapiler plasma, bukan konstruksi perangkat bertegangan tinggi atau RF konvensional Buku 06.</p>
  <h4>Keterkaitan</h4><p>Pemanduan pada 7D membantu mengatasi skala difraksi 7C agar panjang interaksi dapat dibandingkan dengan Ld pada 7A dan Lpd pada 7B serta dioptimalkan pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap kapiler otomatis menjamin pemanduan tanpa memeriksa pencocokan waist dan profil kanal.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi kerapatan plasma untuk menyamakan ketiga panjang skala</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun estimasi awal kerapatan dan waist agar panjang defasa, deplesi, dan difraksi berada pada orde yang sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melakukan pencocokan skala awal dengan rumus pendekatan dan menyatakan keterbatasan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Mencocokkan Ld, Lpd, dan ZR dapat membantu menghindari satu batas yang jauh lebih pendek daripada dua batas lainnya, tetapi tidak dengan sendirinya menjamin akselerasi optimal. Dalam pendekatan skala linear yang dipakai di bab ini, pencocokan Ld ≈ Lpd mengarah pada λp ≈ cτL, sedangkan waist dapat dipilih agar ZR mendekati panjang sasaran (Wilson, 2001, Ch. X).</p>
  <h4>Definisi &amp; notasi</h4><p>ne adalah kerapatan elektron dalam m⁻³, λp adalah panjang gelombang plasma dalam meter, τL adalah durasi pulsa dalam sekon, dan w0 adalah radius waist dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Ld ≈ λp³/λ0², Lpd ≈ (λp/λ0)²cτL, dan ZR = πw0²/λ0. Langkah 1: samakan Ld dan Lpd sehingga λp ≈ cτL, lalu tentukan ne dari ωp² = ne e²/(ε0 me) dan λp = 2πc/ωp. Langkah 2: pilih w0 = √(ZR λ0/π) untuk ZR sasaran yang mendekati dua skala lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil λ0 = 0,8 μm dan τL = 30 fs, sehingga cτL ≈ 9,0 μm; pencocokan memberi ne ≈ 1,36 × 10²⁴ m⁻³ atau 1,36 × 10¹⁸ cm⁻³. Estimasi Ld dan Lpd masing-masing sekitar 1,14 mm; untuk ZR ≈ 1,14 mm diperlukan w0 ≈ 17 μm. Latihan: jika τL dinaikkan menjadi 40 fs dengan λ0 tetap, tentukan λp dari pencocokan awal (Jawaban: sekitar 12 μm).</p>
  <h4>Batas Cakupan</h4><p>Pencocokan ini adalah estimasi awal berbasis model skala dan tidak mencakup optimasi nonlinear lengkap atau RF konvensional Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 7E menyatukan Ld dari 7A, Lpd dari 7B, ZR dari 7C, dan kebutuhan panduan kapiler dari 7D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan ketiga panjang skala tanpa memeriksa apakah asumsi model linear dan parameter pulsa tetap berlaku.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi kerapatan plasma untuk menyamakan ketiga panjang skala</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memadukan syarat L_dp, L_pd, dan Z_R agar satu tahap akselerator plasma bekerja optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih kerapatan elektron n_e yang menyetarakan panjang defasa dengan panjang deplesi laser.</p>
  <h4>Poin bahasan</h4><p>Optimasi tahap tunggal LWFA memilih kerapatan elektron n_e agar panjang defasa L_dp sebanding dengan panjang deplesi pompa L_pd dan panjang pemanduan kapiler melebihi keduanya. Dalam rezim bubble, perolehan energi per tahap meningkat ketika n_e diturunkan asalkan daya laser tetap memenuhi ambang self-focusing (Wilson, 2001, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>L_dp panjang defasa (m), L_pd panjang deplesi energi laser (m), Z_R panjang Rayleigh (m), n_e kerapatan elektron plasma (m^-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE ≈ e E_eff min(L_dp, L_pd); langkah 1 hitung L_dp dan L_pd dari n_e serta durasi pulsa, langkah 2 pilih batas terpendek dan periksa kecukupan panjang pemanduan kapiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: bila E_eff = 20 GV/m, L_dp = 10 cm, dan L_pd = 15 cm, maka energi dibatasi oleh L_dp sehingga ΔE ≈ 20 × 0,10 = 2,0 GeV. Latihan: hitung ΔE bila E_eff = 25 GV/m dan L_dp = 8 cm (Jawaban: 2,0 GeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menyintesis bahasan 7A hingga 7D dan menjembatani optimasi beam loading pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan panjang sel plasma melebihi L_dp tanpa tapering atau pemandu sehingga elektron justru melambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Beam Loading dan Kontrol Kualitas Berkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan dan kendali mutu berkas elektron dalam wakefield plasma, dari pengaruh muatan berkas pada medan akselerasi hingga variasi arah berkas antartembakan.</p>
  <details>
  <summary><h3>A. Efek medan ruang elektron terperangkap pada bentuk wakefield</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan profil wakefield akibat medan ruang dari elektron yang terperangkap dan bergerak bersama fase akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala panjang plasma dari kerapatan elektron dan menjelaskan bagaimana muatan berkas memodifikasi medan longitudinal wakefield.</p>
  <h4>Poin bahasan</h4><p>Kerapatan muatan berkas terperangkap dapat mengubah amplitudo dan bentuk medan longitudinal wakefield, sehingga responsnya bergantung pada muatan berkas relatif terhadap muatan plasma dalam volume interaksi. Panjang kulit plasma menentukan skala karakteristik struktur wakefield; untuk plasma elektron dingin, panjang itu adalah invers bilangan gelombang plasma (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>n_e adalah kerapatan elektron plasma dalam m⁻³; e adalah muatan elementer dalam C; ε₀ adalah permitivitas vakum dalam F/m; m_e adalah massa elektron dalam kg; ω_p adalah frekuensi sudut plasma dalam rad/s; k_p=ω_p/c adalah bilangan gelombang plasma dalam m⁻¹; k_p⁻¹ adalah panjang kulit plasma dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_p=√(n_e e²/(ε₀m_e)), k_p=ω_p/c, dan panjang kulit plasma ℓ_p=k_p⁻¹. Langkah 1: masukkan n_e=1,00×10²⁴ m⁻³ ke persamaan ω_p. Langkah 2: hitung ℓ_p=c/ω_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e=1,00×10²⁴ m⁻³, ω_p=5,64×10¹³ rad/s dan ℓ_p=2,998×10⁸/5,64×10¹³=5,32×10⁻⁶ m=5,32 µm. Latihan: jika kerapatan menjadi 4,00×10²⁴ m⁻³, tentukan ℓ_p (Jawaban: 2,66 µm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada modifikasi wakefield oleh elektron terperangkap dalam plasma dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 8B, yang membahas pemanfaatan modifikasi medan untuk mengurangi sebaran energi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap medan wakefield tidak berubah ketika muatan elektron terperangkap cukup besar untuk memengaruhi plasma.</p>
  </details>
  <details>
  <summary><h3>B. Perataan medan longitudinal untuk memperkecil energy spread</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaturan profil medan longitudinal sepanjang berkas agar elektron menerima pertambahan energi yang lebih seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan energi akibat gradien medan longitudinal residual dan mengaitkannya dengan energy spread yang ditimbulkan.</p>
  <h4>Poin bahasan</h4><p>Sebaran medan longitudinal sepanjang berkas menghasilkan perbedaan pertambahan energi antarelektron, yang dapat memperbesar energy spread keluaran. Beam loading dapat digunakan untuk membentuk medan yang lebih rata pada rentang fase yang ditempati berkas, tetapi hasilnya bergantung pada profil muatan dan kondisi plasma (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>E_z adalah medan listrik longitudinal dalam V/m; L adalah jarak interaksi dalam m; ΔW adalah perubahan energi dalam J atau eV; e adalah muatan elementer dalam C; energy spread adalah sebaran energi partikel dalam berkas, dinyatakan di sini sebagai perbedaan energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔW=e|ΔE_z|L, dengan hasil dalam joule; untuk elektron, energi dalam eV secara numerik sama dengan |ΔE_z|L jika medan dinyatakan dalam V/m dan panjang dalam m. Langkah 1: tentukan perubahan medan residual ΔE_z sepanjang berkas. Langkah 2: kalikan besar perubahan medan dengan panjang interaksi untuk memperoleh perbedaan energi dalam eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perubahan medan residual sepanjang berkas adalah 10,0 MV/m dan L=1,00 mm, maka ΔW/e=10,0×10⁶×1,00×10⁻³=1,00×10⁴ eV=10,0 keV. Latihan: berapa perbedaan energi jika ΔE_z=2,00 MV/m dan L=0,500 mm (Jawaban: 1,00 keV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perataan medan longitudinal wakefield plasma untuk mengurangi sebaran energi dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 8A menjelaskan perubahan bentuk wakefield yang menjadi dasar pengaturan medan pada subbab ini, sedangkan 8C membahas mutu transversal berkas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan medan akselerasi rata-rata dengan medan yang seragam di seluruh panjang berkas.</p>
  </details>
  <details>
  <summary><h3>C. Emittans transversal rendah dan ukuran spot mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan emittans ternormalisasi, fungsi beta berkas, dan ukuran spot pada bidang fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung emittans geometrik dan ukuran spot RMS dari emittans ternormalisasi, faktor relativistik, dan fungsi beta.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas dengan distribusi mendekati Gaussian dan emittans RMS, ukuran spot pada bidang tertentu terkait dengan emittans geometrik serta fungsi beta berkas. Emittans ternormalisasi membantu membandingkan mutu transversal berkas pada energi berbeda, dengan hubungan relativistik ε_n=β_rγ ε_geom (Wilson, 2001, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>ε_n adalah emittans ternormalisasi dalam m·rad; ε_geom adalah emittans geometrik RMS dalam m·rad; β_r=v/c dan γ=1/√(1−β_r²) adalah faktor relativistik tanpa satuan; β_f adalah fungsi beta pada bidang fokus dalam m; σ_x adalah ukuran spot RMS dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ε_geom=ε_n/(β_rγ) dan σ_x=√(ε_geomβ_f). Langkah 1: bagi ε_n dengan β_rγ untuk memperoleh ε_geom. Langkah 2: kalikan ε_geom dengan β_f lalu ambil akar kuadrat untuk memperoleh σ_x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ε_n=0,500 mm·mrad=5,00×10⁻⁷ m·rad, β_rγ=100 dan β_f=0,0100 m, diperoleh ε_geom=5,00×10⁻⁹ m·rad dan σ_x=√(5,00×10⁻¹¹ m²)=7,07 µm. Latihan: jika β_f=0,0400 m dengan parameter lain tetap, tentukan σ_x (Jawaban: 14,1 µm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada emittans dan ukuran spot berkas elektron dalam transportasi plasma dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi kendali mutu berkas setelah 8B membahas sebaran energi dan mengantar ke 8D mengenai muatan serta durasi berkas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai emittans ternormalisasi langsung dalam rumus σ_x=√(ε_geomβ_f) tanpa membaginya dengan β_rγ.</p>
  </details>
  <details>
  <summary><h3>D. Muatan berkas khas (pC hingga nC) dan durasi femtodetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan muatan, durasi RMS, dan arus puncak berkas elektron berwaktu femtodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung arus puncak berkas Gaussian dari muatan total dan durasi RMS dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Pada berkas Gaussian temporal, muatan total merupakan integral arus terhadap waktu dan arus puncak bergantung pada durasi RMS, bukan pada durasi penuh yang tidak didefinisikan. Muatan pC hingga nC yang terkonsentrasi dalam durasi femtodetik dapat menghasilkan arus puncak tinggi, sehingga profil temporal perlu dinyatakan secara eksplisit (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah muatan total dalam C; I(t) adalah arus dalam A; I_p adalah arus puncak dalam A; σ_t adalah durasi RMS temporal dalam s; t adalah waktu dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk profil Gaussian I(t)=I_p exp(−t²/(2σ_t²)), berlaku Q=I_p√(2π)σ_t. Langkah 1: ubah Q ke C dan σ_t ke s. Langkah 2: hitung I_p=Q/(√(2π)σ_t).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q=100 pC=1,00×10⁻¹⁰ C dan σ_t=5,00 fs=5,00×10⁻¹⁵ s, I_p=(1,00×10⁻¹⁰)/(2,5066×5,00×10⁻¹⁵)=7,98×10³ A=7,98 kA. Latihan: hitung I_p untuk Q=50,0 pC dan σ_t=10,0 fs (Jawaban: 1,99 kA).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada konversi muatan dan durasi berkas plasma menjadi arus puncak dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 8C membahas ukuran transversal berkas, sedangkan 8E membahas kestabilan arah berkas dari satu tembakan ke tembakan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghitung arus puncak Gaussian sebagai Q/σ_t tanpa faktor √(2π).</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas bidikan (pointing jitter) dari shot ke shot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran variasi sudut bidikan dan simpangan posisi berkas pada layar diagnostik antartembakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung simpangan RMS pada layar dari jarak layar dan jitter sudut RMS berkas.</p>
  <h4>Poin bahasan</h4><p>Jitter bidikan antartembakan dapat dikuantifikasi sebagai simpangan baku sudut atau posisi pusat berkas dari kumpulan tembakan. Untuk propagasi sudut kecil tanpa efek optik tambahan, simpangan posisi pada layar berjarak L dari titik acuan berbanding lurus dengan L dan simpangan sudut RMS (Wilson, 2001, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_θ adalah jitter sudut RMS dalam rad; σ_x adalah simpangan RMS posisi pusat berkas dalam m; L adalah jarak rambat dari titik acuan ke layar dalam m; pointing jitter adalah variasi arah bidikan berkas antartembakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_x=Lσ_θ untuk sudut kecil dan propagasi bebas. Langkah 1: ubah σ_θ dari mikroradian ke radian. Langkah 2: kalikan σ_θ dengan L untuk memperoleh simpangan posisi RMS pada layar.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada hubungan jitter sudut dan simpangan posisi berkas plasma dalam propagasi bebas dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian mutu berkas setelah 8D mengkuantifikasi muatan dan durasi, serta menggunakan parameter transversal yang diperkenalkan pada 8C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengalikan jarak layar dengan nilai sudut dalam mikroradian tanpa mengonversinya terlebih dahulu ke radian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Laser Chirped-Pulse Amplification (CPA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rantai CPA untuk menghasilkan pulsa laser ultracepat berdaya puncak tinggi, perlindungan kisi, medium Ti:Sapphire dan pemompaannya, kontras temporal, serta perkiraan kebutuhan listrik dan laju tembak tanpa membahas dinamika plasma target secara mendalam.</p>
  <details>
  <summary><h3>A. Prinsip stretcher, amplifier, dan compressor pulsa ultracepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan pelebaran temporal, penguatan energi, dan pemampatan kembali pulsa CPA serta hubungan antara durasi dan daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya puncak pulsa Gaussian dari energi dan durasi hasil kompresi serta membandingkannya dengan daya sebelum kompresi.</p>
  <h4>Poin bahasan</h4><p>Stretcher memberikan dispersi frekuensi agar komponen spektral tiba pada waktu berbeda, sehingga pulsa memanjang sebelum penguatan dan intensitas puncaknya berkurang. Compressor memberi dispersi berlawanan untuk memampatkan pulsa setelah penguatan; untuk bentuk Gaussian, daya puncak terkait energi dengan faktor durasi efektif 1,0645. (Wilson, 2001, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi pulsa dalam joule (J), τ adalah durasi pulsa intensitas FWHM dalam sekon (s), Pp adalah daya puncak dalam watt (W), dan CPA adalah chirped-pulse amplification.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa Gaussian, Pp = E/(1,0645τ). Langkah 1: masukkan E = 30 J dan τ = 30 fs = 30 × 10⁻¹⁵ s. Langkah 2: hitung Pp = 30/(1,0645 × 30 × 10⁻¹⁵) = 9,394 × 10¹⁴ W.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: pulsa Gaussian berenergi 30 J dan berdurasi 30 fs memiliki daya puncak 9,394 × 10¹⁴ W, atau 0,9394 PW. Latihan: jika energi tetap 30 J dan durasinya 60 fs, tentukan daya puncaknya (Jawaban: 4,697 × 10¹⁴ W, atau 0,4697 PW).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada fungsi stretcher, amplifier, compressor, dan perhitungan daya pulsa, bukan desain rinci kisi atau pengendalian dinamika plasma.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A menjadi dasar bagi 9B karena kompresi pulsa menentukan intensitas yang harus ditangani optik keluaran.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya puncak sebagai E/τ tanpa faktor bentuk Gaussian menghasilkan nilai sekitar 6,45% lebih tinggi daripada hasil dengan faktor 1,0645.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan kerusakan optik kisi difraksi pada daya petawatt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengendalian fluensi dan intensitas pada kisi kompresor sebagai langkah awal pencegahan kerusakan optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fluensi rata-rata pada apertur kisi dari energi pulsa dan luas area iluminasi serta membandingkannya dengan batas operasi yang ditetapkan fasilitas.</p>
  <h4>Poin bahasan</h4><p>Fluensi rata-rata kisi dihitung dari energi yang jatuh pada kisi dibagi luas iluminasi, tetapi nilai aman harus ditetapkan memakai ambang kerusakan yang terukur untuk komponen, panjang gelombang, durasi pulsa, dan kondisi permukaan yang digunakan. Pengurangan risiko juga memerlukan pemeriksaan kontaminasi, pengendalian ukuran berkas, dan pemantauan kerusakan, bukan hanya pengurangan daya puncak nominal. (Griffiths, 2008, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fluensi dalam joule per meter persegi (J/m²), E adalah energi pulsa dalam joule (J), A adalah luas iluminasi dalam meter persegi (m²), dan d adalah diameter berkas lingkaran dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk berkas lingkaran seragam, F = E/A dan A = π(d/2)². Langkah 1: untuk E = 30 J dan d = 0,50 m, hitung A = π(0,25)² = 0,19635 m². Langkah 2: hitung F = 30/0,19635 = 152,8 J/m² = 0,01528 J/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: energi 30 J yang tersebar seragam pada berkas berdiameter 0,50 m memberikan fluensi rata-rata 152,8 J/m² atau 0,01528 J/cm²; nilai ini belum menyatakan aman tanpa ambang kerusakan komponen yang tervalidasi. Latihan: hitung fluensi untuk energi 30 J dan diameter 0,25 m (Jawaban: 611,2 J/m² atau 0,06112 J/cm²).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya meliputi perhitungan fluensi dan prinsip pengurangan risiko kerusakan kisi, bukan spesifikasi ambang kerusakan produk tertentu atau prosedur operasi fasilitas.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menerapkan keluaran energi dari 9A dan menjadi kendala optik bagi sistem Ti:Sapphire pada 9C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya puncak petawatt dengan fluensi kisi mengabaikan luas berkas dan durasi pulsa, sehingga tidak memberikan ukuran paparan optik yang benar.</p>
  </details>
  <details>
  <summary><h3>C. Peran kristal Ti:Sapphire dan pompa dioda frekuensi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada Ti:Sapphire sebagai medium penguat pita lebar dan hubungan laju pompa dengan masukan energi serta panas yang harus dikelola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya pompa rata-rata dari energi pompa per tembakan dan laju pengulangan serta menafsirkan hasilnya dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Ti:Sapphire adalah medium penguat laser dengan pita gain lebar yang memungkinkan penguatan pulsa ultracepat, sedangkan energi yang tersimpan dan panas bergantung pada skema pompa serta efisiensi keseluruhan sistem. Pompa dioda dapat mendukung operasi berulang, tetapi frekuensi tembak saja tidak menentukan energi keluaran tanpa data energi pompa, efisiensi, dan pengelolaan termal. (Wilson, 2001, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Ep adalah energi pompa per tembakan dalam joule (J), f adalah laju pengulangan dalam hertz (Hz), Pp adalah daya optik pompa rata-rata dalam watt (W), dan Ti:Sapphire adalah kristal titanium-doped sapphire.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya optik pompa rata-rata adalah Pp = Ep f. Langkah 1: gunakan Ep = 20 J dan f = 10 Hz. Langkah 2: hitung Pp = 20 × 10 = 200 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: pompa optik 20 J per tembakan pada 10 Hz memasok daya rata-rata 200 W ke sistem; angka ini adalah daya optik pompa, bukan konsumsi listrik dinding. Latihan: untuk 8 J per tembakan pada 5 Hz, hitung daya rata-rata (Jawaban: 40 W).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada fungsi Ti:Sapphire, konsep pompa dioda, dan perhitungan daya rata-rata, bukan rancangan termal kristal atau detail rangkaian dioda.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C menggunakan kebutuhan penguatan dari 9A dan menyiapkan parameter energi rata-rata untuk estimasi listrik pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya optik pompa sama dengan daya listrik masukan mengabaikan rugi konversi dan beban tambahan sistem.</p>
  </details>
  <details>
  <summary><h3>D. Kontras temporal pulsa untuk mencegah pre-plasma merusak target</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rasio intensitas prepulsa terhadap puncak pulsa utama sebagai ukuran kontras temporal yang relevan bagi paparan awal target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah rasio kontras temporal menjadi intensitas prepulsa untuk nilai intensitas pulsa utama yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Kontras temporal menyatakan perbandingan intensitas pulsa utama terhadap intensitas pada bagian prepulsa atau pedestal pada waktu tertentu; prepulsa yang cukup kuat dapat mengubah permukaan target sebelum pulsa utama tiba. Penilaian risiko memerlukan kurva temporal terukur dan ambang respons target yang sesuai, sehingga rasio kontras saja tidak menetapkan kondisi bebas pre-plasma. (Griffiths, 2008, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>C adalah kontras intensitas tak berdimensi, Iutama adalah intensitas puncak pulsa utama dalam watt per meter persegi (W/m²), dan Iprep adalah intensitas prepulsa dalam W/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi kontras adalah C = Iutama/Iprep, sehingga Iprep = Iutama/C. Langkah 1: gunakan Iutama = 1,0 × 10²² W/m² dan C = 10¹⁰. Langkah 2: hitung Iprep = 1,0 × 10²²/10¹⁰ = 1,0 × 10¹² W/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: untuk intensitas utama 1,0 × 10²² W/m² dan kontras 10¹⁰, intensitas prepulsa adalah 1,0 × 10¹² W/m². Latihan: tentukan intensitas prepulsa jika intensitas utama 5,0 × 10²¹ W/m² dan kontras 10⁹ (Jawaban: 5,0 × 10¹² W/m²).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya meliputi definisi dan perhitungan kontras temporal, bukan simulasi interaksi laser-target atau penetapan ambang pembentukan plasma.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D menggunakan pulsa hasil kompresi 9A dan menetapkan kualitas temporal yang perlu dipertahankan saat operasi berulang pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Membaca kontras 10¹⁰ sebagai intensitas prepulsa sebesar sepuluh miliar kali intensitas utama membalik rasio yang didefinisikan.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi konsumsi energi listrik dan laju tembak (Hz)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi daya listrik rata-rata dari energi pulsa, frekuensi tembak, dan efisiensi listrik-ke-optik yang dinyatakan secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya optik rata-rata dan perkiraan daya listrik masukan untuk laju tembak tertentu dengan efisiensi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Daya optik rata-rata adalah energi keluaran per tembakan dikalikan laju pengulangan, sedangkan perkiraan daya listrik masukan diperoleh dengan membagi daya optik rata-rata dengan efisiensi listrik-ke-optik. Estimasi tersebut belum mencakup beban bantu seperti pendingin, vakum, kendali, dan keselamatan kecuali semuanya dimasukkan ke dalam batas efisiensi yang digunakan. (Wilson, 2001, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi optik per tembakan dalam joule (J), f adalah laju pengulangan dalam hertz (Hz), η adalah efisiensi listrik-ke-optik tak berdimensi, Popt adalah daya optik rata-rata dalam watt (W), dan Pin adalah daya listrik masukan dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Popt = Ef dan Pin = Popt/η. Langkah 1: untuk E = 30 J dan f = 0,10 Hz, hitung Popt = 30 × 0,10 = 3,0 W. Langkah 2: dengan η = 0,20, hitung Pin = 3,0/0,20 = 15 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: laser yang menghasilkan 30 J per tembakan pada 0,10 Hz dan memiliki efisiensi listrik-ke-optik 20% memerlukan perkiraan masukan 15 W untuk bagian konversi yang dimodelkan, belum termasuk beban bantu. Latihan: untuk E = 10 J, f = 2 Hz, dan η = 0,25, hitung Pin (Jawaban: Popt = 20 W dan Pin = 80 W).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada estimasi daya rata-rata ideal berbasis efisiensi yang diberikan, bukan pengukuran tagihan energi, desain catu daya, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 9E menggabungkan energi pulsa dari 9A dan laju pompa yang dibahas pada 9C untuk mengestimasi kebutuhan daya rata-rata.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan energi per pulsa dengan durasi pulsa untuk memperoleh daya rata-rata mengabaikan laju tembak; faktor yang benar adalah frekuensi pengulangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Target Plasma: Gas Jet, Gas Cell, dan Kapiler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan, pengendalian, pengukuran, dan pengulangan target plasma berbasis gas untuk eksperimen laser-plasma, bukan transportasi berkas atau desain sumber laser.</p>
  <details>
  <summary><h3>A. Supersonic gas jet untuk densitas seragam skala milimeter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada pembentukan jet supersonik dan estimasi densitas netral di wilayah interaksi berukuran milimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung densitas partikel dari tekanan stagnasi dan suhu, lalu menyatakan asumsi yang diperlukan agar densitas itu mewakili wilayah interaksi.</p>
  <h4>Poin bahasan</h4><p>Jet supersonik dibentuk dengan ekspansi gas melalui nosel, sedangkan profil densitas di wilayah interaksi bergantung pada geometri nosel, tekanan stagnasi, dan posisi terhadap nosel. Untuk estimasi awal gas ideal, densitas dapat dihitung dari tekanan dan suhu sebelum pengaruh ionisasi diperhitungkan (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>n₀ adalah densitas jumlah partikel netral dalam m⁻³, P adalah tekanan dalam Pa, kB = 1,380649 × 10⁻²³ J K⁻¹, dan T adalah suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>n₀ = P/(kB T). Langkah 1: ubah tekanan ke Pa dan suhu ke K; langkah 2: bagi P dengan hasil kali kB dan T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P = 30,0 kPa dan T = 300 K, n₀ = 30 000/(1,380649 × 10⁻²³ × 300) = 7,2423 × 10²⁴ m⁻³. Jawaban: densitas awal gas ideal adalah 7,2423 × 10²⁴ m⁻³; latihan, hitung n₀ pada 20,0 kPa dan 300 K (Jawaban: 4,8282 × 10²⁴ m⁻³).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup desain nosel rinci, dinamika ionisasi nonlinier, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar estimasi densitas untuk 10B dan memberi konteks sasaran pengukuran pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan densitas gas di ruang interaksi dengan densitas berdasarkan tekanan stagnasi tanpa memeriksa ekspansi dan lokasi pengukuran.</p>
  </details>
  <details>
  <summary><h3>B. Gas cell bertekanan terkontrol untuk eksperimen stabil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan sel gas tertutup dengan tekanan dan suhu terkendali untuk menyediakan kolom gas yang dapat diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan densitas gas dalam sel dari tekanan dan suhu serta membedakan kestabilan densitas dari kestabilan tekanan saja.</p>
  <h4>Poin bahasan</h4><p>Gas cell membatasi panjang interaksi dan dapat mengurangi perubahan profil longitudinal yang terjadi pada jet bebas, tetapi kebocoran, gradien suhu, dan kontaminasi tetap dapat mengubah densitas aktual. Persamaan gas ideal memberi estimasi awal yang harus disertai pencatatan tekanan dan suhu saat eksperimen (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah densitas jumlah gas dalam m⁻³, P adalah tekanan absolut dalam Pa, T adalah suhu gas dalam K, dan kB = 1,380649 × 10⁻²³ J K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = P/(kB T). Langkah 1: gunakan tekanan absolut, bukan tekanan ukur relatif; langkah 2: substitusikan P dan T dalam satuan SI untuk memperoleh n dalam m⁻³.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P = 25,0 kPa dan T = 293 K, n = 25 000/(1,380649 × 10⁻²³ × 293) = 6,1814 × 10²⁴ m⁻³. Jawaban: densitas gas ideal adalah 6,1814 × 10²⁴ m⁻³; latihan, hitung n pada 10,0 kPa dan 293 K (Jawaban: 2,4726 × 10²⁴ m⁻³).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain sistem vakum lengkap, komposisi campuran gas, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 10A memperkenalkan estimasi densitas yang juga dipakai di sini, sedangkan 10C membahas kapiler yang menggunakan geometri berbeda.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai tekanan relatif terhadap atmosfer seolah-olah tekanan absolut dalam perhitungan densitas.</p>
  </details>
  <details>
  <summary><h3>C. Kapiler kaca berisi hidrogen dengan lucutan tegangan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapiler kaca berisi hidrogen dan medan listrik rata-rata yang dihasilkan oleh beda potensial lucutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung medan listrik rata-rata sepanjang kapiler dari tegangan lucutan dan panjang elektroda, serta mengenali bahwa nilai itu bukan profil medan lokal.</p>
  <h4>Poin bahasan</h4><p>Lucutan tegangan tinggi pada hidrogen dapat membentuk kanal plasma di dalam kapiler, sementara geometri elektroda dan kondisi dinding memengaruhi distribusi medan serta kestabilan lucutan. Rasio tegangan terhadap jarak hanya memberikan medan rata-rata, bukan medan lokal di dekat elektroda (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ē adalah medan listrik rata-rata dalam V m⁻¹, V adalah beda potensial dalam V, dan L adalah jarak antarelektroda dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ē = V/L. Langkah 1: ubah panjang kapiler ke meter; langkah 2: bagi beda potensial dengan panjang tersebut untuk memperoleh medan rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V = 20,0 kV dan L = 5,00 mm, Ē = 20 000/0,00500 = 4,00 × 10⁶ V m⁻¹. Jawaban: medan rata-ratanya 4,00 MV m⁻¹; latihan, tentukan Ē untuk 15,0 kV sepanjang 3,00 mm (Jawaban: 5,00 × 10⁶ V m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kapiler kaca berisi hidrogen dan estimasi medan rata-rata, tidak mencakup rancangan catu daya tegangan tinggi atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 10B membahas pengurungan gas dalam sel, sedangkan 10D membahas pengukuran densitas plasma yang terbentuk.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut V/L sebagai medan lokal seragam tanpa memperhitungkan efek tepi dan geometri elektroda.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran profil densitas plasma dengan interferometri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada hubungan pergeseran fase interferometri dengan densitas elektron terintegrasi sepanjang garis pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran fase akibat plasma seragam dari panjang gelombang probe, densitas elektron, dan panjang lintasan.</p>
  <h4>Poin bahasan</h4><p>Pada pendekatan plasma tak magnetik dan lemah, pergeseran fase berhubungan dengan integral densitas elektron sepanjang lintasan probe, sehingga satu pengukuran fase tidak langsung memberikan profil tiga dimensi. Rekonstruksi profil memerlukan informasi geometri atau pengukuran dari beberapa garis pandang (Griffiths, 2008, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>|Δφ| adalah besar pergeseran fase dalam radian, re = 2,8179403262 × 10⁻¹⁵ m adalah jari-jari klasik elektron, λ adalah panjang gelombang probe dalam m, ne adalah densitas elektron dalam m⁻³, dan L adalah panjang lintasan plasma dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>|Δφ| = re λ ∫ne dz; untuk plasma seragam, |Δφ| = re λ ne L. Langkah 1: pastikan λ dan L dalam meter serta ne dalam m⁻³; langkah 2: kalikan re, λ, ne, dan L untuk memperoleh fase dalam radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 800 nm, ne = 1,00 × 10²⁴ m⁻³, dan L = 1,00 mm, |Δφ| = (2,8179403262 × 10⁻¹⁵)(8,00 × 10⁻⁷)(1,00 × 10²⁴)(1,00 × 10⁻³) = 2,25435 rad. Jawaban: pergeseran fase ideal adalah 2,25435 rad; latihan, hitung fase untuk ne = 5,00 × 10²³ m⁻³ dengan λ dan L yang sama (Jawaban: 1,12718 rad).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rekonstruksi tomografi lengkap, koreksi diagnostik seluruh instrumen, atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 10A sampai 10C menjelaskan target yang densitasnya diukur, sedangkan 10E membahas pengulangan target pada laju tinggi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menggunakan panjang lintasan dalam milimeter tanpa mengubahnya ke meter saat menghitung fase.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan pengulangan target pada laju repetisi kilohertz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas waktu pemulihan target gas antara tembakan berulang pada laju repetisi kilohertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung interval antartembakan dan jarak pemulihan aliran gas selama interval tersebut.</p>
  <h4>Poin bahasan</h4><p>Pada laju repetisi tinggi, target harus kembali ke keadaan yang dapat diterima sebelum tembakan berikutnya, sehingga waktu alir, pemulihan tekanan, dan beban gas perlu dievaluasi bersama. Estimasi jarak aliran selama interval tembakan merupakan pemeriksaan awal dan tidak menggantikan pengukuran profil target (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah laju repetisi dalam Hz, Δt adalah interval antartembakan dalam s, u adalah laju aliran karakteristik dalam m s⁻¹, dan d adalah jarak aliran dalam m selama satu interval.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt = 1/f dan d = uΔt = u/f. Langkah 1: hitung interval dengan membalik laju repetisi; langkah 2: kalikan interval dengan laju aliran untuk memperoleh jarak aliran karakteristik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 1,00 kHz = 1 000 Hz dan u = 500 m s⁻¹, Δt = 1/1 000 = 0,00100 s dan d = 500 × 0,00100 = 0,500 m. Jawaban: intervalnya 1,00 ms dan jarak aliran idealnya 0,500 m; latihan, tentukan interval pada 2,00 kHz (Jawaban: 0,500 ms).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada estimasi waktu dan jarak pemulihan aliran gas, tidak mencakup optimasi sistem vakum lengkap atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 10A sampai 10D menyediakan konteks pembentukan dan diagnosis target, sedangkan subbab ini menilai kesiapan target untuk tembakan berulang.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap jarak u/f menjamin pemulihan densitas tanpa mengukur gangguan tekanan dan dinamika aliran setelah tembakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagnostik Berkas Elektron dan Radiasi Sekunder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran energi, profil, muatan, durasi, dan emisi radiasi sekunder dari berkas elektron relativistik pada akselerator plasma, tanpa mengembangkan rancangan akselerator.</p>
  <details>
  <summary><h3>A. Spektrometer magnetik dipol untuk mengukur energi GeV</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penentuan momentum dan energi elektron dari pembelokan lintasan dalam medan magnet dipol serta batas resolusi akibat ukuran berkas dan celah spektrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung momentum elektron dari kuat medan dan jari-jari lintasan, lalu memperoleh energi total relativistik dalam GeV.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan lintasan melingkar, medan dipol memberi kekakuan magnetik Bρ yang menghubungkan momentum partikel dengan jari-jari kelengkungan lintasan. Pengukuran energi memerlukan kalibrasi medan dan geometri layar, serta koreksi terhadap sebaran sudut dan ukuran sumber berkas (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>B adalah induksi magnetik dalam tesla (T), ρ adalah jari-jari kelengkungan dalam meter (m), p adalah momentum dalam GeV/c, E adalah energi total dalam GeV, dan m_e c² = 0,000510999 GeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>p[GeV/c] = 0,299792458 B[T]ρ[m]; E[GeV] = √((pc)² + (m_e c²)²). Langkah 1: kalibrasikan B dan tentukan ρ dari posisi berkas pada layar. Langkah 2: hitung p dari persamaan kekakuan magnetik, lalu hitung E dengan relasi relativistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: elektron memiliki p = 1,000 GeV/c pada spektrometer dengan B = 1,000 T, sehingga ρ = 1,000/(0,299792458 × 1,000) = 3,335640952 m. Energi totalnya E = √(1,000² + 0,000510999²) = 1,0000001306 GeV. Latihan: hitung p untuk B = 0,800 T dan ρ = 2,000 m (Jawaban: 0,479667933 GeV/c).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada analisis energi berkas elektron plasma dengan dipol dan tidak membahas rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar energi untuk menafsirkan profil pada 11B dan spektrum radiasi pada 11E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai posisi berkas pada layar sebagai ρ tanpa memperhitungkan jarak layar, sudut keluar dipol, dan geometri lintasan.</p>
  </details>
  <details>
  <summary><h3>B. Layar sintilator Lanex dan kamera CCD untuk profil berkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pencitraan distribusi transversal berkas elektron pada layar Lanex, termasuk kalibrasi skala piksel dan konversi intensitas menjadi profil spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah lebar profil dalam piksel menjadi simpangan baku dan lebar penuh setengah maksimum dalam milimeter setelah kalibrasi skala citra.</p>
  <h4>Poin bahasan</h4><p>Layar Lanex mengubah energi yang dideposisikan elektron menjadi cahaya, sedangkan kamera CCD merekam intensitas cahaya sebagai fungsi posisi. Ukuran citra harus dikalibrasi terhadap skala objek dan respons kamera, serta pengukuran perlu menghindari saturasi dan mengendalikan cahaya latar (Knoll, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>x adalah koordinat melintang dalam meter (m), s adalah skala citra dalam meter per piksel (m/piksel), σ_x adalah simpangan baku profil Gaussian dalam meter (m), dan FWHM adalah lebar penuh setengah maksimum dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_x = sσ_pix; FWHM = 2√(2 ln 2)σ_x ≈ 2,354820045σ_x. Langkah 1: ambil citra tanpa saturasi, kurangi latar, lalu kalibrasikan s menggunakan ukuran piksel dan pembesaran optik. Langkah 2: cocokkan profil intensitas dengan Gaussian untuk memperoleh σ_pix, lalu hitung σ_x dan FWHM.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: skala citra s = 50,0 µm/piksel dan hasil pencocokan Gaussian memberi σ_pix = 4,00 piksel. Maka σ_x = 50,0 × 4,00 = 200 µm = 0,200 mm dan FWHM = 2,354820045 × 0,200 = 0,470964009 mm. Latihan: untuk σ_pix = 6,00 piksel pada skala yang sama, hitung σ_x (Jawaban: 0,300 mm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengukuran profil transversal dengan Lanex dan CCD, bukan rekonstruksi distribusi fase ruang lengkap atau rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai energi yang dapat diperoleh pada 11A dan menyediakan ukuran berkas yang relevan untuk interpretasi radiasi pada 11E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan lebar citra dalam piksel dengan ukuran berkas tanpa mengalikan skala spasial hasil kalibrasi.</p>
  </details>
  <details>
  <summary><h3>C. Integrated Current Transformer (ICT) untuk muatan total</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran muatan total per berkas menggunakan transformer arus terintegrasi dan integrasi sinyal keluarannya terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung muatan berkas dari bentuk gelombang ICT yang telah dikalibrasi dengan impedansi dan respons waktu sistem.</p>
  <h4>Poin bahasan</h4><p>ICT menghasilkan sinyal yang berkaitan dengan arus berkas; muatan diperoleh dengan mengintegrasikan arus terhadap waktu atau mengintegrasikan tegangan keluaran setelah memperhitungkan transfer impedansi dan kalibrasi perangkat. Integrasi yang benar harus mencakup keseluruhan pulsa serta memperhitungkan offset dasar dan respons frekuensi rangkaian (Knoll, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah muatan dalam coulomb (C), I(t) adalah arus dalam ampere (A), V(t) adalah tegangan dalam volt (V), R adalah impedansi ekuivalen dalam ohm (Ω), dan t adalah waktu dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = ∫I(t)dt; untuk beban resistif dengan V(t) = RI(t), Q = (1/R)∫V(t)dt. Langkah 1: kurangi offset dasar dari rekaman tegangan dan tentukan jendela yang mencakup seluruh pulsa. Langkah 2: integrasikan V(t) pada jendela tersebut dan bagi hasilnya dengan R yang telah dikalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pembacaan muatan total dengan ICT untuk berkas elektron plasma dan tidak membahas rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Muatan pada 11C melengkapi profil spasial 11B dan membantu menormalisasi pengukuran radiasi pada 11D serta 11E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengintegrasikan tegangan tanpa membagi dengan impedansi atau transfer impedansi yang sesuai dengan kalibrasi ICT.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran durasi femtodetik dengan radiasi transisi koheren</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penaksiran durasi pulsa elektron melalui spektrum radiasi transisi koheren dan faktor bentuk longitudinal berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menaksir durasi RMS pulsa Gaussian dari frekuensi spektral yang berkaitan dengan faktor bentuk terukur, dengan menyatakan asumsi modelnya.</p>
  <h4>Poin bahasan</h4><p>Radiasi transisi koheren muncul ketika panjang gelombang radiasi sebanding dengan atau lebih panjang daripada skala longitudinal berkas, sehingga kontribusi medan dari elektron tidak lagi sekadar menjumlah secara tak berkorelasi. Untuk profil Gaussian, faktor bentuk spektral menghubungkan spektrum terukur dengan durasi RMS, tetapi interpretasinya bergantung pada koreksi respons instrumen dan model profil (Griffiths, 2008, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_t adalah durasi RMS pulsa dalam sekon (s), f adalah frekuensi dalam hertz (Hz), ω = 2πf adalah frekuensi sudut dalam radian per sekon, dan |F(ω)|² adalah kuadrat magnitudo faktor bentuk longitudinal tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk profil Gaussian, |F(ω)|² = exp(−ω²σ_t²), sehingga σ_t = √(−ln|F(ω)|²)/ω. Langkah 1: koreksi spektrum terhadap respons detektor dan spektrum transisi tak koheren, lalu tentukan |F|² pada frekuensi f. Langkah 2: hitung ω = 2πf dan masukkan |F|² ke persamaan untuk memperoleh σ_t; konversi ke FWHM memakai 2,354820045σ_t bila profil Gaussian.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada inferensi durasi dari radiasi transisi koheren untuk berkas plasma dan tidak membahas rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Durasi hasil 11D melengkapi muatan pada 11C dan menjadi pembanding untuk karakterisasi radiasi sekunder pada 11E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan σ_t dengan FWHM tanpa faktor konversi 2,354820045 untuk profil Gaussian.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan spektrum betatron dan emisi sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pencatatan spektrum foton betatron dan penentuan energi foton sinar-X dari panjang gelombang atau posisi spektral terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi panjang gelombang sinar-X terukur menjadi energi foton dan mengidentifikasi batas interpretasi spektrum yang dipengaruhi respons detektor.</p>
  <h4>Poin bahasan</h4><p>Elektron yang mengalami osilasi transversal dalam medan plasma dapat memancarkan radiasi betatron dengan spektrum sinar-X yang perlu diukur memakai detektor dan filter yang karakteristik respons energinya diketahui. Konversi panjang gelombang menjadi energi foton memberi skala energi spektral, tetapi penentuan spektrum sumber memerlukan koreksi respons detektor, transmisi filter, dan efisiensi pengumpulan (Knoll, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_γ adalah energi foton dalam joule (J) atau elektronvolt (eV), λ adalah panjang gelombang dalam meter (m), h = 6,62607015 × 10⁻³⁴ J s adalah konstanta Planck, c = 299792458 m/s adalah laju cahaya dalam vakum, dan hc = 1,239841984 × 10⁻⁶ eV m.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_γ = hc/λ; dalam satuan praktis E_γ[keV] = 1,239841984/λ[nm]. Langkah 1: kalibrasikan skala spektrum terhadap panjang gelombang dan koreksi sinyal terhadap latar serta respons detektor. Langkah 2: konversi setiap λ terukur menjadi E_γ dengan persamaan tersebut dan laporkan rentang energi beserta ketidakpastian kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengukuran spektrum betatron dan konversi energi foton sinar-X, bukan desain sumber sinar-X atau rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai energi dan profil pada 11A serta 11B sebagai konteks, dan melengkapi karakterisasi durasi koheren pada 11D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menafsirkan hitungan mentah detektor sebagai spektrum foton sumber tanpa mengoreksi respons energi detektor dan transmisi filter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sumber Radiasi Berbasis Plasma: Betatron dan Compton</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembangkitan, karakterisasi, dan pemanfaatan sinar-X serta gamma dari interaksi elektron relativistik dengan plasma dan medan laser, tanpa merinci desain akselerator RF konvensional.</p>
  <details>
  <summary><h3>A. Gerakan osilasi transversal (betatron) menghasilkan sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana gaya pemulih kanal plasma membuat elektron relativistik berosilasi transversal dan memancarkan radiasi betatron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton kritis dari faktor Lorentz, kerapatan plasma, dan amplitudo osilasi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kanal ion seragam, elektron berosilasi pada frekuensi betatron sudut ωβ = ωp/√(2γ), dengan ωp² = ne²/(ε0m). Percepatan transversal menghasilkan radiasi sinkrotron-like; energi foton kritis bertambah sebanding dengan γ², kerapatan elektron, dan amplitudo osilasi (Griffiths, 2008, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>γ adalah faktor Lorentz tanpa satuan; ωβ dan ωp dalam rad s⁻¹; ne adalah kerapatan elektron dalam m⁻³; rβ adalah amplitudo osilasi dalam m; e adalah muatan elementer dalam C; ε0 dalam F m⁻¹; m adalah massa elektron dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ec[keV] = 5,24 × 10⁻²⁴ γ² ne[cm⁻³] rβ[μm]. Langkah 1: ubah ne ke cm⁻³ dan rβ ke μm; Langkah 2: substitusikan keduanya bersama γ ke persamaan untuk memperoleh Ec.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ = 1000, ne = 1,00 × 10¹⁹ cm⁻³, dan rβ = 1,00 μm, Ec = 5,24 × 10⁻²⁴ × 10⁶ × 10¹⁹ × 1 = 52,4 keV. Latihan: hitung Ec untuk γ = 500, ne = 1,00 × 10¹⁸ cm⁻³, dan rβ = 2,00 μm (Jawaban: 2,62 keV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada osilasi elektron dan emisi betatron dalam kanal plasma, bukan pada rincian pembentukan kanal atau injeksi berkas.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 12B yang membahas spektrum dan ukuran sumber radiasi betatron.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi kritis dengan energi maksimum foton adalah keliru karena Ec menandai skala spektral, bukan batas energi yang tajam.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum kritis radiasi betatron dan ukuran sumber mikrometer</h3></summary>
  <p><strong>Catatan:</strong> Bahas makna energi kritis dalam spektrum betatron dan cara menghubungkan divergensi radiasi dengan ukuran sumber efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala ukuran sumber dari panjang gelombang, jarak rambat, dan sudut divergensi yang terukur.</p>
  <h4>Poin bahasan</h4><p>Spektrum betatron bersifat kontinu dan energi kritisnya membagi distribusi spektral ke skala energi yang dominan, bukan menghasilkan satu garis monokromatik. Untuk estimasi geometri berkas, ukuran sumber efektif dapat diturunkan dari lebar berkas pada detektor dan sudut divergensi, dengan asumsi propagasi paraaksial (Griffiths, 2008, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>σs adalah simpangan baku ukuran sumber dalam m; σd adalah simpangan baku lebar berkas pada detektor dalam m; L adalah jarak sumber-detektor dalam m; σθ adalah simpangan baku sudut divergensi dalam rad; Ec adalah energi kritis dalam J atau keV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumber Gaussian dan propagasi bebas, σd² = σs² + (Lσθ)², sehingga σs = √[σd² − (Lσθ)²]. Langkah 1: samakan satuan σd dan Lσθ dalam m; Langkah 2: hitung akar kuadrat selisih kuadrat untuk memperoleh ukuran sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika σd = 30,0 μm, L = 1,00 m, dan σθ = 20,0 μrad, maka Lσθ = 20,0 μm dan σs = √(30,0² − 20,0²) μm = √500 μm = 22,360679775 μm, atau 22,4 μm pada tiga angka penting. Latihan: untuk σd = 25,0 μm dengan Lσθ = 15,0 μm, tentukan σs (Jawaban: 20,0 μm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas interpretasi spektrum dan estimasi ukuran sumber, bukan rekonstruksi tomografi atau kalibrasi lengkap detektor sinar-X.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 12A dan menyiapkan perbandingan dengan sumber gamma Compton pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan lebar propagasi secara linear dari lebar detektor, alih-alih mengurangkan kuadrat simpangan baku, menghasilkan ukuran sumber yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Compton terbalik untuk sinar gamma kuasi-monokromatik</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pemindahan energi dari foton laser ke elektron relativistik melalui hamburan Compton terbalik dan faktor yang menentukan lebar spektrum gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton hambur balik dengan koreksi recoil untuk parameter elektron dan laser yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk tumbukan kepala-ke-kepala dalam rezim linear, energi foton yang terhambur balik mendekati Eγ = 4γ²εL/[1 + 4γεL/(mec²)], dengan εL energi foton laser dan me massa elektron. Sebaran energi elektron, sudut pengamatan, dan recoil memengaruhi lebar serta posisi spektrum gamma, sehingga keluaran kuasi-monokromatik memerlukan kendali kondisi berkas (Griffiths, 2008, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Eγ adalah energi foton gamma dalam eV; γ adalah faktor Lorentz; εL adalah energi foton laser dalam eV; me adalah massa elektron dalam kg; c adalah laju cahaya dalam m s⁻¹; mec² = 510998,95 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = 4γ²εL/[1 + 4γεL/(mec²)]. Langkah 1: hitung parameter recoil x = 4γεL/(mec²); Langkah 2: hitung 4γ²εL/(1 + x) dengan satuan energi yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ = 1000 dan εL = 1,00 eV, x = 4000/510998,95 = 0,007827... dan Eγ = 4,00 × 10⁶/1,007827... = 3,9689 × 10⁶ eV, atau 3,97 MeV. Latihan: untuk γ = 500 dengan foton laser 1,00 eV, hitung energi hambur balik memakai koreksi recoil (Jawaban: 997 keV, dibulatkan menjadi tiga angka penting).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada hamburan Compton terbalik linear, bukan produksi gamma melalui reaksi nuklir atau proses hamburan nonlinear intensitas tinggi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan sumber betatron pada 12B dan terkait dengan syarat kualitas berkas untuk FEL pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan Eγ = 4γ²εL tanpa memeriksa parameter recoil dapat melebihkan energi foton saat koreksi recoil tidak dapat diabaikan.</p>
  </details>
  <details>
  <summary><h3>D. Menuju Free-Electron Laser (FEL) skala meja laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Tinjau syarat resonansi FEL dan tantangan penggunaan berkas elektron plasma berenergi tinggi untuk perangkat undulator kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gelombang resonansi undulator dari periode undulator, faktor Lorentz, dan parameter undulator.</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang resonansi FEL dalam geometri undulator planar ditentukan oleh energi elektron serta periode dan parameter undulator, λr = λu(1 + K²/2)/(2γ²). Ukuran perangkat yang ringkas tidak dengan sendirinya menjamin operasi FEL: emitan, sebaran energi, arus puncak, sinkronisasi, dan panjang interaksi juga harus memenuhi kebutuhan penguatan koheren (Griffiths, 2008, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>λr adalah panjang gelombang resonansi dalam m; λu adalah periode undulator dalam m; K adalah parameter undulator tanpa satuan; γ adalah faktor Lorentz elektron.</p>
  <h4>Rumus &amp; prosedur</h4><p>λr = λu(1 + K²/2)/(2γ²). Langkah 1: hitung faktor 1 + K²/2; Langkah 2: kalikan dengan λu lalu bagi dengan 2γ² untuk memperoleh λr.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λu = 1,00 mm, K = 1,00, dan γ = 2000, λr = (1,00 × 10⁻³ m)(1,50)/(2 × 2000²) = 1,50 × 10⁻³/8,00 × 10⁶ m = 1,875 × 10⁻¹⁰ m = 0,1875 nm. Latihan: hitung λr untuk λu = 1,00 mm, K = 0,00, dan γ = 1000 (Jawaban: 0,500 nm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas resonansi dan kendala FEL berbasis berkas plasma, bukan perancangan rinci undulator atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini bertolak dari kebutuhan kualitas berkas yang disinggung pada 12C dan mengantar ke pemanfaatan radiasi pada 12E.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor (1 + K²/2) pada undulator planar menyebabkan panjang gelombang resonansi terhitung terlalu pendek ketika K tidak nol.</p>
  </details>
  <details>
  <summary><h3>E. Pencitraan kontras fasa resolusi tinggi untuk biomedis</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pemanfaatan koherensi spasial sinar-X plasma untuk mengubah pergeseran fasa menjadi kontras citra jaringan lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengestimasi skala Fresnel dari panjang gelombang dan jarak propagasi untuk menilai rancangan pencitraan kontras fasa.</p>
  <h4>Poin bahasan</h4><p>Pada energi sinar-X yang sama, indeks bias jaringan umumnya berbeda sedikit dari satu, sehingga pergeseran fasa dapat memberi kontras jaringan lunak yang tidak tampak jelas pada pencitraan absorpsi saja. Dalam geometri propagasi bebas, skala Fresnel karakteristik diperkirakan dengan ℓF = √(λz), tetapi resolusi citra aktual juga dibatasi ukuran sumber, detektor, dan geometri sistem (Knoll, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ℓF adalah skala Fresnel dalam m; λ adalah panjang gelombang sinar-X dalam m; z adalah jarak propagasi dalam m; E adalah energi foton dalam J atau eV; h adalah konstanta Planck dalam J s; c adalah laju cahaya dalam m s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = hc/E dan ℓF = √(λz). Langkah 1: ubah energi foton ke J lalu hitung λ; Langkah 2: kalikan λ dengan z dan ambil akar kuadrat untuk memperoleh skala Fresnel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E = 20,0 keV = 3,204353268 × 10⁻¹⁵ J dan z = 1,00 m, λ = hc/E = 6,1992 × 10⁻¹¹ m dan ℓF = √(6,1992 × 10⁻¹¹ m²) = 7,8735 μm, atau 7,87 μm pada tiga angka penting. Latihan: untuk energi yang sama dan z = 0,250 m, hitung ℓF (Jawaban: 3,94 μm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas dasar kontras fasa dan skala Fresnel untuk pencitraan biomedis, bukan protokol klinis atau penetapan dosis pasien.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 12 dengan aplikasi radiasi yang dibahas pada 12A hingga 12D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap skala Fresnel sama dengan resolusi akhir citra mengabaikan batas resolusi detektor, ukuran sumber, dan geometri pencitraan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Staging Multi-Tahap Menuju Energi TeV</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas praktis energi satu tahap serta syarat fisika, penyelarasan, injeksi, dan sinkronisasi yang menentukan kelayakan staging plasma hingga energi TeV.</p>
  <details>
  <summary><h3>A. Mengapa Satu Tahap Plasma Terbatas pada Skala 10 GeV</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keterbatasan panjang akselerasi efektif akibat deplesi laser, dephasing, dan mutu berkas, bukan pada batas energi universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi tambahan dari gradien dan panjang tahap serta menjelaskan mengapa nilai sekitar 10 GeV merupakan skala desain praktis, bukan batas fundamental.</p>
  <h4>Poin bahasan</h4><p>Energi tambahan ideal berkas memenuhi ΔE ≈ eG L, tetapi panjang efektif L dibatasi oleh deplesi laser, dephasing, dan kendali mutu berkas. Pada G = 100 GV/m dan L = 0,10 m, kenaikan energi ideal adalah 10 GeV, sebelum rugi dan ketidakseragaman medan diperhitungkan (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE adalah kenaikan energi partikel dalam joule atau elektronvolt; e = 1,602 176 634 × 10⁻¹⁹ C adalah muatan elementer; G adalah gradien akselerasi dalam V/m; L adalah panjang interaksi dalam m; dephasing ialah pergeseran fase partikel relatif terhadap gelombang akselerasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = eGL. Langkah 1: kalikan G dalam V/m dengan L dalam m untuk memperoleh tegangan GL dalam V. Langkah 2: untuk elektron, nilai kenaikan energi dalam eV sama dengan GL dalam V.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: G = 100 GV/m dan L = 0,10 m, sehingga ΔE = 100 × 0,10 GeV = 10 GeV. Jawaban: kenaikan energi ideal 10 GeV. Latihan: berapa kenaikan energi ideal pada G = 80 GV/m dan L = 0,125 m? (Jawaban: 10 GeV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain rinci laser penggerak atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 13B yang membahas penggabungan tahap serta 13E yang membahas sinkronisasi waktunya.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 10 GeV sebagai batas fundamental satu tahap keliru karena energi yang tercapai bergantung pada gradien, panjang efektif, deplesi, dephasing, dan kondisi berkas.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan Penyelarasan Laser dan Berkas Antar Modul Plasma</h3></summary>
  <p><strong>Catatan:</strong> Membahas toleransi posisi, sudut, dan ukuran berkas saat keluaran satu modul dicocokkan dengan sumbu modul berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran melintang akibat galat sudut dan menentukan apakah pergeseran itu berada di bawah toleransi posisi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Galat posisi dan sudut dapat menggeser berkas dari sumbu plasma tahap berikutnya, sehingga mengurangi tumpang tindih dengan wilayah akselerasi dan meningkatkan kehilangan partikel. Untuk sudut kecil, pergeseran sepanjang jarak antarmodul didekati oleh x ≈ dθ, dengan θ dalam radian (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>x adalah pergeseran melintang dalam m; d adalah jarak propagasi atau jarak antarmodul dalam m; θ adalah galat sudut dalam radian; penyelarasan berarti penempatan sumbu laser dan berkas pada sumbu desain modul.</p>
  <h4>Rumus &amp; prosedur</h4><p>x ≈ dθ. Langkah 1: ubah θ dari mikroradian menjadi radian dengan mengalikan 10⁻⁶. Langkah 2: kalikan sudut dalam radian dengan d dalam m untuk memperoleh x dalam m.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: d = 0,50 m dan θ = 20 µrad = 20 × 10⁻⁶ rad, sehingga x ≈ 0,50 × 20 × 10⁻⁶ m = 10 × 10⁻⁶ m = 10 µm. Jawaban: pergeseran 10 µm. Latihan: untuk d = 0,30 m dan θ = 10 µrad, berapa x? (Jawaban: 3 µm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada penyelarasan geometris antarmodul plasma dan tidak merancang sistem optik atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 13A menjelaskan alasan perlunya beberapa tahap, sedangkan 13C membahas salah satu pendekatan injeksi di antarmuka tahap.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan jarak dalam sentimeter langsung dengan sudut dalam mikroradian tanpa konversi satuan menghasilkan pergeseran yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Peran Cermin Plasma Ultra-Tipis untuk Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cermin plasma ultra-tipis sebagai antarmuka yang dapat memantulkan pulsa laser dan, pada konfigurasi tertentu, membantu memasukkan partikel ke fase akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intensitas terpantul dari reflektivitas dan intensitas datang, serta membedakan fungsi optik cermin dari mekanisme injeksi partikel.</p>
  <h4>Poin bahasan</h4><p>Cermin plasma terbentuk ketika pulsa laser berintensitas tinggi mengionisasi permukaan tipis sehingga permukaan tersebut bertindak sebagai pemantul dinamis; konfigurasi injeksi bergantung pada geometri dan kondisi pulsa. Reflektivitas saja tidak membuktikan bahwa partikel telah terinjeksi, sehingga fase dan distribusi momentum partikel perlu dinilai terpisah (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah reflektivitas tak berdimensi antara 0 dan 1; Iᵢ adalah intensitas datang dalam W/m²; Iᵣ adalah intensitas terpantul dalam W/m²; cermin plasma ultra-tipis ialah lapisan tipis yang terionisasi dan berperilaku sebagai permukaan pemantul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iᵣ = R Iᵢ. Langkah 1: nyatakan R sebagai pecahan, bukan persen. Langkah 2: kalikan R dengan Iᵢ untuk memperoleh intensitas terpantul dalam W/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: R = 0,80 dan Iᵢ = 1,0 × 10²⁰ W/m², sehingga Iᵣ = 0,80 × 1,0 × 10²⁰ = 8,0 × 10¹⁹ W/m². Jawaban: intensitas terpantul 8,0 × 10¹⁹ W/m². Latihan: jika R = 0,60 dan Iᵢ = 2,0 × 10²⁰ W/m², berapa Iᵣ? (Jawaban: 1,2 × 10²⁰ W/m².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip cermin plasma dan kaitannya dengan injeksi saja, bukan optimasi eksperimental rinci atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 13B membahas penyelarasan antarmodul, sedangkan 13D beralih pada perbedaan respons rongga plasma terhadap positron.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh cahaya terpantul otomatis menghasilkan injeksi partikel keliru karena injeksi juga mensyaratkan partikel masuk pada fase dan lintasan yang tepat.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Akselerasi Positron dalam Rongga Plasma Kosong</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa medan fokus yang menguntungkan elektron dalam rongga ion kosong tidak otomatis memberikan fokus stabil bagi positron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah gaya listrik pada positron dan elektron dari tanda muatan serta medan listrik yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Dalam rongga ion kosong yang terbentuk oleh pengusiran elektron, medan radial memberi gaya pemfokus bagi elektron, tetapi muatan positif merasakan gaya berlawanan arah dan dapat mengalami defokus. Karena itu, akselerasi positron yang terkendali memerlukan struktur medan dan distribusi plasma yang sesuai, bukan asumsi bahwa rongga elektron juga memfokuskan positron (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah gaya listrik dalam N; q adalah muatan dalam C; E adalah medan listrik dalam V/m; positron memiliki q = +e dan elektron q = −e; rongga plasma kosong ialah wilayah yang elektronnya tersapu sehingga tersisa ion positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = qE. Langkah 1: tentukan arah E pada posisi partikel. Langkah 2: untuk positron gunakan q = +e sehingga F searah E, sedangkan untuk elektron gunakan q = −e sehingga F berlawanan arah E.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada suatu titik, E = 1,0 × 10⁶ V/m ke arah luar dan q positron = +1,602 176 634 × 10⁻¹⁹ C. Maka F = qE = 1,602 176 634 × 10⁻¹³ N ke arah luar. Jawaban: gaya positron mengarah ke luar. Latihan: berapa besar gaya elektron pada medan yang sama? (Jawaban: 1,602 176 634 × 10⁻¹³ N, berarah ke dalam.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada tanda gaya dan persoalan fokus positron dalam rongga plasma, tanpa membahas rancangan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 13C membahas injeksi melalui cermin plasma, sedangkan 13E membahas syarat sinkronisasi waktu antar tahap.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan positron terfokus hanya karena elektron terfokus dalam rongga ion kosong mengabaikan pembalikan arah gaya akibat tanda muatan.</p>
  </details>
  <details>
  <summary><h3>E. Presisi Waktu Tiba Skala Femtodetik Antar Tahap Berturut-turut</h3></summary>
  <p><strong>Catatan:</strong> Membahas konversi galat waktu tiba menjadi galat posisi longitudinal dan dampaknya pada fase berkas terhadap medan akselerasi tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah galat waktu femtodetik menjadi jarak tempuh ekuivalen bagi partikel relativistik dan membandingkannya dengan toleransi longitudinal yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Untuk partikel yang bergerak mendekati laju cahaya, galat waktu tiba Δt menimbulkan ketidakcocokan longitudinal sekitar Δz ≈ cΔt, yang dapat menggeser partikel ke fase medan berbeda pada tahap berikutnya. Sinkronisasi femtodetik karena itu penting, tetapi toleransi yang diperlukan bergantung pada panjang gelombang plasma, fase kerja, dan durasi berkas (Wilson, 2001, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt adalah galat waktu tiba dalam s; Δz adalah ketidakcocokan longitudinal dalam m; c = 299 792 458 m/s adalah laju cahaya dalam vakum; 1 fs = 10⁻¹⁵ s; fase kerja adalah fase medan yang dialami partikel saat memasuki tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δz ≈ cΔt untuk partikel relativistik. Langkah 1: ubah Δt dari fs menjadi s dengan mengalikan 10⁻¹⁵. Langkah 2: kalikan Δt dalam s dengan c dalam m/s untuk memperoleh Δz dalam m.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Δt = 10 fs = 1,0 × 10⁻¹⁴ s, sehingga Δz ≈ 299 792 458 × 1,0 × 10⁻¹⁴ m = 2,997 924 58 × 10⁻⁶ m = 2,997 924 58 µm. Jawaban: ketidakcocokan longitudinal sekitar 3,0 µm. Latihan: berapa Δz untuk Δt = 20 fs? (Jawaban: 5,995 849 16 µm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada hubungan waktu tiba dan fase antar tahap plasma, bukan sistem sinkronisasi akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 13D meninjau tantangan spesies partikel, sedangkan subbab ini menutup rangkaian dengan syarat waktu untuk penggabungan tahap.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak tempuh cΔt tanpa menyatakan asumsi gerak relativistik dapat menyesatkan untuk partikel yang lajunya jauh di bawah c.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Prospek Plasma Collider Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kelayakan konseptual kolider berbasis akselerasi plasma, dengan menilai skala fasilitas, luminositas, efisiensi energi, laju operasi, peta jalan, dan kesiapan teknologi tanpa mengulang desain akselerator RF konvensional.</p>
  <details>
  <summary><h3>A. Perbandingan panjang linac konvensional (30 km) vs plasma (km)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan panjang aktif linac berdasarkan energi akhir dan gradien akselerasi rata-rata, bukan menyamakan panjang aktif dengan seluruh tapak fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang aktif untuk energi dan gradien yang diberikan serta menyatakan rasio panjang dua rancangan dengan satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Panjang aktif ideal mengikuti L=E/G, sehingga klaim pemendekan harus menyebut energi akhir dan gradien rata-rata yang dipakai, bukan hanya puncak gradien lokal. Angka 30 km dan beberapa kilometer di sini diperlakukan sebagai pembanding skala konseptual, bukan spesifikasi universal kolider tertentu (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang aktif dalam meter (m), E adalah pertambahan energi partikel dalam elektronvolt (eV) atau joule (J), dan G adalah gradien akselerasi rata-rata dalam eV/m atau V/m; 1 GeV=10^9 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>L=E/G. Langkah 1: samakan satuan E dan G, misalnya 10 GeV dan 1 GeV/m. Langkah 2: bagi E dengan G untuk memperoleh L dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif: untuk E=10 GeV dan G=1 GeV/m, L=10 GeV/(1 GeV/m)=10 m; dibanding linac 30 km, rasio panjang aktifnya 30 000 m/10 m=3 000. Jawaban: 10 m aktif, atau 3 000 kali lebih pendek pada asumsi gradien ideal tersebut. Latihan: hitung panjang aktif untuk 10 GeV pada 0,5 GeV/m. (Jawaban: 20 m.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan rinci linac RF konvensional yang dicakup pada Buku 06 dan tidak menyamakan panjang aktif plasma dengan panjang seluruh kompleks.</p>
  <h4>Keterkaitan</h4><p>Subbab 14A menetapkan skala panjang yang menjadi konteks bagi kebutuhan luminositas dan daya pada subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membagi energi dengan gradien puncak lokal lalu menyajikan hasilnya sebagai panjang fasilitas tanpa memperhitungkan gradien rata-rata dan komponen nonaktif.</p>
  </details>
  <details>
  <summary><h3>B. Syarat luminositas tinggi dan efisiensi wall-plug  lebih besar dari  10%</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jumlah partikel per berkas, ukuran titik tumbukan, frekuensi tumbukan, luminositas, dan efisiensi konversi daya listrik ke daya berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luminositas untuk dua berkas identik dan efisiensi wall-plug dari data jumlah partikel, ukuran berkas, frekuensi, serta daya.</p>
  <h4>Poin bahasan</h4><p>Untuk dua berkas identik dengan tumbukan berulang, pendekatan luminositas geometris adalah L=fN^2/(4πσxσy), dengan asumsi berkas Gaussian dan tanpa koreksi efek bentuk maupun fokus. Efisiensi wall-plug didefinisikan sebagai daya berkas dibagi daya listrik masukan, sehingga ambang 10% berarti rasio sekurang-kurangnya 0,10 (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah luminositas dalam m^-2 s^-1, f frekuensi tumbukan dalam Hz, N jumlah partikel per berkas tanpa satuan, σx dan σy ukuran RMS berkas dalam m, Pbeam daya berkas dalam W, Pelec daya listrik masukan dalam W, dan η=Pbeam/Pelec.</p>
  <h4>Rumus &amp; prosedur</h4><p>L=fN^2/(4πσxσy) dan η=Pbeam/Pelec. Langkah 1: masukkan f, N, σx, dan σy dalam satuan SI untuk menghitung L. Langkah 2: bagi Pbeam dengan Pelec dan kalikan 100% untuk memperoleh efisiensi wall-plug.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif: f=10 Hz, N=10^10, dan σx=σy=1 μm=10^-6 m menghasilkan L=(10)(10^10)^2/[4π(10^-6)(10^-6)]=7,9577471546×10^31 m^-2 s^-1=7,9577471546×10^27 cm^-2 s^-1. Jika Pbeam=12 MW dan Pelec=100 MW, η=12/100=12%. Jawaban: luminositas geometris sekitar 7,96×10^31 m^-2 s^-1 dan efisiensi 12%, melampaui 10%. Latihan: jika Pbeam=8 MW dan Pelec=100 MW, tentukan η. (Jawaban: 8%, belum mencapai 10%.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi luminositas kolider RF konvensional yang dicakup pada Buku 06 dan tidak memasukkan koreksi dinamika tumbukan yang memerlukan simulasi khusus.</p>
  <h4>Keterkaitan</h4><p>Subbab 14B menggunakan skala fasilitas dari 14A dan menyediakan sasaran operasi yang dibatasi oleh laju tembak pada 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai frekuensi pulsa laser sebagai f tanpa memastikan bahwa angka tersebut sama dengan frekuensi tumbukan berkas partikel di titik interaksi.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan laju tembak (Hz) dan pendinginan modul plasma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah hubungan antara energi panas yang tertinggal per pulsa, frekuensi operasi, kenaikan suhu, dan kebutuhan pembuangan panas modul plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beban panas rata-rata dan kenaikan suhu tunak sederhana dari energi yang terdeposit per pulsa, frekuensi, serta resistansi termal.</p>
  <h4>Poin bahasan</h4><p>Daya panas rata-rata dari energi terdeposit per pulsa mengikuti Pth=fQ, sehingga peningkatan frekuensi menaikkan beban pendinginan secara linear bila Q tetap. Dalam pendekatan termal tunak satu simpul, kenaikan suhu adalah ΔT=PthRth; nilai ini tidak menggantikan analisis gradien suhu dan tegangan termal pada geometri nyata (Knoll, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah laju tembak dalam Hz, Q energi panas terdeposit per pulsa dalam J, Pth daya panas dalam W, Rth resistansi termal dalam K/W, dan ΔT kenaikan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pth=fQ dan ΔT=PthRth. Langkah 1: kalikan Q dengan f untuk memperoleh Pth. Langkah 2: kalikan Pth dengan Rth untuk memperoleh ΔT pada model termal tunak satu simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif: modul menyerap Q=1 J per pulsa pada f=10 Hz, maka Pth=(1 J)(10 s^-1)=10 W; bila Rth=0,5 K/W, ΔT=(10 W)(0,5 K/W)=5 K. Jawaban: beban panas rata-rata 10 W dan kenaikan suhu model 5 K. Latihan: pada Q=1 J dan f=20 Hz, berapa Pth? (Jawaban: 20 W.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan pendinginan lengkap atau perilaku termomekanis material di luar model resistansi termal satu simpul dan tidak mengulang sistem pendingin linac konvensional Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 14C menerjemahkan sasaran luminositas 14B menjadi kendala operasi yang harus dipertimbangkan dalam peta jalan 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap energi laser total per pulsa sama dengan energi panas yang terdeposit pada modul plasma tanpa mengukur fraksi serapannya.</p>
  </details>
  <details>
  <summary><h3>D. Peta jalan desain konseptual Eropa (EuPRAXIA) dan AS</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan fungsi peta jalan konseptual Eropa dan Amerika Serikat dalam menghubungkan fasilitas demonstrasi, integrasi subsistem, dan sasaran akselerator plasma yang lebih maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan sedikitnya tiga tonggak program dan membedakan sasaran demonstrasi teknologi dari spesifikasi kolider berenergi tinggi.</p>
  <h4>Poin bahasan</h4><p>EuPRAXIA merupakan upaya desain fasilitas akselerator plasma yang berorientasi pada integrasi sumber, tahap akselerasi, dan sistem berkas, sedangkan program di Amerika Serikat mengembangkan demonstrasi plasma melalui fasilitas serta kolaborasi yang berbeda. Angka energi atau jadwal harus selalu dilekatkan pada dokumen dan versi desain tertentu karena peta jalan konseptual bukan jaminan kinerja fasilitas operasional (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta jalan adalah urutan tonggak teknis dan keputusan program; tahap akselerasi adalah unit plasma yang memberi pertambahan energi; GeV adalah 10^9 eV; dan panjang aktif adalah panjang daerah akselerasi, bukan panjang tapak fasilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi panjang aktif ideal digunakan L=E/G. Langkah 1: tetapkan energi sasaran E dan gradien rata-rata asumsi G. Langkah 2: hitung L=E/G, lalu tandai hasil sebagai estimasi ideal yang belum mencakup komponen fasilitas lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif, bukan spesifikasi resmi EuPRAXIA atau program AS: sasaran 5 GeV dengan gradien rata-rata asumsi 0,5 GeV/m memberi L=5/0,5=10 m aktif. Jawaban: estimasi panjang aktif ideal 10 m; panjang fasilitas nyata lebih besar karena memerlukan sumber, transportasi berkas, diagnostik, dan utilitas. Latihan: berapa panjang ideal untuk 5 GeV pada 1 GeV/m? (Jawaban: 5 m.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan jadwal, anggaran, atau spesifikasi resmi program EuPRAXIA maupun AS yang tidak dinyatakan dalam dokumen desain primer tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab 14D menggunakan batas kinerja dan pendinginan dari 14B serta 14C untuk menyusun konteks penilaian kesiapan pada 14E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut estimasi panjang aktif hasil pembagian energi dengan gradien sebagai panjang fasilitas atau sebagai sasaran resmi suatu program.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan teknologi menuju uji kolider energi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai jarak antara demonstrasi akselerasi plasma dan kolider energi tinggi melalui kebutuhan pengulangan tahap, stabilitas berkas, luminositas, efisiensi, serta reliabilitas operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah tahap ideal untuk energi sasaran tertentu dan mengidentifikasi paling sedikit tiga tolok ukur yang perlu divalidasi sebelum uji kolider.</p>
  <h4>Poin bahasan</h4><p>Pencapaian energi tinggi saja belum membuktikan kesiapan kolider karena tumbukan berulang menuntut kendali energi dan posisi berkas, luminositas, efisiensi daya, serta operasi yang stabil. Estimasi jumlah tahap dari rasio energi sasaran terhadap kenaikan energi per tahap merupakan batas ideal dan harus dibedakan dari jumlah tahap rekayasa nyata (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Etarget adalah energi sasaran dalam GeV, ΔEstage kenaikan energi per tahap dalam GeV, n jumlah tahap tanpa satuan, dan stabilitas berkas mencakup reproduksibilitas parameter energi, posisi, serta ukuran berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>n=Etarget/ΔEstage; jumlah tahap fisik harus dibulatkan ke atas bila hasil bukan bilangan bulat. Langkah 1: bagi Etarget dengan ΔEstage. Langkah 2: bulatkan hasil ke atas untuk memperoleh jumlah minimum tahap ideal yang utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus ilustratif: untuk Etarget=1 000 GeV dan ΔEstage=10 GeV, n=1 000/10=100 tahap ideal. Jawaban: diperlukan sekurang-kurangnya 100 tahap pada asumsi kenaikan energi tetap 10 GeV per tahap, sebelum memperhitungkan rugi energi dan kebutuhan pencocokan berkas. Latihan: untuk 1 000 GeV dengan 12 GeV per tahap, berapa tahap minimum? (Jawaban: 84 tahap, sebab 1 000/12=83,333... dan dibulatkan ke atas.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim ambang sertifikasi kolider atau membahas rincian desain kolider RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 14E menyatukan skala panjang 14A, kinerja luminositas 14B, kendala termal 14C, dan tahapan program 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membulatkan jumlah tahap ke bawah sehingga energi total hasil perkalian tahap tidak mencapai energi sasaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Nyata Non-Collider: Medis, Industri, dan Sains</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada aplikasi berkas elektron dan sinar-X yang dihasilkan akselerator plasma atau laser-plasma, tanpa menguraikan rancangan klinis, kualifikasi produk, ataupun desain rinci fasilitas.</p>
  <details>
  <summary><h3>A. Radioterapi VHEE (Very High Energy Electron) untuk tumor dalam</h3></summary>
  <p><strong>Catatan:</strong> Bahas potensi elektron berenergi tinggi untuk mencapai tumor dalam dan cara memperkirakan dosis dari energi yang terdeposit, tanpa menyamakan estimasi sederhana dengan perencanaan terapi klinis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah elektron yang diperlukan untuk memberikan dosis terserap 1 Gy pada massa jaringan tertentu berdasarkan energi deposit per elektron yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Dosis terserap ditentukan oleh energi yang benar-benar diserap jaringan per satuan massa, sehingga energi kinetik berkas tidak boleh dianggap seluruhnya terdeposit di tumor. Contoh hitung sederhana harus menyatakan asumsi energi deposit dan tidak menggantikan simulasi transport partikel atau dosimetri klinis (Knoll, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>VHEE adalah elektron berenergi sangat tinggi; D adalah dosis terserap dalam gray (Gy), dengan 1 Gy = 1 J/kg; E_dep adalah energi deposit per elektron dalam joule (J); m adalah massa jaringan dalam kilogram (kg); N adalah jumlah elektron.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = N E_dep/m. Langkah 1: ubah energi deposit per elektron ke joule dengan E_dep(J) = E_dep(eV) × 1,602176634 × 10⁻¹⁹. Langkah 2: hitung N = Dm/E_dep(J).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 1 Gy pada m = 1,000 g = 0,001000 kg, andaikan setiap elektron berkas 100 MeV mendepositkan 10,0 MeV di massa itu: E_dep = 1,602176634 × 10⁻¹² J dan N = 0,001000/1,602176634 × 10⁻¹² = 6,241509074 × 10⁸ elektron. Jadi, estimasinya 6,24 × 10⁸ elektron dengan asumsi tersebut; latihan: berapa N untuk 2 Gy pada massa sama dengan E_dep tetap 10,0 MeV? (Jawaban: 1,248301815 × 10⁹ elektron.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan dosis resep, keselamatan pasien, atau protokol terapi dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului pembahasan radiografi pada 15B dan bertumpu pada batas energi deposit yang juga relevan bagi pengujian radiasi pada 15C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menghitung dosis dengan menganggap seluruh energi kinetik elektron masuk terserap di tumor.</p>
  </details>
  <details>
  <summary><h3>B. Radiografi sinar-X ultra-cepat untuk inspeksi industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan durasi pulsa sinar-X, gerak objek, dan ketajaman waktu dalam inspeksi komponen yang bergerak atau mengalami perubahan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas blur gerak dalam meter dari kecepatan objek dan durasi pulsa, lalu menilai apakah hasilnya memenuhi batas blur yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Selama satu pulsa, perpindahan objek menghasilkan blur gerak yang dapat diperkirakan dari kecepatan objek dikalikan durasi paparan. Estimasi ini hanya mencakup blur gerak, bukan blur detektor, geometri, atau hamburan pada benda uji (Knoll, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah kecepatan objek dalam meter per sekon (m/s); Δt adalah durasi pulsa dalam sekon (s); b adalah blur gerak dalam meter (m); sinar-X adalah foton elektromagnetik pengion.</p>
  <h4>Rumus &amp; prosedur</h4><p>b = vΔt. Langkah 1: ubah durasi pulsa ke sekon. Langkah 2: kalikan v dengan Δt dan bandingkan b dengan batas blur inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Objek bergerak dengan v = 2,00 m/s selama pulsa Δt = 10,0 ns = 1,00 × 10⁻⁸ s, sehingga b = 2,00 × 1,00 × 10⁻⁸ = 2,00 × 10⁻⁸ m = 20,0 nm. Jadi blur geraknya 20,0 nm; latihan: berapa blur pada 5,00 m/s dengan pulsa sama? (Jawaban: 50,0 nm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas blur gerak akibat durasi pulsa dan tidak membahas rekonstruksi tomografi atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15A dan memberi konteks inspeksi berkas yang berbeda dari uji ketahanan radiasi luar angkasa pada 15C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut b = vΔt sebagai resolusi spasial total karena ukuran piksel dan geometri pencitraan juga membatasi resolusi.</p>
  </details>
  <details>
  <summary><h3>C. Pemanfaatan berkas kompak untuk uji ketahanan radiasi luar angkasa</h3></summary>
  <p><strong>Catatan:</strong> Bahas penggunaan berkas kompak untuk penyinaran terkontrol komponen dan penghitungan fluens, tanpa menyamakan satu jenis berkas laboratorium dengan seluruh spektrum lingkungan antariksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah jumlah partikel yang mengenai luas tertentu menjadi fluens dalam partikel per meter persegi dan menjelaskan batas interpretasinya.</p>
  <h4>Poin bahasan</h4><p>Fluens partikel menyatakan jumlah partikel yang melintasi satuan luas dan berguna untuk menetapkan paparan berkas pada sampel. Uji yang representatif tetap memerlukan pemilihan jenis partikel, energi, laju dosis, dan kondisi paparan yang sesuai dengan tujuan kualifikasi (Knoll, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ adalah fluens partikel dalam partikel per meter persegi (m⁻²); N adalah jumlah partikel; A adalah luas sampel dalam meter persegi (m²); partikel uji harus ditentukan jenis dan energinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Φ = N/A. Langkah 1: ubah luas sampel ke m². Langkah 2: bagi jumlah partikel yang mengenai sampel dengan luas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N = 1,00 × 10¹⁰ partikel mengenai area 1,00 cm² = 1,00 × 10⁻⁴ m², maka Φ = 1,00 × 10¹⁰/(1,00 × 10⁻⁴) = 1,00 × 10¹⁴ m⁻². Jadi fluensnya 1,00 × 10¹⁴ m⁻²; latihan: berapa fluens untuk jumlah partikel sama pada area 2,00 cm²? (Jawaban: 5,00 × 10¹³ m⁻².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fluens pada pengujian laboratorium, bukan model lengkap lingkungan radiasi antariksa dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15B dan hasil pengujian berkasnya dapat menjadi salah satu pertimbangan dalam analisis fasilitas pada 15D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan fluens dengan dosis terserap karena dosis juga bergantung pada energi yang diserap per satuan massa.</p>
  </details>
  <details>
  <summary><h3>D. Pengurangan biaya ruang dan perisai dibanding sinkrotron besar</h3></summary>
  <p><strong>Catatan:</strong> Uraikan cara membandingkan kebutuhan ruang dan perisai berdasarkan parameter fasilitas serta atenuasi radiasi, tanpa menyimpulkan bahwa ukuran sumber saja menentukan biaya keseluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intensitas relatif setelah melewati ketebalan perisai tertentu dari koefisien atenuasi yang diberikan dan menyatakan keterbatasan modelnya.</p>
  <h4>Poin bahasan</h4><p>Panjang fasilitas dan kebutuhan perisai bergantung pada rancangan berkas, energi, laju paparan, geometri, serta aturan proteksi radiasi, sehingga klaim penghematan perlu dibandingkan pada fungsi dan kapasitas yang setara. Model eksponensial berguna sebagai pendekatan untuk atenuasi berkas sempit pada bahan homogen, bukan sebagai desain perisai fasilitas (Knoll, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>I₀ adalah intensitas sebelum perisai dan I intensitas sesudah perisai, dalam satuan yang sama; μ adalah koefisien atenuasi linear dalam m⁻¹; x adalah ketebalan bahan dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>I/I₀ = e⁻ᵘˣ. Langkah 1: samakan satuan μ dan x. Langkah 2: hitung eksponen −μx lalu evaluasi fungsi eksponensial untuk memperoleh fraksi intensitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model ilustratif bahan homogen dengan μ = 10,0 m⁻¹ dan x = 0,100 m, I/I₀ = e⁻¹ = 0,3678794412, atau 36,78794412%. Jadi intensitas model tersisa 36,8%; latihan: berapa fraksi tersisa bila x = 0,200 m pada μ sama? (Jawaban: e⁻² = 0,1353352832, atau 13,53352832%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi hitungan pada model atenuasi sederhana dan perbandingan faktor ruang, bukan estimasi biaya proyek atau desain perisai rinci, serta tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 15C dan menyiapkan konteks fasilitas bagi contoh pusat riset pada 15E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai satu nilai μ untuk semua energi foton, bahan, dan geometri perisai.</p>
  </details>
  <details>
  <summary><h3>E. Contoh pusat riset LWFA utama di dunia</h3></summary>
  <p><strong>Catatan:</strong> Kenalkan pusat riset yang memiliki program laser-wakefield acceleration (LWFA) dan cara menafsirkan skala plasma dari kerapatan elektron, tanpa menyamakan fasilitas atau capaian eksperimen yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gelombang plasma dari kerapatan elektron yang diberikan dan mengenali sedikitnya tiga pusat riset LWFA berdasarkan nama institusi dan lokasinya.</p>
  <h4>Poin bahasan</h4><p>Contoh pusat dengan kegiatan terkait akselerasi plasma mencakup BELLA Center di Lawrence Berkeley National Laboratory, FACET-II di SLAC National Accelerator Laboratory, dan Laboratoire d’Optique Appliquée di Prancis. Panjang gelombang plasma memberi skala karakteristik yang ditentukan oleh kerapatan elektron, tetapi bukan ukuran langsung panjang fasilitas atau panjang berkas keluaran (Griffiths, 2008, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ωₚ adalah frekuensi sudut plasma dalam radian per sekon (rad/s); λₚ adalah panjang gelombang plasma dalam meter (m); nₑ adalah kerapatan elektron dalam m⁻³; e adalah muatan elementer dalam coulomb (C); mₑ adalah massa elektron dalam kilogram (kg); ε₀ adalah permitivitas vakum dalam F/m; c adalah laju cahaya dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₚ = √(nₑe²/(ε₀mₑ)) dan λₚ = 2πc/ωₚ. Langkah 1: konversi kerapatan ke m⁻³ dan hitung ωₚ. Langkah 2: masukkan ωₚ ke λₚ = 2πc/ωₚ untuk memperoleh panjang dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nₑ = 1,00 × 10¹⁸ cm⁻³ = 1,00 × 10²⁴ m⁻³, dengan e = 1,602176634 × 10⁻¹⁹ C, mₑ = 9,1093837139 × 10⁻³¹ kg, ε₀ = 8,8541878188 × 10⁻¹² F/m, dan c = 299792458 m/s, diperoleh ωₚ ≈ 5,64146 × 10¹³ rad/s dan λₚ ≈ 3,338 × 10⁻⁵ m = 33,38 μm. Jadi panjang gelombang plasmanya sekitar 33,38 μm; latihan: bagaimana λₚ berubah jika nₑ dinaikkan empat kali? (Jawaban: menjadi setengahnya, sekitar 16,69 μm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi contoh pusat dan skala plasma, bukan peringkat global atau daftar lengkap fasilitas, serta tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 15 dengan mengaitkan fasilitas riset pada pertimbangan ruang dan perisai di 15D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memasukkan kerapatan dalam cm⁻³ ke rumus SI tanpa mengalikannya dengan 10⁶ untuk mengubahnya menjadi m⁻³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Desain dan Analisis Wakefield</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada lima kekeliruan yang dapat mengubah estimasi medan, energi berkas, mutu interaksi laser-plasma, dan kelayakan collider plasma.</p>
  <details>
  <summary><h3>A. Menggunakan rumus E_0 linear pada rezim blowout a_0  lebih besar dari  lebih besar dari  1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan medan skala plasma linear dari medan pendorong nonlinear pada rongga blowout, dengan menegaskan bahwa penskalaan nonlinear bukan pengganti simulasi atau model geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung E_0 dari densitas plasma dan menerapkan penskalaan medan blowout sebagai estimasi orde-besar, sambil menyebutkan batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Medan skala linear E_0=m_e cω_p/e dengan ω_p=√(n_e e²/(ε_0m_e)) bernilai sekitar 96.1 GV/m pada n_e=10^18 cm⁻³. Untuk blowout kuat, medan tipikal dapat berskala sekitar √a_0 E_0, tetapi koefisien dan medan lokal bergantung pada profil laser, posisi, serta struktur rongga sehingga rumus linear tidak boleh dianggap prediksi lengkap; (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah medan skala plasma (V/m); m_e massa elektron (kg); c laju cahaya (m/s); ω_p frekuensi plasma elektron (rad/s); e muatan elementer (C); n_e densitas elektron (m⁻³); ε_0 permitivitas vakum (F/m); a_0 amplitudo ternormalisasi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_0=m_ecω_p/e dan ω_p=√(n_e e²/(ε_0m_e)); estimasi blowout: E_b≈√a_0 E_0. Langkah 1: ubah n_e ke m⁻³, lalu hitung ω_p dan E_0. Langkah 2: kalikan E_0 dengan √a_0 hanya untuk estimasi orde-besar rezim blowout.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e=1.00×10^24 m⁻³ dan a_0=4.00, E_0≈96.1 GV/m dan estimasi E_b≈√4.00×96.1=192.2 GV/m. Latihan: hitung estimasi E_b untuk a_0=9.00 pada densitas sama (Jawaban: 288.3 GV/m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penskalaan medan wakefield dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 16A menetapkan batas pemakaian rumus medan, sedangkan 16B membahas batas panjang akselerasi akibat dephasing dan deplesi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah memakai E_0 sebagai medan akselerasi aktual pada blowout tanpa memperhitungkan ketergantungan nonlinear dan geometri rongga.</p>
  </details>
  <details>
  <summary><h3>B. Melupakan penurunan efisiensi akibat dephasing sebelum deplesi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa elektron dapat keluar dari fase akselerasi optimal sebelum laser kehabisan energi, sehingga panjang deplesi saja tidak menentukan panjang interaksi efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan panjang dephasing dan panjang deplesi serta menghitung fraksi panjang akselerasi yang tersedia dalam pendekatan gradien konstan.</p>
  <h4>Poin bahasan</h4><p>Panjang interaksi efektif dibatasi oleh skala yang lebih pendek, L_eff≈min(L_dph,L_dep), dengan L_dph panjang dephasing dan L_dep panjang deplesi laser. Dalam pendekatan gradien konstan, rasio L_dph/L_dep dapat dipakai sebagai estimasi fraksi panjang pemanfaatan sebelum dephasing, bukan sebagai efisiensi energi universal; (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>L_dph adalah panjang dephasing (m); L_dep panjang deplesi laser (m); L_eff panjang interaksi efektif (m); η_L= L_eff/L_dep adalah fraksi panjang tak berdimensi pada pendekatan gradien konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_eff≈min(L_dph,L_dep), dan bila L_dph kurang dari L_dep maka η_L≈L_dph/L_dep. Langkah 1: samakan satuan kedua panjang dan tentukan nilai yang lebih kecil. Langkah 2: bagi panjang efektif dengan L_dep untuk memperoleh fraksi panjang dalam model gradien konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika L_dph=1.20 cm dan L_dep=3.00 cm, maka L_eff≈1.20 cm dan η_L≈1.20/3.00=0.400 atau 40.0%. Latihan: tentukan η_L untuk L_dph=2.00 cm dan L_dep=5.00 cm (Jawaban: 0.400 atau 40.0%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada hubungan panjang dephasing dan deplesi serta tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 16B menggunakan skala medan dari 16A dan menjadi dasar untuk memahami perbedaan energi puncak dan energy spread rms pada 16C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menyamakan panjang deplesi dengan panjang akselerasi efektif meskipun dephasing terjadi lebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Menyamakan energi puncak elektron tunggal dengan energy spread rms</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan energi elektron pada puncak distribusi dari simpangan baku energi seluruh sampel, yang merupakan besaran statistik berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rerata dan energy spread rms dari daftar energi elektron serta menyatakan satuan dan populasi yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Energi puncak merujuk pada lokasi maksimum distribusi energi, sedangkan energy spread rms adalah akar rerata kuadrat penyimpangan energi terhadap rerata sampel. Nilai puncak tidak menentukan lebar distribusi, sehingga pelaporan mutu berkas harus menyertakan definisi statistik dan populasi yang dianalisis; (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>E_i adalah energi elektron ke-i (MeV atau J); N jumlah elektron atau sampel; Ē=(1/N)ΣE_i energi rerata; σ_E=√[(1/N)Σ(E_i−Ē)²] energy spread rms; E_peak energi pada puncak distribusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ē=(1/N)ΣE_i dan σ_E=√[(1/N)Σ(E_i−Ē)²]. Langkah 1: hitung Ē dari semua nilai energi. Langkah 2: hitung kuadrat selisih tiap energi dari Ē, ambil reratanya, lalu akarkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga energi 90, 100, dan 110 MeV dengan bobot sama, Ē=100 MeV dan σ_E=√[(100+0+100)/3]=√(200/3)=8.165 MeV. Jika histogram memiliki bin puncak pada 100 MeV, angka itu bukan σ_E. Latihan: hitung σ_E untuk 98, 100, dan 102 MeV (Jawaban: √(8/3)=1.633 MeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas statistik distribusi energi berkas wakefield dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 16C mengukur mutu berkas yang dihasilkan setelah batas interaksi pada 16B, sedangkan 16D membahas kondisi laser yang memengaruhi pembentukan plasma.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah melaporkan energi pada bin puncak sebagai energy spread rms tanpa menghitung penyimpangan semua sampel dari rerata.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan kebutuhan kontras laser terhadap pre-plasma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan kontras temporal laser dengan pembentukan pre-plasma, sambil membedakan rasio intensitas pedestal dari skala panjang densitas plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intensitas pedestal dari kontras dan mengevaluasi perubahan densitas pre-plasma pada jarak tertentu menggunakan profil eksponensial.</p>
  <h4>Poin bahasan</h4><p>Kontras temporal C=I_puncak/I_pedestal menentukan intensitas relatif pedestal, tetapi tidak dengan sendirinya menetapkan densitas pre-plasma karena ionisasi juga bergantung pada bahan, durasi, dan kondisi target. Untuk profil n(x)=n_0 exp(−x/L), skala panjang L harus dinilai pada posisi dan waktu yang relevan terhadap interaksi pulsa utama; (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>C adalah kontras intensitas tak berdimensi; I_puncak dan I_pedestal adalah intensitas laser (W/cm²); n(x) dan n_0 adalah densitas elektron (m⁻³); x jarak dari permukaan sesuai koordinat model (m); L skala panjang pre-plasma (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>C=I_puncak/I_pedestal dan n(x)/n_0=exp(−x/L). Langkah 1: hitung I_pedestal=I_puncak/C. Langkah 2: hitung rasio densitas pada x dengan memasukkan x dan L dalam satuan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I_puncak=1.00×10^20 W/cm² dan C=1.00×10^10, I_pedestal=1.00×10^10 W/cm². Pada model pre-plasma dengan L=2.00 μm dan x=6.00 μm, n(x)/n_0=exp(−3)=0.0497871 atau 4.97871%. Latihan: hitung rasio densitas untuk x=4.00 μm dan L=2.00 μm (Jawaban: exp(−2)=0.135335 atau 13.5335%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada kontras pulsa dan estimasi profil pre-plasma serta tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 16D membahas kondisi awal plasma setelah evaluasi statistik berkas pada 16C, sedangkan 16E menguji klaim kesiapan collider melalui luminositas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menganggap nilai kontras saja cukup untuk menentukan pre-plasma tanpa spesifikasi bahan, waktu pedestal, dan profil densitas.</p>
  </details>
  <details>
  <summary><h3>E. Melebih-lebihkan kesiapan collider tanpa menghitung luminositas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mensyaratkan estimasi luminositas berbasis jumlah partikel, frekuensi tumbukan, dan ukuran berkas sebelum klaim kesiapan collider dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luminositas geometris untuk dua berkas Gaussian identik dan mengidentifikasi parameter yang belum tercakup dalam estimasi ideal tersebut.</p>
  <h4>Poin bahasan</h4><p>Untuk dua berkas Gaussian identik tanpa koreksi sudut silang, luminositas geometris dapat diestimasi dengan L=fN²/(4πσ_xσ_y), dengan f frekuensi tumbukan dan σ_x, σ_y ukuran rms berkas di titik tumbukan. Nilai ini belum mencakup faktor tumpang tindih, jitter, stabilitas, efisiensi pengulangan, maupun rugi-rugi operasional, sehingga tidak cukup sendirian untuk membuktikan kesiapan collider; (Wilson, 2001, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah luminositas geometris (m⁻² s⁻¹); f frekuensi tumbukan (s⁻¹); N jumlah partikel per berkas per tumbukan (tak berdimensi); σ_x dan σ_y ukuran rms berkas pada titik tumbukan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>L=fN²/(4πσ_xσ_y) untuk dua berkas identik dalam pendekatan geometris. Langkah 1: ubah ukuran berkas ke meter dan hitung luas efektif 4πσ_xσ_y. Langkah 2: hitung fN² dan bagi dengan luas efektif, lalu konversi m⁻² ke cm⁻² dengan membagi 10⁴.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f=1.00×10^4 s⁻¹, N=1.00×10^10, dan σ_x=σ_y=1.00 μm=1.00×10⁻⁶ m, L=10^4×10^20/[4π×10⁻¹²]=7.957747×10^34 m⁻² s⁻¹=7.957747×10^30 cm⁻² s⁻¹. Latihan: jika f menjadi 5.00×10^3 s⁻¹ dengan parameter lain tetap, hitung L (Jawaban: 3.978874×10^30 cm⁻² s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi luminositas geometris collider plasma dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 16E memakai mutu berkas yang dibahas pada 16C dan kondisi plasma dari 16D untuk menilai klaim kinerja collider.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menyimpulkan kesiapan collider dari energi puncak berkas tanpa menghitung luminositas dan faktor operasional yang menurunkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Kunci Akselerator Plasma</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan skala plasma, perbandingan jenis akselerator, parameter rancangan tahap 1 GeV, konversi satuan, dan diagnostik eksperimen tanpa mengembangkan rancangan akselerator RF konvensional.</p>
  <details>
  <summary><h3>A. Kumpulan rumus: omega_p, lambda_p, E_0, a_0, P_c, L_dp, L_pd</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi dan asumsi yang diperlukan untuk memakai persamaan skala plasma dan laser-plasma secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi dan panjang gelombang plasma, medan gelombang pemecah, parameter ternormalisasi laser, daya kritis, serta skala dephasing dan deplesi untuk parameter yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Frekuensi plasma elektron adalah omega_p = akar(n_e e^2/(epsilon_0 m_e)), panjang gelombangnya lambda_p = 2 pi c/omega_p, dan medan pemecah linier E_0 = m_e c omega_p/e. Untuk pulsa laser, a_0 = e E_L/(m_e c omega_0), P_c kira-kira 17(omega_0/omega_p)^2 GW, sedangkan L_dp kira-kira (2/3)(omega_0/omega_p)^2 lambda_p dan L_pd kira-kira (omega_0/omega_p)^2 c tau_L untuk pendekatan etching pulsa pendek (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>n_e adalah densitas elektron (m^-3); e muatan elementer (C); epsilon_0 permitivitas vakum (F/m); m_e massa elektron (kg); c laju cahaya (m/s); omega_p dan omega_0 frekuensi sudut plasma dan laser (rad/s); lambda_p panjang gelombang plasma (m); E_0 dan E_L medan listrik (V/m); a_0 tak berdimensi; P_c daya kritis (W); L_dp panjang dephasing (m); L_pd panjang deplesi laser (m); tau_L durasi pulsa (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>omega_p = sqrt(n_e e^2/(epsilon_0 m_e)); lambda_p = 2 pi c/omega_p; E_0 = m_e c omega_p/e; a_0 = e E_L/(m_e c omega_0); P_c ~= 17(omega_0/omega_p)^2 GW; L_dp ~= (2/3)(omega_0/omega_p)^2 lambda_p; L_pd ~= (omega_0/omega_p)^2 c tau_L. Langkah 1: masukkan n_e dalam m^-3 untuk memperoleh omega_p, lalu hitung lambda_p dan E_0. Langkah 2: gunakan omega_0 dan tau_L laser untuk menghitung a_0, P_c, L_dp, dan L_pd dengan asumsi rezim yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e = 1,00 x 10^24 m^-3, omega_p = 5,64 x 10^13 rad/s dan lambda_p = 33,4 um; E_0 = 96,1 GV/m. Langkah hitung: substitusi n_e ke rumus omega_p, kemudian gunakan lambda_p = 2 pi c/omega_p. Latihan: jika densitas menjadi 4,00 x 10^24 m^-3, berapa lambda_p? (Jawaban: 16,7 um)</p>
  <h4>Batas Cakupan</h4><p>Persamaan L_dp dan L_pd di sini adalah pendekatan skala untuk rezim laser-plasma yang dinyatakan, bukan prediksi universal bagi semua geometri dan rezim nonlinear, serta tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A menyediakan skala yang dipakai dalam perbandingan 17B dan perancangan 17C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan medan pemecah E_0 dengan medan akselerasi aktual mengabaikan bahwa medan aktual bergantung pada rezim, fase, dan struktur wake.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan RF konvensional, LWFA, dan PWFA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan mekanisme pembangkitan medan, penggerak wake, dan pertimbangan operasional pada tiga pendekatan akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi penggerak, keuntungan, dan batas utama RF, LWFA, serta PWFA dari tabel perbandingan.</p>
  <h4>Poin bahasan</h4><p>LWFA menggunakan pulsa laser intens untuk menggerakkan wake plasma, sedangkan PWFA menggunakan berkas partikel relativistik sebagai penggerak wake. Nilai gradien yang ditampilkan harus dipahami sebagai orde ilustratif yang bergantung pada konfigurasi, bukan spesifikasi universal setiap fasilitas (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>RF adalah akselerasi oleh medan elektromagnetik frekuensi radio dalam struktur; LWFA adalah laser-wakefield acceleration; PWFA adalah plasma-wakefield acceleration; gradien akselerasi dinyatakan dalam V/m; penggerak wake adalah laser atau berkas partikel yang membangkitkan gelombang plasma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gradien rata-rata G = Delta W/(e L) untuk elektron, dengan Delta W perubahan energi dan L panjang akselerasi. Langkah 1: nyatakan Delta W dalam joule dan L dalam meter. Langkah 2: bagi Delta W dengan eL untuk memperoleh G dalam V/m, atau gunakan Delta W dalam eV sehingga G = Delta W_eV/L dalam V/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kenaikan energi elektron 1,00 GeV sepanjang 0,100 m, G = 1,00 x 10^9 eV/0,100 m = 1,00 x 10^10 V/m = 10,0 GV/m. Langkah hitung: bagi energi dalam eV dengan panjang dalam meter, lalu ubah V/m ke GV/m. Latihan: berapa gradien untuk 0,500 GeV sepanjang 0,0500 m? (Jawaban: 10,0 GV/m)</p>
  <h4>Batas Cakupan</h4><p>Tabel ini hanya membandingkan prinsip dan orde skala, tidak membahas desain struktur RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B menggunakan skala pada 17A dan menjadi konteks pemilihan parameter di 17C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan gradien puncak plasma dengan gradien rata-rata RF tanpa menyatakan definisi gradien dan panjang yang dipakai menghasilkan perbandingan yang menyesatkan.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa parameter desain satu tahap 1 GeV</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan minimum untuk konsistensi energi, panjang tahap, densitas, laser atau berkas penggerak, serta diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang ideal tahap 1 GeV dari gradien yang dipilih dan memeriksa parameter yang masih harus ditentukan sebelum desain rinci.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa perlu mencatat energi injeksi dan keluaran, muatan berkas, densitas plasma, gradien efektif, panjang tahap, serta batasan dephasing dan deplesi penggerak. Panjang dari energi dibagi gradien adalah estimasi ideal dan harus dibandingkan dengan panjang dephasing, panjang deplesi, serta kebutuhan pencocokan berkas (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta W adalah kenaikan energi partikel; G_eff gradien akselerasi efektif (V/m); L_stage panjang tahap (m); n_e densitas elektron (m^-3); L_dp dan L_pd masing-masing panjang dephasing dan deplesi laser (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_stage = Delta W/(e G_eff), atau secara numerik L_stage(m) = Delta W(eV)/G_eff(V/m). Langkah 1: tetapkan Delta W = 1,00 GeV dan gradien efektif, bukan medan pemecah maksimum. Langkah 2: hitung L_stage, lalu periksa apakah L_stage lebih kecil daripada skala pembatas L_dp dan L_pd yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Delta W = 1,00 GeV dan G_eff = 10,0 GV/m, L_stage = (1,00 x 10^9 eV)/(1,00 x 10^10 V/m) = 0,100 m. Langkah hitung: samakan kenaikan energi dalam eV dan gradien dalam V/m, lalu lakukan pembagian. Latihan: pada 5,00 GV/m, berapa panjang ideal untuk 1,00 GeV? (Jawaban: 0,200 m)</p>
  <h4>Batas Cakupan</h4><p>Daftar ini merupakan pemeriksaan konseptual untuk satu tahap plasma dan tidak merancang atau mengoptimalkan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C menerapkan persamaan 17A dan menyiapkan pemilihan serta pembacaan data pada 17D dan 17E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan E_0 sebagai G_eff tanpa faktor pemanfaatan medan dan tanpa memeriksa panjang dephasing dapat meremehkan panjang tahap.</p>
  </details>
  <details>
  <summary><h3>D. Konversi cepat satuan densitas cm^-3 ke m^-3 dan GV/m</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan konversi pangkat sepuluh yang diperlukan untuk menghindari ketidakcocokan satuan dalam perhitungan plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi densitas dari cm^-3 ke m^-3 dan menghitung medan pemecah dalam GV/m dengan pembulatan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Karena 1 cm = 10^-2 m, maka 1 cm^-3 = 10^6 m^-3; nilai numerik densitas dalam cm^-3 dikalikan 10^6 untuk memperoleh nilai dalam m^-3. Dalam pendekatan plasma elektron dingin, E_0 ~= 96,1 GV/m sqrt(n_e/(10^18 cm^-3)), sehingga medan berubah mengikuti akar kuadrat densitas (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>n_e densitas elektron dalam cm^-3 atau m^-3; E_0 medan pemecah dalam V/m atau GV/m; 1 GV/m = 10^9 V/m; faktor 10^6 adalah konversi satuan volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_e(m^-3) = 10^6 n_e(cm^-3); E_0(GV/m) ~= 96,1 sqrt(n_e(cm^-3)/10^18). Langkah 1: kalikan angka densitas cm^-3 dengan 10^6 untuk memperoleh m^-3. Langkah 2: masukkan angka densitas dalam cm^-3 ke rumus medan, kemudian ambil akar kuadrat rasio densitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n_e = 1,00 x 10^18 cm^-3, densitas SI adalah 1,00 x 10^24 m^-3 dan E_0 ~= 96,1 GV/m. Langkah hitung: kalikan densitas dengan 10^6, lalu hitung 96,1 sqrt(1,00). Latihan: konversikan 3,00 x 10^17 cm^-3 ke m^-3 dan hitung E_0. (Jawaban: 3,00 x 10^23 m^-3 dan 52,6 GV/m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi konversi pada densitas elektron dan medan pemecah, tanpa membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D memudahkan penggunaan persamaan pada 17A dan pemeriksaan densitas pada 17C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan densitas cm^-3 dengan 10^-6, bukan 10^6, membalik konversi volume dan menghasilkan densitas yang salah sebesar faktor 10^12.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan diagnostik utama eksperimen plasma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan besaran eksperimen yang perlu diukur dengan diagnostik yang lazim digunakan untuk plasma dan berkas keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan densitas, distribusi energi, muatan, ukuran berkas, dan emisi radiasi dengan diagnostik yang sesuai serta satuan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Interferometri dapat mengukur densitas elektron terintegrasi sepanjang lintasan pandang, sedangkan spektrometer magnetik memetakan energi berkas dari pembelokan muatan dalam medan magnet. Pengukuran muatan, profil berkas, dan emisi radiasi melengkapi evaluasi keluaran, tetapi setiap diagnostik memerlukan kalibrasi dan interpretasi yang sesuai dengan geometri eksperimen (Knoll, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Interferometri adalah pengukuran perubahan fase cahaya; spektrometer magnetik adalah instrumen pemisah energi berdasarkan pembelokan; muatan Q diukur dalam C; energi elektron biasanya dinyatakan dalam eV; densitas n_e dalam m^-3; profil berkas menyatakan distribusi spasial intensitas atau muatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah elektron N = Q/e; perubahan fase interferometri dalam pendekatan lintasan seragam memenuhi Delta phi = (omega_probe/c) integral(n_ref - n_phase) dl, dengan n_ref indeks bias refraksi plasma dan n_phase indeks fase plasma. Langkah 1: ukur Q dan hitung N = Q/e untuk memperoleh jumlah elektron. Langkah 2: gunakan perubahan fase terukur bersama panjang lintasan dan model optik untuk menaksir densitas, lalu cocokkan hasil dengan diagnostik lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk muatan berkas Q = 100 pC = 1,00 x 10^-10 C, jumlah elektronnya N = Q/e = (1,00 x 10^-10 C)/(1,602176634 x 10^-19 C) = 6,24 x 10^8 elektron. Langkah hitung: ubah pC menjadi C, lalu bagi dengan muatan elementer. Latihan: berapa jumlah elektron pada 50,0 pC? (Jawaban: 3,12 x 10^8 elektron)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merangkum prinsip pemilihan diagnostik, bukan prosedur konstruksi detektor atau pembahasan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 17E memakai parameter rancangan dari 17C dan konversi satuan dari 17D untuk menafsirkan hasil eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fase interferometri sebagai densitas lokal tanpa memperhitungkan integrasi sepanjang lintasan pandang dapat menghasilkan interpretasi densitas yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Sinar Kosmik dan Astropartikel (Buku 09)</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menghubungkan mekanisme percepatan plasma dan astrofisika partikel dengan sumber sinar kosmik, metode deteksi, serta evaluasi terukur atas materi 18 bab Buku 08, tanpa mengulang pembahasan akselerator RF konvensional Buku 06.</p>
  <details>
  <summary><h3>A. Akselerator kosmik alami jauh melampaui energi LHC dan plasma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada energi sinar kosmik, batas kurungan magnetik sumber astrofisika, dan perbandingan skalanya dengan LHC serta akselerator plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi maksimum proton dari ukuran dan medan magnet sumber dengan kriteria Hillas serta mengubah hasilnya ke joule dan elektronvolt.</p>
  <h4>Poin bahasan</h4><p>Untuk partikel bermuatan, syarat kurungan dalam sumber berjari-jari R ialah jari-jari Larmor rL tidak melebihi R, sehingga pada limit relativistik energi maksimum diperkirakan Emax ≈ ZeBRc. Proton sinar kosmik berenergi 10^20 eV membawa energi sekitar 16,02176634 J, jauh di atas energi proton 6,8 TeV dalam satu berkas LHC pada operasi 13,6 TeV pusat massa (Gaisser et al., 2016, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Emax adalah energi maksimum (J atau eV), Z adalah nomor muatan dalam satuan muatan elementer, e = 1,602176634 × 10^-19 C, B adalah medan magnet (T), R adalah ukuran sumber (m), c = 299792458 m s^-1, dan rL adalah jari-jari Larmor (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>rL = E/(ZeBc) dan Emax ≈ ZeBRc; langkah 1: ubah B dan R ke T dan m, lalu hitung ZeBRc dalam joule; langkah 2: bagi hasil joule dengan 1,602176634 × 10^-19 untuk memperoleh eV, kemudian bandingkan dengan 10^20 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proton pada sumber dengan B = 1,00 × 10^-10 T dan R = 3,085677581 × 10^19 m, Emax = eBRc = 0,148204 J = 9,251 × 10^17 eV; jawaban menunjukkan sumber ini belum mencapai 10^20 eV. Latihan: jika B dinaikkan menjadi 1,00 × 10^-9 T dengan R tetap, berapa Emax? (Jawaban: 1,48204 J = 9,251 × 10^18 eV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rekayasa rinci sumber astrofisika atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 18A menjadi landasan skala energi bagi perbandingan mekanisme pada 18B dan pengamatan pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menghilangkan faktor c pada E ≈ ZeBRc ketika B dinyatakan dalam tesla dan R dalam meter.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan percepatan gelombang plasma vs percepatan Fermi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan mekanisme transfer energi langsung dari medan gelombang plasma dengan akumulasi energi melalui tumbukan berulang pada awan magnetik atau gelombang kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pertambahan energi pada satu lintasan plasma dan fraksi kenaikan energi per interaksi Fermi orde kedua untuk parameter yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan medan konstan, energi yang diperoleh partikel bermuatan sepanjang jarak akselerasi L adalah ΔW = qEL, sedangkan pada Fermi orde kedua untuk awan magnetik bergerak lambat, fraksi kenaikan rata-rata per interaksi diperkirakan ΔE/E ≈ (4/3)(u/c)^2. Kedua persamaan menggambarkan rezim dan asumsi berbeda, sehingga medan puncak plasma tidak dapat langsung dibandingkan dengan laju percepatan Fermi tanpa memperhitungkan panjang lintasan dan jumlah interaksi (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔW adalah energi yang diperoleh (J atau eV), q adalah muatan (C), E adalah medan listrik akselerasi (V m^-1), L adalah jarak (m), ΔE/E adalah fraksi kenaikan energi tanpa satuan, u adalah kecepatan karakteristik awan magnetik (m s^-1), dan c adalah kecepatan cahaya (m s^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔW = qEL dan (ΔE/E)Fermi ≈ (4/3)(u/c)^2; langkah 1: hitung ΔW dalam joule lalu bagi dengan e untuk menyatakan hasil dalam eV; langkah 2: masukkan rasio u/c ke rumus Fermi untuk memperoleh fraksi kenaikan per interaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron dengan q = e pada E = 100 GV m^-1 dan L = 0,100 m, ΔW = 1,602176634 × 10^-19 × 1,00 × 10^11 × 0,100 J = 1,602176634 × 10^-9 J = 10,0 GeV; untuk Fermi orde kedua dengan u = 0,0100c, ΔE/E ≈ 1,33333 × 10^-4 atau 0,0133333% per interaksi. Latihan: berapa fraksi Fermi jika u = 0,0200c? (Jawaban: 5,33333 × 10^-4 atau 0,0533333% per interaksi.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan model nonlinear gelombang kejut atau desain eksperimen plasma, dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 18B memakai skala sumber pada 18A dan menyiapkan pembahasan observasi partikel pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dicegah ialah menerapkan rumus Fermi orde kedua yang sebanding dengan (u/c)^2 sebagai rumus Fermi orde pertama pada gelombang kejut.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan detektor partikel laboratorium dengan observatorium langit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri kesamaan prinsip pengukuran partikel di laboratorium dan observatorium, dengan perhatian pada energi datang, deposisi energi, kalibrasi, dan rekonstruksi shower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah energi sinar kosmik dalam eV ke joule dan menghitung energi pusat massa tumbukan proton pada sasaran diam.</p>
  <h4>Poin bahasan</h4><p>Detektor laboratorium dan observatorium sama-sama mengubah interaksi partikel menjadi sinyal terukur, tetapi observatorium sinar kosmik sering merekonstruksi energi primer dari shower sekunder di atmosfer. Untuk proton berenergi tinggi yang menumbuk proton diam, pendekatan energi target diam memberi s ≈ 2mpc^2Elab dan memperlihatkan mengapa energi laboratorium sangat besar tidak setara secara langsung dengan energi pusat massa berkas bertumbukan (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Elab adalah energi total partikel datang dalam kerangka sasaran diam (GeV), mp c^2 = 0,938272088 GeV adalah energi diam proton, s adalah kuadrat energi pusat massa (GeV^2), √s adalah energi pusat massa (GeV), dan 1 eV = 1,602176634 × 10^-19 J.</p>
  <h4>Rumus &amp; prosedur</h4><p>s = 2(mp c^2)Elab + 2(mp c^2)^2 dan √s = √s; langkah 1: nyatakan Elab dan mp c^2 dalam GeV lalu hitung s; langkah 2: ambil akar kuadrat s untuk memperoleh √s dan konversikan Elab ke joule bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Elab = 1,00 PeV = 1,00 × 10^6 GeV, √s = √[2(0,938272088)(1,00 × 10^6) + 2(0,938272088)^2] GeV = 1369,27 GeV; energi datangnya adalah 1,602176634 × 10^-4 J. Latihan: hitung √s untuk Elab = 10,0 PeV. (Jawaban: 4329,17 GeV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pengukuran dan hubungan kerangka energi, bukan konstruksi rinci detektor atau akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 18C menerapkan mekanisme pada 18B ke pengamatan dan mengantar sintesis lintas bidang pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyamakan energi laboratorium 1 PeV dengan energi pusat massa 1 PeV pada tumbukan proton dengan sasaran diam.</p>
  </details>
  <details>
  <summary><h3>D. Rangkuman kesinambungan Cabang Fisika Nuklir dan Partikel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan kesinambungan konsep dari inti dan partikel hingga sinar kosmik melalui kekekalan, interaksi, peluruhan, dan pengukuran probabilistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah kejadian harapan dari luminositas terintegrasi dan tampang lintang serta menjelaskan satuan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Dalam eksperimen tumbukan, jumlah kejadian harapan sebelum efisiensi dan seleksi adalah N = Lint σ, yang menghubungkan besaran eksperimental dengan peluang interaksi mikroskopik. Hubungan ini melengkapi konsep kekekalan energi-momentum dan identifikasi partikel yang dipakai untuk menghubungkan fisika nuklir, fisika partikel, dan pengamatan astropartikel (Griffiths, 2008, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah kejadian harapan (tanpa satuan), Lint adalah luminositas terintegrasi (cm^-2 atau satuan invers luas), dan σ adalah tampang lintang (cm^2); 1 fb^-1 = 10^39 cm^-2 dan 1 pb = 10^-36 cm^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = Lintσ; langkah 1: samakan satuan luminositas dan tampang lintang, misalnya fb^-1 dan pb dengan faktor konversi 10^3; langkah 2: kalikan keduanya untuk memperoleh jumlah kejadian harapan tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Lint = 2,00 fb^-1 dan σ = 3,00 pb, N = (2,00 × 10^39 cm^-2)(3,00 × 10^-36 cm^2) = 6,00 × 10^3 kejadian harapan sebelum efisiensi. Latihan: tentukan N untuk 0,500 fb^-1 dan 4,00 pb. (Jawaban: 2,00 × 10^3 kejadian harapan.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merangkum kaitan konsep dan tidak mengulang pembahasan akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 18D menyintesis hasil 18A sampai 18C dan menjadi dasar evaluasi capaian pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah mengalikan fb^-1 dengan pb tanpa faktor konversi 10^3 sehingga jumlah kejadian menjadi seribu kali terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengukur penguasaan materi 18 bab Buku 08 melalui butir konseptual dan hitungan yang mewakili kesinambungan fisika nuklir, partikel, plasma, dan astropartikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase nilai dari 18 butir berbobot sama dan mengklasifikasikan hasil berdasarkan ambang ketuntasan 80%.</p>
  <h4>Poin bahasan</h4><p>Instrumen evaluasi memakai satu butir bernilai sama untuk setiap bab sehingga skor persentase dapat dihitung sebagai 100S/(18m), dengan S jumlah nilai yang diperoleh dan m nilai maksimum per butir. Butir hitungan harus memeriksa konsistensi satuan serta penalaran fisik, bukan hanya substitusi angka ke rumus (Knoll, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah skor total yang diperoleh (poin), m adalah skor maksimum tiap butir (poin), n = 18 adalah jumlah butir, dan P adalah persentase penguasaan (%); ambang ketuntasan yang digunakan ialah P ≥ 80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = 100S/(nm), dengan n = 18; langkah 1: hitung skor maksimum 18m dan jumlahkan skor S; langkah 2: hitung P, bulatkan sesuai aturan penilaian yang ditetapkan, lalu bandingkan dengan ambang 80%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 18 butir masing-masing bernilai maksimum 5 poin dan peserta memperoleh S = 78 poin, skor maksimum = 18 × 5 = 90 poin dan P = 100 × 78/90 = 86,666...% = 86,7% hingga satu angka di belakang koma, sehingga tuntas. Latihan: jika S = 72 dari maksimum 90, apakah tuntas? (Jawaban: P = 80,0%, sehingga tuntas.)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini hanya menilai penguasaan 18 bab Buku 08 dan tidak membahas akselerator RF konvensional yang dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Subbab 18E menutup rangkaian setelah 18D dengan menguji keterpaduan konsep dari 18A, 18B, 18C, dan 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah membagi skor perolehan dengan jumlah butir saja tanpa memasukkan nilai maksimum per butir.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Gaisser, T. K., Engel, R., &amp; Resconi, E. (2016). Cosmic Rays and Particle Physics (2nd ed.). Cambridge University Press. ISBN 978-0-521-01646-9.</li>
<li>Wilson, E. J. N. (2001). An Introduction to Particle Accelerators. Oxford University Press. ISBN 978-0-19-850829-8.</li>
<li>Knoll, G. F. (2010). Radiation Detection and Measurement (4th ed.). John Wiley &amp; Sons. ISBN 978-0-470-13148-0.</li>
<li>Griffiths, D. (2008). Introduction to Elementary Particles (2nd rev. ed.). Wiley-VCH. ISBN 978-3-527-40601-2.</li>
</ul>