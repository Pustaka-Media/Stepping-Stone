<h1>Angin yang Berputar: Aerodinamika Bilah dan PLTB</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Pembangkit listrik tenaga bayu (PLTB): sumber energi angin — sirkulasi atmosfer, gaya Coriolis, kerapatan udara, dan topografi; profil vertikal angin dan intensitas turbulensi; hukum Betz dan teori momentum satu dimensi; klasifikasi turbin (HAWT vs VAWT) dan skala turbin modern; aerodinamika bilah (geometri airfoil, sudut serang, lift-to-drag, stall, dan segitiga kecepatan); metode Blade Element Momentum (BEM) beserta koreksi Prandtl dan Glauert; kurva daya, $C_P(\lambda, \beta)$, dan regulasi operasi; perancangan geometri chord/twist serta struktur komposit bilah; kendali pitch, yaw, torsi, dan keselamatan; beban menara, fondasi, serta standar desain IEC 61400-1:2019; efek wake dan tata letak ladang angin; dampak lingkungan dan akustik ringkas; pengujian kinerja IEC 61400-12-1:2022 dan integrasi jaringan; distribusi Weibull, faktor kapasitas, dan LCOE (NREL 2024); studi kasus PLTB Sidrap (75 MW) dan PLTB Tolo Jeneponto (72 MW); serta tren lepas pantai dan terapung. TIDAK membahas sifat fluida dasar udara penuh (milik Buku 01 Mekanika Fluida), tidak membahas analisis lapisan batas turbulen CFD penuh (milik Buku 09–10 Mekanika Fluida), tidak membahas siklus pembangkit panas bumi/surya/hidro (milik Buku 28, 30, dan 32), tidak membahas penyimpanan energi baterai skala utilitas secara detail (milik Buku 34), dan tidak membahas kebijakan tarif serta bauran energi nasional (milik Buku 35).</p>

<p><strong>Profil buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Pembangkit Daya Termal dan Mesin Energi Terbarukan | 20 bab, 107 subbab | Standar satuan SI, IEC 61400-1:2019, dan IEC 61400-12-1:2022.</p>

<details>
<summary><h2>Bab 1: Sumber Energi Angin dan Sirkulasi Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan asal-usul fisik angin dari pemanasan surya tak merata, gaya Coriolis, dan sifat aliran udara di dekat permukaan bumi sebagai bahan baku PLTB.</p>
  <details>
  <summary><h3>A. Pemanasan surya diferensial dan gradien tekanan atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana radiasi matahari membangkitkan beda tekanan horizontal yang mendorong massa udara bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan ketimpangan kalor lintang dan laut–darat dengan kecepatan angin skala lokal maupun regional.</p>
  <h4>Poin bahasan</h4><p>Konveksi skala planet (sel Hadley, Ferrel, Polar), gradien tekanan horizontal, serta siklus angin laut–darat harian di pesisir.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya gradien tekanan per satuan massa: $a_p = -\frac{1}{\rho}\nabla p$, dengan $\rho$ rapat massa udara ($\text{kg/m}^3$) dan $p$ tekanan (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi gradien suhu permukaan, periksa apakah pola angin didominasi sirkulasi sinoptik atau termal lokal, lalu petakan arah dominannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beda tekanan $400\ \text{Pa}$ pada jarak $100\ \text{km}$ di udara $\rho = 1{,}225\ \text{kg/m}^3$ memberi percepatan gradien $3{,}27 \times 10^{-3}\ \text{m/s}^2$. Latihan: jelaskan mengapa angin laut paling kuat siang menjelang sore di pesisir Sulawesi Selatan. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan klimatologi atmosfer global ataupun simulasi cuaca numerik WRF.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membahas profil vertikal angin pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira angin selalu bertiup tegak lurus dari suhu panas ke dingin tanpa memperhitungkan rotasi bumi.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Coriolis dan angin geostrofik di atmosfer bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran rotasi bumi dalam membelokkan aliran udara skala besar di atas lapisan batas atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung parameter Coriolis pada lintang geografis tertentu dan membedakan arah belokan belahan bumi utara–selatan.</p>
  <h4>Poin bahasan</h4><p>Parameter Coriolis $f = 2\Omega\sin\phi$, keseimbangan geostrofik, serta peredaman efek Coriolis dekat khatulistiwa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sudut bumi $\Omega = 7{,}292 \times 10^{-5}\ \text{rad/s}$; lintang $\phi$ (derajat); angin geostrofik $U_g = \frac{1}{\rho f}\frac{\partial p}{\partial n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $f$ sesuai lintang lokasi tapak, bandingkan besar gaya Coriolis terhadap gesekan permukaan, lalu tentukan tinggi lapisan gesek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintang $4^\circ\ \text{LS}$ (sekitar Sulawesi Selatan), $|f| = 1{,}02 \times 10^{-5}\ \text{s}^{-1}$, hampir sepersepuluh nilai di Eropa ($\phi = 50^\circ$, $f = 1{,}12 \times 10^{-4}\ \text{s}^{-1}$). Latihan: hitung $f$ untuk lintang $10^\circ\ \text{LU}$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Gelombang Rossby dan sistem siklon tropis ekstrem tidak dimodelkan secara dinamis di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa karakteristik angin tropis berbeda dari lintang menengah saat analisis tapak Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda dan besar kecil $\sin\phi$ di wilayah khatulistiwa sehingga rumus geostrofik memberikan kecepatan tak realistis.</p>
  </details>
  <details>
  <summary><h3>C. Kepadatan udara dan koreksi ketinggian serta suhu tapak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh elevasi lokasi dan suhu lingkungan terhadap energi kinetik aliran angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi nilai rapat massa udara dari kondisi standar permukaan laut menuju elevasi dan suhu tapak aktual.</p>
  <h4>Poin bahasan</h4><p>Hukum gas ideal udara kering, koreksi kelembapan udara tropis, serta dampak langsung penurunan $\rho$ terhadap daya keluaran turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat massa udara kering $\rho = \frac{p}{R_d T}$ dengan $R_d = 287{,}05\ \text{J/(kg}\cdot\text{K)}$, standar permukaan laut $\rho_0 = 1{,}225\ \text{kg/m}^3$ pada $15^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tekanan absolut $p$ (atau estimasi barometrik terhadap elevasi) dan suhu $T$ dalam Kelvin, lalu evaluasi $\rho$ untuk perhitungan kerapatan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tapak perbukitan pada $p = 94\ \text{kPa}$ dan $T = 30^\circ\text{C}$ ($303{,}15\ \text{K}$) memiliki $\rho = 1{,}080\ \text{kg/m}^3$, turun $11{,}8\%$ dari $\rho_0$. Latihan: hitung $\rho$ pada $T = 25^\circ\text{C}$ dan $p = 101{,}3\ \text{kPa}$. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Sifat viskositas dan termofisika udara lengkap telah dibahas di Buku 01 (Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi rumus daya angin Bab 3A dan normalisasi kurva daya IEC 61400-12-1 pada Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka konstan $1{,}225\ \text{kg/m}^3$ di lokasi dataran tinggi panas sehingga prediksi produksi listrik terlalu optimistis sekitar $10\text{–}15\%$.</p>
  </details>
  <details>
  <summary><h3>D. Lapisan batas atmosfer, gesekan permukaan, dan topografi lokal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana kekasaran tanah, pepohonan, dan bukit memperlambat angin dekat tanah serta meningkatkan turbulensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan panjang kekasaran $z_0$ dengan jenis tutupan lahan di sekitar rencana lokasi turbin.</p>
  <h4>Poin bahasan</h4><p>Definisi kelas kekasaran (laut tenang, padang rumput, semak, hutan, perkotaan), efek percepatan puncak bukit (*speed-up*), dan zona teduh (*wake* penghalang).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kekasaran aerodinamik $z_0$ (m): air terbuka $\approx 0{,}0002\ \text{m}$, rumput pendek $\approx 0{,}03\ \text{m}$, hutan/permukiman $\approx 0{,}5\text{–}1{,}0\ \text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Survei radius $1\text{–}3\ \text{km}$ di sekeliling tapak menurut sektor arah angin, klasifikasikan $z_0$ tiap sektor, lalu catat penghalang lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbukitan halus tanpa pepohonan di jalur angin dominan dapat mempercepat kecepatan puncak bukit hingga $10\text{–}20\%$ dibanding dataran depan, tetapi lereng curam $> 15^\circ$ memicu separasi aliran. Latihan: taksir $z_0$ untuk area sawah datar di pesisir. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan CFD lanskap kompleks (seperti WAsP/OpenFOAM) hanya disinggung sebagai alat lanjut di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi hukum profil vertikal logaritmik dan pangkat di Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan turbin di balik bukit curam atau barisan pohon tinggi tanpa memeriksa zona resirkulasi dan lonjakan turbulensi.</p>
  </details>
  <details>
  <summary><h3>E. Peta klasifikasi kekhasan energi angin untuk pembangkitan listrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan tantangan variabilitas angin terhadap sumber pembangkit termal konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan sifat kubik daya angin dengan kebutuhan tinggi menara dan strategi operasi jaringan.</p>
  <h4>Poin bahasan</h4><p>Intermitensi skala detik hingga musiman, kerapatan daya volumetrik rendah dibanding air/uap, dan pentingnya pemilihan lokasi berangin konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan daya angin $\frac{P}{A} = \frac{1}{2}\rho U^3$ ($\text{W/m}^2$); fluktuasi kecepatan $\Delta U$ teramplifikasi tiga kali lipat pada daya ($\Delta P/P \approx 3\Delta U/U$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi angin rata-rata tahunan sekaligus simpangan bakunya sebelum memutuskan kelayakan desain mekanis maupun ekonomi PLTB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan kecepatan angin rata-rata dari $6\ \text{m/s}$ ke $7\ \text{m/s}$ ($+16{,}7\%$) menaikkan kerapatan daya dari $132{,}3$ ke $210{,}1\ \text{W/m}^2$ ($+58{,}8\%$). Latihan: hitung rasio daya angin antara $8\ \text{m/s}$ dan $5\ \text{m/s}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bauran energi nasional dan kebijakan tarif EBT berada di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks sumber energi dengan arsitektur turbin angin pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menilai kelayakan tapak hanya dari kecepatan angin sesaat saat survei siang hari tanpa data pengukuran satu tahun penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Profil Vertikal Angin, Geseran, dan Turbulensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengekstrapolasi kecepatan angin dari tiang ukur ke tinggi hub serta mengukur intensitas turbulensi sebagai beban fatik bilah.</p>
  <details>
  <summary><h3>A. Hukum pangkat (Hellmann) untuk ekstrapolasi tinggi hub</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi data kecepatan angin tiang anemometer ke elevasi poros rotor turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kecepatan angin di tinggi hub $z_h$ memakai eksponen geseran $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Persamaan empiris hukum pangkat, nilai lazim $\alpha$ menurut kestabilan atmosfer dan kekasaran, serta batas keakuratannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus hukum pangkat: $U(z) = U(z_{\text{ref}})\left(\frac{z}{z_{\text{ref}}}\right)^\alpha$, dengan $\alpha \approx 0{,}14$ (1/7) untuk dataran terbuka netral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan data $U(z_{\text{ref}})$ berasal dari kondisi rata-rata 10 menit; estimasi $\alpha$ lokal dari dua ketinggian sensor bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $U(50\ \text{m}) = 7{,}25\ \text{m/s}$ dan $\alpha = 0{,}14$ (acuan NREL darat), maka pada $z_h = 80\ \text{m}$ diperoleh $U = 7{,}25(80/50)^{0,14} = 7{,}74\ \text{m/s}$. Latihan: hitung $U(100\ \text{m})$ bila $\alpha = 0{,}20$. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku di dalam zona resirkulasi tepat di balik tebing atau bangunan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung saat menentukan distribusi Weibull di tinggi hub pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai baku $\alpha = 0{,}14$ di hutan lebat atau kondisi malam stabil yang sebenarnya bisa memiliki $\alpha > 0{,}30$.</p>
  </details>
  <details>
  <summary><h3>B. Profil logaritmik dan panjang kekasaran permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan profil angin atmosfer netral dari teori lapisan permukaan Prandtl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan hasil profil logaritmik terhadap hukum pangkat pada variasi kekasaran.</p>
  <h4>Poin bahasan</h4><p>Konstanta von Kármán $\kappa = 0{,}4$, kecepatan gesek $u_*$, profil logaritmik netral, dan pergeseran bidang nol (*zero-plane displacement*).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil logaritmik: $U(z) = \frac{u_*}{\kappa}\ln\left(\frac{z}{z_0}\right)$, sehingga $\frac{U(z_2)}{U(z_1)} = \frac{\ln(z_2/z_0)}{\ln(z_1/z_0)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $z_0$ dari peta tutupan lahan atau regresi dua tinggi pengukuran, lalu cek apakah kestabilan termal mendekati netral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $z_0 = 0{,}03\ \text{m}$ dan $U(50\ \text{m}) = 7{,}0\ \text{m/s}$, kecepatan pada $z = 80\ \text{m}$ adalah $7{,}0 \times \ln(80/0{,}03)/\ln(50/0{,}03) = 7{,}44\ \text{m/s}$. Latihan: ulangi bila $z_0 = 0{,}5\ \text{m}$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Koreksi stabilitas Monin–Obukhov lanjutan tidak diturunkan lengkap di buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman mengapa menara tinggi menaikkan produksi energi lebih besar di darat dibanding di lepas pantai.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus logaritmik ketika $z \le z_0$ atau di atas permukaan kanopi hutan tanpa menggeser titik acuan ketinggian.</p>
  </details>
  <details>
  <summary><h3>C. Intensitas turbulensi (TI) dan kelas turbulensi IEC 61400-1</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tingkat kekasaran fluktuasi kecepatan angin dalam jendela waktu 10 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung TI dan memetakan kelas turbulensi IEC (A+, A, B, C) untuk pemilihan turbin.</p>
  <h4>Poin bahasan</h4><p>Rata-rata $\bar{U}$, simpangan baku $\sigma_U$, referensi $I_{\text{ref}}$ pada $15\ \text{m/s}$, serta dampak turbulensi terhadap beban fatik bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Intensitas turbulensi: $TI = \frac{\sigma_U}{\bar{U}}$; kelas IEC 61400-1:2019 menetapkan $I_{\text{ref}}$ sebesar $0{,}18$ (A+), $0{,}16$ (A), $0{,}14$ (B), dan $0{,}12$ (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data 10 menit ke dalam *bin* kecepatan angin selebar $1\ \text{m/s}$, hitung persentil ke-90 dari $TI$ pada $15\ \text{m/s}$, lalu bandingkan dengan $I_{\text{ref}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan rata-rata $\bar{U} = 10\ \text{m/s}$ dan simpangan baku $\sigma_U = 1{,}4\ \text{m/s}$, nilai $TI = 14\%$. Di lokasi perbukitan kompleks, $TI$ dapat naik di atas $16\%$ dan menuntut kelas turbin A. Latihan: hitung $TI$ bila $\sigma_U = 1{,}8\ \text{m/s}$ pada $15\ \text{m/s}$. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Desain ketahanan fatik detail balok komposit bilah dibahas pada rumpun Kekuatan Struktur dan Material.</p>
  <h4>Keterkaitan</h4><p>Menentukan kelas desain turbin IEC pada Bab 13 dan pemilihan lokasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $TI$ dari rata-rata harian atau bulanan alih-alih jendela baku 10 menit menurut IEC.</p>
  </details>
  <details>
  <summary><h3>D. Geseran arah angin (wind veer) dan kecepatan angin ekuivalen rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan variasi kecepatan dan arah angin di sepanjang sapuan vertikal diameter rotor modern yang lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami mengapa pengukuran kecepatan satu titik di hub saja makin kurang akurat pada rotor $> 120\ \text{m}$.</p>
  <h4>Poin bahasan</h4><p>Geseran kecepatan vertikal (*wind shear*) pada tinggi 20–160 m, perubahan arah terhadap tinggi (*veer*), dan konsep REWS (*Rotor Equivalent Wind Speed*).</p>
  <h4>Definisi &amp; notasi</h4><p>REWS (IEC 61400-12-1:2022): $U_{\text{eq}} = \left(\sum_i \frac{A_i}{A} U_i^3\right)^{1/3}$ dengan $A_i$ irisan luas segmen horizontal cakram rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi cakram rotor menjadi beberapa segmen ketinggian, bobotkan kubus kecepatan tiap segmen menurut fraksi luasnya, lalu tarik akar pangkat tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tiga segmen dengan fraksi luas $0{,}25$, $0{,}50$, dan $0{,}25$ serta kecepatan $7{,}0$, $8{,}0$, dan $8{,}8\ \text{m/s}$, diperoleh $U_{\text{eq}} = 8{,}00\ \text{m/s}$ (dibanding rata-rata linear $7{,}95\ \text{m/s}$). Latihan: hitung $U_{\text{eq}}$ bila segmen atas naik ke $9{,}5\ \text{m/s}$. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi detail sensor LiDAR terapung di lepas pantai (IEC TS 61400-50-4) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan profil vertikal Bab 2A ke standar pengujian kurva daya modern Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kecepatan antara puncak dan dasar sapuan bilah saat menaksir beban tekuk menara dan poros utama.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum turbulensi Kaimal dan von Kármán serta derau angin</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan distribusi energi fluktuasi angin menurut frekuensi sebagai masukan simulasi beban aeroelastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan skala waktu pusaran atmosfer besar dari frekuensi putaran rotor ($1P$, $3P$).</p>
  <h4>Poin bahasan</h4><p>Frekuensi putar $1P$, frekuensi lintasan bilah $3P$, puncak energi spektrum Kaimal, dan model normal turbulence (NTM).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada turbin 3 bilah berkecepatan $15\ \text{rpm}$, $1P = 0{,}25\ \text{Hz}$ dan $3P = 0{,}75\ \text{Hz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerapatan spektral angin dengan frekuensi alami menara agar terhindar dari resonansi struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila turbin beroperasi $12\ \text{rpm}$ ($1P = 0{,}20\ \text{Hz}$, $3P = 0{,}60\ \text{Hz}$), frekuensi alami menara *soft-stiff* umumnya ditempatkan di antara $0{,}25\text{–}0{,}50\ \text{Hz}$. Latihan: hitung $1P$ dan $3P$ untuk turbin kecil $60\ \text{rpm}$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Pembangkitan deret waktu angin turbulen 3D (TurbSim) hanya dicatat sebagai praktik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman beban siklik menara dan bilah di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mendesain kekakuan menara yang frekuensi alaminya berimpit dengan pita $1P$ atau $3P$ turbin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teori Momentum Satu Dimensi dan Hukum Betz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan batas efisiensi aerodinamik fundamental turbin angin ideal dari prinsip konservasi massa, momentum, dan energi.</p>
  <details>
  <summary><h3>A. Daya kinetik aliran udara bebas melalui luas sapuan rotor</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan dasar daya yang tersedia di aliran udara sebelum diekstraksi rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya angin tersedia untuk berbagai diameter rotor dan kecepatan angin.</p>
  <h4>Poin bahasan</h4><p>Laju aliran massa $\dot{m} = \rho A U_\infty$, energi kinetik per satuan massa $\frac{1}{2}U_\infty^2$, serta sensitivitas terhadap $D^2$ dan $U^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya angin tersedia: $P_{\text{avail}} = \frac{1}{2}\rho A U_\infty^3 = \frac{\pi}{8}\rho D^2 U_\infty^3$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $D$ dalam meter, $U_\infty$ dalam m/s, dan $\rho$ sesuai elevasi tapak dalam $\text{kg/m}^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor diameter $D = 114\ \text{m}$ ($A = 10.207\ \text{m}^2$, setara turbin PLTB Sidrap) pada $\rho = 1{,}225\ \text{kg/m}^3$ dan $U_\infty = 10\ \text{m/s}$ menghadapi daya angin $6{,}25\ \text{MW}$. Latihan: hitung $P_{\text{avail}}$ bila kecepatan turun ke $8\ \text{m/s}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Daya tersedia tidak sama dengan daya listrik keluaran generator karena dibatasi hukum Betz dan rugi efisiensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur penyebut untuk koefisien daya $C_P$ di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari rotor $R$ di dalam rumus $\frac{\pi}{8}\rho D^2 U^3$ sehingga luas sapuan meleset empat kali lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Model cakram aktuator dan faktor induksi aksial</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan rotor ideal sebagai cakram tipis berpori yang menciptakan lonjakan penurunan tekanan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyatakan kecepatan aliran di cakram rotor dan di *far wake* sebagai fungsi faktor induksi aksial $a$.</p>
  <h4>Poin bahasan</h4><p>Asumsi aliran tak mampat, tunak, tak berotasi, dan tanpa gesekan; pembuktian $U_d = \frac{1}{2}(U_\infty + U_w)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor induksi aksial: $a = \frac{U_\infty - U_d}{U_\infty}$, sehingga $U_d = U_\infty(1 - a)$ dan $U_w = U_\infty(1 - 2a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan konservasi momentum pada tabung arus terluar dan persamaan Bernoulli di hulu serta hilir cakram secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $a = 1/3$ dan $U_\infty = 12\ \text{m/s}$, kecepatan di bidang rotor adalah $U_d = 8\ \text{m/s}$ dan kecepatan jauh di hilir $U_w = 4\ \text{m/s}$. Latihan: jelaskan arti fisis bila $a = 0{,}5$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh menerapkan Bernoulli menembus cakram rotor karena terdapat ekstraksi energi kerja poros.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung penurunan gaya dorong $T$ dan batas Betz di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menulis satu persamaan Bernoulli dari hulu ke hilir melewati turbin sehingga membatalkan beda tekanan $\Delta p$ menjadi nol.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan batas Betz dan koefisien daya maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tidak ada turbin angin terbuka yang dapat mengekstraksi lebih dari 59,26% energi kinetik angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan $C_{P,\max} = 16/27$ melalui turunan pertama terhadap faktor induksi aksial $a$.</p>
  <h4>Poin bahasan</h4><p>Rumus $C_P(a) = 4a(1 - a)^2$, diferensiasi $dC_P/da = 0$, nilai optimum $a = 1/3$, dan makna fisis sisa energi di *wake*.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien daya: $C_P = \frac{P}{\frac{1}{2}\rho A U_\infty^3} = 4a(1 - a)^2$; maksimum di $a = \frac{1}{3}$ memberi $C_{P,\max} = \frac{16}{27} \approx 0{,}5926$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $a = 1/3$ untuk mendapatkan batas atas teoretis, lalu bandingkan dengan nilai $C_P$ turbin komersial ($0{,}42\text{–}0{,}50$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rotor $D = 114\ \text{m}$, $\rho = 1{,}225$, dan $U_\infty = 10\ \text{m/s}$ ($P_{\text{avail}} = 6{,}25\ \text{MW}$), batas Betz mutlaknya adalah $3{,}70\ \text{MW}$. Jika $C_P = 0{,}45$, daya porosnya $2{,}81\ \text{MW}$. Latihan: hitung $C_P$ bila $a = 0{,}25$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Batas Betz berlaku untuk rotor terbuka tanpa selubung (*diffuser-augmented* memerlukan volume kendali khusus).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan batas kinerja utama yang berulang kali dipakai dalam Bab 7, Bab 8, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas Betz $59{,}3\%$ disebabkan oleh gesekan mekanis bantalan atau efisiensi generator, bukan batas konservasi momentum aliran.</p>
  </details>
  <details>
  <summary><h3>D. Gaya dorong aksial (thrust) dan koefisien dorong C_T</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban dorong angin ke belakang yang wajib ditahan oleh poros utama, menara, dan fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi $C_T$ sebagai fungsi $a$ serta menginterpretasikan kondisi *brake state* saat $a > 0{,}5$.</p>
  <h4>Poin bahasan</h4><p>Persamaan gaya dorong $T = 2\rho A U_\infty^2 a(1-a)$, koefisien $C_T = 4a(1-a)$, dan koreksi empiris Glauert untuk $a > 0{,}4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien dorong: $C_T = \frac{T}{\frac{1}{2}\rho A U_\infty^2} = 4a(1-a)$; pada titik Betz ($a = 1/3$), $C_T = 8/9 \approx 0{,}889$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $a$; bila $a \le 0{,}4$ pakai rumus momentum klasik, sedangkan bila $a > 0{,}4$ gunakan koreksi *turbulent wake state* Glauert.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin $D = 114\ \text{m}$ pada $U_\infty = 10\ \text{m/s}$ ($\rho = 1{,}225$) dan $a = 1/3$ mengalami gaya dorong $T = \frac{8}{9} \times 625{,}2\ \text{kN} = 555{,}7\ \text{kN}$ ($\approx 56{,}6\ \text{ton-gaya}$). Latihan: hitung $C_T$ pada $a = 0{,}20$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Persamaan $C_T = 4a(1-a)$ gagal secara fisis saat $a > 0{,}5$ karena memprediksi arus balik negatif tak berbatas.</p>
  <h4>Keterkaitan</h4><p>Menjadi beban batas utama pada perhitungan momen guling fondasi dan menara di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih $a$ yang mendekati $0{,}5$ dengan asumsi menghasilkan daya terbesar, padahal $C_T$ memuncak di $1{,}0$ sementara $C_P$ justru jatuh ke nol.</p>
  </details>
  <details>
  <summary><h3>E. Rotasi wake dan pengaruh faktor induksi tangensial a'</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teori cakram aktuator untuk memperhitungkan pusaran udara yang berputar berlawanan arah rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa turbin dengan rasio kecepatan ujung (*TSR*) rendah mengalami rugi efisiensi rotasi *wake* yang besar.</p>
  <h4>Poin bahasan</h4><p>Konservasi momentum sudut, kecepatan tangensial di wake $2\Omega r a'$, faktor induksi tangensial $a'$, dan batas Glauert terhadap TSR $\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan rotor optimum Glauert (tanpa drag): $a' = \frac{1 - 3a}{4a - 1}$ serta $C_P$ meningkat asimtotik menuju $16/27$ saat $\lambda \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pengaruh $\lambda = \Omega R / U_\infty$; pada $\lambda \approx 1$ rugi rotasi wake sangat besar, sedangkan pada $\lambda \approx 7\text{–}9$ mendekati batas ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin multi-bilah pemompa air ($\lambda \approx 1$) secara teoretis sulit melampaui $C_P \approx 0{,}35$, sedangkan turbin 3 bilah modern ($\lambda \approx 8$) mendekati $C_P$ ideal $\approx 0{,}57$ (sebelum rugi profil & ujung). Latihan: hitung $a'$ bila $a = 0{,}30$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gesekan profil airfoil ($C_d$) dan rugi ujung bilah (dibahas lengkap pada Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori momentum 1D menuju teori Blade Element Momentum (BEM) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah kecepatan putar rotor tanpa batas akan selalu menaikkan daya meskipun gesekan drag sebanding dengan $W^2$.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan model ideal dan jembatan ke analisis rotor nyata</h3></summary>
  <p><strong>Catatan:</strong> Merangkum empat faktor utama yang menurunkan efisiensi rotor riil dari 59,3% menuju sekitar 45%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan selisih antara batas Betz dan kurva daya pabrikan pada katalog turbin komersial.</p>
  <h4>Poin bahasan</h4><p>Rugi rotasi wake, rugi jumlah bilah berhingga (Prandtl), rugi drag aerodinamik ($C_d/C_l$), serta efisiensi transmisi mekanis dan generator.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya listrik bersih: $P_{\text{elec}} = \eta_{\text{mech}} \eta_{\text{gen}} \eta_{\text{conv}} C_P \left(\frac{1}{2}\rho A U_\infty^3\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan dekomposisi efisiensi berurutan dari energi angin bebas menuju terminal tegangan menengah gardu PLTB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $C_{P,\text{aero}} = 0{,}48$, $\eta_{\text{gear}} = 0{,}97$, $\eta_{\text{gen}} = 0{,}96$, dan $\eta_{\text{conv}} = 0{,}97$, efisiensi total sistem angin-ke-listrik adalah $0{,}433$ ($43{,}3\%$). Latihan: sebutkan dampak jika turbin memakai *direct-drive* tanpa gearbox. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Rugi jaringan transmisi dan transformator step-up di luar batas terminal turbin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sekaligus menyiapkan peta efisiensi lengkap saat membaca kurva daya Bab 8 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $C_P$ aerodinamik rotor dengan efisiensi total angin-ke-listrik ($P_{\text{elec}}/P_{\text{avail}}$) tanpa memisahkan rugi drivetrain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arsitektur dan Klasifikasi Turbin Angin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan konfigurasi sumbu horizontal (HAWT) terhadap sumbu vertikal (VAWT) serta menjelaskan evolusi ukuran turbin modern.</p>
  <details>
  <summary><h3>A. Turbin sumbu horizontal (HAWT): upwind vs downwind</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan kelemahan penempatan rotor di depan versus di belakang menara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan industri pembangkit modern hampir sepenuhnya memilih konfigurasi HAWT *upwind* 3 bilah.</p>
  <h4>Poin bahasan</h4><p>Efek bayangan menara (*tower shadow*) pada downwind, kebutuhan kendali *yaw* aktif pada upwind, jarak aman bilah–menara (*clearance*).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi dominan komersial: HAWT *upwind*, 3 bilah, *pitch-regulated*, *variable-speed*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko tumbukan bilah terhadap menara akibat defleksi elastis versus kebisingan impulsif akibat bayangan menara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin *upwind* modern biasanya memiringkan poros utama (*tilt*) $4^\circ\text{–}6^\circ$ dan memiringkan bilah ke depan (*pre-cone*) $2^\circ\text{–}4^\circ$ guna menjauhkan ujung bilah dari menara. Latihan: sebutkan dua keuntungan mekanis rotor *downwind*. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Detail kinematika penggerak *yaw* elektrik dan hidrolik dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menentukan geometri acuan untuk seluruh analisis aerodinamika HAWT pada Bab 5–8.</p>
  <h4>Kesalahan umum</h4><p>Mengira rotor *downwind* bebas dari getaran kejut hanya karena dapat menyesuaikan arah angin sendiri tanpa motor *yaw*.</p>
  </details>
  <details>
  <summary><h3>B. Turbin sumbu vertikal (VAWT): Darrieus, Savonius, dan H-rotor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip kerja rotor sumbu vertikal yang menerima angin dari segala arah tanpa sistem *yaw*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan VAWT berbasis gaya drag (Savonius) dari berbasis gaya lift (Darrieus dan H-rotor).</p>
  <h4>Poin bahasan</h4><p>Profil lengkung *troposkien* Darrieus, kelemahan *self-starting* rendah, variasi sudut serang siklik $360^\circ$, dan posisi gearbox di dasar tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>TSR tipikal: Savonius ($\lambda \approx 0{,}8\text{–}1{,}0$, $C_P \approx 0{,}15\text{–}0{,}25$); Darrieus/H-rotor ($\lambda \approx 3\text{–}5$, $C_P \approx 0{,}30\text{–}0{,}40$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah aplikasi mengutamakan torsi awal tinggi atau efisiensi puncak, lalu cocokkan dengan rentang TSR dan akses perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Savonius kecil cocok sebagai anemometer atau turbin urban berangin sangat turbulen, sedangkan Darrieus skala MW mengalami beban fatik tinggi karena sudut serang berbalik arah tiap setengah putaran. Latihan: bandingkan keunggulan perawatan generator di permukaan tanah. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Analisis aerodinamika *double-multiple streamtube* (DMST) VAWT hanya disinggung sekilas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memberikan pembanding lengkap sebelum fokus pada HAWT skala utilitas di bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memilih VAWT untuk ladang angin skala besar tanpa menyadari keterbatasan efisiensi puncak dan beban siklik bantalan utama.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan jumlah bilah: perbandingan 1, 2, 3, dan multi-bilah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kompromi antara efisiensi aerodinamik, torsi awal, biaya material, dan kestabilan giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan rotor 3 bilah menjadi standar keseimbangan industri ketenagalistrikan.</p>
  <h4>Poin bahasan</h4><p>Soliditas rotor $\sigma = B c / (2\pi r)$, efek momen inersia saat *yawing* pada 2 bilah, serta dampak visual dan akustik.</p>
  <h4>Definisi &amp; notasi</h4><p>Soliditas tipikal: turbin modern 3 bilah ($\sigma \approx 0{,}03\text{–}0{,}05$); kincir pemompa air multi-bilah ($\sigma \approx 0{,}5\text{–}0{,}8$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan jumlah bilah $B$ terhadap kebutuhan lebar chord $c$ dan kecepatan putar desain agar soliditas tetap optimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengurangi jumlah bilah dari 3 menjadi 2 (pada TSR dan daya sama) memang menurunkan biaya satu bilah, tetapi menaikkan kecepatan ujung yang membuat derau aerodinamik meningkat serta menuntut *teetering hub*. Latihan: hitung soliditas rata-rata jika $B=3$, $c=2{,}0\ \text{m}$, $r=30\ \text{m}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estetika lanskap dan survei persepsi publik lokal secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke faktor rugi ujung Prandtl untuk jumlah bilah $B$ pada Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah jumlah bilah dari 3 menjadi 6 akan menggandakan daya listrik yang dipanen.</p>
  </details>
  <details>
  <summary><h3>D. Skala turbin modern: hukum kubik–kuadrat dan tren daya tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan ekonomis mengapa diameter rotor turbin darat dan lepas pantai terus membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi trade-off antara lonjakan daya ($D^2$) dan pertumbuhan massa bilah/menara ($D^3$).</p>
  <h4>Poin bahasan</h4><p>Hukum penskalaan geometris ($A \propto D^2$, $m \propto D^3$), peran inovasi serat karbon untuk menekan eksponen massa menuju $2{,}2\text{–}2{,}4$, dan rating spesifik ($P_r/A$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan daya spesifik (*specific power*): $p_s = \frac{P_{\text{rated}}}{\frac{\pi}{4}D^2}$ ($\text{W/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $p_s$ untuk membandingkan turbin tapak angin rendah ($p_s \approx 200\text{–}250\ \text{W/m}^2$) dengan angin kencang ($p_s \approx 350\text{–}450\ \text{W/m}^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin acuan darat NREL 2024 ($3{,}3\ \text{MW}$, $D = 148\ \text{m}$) memiliki $p_s = 192\ \text{W/m}^2$, jauh lebih rendah daripada turbin generasi lama ($> 350\ \text{W/m}^2$) agar mencapai faktor kapasitas tinggi di angin sedang. Latihan: hitung $p_s$ untuk turbin PLTB Sidrap ($2{,}5\ \text{MW}$, $D = 114\ \text{m}$). (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Turbin lepas pantai mengapung skala 15+ MW dibahas singkat sebagai tren teknologi pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis faktor kapasitas dan LCOE pada Bab 17 dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rotor yang lebih besar selalu otomatis lebih murah per kWh tanpa memperhitungkan batas logistik pengangkutan bilah darat.</p>
  </details>
  <details>
  <summary><h3>E. Anatomi komponen utama nacelle, rotor, drivetrain, dan menara</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sub-sistem mekanis dan elektris di dalam satu unit pembangkit tenaga bayu modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi jalur aliran energi mekanis dari bilah hingga transformator di dasar menara.</p>
  <h4>Poin bahasan</h4><p>Hub, *pitch bearing*, poros utama, *gearbox* (atau *direct-drive*), rem cakram, generator, *yaw drive*, anemometer nacelle, dan menara tubular baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai konversi: energi angin $\to$ rotor (torsi besar, rpm rendah) $\to$ gearbox (rasio $\approx 1:100$ bila ada) $\to$ generator $\to$ konverter penuh/DFIG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri fungsi tiap komponen utama beserta titik pemantauan getaran dan suhunya dalam skema pemeliharaan prediktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin 3 MW berputar pada $12\ \text{rpm}$ menghasilkan torsi poros utama $2{,}39\ \text{MN}\cdot\text{m}$; dengan gearbox rasio $1:100$, generator berputar $1.200\ \text{rpm}$ pada torsi jauh lebih kecil ($23{,}9\ \text{kN}\cdot\text{m}$). Latihan: hitung torsi poros utama untuk turbin $2{,}5\ \text{MW}$ pada $13\ \text{rpm}$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Rancangan detail roda gigi planet dan lilitan stator generator berada di rumpun Elemen Mesin dan Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta sistem untuk pembahasan kendali *pitch* dan *torque* di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan ukuran torsi statis poros utama saat hanya melihat daya MW tanpa membagi kecepatan sudut rendah $\omega$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Geometri Airfoil dan Mekanisme Gaya Lift–Drag</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara penampang sayap (airfoil) menghasilkan gaya angkat jauh lebih besar dari gaya hambat sebagai penggerak torsi turbin modern.</p>
  <details>
  <summary><h3>A. Nomenklatur geometri airfoil: chord, camber, dan ketebalan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter bentuk penampang 2D yang menentukan sifat aerodinamik bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca kode seri airfoil klasik (NACA 4-digit) dan keluarga khusus turbin angin (NREL S-series, DU, RISØ).</p>
  <h4>Poin bahasan</h4><p>Tepi depan (*leading edge*), tepi belakang (*trailing edge*), garis chord $c$, garis camber rata-rata, ketebalan relatif $t/c$, serta alasan pangkal bilah tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketebalan relatif $t/c$: pangkal bilah $30\text{–}45\%$ (atau silinder $100\%$), tengah $21\text{–}25\%$, ujung bilah $15\text{–}18\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tuntutan dominan setiap stasiun radial: kekuatan lentur di akar bilah vs rasio *lift-to-drag* tinggi di ujung bilah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: airfoil NACA 4418 memiliki camber maksimum $4\%$ di posisi $40\%$ chord dan ketebalan maksimum $18\%$ chord. Untuk chord $c = 2{,}5\ \text{m}$, tebal maksimumnya $0{,}45\ \text{m}$. Latihan: tafsirkan arti kode NACA 63-418 secara garis besar. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Pembuatan geometri spline airfoil lewat optimasi invers (XFOIL) berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemilihan airfoil per stasiun radial pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai airfoil sangat tipis ($t/c = 9\%$) di pangkal bilah dekat hub yang sebenarnya membutuhkan inersia penampang besar terhadap lentur.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi tekanan, teori Bernoulli, dan asal gaya angkat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme fisik perbedaan tekanan antara sisi isap (atas) dan sisi tekan (bawah) airfoil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan percepatan aliran, sirkulasi (Kutta–Joukowski), dan gaya resultan aerodinamik.</p>
  <h4>Poin bahasan</h4><p>Koefisien tekanan $C_p = (p - p_\infty)/q$, titik stagnasi di tepi depan, puncak isapan sisi atas, dan gaya gesek kulit pada lapisan batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan dinamik $q = \frac{1}{2}\rho W^2$; gaya angkat $L = q c C_l$ dan gaya hambat $D = q c C_d$ per satuan bentang bilah (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan distribusi tekanan normal dan tegangan geser tangensial sepanjang permukaan, lalu proyeksikan tegak lurus dan sejajar arah aliran relatif $W$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segmen bilah chord $c = 1{,}5\ \text{m}$, kecepatan relatif $W = 60\ \text{m/s}$, $\rho = 1{,}225$, dan $C_l = 1{,}0$, gaya angkat per meter bentang mencapai $L' = 3.307{,}5\ \text{N/m}$. Latihan: hitung gaya hambat $D'$ bila $C_d = 0{,}012$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Navier–Stokes lapisan batas turbulen penuh (dibahas di Buku 09–10 Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Mendasari dekomposisi gaya aksial dan tangensial pada teori BEM di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai penjelasan keliru 'waktu tempuh sama' (*equal transit time*) untuk menerangkan mengapa udara di atas airfoil mengalir lebih cepat.</p>
  </details>
  <details>
  <summary><h3>C. Sudut serang (angle of attack) dan kurva polars C_l, C_d, C_m</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ketergantungan koefisien gaya angkat, hambat, dan momen angguk terhadap orientasi airfoil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca kurva $C_l(\alpha)$, $C_d(\alpha)$, dan menemukan sudut serang efisiensi maksimum.</p>
  <h4>Poin bahasan</h4><p>Daerah linear (kemiringan $\approx 2\pi\ \text{rad}^{-1}$), sudut serang tanpa lift $\alpha_0$, *pitching moment* $C_m$ terhadap *quarter-chord*, dan batas linearitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan teoretis airfoil tipis tak kental: $\frac{dC_l}{d\alpha} \approx 2\pi\ \text{rad}^{-1} \approx 0{,}11\ \text{derajat}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $C_l$ dan $C_d$ terhadap $\alpha$ pada bilangan Reynolds desain, lalu tandai daerah operasi aman jauh di bawah titik *stall*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: airfoil ber-camber dengan $\alpha_0 = -3^\circ$ pada $\alpha = 5^\circ$ memberikan $C_l$ ideal sekitar $0{,}11 \times 8 = 0{,}88$ (nilai uji angin aktual biasanya sedikit lebih rendah karena ketebalan lapisan batas). Latihan: sebutkan arti nilai $C_m$ negatif di sekitar $0{,}25c$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran terowongan angin dengan koreksi dinding terowongan hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi tabel input wajib pada perhitungan iteratif BEM Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kurva polar airfoil dari uji model kecil ($\text{Re} = 10^5$) lalu memakainya mentah-mentah pada bilah 57 m ($\text{Re} = 5\times 10^6$).</p>
  </details>
  <details>
  <summary><h3>D. Rasio lift-to-drag (L/D) dan dampaknya terhadap torsi rotor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa memaksimalkan rasio $C_l/C_d$ jauh lebih penting daripada mengejar $C_l$ puncak saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih sudut serang desain yang memaksimalkan koefisien daya $C_P$ turbin.</p>
  <h4>Poin bahasan</h4><p>Kurva $C_l/C_d$ vs $\alpha$, nilai puncak lazim airfoil turbin ($L/D \approx 80\text{–}140$ di $\text{Re}$ tinggi), dan pengaruh kekotoran serangga/debu.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio luncur (*glide ratio*): $G = \frac{L}{D} = \frac{C_l}{C_d}$; penurunan $L/D$ dari $100$ ke $25$ dapat memangkas $C_P$ beberapa persen penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik singgung garis dari titik asal pada kurva $C_l$–$C_d$ (polar drag) untuk mengidentifikasi $\alpha_{\text{opt}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada $\alpha = 6^\circ$ diperoleh $C_l = 1{,}05$ dan $C_d = 0{,}009$, maka $L/D = 116{,}7$. Jika kekasaran tepi depan menaikkan $C_d$ menjadi $0{,}021$, maka $L/D$ anjlok ke $50$. Latihan: jelaskan efek langsung penurunan $L/D$ terhadap torsi saat angin sedang. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Perawatan pencucian bilah dan pelapisan hidrofobik dibahas secara kualitatif pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam rumus sudut serang desain Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut serang tepat pada $C_{l,\max}$ adalah titik kerja terbaik, padahal $C_d$ di sana melonjak tajam dan menurunkan $L/D$.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh bilangan Reynolds dan kekasaran permukaan bilah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sensitivitas kinerja airfoil terhadap skala ukuran bilah dan kondisi kebersihan tepi depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi pergeseran kinerja antara turbin skala mikro dan turbin komersial multi-MW.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{Re} = W c / \nu$, transisi laminar–turbulen pada permukaan bilah, serta desain airfoil *roughness-insensitive*.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde bilangan Reynolds: turbin kecil $\text{Re} \approx 10^5\text{–}3\times 10^5$; turbin utilitas 2–5 MW $\text{Re} \approx 3\times 10^6\text{–}8\times 10^6$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\text{Re}$ di tiap stasiun radial memakai kecepatan relatif $W$ dan panjang chord $c$, lalu pilih kurva polar yang bersesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r = 40\ \text{m}$, $W = 55\ \text{m/s}$, $c = 1{,}8\ \text{m}$, dan udara $\nu = 1{,}51 \times 10^{-5}\ \text{m}^2/\text{s}$, diperoleh $\text{Re} = 6{,}56 \times 10^6$. Latihan: hitung $\text{Re}$ untuk turbin mikro $W = 12\ \text{m/s}$, $c = 0{,}15\ \text{m}$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan pembentukan es atmosfer (*icing*) tropis rendah.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung sifat viskositas kinematik udara dari Buku 01 (Mekanika Fluida) ke aerodinamika bilah.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bilah yang baru selesai dipoles di pabrik tetap menghasilkan daya sama setelah bertahun-tahun tererosi hujan dan debu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Stall Aerodinamik, Dinamika Tak Tunak, dan Segitiga Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas separasi aliran saat sudut serang terlalu besar serta menyusun vektor segitiga kecepatan yang memutar rotor turbin.</p>
  <details>
  <summary><h3>A. Mekanisme separasi aliran dan stall statis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa gaya angkat anjlok mendadak dan gaya hambat melonjak saat sudut serang melampaui titik kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali gejala *trailing-edge stall* versus *leading-edge stall* pada kurva polar airfoil.</p>
  <h4>Poin bahasan</h4><p>Gradien tekanan berlawanan (*adverse pressure gradient*), titik separasi lapisan batas, daerah pusaran mati (*wake*), serta kejatuhan $C_l$ pada $\alpha > 12^\circ\text{–}16^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi pasca-*stall* dalam, gaya hambat mendominasi ($C_d$ dapat melampaui $1{,}0$ saat $\alpha \to 90^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva $C_l(\alpha)$ dan ekstrapolasi Viterna–Corrigan bila simulasi BEM membutuhkan data sudut serang besar hingga $90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat angin kencang mendadak tanpa perubahan *pitch*, turbin *stall-regulated* memanfaatkan turunnya $C_l$ dan naiknya $C_d$ untuk menahan kenaikan daya poros di atas rating generator. Latihan: sebutkan perbedaan *gentle stall* vs *abrupt stall*. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan detail *large-eddy simulation* (LES) aliran separasi tidak termasuk cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembahasan regulasi *stall* vs *pitch* pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korelasi linear $C_l = 2\pi\alpha$ ketika $\alpha$ sudah melewati $15^\circ$ sehingga gaya angkat diprediksi sangat berlebihan.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga kecepatan lokal pada penampang bilah berputar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan angin bebas aksial dan kecepatan tangensial akibat putaran bilah menjadi angin relatif $W$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menghitung besar kecepatan relatif $W$ serta sudut aliran masuk $\phi$.</p>
  <h4>Poin bahasan</h4><p>Komponen aksial $U_\infty(1-a)$, komponen tangensial $\Omega r(1+a')$, sudut aliran $\phi$, sudut *pitch*+puntir $\theta_p$, dan sudut serang $\alpha = \phi - \theta_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus segitiga kecepatan: $W = \sqrt{[U_\infty(1-a)]^2 + [\Omega r(1+a')]^2}$ dan $\tan\phi = \frac{U_\infty(1-a)}{\Omega r(1+a')}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu $a, a'$ (awal nol untuk iterasi), hitung $\phi$, kurangkan sudut pasang lokal $\theta_p = \beta + \theta_{\text{pitch}}$ untuk memperoleh $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r = 30\ \text{m}$, $\Omega = 1{,}4\ \text{rad/s}$ ($\Omega r = 42\ \text{m/s}$), $U_\infty = 10\ \text{m/s}$, $a = 0{,}30$, $a' = 0{,}01$, didapat $\tan\phi = 7/42{,}42 = 0{,}165 \Rightarrow \phi = 9{,}37^\circ$ dan $W = 43{,}0\ \text{m/s}$. Jika $\theta_p = 4^\circ$, maka $\alpha = 5{,}37^\circ$. Latihan: ulangi pada $r = 10\ \text{m}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kemiringan poros (*tilt*) atau kesalahan arah *yaw* pada formulasi 2D dasar ini.</p>
  <h4>Keterkaitan</h4><p>Persamaan paling sentral yang menjadi inti iterasi BEM pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda rumus menjadi $\alpha = \theta_p - \phi$ sehingga sudut serang bernilai negatif di seluruh bilah.</p>
  </details>
  <details>
  <summary><h3>C. Rasio kecepatan ujung (tip-speed ratio, TSR) dan batas kebisingan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan ujung bilah $\Omega R$ terhadap kecepatan angin bebas $U_\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung TSR operasi maupun TSR lokal $\lambda_r$ serta mengevaluasi batas akustik ujung bilah.</p>
  <h4>Poin bahasan</h4><p>Definisi $\lambda = \Omega R/U_\infty$, hubungan $\lambda_r = \lambda (r/R)$, serta batas kecepatan ujung $V_{\text{tip}} \approx 70\text{–}90\ \text{m/s}$ untuk menekan bising.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan ujung: $\lambda = \frac{\Omega R}{U_\infty}$; lokal: $\lambda_r = \frac{\Omega r}{U_\infty} = \lambda\frac{r}{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Omega$ maksimum yang diperbolehkan dari batas kecepatan ujung $V_{\text{tip,max}}$, lalu periksa rentang $\lambda$ optimum di daerah II kurva daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bilah $R = 57\ \text{m}$ dengan batas kecepatan ujung $80\ \text{m/s}$, putaran maksimumnya $13{,}4\ \text{rpm}$. Pada $U_\infty = 8\ \text{m/s}$, TSR desain $8$ dicapai pada $10{,}7\ \text{rpm}$. Latihan: hitung TSR saat angin $12\ \text{m/s}$ dan putaran tertahan di $13{,}4\ \text{rpm}$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran spektrum derau terperinci mengikuti IEC 61400-11 (dibahas ringkas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kontrol kecepatan variabel di Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan ujung turbin darat melewati $100\ \text{m/s}$ tanpa mempertimbangkan lonjakan kebisingan aerodinamik ($\propto V_{\text{tip}}^5$) dan erosi tepi depan.</p>
  </details>
  <details>
  <summary><h3>D. Stall tertunda akibat rotasi (efek Himmelskamp 3D)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pangkal bilah berputar mampu menghasilkan $C_l$ jauh lebih tinggi dari data terowongan angin 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan peran gaya sentrifugal dan gaya Coriolis di dalam lapisan batas dekat hub.</p>
  <h4>Poin bahasan</h4><p>Pompa sentrifugal fluida terpisah ke arah ujung bilah, penipisan lapisan batas di akar bilah, serta koreksi polar 3D (Snel/Du–Selig).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek 3D kuat saat $r/R < 0{,}3\text{–}0{,}4$ dan sudut serang mendekati atau melewati *stall*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan model koreksi *rotational augmentation* hanya pada segmen dalam bilah tempat rasio $c/r$ besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: airfoil pangkal yang di terowongan angin 2D *stall* pada $C_l = 1{,}1$ dapat mempertahankan $C_l > 1{,}6$ di posisi $r/R = 0{,}20$ saat berputar. Latihan: sebutkan mengapa efek ini melemah di ujung bilah ($r/R > 0{,}8$). (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan koreksi Navier–Stokes 3D penuh.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki akurasi prediksi torsi pada kecepatan angin tinggi di metode BEM Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koreksi Himmelskamp pada seluruh bentang bilah sampai ke ujung sehingga daya di angin kencang terhitung terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Stall dinamis dan histeresis gaya aerodinamik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan fenomena keterlambatan separasi aliran saat sudut serang berubah cepat akibat hembusan angin atau *yaw*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan lengkungan *loop* histeresis $C_l(\alpha)$ saat sudut serang naik versus turun.</p>
  <h4>Poin bahasan</h4><p>Percepatan hembusan (*gust*), kesalahan *yaw*, pelepasan vorteks tepi depan, serta model teknik Beddoes–Leishman (atau Øye).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu transien lapisan batas: $\tau \approx c / (2W)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan periode perubahan sudut serang $T_{\text{gust}}$ dengan $\tau$; bila sebanding, perilaku *unsteady* tidak boleh diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada chord $c = 2\ \text{m}$ dan $W = 40\ \text{m/s}$, konstanta waktu aliran $\tau \approx 0{,}025\ \text{s}$. Perubahan sudut serang mendadak $4^\circ$ akibat hembusan dapat memicu lonjakan beban angkat sesaat melebihi nilai statis. Latihan: jelaskan risiko fatik dari *loop* histeresis negatif. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Persamaan diferensial penuh Beddoes–Leishman dirujuk ke literatur aeroelastik khusus.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi analisis beban dinamis akibat turbulensi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gaya aerodinamik selalu berubah seketika tanpa jeda waktu terhadap hembusan angin cepat.</p>
  </details>
  <details>
  <summary><h3>F. Dekomposisi gaya lift dan drag menjadi gaya normal dan tangensial</h3></summary>
  <p><strong>Catatan:</strong> Memproyeksikan gaya aerodinamik dari sumbu aliran relatif ke sumbu poros rotor (dorong dan torsi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien gaya aksial $C_n$ dan tangensial $C_t$ per satuan panjang bilah.</p>
  <h4>Poin bahasan</h4><p>Hubungan trigonometri sudut aliran $\phi$: $C_n = C_l\cos\phi + C_d\sin\phi$ dan $C_t = C_l\sin\phi - C_d\cos\phi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya normal $p_N = \frac{1}{2}\rho W^2 c C_n$ (N/m); gaya tangensial pemutar $p_T = \frac{1}{2}\rho W^2 c C_t$ (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda positif $p_T$ searah putaran bilah; perhatikan bahwa bila $\phi$ kecil dan $C_d$ besar, $C_t$ bisa menjadi negatif (pengereman).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\phi = 9{,}37^\circ$, $C_l = 0{,}95$, $C_d = 0{,}012$, diperoleh $C_n = 0{,}939$ dan $C_t = 0{,}143$. Gaya normal hampir $6{,}6$ kali lebih besar daripada gaya pemutar torsi! Latihan: hitung $C_n$ dan $C_t$ saat $\phi = 20^\circ$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan momen angguk aerodinamik $C_m$ terhadap sumbu puntir bilah (dibahas di aeroelastisitas).</p>
  <h4>Keterkaitan</h4><p>Masukan langsung ke persamaan gaya elemen bilah pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan gaya angkat $L$ langsung sebagai gaya pemutar torsi tanpa mengalikan $\sin\phi$ dan mengurangkan $D\cos\phi$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Blade Element Momentum (BEM) Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan teori momentum cakram (Bab 3) dan teori elemen bilah (Bab 6) menjadi alat hitung standar industri untuk merancang dan memverifikasi kinerja rotor.</p>
  <details>
  <summary><h3>A. Prinsip annulus independen dan teori elemen bilah</h3></summary>
  <p><strong>Catatan:</strong> Membagi rotor menjadi cincin-cincin radial tipis dan mengasumsikan setiap cincin bebas berinteraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan persamaan diferensial gaya dorong $dT$ dan torsi $dQ$ untuk jumlah bilah $B$.</p>
  <h4>Poin bahasan</h4><p>Diskretisasi radius $r_1 \dots r_N$, lebar segmen $dr$, faktor soliditas lokal $\sigma(r) = \frac{Bc}{2\pi r}$, dan ekspresi $dT, dQ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen gaya: $dT = B p_N dr$ dan $dQ = B r p_T dr$, dengan daya elemen $dP = \Omega dQ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi bentang bilah dari akar ke ujung menjadi minimal 15–20 elemen radial untuk mendapatkan integrasi torsi yang halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika segmen di $r = 30\ \text{m}$ lebar $dr = 2\ \text{m}$ memiliki $p_T = 240\ \text{N/m}$ pada rotor $B = 3$, maka $dQ = 3(30)(240)(2) = 43{,}2\ \text{kN}\cdot\text{m}$. Latihan: hitung kontribusi dayanya pada $\Omega = 1{,}4\ \text{rad/s}$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Asumsi annulus independen tidak menangkap aliran radial lintas-cincin pada rotor dengan defleksi besar.</p>
  <h4>Keterkaitan</h4><p>Digabungkan langsung dengan persamaan momentum annulus pada Subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah bilah $B$ saat menghitung torsi dan dorong total cincin radial.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma iterasi kopling momentum–elemen bilah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur numerik langkah demi langkah untuk menyelesaikan $(a, a')$ di setiap stasiun radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan satu siklus iterasi BEM secara manual maupun dalam skrip spreadsheet/Python.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi $a=a'=0$, hitung $\phi, \alpha$, baca polar $(C_l, C_d)$, hitung $(C_n, C_t)$, perbarui $a$ dan $a'$, cek konvergensi $|a_{\text{new}}-a| < 10^{-5}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pembaruan klasik: $a = \left(\frac{4F\sin^2\phi}{\sigma C_n} + 1\right)^{-1}$ dan $a' = \left(\frac{4F\sin\phi\cos\phi}{\sigma C_t} - 1\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan *under-relaxation* ($a \leftarrow 0{,}7a + 0{,}3a_{\text{new}}$) agar iterasi stabil di dekat batas transisi turbulen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\sigma = 0{,}04$, $F = 0{,}98$, $\phi = 10^\circ$, $C_n = 0{,}95$, didapat $4F\sin^2\phi/(\sigma C_n) = 3{,}11$, sehingga $a_{\text{new}} = 1/4{,}11 = 0{,}243$. Latihan: ulangi perhitungan dengan $C_n = 1{,}20$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan *vortex filament* bebas (FVM) ataupun simulasi CFD RANS penuh.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan distribusi gaya $p_N(r), p_T(r)$ sebagai input kurva daya Bab 8 dan analisis tegangan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai radian yang tertukar dengan derajat di dalam fungsi trigonometri dan pembacaan tabel polar.</p>
  </details>
  <details>
  <summary><h3>C. Faktor rugi ujung dan akar bilah Prandtl</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi asumsi jumlah bilah tak terhingga dengan memodelkan aliran kebocoran tekanan di sekitar ujung dan pangkal bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor Prandtl $F = F_{\text{tip}} F_{\text{hub}}$ untuk setiap posisi radial.</p>
  <h4>Poin bahasan</h4><p>Kebocoran fluida dari sisi tekan ke sisi isap di ujung bilah, vorteks ujung, serta rumus aproksimasi Prandtl.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor ujung: $F_{\text{tip}} = \frac{2}{\pi}\arccos(e^{-f_{\text{tip}}})$ dengan $f_{\text{tip}} = \frac{B}{2}\frac{R - r}{r\sin\phi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $F_{\text{tip}}$ dan $F_{\text{hub}}$ pada setiap iterasi saat sudut $\phi$ berubah; pastikan nilai $F$ dibatasi $0 < F \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $B = 3$, $r/R = 0{,}95$, dan $\phi = 8^\circ$, didapat $f_{\text{tip}} = 0{,}567$ sehingga $F_{\text{tip}} = 0{,}62$ (beban efektif berkurang sekitar $38\%$ dekat ujung!). Latihan: hitung $F_{\text{tip}}$ di $r/R = 0{,}70$ pada $\phi = 12^\circ$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan geometri *winglet* lengkung khusus pada ujung bilah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa bilah selalu menyempit meruncing di dekat ujung.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $F = 1$ hingga tepat di ujung bilah sehingga gaya dorong dan torsi di zona ujung meleset terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Glauert (Buhl) untuk kondisi beban tinggi (a > 0,4)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kegagalan teori momentum sederhana saat kecepatan angin rendah–sedang membuat faktor induksi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu beralih ke koreksi *turbulent wake state* secara mulus tanpa lompatan kurva gaya.</p>
  <h4>Poin bahasan</h4><p>Ambang $a_c \approx 0{,}2$ (Buhl/Spera) atau $0{,}33\text{–}0{,}4$, ekspresi polinomial $C_T(a)$ saat rotor bekerja sangat membebani aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi linear Spera: untuk $a > a_c = 0{,}2$, $C_T = 4[a_c^2 + (1 - 2a_c)a]F$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai $a$ di tiap langkah iterasi; bila melebihi $a_c$, hitung ulang $a$ memakai persamaan koreksi Glauert/Spera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $a = 0{,}45$ dan $F = 1$, teori klasik memberi $C_T = 0{,}99$, sedangkan koreksi Spera ($a_c = 0{,}2$) memberi $C_T = 1{,}24$ (sesuai data uji rotor nyata). Latihan: uji kontinuitas kedua rumus tepat di $a = 0{,}20$. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kondisi *propeller brake* saat kecepatan aliran berbalik arah.</p>
  <h4>Keterkaitan</h4><p>Mencegah osilasi divergen saat menyusun kurva daya kecepatan angin rendah di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi $a > 0{,}4$ sehingga prediksi gaya dorong dan daya pada TSR tinggi meleset dari eksperimen.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar model BEM untuk VAWT (single dan double-multiple streamtube)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara adaptasi prinsip momentum–elemen bilah bagi turbin sumbu vertikal secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami perbedaan pemodelan satu cakram versus dua cakram berurutan (depan–belakang) pada VAWT.</p>
  <h4>Poin bahasan</h4><p>Variasi siklik kecepatan relatif terhadap sudut azimut $\theta$, efek *wake* yang melewati sisi belakang rotor, dan batas konvergensi DMST.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada DMST, sisi hulu (*upwind*) mengekstraksi sebagian energi sehingga kecepatan masuk sisi hilir (*downwind*) menjadi $U_\infty(1 - 2a_u)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi lintasan putar menjadi tabung arus sejajar untuk menghitung torsi sesaat pada tiap sudut azimut lalu rata-ratakan dalam satu putaran penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada H-rotor 2 bilah, torsi sesaat berosilasi dua kali per putaran (*2P*), sehingga memerlukan poros yang kuat menghadapi fluktuasi lelah. Latihan: sebutkan mengapa DMST lebih akurat dibanding *single streamtube*. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Kode simulasi DMST penuh tidak diuraikan karena fokus utama buku adalah HAWT skala utilitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan arsitektur VAWT dari Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan HAWT yang simetris sumbu langsung pada VAWT yang sudut serangnya berubah tiap detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kurva Daya, C_P–TSR, dan Regulasi Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah hasil perhitungan BEM menjadi kurva karakteristik daya turbin lengkap dari angin diam hingga badai.</p>
  <details>
  <summary><h3>A. Tiga kecepatan angin kunci: cut-in, rated, dan cut-out</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan jendela kecepatan angin operasional turbin pembangkit listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menafsirkan parameter utama pada lembar spesifikasi turbin komersial.</p>
  <h4>Poin bahasan</h4><p>Ambang *cut-in* ($3\text{–}4\ \text{m/s}$), *rated* ($10{,}5\text{–}13\ \text{m/s}$), *cut-out* ($20\text{–}25\ \text{m/s}$), dan histeresis *re-cut-in*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela produksi lazim: $U_{\text{cut-in}} \le U_\infty \le U_{\text{cut-out}}$; pada $U_\infty > U_{\text{cut-out}}$, rotor dihentikan (*parked/feathered*) demi keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva daya pabrikan terhadap kurva distribusi angin tapak untuk memastikan kecocokan *rated speed*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin 3 MW dengan $U_{\text{cut-in}} = 3\ \text{m/s}$, $U_{\text{rated}} = 11\ \text{m/s}$, dan $U_{\text{cut-out}} = 25\ \text{m/s}$ tidak memproduksi listrik di bawah $3\ \text{m/s}$ maupun di atas $25\ \text{m/s}$. Latihan: jelaskan guna margin histeresis *re-cut-in* (misal $22\ \text{m/s}$). (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Sistem *high-wind ride-through* khusus turbin lepas pantai baru hanya disinggung sebagai pengembangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan daerah operasi I–IV pada Subbab 8C dan perhitungan AEP di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan kecepatan *cut-out* dari $25$ ke $30\ \text{m/s}$ selalu menaikkan produksi tahunan secara besar di tapak tropis.</p>
  </details>
  <details>
  <summary><h3>B. Kurva C_P(λ, β) sebagai peta kinerja rotor universal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan koefisien daya tak berdimensi sebagai fungsi rasio kecepatan ujung $\lambda$ dan sudut *pitch* $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan puncak kinerja rotor ($C_{P,\max}, \lambda_{\text{opt}}$) serta efek pergeseran sudut *pitch*.</p>
  <h4>Poin bahasan</h4><p>Kumpulan kurva untuk berbagai nilai $\beta$, ketajaman puncak kurva pada 2 bilah vs 3 bilah, serta pendekatan analitik untuk kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik optimum tipikal turbin modern 3 bilah: $\beta \approx 0^\circ$, $\lambda_{\text{opt}} \approx 7{,}5\text{–}8{,}5$, $C_{P,\max} \approx 0{,}45\text{–}0{,}50$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_P$ dari serangkaian simulasi BEM pada kombinasi $(\lambda, \beta)$, lalu susun tabel 2D untuk pengendali turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila puncak $C_P = 0{,}48$ terjadi di $\lambda = 8{,}0$ dan $\beta = 0^\circ$, menaikkan sudut *pitch* menjadi $\beta = 5^\circ$ menurunkan puncak $C_P$ menjadi sekitar $0{,}40$ untuk membuang daya berlebih. Latihan: jelaskan arti kurva $C_P(\lambda)$ yang sempit bagi sensitivitas angin berembus. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Peta $C_P$ berlaku bagi kondisi aliran seragam tanpa *yaw error* besar.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perancangan hukum kendali torsi $K\omega^2$ pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua turbin berdasarkan nilai $C_{P,\max}$ saja tanpa memperhatikan lebar kurva dan rating daya generatornya.</p>
  </details>
  <details>
  <summary><h3>C. Daerah operasi I–IV pada kurva daya turbin modern</h3></summary>
  <p><strong>Catatan:</strong> Memetakan strategi pengendalian turbin pada setiap rentang kecepatan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perubahan tujuan kendali di Daerah II (optimasi daya) dan Daerah III (pembatasan daya).</p>
  <h4>Poin bahasan</h4><p>Daerah I (standby), Daerah II (MPPT pada $C_{P,\max}$), Daerah II½ (transisi batas rpm/suara), Daerah III (daya konstan melalui *pitch*), dan Daerah IV (*shutdown*).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Daerah II, daya tumbuh proporsional kubik: $P \propto U_\infty^3$; pada Daerah III, daya dijaga konstan $P = P_{\text{rated}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kecepatan angin transisi antar-daerah dari kurva torsi–putaran dan batas daya generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Daerah II dengan $P = 0{,}5\rho A C_{P,\max} U^3$, daya pada $8\ \text{m/s}$ adalah $2{,}37$ kali lipat daya pada $6\ \text{m/s}$. Begitu masuk Daerah III ($U \ge 11\ \text{m/s}$), *pitch* dibuka agar daya tetap $3{,}0\ \text{MW}$. Latihan: sebutkan besaran yang membatasi ujung atas Daerah II. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Dinamika respons elektris konverter dalam skala milidetik dibahas pada ranah Teknik Elektro.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pembagian bab kendali Bab 11 dan integrasi jaringan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan daya listrik turbin tetap mengikuti hukum $U^3$ melewati *rated wind speed*.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kurva daya pitch-regulated vs stall-regulated</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk puncak kurva daya dan beban dorong antara kontrol pasif dan aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa kendali *pitch* aktif menggeser *passive stall* di pasar turbin utilitas.</p>
  <h4>Poin bahasan</h4><p>Stall pasif (puncak agak melandai lalu turun), *active stall*, serta *pitch-to-feather* (daya datar dan gaya dorong menurun di Daerah III).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada *pitch-to-feather*, saat angin naik melewati $U_{\text{rated}}$, gaya dorong aksial $T$ justru turun tajam karena sudut serang dikecilkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva $T(U)$ selain $P(U)$ untuk melihat penghematan beban menara dan fondasi pada kecepatan angin tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada angin $20\ \text{m/s}$, turbin *pitch-to-feather* mampu menurunkan gaya dorong hingga di bawah $50\%$ nilai puncaknya di $U_{\text{rated}}$, sedangkan turbin *stall* pasif terus menerima dorong meningkat. Latihan: sebutkan satu keunggulan mekanis desain *stall* pasif pada turbin mikro. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Skema kontrol *individual pitch control* (IPC) lanjutan dibahas singkat di Bab 11D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan aerodinamika Bab 6A dengan biaya struktur menara Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih skema *stall* pasif untuk rotor $> 50\ \text{m}$ tanpa menghitung besar lonjakan beban dorong saat badai.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi efek kerapatan udara terhadap pergeseran kurva daya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kurva daya standar $\rho_0 = 1{,}225\ \text{kg/m}^3$ bergeser saat dipasang di udara panas atau tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi kecepatan angin dan daya keluaran kurva terhadap rapat massa udara aktual.</p>
  <h4>Poin bahasan</h4><p>Penskalaan $U_{\text{norm}} = U_{\text{ukur}}(\rho/\rho_0)^{1/3}$ menurut IEC 61400-12-1 untuk turbin kendali *pitch*.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi daya Daerah II: $P_{\text{koreksi}} = P_0 \frac{\rho}{\rho_0}$ pada kecepatan angin tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan normalisasi sumbu kecepatan angin agar batas *rated power* tidak melebihi kapasitas generator pada udara dingin rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi tropis bersuhu tinggi dengan $\rho = 1{,}10\ \text{kg/m}^3$ ($10{,}2\%$ lebih ringan), turbin mencapai *rated power* pada kecepatan angin $11{,}0 \times (1{,}225/1{,}10)^{1/3} = 11{,}40\ \text{m/s}$ alih-alih $11{,}0\ \text{m/s}$. Latihan: hitung pergeseran pada $\rho = 1{,}30\ \text{kg/m}^3$. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Aturan koreksi *binning* data 10 menit lengkap diuji pada Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali koreksi $\rho$ Bab 1C ke prediksi produksi energi tahunan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh kurva daya (termasuk Daerah III) dengan faktor $\rho/\rho_0$ sehingga memprediksi generator menghasilkan daya $110\%$ di udara dingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perancangan Geometri Bilah: Chord, Twist, dan Airfoil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah teori BEM menjadi rancangan bentuk fisik bilah dari pangkal silinder hingga ujung aerodinamis.</p>
  <details>
  <summary><h3>A. Penentuan distribusi sudut puntir (twist) optimum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut puntir bilah sepanjang radius agar setiap stasiun bekerja pada sudut serang efisiensi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang profil $\theta_p(r)$ agar mendekati $\alpha_{\text{opt}}$ pada TSR desain.</p>
  <h4>Poin bahasan</h4><p>Kenaikan sudut aliran $\phi$ dari ujung ($5^\circ\text{–}8^\circ$) ke pangkal ($20^\circ\text{–}35^\circ$), rumus $\theta_p(r) = \phi(r) - \alpha_{\text{opt}}$, serta linearisasi manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rotor optimum ideal: $\phi(r) = \arctan\left(\frac{2}{3\lambda_r}\right)$; sudut puntir desain $\theta_p(r) = \phi(r) - \alpha_{\text{opt}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\phi(r)$ pada $r/R = 0{,}2$ hingga $1{,}0$, kurangkan $\alpha_{\text{opt}}$ airfoil setempat, lalu haluskan kurvanya untuk cetakan bilah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda = 8$ dan $\alpha_{\text{opt}} = 6^\circ$, pada $r/R = 0{,}25$ ($\lambda_r = 2$) didapat $\phi = 18{,}4^\circ \Rightarrow \theta_p = 12{,}4^\circ$; sedangkan di $r/R = 0{,}95$ ($\lambda_r = 7{,}6$) didapat $\phi = 5{,}0^\circ \Rightarrow \theta_p = -1{,}0^\circ$. Latihan: hitung $\theta_p$ di $r/R = 0{,}50$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Bilah tanpa puntir (*untwisted*) hanya masuk akal untuk turbin sangat kecil berbiaya amat murah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori segitiga kecepatan Bab 6B dengan pembuatan cetakan komposit Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat sudut puntir yang terlalu kecil di dekat pangkal sehingga akar bilah mengalami *stall* permanen saat angin sedang.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi chord optimum Betz dan Schmitz serta pembatasan pangkal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan lebar chord teoritis ideal lalu memodifikasinya agar memenuhi syarat kekuatan dan transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung profil chord Schmitz dan menetapkan *chord maksimum* praktis.</p>
  <h4>Poin bahasan</h4><p>Rumus chord Betz tanpa wake rotation vs Schmitz dengan wake rotation, batas transportasi jalan raya ($c_{\max} \approx 4{,}5\text{–}5{,}0\ \text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Betz: $c(r) = \frac{16\pi r}{B C_l}\frac{1}{9\lambda_r^2}$; bentuk Schmitz: $c(r) = \frac{16\pi r}{B C_l}\sin^2\left(\frac{1}{3}\arctan\frac{1}{\lambda_r}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung chord ideal pada tiap stasiun, pangkas lonjakan berlebihan dekat hub agar lebar maksimum sesuai batas cetakan/logistik, lalu haluskan transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $B = 3$, $R = 57\ \text{m}$, $\lambda = 8$, dan $C_l = 1{,}0$, di $r/R = 0{,}50$ ($r = 28{,}5\ \text{m}$, $\lambda_r = 4$) rumus Schmitz memberi $c \approx 3{,}18\ \text{m}$. Latihan: hitung chord di $r/R = 0{,}80$ dengan rumus yang sama. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Optimasi aero-struktural gabungan (*multi-disciplinary design optimization*) berada di luar cakupan buku dasar.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan pemilihan distribusi ketebalan $t/c$ di Subbab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengikuti rumus teoretis chord hingga mendekati $r = 0$ yang menghasilkan lebar chord raksasa tak mungkin diangkut truk.</p>
  </details>
  <details>
  <summary><h3>C. Strategi penempatan keluarga airfoil sepanjang bentang</h3></summary>
  <p><strong>Catatan:</strong> Memadukan profil silinder struktural di akar, airfoil tebal di tengah, dan airfoil ramping di ujung bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang peta transisi penampang sepanjang $r/R$ dari $0$ hingga $1$.</p>
  <h4>Poin bahasan</h4><p>Zona root ($r/R < 0{,}2$: silinder/transisi $t/c = 40\text{–}100\%$), zona mid ($0{,}2\text{–}0{,}6$: $t/c = 24\text{–}30\%$), zona tip ($> 0{,}6$: $t/c = 15\text{–}21\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompromi dasar: kekuatan lentur root ($I \propto c t^3$) vs rasio $L/D$ puncak di ujung yang menyumbang mayoritas torsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan interpolasi bentuk koordinat airfoil secara mulus di antara dua stasiun agar tidak terjadi patahan aliran 3D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah 57 m umumnya menggunakan akar silinder ($D \approx 2{,}4\ \text{m}$), bertransisi ke DU-97-W-300 ($t/c = 30\%$) di $r/R = 0{,}30$, DU-91-W2-250 ($25\%$) di $0{,}50$, dan NACA 64-618 ($18\%$) di ujung. Latihan: sebutkan mengapa 30% bentang terluar menyumbang lebih dari separuh torsi. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Koordinat numerik milimeter demi milimeter airfoil berhak cipta tidak dilampirkan utuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tata letak *spar cap* struktural di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menciptakan lonjakan perubahan $t/c$ yang terlalu curam di satu segmen sehingga aliran mudah lepas secara lokal.</p>
  </details>
  <details>
  <summary><h3>D. Rancangan ujung bilah, winglet, dan tepi belakang bergerigi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan fitur geometri modern untuk menekan vorteks ujung dan kebisingan aerodinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan fungsi *winglet* penambah daya dari *serrated trailing edge* peredam bising.</p>
  <h4>Poin bahasan</h4><p>Pengurangan kebisingan *trailing-edge noise* hingga $2\text{–}3\ \text{dB}$ memakai gerigi (*serrations*), *vortex generator* (VG) pangkal, dan *swept tip*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahan VG di $r/R \approx 0{,}2\text{–}0{,}4$ membantu menunda separasi aliran di pangkal yang tebal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang fitur tepi belakang hanya pada sepertiga bentang terluar tempat kecepatan relatif $W$ paling tinggi dan bising dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena sumber bising aerodinamik sebanding dengan $W^5$, penempatan gerigi sepanjang $15\text{–}20\ \text{m}$ terakhir pada bilah $57\ \text{m}$ mampu memangkas bising dengar signifikan tanpa mengorbankan daya. Latihan: jelaskan efek *swept tip* terhadap beban hembusan angin. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan aeroakustik Brooks–Pope–Marcolini penuh dirujuk ke literatur akustik lanjut.</p>
  <h4>Keterkaitan</h4><p>Menunjang strategi pengendalian kebisingan lingkungan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang gerigi pada seluruh panjang bilah dari akar ke ujung yang justru menambah hambat dan biaya tanpa manfaat bising berarti.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian ulang kinerja rancangan bilah di luar titik desain</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bagaimana bilah yang dioptimalkan pada $\lambda = 8$ berperilaku saat angin lemah atau kencang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi lebar efisiensi puncak dan perilaku *off-design* memakai kurva $C_P(\lambda)$.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas torsi awal pada angin rendah ($3\text{–}5\ \text{m/s}$), margin anti-*stall* saat hembusan, dan penyesuaian *chord* untuk meningkatkan produksi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan optimasi modern bukan $C_{P,\max}$ tertinggi semata, melainkan AEP (*Annual Energy Production*) maksimum pada distribusi angin tapak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan simulasi BEM pada seluruh rentang kecepatan angin $3\text{–}25\ \text{m/s}$, integrasikan terhadap kurva Weibull tapak, lalu iterasi *chord/twist*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sedikit menaikkan lebar chord di $r/R = 0{,}25\text{–}0{,}40$ mungkin hanya menambah $C_{P,\max}$ sebesar $0{,}002$, namun mempercepat *cut-in* dan memperbaiki ketahanan beban lentur akar. Latihan: sebutkan dampak memundurkan sudut *pitch* desain sebesar $+1^\circ$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi penuh NPV/IRR proyek tidak dihitung di bab desain geometri ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan aerodinamika bilah dan membuka transisi menuju produksi struktur bilah Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan bilah hanya pada satu kecepatan angin tunggal $10\ \text{m/s}$ tanpa menguji responsnya di seluruh spektrum Weibull.</p>
  </details>
  <details>
  <summary><h3>F. Keseimbangan aerodinamik vs batas pengangkutan darat (bilah terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kendala dimensi bilah $> 60\ \text{m}$ terhadap radius tikungan jalan dan solusi *modular/split blade*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali kompromi geometri akar bilah akibat keterbatasan logistik jalur pegunungan.</p>
  <h4>Poin bahasan</h4><p>Radius belok truk *blade lifter*, lebar chord maksimum, serta konsep sambungan baut baja pada *segmented blade*.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang bilah tunggal darat umumnya praktis hingga $70\text{–}80\ \text{m}$ pada jalur darat memadai, namun di perbukitan terjal bisa jauh lebih pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan jalur pelabuhan ke tapak sebelum menetapkan panjang bilah akhir pada tahap studi kelayakan mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan turbin kelas 2,5 MW berbilah 57 m di PLTB Sidrap harus menimbang akses jalan berbukit Sulawesi Selatan untuk pengangkutan dari pelabuhan ke lokasi. Latihan: sebutkan dua tantangan mekanis sambungan baut pada bilah dua-segmen. (Sumber: [S-7] Kementerian ESDM RI, 2018).</p>
  <h4>Batas Cakupan</h4><p>Perencanaan rekayasa jalan sipil dan jembatan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Relevan dengan konteks implementasi PLTB Sidrap dan Jeneponto di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merancang bilah monolitik 85 m tanpa memverifikasi jalur transportasi dari pelabuhan bongkar muat menuju lokasi perbukitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Material dan Struktur Komposit Bilah Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi ringan-kuat bilah turbin memakai komposit serat kaca/karbon, balok penahan lentur (*spar*), dan proses manufaktur vakum.</p>
  <details>
  <summary><h3>A. Anatomi penampang struktural bilah: kulit, spar cap, dan shear web</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komponen penampang yang menahan momen lentur utama dari komponen penahan gaya geser dan bentuk airfoil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan fungsi *spar cap* atas–bawah, *shear web*, inti busa (*core*), dan sambungan lem (*adhesive bond*).</p>
  <h4>Poin bahasan</h4><p>Momen lentur *flapwise* (luar-bidang) dan *edgewise* (dalam-bidang), *box spar* vs *I-beam*, serta risiko tekuk kulit tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penampang airfoil, *spar cap* di sisi tekan dan isap memikul $> 80\%$ momen lentur *flapwise*, sedangkan *shear web* menahan gaya geser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio kekakuan lentur terhadap massa dan identifikasi zona rawan *delamination* serta retak lem di tepi belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menahan beban lentur besar di posisi $r/R = 0{,}3$, ketebalan *spar cap* komposit dapat mencapai $40\text{–}80\ \text{mm}$ lalu menipis bertahap mendekati ujung bilah. Latihan: jelaskan fungsi inti busa PVC atau kayu balsa di panel kulit. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Analisis elemen hingga (FEA) non-linear 3D bilah utuh berada di luar cakupan buku dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya aerodinamik terdistribusi $p_N(r)$ Bab 7 ke ketahanan fisik bilah di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kulit luar bilah terbuat dari resin serat tebal homogen tanpa inti ringan (*sandwich core*).</p>
  </details>
  <details>
  <summary><h3>B. Serat kaca (GFRP) vs serat karbon (CFRP) dan matriks resin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekakuan, kekuatan tarik, massa jenis, dan biaya material komposit pembentuk bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan *spar cap* hibrida serat karbon menjadi ekonomis dibanding kaca murni.</p>
  <h4>Poin bahasan</h4><p>E-glass vs karbon, matriks epoksi vs poliester/vinilester, modulus elastisitas spesifik, dan ketahanan fatik jutaan siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>E-glass searah (UD): $E \approx 40\ \text{GPa}$, $\rho \approx 1.900\ \text{kg/m}^3$; serat karbon UD: $E \approx 130\ \text{GPa}$, $\rho \approx 1.550\ \text{kg/m}^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan massa ujung bilah menggunakan CFRP terhadap biaya per kg yang beberapa kali lipat lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti *spar cap* GFRP menjadi hibrida CFRP pada bilah $> 60\ \text{m}$ dapat memangkas massa bilah $15\text{–}25\%$ sehingga mengurangi beban gravitasi akar dan biaya menara. Latihan: hitung perbandingan modulus spesifik $E/\rho$ CFRP vs GFRP. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Kimia polimerisasi dan uji laboratorium laminat komposit dibahas lebih rinci pada rumpun Ilmu Material.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis tren ukuran bilah raksasa pada Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Memakai serat karbon di seluruh bagian bilah termasuk kulit non-struktural sehingga biaya produksi melonjak tak ekonomis.</p>
  </details>
  <details>
  <summary><h3>C. Proses manufaktur infusi vakum (VARTM) dan pengendalian mutu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tahapan pencetakan dua cangkang bilah, perekatan *shear web*, serta *curing* termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi cacat manufaktur utama seperti porositas udara, kerutan serat (*fiber waviness*), dan ikatan lem kurang.</p>
  <h4>Poin bahasan</h4><p>Cetakan betina dua sisi, peletakan serat kering, infusi resin berbantuan vakum, *post-curing*, dan uji ultrasonik tanpa merusak (NDT).</p>
  <h4>Definisi &amp; notasi</h4><p>Target kandungan void (rongga udara) laminat struktural umumnya $\lt 1\text{–}2\%$ volume agar kekuatan fatik tidak anjlok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi UT pada sepanjang *spar cap* dan garis lem *trailing edge* setelah pelepasan cetakan sebelum pengecatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kerutan serat hanya $5^\circ$ di *spar cap* sisi tekan dapat menurunkan kekuatan tekan komposit hingga $20\text{–}30\%$ dan memicu tekuk dini. Latihan: sebutkan dua bahaya jika tekanan vakum bocor saat proses infusi. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Rancangan sistem otomasi robotik peletakan serat berada di rumpun Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Relevan dengan standar sertifikasi kekuatan bilah di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil uji kekuatan sampel kupon laboratorium kecil otomatis sama dengan mutu bilah 57 m tanpa inspeksi cacat lokal.</p>
  </details>
  <details>
  <summary><h3>D. Sambungan akar bilah ke hub: bushing baja dan T-bolt</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memindahkan gaya tarik/lentur luar biasa dari komposit serat menuju bantalan *pitch* baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan desain sambungan *T-bolt* klasik dari *embedded steel bushing* modern.</p>
  <h4>Poin bahasan</h4><p>Lubang baut melintang, konsentrasi tegangan di ujung serat komposit, *preload* baut agar tidak mengalami fatik lentur.</p>
  <h4>Definisi &amp; notasi</h4><p>Turbin multi-MW biasanya memiliki lingkaran baut akar berdiameter $2{,}0\text{–}3{,}2\ \text{m}$ dengan $60\text{–}100+$ baut mutu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan gaya *preload* baut cukup tinggi sehingga sambungan tidak pernah membuka (*gapping*) pada beban ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: momen akar *flapwise* sebesar $8\ \text{MN}\cdot\text{m}$ pada diameter lingkaran baut $2{,}4\ \text{m}$ menimbulkan tarikan puncak tinggi pada baut sisi hulu. Latihan: jelaskan mengapa *embedded bushing* mengurangi risiko delaminasi lokal. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail umur fatik ulir baut mengikuti standar VDI 2230 (di luar lingkup buku).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan *pitch bearing* pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut akar bilah tanpa pengontrolan *torque-tension* seragam sehingga beban terkonsentrasi di segelintir baut.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan petir, erosi tepi depan, dan daur ulang bilah</h3></summary>
  <p><strong>Catatan:</strong> Menangani tiga isu daya tahan dan akhir masa pakai utama pada bilah komposit modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan jalur konduktor petir internal bilah serta opsi mitigasi erosi hujan kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Reseptor petir ujung bilah, kabel tembaga *down-conductor*, *leading-edge protection* (LEP poliuretan), serta isu daur ulang resin termoset.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan ujung $80\text{–}90\ \text{m/s}$ menghadapi benturan tetes hujan berulang yang mengikis cat tepi depan dalam beberapa tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan inspeksi drone tepi depan secara berkala dan pastikan resistansi jalur proteksi petir terjaga sesuai IEC 61400-24.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: erosi tepi depan parah dapat menaikkan kekasaran lokal dan menurunkan AEP turbin sebesar $2\text{–}5\%$. Latihan: sebutkan dua alternatif akhir masa pakai bilah selain penimbunan tanah. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Skema kimia pirolisis daur ulang komposit dan manajemen limbah B3 dibahas di bidang Ilmu Lingkungan/Kimia.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan keandalan di Bab 14 dan dampak lingkungan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan retakan kecil LEP melebar sampai mengekspos serat kaca ke kelembapan dan erosi lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Kendali Turbin: Pitch, Yaw, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara pengendali otomatis memaksimalkan tangkapan energi di angin sedang dan melindungi turbin di angin kencang.</p>
  <details>
  <summary><h3>A. Hukum kendali torsi optimal (K·omega^2) di Daerah II</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kendali kecepatan variabel agar rotor selalu melacak rasio kecepatan ujung terbaik $\lambda_{\text{opt}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung konstanta penguatan torsi $K_{\text{opt}}$ dari dimensi rotor dan kurva $C_P(\lambda)$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan torsi aerodinamik dan torsi generator $Q_{\text{gen}} = K_{\text{opt}}\omega_r^2$, pelacakan MPPT tanpa sensor angin nacelle.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta torsi optimal: $K_{\text{opt}} = \frac{\pi \rho R^5 C_{P,\max}}{2\lambda_{\text{opt}}^3}$ ($\text{N}\cdot\text{m}/(\text{rad/s})^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $\rho, R, C_{P,\max}, \lambda_{\text{opt}}$ dalam SI dasar, lalu uji respons torsi saat angin naik bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk rotor $R = 57\ \text{m}$, $\rho = 1{,}225$, $C_{P,\max} = 0{,}47$, dan $\lambda_{\text{opt}} = 8{,}0$, diperoleh $K_{\text{opt}} = 1{,}064 \times 10^6\ \text{N}\cdot\text{m}/(\text{rad/s})^2$. Pada $\omega_r = 1{,}2\ \text{rad/s}$, torsi perintah adalah $1{,}53\ \text{MN}\cdot\text{m}$. Latihan: hitung $K_{\text{opt}}$ jika $\rho$ turun menjadi $1{,}10\ \text{kg/m}^3$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Hukum kendali ini merujuk torsi sisi rotor; bila ada gearbox rasio $N$, torsi generator dibagi $N$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peta $C_P(\lambda, \beta)$ Bab 8B langsung ke operasi otomatis konverter daya.</p>
  <h4>Kesalahan umum</h4><p>Mengira kendali Daerah II mengatur putaran memakai *pitch* aktif, padahal sudut *pitch* dijaga tetap di nilai optimum ($\approx 0^\circ$).</p>
  </details>
  <details>
  <summary><h3>B. Kendali kolektif pitch (CPC) di Daerah III untuk daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kendali PID untuk memutar sudut bilah (*pitch-to-feather*) saat kecepatan angin melampaui *rated*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan dibutuhkannya *gain scheduling* akibat sensitivitas torsi terhadap sudut *pitch*.</p>
  <h4>Poin bahasan</h4><p>Kesalahan kecepatan putar $e = \omega_{\text{ref}} - \omega$, aktuator hidrolik vs elektrik, serta perubahan tajam $dQ/d\beta$ pada angin kencang.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju putar *pitch* tipikal: operasi normal $2\text{–}5^\circ/\text{s}$; *emergency feathering* hingga $8\text{–}10^\circ/\text{s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur penguatan kontroler PID berkurang seiring bertambahnya sudut *pitch* $\beta$ (*gain scheduling*) agar tidak terjadi osilasi daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika angin naik dari $12$ ke $18\ \text{m/s}$, perubahan $\beta$ hanya $1^\circ$ pada $18\ \text{m/s}$ menurunkan daya jauh lebih drastis dibanding $1^\circ$ pada $12\ \text{m/s}$. Latihan: sebutkan bahaya jika laju *pitch* terlalu lambat saat hembusan badai. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Rancangan filter takik (*notch filter*) peredam resonansi poros dibahas pada literatur kontrol lanjut.</p>
  <h4>Keterkaitan</h4><p>Mendukung keamanan operasi pada batas *cut-out* di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu pasang parameter PID tetap untuk seluruh angin $11\text{–}25\ \text{m/s}$ yang memicu ketidakstabilan di angin kencang.</p>
  </details>
  <details>
  <summary><h3>C. Sistem kendali arah (yaw) dan rugi daya akibat kesalahan yaw</h3></summary>
  <p><strong>Catatan:</strong> Mengatur orientasi *nacelle* menghadap datangnya angin serta menghitung penalti daya jika rotor miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menaksir penurunan daya akibat *yaw misalignment* $\gamma$ dengan hukum kosinus.</p>
  <h4>Poin bahasan</h4><p>Pengukuran arah angin *wind vane*, motor/rem *yaw*, penundaan waktu untuk mencegah keausan (*yaw hysteresis*), dan kabel puntir menara.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi rugi daya akibat sudut salah arah $\gamma$: $P(\gamma) \approx P_0 \cos^p\gamma$, dengan $p \approx 2$ hingga $3$ pada turbin modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jendela rata-rata beberapa menit sebelum memicu motor *yaw* dan catat apakah kabel daya turun perlu *unwinding* setelah beberapa putaran penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan *yaw* statis sebesar $\gamma = 10^\circ$ menurunkan daya sekitar $1 - \cos^2(10^\circ) = 3{,}0\%$ (atau hingga $4{,}5\%$ bila $p = 3$), sementara beban asimetris bilah meningkat tajam. Latihan: hitung kehilangan daya jika $\gamma = 15^\circ$ ($p=2$). (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Strategi *wake steering* sengaja memiringkan *yaw* turbin baris depan dibahas singkat di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data anemometer nacelle Bab 2 dengan pemeliharaan keandalan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetel *yaw* terlalu agresif mengikuti setiap kedipan arah angin detik demi detik sehingga bantalan dan gir *yaw* cepat aus.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar kendali pitch individual (IPC) dan peredaman beban</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana mengubah sudut *pitch* tiap bilah secara terpisah dapat memotong beban siklik $1P$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tujuan *collective pitch* (menjaga daya) dari *individual pitch* (mengurangi beban fatik asimetris).</p>
  <h4>Poin bahasan</h4><p>Transformasi Coleman ($1P$ ke kerangka tetap), pengukuran momen lentur akar bilah berbasis regangan serat optik, dan beban *wind shear*.</p>
  <h4>Definisi &amp; notasi</h4><p>IPC menambahkan sinyal koreksi kecil $\Delta\beta_i(\psi)$ di atas sudut kolektif $\beta_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan aktuator *pitch* dirancang tahan siklus tinggi bila IPC diaktifkan terus-menerus pada angin di atas *rated*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan menerapkan IPC pada angin kencang ber-geseran vertikal besar, beban fatik lentur akar bilah dan poros utama dapat ditekan hingga $15\text{–}25\%$. Latihan: sebutkan kerugian utama jika bantalan *pitch* terus bergerak tiap putaran. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Sintesis matriks kontroler MIMO LQR/H-infinity berada di luar lingkup buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geseran angin vertikal Bab 2D ke perpanjangan umur lelah struktur Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira IPC meningkatkan produksi energi puncak di Daerah II secara drastis, padahal fungsi utamanya adalah reduksi beban fatik.</p>
  </details>
  <details>
  <summary><h3>E. Sistem keselamatan independen, pengereman darurat, dan proteksi overspeed</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip pertahanan berlapis saat terjadi kehilangan jaringan listrik atau kegagalan sensor kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan rem aerodinamik primer (*blade feathering*) dari rem mekanis parkir sekunder.</p>
  <h4>Poin bahasan</h4><p>Syarat *fail-safe* baterai cadangan/akumulator hidrolik tiap hub, pemutus kecepatan lebih (*overspeed*), dan urutan shutdown normal vs darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rem aerodinamik (*pitch* ketiga bilah ke $90^\circ$) mampu menyerap $> 90\%$ energi putar rotor secara lembut tanpa memanaskan cakram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji periodik kapasitas baterai *pitch* dan sensor getaran *nacelle* sebagai syarat sertifikasi keselamatan IEC 61400-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat listrik PLN padam mendadak (*loss of grid*), torsi generator lenyap seketika; bila tidak segera *feathering*, putaran rotor dapat melonjak melebihi batas aman dalam hitungan detik. Latihan: sebutkan mengapa rem cakram mekanis tidak dipakai untuk menghentikan rotor dari putaran penuh angin badai. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Detail proteksi rele listrik arus lebih/tegangan lebih masuk wilayah Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kasus beban desain DLC 2.x dan DLC 6.x di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya satu rem cakram mekanis sebagai penghenti utama pada turbin skala MW.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Beban Struktur, Dinamika Menara, dan Fondasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan gaya aerodinamik rotor menjadi momen lentur pada bilah, menara tubular baja, serta beban guling fondasi.</p>
  <details>
  <summary><h3>A. Beban flapwise, edgewise, dan torsi gravitasi pada bilah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga jenis beban utama yang bekerja pada penampang akar bilah selama satu putaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan sumber aerodinamik (*flapwise*) dari sumber gravitasi siklik (*edgewise*).</p>
  <h4>Poin bahasan</h4><p>Momen akar *flapwise* $M_x = \int_0^R r p_N(r)dr$, momen siklik *edgewise* akibat berat bilah $\pm m g r_{\text{cg}}\sin\psi$, serta gaya sentrifugal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bilah berputar, beban *edgewise* bolak-balik sekali per putaran ($1P$) dan semakin mendominasi seiring bertambahnya massa bilah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi beban puncak ekstrem (ULS) untuk *flapwise* dan jumlah siklus lelah jutaan kali (FLS) untuk *edgewise*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah seberat $10\ \text{ton}$ dengan titik berat di $r_{\text{cg}} = 20\ \text{m}$ menghasilkan momen gravitasi bolak-balik $\pm 1{,}96\ \text{MN}\cdot\text{m}$ di akar tiap satu putaran! Latihan: hitung rentang beban penuh (*peak-to-peak*) dalam satu putaran. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan matriks kekakuan balok komposit terkopel lentur-puntir berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengubah output gaya BEM Bab 7 menjadi syarat kekuatan komposit Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan beban gravitasi siklik *edgewise* ketika merancang sambungan lem tepi belakang bilah panjang.</p>
  </details>
  <details>
  <summary><h3>B. Momen guling menara dan tegangan lentur penampang baja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung momen guling terbesar di dasar menara akibat gaya dorong rotor pada tinggi hub $H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung tegangan lentur dasar menara silinder baja berdinding tipis.</p>
  <h4>Poin bahasan</h4><p>Momen dasar $M_b = T \cdot H + M_{\text{drag,menara}}$, modulus penampang pipa tipis $S = \frac{\pi}{4}D_b^2 t$, dan batas luluh baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lentur dasar menara: $\sigma = \frac{M_b}{S} + \frac{W_{\text{tot}}}{A_{\text{baja}}}$ dengan $A_{\text{baja}} \approx \pi D_b t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa baik tegangan luluh (*yield*), tekuk dinding lokal (*shell buckling*), maupun ketahanan fatik sambungan las melingkar (*flange*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya dorong $T = 600\ \text{kN}$ di puncak menara $H = 80\ \text{m}$ menghasilkan momen $M_b = 48\ \text{MN}\cdot\text{m}$. Untuk diameter dasar $D_b = 4{,}0\ \text{m}$ dan tebal $t = 30\ \text{mm}$ ($S = 0{,}377\ \text{m}^3$), tegangan lenturnya $127\ \text{MPa}$. Latihan: hitung perubahan $\sigma$ jika $D_b$ diperbesar menjadi $4{,}5\ \text{m}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perancangan baut *ring flange* dan perlindungan korosi galvanis berada di rumpun Struktur Baja.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung gaya dorong $C_T$ Bab 3D dengan ukuran menara PLTB Sidrap (80 m) di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen hambat angin pada batang menara itu sendiri saat kondisi badai ekstrem (turbin parkir).</p>
  </details>
  <details>
  <summary><h3>C. Menara baja tubular, menara beton hibrida, dan menara kisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga konstruksi menara utama untuk menopang turbin darat ber-hub tinggi ($80\text{–}160\ \text{m}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis menara yang sesuai dengan batasan diameter transportasi dan tinggi hub.</p>
  <h4>Poin bahasan</h4><p>Tabung baja konis (*tubular steel*), beton prategang + baja (*hybrid*), dan kisi baja (*lattice*) beserta keunggulan perawatan dalamnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas diameter segmen tabung baja di jalan raya lazimnya $4{,}3\text{–}4{,}5\ \text{m}$ (terbatas kolong jembatan dan kabel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya baja, logistik angkut, kebutuhan tinggi hub terhadap profil angin, serta kemudahan akses tangga/lift internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada menara di atas $120\ \text{m}$, diameter dasar baja ideal $> 5\ \text{m}$ sulit diangkut utuh sehingga menara beton hibrida (*cast-in-place/precast*) menjadi alternatif ekonomis. Latihan: sebutkan dua kekurangan menara kisi bagi teknisi pemeliharaan. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Analisis gempa detail menara beton di zona seismik tinggi dibahas di bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kendala logistik transportasi bilah Bab 9F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tebal dinding menara berlebihan untuk menghindari resonansi tanpa memanfaatkan desain penampang berdiameter lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Penghindaran resonansi menara: soft-soft, soft-stiff, dan stiff-stiff</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar frekuensi alami pertama menara $f_n$ tidak berimpit dengan eksitasi putaran $1P$ dan $3P$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan pita frekuensi aman *soft-stiff* pada diagram Campbell sederhana.</p>
  <h4>Poin bahasan</h4><p>Rentang frekuensi $1P$ dan $3P$ turbin *variable-speed*, margin aman $\pm 10\%$, serta alasan industri memilih *soft-stiff*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pita aman *soft-stiff*: $1{,}1 f_{1P,\max} < f_n < 0{,}9 f_{3P,\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan pita $1P$ dan $3P$ pada rentang rpm operasi, lalu verifikasi bahwa $f_n$ menara (termasuk kekakuan tanah fondasi!) tidak memotong kedua pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin 3 bilah bekerja $8\text{–}13\ \text{rpm}$ memberi $1P = 0{,}13\text{–}0{,}22\ \text{Hz}$ dan $3P = 0{,}40\text{–}0{,}65\ \text{Hz}$. Pita aman *soft-stiff* terletak di antara $0{,}24\text{–}0{,}36\ \text{Hz}$. Latihan: sebutkan akibat jika kekakuan tanah ternyata jauh lebih lunak dari asumsi. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan interaksi tanah–struktur (*p-y curves*) dibahas dalam bidang Geoteknik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spektrum turbulensi dan frekuensi rotor Bab 2E ke desain fisik menara.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $f_n$ menara dengan asumsi tumpuan jepit kaku (*rigid base*) padahal tanah lunak menurunkan $f_n$ masuk ke pita $1P$.</p>
  </details>
  <details>
  <summary><h3>E. Fondasi gravitasi darat dan pengantar struktur lepas pantai</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyaluran momen guling masif dari kaki menara ke tanah atau dasar laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan prinsip kerja fondasi *spread footing* darat serta membedakan *monopile*, *jacket*, dan *floating*.</p>
  <h4>Poin bahasan</h4><p>Berat pemberat beton *gravity base* darat, tiang pancang (*pile foundation*), *monopile* perairan dangkal ($< 40\ \text{m}$), *jacket*, dan terapung ($> 60\ \text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kestabilan guling fondasi gravitasi menuntut momen penahan berat beton + tanah melampaui faktor aman terhadap momen guling angin ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tipe fondasi sesuai kedalaman perairan (bila lepas pantai) atau daya dukung tanah CBR/SPT (bila darat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fondasi beton gravitasi untuk turbin darat 3 MW berdiameter alas $16\text{–}20\ \text{m}$ biasanya menggunakan $400\text{–}600\ \text{m}^3$ beton bertulang guna menahan momen guling badai. Latihan: sebutkan rentang kedalaman laut yang cocok untuk *floating wind*. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tulangan beton SNI dan desain mooring kabel laut berada di bidang Teknik Sipil dan Kelautan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks tren turbin lepas pantai di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran fondasi hanya berdasarkan berat vertikal menara dan nacelle tanpa mengecek momen guling angin ekstrem.</p>
  </details>
  <details>
  <summary><h3>F. Fatik kumulatif dan kaidah kerusakan Palmgren–Miner</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan umur pakai struktur akibat jutaan siklus beban beramplitudo berubah-ubah selama 20–25 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan penjumlahan kerusakan Miner dari histogram beban (*rainflow counting*) dan kurva S–N.</p>
  <h4>Poin bahasan</h4><p>Kurva S–N ($N = C S^{-m}$), kemiringan logaritmik $m$ baja vs komposit ($m \approx 3\text{–}5$ baja, $m \approx 10$ GFRP), dan syarat $D \le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kerusakan Miner: $D = \sum_i \frac{n_i}{N_i(S_i)} \le 1$ (atau batas terfaktor desain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan riwayat tegangan menjadi *bin* amplitudo, baca siklus izin $N_i$ dari kurva S–N material, lalu jumlahkan fraksi kerusakannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 20 tahun, turbin berputar $12\ \text{rpm}$ mengalami sekitar $1{,}26 \times 10^8$ putaran penuh! Jika dua pita beban masing-masing menghabiskan $n_1/N_1 = 0{,}35$ dan $n_2/N_2 = 0{,}40$, maka $D = 0{,}75 \lt 1$ (aman). Latihan: hitung total putaran selama 25 tahun pada $10\ \text{rpm}$. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan *rainflow counting* otomatis dilakukan perangkat lunak aeroelastik khusus.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi beban lelah DLC 1.2 dalam standar IEC 61400-1 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menilai ketahanan komponen turbin 25 tahun hanya dari beban statis maksimum tanpa menguji kelelahan siklus tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Standar Desain dan Sertifikasi IEC 61400-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kelas desain turbin angin berdasarkan kecepatan referensi ekstrem dan turbulensi serta daftar kasus beban desain (DLC) wajib.</p>
  <details>
  <summary><h3>A. Klasifikasi kelas angin IEC (I, II, III, dan S)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kecocokan turbin terhadap kekuatan angin ekstrem dan rata-rata di suatu lokasi proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca kode kelas desain seperti `IEC IIA` atau `IEC IIIB` serta batas $V_{\text{ref}}$ dan $V_{\text{ave}}$.</p>
  <h4>Poin bahasan</h4><p>Tabel kelas I ($V_{\text{ref}} = 50\ \text{m/s}$), II ($42{,}5\ \text{m/s}$), III ($37{,}5\ \text{m/s}$), T (siklon tropis $57\ \text{m/s}$), dan S (khusus).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rata-rata tahunan desain: $V_{\text{ave}} = 0{,}2 V_{\text{ref}}$ (I: $10\ \text{m/s}$; II: $8{,}5\ \text{m/s}$; III: $7{,}5\ \text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hembusan angin 50-tahunan ($V_{e50} = 1{,}4 V_{\text{ref}}$) dan $I_{\text{ref}}$ lokasi terhadap tabel kelas IEC 61400-1:2019.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tapak tropis berangin sedang namun berbukit turbulen ($V_{\text{ave}} \approx 7\ \text{m/s}$, $TI_{15} = 15\%$), turbin kelas `IEC IIIA` atau `IIA` umumnya cocok. Latihan: hitung $V_{e50}$ untuk turbin kelas `IEC I`. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Bila kondisi angin melampaui kelas standar, wajib dilakukan penilaian *site-specific* kelas S.</p>
  <h4>Keterkaitan</h4><p>Mengikat data turbulensi Bab 2C dengan seleksi unit turbin pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang turbin kelas angin rendah (`IEC III`) di puncak punggung bukit berangin ekstrem atau jalur siklon tropis tanpa verifikasi kelas T.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi angin normal dan ekstrem dalam IEC 61400-1</h3></summary>
  <p><strong>Catatan:</strong> Mengenal model matematis hembusan angin ekstrem 50-tahunan, perubahan arah tajam, dan geseran ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan model NTM/NWP dari EWM, EOG, ECD, dan EWS.</p>
  <h4>Poin bahasan</h4><p>NTM (turbulensi normal), EWM (model angin ekstrem 1 dan 50 tahun), EOG (*extreme operating gust*), dan ECD (*extreme coherent gust with direction change*).</p>
  <h4>Definisi &amp; notasi</h4><p>Hembusan ekstrem 50-tahunan EWM: $V_{e50}(z) = 1{,}4 V_{\text{ref}}(z/z_{\text{hub}})^{0,11}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi semua model ekstrem pada kondisi produksi normal maupun saat turbin parkir agar tidak ada skenario puncak terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk turbin kelas II ($V_{\text{ref}} = 42{,}5\ \text{m/s}$), kecepatan hembusan ekstrem 50-tahunan di tinggi hub mencapai $V_{e50} = 59{,}5\ \text{m/s}$ ($214\ \text{km/jam}$!). Latihan: hitung $V_{e50}$ untuk kelas III. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Persamaan korelasi spasial penuh angin badai 3D dirujuk langsung ke teks IEC 61400-1:2019.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada daftar *Design Load Cases* Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan angin ekstrem maksimum yang dialami turbin sama dengan kecepatan *cut-out* $25\ \text{m/s}$.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Design Load Cases (DLC 1.1 hingga DLC 8.2)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan skenario beban kombinasi operasi, gangguan jaringan, parkir badai, hingga transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kelompok DLC yang biasanya menentukan beban fatik versus beban ekstrem.</p>
  <h4>Poin bahasan</h4><p>DLC 1.x (produksi daya; DLC 1.2 fatik utama), DLC 2.x (gangguan/hilang jaringan), DLC 3–5 (start/stop), DLC 6.x (parkir badai 50 tahun), DLC 8.x (perakitan).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan parsial beban $\gamma_f$ dan material $\gamma_m$ berbeda antara kondisi normal ($\gamma_f = 1{,}35$) dan abnormal ($\gamma_f = 1{,}1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan ribuan simulasi deret waktu 10 menit sesuai matriks DLC untuk menyaring beban maksimum (*envelope*) tiap komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: momen guling dasar menara biasanya dikendalikan oleh DLC 1.3 (turbulensi ekstrem saat operasi) atau DLC 6.1 (angin badai 50-tahunan saat parkir), sedangkan umur las dikendalikan DLC 1.2. Latihan: sebutkan perbedaan DLC 6.1 dan DLC 6.2. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi aeroelastik terperinci di perangkat lunak OpenFAST/Bladed.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem keselamatan Bab 11E dengan keamanan desain struktur Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kasus kehilangan listrik jaringan saat badai (DLC 6.2) ketika motor *yaw* tidak dapat mengarahkan *nacelle* menghadap angin.</p>
  </details>
  <details>
  <summary><h3>D. Batas suhu lingkungan tropis dan koreksi kondisi site-specific</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti klausul suhu lingkungan normal IEC 61400-1 ($-10^\circ\text{C}$ hingga $+40^\circ\text{C}$) serta interpretasi ISH1:2025.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami kewajiban desain agar turbin tetap aman beroperasi hingga $+40^\circ\text{C}$ meski tidak harus pada daya penuh.</p>
  <h4>Poin bahasan</h4><p>Rentang suhu normal vs ekstrem, penurunan kerapatan udara panas, pendinginan gearbox/konverter, dan batas kelembapan pesisir.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi suhu standar IEC 61400-1:2019: operasi normal $-10^\circ\text{C}$ s.d. $+40^\circ\text{C}$; bertahan (*survival*) $-20^\circ\text{C}$ s.d. $+50^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sistem pendingin oli gearbox dan lemari elektronika daya untuk kondisi udara ambien panas dan korosif garam pantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sesuai lembar interpretasi IEC 61400-1:2019/ISH1:2025, turbin wajib mampu beroperasi menghasilkan listrik hingga $+40^\circ\text{C}$, meski daya maksimum bisa sedikit berkurang (*derating*). Latihan: sebutkan dua komponen yang paling rentan panas di dalam *nacelle*. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Perlindungan korosi kelas C4/C5-M pesisir mengacu ke standar ISO 12944.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pengoperasian PLTB di iklim tropis panas Indonesia (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira turbin yang bersertifikat beroperasi di $+40^\circ\text{C}$ dijamin selalu mencapai 100% *rated power* di suhu tersebut tanpa pendinginan tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Proses sertifikasi tipe dan penilaian kesesuaian tapak</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran lembaga sertifikasi independen dalam menjamin kelayakan teknis dan bankabilitas proyek PLTB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan *Type Certificate* (desain unit) dari *Site Suitability Assessment* (kelayakan lokasi).</p>
  <h4>Poin bahasan</h4><p>Tinjauan desain, pengujian prototipe beban mekanis (IEC 61400-13), uji kurva daya (IEC 61400-12-1), dan uji akustik.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur desain standar turbin kelas utilitas umumnya $20$ hingga $25$ tahun berdasarkan sertifikat tipe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan proyek komersial memeriksa *Type Certificate* dan laporan kesesuaian tapak sebelum pencairan pendanaan (*financial close*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah turbin memiliki umur desain 20 tahun pada kelas IIB, memasangnya di tapak ber-turbulensi lebih rendah dari B dapat membuka peluang perpanjangan umur pakai (*life extension*). Latihan: sebutkan dokumen uji utama untuk verifikasi garansi produksi pabrikan. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Prosedur hukum perizinan lingkungan dan AMDAL Indonesia tidak dibahas di bab standar mesin ini.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keandalan desain dan membuka jembatan ke analisis tata letak ladang angin Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membeli turbin bersertifikat tipe lalu memasangnya di tapak berangin lebih ekstrem tanpa studi *site suitability* ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Efek Wake dan Tata Letak Ladang Angin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penurunan kecepatan angin dan peningkatan turbulensi di belakang turbin depan serta aturan jarak antar-turbin di dalam PLTB.</p>
  <details>
  <summary><h3>A. Fisika wake: defisit kecepatan dan ekspansi kerucut hilir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terbentuknya jejak angin melambat dan bergolak di belakang setiap rotor yang mengekstraksi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kecepatan angin di belakang satu turbin memakai model analitik Jensen (PARK).</p>
  <h4>Poin bahasan</h4><p>Defisit kecepatan awal terkait $a$ atau $C_T$, koefisien peluruhan wake $k_w$ (darat $\approx 0{,}075$, laut $\approx 0{,}04\text{–}0{,}05$), dan radius *wake*.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Jensen: $U_x = U_\infty\left[1 - \frac{1 - \sqrt{1 - C_T}}{(1 + 2 k_w x / D)^2}\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio jarak $x/D$ dan koefisien $k_w$ sesuai kekasaran medan untuk menaksir kecepatan yang diterima turbin baris kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $C_T = 0{,}80$, $k_w = 0{,}075$ (darat), dan jarak $x = 5D$, penyebut $(1 + 0{,}75)^2 = 3{,}0625$, sehingga kecepatan turun ke $82\%$ ($U_x = 0{,}82 U_\infty$) dan daya jatuh menjadi $55\%$ ($0{,}82^3$)! Latihan: hitung $U_x/U_\infty$ pada $x = 8D$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Model Gaussian Bastankhah dan simulasi CFD *wake* 3D lanjut hanya disinggung sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung alasan kerugian *array loss* $5\text{–}15\%$ pada perhitungan AEP di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merapatkan jarak turbin menjadi $2D\text{–}3D$ di arah angin dominan untuk menghemat lahan tanpa menghitung anjloknya produksi baris belakang.</p>
  </details>
  <details>
  <summary><h3>B. Superposisi multi-wake dan teknik wake steering</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara menggabungkan bayangan *wake* beberapa turbin serta peluang pengendalian arah *yaw* terkoordinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung defisit gabungan dua *wake* dengan metode akar jumlah kuadrat (RSS).</p>
  <h4>Poin bahasan</h4><p>Metode RSS (*sum of squares of velocity deficits*), pergeseran pusat *wake* melalui *yaw* sengaja, dan kendali *wind farm*.</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi RSS: $(1 - U_{\text{tot}}/U_\infty)^2 = \sum_i (1 - U_i/U_\infty)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh turbin hulu yang memengaruhi satu turbin hilir pada arah angin tertentu, lalu gabungkan defisitnya dengan RSS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua turbin depan masing-masing menimbulkan defisit kecepatan $15\%$ dan $10\%$, defisit gabungannya menurut RSS adalah $\sqrt{0{,}15^2 + 0{,}10^2} = 18{,}0\%$ (bukan $25\%$). Latihan: jelaskan prinsip *wake steering* untuk menaikkan total daya ladang angin. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Optimasi kontrol *wake steering* *real-time* membutuhkan telemetri SCADA tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pengendalian *yaw* turbin tunggal Bab 11C dengan produksi total ladang angin.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan defisit kecepatan secara linear langsung sehingga melebih-lebihkan rugi *wake* pada barisan panjang.</p>
  </details>
  <details>
  <summary><h3>C. Aturan jarak antar-turbin (array spacing) dan pemanfaatan lahan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan panduan jarak minimum searah angin dan melintang angin guna menekan kerugian energi dan beban fatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang susunan *grid* atau *staggered* awal bagi lahan ladang angin seluas tertentu.</p>
  <h4>Poin bahasan</h4><p>Jarak searah angin lazim $7D\text{–}10D$, melintang angin $3D\text{–}5D$, pola zig-zag (*staggered*), serta kerapatan daya lahan ($\text{MW/km}^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan daya lahan darat tipikal berkisar $3\text{–}8\ \text{MW/km}^2$ bergantung arah angin dominan dan topografi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan mawar angin (*wind rose*), sejajarkan sumbu jarak lebar mengikuti arah angin paling berenergi, lalu geser baris belakang secara zig-zag.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan turbin $D = 114\ \text{m}$, jarak $3D$ melintang ($342\ \text{m}$) dan $7D$ searah angin ($798\ \text{m}$) membutuhkan area kira-kira $0{,}27\ \text{km}^2$ per unit turbin (namun footprint fisik menara dan jalan jauh di bawah $2\%$ luas total). Latihan: hitung area untuk jarak $4D \times 8D$. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembebasan lahan dan tata ruang agraria secara hukum.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada tata letak proyek perbukitan PLTB Sidrap dan Jeneponto di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh $0{,}27\ \text{km}^2$ lahan per turbin tertutup beton sehingga tidak dapat dipakai untuk pertanian atau peternakan.</p>
  </details>
  <details>
  <summary><h3>D. Peningkatan turbulensi di dalam wake dan dampak umur lelah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa turbin di belakang tidak hanya menerima angin lebih pelan, tetapi juga jauh lebih bergolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami konsep *effective turbulence intensity* menurut model Frandsen IEC 61400-1.</p>
  <h4>Poin bahasan</h4><p>Penambahan turbulensi pusaran ujung bilah, jarak aman minimum $3D$ untuk mencegah fatik berlebih, serta pemantauan SCADA.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Frandsen menambahkan komponen turbulensi akibat *wake* secara kuadratik ke turbulensi ambien: $TI_{\text{eff}} = \sqrt{TI_{\text{amb}}^2 + TI_{\text{wake}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila jarak antar-turbin kurang dari $5D$, periksa kembali apakah $TI_{\text{eff}}$ melampaui batas kelas turbulensi IEC turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $TI_{\text{amb}} = 10\%$ dan tambahan turbulensi dari turbin hulu $TI_{\text{wake}} = 12\%$, maka turbin hilir menghadapi $TI_{\text{eff}} = 15{,}6\%$ (mendekati kelas A!). Latihan: sebutkan strategi operasi saat arah angin membuat turbin saling berbaris rapat. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung langsung matriks kerusakan fatik *wake* 20 tahun penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan kelas turbulensi Bab 2C dan IEC 61400-1 Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jarak antar-turbin hanya dari kerugian energi tahunan tanpa memeriksa lonjakan beban fatik turbulensi pada turbin baris belakang.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan, inspeksi bilah, dan ketersediaan (availability) ladang angin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan faktor keandalan mekanis dan jadwal inspeksi agar produksi tahunan tidak tergerus *downtime*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan ketersediaan teknis berbasis waktu (*time-based*) dari berbasis energi (*energy-based*).</p>
  <h4>Poin bahasan</h4><p>Ketersediaan target komersial ($95\text{–}98\%$), inspeksi drone bilah, pemantauan kondisi *gearbox* (CMS), serta penjadwalan servis saat angin tenang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan berbasis energi: $A_E = \frac{E_{\text{aktual}}}{E_{\text{aktual}} + E_{\text{hilang,gangguan}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi optik/termografi berkala dan utamakan pemeliharaan terencana pada bulan-bulan berkecepatan angin rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu minggu *downtime* turbin pada puncak musim angin kencang dapat menyebabkan kehilangan energi setara tiga minggu *downtime* di musim tenang. Latihan: sebutkan tiga parameter utama pada sistem *Condition Monitoring* *gearbox*. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Manajemen logistik suku cadang gudang dan kontrak LTVSA tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter pengurang rugi dalam perhitungan AEP bersih Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pemadaman servis tahunan tepat di puncak musim angin demi kemudahan kalender kerja tim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Dampak Lingkungan, Akustik, dan Mitigasi PLTB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan tinjauan ringkas dampak lingkungan utama pembangkit tenaga bayu: kebisingan aerodinamik, *shadow flicker*, ekologi burung/kelelawar, dan emisi daur hidup.</p>
  <details>
  <summary><h3>A. Sumber kebisingan aerodinamik dan mekanis pada turbin angin</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bising geseran mekanis *nacelle* dari bising aerodinamik aliran udara pada permukaan dan ujung bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan *trailing-edge noise* menjadi sumber bising dominan pada turbin modern.</p>
  <h4>Poin bahasan</h4><p>Bising mekanis (*gearbox*, generator, kipas pendingin), bising aerodinamik (*trailing edge*, *inflow turbulence*, *tip vortex*), dan hukum $V_{\text{tip}}^5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat daya bunyi sumber (*sound power level*, $L_W$) turbin multi-MW tipikal berkisar $100\text{–}106\ \text{dB(A)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Redam getaran *gearbox* secara struktural di *nacelle* dan kendalikan batas kecepatan ujung bilah pada malam hari bila dekat permukiman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan kecepatan ujung bilah dari $80\ \text{m/s}$ menjadi $72\ \text{m/s}$ ($-10\%$) memangkas daya bising aerodinamik sekitar $2{,}3\ \text{dB}$ (karena $50\log_{10}(0{,}9) = -2{,}29\ \text{dB}$). Latihan: sebutkan efek gerigi tepi belakang terhadap bising ini. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Standar prosedur pengujian akustik lapangan penuh dirujuk ke IEC 61400-11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas akustik kecepatan ujung Bab 6C dan fitur gerigi Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengira suara mendengung rendah di sekitar turbin modern terutama berasal dari roda gigi yang berisik seperti turbin generasi 1980-an.</p>
  </details>
  <details>
  <summary><h3>B. Perambatan bunyi terhadap jarak dan batas tingkat tekanan bunyi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluruhan tingkat tekanan bunyi (*sound pressure level*, $L_p$) dari sumber menara ke rumah penduduk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menaksir jarak aman (*setback*) awal menggunakan model radiasi setengah bola sederhana.</p>
  <h4>Poin bahasan</h4><p>Pelemahan geometris ($1/r^2$ atau $-6\ \text{dB}$ per penggandaan jarak), penyerapan udara, efek angin turun (*downwind*), dan kebisingan latar belakang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan sederhana: $L_p(r) \approx L_W - 10\log_{10}(2\pi r^2) - \alpha_{\text{atm}} r$, dengan $r$ jarak miring dari hub ke penerima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan *setback* awal minimal $400\text{–}500\ \text{m}$ atau ikuti batas baku mutu dB(A) setempat pada kondisi angin terburuk malam hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumber $L_W = 104\ \text{dB(A)}$ pada jarak miring $r = 500\ \text{m}$ (tanpa serapan udara tambahan) menghasilkan $L_p = 104 - 10\log_{10}(2\pi \times 500^2) = 42{,}0\ \text{dB(A)}$. Latihan: hitung $L_p$ bila jarak diperlebar menjadi $1.000\ \text{m}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan propagasi ISO 9613-2 lengkap dengan kontur bukit dilakukan oleh konsultan akustik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kelayakan sosial saat pemilihan tapak di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya jarak horizontal tanah dan mengabaikan tinggi menara atau efek pantulan suara di lembah.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena bayangan berkedip (shadow flicker) dan mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan efek bayangan bilah berputar yang melintasi jendela rumah saat matahari berada rendah di ufuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali faktor lintang geografis, jarak, dan batas jam paparan tahunan lazim.</p>
  <h4>Poin bahasan</h4><p>Geometri sudut matahari rendah (pagi/sore), batas referensi industri ($\le 30\ \text{jam/tahun}$ dan $\le 30\ \text{menit/hari}$), serta fitur *auto-shutdown*.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek bayangan berkedip signifikan umumnya terbatas pada radius $\approx 10D$ dari menara turbin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan bayangan sepanjang tahun memakai peta lokasi rumah terdekat; pasang sensor cahaya otomatis untuk menghentikan sementara turbin saat jam kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada turbin $D = 114\ \text{m}$, zona pengawasan *shadow flicker* berada di radius sekitar $1{,}1\ \text{km}$, terutama di sisi barat dan timur turbin. Latihan: jelaskan mengapa dekat khatulistiwa pola musiman bayangan berbeda dari Eropa. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tata ruang permukiman secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu variabel penyesuaian mikro-tata letak (*micro-siting*) dari Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bayangan berkedip karena mengira turbin yang jauhnya 500 m tidak mungkin menimbulkan gangguan visual.</p>
  </details>
  <details>
  <summary><h3>D. Dampak terhadap burung, kelelawar, dan strategi pengurangan risiko</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab tabrakan satwa terbang dan langkah praktis pemantauan serta penghentian selektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga strategi mitigasi utama untuk melindungi keanekaragaman hayati di koridor PLTB.</p>
  <h4>Poin bahasan</h4><p>Koridor migrasi burung, kepekaan kelelawar pada angin rendah ($< 5\ \text{m/s}$), penyesuaian *cut-in* malam (*curtailment*), dan cat bilah kontras.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan *cut-in speed* ke $5\text{–}6\ \text{m/s}$ pada malam berangin lemah dilaporkan memangkas mortalitas kelelawar drastis dengan kehilangan energi tahunan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan survei ekologi minimal satu tahun penuh sebelum konstruksi dan hindari jalur migrasi utama serta rawa basah habitat burung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kerugian energi akibat menaikkan *cut-in* malam hari saat musim aktif kelelawar umumnya $\lt 1\text{–}2\%$ AEP karena daya angin di bawah $5\ \text{m/s}$ sangat kecil ($P \propto U^3$). Latihan: sebutkan manfaat sistem deteksi radar atau kamera otomatis pada turbin modern. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Kajian biologi konservasi spesies endemik dibahas lebih dalam di bidang Biologi dan Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menunjang kepatuhan AMDAL untuk proyek skala utilitas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membangun ladang angin tepat melintang di punggung bukit jalur migrasi burung pemangsa tanpa studi ekologi pra-konstruksi.</p>
  </details>
  <details>
  <summary><h3>E. Jejak karbon daur hidup (LCA) dan penggunaan lahan ganda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan emisi gas rumah kaca per kWh PLTB sepanjang umur pakai terhadap pembangkit fosil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan waktu pengembalian energi (*energy payback time*) turbin angin modern.</p>
  <h4>Poin bahasan</h4><p>Emisi pabrikasi baja/beton/komposit, transportasi, operasional mendekati nol emisi, pembongkaran, serta pemanfaatan lahan campuran (agro/ternak).</p>
  <h4>Definisi &amp; notasi</h4><p>Intensitas emisi daur hidup PLTB darat tipikal berkisar $7\text{–}15\ \text{g CO}_2\text{e/kWh}$ (jauh di bawah batubara $\approx 800\text{–}1.000\ \text{g CO}_2\text{e/kWh}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total energi pembangunan dibanding produksi listrik tahunan untuk memverifikasi *energy payback time* (lazimnya $< 1$ tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah turbin 3 MW yang memproduksi $10\ \text{GWh/tahun}$ dapat menggantikan sekitar $7.000\text{–}8.000\ \text{ton CO}_2$ per tahun jika menggantikan pembangkit fosil setempat. Latihan: sebutkan dua keuntungan ko-eksistensi lahan PLTB dengan pertanian. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi karbon dan pajak emisi dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan lingkungan terhadap PLTU/GTCC (Buku 25–26).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan PLTB menghasilkan nol emisi karbon total tanpa menghitung jejak baja menara, beton fondasi, dan proses manufaktur.</p>
  </details>
  <details>
  <summary><h3>F. Gangguan elektromagnetik, komunikasi, dan keselamatan area publik</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan isu interferensi sinyal radar/TV dan prosedur keselamatan zona jatuh es atau serpihan bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi batas jarak aman jalur transmisi, jalan raya umum, dan fasilitas radar penerbangan.</p>
  <h4>Poin bahasan</h4><p>Pantulan gelombang radar oleh bilah berputar, koridor frekuensi radio *line-of-sight*, dan radius aman (*fall zone* minimal $1{,}1 \times$ tinggi total ujung bilah).</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi total puncak ujung bilah: $H_{\text{tip}} = z_{\text{hub}} + R$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinasikan tata letak awal dengan otoritas penerbangan sipil/militer serta jaga jarak dari jalan raya utama dan permukiman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk turbin PLTB Sidrap ($z_{\text{hub}} = 80\ \text{m}$, $R = 57\ \text{m}$), tinggi puncak ujung bilahnya mencapai $137\ \text{m}$, sehingga zona aman mekanis minimal terhadap jalan umum sekitar $150\ \text{m}$. Latihan: hitung $H_{\text{tip}}$ untuk turbin modern $z_{\text{hub}} = 100\ \text{m}$, $D = 148\ \text{m}$. (Sumber: [S-4] IEC 61400-1:2019).</p>
  <h4>Batas Cakupan</h4><p>Rekayasa *clutter filter* radar militer berada di luar lingkup teknik mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek lingkungan dan keselamatan sebelum masuk ke pengujian kinerja dan integrasi jaringan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya menggunakan tinggi hub $z_{\text{hub}}$ saat mengecek batas ketinggian bangunan di dekat koridor bandara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Kinerja Daya dan Integrasi Sistem Tenaga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memverifikasi kurva daya di lapangan sesuai IEC 61400-12-1 serta peran PLTB di dalam jaringan listrik.</p>
  <details>
  <summary><h3>A. Prosedur pengukuran kurva daya IEC 61400-12-1</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata cara pemasangan tiang ukur (*met mast*), pemilahan sektor bebas *wake*, dan pengumpulan data 10 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan jarak tiang ukur acuan yang sah menurut standar IEC.</p>
  <h4>Poin bahasan</h4><p>Jarak tiang ukur $2D\text{–}4D$ (ideal $2{,}5D$), kalibrasi anemometer cawan kelas 1/LiDAR, rata-rata 10 menit, dan syarat jumlah data minimum per *bin*.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang jarak *met mast* standar IEC 61400-12-1:2022 adalah $2D \le d \le 4D$ di sektor arah angin tidak terhalang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan minimal 180 jam data valid (minimal 3 data 10-menit di setiap *bin* kecepatan angin selebar $0{,}5\ \text{m/s}$), lalu kelompokkan dan rata-ratakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk turbin berdiameter $D = 114\ \text{m}$, tiang ukur verifikasi ditempatkan pada jarak $228\text{–}456\ \text{m}$ (ideal $\approx 285\ \text{m}$) dari menara turbin. Latihan: sebutkan alasan tiang ukur tidak boleh dipasang lebih dekat dari $2D$. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Detail sertifikat kalibrasi terowongan angin anemometer MEASNET berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pembuktian garansi kurva daya pabrikan pada proyek PLTB Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kecepatan angin memakai anemometer di atas *nacelle* tepat di belakang rotor tanpa mengoreksi efek perlambatan *wake* bilah.</p>
  </details>
  <details>
  <summary><h3>B. Pengolahan data: binning, ketidakpastian, dan uji situs kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan galat acak dari bias sistematik dalam penentuan ketidakpastian kurva daya dan AEP terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan prinsip dasar propagasi ketidakpastian ISO GUM (Kategori A dan B) dalam uji daya.</p>
  <h4>Poin bahasan</h4><p>Kategori A (sebaran statistik dalam *bin*) vs Kategori B (kalibrasi sensor, tekanan, suhu, medan), dan keharusan kalibrasi tapak berbukit (*site calibration*).</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan ketidakpastian kuadratik: $u_c = \sqrt{\sum u_{A,i}^2 + \sum u_{B,i}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tapak berlereng kompleks, lakukan pengukuran simultan dua tiang sebelum turbin dibangun (IEC 61400-12-3) guna mengoreksi beda angin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketidakpastian kecepatan angin hanya sebesar $\pm 2\%$ dapat menghasilkan ketidakpastian daya Daerah II sekitar $\pm 6\%$ karena hubungan kubik ($P \propto U^3$). Latihan: sebutkan satu contoh ketidakpastian Kategori B pada sensor suhu. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Penyusunan dokumen penuh *uncertainty budget* mengikuti IEC 61400-12-1 Lampiran E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman normalisasi kurva daya Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan kurva daya uji memenuhi garansi tanpa melaporkan pita ketidakpastian pengukurannya.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi kepadatan udara lapangan (prosedur IEC)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan langkah koreksi data uji 10 menit ke kepadatan udara referensi untuk membandingkan kinerja antar-musim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan normalisasi baik untuk turbin *pitch-controlled* maupun *stall-controlled*.</p>
  <h4>Poin bahasan</h4><p>Pengukuran suhu/tekanan/kelembapan, rumus $\rho$ udara lembap, penskalaan $U_{\text{norm}} = U_{10}(\rho_{10}/\rho_0)^{1/3}$ untuk kendali *pitch*.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi daya untuk *stall-regulated*: $P_{\text{norm}} = P_{10}(\rho_0/\rho_{10})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi tiap titik 10 menit terlebih dahulu ke $\rho_{10}$ dan $U_{\text{norm}}$ (atau $P_{\text{norm}}$) **sebelum** melakukan *binning* ke interval $0{,}5\ \text{m/s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data 10 menit terukur $U_{10} = 9{,}0\ \text{m/s}$ dan $\rho_{10} = 1{,}12\ \text{kg/m}^3$, diperoleh $U_{\text{norm}} = 9{,}0(1{,}12/1{,}225)^{1/3} = 8{,}73\ \text{m/s}$. Latihan: sebutkan mengapa normalisasi wajib dilakukan per titik 10 menit. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Koreksi *shear* vertikal memakai REWS (Bab 2D) diterapkan bila profil angin sangat curam.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi sifat udara sejak Bab 1C dan Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata *bin* sepanjang musim panas dan dingin dulu baru mengalikannya dengan rata-rata kepadatan tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan integrasi jaringan listrik dan grid code modern</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan syarat interkoneksi PLTB ke jaringan transmisi agar kestabilan tegangan dan frekuensi terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep *low-voltage ride-through* (LVRT), *ramp rate*, dan dukungan daya reaktif.</p>
  <h4>Poin bahasan</h4><p>Variabilitas output, kemampuan LVRT saat gangguan hubung singkat jaringan, kendali frekuensi primer, serta *synthetic inertia*.</p>
  <h4>Definisi &amp; notasi</h4><p>PLTB utilitas modern umumnya wajib menjaga faktor daya antara $0{,}95$ *leading* hingga $0{,}95$ *lagging* di titik sambung (*PCC*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa persyaratan *Grid Code* sistem setempat (seperti sistem Sulawesi Selatan) terhadap laju perubahan daya maksimum per menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika tegangan jaringan turun sementara akibat sambaran petir di saluran transmisi, turbin berkemampuan LVRT wajib tetap terhubung dan memasok arus reaktif penyokong tegangan alih-alih langsung *trip*. Latihan: sebutkan fungsi sistem penyimpanan baterai (BESS) bila dipasangkan dengan PLTB. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Analisis aliran daya transien jaringan listrik penuh dibahas di bidang Kelistrikan dan penyimpanan energi di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pengoperasian PLTB Sidrap dan Jeneponto di jaringan PLN.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan PLTB sebagai beban negatif pasif yang langsung lepas dari jaringan saat frekuensi menyimpang sedikit.</p>
  </details>
  <details>
  <summary><h3>E. Peramalan produksi angin (wind forecasting) untuk dispatch</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran prediksi angin jangka pendek ($1\text{–}72$ jam) dalam mengurangi biaya cadangan putar jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kegunaan *nowcasting*, prediksi *day-ahead*, dan *seasonal outlook*.</p>
  <h4>Poin bahasan</h4><p>Model fisika cuaca (NWP), model statistik/pembelajaran mesin dari SCADA, serta metrik galat nRMSE/MAE.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat prediksi kecepatan angin cenderung naik dari $< 10\%$ pada horizon 1 jam menjadi sekitar $15\text{–}25\%$ pada 24–48 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Umpankan data pengamatan *real-time* tiang ukur dan turbin ke model koreksi statistik untuk mempertajam perkiraan *day-ahead*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di sistem kelistrikan pulau berukuran sedang, akurasi prediksi angin yang baik memungkinkan operator menurunkan cadangan putar pembangkit diesel/gas tanpa mengorbankan keandalan pasokan. Latihan: sebutkan mengapa galat prediksi $1\ \text{m/s}$ paling berdampak di Daerah II. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Algoritma *deep learning* peramalan deret waktu berada di bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman intermitensi sumber angin dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata angin bulanan historis sebagai pengganti peramalan produksi harian untuk penjadwalan sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Distribusi Statistik Angin, Faktor Kapasitas, dan LCOE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah data distribusi kecepatan angin tapak menjadi estimasi produksi energi tahunan (AEP), faktor kapasitas, dan biaya listrik rata-rata (LCOE).</p>
  <details>
  <summary><h3>A. Distribusi Weibull dan Rayleigh untuk kecepatan angin tahunan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan histogram frekuensi kecepatan angin tapak memakai dua parameter ringkas ($k$ dan $c$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung probabilitas angin berada pada suatu rentang kecepatan menggunakan fungsi Weibull.</p>
  <h4>Poin bahasan</h4><p>Parameter bentuk $k$ (kestabilan angin; $k=2$ disebut Rayleigh) dan parameter skala $c$ ($c \approx 1{,}128 \bar{U}$ saat $k=2$).</p>
  <h4>Definisi &amp; notasi</h4><p>PDF Weibull: $f(U) = \frac{k}{c}\left(\frac{U}{c}\right)^{k-1}\exp\left[-\left(\frac{U}{c}\right)^k\right]$; CDF: $F(U) = 1 - \exp[-(U/c)^k]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan data rata-rata 10 menit satu tahun penuh ke parameter $(k, c)$ menggunakan metode maksimum *likelihood* atau momen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada distribusi Rayleigh ($k = 2$, $c = 8{,}0\ \text{m/s}$, $\bar{U} = 7{,}09\ \text{m/s}$), peluang angin di atas $10\ \text{m/s}$ adalah $\exp[-(10/8)^2] = 0{,}210$ ($21{,}0\%$ jam dalam setahun). Latihan: hitung peluang angin di bawah *cut-in* $3\ \text{m/s}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Situs dengan dua rezim angin musim berbeda mungkin lebih baik dimodelkan dengan distribusi bimodal.</p>
  <h4>Keterkaitan</h4><p>Input utama bagi integrasi AEP di Subbab 17B dan parameter tapak acuan NREL.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya rata-rata dengan memasukkan kecepatan rata-rata $\bar{U}$ ke rumus $P(\bar{U})$ alih-alih mengintegrasikan $\int P(U)f(U)dU$.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan AEP bruto, rugi-rugi sistem, dan AEP neto (P50/P90)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total energi listrik tahunan yang dihasilkan ladang angin beserta tingkat keyakinan statistiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan produksi bruto dari produksi neto (P50 dan P90) setelah seluruh faktor rugi.</p>
  <h4>Poin bahasan</h4><p>Integrasi $\text{AEP}_{\text{gross}} = 8760 \int P(U)f(U)dU$, daftar rugi (*wake*, listrik, ketersediaan, lingkungan, *curtailment*), dan P90.</p>
  <h4>Definisi &amp; notasi</h4><p>AEP neto: $\text{AEP}_{\text{net}} = \text{AEP}_{\text{gross}}\prod_i (1 - L_i)$; untuk ketidakpastian gabungan $\sigma$, $\text{P90} = \text{P50}(1 - 1{,}282\sigma)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P50 sebagai ekspektasi tengah teknis, sedangkan perbankan proyek biasanya menguji kemampuan bayar utang pada skenario konservatif P90.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin 3,3 MW acuan NREL 2024 menghasilkan bruto $5.055\ \text{MWh/MW/tahun}$ (faktor kapasitas bruto $57{,}7\%$). Jika total rugi sistem $15\%$ dan ketidakpastian $\sigma = 8\%$, maka P50 neto $4.297\ \text{MWh/MW/tahun}$ dan P90 neto $3.856\ \text{MWh/MW/tahun}$. Latihan: hitung total MWh/tahun untuk 20 unit turbin. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian klimatologi jangka panjang (*Measure-Correlate-Predict* / MCP) hanya dicatat ringkas.</p>
  <h4>Keterkaitan</h4><p>Mengikat kurva daya Bab 8, rugi *wake* Bab 14, dan ketersediaan Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi *wake*, listrik, dan *downtime* saat mempresentasikan angka produksi listrik proyek kepada investor.</p>
  </details>
  <details>
  <summary><h3>C. Faktor kapasitas (capacity factor) dan cara meningkatkannya</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa intensif kapasitas terpasang turbin dimanfaatkan sepanjang 8.760 jam setahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor kapasitas bersih ($CF$) dan mengevaluasi pengaruh rasio diameter rotor terhadap rating daya.</p>
  <h4>Poin bahasan</h4><p>Definisi $CF = \text{AEP}_{\text{net}}/(P_{\text{rated}} \times 8760)$, rentang darat lazim $25\text{–}45\%$, lepas pantai $40\text{–}55\%$, dan efek menara tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kapasitas: $CF = \frac{\text{AEP}_{\text{net}}\ (\text{MWh})}{P_{\text{rated}}\ (\text{MW}) \times 8760\ (\text{jam})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kombinasi $D$ dan $z_{\text{hub}}$ untuk melihat apakah biaya rotor lebih besar terbayar oleh kenaikan $CF$ di tapak berangin sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ladang angin 75 MW yang memproduksi $220\ \text{GWh}$ listrik bersih per tahun memiliki $CF = 220.000 / (75 \times 8760) = 33{,}5\%$. Latihan: hitung AEP tahunan bila $CF = 40\%$ pada PLTB 72 MW. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Nilai $CF$ tinggi tidak otomatis berarti LCOE terendah bila biaya modal menara dan bilah melonjak terlalu tajam.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung sebagai penyebut dalam rumus LCOE Subbab 17D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan faktor kapasitas PLTB secara mentah dengan PLTU batubara tanpa memahami perbedaan biaya bahan bakar nol.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Levelized Cost of Energy (LCOE) PLTB</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya rata-rata pembangkitan per MWh atau kWh sepanjang umur ekonomis proyek PLTB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung LCOE sederhana dari CAPEX, OPEX tetap, *Fixed Charge Rate* (FCR), dan produksi tahunan.</p>
  <h4>Poin bahasan</h4><p>Komponen CAPEX (turbin, fondasi, listrik, jalan, konstruksi), OPEX (perawatan, sewa lahan, asuransi), FCR, dan data acuan NREL 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus NREL ATB 2024: $\text{LCOE} = \frac{\text{FCR} \times \text{CAPEX} + \text{FOM}}{CF \times 8760} + \text{VOM}$ (USD/MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh komponen biaya dalam satuan dolar per kW (atau MW) yang konsisten dengan basis energi pada penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan acuan NREL *Cost of Wind Energy Review 2024* mencatat estimasi LCOE darat proyek acuan sebesar $\$42/\text{MWh}$ (rentang sensitivitas $\$30\text{–}\$61/\text{MWh}$), sedangkan lepas pantai *fixed-bottom* sebesar $\$117/\text{MWh}$. Latihan: hitung LCOE bila CAPEX $= \$1.500/\text{kW}$, FCR $= 0{,}07$, FOM $= \$40/\text{kW-thn}$, VOM $= 0$, dan $CF = 0{,}35$. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur pembiayaan pajak, *hedging* valuta asing, dan tarif PPA Indonesia dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh keputusan teknis (aerodinamika, ukuran, tata letak, keandalan) ke satu metrik biaya listrik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung LCOE dengan hanya membagi CAPEX terhadap total energi 20 tahun tanpa memperhitungkan biaya modal/bunga (*discount rate*) dan OPEX.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas LCOE terhadap kecepatan angin, CAPEX, dan suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan parameter mana yang paling menentukan kelayakan finansial sebuah ladang angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan diagram tornado sensitivitas sederhana untuk mengevaluasi risiko proyek.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi terhadap kecepatan angin rata-rata (karena efek $CF$), suku bunga/FCR (karena PLTB padat modal di awal), dan umur pakai proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan kecepatan angin $10\%$ biasanya menaikkan LCOE lebih besar daripada kenaikan OPEX $10\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu parameter sebesar $\pm 10\%$ sementara yang lain tetap, hitung perubahan LCOE, lalu urutkan dari dampak terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena tidak ada biaya bahan bakar, $> 70\%$ biaya sepanjang hayat PLTB berasal dari investasi awal (CAPEX × FCR). Jadi menurunkan suku bunga pinjaman $1\%$ memiliki dampak penghematan tarif listrik jauh lebih kuat daripada menghemat biaya perawatan ringan. Latihan: urutkan sensitivitas antara $CF$, CAPEX, dan FOM. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan Monte Carlo risiko finansial multi-variabel berada di luar cakupan buku teknik ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar evaluasi proyek nyata PLTB Sulawesi Selatan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Fokus berlebihan menekan harga kontrak pemeliharaan tahunan sehingga ketersediaan turbin jatuh dan LCOE justru membengkak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Indonesia: PLTB Sidrap dan PLTB Tolo Jeneponto</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua proyek pembangkit listrik tenaga bayu skala utilitas pionir di Sulawesi Selatan untuk menghubungkan teori dengan kenyataan lapangan.</p>
  <details>
  <summary><h3>A. Profil teknis dan tata tapak PLTB Sidrap (75 MW)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan spesifikasi utama ladang angin utilitas pertama dan terbesar generasi awal di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi konsistensi luas sapuan, rating daya, dan spesifikasi turbin PLTB Sidrap.</p>
  <h4>Poin bahasan</h4><p>Lokasi Kabupaten Sidenreng Rappang (Sulawesi Selatan), 30 unit turbin × 2,5 MW = 75 MW, menara baja 80 m, panjang bilah 57 m ($D = 114\ \text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Total luas sapuan 30 rotor PLTB Sidrap: $30 \times \frac{\pi}{4}(114)^2 = 306.212\ \text{m}^2$ ($\approx 30{,}6\ \text{hektar}$ sapuan udara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerapatan daya spesifik $p_s = P_r/A$ turbin Sidrap terhadap tren modern NREL 2024 ($192\ \text{W/m}^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap turbin PLTB Sidrap ($2{,}5\ \text{MW}$, $D = 114\ \text{m}$, $A = 10.207\ \text{m}^2$) memiliki kerapatan daya spesifik $p_s = 244{,}9\ \text{W/m}^2$, sangat sesuai untuk profil angin kelas sedang perbukitan. Latihan: hitung kecepatan ujung bilah maksimum bila rotor berputar $13{,}5\ \text{rpm}$. (Sumber: [S-7] Kementerian ESDM RI, 2018).</p>
  <h4>Batas Cakupan</h4><p>Data operasional rahasia harian (SCADA) pengembang tidak dipublikasikan terbuka.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori geometri Bab 4D, aerodinamika Bab 6C, dan desain menara Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka panjang bilah $57\ \text{m}$ sama dengan diameter rotor $D$, padahal itu adalah jari-jari rotor $R$.</p>
  </details>
  <details>
  <summary><h3>B. Profil teknis PLTB Tolo Jeneponto (72 MW) dan perbandingan arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi pemilihan unit berdaya lebih besar dengan jumlah turbin lebih sedikit pada proyek kedua di Sulawesi Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi implikasi memilih 20 turbin × 3,6 MW dibanding 30 turbin × 2,5 MW.</p>
  <h4>Poin bahasan</h4><p>Lokasi Kabupaten Jeneponto (Sulawesi Selatan), 20 unit turbin × 3,6 MW = 72 MW, area proyek $\approx 60\ \text{hektar}$, efisiensi fondasi dan pengkabelan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas total PLTB Tolo Jeneponto: $20 \times 3{,}6\ \text{MW} = 72\ \text{MW}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah titik fondasi, panjang jalan akses, serta biaya penarikan kabel pengumpul antara opsi banyak turbin kecil vs sedikit turbin besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan kapasitas total yang hampir sama (72 MW vs 75 MW), penggunaan turbin 3,6 MW memangkas jumlah fondasi dan menara hingga sepertiga (20 unit vs 30 unit), yang menekan biaya keseimbangan pembangkit (*Balance of Plant* / BoP). Latihan: sebutkan risiko peningkatan beban angkut komponen berat per unit. (Sumber: [S-7] Kementerian ESDM RI, 2018).</p>
  <h4>Batas Cakupan</h4><p>Detail klausul kontrak jual beli listrik (PPA) dan pembiayaan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh nyata dari hukum skala turbin modern Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua PLTB hanya berdasarkan kapasitas terpasang MW tanpa menimbang perbedaan luas sapuan rotor dan jumlah unit.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik angin monsun Sulawesi Selatan dan pengaruh topografi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dinamika angin musiman timur–barat yang membuat Sulawesi Selatan menjadi pionir PLTB nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan hubungan profil angin musiman tropis dengan faktor kapasitas bulanan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh angin monsun tenggara (kering/kencang) vs barat laut, kanal angin selat/perbukitan, serta kepadatan udara tropis rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu udara tropis ($28\text{–}32^\circ\text{C}$) menekan $\rho$ udara sekitar $5\text{–}10\%$ dibanding kondisi standar IEC $15^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan jadwal pemeliharaan tahunan pada periode transisi monsun saat kecepatan angin rata-rata sedang berada di titik terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koreksi kepadatan udara tropis $\rho = 1{,}12\ \text{kg/m}^3$ terhadap $1{,}225\ \text{kg/m}^3$ menyebabkan turbin di Daerah II memproduksi sekitar $8{,}6\%$ daya lebih kecil pada kecepatan angin yang sama dibanding di suhu dingin Eropa. Latihan: sebutkan mengapa pengukuran angin pra-proyek wajib minimal satu tahun penuh. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Pemetaan potensi angin seluruh provinsi Indonesia dirujuk ke peta angin ESDM dan Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menerapkan koreksi kepadatan udara Bab 1C dan Bab 16C pada konteks iklim Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel kurva daya brosur pabrikan pada suhu $15^\circ\text{C}$ untuk memperkirakan produksi di perbukitan tropis panas.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan logistik pengangkutan komponen di medan berbukit Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan realitas pengiriman bilah puluhan meter, bagian menara baja, dan crane berkapasitas besar di jalur darat non-tol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi batas teknis pengangkutan yang membatasi ukuran turbin darat di suatu daerah.</p>
  <h4>Poin bahasan</h4><p>Penguatan jembatan, pelebaran tikungan jalan desa, mobilisasi crane ratusan ton (*crawler crane*), dan penjadwalan konvoi malam.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu bilah 57 m dengan truk pengangkut panjang memerlukan radius belok bebas dan ruang vertikal bebas kabel listrik udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan survei rute (*route survey*) dari pelabuhan bongkar muat terdekat sampai tapak sebelum menandatangani kontrak pembelian turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan $10\ \text{m}$ panjang bilah (misal dari 57 m ke 67 m) bisa melipatgandakan kebutuhan modifikasi tikungan dan biaya logistik di daerah perbukitan. Latihan: sebutkan dua alternatif solusi bila jalan terlalu sempit bagi bilah monolitik. (Sumber: [S-7] Kementerian ESDM RI, 2018).</p>
  <h4>Batas Cakupan</h4><p>Teknik sipil perkerasan jalan raya bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas panjang bilah Bab 9F dan jenis menara Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan pembangunan PLTB menggunakan spesifikasi turbin lepas pantai terbesar tanpa memeriksa ketersediaan pelabuhan dan crane lokal.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi produksi, integrasi grid Sulawesi, dan pelajaran teknis</h3></summary>
  <p><strong>Catatan:</strong> Meninjau tantangan penyerapan listrik angin yang fluktuatif pada jaringan regional Sulawesi Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kebutuhan fleksibilitas pembangkit pendamping dan peramalan daya angin.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan beban siang–malam, peran PLTA dan pembangkit gas sebagai *load follower*, serta kemungkinan *curtailment* saat beban jaringan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabilitas angin dikelola pada tingkat jaringan melalui kombinasi cadangan cepat (*spinning reserve*) dan peramalan produksi harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rasio penetrasi energi angin terhadap beban puncak jaringan didukung studi stabilitas tegangan dan frekuensi PLN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gabungan PLTB Sidrap (75 MW) dan PLTB Tolo (72 MW) menyumbang 147 MW kapasitas angin ke sistem interkoneksi Sulawesi Selatan; sinkronisasi dengan PLTA membantu meredam fluktuasi daya saat hembusan angin turun cepat. Latihan: jelaskan guna aturan *ramp-rate limit* di titik sambung. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pasar listrik atau regulasi tarif pemerintah secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep *grid code* dan peramalan daya Bab 16D–E dengan kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh produksi angin otomatis terserap 100% setiap jam tanpa menimbang kemampuan fleksibilitas sistem jaringan lokal.</p>
  </details>
  <details>
  <summary><h3>F. Checklist kelayakan mekanis untuk pengembangan PLTB baru di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Merangkum daftar periksa rekayasa dari studi angin hingga uji komisioning bagi proyek PLTB baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan verifikasi teknis minimum sebelum keputusan investasi akhir (*FID*).</p>
  <h4>Poin bahasan</h4><p>Validasi data *met mast* $\ge 1$ tahun, kelas IEC + suhu tropis, koreksi $\rho$, jarak *wake* $7D\times 3D$, akses logistik, uji IEC 61400-12-1, dan kajian AMDAL.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan gerbang teknis: potensi angin $\to$ pemilihan kelas turbin $\to$ mikro-tata letak $\to$ P50/P90 $\to$ verifikasi logistik $\to$ komisioning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit silang antara konsultan angin independen dan garansi kinerja pabrikan agar asumsi kepadatan udara dan *wake* selaras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menetapkan target deviasi prediksi AEP P50 terhadap realisasi tahun pertama sebagai indikator akurasi studi angin dan kualitas pemasangan. Latihan: urutkan lima langkah teknis paling kritis bila sebuah kabupaten berpotensi angin $6{,}5\ \text{m/s}$ ingin mengkaji PLTB. (Sumber: [S-7] Kementerian ESDM RI, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan proyek konstruksi sipil dan pengadaan kontrak EPC berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman praktis yang mengikat seluruh Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli unit turbin berdasarkan klaim kecepatan angin peta satelit resolusi kasar tanpa memasang tiang ukur di lokasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Turbin Lepas Pantai, Terapung, dan Inovasi Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perkembangan mutakhir teknologi turbin raksasa lepas pantai, platform terapung, dan desain aerodinamik generasi mendatang.</p>
  <details>
  <summary><h3>A. Keunggulan angin lepas pantai dan pergeseran ke rotor 15+ MW</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas angin laut yang lebih kencang dan rendah turbulensi terhadap kendala biaya konstruksi kelautan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan rotor lepas pantai telah melampaui diameter $220\text{–}250\ \text{m}$.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan laut rendah ($z_0 \approx 0{,}0002\ \text{m}$), tidak adanya batas logistik truk jalan raya, dan lonjakan biaya fondasi/kapal instalasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lepas pantai, *specific power* dijaga tinggi agar setiap tiang fondasi laut mahal mampu menampung kapasitas MW semaksimal mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penghematan jumlah tiang fondasi terhadap tuntutan kapal *jack-up* berkapasitas angkat ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan acuan NREL 2024 membandingkan LCOE proyek lepas pantai *fixed-bottom* ($\$117/\text{MWh}$) dan terapung ($\$181/\text{MWh}$) terhadap darat ($\$42/\text{MWh}$) — menunjukkan tantangan penurunan biaya instalasi laut. Latihan: sebutkan dua keuntungan kapal instalasi lebih sedikit berkat turbin 15 MW. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Desain struktural kapal instalasi dan sistem kabel bawah laut HVDC berada di bidang Teknik Perkapalan dan Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi tren ukuran turbin Bab 4D dan fondasi Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Mengira LCOE lepas pantai lebih murah dari darat semata-mata karena faktor kapasitas angin lautnya lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur turbin angin terapung (floating offshore wind)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tiga konsep utama platform terapung untuk perairan dalam di atas 60 meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kestabilan apung *spar-buoy*, *semi-submersible*, dan *tension-leg platform* (TLP).</p>
  <h4>Poin bahasan</h4><p>Mekanisme penyeimbang: pemberat bawah (*ballast* — spar), bidang air lebar (*waterplane* — semi-sub), dan tarikan tali tambat (*mooring* — TLP).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensi angin laut dalam global sangat besar; Indonesia memiliki beberapa zona laut dalam di perairan timur namun biaya terapung masih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan pemilihan platform terhadap kedalaman laut, tinggi gelombang, serta kemampuan perakitan di pelabuhan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: platform *semi-submersible* dapat dirakit lengkap bersama turbinnya di dermaga pelabuhan lalu ditarik kapal tunda ke tengah laut tanpa kapal crane raksasa mahal. Latihan: jelaskan efek gerakan *pitch* platform terapung terhadap aerodinamika rotor. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Persamaan hidrodinamika gelombang potensial (Morison/BEM kelautan) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas kedalaman fondasi Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengendali *pitch* darat biasa pada turbin terapung tanpa meredam ketidakstabilan osilasi *negative damping* gerak maju–mundur platform.</p>
  </details>
  <details>
  <summary><h3>C. Aeroelastisitas bilah sangat panjang dan desain bend-twist coupling</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana bilah fleksibel masa depan dapat sengaja dirancang memuntir otomatis saat terkena hembusan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan prinsip *passive load alleviation* melalui kopling lentur–puntir (*bend-twist coupling*).</p>
  <h4>Poin bahasan</h4><p>Susunan serat komposit miring (*off-axis fiber*), *swept blade*, pencegahan getaran *flutter*, dan pengurangan beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika hembusan angin menekuk bilah ke belakang (*flapwise*), bilah otomatis memuntir ke arah *feather* sehingga sudut serang turun sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan margin kecepatan kritis *flutter* jauh di atas kecepatan putar *overspeed* turbin saat merancang bilah sangat ramping dan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *bend-twist coupling* pasif mampu menurunkan beban lentur ekstrem akar bilah $5\text{–}10\%$ tanpa menunggu respons aktuator listrik *pitch*. Latihan: sebutkan risiko aeroelastik bila pusat massa penampang berada terlalu jauh di belakang pusat geser. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan matriks nilai eigen *flutter* klasik berada di literatur aeroelastisitas lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain geometri Bab 9 dan struktur komposit Bab 10 ke inovasi mutakhir.</p>
  <h4>Kesalahan umum</h4><p>Merancang bilah ekstra panjang hanya dengan mengecilkan berat tanpa memeriksa defleksi ujung ke menara dan risiko *flutter*.</p>
  </details>
  <details>
  <summary><h3>D. Konsep alternatif: shrouded diffuser, airborne wind, dan multi-rotor</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi secara kritis berbagai inovasi non-konvensional dibanding dominasi HAWT 3 bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan klaim efisiensi pemasaran terhadap batas konservasi momentum dan biaya material nyata.</p>
  <h4>Poin bahasan</h4><p>Rotor berselubung (*diffuser-augmented* / DAWT), sistem energi angin terbang (*airborne wind* layang-layang/drone), dan menara *multi-rotor*.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi jujur DAWT wajib membagi daya terhadap **luas keluar selubung terbesar**, bukan luas rotor kecil di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap konsep alternatif berdasarkan total massa material per MW, keandalan 25 tahun, dan kemudahan perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin berselubung mungkin menghasilkan daya $> 1{,}5$ kali lipat dari rotor telanjang seukuran, namun struktur selubung masif tersebut menanggung beban badai jauh lebih besar sehingga sering kalah ekonomis di skala utilitas. Latihan: sebutkan keunggulan potensial *airborne wind* dalam menghemat baja menara. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prototipe komersial awal yang belum teruji standar IEC 61400-1.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali batas fundamental hukum Betz Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sebuah turbin telah 'mematahkan hukum Betz' ketika sebenarnya hanya memperbesar tangkapan udara lewat selubung atau sayap bantu.</p>
  </details>
  <details>
  <summary><h3>E. Arah masa depan: digital twin, LiDAR nacelle, dan kontrol cerdas</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti peran sensor angin depan dan kembaran digital dalam menurunkan biaya operasi serta memperpanjang umur turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana *feed-forward pitch control* berbasis LiDAR mengurangi beban kejut sebelum hembusan menyentuh rotor.</p>
  <h4>Poin bahasan</h4><p>LiDAR pemindai angin $50\text{–}200\ \text{m}$ di depan rotor, model *digital twin* estimasi sisa umur lelah (*RUL*), serta perawatan prediktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada angin $10\ \text{m/s}$, deteksi hembusan di jarak $100\ \text{m}$ memberi waktu reaksi pendahuluan (*lead time*) $10\ \text{detik}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan data getaran bantalan dan estimasi sisa umur fatik aktual untuk menentukan keputusan *life extension* melampaui usia desain 20 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontrol *feed-forward* berbantuan LiDAR mampu memangkas variasi kecepatan putar dan beban fatik menara saat melewati hembusan angin mendadak tanpa mengorbankan tangkapan energi. Latihan: sebutkan dua manfaat utama *digital twin* bagi operator PLTB. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan algoritma kecerdasan buatan pemroses data SCADA dibahas di bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek kendali Bab 11 dan keandalan Bab 14 dengan visi operasional modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira perpanjangan umur pakai turbin dari 20 ke 25 tahun cukup dilakukan dengan mengganti cat tanpa audit sisa umur lelah struktural.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Desain, Audit Perhitungan, dan Batas Model</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa verifikasi aerodinamika–energi–beban serta menegaskan batas cakupan Buku 29 terhadap buku lain di rumpunnya.</p>
  <details>
  <summary><h3>A. Daftar periksa audit satuan, dimensi, dan konsistensi SI</h3></summary>
  <p><strong>Catatan:</strong> Mencegah galat klasik dalam perhitungan angin seperti tertukar jari-jari vs diameter atau rpm vs rad/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan audit cepat sebelum melaporkan daya, torsi, dorong, maupun produksi energi tahunan.</p>
  <h4>Poin bahasan</h4><p>Pengecekan $D$ vs $R$, $\omega$ (rad/s) vs $n$ (rpm), radian vs derajat di BEM, $\rho$ udara aktual vs standar, dan satuan MW vs kW.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor konversi wajib: $\omega = \frac{2\pi n}{60}$; $1\ \text{MW} = 10^3\ \text{kW} = 10^6\ \text{W}$; $1\ \text{GWh} = 10^3\ \text{MWh}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orde kewajaran fisik tiap hasil akhir: apakah $C_P < 0{,}593$? Apakah $p_s$ di rentang $180\text{–}450\ \text{W/m}^2$? Apakah $CF$ di rentang $20\text{–}55\%$?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila perhitungan BEM menghasilkan $C_P = 0{,}72$, dipastikan ada kesalahan masukan sudut, faktor induksi, atau luas sapuan karena melanggar batas Betz ($0{,}5926$). Latihan: audit ekspresi daya $P = 0{,}5 \times 1{,}225 \times \pi \times 114^2 \times 10^3$ untuk turbin $D = 114\ \text{m}$. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proses tinjauan desain independen untuk sertifikasi IEC.</p>
  <h4>Keterkaitan</h4><p>Mengikat disiplin hitungan sejak Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima keluaran angka spreadsheet atau skrip kode tanpa melakukan uji kewajaran batas fisika.</p>
  </details>
  <details>
  <summary><h3>B. Matriks batas validitas seluruh model aerodinamika dan statistik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat gugur utama dari setiap persamaan dasar yang digunakan di seluruh buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan minimal satu kondisi kegagalan dan model pengganti bagi setiap metode inti.</p>
  <h4>Poin bahasan</h4><p>Batas hukum Betz (tak mampat, tanpa selubung), BEM klasik ($a \le 0{,}4$, *steady*), Weibull (satu rezim angin), Jensen (medan sederhana), dan $\cos^2\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran asumsi inti menuntut peralihan ke koreksi teknik (Glauert, Prandtl, Himmelskamp) atau simulasi lanjut (CFD/aeroelastik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis daftar asumsi di samping setiap rumus yang dipakai dalam laporan kelayakan teknis PLTB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat faktor induksi aksial mencapai $a = 0{,}48$ di kecepatan angin rendah, persamaan momentum klasik gagal dan wajib beralih ke koreksi Spera/Glauert (Bab 7D). Latihan: sebutkan batas validitas hukum pangkat profil angin Bab 2A. (Sumber: [S-3] Hansen, 2015).</p>
  <h4>Batas Cakupan</h4><p>Kode simulasi penuh OpenFAST/HAWC2 hanya disebut sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan batasan yang tersebar dari Bab 2, 3, 6, 7, 14, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model *wake* Jensen sederhana pada perbukitan sangat curam lalu mengandalkan hasilnya tanpa kalibrasi CFD/pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan alur desain terpadu turbin angin dari tapak ke LCOE</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan sembilan langkah yang menghubungkan data angin mentah hingga kelayakan biaya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkai seluruh bab buku menjadi satu alur kerja rekayasa yang utuh dan berurutan.</p>
  <h4>Poin bahasan</h4><p>Alur: data angin & $\rho$ $\to$ profil $z_{\text{hub}}$ & $TI$ $\to$ kelas IEC $\to$ rotor $D, \lambda, P_r$ $\to$ BEM & airfoil $\to$ kurva daya $\to$ tata letak *wake* $\to$ AEP P50/P90 $\to$ LCOE.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah hilir sangat peka terhadap galat kecil di langkah hulu (terutama data kecepatan angin rata-rata).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta alur ini sebagai kerangka laporan studi kelayakan pendahuluan maupun proyek akhir mahasiswa teknik mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat pengukuran angin $3\%$ di langkah 1 dapat menyebar menjadi galat energi $7\text{–}9\%$ di langkah 8 dan menggeser nilai keekonomian LCOE di langkah 9. Latihan: petakan nomor bab yang menangani tiap langkah dari alur tersebut. (Sumber: [S-2] Burton dkk., 2021).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan manajemen konstruksi fisik di lapangan atau kontrak hukum EPC.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai sintesis menyeluruh seluruh struktur Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Memilih spesifikasi turbin sebelum menyelesaikan analisis profil angin dan kepadatan udara lokasi.</p>
  </details>
  <details>
  <summary><h3>D. Posisi Buku 29 terhadap buku lain di rumpun dan bidang lain</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas cakupan agar tidak terjadi pengulangan materi dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan ke buku mana pembaca harus merujuk untuk topik termal, surya, hidro, penyimpanan, atau transisi energi.</p>
  <h4>Poin bahasan</h4><p>Buku 01 (sifat fluida udara), Buku 09–10 (lapisan batas lanjut), Buku 28 (geothermal), Buku 30 (PLTS/surya), Buku 34 (penyimpanan energi), Buku 35 (bauran EBT & kebijakan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan tegas ini menjaga fokus Buku 29 tetap tajam pada aerodinamika bilah dan rekayasa pembangkit tenaga bayu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk langsung definisi lintas buku alih-alih menulis ulang penurunan teori fluida dasar atau siklus termodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pembaca ingin menghitung kapasitas baterai BESS untuk meredam intermitensi PLTB, rujuk Buku 34 (*Simpan untuk Nanti: Penyimpanan Energi Utilitas*); pemetaan nomor buku mengikuti struktur kurikulum internal rumpun Konversi Energi. Latihan: sebutkan buku rujukan untuk analisis bauran tarif EBT nasional. (Sumber: [S-6] NREL, 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan politis atau insentif pajak lintas negara.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan `Batas Cakupan` tingkat buku pada halaman depan.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan bab panjang teori perpindahan kalor atau siklus Rankine di dalam buku khusus turbin angin.</p>
  </details>
  <details>
  <summary><h3>E. Format baku dokumentasi teknis dan lembar spesifikasi turbin</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan templat entri data turbin dan tapak yang dapat diaudit dan direproduksi pembaca lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel spesifikasi ringkas yang bebas dari ambiguitas satuan dan kondisi acuan.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: kapasitas rating, diameter $D$, tinggi hub, kelas IEC, $U_{\text{cut-in/rated/cut-out}}$, basis kepadatan $\rho$, dan sumber/tanggal dokumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap angka performa wajib menyatakan apakah berbasis daya bruto poros atau daya listrik neto terminal dan pada $\rho$ berapa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi antara angka pada teks laporan, tabel spesifikasi, serta tautan standar resmi yang dikutip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: entri valid menulis 'Turbin 2,5 MW, $D = 114\ \text{m}$, $z_{\text{hub}} = 80\ \text{m}$, $\rho_0 = 1{,}225\ \text{kg/m}^3$, *specific power* $244{,}9\ \text{W/m}^2$ (referensi proyek: Kementerian ESDM RI, 2018)'. Latihan: susun entri serupa untuk turbin acuan darat NREL 2024. (Sumber: [S-5] IEC 61400-12-1:2022).</p>
  <h4>Batas Cakupan</h4><p>Desain grafis brosur pemasaran dan tata letak cetak akhir di luar cakupan blueprint.</p>
  <h4>Keterkaitan</h4><p>Mengacu kembali pada tujuh sumber primer terverifikasi pada Daftar Sumber Primer.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka daya dan faktor kapasitas sebuah turbin tanpa mencantumkan basis kecepatan angin dan kepadatan udaranya.</p>
  </details>
  <details>
  <summary><h3>F. Penutup: pertanyaan terbuka riset angin tropis dan agenda belajar lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan merumuskan tantangan rekayasa terbuka bagi pengembangan PLTB di negara kepulauan tropis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyebutkan tiga topik riset lanjutan bernilai tinggi terkait angin tropis dan pulau terpencil.</p>
  <h4>Poin bahasan</h4><p>Pemodelan lapisan batas khatulistiwa ber-Coriolis kecil, erosi tepi depan hujan tropis intens, integrasi mikro-grid pulau kecil, dan daur ulang bilah lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensi pengembangan PLTB tropis menuntut adaptasi kurva desain terhadap turbulensi perbukitan dan kelembapan/korosi pesisir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertanyaan terbuka ini sebagai inspirasi topik tugas akhir, tesis, maupun kajian riset terapan teknik mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi hujan monsun lebat dengan kecepatan ujung $80\ \text{m/s}$ mempercepat keausan LEP; kajian lapisan pelindung tahan UV dan hujan tropis menjadi topik eksperimen yang relevan di Indonesia. Latihan: rancang satu hipotesis riset skala laboratorium untuk uji *winglet* atau gerigi bilah kecil. (Sumber: [S-1] Manwell dkk., 2024).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan hasil penelitian baru yang belum terpublikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali konteks geografis Bab 1B ke prospek pengembangan energi terbarukan di Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kurva empiris dan standar pemeliharaan angin subtropis langsung berlaku sempurna di iklim kepulauan tropis.</p>
  </details>
</details>

<h2>Daftar Sumber Primer &amp; Rujukan Utama</h2>
<ul>
  <li><strong>[S-1]</strong> Manwell, J. F., Branlard, E., McGowan, J. G., &amp; Ram, B. (2024). <em>Wind Energy Explained: On Land and Offshore</em> (3rd ed.). John Wiley &amp; Sons. ISBN-13: 978-1-119-36745-1. https://www.wiley.com/en-us/shop/general-energy/wind-energy-explained-on-land-and-offshore-3rd-edition-p-9781119367451</li>
  <li><strong>[S-2]</strong> Burton, T. L., Jenkins, N., Bossanyi, E., Sharpe, D., &amp; Graham, M. (2021). <em>Wind Energy Handbook</em> (3rd ed.). John Wiley &amp; Sons. ISBN-13: 978-1-119-45109-9. https://www.wiley.com/en-us/shop/general-energy/wind-energy-handbook-3rd-edition-p-9781119451099</li>
  <li><strong>[S-3]</strong> Hansen, M. O. L. (2015). <em>Aerodynamics of Wind Turbines</em> (3rd ed.). Routledge. ISBN-13: 978-1-138-77507-7. https://www.routledge.com/Aerodynamics-of-Wind-Turbines/Hansen/p/book/9781138775077</li>
  <li><strong>[S-4]</strong> International Electrotechnical Commission (IEC). (2019). <em>IEC 61400-1:2019 — Wind energy generation systems — Part 1: Design requirements</em> (Edition 4.0). ISBN: 978-2-8322-6571-0. https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec61400-1%7Bed4.0.RLV%7Den.pdf</li>
  <li><strong>[S-5]</strong> International Electrotechnical Commission (IEC). (2022). <em>IEC 61400-12-1:2022 — Wind energy generation systems — Part 12-1: Power performance measurements of electricity producing wind turbines</em> (Edition 3.0). https://webstore.iec.ch/en/publication/68499</li>
  <li><strong>[S-6]</strong> National Renewable Energy Laboratory (NREL). (2024). <em>Cost of Wind Energy Review: 2024 Edition</em>. U.S. Department of Energy. https://docs.nlr.gov/docs/fy25osti/91775.pdf</li>
  <li><strong>[S-7]</strong> Kementerian ESDM RI &amp; DJKN Kemenkeu RI. (2018–2021). Informasi Teknis PLTB Sidrap (30 × 2,5 MW = 75 MW, menara 80 m) dan PLTB Tolo Jeneponto (20 × 3,6 MW = 72 MW). https://www.esdm.go.id/id/media-center/arsip-berita/siap-beroperasi-pltb-sidrap-i-uji-coba-interkoneksi-ke-jaringan-pln</li>
</ul>
