<h1>Sifat Fluida: Viskositas, Rapat Massa, dan Reologi</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Konsep fluida dan klasifikasinya (cair/gas, Newtonian/non-Newtonian); rapat massa, berat jenis, gravitasi jenis; viskositas dinamik dan kinematik serta satuan (Pa·s, St, cP, cSt); ketergantungan viskositas terhadap suhu dan tekanan; model reologi empiris dasar dan perilaku bergantung waktu; pengukuran laboratorium viskositas; tegangan permukaan dan kapilaritas pengantar; tekanan uap dan pengantar kavitasi; modulus kompresibilitas (bulk modulus) dan cepat rambat bunyi; sifat campuran/suspensi; serta bilangan Reynolds sebagai petunjuk rezim. TIDAK membahas hidrostatika dan manometer penuh (milik Buku 02), tidak membahas kinematika dan persamaan kontinuitas (milik Buku 03), tidak membahas persamaan energi Bernoulli (milik Buku 04), tidak membahas persamaan momentum (milik Buku 05), tidak membahas teorema Buckingham Pi (milik Buku 06), tidak membahas termodinamika zat murni (milik rumpun Termodinamika Teknik), tidak membahas fluida tenaga hidrolik/pneumatik dan pemeliharaannya (milik rumpun Hidrolik, Pneumatik, dan Daya Fluida di Kontrol Mekatronika dan Robotika), dan tidak membahas reologi penuh polimer (di luar cakupan seri ini).</p>

<p><strong>Profil buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Mekanika Fluida | 19 bab, 100 subbab | Standar satuan SI dan ISO 3104:2023.</p>

<details>
<summary><h2>Bab 1: Definisi Fluida dan Hipotesis Kontinum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan respons mekanik fluida dari padatan elastis serta menetapkan syarat berlakunya pendekatan kontinum melalui bilangan Knudsen.</p>
  <details>
  <summary><h3>A. Respons fluida terhadap tegangan geser</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria fisis deformasi berkelanjutan sebagai ciri utama zat alir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan perilaku padatan elastis dan fluida saat memikul tegangan geser sekecil apa pun.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan deformasi statis padatan dengan laju regangan geser fluida; eksperimen dua pelat sejajar; kondisi batas tanpa selip awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan geser $\tau$ (Pa) adalah komponen gaya tangensial per satuan luas; sudut regangan $\gamma$ (rad) menyatakan pergeseran relatif lapisan zat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk padatan Hookean $\tau = G\gamma$ sehingga kesetimbangan tercapai pada sudut tertentu, sedangkan fluida memenuhi deformasi kontinu $\tau \propto d\gamma/dt$ selama gaya tangensial bekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok karet dengan $G = 2{,}0\ \text{MPa}$ yang diberi $\tau = 10\ \text{kPa}$ berhenti di $\gamma = 0{,}005\ \text{rad}$ ($0{,}29^\circ$); lapisan minyak SAE 30 pada tegangan sama terus bergeser. Latihan: hitung $\gamma$ elastis baja ($G = 79\ \text{GPa}$) pada $\tau = 10\ \text{kPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada definisi mekanis zat alir; persamaan gerak aliran tidak dibahas di sini dan diserahkan ke Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep dasar ini langsung mendasari pemisahan fase cair dan gas pada Bab 1B serta hukum viskositas Newton pada Bab 6A. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pasta kental seperti mentega dingin sebagai padatan murni hanya karena lambat mengalir, padahal laju deformasinya tak nol.</p>
  </details>
  <details>
  <summary><h3>B. Pembedaan fase cair, gas, dan uap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur antarmolekul dan pengisian ruang pada cairan dibandingkan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengelompokkan fluida kerja rekayasa berdasarkan kohesi antarmolekul dan kemampatannya.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak antarpartikel, permukaan bebas cairan, ekspansi gas mengisi wadah, serta perbedaan praktis gas ideal dari uap dekat titik jenuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan bebas adalah antarmuka cair–gas; kemampatan (kompresibilitas) menunjukkan perubahan volume relatif akibat kenaikan tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perubahan volume pada kenaikan tekanan 100 kPa: cairan tipikal berkontraksi di bawah 0,01%, sedangkan gas pada suhu tetap menyusut hampir setengahnya bila tekanan awal 1 atm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air dalam tangki terbuka $2\ \text{m}^3$ membentuk permukaan mendatar, sedangkan nitrogen terkompresi dalam tabung $50\ \text{L}$ selalu memenuhi seluruh ruang tabung. Latihan: identifikasi tiga fluida industri yang memerlukan perlakuan uap non-ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram fase $P\text{-}v\text{-}T$ lengkap dan tabel entalpi zat murni menjadi domain rumpun Termodinamika Teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar klasifikasi sifat termofisika sebelum memasuki kompresibilitas gas pada Bab 4A dan tekanan uap pada Bab 15A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan uap jenuh air di boiler dengan gas ideal udara kering saat menghitung rapat massa.</p>
  </details>
  <details>
  <summary><h3>C. Hipotesis kontinum dan skala panjang karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat agar sifat titik seperti rapat massa terdefinisi mulus secara makroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kelayakan pemodelan kontinum berdasarkan ukuran saluran dan lintasan bebas rata-rata molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Volume kendali mikroskopis $\delta V'$, fluktuasi statistik molekul, lintasan bebas rata-rata $\lambda$, dan rentang validitas kontinum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa lokal $\rho = \lim_{\delta V \to \delta V'} \delta m / \delta V$ ($\text{kg/m}^3$); $\delta V'$ harus jauh lebih besar dari jarak antarmolekul namun jauh lebih kecil dari skala alat $L$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bilangan Knudsen $\text{Kn} = \lambda / L$. Pendekatan kontinum dengan kondisi tanpa selip biasanya memadai bila $\text{Kn} < 0{,}01$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara pada $20^\circ\text{C}$ dan 1 atm memiliki $\lambda \approx 68\ \text{nm}$. Dalam pipa $D = 10\ \text{mm}$, $\text{Kn} = 6{,}8 \times 10^{-6}$ sehingga kontinum sah. Latihan: tentukan batas diameter saluran agar $\text{Kn} = 0{,}01$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran gas sangat renggang (free molecular flow) dengan $\text{Kn} > 10$ berada di luar cakupan buku mekanika fluida kontinum ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi definisi sifat titik rapat massa pada Bab 3A serta batas model kontinum pada Bab 19B. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil limit matematis $\delta V \to 0$ secara harfiah hingga volume lebih kecil dari satu molekul gas.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi batas tanpa selip di dinding padat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesamaan kecepatan molekul fluida dan permukaan padat akibat gaya adhesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan munculnya gradien kecepatan di dekat dinding serta implikasinya pada gesekan.</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi adhesi–kohesi pada antarmuka padat–fluida, pembentukan profil kecepatan, dan zona dekat dinding dalam aliran mikro.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi tanpa selip (no-slip): $\vec{V}_{\text{fluida}}|_{\text{dinding}} = \vec{V}_{\text{dinding}}$; bila dinding diam maka kecepatan tangensial nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio $\text{Kn}$: untuk aliran cair dan gas bertekanan atmosfer $\text{Kn} \ll 0{,}01$, gunakan $u(0)=0$. Pada rezim slip $0{,}01 < \text{Kn} < 0{,}1$, terapkan model selip Maxwell.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir di pipa baja berkarat maupun kaca halus pada $20^\circ\text{C}$ tetap berkecepatan nol di permukaan dinding dalam. Latihan: hitung panjang slip $L_s \approx \lambda$ bagi gas helium ($\lambda \approx 195\ \text{nm}$) pada celah $5\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail tebal lapisan batas hidrodinamik dan transisi turbulen tidak dihitung di bab ini; analisis tersebut dibahas pada Buku 09–10.</p>
  <h4>Keterkaitan</h4>
  <p>Kondisi batas ini menjadi syarat perlu untuk mendefinisikan gradien $du/dy$ pada eksperimen dua pelat Bab 6B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira permukaan kaca atau Teflon yang licin meniadakan gaya gesek dinding secara total pada skala pipa industri.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi umum sistem fluida teknik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ragam fluida internal, eksternal, tak mampat, mampat, kental, dan inviscid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih penyederhanaan model fluida yang sesuai berdasarkan jenis sistem rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria tak mampat berdasarkan bilangan Mach ($\text{Ma} < 0{,}3$), aliran internal lawan eksternal, dan perbedaan fluida nyata dari ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Mach $\text{Ma} = V / c$ (tak berdimensi), dengan $c$ cepat rambat bunyi dalam medium fluida ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) uji $\text{Kn}$ untuk kontinum; (2) uji $\text{Ma}$ untuk kemampatan; (3) periksa apakah viskositas mendominasi dekat dinding atau di seluruh penampang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara bertiup $40\ \text{m/s}$ pada $20^\circ\text{C}$ ($c \approx 343\ \text{m/s}$) menghasilkan $\text{Ma} = 0{,}117 < 0{,}3$, sehingga perubahan rapat massa kurang dari $1\%$ dan dapat diperlakukan tak mampat. Latihan: tentukan $\text{Ma}$ pada kecepatan $120\ \text{m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan persamaan energi untuk aliran berkecepatan supersonik dibahas pada rumpun Aliran Mampat, bukan pada buku sifat fluida ini.</p>
  <h4>Keterkaitan</h4>
  <p>Peta klasifikasi ini dirujuk kembali saat menentukan pemilihan fluida pada Bab 18A dan validasi model Bab 19A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua gas selalu mampat pada kecepatan rendah tanpa mengecek variasi rapat massa terhadap bilangan Mach.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Dimensi, Satuan SI, dan Homogenitas Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyeragamkan dimensi dasar M-L-T, konversi satuan teknik (SI, CGS, BG/EE), serta uji konsistensi persamaan sifat fluida.</p>
  <details>
  <summary><h3>A. Dimensi primer dan besaran turunan fluida</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan massa, panjang, waktu, dan suhu sebagai basis dimensi sistem sifat fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menuliskan dimensi primer bagi rapat massa, tekanan, viskositas dinamik, dan tegangan permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem MLT$\Theta$ dan FLT$\Theta$; satuan dasar SI (kg, m, s, K); satuan turunan newton, pascal, poise, dan stokes.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi: $[\rho] = ML^{-3}$, $[\tau] = [p] = ML^{-1}T^{-2}$, $[\mu] = ML^{-1}T^{-1}$, $[\nu] = L^2T^{-1}$, $[\sigma] = MT^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti tiap besaran dengan satuan SI dasar lalu sederhanakan eksponen. Misal $[\mu] = [\tau]/[du/dy] = (\text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2})/(\text{s}^{-1}) = \text{kg}/(\text{m}\cdot\text{s})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan kesetaraan $1\ \text{Pa}\cdot\text{s} = 1\ \text{kg}/(\text{m}\cdot\text{s})$ karena $1\ \text{Pa} = 1\ \text{N/m}^2 = 1\ \text{kg}/(\text{m}\cdot\text{s}^2)$. Latihan: uraikan dimensi modulus bulk $E_v$ dan bilangan Reynolds.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi teorema Buckingham Pi untuk mereduksi variabel eksperimen dibahas menyeluruh pada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi konsistensi satuan pada seluruh rumus Bab 3 sampai Bab 17. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara dimensi massa ($M$) dan gaya ($F = MLT^{-2}$) saat berpindah dari tabel SI ke tabel British Gravitational.</p>
  </details>
  <details>
  <summary><h3>B. Konversi satuan viskositas dan tekanan antar-sistem</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur konversi akurat antara SI, CGS (poise/stokes), dan satuan industri (cP, cSt, psi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengonversi data katalog oli, bahan bakar, dan gas tanpa salah faktor pangkat sepuluh.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor konversi eksak $1\ \text{P} = 0{,}1\ \text{Pa}\cdot\text{s}$, $1\ \text{cP} = 1\ \text{mPa}\cdot\text{s}$, $1\ \text{St} = 10^{-4}\ \text{m}^2/\text{s}$, $1\ \text{cSt} = 1\ \text{mm}^2/\text{s}$, dan $1\ \text{psi} = 6894{,}76\ \text{Pa}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan faktor pengali berdimensi satu (rasio satuan) agar tanda kurung eksponen luas atau waktu tidak terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: tulis nilai awal dikali rantai rasio konversi, coret satuan lama hingga hanya satuan target tersisa, lalu periksa besaran orde angkanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli dengan $\nu = 46\ \text{cSt}$ setara $46\ \text{mm}^2/\text{s} = 4{,}6 \times 10^{-5}\ \text{m}^2/\text{s}$. Jika $\rho = 870\ \text{kg/m}^3$, maka $\mu = \rho\nu = 0{,}04002\ \text{Pa}\cdot\text{s} = 40{,}02\ \text{cP}$. Latihan: ubah $12{,}5\ \text{lb}_f\cdot\text{s}/\text{ft}^2$ ke $\text{Pa}\cdot\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas standar pengujian laboratorium viskometer kapiler; prosedur uji dicakup Bab 12A.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung konversi langsung pada Bab 7C dan pembacaan tabel ISO 3104. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $1\ \text{cSt}$ sama dengan $10^{-3}\ \text{m}^2/\text{s}$ padahal $1\ \text{mm}^2 = 10^{-6}\ \text{m}^2$.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip homogenitas dimensi pada persamaan fisik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap suku penjumlahan atau perbandingan pada model fluida memiliki dimensi identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeteksi kesalahan aljabar atau satuan dalam korelasi empiris dan penurunan rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kesamaan dimensi kiri–kanan, konstanta empiris berdimensi pada korelasi suhu, dan suku penjumlah pada model Herschel–Bulkley.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan $A = B + C$ sah secara dimensi hanya bila $[A] = [B] = [C]$ dalam basis primer $M, L, T, \Theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan dimensi setiap simbol ke kedua ruas; bila konstanta numerik muncul di persamaan empiris seperti $K$ pada hukum pangkat $\tau = K\dot{\gamma}^n$, tentukan dimensi $[K] = ML^{-1}T^{n-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa persamaan tinggi kapiler $h = 2\sigma\cos\theta / (\rho g R)$: pembilang $[\sigma]=MT^{-2}$, penyebut $[\rho g R] = (ML^{-3})(LT^{-2})(L) = MT^{-2}L^{-1}$, sehingga $[h]=L$ (meter). Latihan: uji dimensi angka kapiler $\text{Ca} = \mu V / \sigma$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji dimensi tidak bisa memastikan kebenaran konstanta tak berdimensi seperti faktor $2$ atau $4$; verifikasi itu memerlukan eksperimen atau penurunan.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip ini digunakan saat memeriksa konsistensi persamaan empiris pada Bab 8B dan Bab 10A. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung suku $p + \rho V^2$ dengan $p$ dalam kPa dan $\rho V^2$ dalam Pa sehingga hasil meleset faktor 1000.</p>
  </details>
  <details>
  <summary><h3>D. Angka penting, toleransi pengukuran, dan pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian numerik agar laporan hasil hitung mencerminkan mutu instrumen pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan jumlah angka penting wajar dalam pelaporan rapat massa dan viskositas.</p>
  <h4>Poin bahasan</h4>
  <p>Ketelitian data NIST, perambatan ketidakpastian perkalian/pembagian, dan aturan pembulatan akhir perhitungan bertahap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian relatif produk $y = \rho \nu$ mengikuti $\delta y / y = \sqrt{(\delta\rho/\rho)^2 + (\delta\nu/\nu)^2}$ untuk galat acak independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan minimal 4–5 digit selama perhitungan antara, lalu bulatkan jawaban akhir mengikuti jumlah angka penting terkecil dari data masukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\rho = 850 \pm 2\ \text{kg/m}^3$ ($0{,}24\%$) dan $\nu = 32{,}0 \pm 0{,}5\ \text{mm}^2/\text{s}$ ($1{,}56\%$), maka $\mu = 27{,}2\ \text{mPa}\cdot\text{s}$ dengan ketidakpastian relatif $\sqrt{0{,}24^2 + 1{,}56^2} = 1{,}58\%$ atau $\pm 0{,}43\ \text{mPa}\cdot\text{s}$. Latihan: hitung ketidakpastian $\text{Re}$ bila galat $D$ sebesar $1\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis regresi dan propagasi galat statistik lanjutan diserahkan ke bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna untuk menafsirkan ketelitian data laboratorium pada Bab 12F dan audit data Bab 19A. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan viskositas dengan enam angka desimal dari bacaan stopwatch manual beresolusi $0{,}1\ \text{s}$.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan tabel termofisika standar NIST</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencarian rapat massa, viskositas, dan tegangan permukaan terhadap suhu serta tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengekstrak dan menginterpolasi data sifat air, udara, serta hidrokarbon secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi keadaan jenuh, interpolasi linear antar-titik suhu, pemilihan unit keluaran, serta tanda tekanan mutlak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear untuk sifat $y$ di suhu $T$ antara $(T_1, y_1)$ dan $(T_2, y_2)$: $y = y_1 + (y_2 - y_1)(T - T_1)/(T_2 - T_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih spesies dan satuan pada basis data NIST SRD 69, pastikan fase (cair atau uap) sesuai suhu–tekanan, lalu interpolasi jika $T$ berada di antara dua baris tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rapat massa air cair 1 atm pada $20^\circ\text{C}$ adalah $998{,}2\ \text{kg/m}^3$ dan pada $30^\circ\text{C}$ adalah $995{,}6\ \text{kg/m}^3$. Pada $25^\circ\text{C}$ interpolasi memberi $996{,}9\ \text{kg/m}^3$ (nilai tabel akurat $997{,}0\ \text{kg/m}^3$). Latihan: interpolasi $\mu$ air pada $27^\circ\text{C}$ dari $1{,}002\ \text{mPa}\cdot\text{s}$ ($20^\circ\text{C}$) dan $0{,}797\ \text{mPa}\cdot\text{s}$ ($30^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan persamaan keadaan Helmholtz secara mendalam; cukup pemanfaatan tabel referensi tervalidasi.</p>
  <h4>Keterkaitan</h4>
  <p>Data terverifikasi di sini menjadi input utama soal pada Bab 3, Bab 8, Bab 13, dan Bab 18. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca baris uap jenuh alih-alih cairan jenuh saat mencari viskositas air dingin di bawah titik didih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rapat Massa, Volume Jenis, Berat Jenis, dan Gravitasi Jenis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan sifat kelembaman dan bobot fluida serta pengaruh suhu dan kemurnian terhadap rapat massa cairan.</p>
  <details>
  <summary><h3>A. Rapat massa dan volume jenis fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerapatan massa terhadap kapasitas ruang pada fluida homogen maupun berubah terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung massa, volume, dan rapat massa cairan atau gas dari data penimbangan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\rho = m/V$, kebalikannya volume jenis $v = 1/\rho$, serta variasi rapat massa air terhadap anomali $4^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa $\rho$ ($\text{kg/m}^3$); volume jenis $v = V/m = 1/\rho$ ($\text{m}^3/\text{kg}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fluida homogen dalam tangki terukur, ukur massa bersih $m_{\text{bersih}} = m_{\text{isi}} - m_{\text{kosong}}$ lalu bagi dengan volume internal terkalibrasi $V$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: piknometer $25{,}00\ \text{mL}$ bermassa kosong $18{,}42\ \text{g}$ dan berisi oli $40{,}17\ \text{g}$. Massa oli $= 21{,}75\ \text{g}$, sehingga $\rho = 0{,}02175 / (25{,}00 \times 10^{-6}) = 870\ \text{kg/m}^3$ dan $v = 1{,}149 \times 10^{-3}\ \text{m}^3/\text{kg}$. Latihan: hitung massa solar ($\rho = 835\ \text{kg/m}^3$) dalam drum $200\ \text{L}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi rapat massa yang membentuk variasi tekanan hidrostatik ke kedalaman diulas pada Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Besaran $\rho$ menjadi kunci perhitungan viskositas dinamik dari viskositas kinematik pada Bab 7B dan gaya apung pada Buku 02. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan volume nominal wadah tanpa memperhitungkan ekspansi termal kaca piknometer saat suhu uji menyimpang dari $20^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Berat jenis dan kaitannya dengan percepatan gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat intrinsik massa per volume dari sifat bobot per volume yang bergantung lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung berat jenis cairan dan gas untuk keperluan perancangan beban struktural tangki.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $\gamma = \rho g$, satuan $\text{N/m}^3$, serta perubahan kecil $g$ terhadap ketinggian dan lintang bumi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berat jenis $\gamma = \rho g$ ($\text{N/m}^3$), dengan percepatan gravitasi standar $g = 9{,}80665\ \text{m/s}^2$ (sering dibulatkan $9{,}81\ \text{m/s}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan rapat massa aktual dengan nilai $g$ setempat. Pada ketinggian di permukaan bumi, variasi $g$ umumnya di bawah $0{,}3\%$, namun pada sistem dirgantara wajib dikoreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air pada $20^\circ\text{C}$ ($\rho = 998{,}2\ \text{kg/m}^3$) memiliki $\gamma = 998{,}2 \times 9{,}81 = 9.792\ \text{N/m}^3$ atau $9{,}79\ \text{kN/m}^3$. Latihan: hitung berat total air raksa ($\rho = 13.546\ \text{kg/m}^3$) bervolume $0{,}5\ \text{L}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan gaya hidrostatik total pada pintu air dan dinding bendungan dikerjakan di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca membedakan lambang $\gamma$ untuk berat jenis di bab ini dari laju regangan geser $\dot{\gamma}$ di Bab 6. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis berat jenis dengan satuan $\text{kg/m}^3$ sehingga tercampur dengan rapat massa saat menghitung tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Gravitasi jenis dan skala API industri minyak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan besaran tak berdimensi pembanding cairan terhadap air referensi pada suhu tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengonversi gravitasi jenis ($\text{SG}$) dan derajat API menjadi rapat massa SI.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\text{SG} = \rho / \rho_{\text{air},4^\circ\text{C}}$, standar acuan $60^\circ\text{F}$ industri migas, serta skala $\text{API}$ untuk minyak mentah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gravitasi jenis $\text{SG} = \rho / 1000\ \text{kg/m}^3$ (acuan $4^\circ\text{C}$); $\text{API} = (141{,}5 / \text{SG}_{60^\circ\text{F}}) - 131{,}5$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperoleh rapat massa dari derajat API: $\text{SG}_{60^\circ\text{F}} = 141{,}5 / (\text{API} + 131{,}5)$, lalu kalikan dengan $\rho_{\text{air},60^\circ\text{F}} \approx 999{,}0\ \text{kg/m}^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak ringan bernilai $35^\circ\text{API}$ memiliki $\text{SG}_{60^\circ\text{F}} = 141{,}5 / 166{,}5 = 0{,}8498$, sehingga $\rho \approx 849{,}0\ \text{kg/m}^3$. Latihan: tentukan derajat API dari bahan bakar dengan $\text{SG}_{60^\circ\text{F}} = 0{,}920$.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi suhu volume standar API MPMS Bab 11 tidak dirinci penuh; pembaca diarahkan ke dokumentasi kilang resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam konversi viskositas minyak bumi pada Bab 7C dan audit fluida industri Bab 18A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $\text{SG} = \rho / 1000$ untuk gas; untuk gas rujukan lazimnya adalah udara standar, bukan air cair.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi termal cairan dan koefisien beta</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan rapat massa cairan saat suhu operasional naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung perubahan rapat massa dan penambahan volume tangki tertutup akibat pemanasan.</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien ekspansi volume $\beta$, pendekatan linear untuk $\Delta T$ kecil, serta risiko lonjakan tekanan pada pipa terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ekspansi volume $\beta = -\frac{1}{\rho}\left(\frac{\partial \rho}{\partial T}\right)_p$ ($\text{K}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rentang suhu moderat: $\rho_2 \approx \rho_1 [1 - \beta (T_2 - T_1)]$ dan $\Delta V / V_1 \approx \beta \Delta T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air pada $20^\circ\text{C}$ memiliki $\beta \approx 2{,}07 \times 10^{-4}\ \text{K}^{-1}$. Bila dipanaskan menjadi $40^\circ\text{C}$ ($\Delta T = 20\ \text{K}$), taksiran rapat massa menjadi $998{,}2[1 - 0{,}00414] = 994{,}1\ \text{kg/m}^3$ (tabel akurat $992{,}2\ \text{kg/m}^3$ karena $\beta$ membesar seiring suhu). Latihan: hitung muai volume oli ($\beta = 7 \times 10^{-4}\ \text{K}^{-1}$) dalam drum $200\ \text{L}$ untuk $\Delta T = 30\ \text{K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Arus konveksi alamiah akibat gradien rapat massa dibahas pada rumpun Perpindahan Kalor, bukan di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan modulus bulk pada Bab 5B saat menilai kenaikan tekanan termal dalam wadah kaku. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan $\beta$ air konstan dari $0^\circ\text{C}$ hingga $100^\circ\text{C}$, padahal dekat $4^\circ\text{C}$ nilai $\beta$ mendekati nol bahkan negatif.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran rapat massa: hidrometer dan osilasi tabung-U</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja dua instrumen rapat massa utama di laboratorium dan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih metode ukur rapat massa sesuai ketelitian dan volume sampel yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan apung hidrometer, resonansi tabung-U digital, koreksi meniskus, dan kontrol suhu penangas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabung-U berosilasi, periode getar $\tau_{\text{osc}}$ memenuhi $\rho = A\tau_{\text{osc}}^2 - B$ dengan $A, B$ konstanta kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk hidrometer: baca pada garis permukaan datar cairan (bukan puncak meniskus) setelah suhu stabil $\pm 0{,}5^\circ\text{C}$. Untuk tabung-U: verifikasi terlebih dahulu memakai udara kering dan air ultramurni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alat tabung-U terkalibrasi menunjukkan periode $2{,}50\ \text{ms}$ dengan $A = 2{,}0 \times 10^8\ \text{kg}/(\text{m}^3\cdot\text{s}^2)$ dan $B = 380\ \text{kg/m}^3$, memberi $\rho = 2{,}0 \times 10^8 (6{,}25 \times 10^{-6}) - 380 = 870\ \text{kg/m}^3$. Latihan: jelaskan efek gelembung udara mikro terhadap hasil bacaan tabung-U.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi meteorologi primer nasional serta sertifikasi ISO/IEC 17025 berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur penentuan viskositas kinematik menjadi dinamik berdasarkan ISO 3104 pada Bab 12A. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sampel sangat kental berisi gelembung udara ke tabung-U sehingga pembacaan rapat massa tampak terlalu rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kompresibilitas Gas Ideal, Hukum Keadaan, dan Faktor Kompresibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan rapat massa gas pada berbagai tekanan dan suhu serta koreksi penyimpangan perilaku gas nyata melalui faktor Z.</p>
  <details>
  <summary><h3>A. Persamaan keadaan gas ideal dalam bentuk spesifik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tekanan mutlak, rapat massa, dan suhu mutlak gas dengan konstanta spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rapat massa udara, nitrogen, dan gas alam bertekanan rendah hingga menengah.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk $p = \rho R T$, konstanta gas universal $R_u = 8{,}31446\ \text{J/(mol}\cdot\text{K)}$, dan $R = R_u / M$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan mutlak $p$ (Pa), suhu mutlak $T$ (K), massa molar $M$ (kg/mol), konstanta gas spesifik $R$ ($\text{J/(kg}\cdot\text{K)}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversi suhu dari $^\circ\text{C}$ ke K ($+273{,}15$) dan tekanan gauge ke mutlak ($+p_{\text{atm}}$) sebelum substitusi $\rho = p/(RT)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara ($R = 287{,}05\ \text{J/(kg}\cdot\text{K)}$) pada $20^\circ\text{C}$ ($293{,}15\ \text{K}$) dan $101{,}325\ \text{kPa}$ memiliki $\rho = 101.325 / (287{,}05 \times 293{,}15) = 1,204\ \text{kg/m}^3$. Latihan: hitung $\rho$ udara pada $600\ \text{kPa}$ gauge dan $40^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan mekanika statistik teori kinetik gas berada di luar ruang lingkup teknik mesin terapan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung rapat massa udara pada contoh Reynolds gas di Bab 16C. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu dalam $^\circ\text{C}$ atau tekanan gauge langsung ke persamaan $\rho = p/(RT)$.</p>
  </details>
  <details>
  <summary><h3>B. Massa molar efektif campuran gas kering</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rapat massa campuran multi-komponen seperti udara dan biogas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan massa molar dan konstanta spesifik campuran gas dari fraksi mol.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Dalton tekanan parsial, massa molar rata-rata berbobot fraksi mol, serta beda fraksi mol dan fraksi massa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi mol $y_i = n_i / n_{\text{tot}}$; $M_{\text{camp}} = \sum y_i M_i$; $R_{\text{camp}} = R_u / M_{\text{camp}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M_{\text{camp}}$ dari komposisi volumetrik/mol, cari $R_{\text{camp}}$, lalu gunakan persamaan gas ideal untuk rapat massa total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biogas $60\%$ mol $\text{CH}_4$ ($16{,}04\ \text{g/mol}$) dan $40\%$ mol $\text{CO}_2$ ($44{,}01\ \text{g/mol}$) memberi $M = 0{,}6(16{,}04)+0{,}4(44{,}01)=27{,}23\ \text{g/mol}$ dan $R = 305{,}3\ \text{J/(kg}\cdot\text{K)}$. Pada $300\ \text{K}$, $101{,}3\ \text{kPa}$, $\rho = 1{,}106\ \text{kg/m}^3$. Latihan: hitung $M$ udara kering dari $78\%\ \text{N}_2$, $21\%\ \text{O}_2$, $1\%\ \text{Ar}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi pembakaran dan keseimbangan kimia campuran gas tidak dibahas; lihat rumpun Motor Bakar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan sifat udara lembap pada Subbab 4C serta campuran fluida umum pada Bab 17A. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fraksi massa langsung sebagai koefisien dalam penjumlahan $M_{\text{camp}} = \sum w_i M_i$ yang seharusnya memakai fraksi mol.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kelembapan terhadap rapat massa udara</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa udara lembap lebih ringan daripada udara kering pada suhu dan tekanan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rapat massa udara atmosfer berdasarkan kelembapan relatif yang terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan uap air parsial, perbandingan massa molar uap air ($18{,}015\ \text{g/mol}$) terhadap udara kering ($28{,}965\ \text{g/mol}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa udara lembap $\rho = \frac{p_d}{R_d T} + \frac{p_v}{R_v T}$, dengan $p_v = \phi p_{\text{sat}}(T)$, $p_d = p - p_v$, $R_v = 461{,}5\ \text{J/(kg}\cdot\text{K)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari tekanan jenuh air $p_{\text{sat}}$ pada suhu $T$, kalikan kelembapan relatif $\phi$ untuk memperoleh $p_v$, lalu jumlahkan kontribusi udara kering dan uap air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $30^\circ\text{C}$ ($303{,}15\ \text{K}$), $101{,}325\ \text{kPa}$, $p_{\text{sat}} = 4{,}247\ \text{kPa}$, jika $\phi = 80\%$ maka $p_v = 3{,}398\ \text{kPa}$ dan $p_d = 97{,}927\ \text{kPa}$. Didapat $\rho = 1{,}125 + 0{,}024 = 1{,}149\ \text{kg/m}^3$ (lebih ringan dari udara kering $1{,}164\ \text{kg/m}^3$). Latihan: hitung pada $\phi = 100\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses psikrometrik lengkap dan beban laten pengkondisian udara dibahas di rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan konsep tekanan uap air dengan definisi tekanan jenuh di Bab 15A. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka udara lembap terasa berat sehingga rapat massanya pasti lebih besar dari udara kering.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpangan gas nyata dan faktor kompresibilitas Z</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan batas berlakunya gas ideal pada tekanan tinggi atau suhu mendekati kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung koreksi rapat massa gas nyata memakai tekanan dan suhu tereduksi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $Z = p / (\rho R T)$, koordinat tereduksi $p_R = p/p_c$ dan $T_R = T/T_c$, serta pembacaan diagram Nelson–Obert umum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kompresibilitas $Z$ (tak berdimensi); $Z=1$ berarti perilaku ideal, $Z<1$ dominasi gaya tarik antarmolekul, $Z>1$ dominasi efek volume molekul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_R$ dan $p_R$ memakai data kritis NIST, baca $Z$ dari grafik kompresibilitas atau tabel, lalu hitung $\rho = p/(Z R T)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: metana ($T_c = 190{,}6\ \text{K}$, $p_c = 4{,}60\ \text{MPa}$) pada $300\ \text{K}$ ($T_R = 1{,}57$) dan $10\ \text{MPa}$ ($p_R = 2{,}17$) memiliki $Z \approx 0{,}87$. Rapat massa aktual $74{,}1\ \text{kg/m}^3$, sekitar $15\%$ lebih besar dari prediksi ideal $64{,}4\ \text{kg/m}^3$. Latihan: tafsirkan kondisi ketika $T_R > 2{,}0$ dan $p_R < 0{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan keadaan kubik seperti Peng–Robinson atau SRK lengkap menjadi bagian Termodinamika Teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas validitas hukum gas ideal yang dirangkum kembali dalam matriks model Bab 19B. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor $Z$ saat mendesain tangki penyimpanan gas alam terkompresi (CNG) bertekanan 20 MPa.</p>
  </details>
  <details>
  <summary><h3>E. Proses isotermal dan isentropik untuk perubahan rapat massa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa sensitif rapat massa gas terhadap tekanan pada kondisi lambat vs cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi rasio rapat massa gas dalam kompresi isothermal maupun adiabatik reversibel.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum politropik $p/\rho^n = \text{konstan}$, nilai $n=1$ (isotermal), $n=k=c_p/c_v$ (isentropik), serta beda nilai $k$ gas monoatomik/diatomik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio rapat massa $\rho_2/\rho_1 = (p_2/p_1)^{1/n}$; untuk udara $k \approx 1{,}40$, untuk helium $k \approx 1{,}67$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah perpindahan panas sempat menyamakan suhu (isotermal) atau proses berlangsung sangat cepat tanpa panas (isentropik), lalu terapkan eksponen $1/n$ yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara ditekan dari 1 bar ke 2 bar. Secara isotermal $\rho_2/\rho_1 = 2{,}00$, sedangkan secara isentropik $\rho_2/\rho_1 = 2^{1/1,4} = 1{,}641$ karena suhu naik sehingga menahan pemampatan. Latihan: hitung rasio rapat massa argon ($k = 1{,}67$) pada kompresi isentropik 4 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis efisiensi kompresor dan kerja siklus tidak dicakup di sini; merujuk rumpun Pembangkit Daya/Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil perbandingan $n=1$ dan $n=k$ dipakai langsung saat menurunkan modulus bulk gas pada Bab 5A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k = 1{,}4$ untuk gas alam atau uap air panas yang kapasitas panasnya sangat berbeda dari udara diatomik.</p>
  </details>
  <details>
  <summary><h3>F. Estimasi cepat rapat massa gas dengan hukum skala</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan teknik taksiran praktis perubahan $\rho$ gas terhadap ketinggian atau tekanan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melakukan pemeriksaan kewajaran numerik rapat massa gas sebelum perhitungan perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <p>Skala tekanan–suhu relatif dari kondisi referensi STP/NTP, serta perbedaan definisi kondisi standar industri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gas sama dalam rezim ideal: $\rho_2 = \rho_1 (p_2/p_1)(T_1/T_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih data referensi terverifikasi (misal $20^\circ\text{C}$, $101{,}3\ \text{kPa}$), pastikan kedua tekanan absolut dan kedua suhu Kelvin, lalu kalikan rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara di dataran tinggi bertekanan $85\ \text{kPa}$ dan bersuhu $10^\circ\text{C}$ ($283{,}15\ \text{K}$) memiliki $\rho = 1{,}204 \times (85/101{,}325) \times (293{,}15/283{,}15) = 1{,}046\ \text{kg/m}^3$. Latihan: taksir $\rho$ nitrogen bila suhu naik dari $20^\circ\text{C}$ ke $100^\circ\text{C}$ pada tekanan tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Model atmosfer standar ICAO penuh hingga stratosfer dibahas pada konteks aeronautika di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk verifikasi cepat perhitungan studi kasus sistem udara tekan pada Bab 18B. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kondisi 'standar' selalu $0^\circ\text{C}$ padahal standar ISO 13443/NTP industri sering memakai $15^\circ\text{C}$ atau $20^\circ\text{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Modulus Bulk, Kompresibilitas Isothermal, dan Cepat Rambat Bunyi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekakuan fluida terhadap tekanan, perbedaan drastis antara cairan dan gas, serta kaitannya dengan propagasi gelombang akustik.</p>
  <details>
  <summary><h3>A. Definisi modulus bulk elastisitas dan kompresibilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi besar tekanan yang diperlukan untuk mengecilkan volume fluida sebesar fraksi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung perubahan volume cairan dan gas dari nilai modulus bulk $E_v$.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk diferensial $E_v = -V (\partial p/\partial V) = \rho (\partial p/\partial \rho)$ dan kebalikannya $\kappa = 1/E_v$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus bulk $E_v$ (Pa atau GPa); kompresibilitas $\kappa = 1/E_v$ ($\text{Pa}^{-1}$). Tanda negatif memastikan $E_v > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perubahan tekanan berhingga kecil, pakai aproksimasi $\Delta V / V \approx -\Delta p / E_v$ atau $\Delta \rho / \rho \approx \Delta p / E_v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air cair ($E_v \approx 2{,}18\ \text{GPa}$ pada $20^\circ\text{C}$) yang ditekan $\Delta p = 10\ \text{MPa}$ hanya menyusut $\Delta V/V = -10/2180 = -0{,}459\%$. Untuk gas ideal isotermal $E_{v,T} = p$, sedangkan isentropik $E_{v,s} = k p$. Latihan: hitung penurunan volume $1\ \text{m}^3$ minyak ($E_v = 1{,}5\ \text{GPa}$) pada $\Delta p = 20\ \text{MPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika katup penutup cepat (water hammer) secara penuh; itu termasuk kajian aliran transien pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kekakuan volume dengan efek udara terperangkap pada Subbab 5C dan cepat rambat bunyi pada Subbab 5D. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap modulus bulk air tak terhingga sehingga mengabaikan kenaikan tekanan ketika bejana kaku dipanaskan atau ditekan puluhan MPa.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh suhu dan tekanan pada modulus bulk cairan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan tren perubahan kekakuan air dan hidrokarbon akibat pemanasan serta beban tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kapan nilai $E_v$ konstan dari tabel tidak lagi cukup akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan $E_v$ seiring tekanan (jarak antarmolekul menyempit), penurunan $E_v$ saat cairan mendekati titik didih, dan puncak $E_v$ air dekat $50^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan pendekatan linear terhadap tekanan $E_v(p) \approx E_{v0} + B p$, dengan $B$ sekitar 5–10 bagi cairan organik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai $E_v$ sesuai suhu operasi aktual dari basis data NIST atau katalog pabrikan fluida kerja sebelum menghitung lonjakan tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air memiliki $E_v \approx 2{,}0\ \text{GPa}$ pada $0^\circ\text{C}$, memuncak dekat $2{,}3\ \text{GPa}$ pada $50^\circ\text{C}$, lalu turun menuju $2{,}1\ \text{GPa}$ pada $90^\circ\text{C}$. Latihan: bandingkan persen kontraksi oli pada $25^\circ\text{C}$ vs $80^\circ\text{C}$ bila $E_v$ turun dari $1{,}6\ \text{GPa}$ ke $1{,}1\ \text{GPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Data pengujian ultrasonik presisi tinggi di atas $100\ \text{MPa}$ berada di luar lingkup buku dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan ekspansi termal cairan dari Bab 3D untuk memprediksi tekanan terjebak dalam ruang tertutup. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $E_v$ suhu ruang untuk menghitung respons fluida panas di sirkuit pelumasan bersuhu $100^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan drastis modulus bulk akibat udara terlarut/terperangkap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana gelembung gas $1\%$ saja menjatuhkan kekakuan efektif cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung modulus bulk efektif campuran cair–gas homogen.</p>
  <h4>Poin bahasan</h4>
  <p>Model seri kompresibilitas Isothermal untuk gelembung gas bebas dan cairan pembawa, serta implikasi respons lambat sistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus efektif $E_{v,\text{ef}} = \left[\frac{1 - \alpha}{E_{v,l}} + \frac{\alpha}{E_{v,g}}\right]^{-1}$, dengan $\alpha$ fraksi volume gas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $\alpha$, $E_{v,l}$ cairan, dan $E_{v,g} = p$ (atau $kp$) gas pada tekanan lokal. Perhatikan bagaimana suku gas mendominasi bila $\alpha \ge 0{,}001$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak ($E_{v,l} = 1{,}5\ \text{GPa}$) berisi $\alpha = 1\%$ gelembung udara pada tekanan $1\ \text{MPa}$ ($E_{v,g} = 1\ \text{MPa}$) menghasilkan $E_{v,\text{ef}} = [(0{,}99/1500) + (0{,}01/1)]^{-1} = 93{,}8\ \text{MPa}$ — turun lebih dari 15 kali lipat! Latihan: hitung $E_{v,\text{ef}}$ pada tekanan $10\ \text{MPa}$ untuk $\alpha = 1\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pemeliharaan fluida daya hidrolik dan penghilangan udara (bleeding) dibahas di rumpun Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung konseptual bagi sifat suspensi dan emulsi multifasa pada Bab 17B. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengurangan gelembung udara tidak penting selama persentasenya di bawah $2\%$ volume.</p>
  </details>
  <details>
  <summary><h3>D. Cepat rambat bunyi dalam fluida</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kecepatan propagasi gangguan tekanan lemah langsung dari modulus bulk dan rapat massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung cepat rambat bunyi $c$ di air, udara, maupun gas lainnya.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Laplace–Newton $c = \sqrt{E_{v,s}/\rho}$, bentuk gas ideal $c = \sqrt{kRT}$, serta perbedaan besar $c$ pada cairan vs gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cepat rambat bunyi $c$ ($\text{m/s}$); konstanta adiabatik $k = c_p / c_v$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gas ideal hitung $c = \sqrt{kRT}$ memakai $T$ dalam Kelvin. Untuk cairan gunakan $c = \sqrt{E_v/\rho}$ dari data NIST.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara pada $20^\circ\text{C}$ ($k=1{,}40$, $R=287{,}05$) memiliki $c = \sqrt{1{,}40 \times 287{,}05 \times 293{,}15} = 343{,}2\ \text{m/s}$. Air pada $20^\circ\text{C}$ ($E_v = 2{,}18\ \text{GPa}$, $\rho = 998{,}2$) memberi $c = 1.478\ \text{m/s}$. Latihan: hitung $c$ gas helium ($k=1{,}67$, $R=2077$) pada $25^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Gelombang kejut (shock wave) beramplitudo besar dengan perubahan entropi tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan nilai $c$ yang dibutuhkan untuk memeriksa kriteria tak mampat $\text{Ma} < 0{,}3$ dari Bab 1E. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus isotermal $c = \sqrt{RT}$ (kesalahan Newton awal) yang menghasilkan nilai terlalu rendah sekitar $15\%$ untuk udara.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pendekatan tak mampat untuk aliran teknik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ambang bilangan Mach untuk menentukan kapan perubahan rapat massa dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan kelayakan asumsi $\rho$ konstan dalam desain saluran dan peralatan termal.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan stagnasi isentropik $\Delta\rho/\rho \approx \frac{1}{2}\text{Ma}^2$, batas $\text{Ma} \le 0{,}3$, dan pengecualian pada jatuh tekanan besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan fraksional rapat massa pada stagnasi gas $\approx \frac{1}{2}\text{Ma}^2$ untuk $\text{Ma}$ kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V$ maksimum saluran, bagi dengan $c$ lokal untuk memperoleh $\text{Ma}$. Jika $\text{Ma} < 0{,}3$ dan $\Delta p / p_{\text{abs}} < 0{,}05$, asumsi tak mampat biasanya memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran udara di saluran ventilasi berkecepatan $20\ \text{m/s}$ memberi $\text{Ma} = 20/343 = 0{,}058$ sehingga $\Delta\rho/\rho \approx 0{,}17\%$. Latihan: hitung kecepatan batas udara pada $60^\circ\text{C}$ agar tepat di ambang $\text{Ma} = 0{,}30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kompresibilitas untuk pipa gas panjang bertekanan turun ekstrem bukan cakupan buku sifat fluida ini.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum batas fisik sebelum beralih dari sifat keseimbangan ke sifat transpor (viskositas) di Bab 6. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gas berkecepatan rendah di pipa sangat panjang tetap tak mampat meskipun tekanan turun dari $10\ \text{bar}$ ke $2\ \text{bar}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tegangan Geser, Laju Regangan Geser, dan Hukum Viskositas Newton</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme gesekan internal fluida melalui geometri aliran geser sederhana Couette serta koefisien viskositas dinamik.</p>
  <details>
  <summary><h3>A. Aliran geser sederhana antara dua pelat sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan profil kecepatan linear dan gaya tarik tangensial pada celah tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung gaya geser dan daya gesekan pada pelat bergerak sejajar permukaan diam.</p>
  <h4>Poin bahasan</h4>
  <p>Geometri Couette jarak celah $h$, kecepatan pelat atas $U$, kondisi tanpa selip, serta gradien kecepatan konstan $du/dy = U/h$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju regangan geser $\dot{\gamma} = du/dy$ ($\text{s}^{-1}$); gaya geser $F = \tau A$ (N); daya $P = F U$ (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan aliran tunak, laminar, dan bebas gradien tekanan agar profil linear berlaku; lalu hitung $F = \mu A (U/h)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat $0{,}5\ \text{m}^2$ ditarik pada $U = 2{,}0\ \text{m/s}$ di atas celah oli $h = 1{,}0\ \text{mm}$ ($\mu = 0{,}080\ \text{Pa}\cdot\text{s}$). Didapat $\dot{\gamma} = 2.000\ \text{s}^{-1}$, $\tau = 160\ \text{Pa}$, $F = 80\ \text{N}$, dan $P = 160\ \text{W}$. Latihan: hitung gaya bila celah dipersempit menjadi $0{,}4\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek tepi pelat dan pemanasan viskos (viscous heating) pada kecepatan sangat tinggi diulas secara ringkas di Bab 6E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi penurunan rumus torsi silinder konsentris pada Subbab 6D. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konversi celah dari milimeter ke meter sehingga gaya geser meleset seribu kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Hukum viskositas Newton dan makna fisik mu</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hubungan linear antara tegangan geser dan laju regangan geser bagi fluida Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa $\mu$ merupakan sifat material bukan sifat aliran bagi fluida Newtonian.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta proporsionalitas $\mu$, interpretasi molekuler transfer momentum, contoh fluida Newtonian (air, udara, oli dasar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Newton: $\tau = \mu \frac{du}{dy} = \mu \dot{\gamma}$, dengan $\mu$ viskositas dinamik ($\text{Pa}\cdot\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan grafik $\tau$ terhadap $\dot{\gamma}$: untuk fluida Newtonian kurva berupa garis lurus melewati titik asal dengan kemiringan konstan $\mu$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air pada $20^\circ\text{C}$ memiliki $\mu = 1{,}002 \times 10^{-3}\ \text{Pa}\cdot\text{s}$, sementara udara pada $20^\circ\text{C}$ hanya $1{,}825 \times 10^{-5}\ \text{Pa}\cdot\text{s}$ (sekitar 55 kali lebih kecil). Latihan: hitung $\tau$ udara pada $\dot{\gamma} = 500\ \text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fluida dengan kemiringan kurva berubah terhadap $\dot{\gamma}$ dibahas pada Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai $\mu$ yang diperoleh di sini akan dipadukan dengan $\rho$ menjadi viskositas kinematik pada Bab 7A. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa fluida yang lebih rapat selalu lebih kental, padahal air raksa lebih rapat daripada gliserin namun jauh lebih encer.</p>
  </details>
  <details>
  <summary><h3>C. Gradien kecepatan non-linear dan tegangan geser lokal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Newton pada profil kecepatan melengkung seperti aliran laminar dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung tegangan geser dinding dari persamaan profil kecepatan $u(y)$ atau $u(r)$.</p>
  <h4>Poin bahasan</h4>
  <p>Turunan pertama profil parabolik terhadap jarak normal dinding, tanda negatif tegangan pada koordinat radial $r$, serta nilai nol di sumbu simetri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk koordinat radial pipa: $\tau_{rz} = -\mu \frac{du}{dr}$; pada dinding $r = R$ nilai $|\tau_w|$ mencapai maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $u(y)$ terhadap $y$, evaluasi pada titik yang diminta (biasanya $y=0$ atau $r=R$), lalu kalikan dengan $\mu$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: profil laminar $u(r) = u_{\max}(1 - r^2/R^2)$ dengan $u_{\max} = 0{,}6\ \text{m/s}$, $R = 0{,}02\ \text{m}$, $\mu = 0{,}001\ \text{Pa}\cdot\text{s}$. Turunan $du/dr = -2 u_{\max} r / R^2$, sehingga di dinding $\tau_w = 2(0{,}001)(0{,}6)/0{,}02 = 0{,}060\ \text{Pa}$. Latihan: hitung $\tau$ di $r = R/2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan profil kecepatan pipa Poiseuille dari persamaan Navier–Stokes dikerjakan mendalam pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat lokal $\mu$ dengan distribusi tegangan geser yang terukur pada reometer Bab 12. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti turunan $du/dy$ di dinding dengan kecepatan rata-rata dibagi jari-jari pipa ($V/R$).</p>
  </details>
  <details>
  <summary><h3>D. Torsi dan daya pada bantalan silinder konsentris</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model celah tipis untuk menghitung hambatan rotasi pada poros dan viskometer Couette.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung torsi geser serta disipasi daya pada poros berputar di dalam selubung berpelumas.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi celah sempit $h \ll R$, kecepatan tangensial $U = \omega R$, torsi $T = F R$, dan hubungan daya $P = T\omega$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi $T = \mu \frac{2\pi R^3 L \omega}{h}$ (N·m); daya $P = T\omega = \mu \frac{2\pi R^3 L \omega^2}{h}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi putaran dari rpm ke rad/s ($\omega = 2\pi N / 60$), pastikan celah radial $h = R_{\text{luar}} - R_{\text{dalam}}$ dalam meter, lalu hitung $T$ dan $P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros $R = 0{,}04\ \text{m}$, panjang $L = 0{,}10\ \text{m}$, celah $h = 0{,}0002\ \text{m}$, oli $\mu = 0{,}05\ \text{Pa}\cdot\text{s}$, putaran $1200\ \text{rpm}$ ($\omega = 125{,}66\ \text{rad/s}$). Didapat $T = 0{,}632\ \text{N}\cdot\text{m}$ dan $P = 79{,}4\ \text{W}$. Latihan: hitung torsi bila suhu naik sehingga $\mu$ menjadi separuhnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain bantalan luncur hidrodinamik eksentrik penuh menjadi cakupan Elemen Mesin / Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Rumus torsi yang sama menjadi prinsip kerja dasar viskometer rotasional pada Bab 12B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai diameter penuh $D$ di tempat jari-jari $R$ atau lupa membagi celah diametral dengan dua untuk mendapatkan celah radial.</p>
  </details>
  <details>
  <summary><h3>E. Disipasi panas geser pada lapisan pelumas tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konversi energi mekanik gesekan fluida menjadi kenaikan suhu internal celah pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menaksir laju pemanasan adiabatik maksimum lapisan oli akibat laju geser tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Laju disipasi viskos per satuan volume $\Phi = \mu \dot{\gamma}^2$, kesetimbangan energi adiabatik sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya disipasi volumetrik $\Phi = \tau \dot{\gamma} = \mu \dot{\gamma}^2$ ($\text{W/m}^3$); laju naik suhu $dT/dt = \Phi / (\rho c_p)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\dot{\gamma}$ celah, kuadratkan dan kalikan $\mu$ untuk memperoleh $\Phi$, lalu bagi dengan $\rho c_p$ guna menaksir kenaikan suhu per detik tanpa pendinginan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada contoh bantalan Bab 6D ($P = 79{,}4\ \text{W}$), volume oli dalam celah $V = 2\pi(0{,}04)(0{,}10)(0{,}0002) = 5{,}03 \times 10^{-6}\ \text{m}^3$. Dengan $\rho = 870\ \text{kg/m}^3$, $c_p = 2000\ \text{J/(kg}\cdot\text{K)}$, laju naik suhu adiabatik awal mencapai $79{,}4 / (5{,}03 \times 10^{-6} \times 870 \times 2000) = 9{,}07\ \text{K/s}$. Latihan: hitung $\Phi$ jika $\dot{\gamma}$ digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi distribusi suhu konduksi–konveksi lengkap dalam celah masuk wilayah Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Memperingatkan pembaca mengapa kontrol suhu penangas sangat krusial saat pengujian viskositas pada Bab 12. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur viskositas cairan kental berkecepatan tinggi selama menit-menit panjang tanpa menyadari suhu sampel telah naik dan menurunkan $\mu$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Viskositas Dinamik, Viskositas Kinematik, dan Konversi Satuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan peran viskositas dinamik dan kinematik serta menyajikan prosedur konversi satuan industri (cP, cSt, Saybolt).</p>
  <details>
  <summary><h3>A. Definisi dan makna fisik viskositas kinematik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan viskositas terhadap rapat massa sebagai ukuran difusivitas momentum fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fluida bermassa jenis kecil seperti udara memiliki $\nu$ besar dibanding air.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $\nu = \mu / \rho$, satuan $\text{m}^2/\text{s}$ dan stokes, perbandingan $\nu$ udara terhadap air pada $20^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas kinematik $\nu = \mu / \rho$ ($\text{m}^2/\text{s}$ atau $\text{mm}^2/\text{s} = \text{cSt}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $\mu$ dalam $\text{Pa}\cdot\text{s}$ dan $\rho$ dalam $\text{kg/m}^3$ sebelum membagi untuk menghasilkan $\nu$ dalam $\text{m}^2/\text{s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $20^\circ\text{C}$, air memiliki $\nu = 1{,}002 \times 10^{-3} / 998{,}2 = 1,004\ \text{mm}^2/\text{s}$, sedangkan udara memiliki $\nu = 1{,}825 \times 10^{-5} / 1,204 = 15,16\ \text{mm}^2/\text{s}$ — sekitar 15 kali lebih besar dari air! Latihan: hitung $\nu$ gliserin ($\mu = 1{,}41\ \text{Pa}\cdot\text{s}$, $\rho = 1261\ \text{kg/m}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi difusivitas termal $\alpha$ dan bilangan Prandtl dicakup lebih dalam pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter tunggal yang mempermudah perhitungan bilangan Reynolds $\text{Re} = VD/\nu$ di Bab 16A. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan udara lebih kental daripada air hanya karena $\nu_{\text{udara}} > \nu_{\text{air}}$.</p>
  </details>
  <details>
  <summary><h3>B. Konversi dari standar ISO 3104 ke viskositas dinamik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan formula resmi untuk mengubah hasil ukur kapiler gravitasi ke $\text{mPa}\cdot\text{s}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung viskositas dinamik bahan bakar atau oli dari laporan laboratorium $\text{mm}^2/\text{s}$.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\eta = \nu \cdot \rho \cdot 10^{-3}$ dalam ISO 3104:2023, kesesuaian suhu uji $\nu$ dan $\rho$, serta penggunaan notasi $\eta$ vs $\mu$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai ISO 3104:2023, $\eta$ (mPa·s) $= \nu$ ($\text{mm}^2/\text{s}$) $\times \rho$ ($\text{kg/m}^3$) $\times 10^{-3}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur atau ambil rapat massa sampel tepat pada suhu pengujian viskositas (misal $40^\circ\text{C}$ atau $100^\circ\text{C}$), lalu kalikan dengan $\nu$ dan faktor $10^{-3}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak diesel uji pada $40^\circ\text{C}$ memiliki $\nu = 3{,}20\ \text{mm}^2/\text{s}$ dan $\rho = 830\ \text{kg/m}^3$. Viskositas dinamiknya $\eta = 3{,}20 \times 830 \times 10^{-3} = 2{,}66\ \text{mPa}\cdot\text{s}$ ($2{,}66\ \text{cP}$). Latihan: hitung $\eta$ oli ISO VG 68 pada $40^\circ\text{C}$ bila $\rho = 875\ \text{kg/m}^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penyiapan sampel dan pembersihan kapiler dijelaskan terpisah pada Bab 12A.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menghubungkan data spesifikasi standar industri dengan hitungan gaya geser di Bab 6. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\nu$ pada $100^\circ\text{C}$ dengan $\rho$ yang diukur pada $15^\circ\text{C}$, menimbulkan galat beberapa persen.</p>
  </details>
  <details>
  <summary><h3>C. Sistem penomoran kelas viskositas oli ISO VG dan SAE</h3></summary>
  <p><strong>Catatan:</strong> Memaknai kode angka pada pelumas industri dan otomotif terhadap nilai $\text{cSt}$ terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan kode ISO VG 46 atau SAE 30 menjadi rentang viskositas kerja untuk kalkulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Titik tengah dan toleransi $\pm 10\%$ kelas ISO VG pada $40^\circ\text{C}$; perbedaan dasar klasifikasi SAE J300 (suhu $100^\circ\text{C}$ dan uji dingin) vs ISO 3448.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO VG $X$ berarti viskositas kinematik titik tengah $X\ \text{mm}^2/\text{s}$ pada $40^\circ\text{C}$ dengan rentang $\pm 10\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah kode merupakan ISO VG (suhu acuan $40^\circ\text{C}$) atau SAE multigrade (misal 10W-40), lalu ambil data lembar teknis pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelumas ISO VG 46 wajib memiliki $\nu$ antara $41{,}4$ hingga $50{,}6\ \text{cSt}$ pada $40^\circ\text{C}$. Latihan: tentukan batas bawah dan atas bagi ISO VG 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Aditif anti-aus, deterjen, dan stabilitas oksidasi pelumas menjadi bahasan Tribologi / Pemeliharaan Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam studi kasus pemilihan fluida kerja pada Bab 18A. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira oli ISO VG 46 dan SAE 40 memiliki viskositas sama karena angkanya berdekatan.</p>
  </details>
  <details>
  <summary><h3>D. Skala empiris lama: Saybolt Universal, Redwood, dan Engler</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan konversi pembacaan waktu alir historis ke viskositas kinematik SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengonversi spesifikasi pompa atau literatur lama yang masih mencantumkan satuan SSU/SUS.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi aproksimasi $\nu$ (cSt) dari detik Saybolt Universal (SSU), batas validitas korelasi, serta pentingnya suhu uji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan industri umum untuk $\nu$ (cSt) pada $38^\circ\text{C}$: $\nu \approx 0{,}226 t - 195/t$ ($32 < t < 100\ \text{SSU}$) dan $\nu \approx 0{,}220 t - 135/t$ ($t > 100\ \text{SSU}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan suhu pengukuran diketahui, pilih cabang persamaan berdasarkan rentang waktu alir $t$ dalam detik, lalu konversi ke $\text{m}^2/\text{s}$ bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli berangka $150\ \text{SSU}$ memberi $\nu \approx 0{,}220(150) - 135/150 = 33{,}0 - 0{,}9 = 32{,}1\ \text{cSt}$. Latihan: konversi $75\ \text{SSU}$ ke $\text{mm}^2/\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi eksak untuk minyak berindeks viskositas ekstrem wajib merujuk tabel resmi ASTM D2161.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah pembacaan katalog pompa lawas yang menjadi masukan analisis Bab 18. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan cabangan atas ($t > 100$) pada minyak encer bernilai $40\ \text{SSU}$ sehingga hasil meleset jauh.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan viskositas fluida rekayasa umum</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta orde besaran $\mu$ dan $\nu$ dari gas ringan hingga minyak berat pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memperkirakan kewajaran angka hasil simulasi atau hitung manual tanpa melihat tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Orde besaran gas ($10^{-5}\ \text{Pa}\cdot\text{s}$), air ($10^{-3}\ \text{Pa}\cdot\text{s}$), oli mesin ($10^{-1}\ \text{Pa}\cdot\text{s}$), dan gliserin/madu ($10^0\text{–}10^1\ \text{Pa}\cdot\text{s}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio rentang viskositas dinamik fluida teknik lazim melampaui enam orde besaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawaban akhir terhadap jangkar mental $20^\circ\text{C}$: udara $\approx 1{,}8\times 10^{-5}$, air $\approx 1{,}0\times 10^{-3}$, etanol $\approx 1{,}2\times 10^{-3}$, oli SAE 30 $\approx 0{,}29\ \text{Pa}\cdot\text{s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika perhitungan memberi viskositas udara pada $20^\circ\text{C}$ sebesar $0{,}018\ \text{Pa}\cdot\text{s}$, langsung terdeteksi galat faktor $1000$ (seharusnya $18\ \mu\text{Pa}\cdot\text{s}$). Latihan: urutkan air, udara, minyak zaitun, dan bensin menurut nilai $\nu$ pada $20^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fluida kriogenik dan logam cair suhu sangat tinggi tidak dimasukkan dalam daftar jangkar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemeriksaan kewajaran angka sebelum audit data pada Bab 19A. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis viskositas air dalam $\text{Pa}\cdot\text{s}$ sebagai $1{,}0$ alih-alih $0{,}001$ karena tertukar dengan satuan centipoise.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ketergantungan Viskositas terhadap Suhu dan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan perbedaan mekanisme fisik perubahan viskositas cairan dan gas terhadap suhu serta koreksi tekanan tinggi.</p>
  <details>
  <summary><h3>A. Mekanisme molekuler berlawanan pada cairan dan gas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemanasan mengencerkan cairan tetapi justru mengentalkan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan arah perubahan $\mu$ terhadap suhu berdasarkan gaya kohesi dan tumbukan molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Energi aktivasi loncatan molekul pada cairan lawan frekuensi transfer momentum tumbukan acak pada gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada cairan $d\mu/dT < 0$ (dominasi pelemahan kohesi); pada gas tekanan rendah $d\mu/dT > 0$ (dominasi kecepatan termal $\propto \sqrt{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa fase fluida kerja terlebih dahulu sebelum memprediksi tren kenaikan kehilangan gesek akibat pemanasan sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memanaskan air dari $20^\circ\text{C}$ ke $80^\circ\text{C}$ menurunkan $\mu$ dari $1{,}002\ \text{mPa}\cdot\text{s}$ ke $0{,}355\ \text{mPa}\cdot\text{s}$ ($-65\%$), sementara udara justru naik dari $18{,}25\ \mu\text{Pa}\cdot\text{s}$ ke $20{,}9\ \mu\text{Pa}\cdot\text{s}$ ($+15\%$). Latihan: jelaskan efek pemanasan saluran gas buang terhadap hambatan laminar.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori Chapman–Enskog terperinci untuk potensi Lennard-Jones berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan persamaan empiris pada Subbab 8B dan 8C. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan asumsi penurunan viskositas ala oli saat menghitung kerugian gesekan gas panas dalam pipa cerobong.</p>
  </details>
  <details>
  <summary><h3>B. Model Arrhenius dan Andrade untuk viskositas cairan</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi viskositas cairan pada suhu antara memakai hubungan eksponensial terhadap kebalikan suhu mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencocokkan dua titik data suhu menjadi kurva prediksi $\mu(T)$ cairan organik.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Andrade $\mu = A\exp(B/T)$, bentuk linear $\ln\mu = \ln A + B/T$, dan syarat suhu mutlak Kelvin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta $A$ ($\text{Pa}\cdot\text{s}$), parameter energi aktivasi $B = E_a/R_u$ (K), suhu mutlak $T$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari dua data $(T_1, \mu_1)$ dan $(T_2, \mu_2)$, hitung $B = \ln(\mu_1/\mu_2) / (1/T_1 - 1/T_2)$, lalu cari $A = \mu_1 \exp(-B/T_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk air antara $20^\circ\text{C}$ ($293{,}15\ \text{K}$, $1{,}002\ \text{mPa}\cdot\text{s}$) dan $60^\circ\text{C}$ ($333{,}15\ \text{K}$, $0{,}467\ \text{mPa}\cdot\text{s}$), diperoleh $B = 1.864\ \text{K}$ dan $\mu(40^\circ\text{C}) = 0{,}664\ \text{mPa}\cdot\text{s}$ (nilai tabel $0{,}653\ \text{mPa}\cdot\text{s}$, galat $1{,}7\%$). Latihan: estimasi $\mu$ pada $50^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Di dekat suhu transisi gelas polimer, model Vogel–Fulcher–Tammann lebih tepat dan dibahas pada literatur polimer khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membangun kurva kerja suhu oli pada Bab 18A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $T$ dalam derajat Celsius ke dalam suku $B/T$, mengakibatkan pembagian tak bermakna dekat $0^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Sutherland dan hukum pangkat bagi viskositas gas</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan korelasi standar untuk menghitung viskositas udara dan gas diatomik pada suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\mu$ gas dari $200\ \text{K}$ hingga $2000\ \text{K}$ memakai rumus Sutherland.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Sutherland $\mu = \mu_0 (T/T_0)^{3/2} (T_0 + S)/(T + S)$, serta konstanta udara $S = 110{,}4\ \text{K}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu acuan $T_0$ (K), viskositas acuan $\mu_0$ ($\text{Pa}\cdot\text{s}$), konstanta Sutherland $S$ (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan suhu acuan dan suhu target dalam Kelvin; untuk udara lazim dipakai $T_0 = 273{,}15\ \text{K}$, $\mu_0 = 1{,}716\times 10^{-5}\ \text{Pa}\cdot\text{s}$, $S = 110{,}4\ \text{K}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara pada $500\ \text{K}$ menghasilkan $\mu = 1{,}716\times 10^{-5} (500/273{,}15)^{1,5} (383{,}55/610{,}4) = 2{,}671 \times 10^{-5}\ \text{Pa}\cdot\text{s}$. Latihan: hitung $\mu$ udara pada $300\ \text{K}$ lalu bandingkan dengan tabel NIST.</p>
  <h4>Batas Cakupan</h4>
  <p>Di atas suhu disosiasi molekul gas ($> 2500\ \text{K}$), model ini tidak lagi berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penentuan $\text{Re}$ aliran gas panas pada Bab 16C. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembilang dan penyebut $(T_0+S)/(T+S)$ sehingga tren suhu menjadi meleset.</p>
  </details>
  <details>
  <summary><h3>D. Indeks viskositas (VI) pada pelumas hidrokarbon</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kepekaan viskositas oli terhadap perubahan suhu operasional mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan arti teknis angka VI tinggi vs rendah dalam pemilihan pelumas.</p>
  <h4>Poin bahasan</h4>
  <p>Metode evaluasi dari $\nu_{40}$ dan $\nu_{100}$, makna VI tinggi (perubahan lebih landai), serta skala konvensional 0–100 dan sintetis ($>120$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks viskositas (VI) adalah indikator tak berdimensi berdasarkan perbandingan kurva oli uji terhadap dua oli acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\nu$ pada $40^\circ\text{C}$ dan $100^\circ\text{C}$: oli dengan VI lebih tinggi mempertahankan film pelumas lebih baik saat panas dan lebih mudah dipompa saat dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli mineral VI 95 dengan $\nu_{40} = 46\ \text{cSt}$ turun menjadi sekitar $6{,}7\ \text{cSt}$ pada $100^\circ\text{C}$, sedangkan oli sintetis VI 150 bernilai $\nu_{40} = 46\ \text{cSt}$ hanya turun ke sekitar $8{,}5\ \text{cSt}$. Latihan: jelaskan keunggulan oli VI tinggi pada mesin yang beroperasi di iklim dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus lengkap tabel L dan H standar ASTM D2270 diringkas konseptual tanpa menyalin seluruh tabel lampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria penting seleksi fluida mesin pada Bab 18A. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap indeks viskositas menyatakan besar viskositas absolut oli, padahal oli encer bisa ber-VI sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh tekanan tinggi melalui hubungan Barus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kenaikan eksponensial viskositas cairan pelumas di bawah tekanan gigapascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menaksir peningkatan viskositas oli pada kontak roda gigi atau bantalan rol.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Barus $\mu(p) = \mu_0 \exp(\alpha_p p)$, rentang koefisien tekanan–viskositas $\alpha_p$, serta batas kepekaan tekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien tekanan–viskositas $\alpha_p$ ($\text{Pa}^{-1}$); nilai tipikal minyak mineral $1{,}5\text{–}2{,}5 \times 10^{-8}\ \text{Pa}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tekanan di bawah 10 MPa perubahan umumnya kecil; di atas 50 MPa wajib hitung faktor eksponensial $\exp(\alpha_p p)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak mineral ($\alpha_p = 2{,}0 \times 10^{-8}\ \text{Pa}^{-1}$) pada tekanan $p = 100\ \text{MPa}$ mengalami kenaikan viskositas sebesar $e^{2,0} = 7{,}39$ kali lipat! Latihan: hitung rasio kenaikan viskositas pada tekanan pipa air $1{,}0\ \text{MPa}$ ($\alpha_p \approx 2 \times 10^{-9}\ \text{Pa}^{-1}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelumasan elastohidrodinamik penuh (EHL) dan pemodelan Roelands lanjutan dibahas di mata kuliah Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas model cairan Newtonian tak peka tekanan pada Bab 19B. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketergantungan tekanan saat menaksir torsi kontak baja-ke-baja pada tekanan di atas $500\ \text{MPa}$.</p>
  </details>
  <details>
  <summary><h3>F. Persamaan Walther untuk ekstrapolasi suhu minyak</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan skala logaritma ganda suhu–viskositas yang menjadi dasar grafik ASTM D341.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memplot dan membaca viskositas kinematik minyak pada rentang suhu kerja $20\text{–}120^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk $\log_{10}\log_{10}(\nu + c) = A - B \log_{10}(T)$, konstanta $c = 0{,}7\ \text{cSt}$ untuk $\nu > 2\ \text{cSt}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel $\nu$ dinyatakan dalam $\text{mm}^2/\text{s}$ (cSt) dan $T$ dalam Kelvin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dua titik uji ($40^\circ\text{C}$ dan $100^\circ\text{C}$) untuk menentukan konstanta $A$ dan $B$ garis lurus, lalu evaluasi pada suhu kerja target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk minyak dengan $\nu_{40} = 46\ \text{cSt}$ ($313{,}15\ \text{K}$) dan $\nu_{100} = 6{,}8\ \text{cSt}$ ($373{,}15\ \text{K}$), dua titik Walther menghasilkan taksiran sekitar $17{,}5\ \text{cSt}$ pada $60^\circ\text{C}$. Latihan: sebutkan alasan suhu di bawah titik tuang tidak boleh diekstrapolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh diterapkan di bawah titik awan/tuang ketika kristal lilin mulai memadat dan menjadikan minyak bersifat non-Newtonian.</p>
  <h4>Keterkaitan</h4>
  <p>Praktis dipakai oleh insinyur pabrik saat memverifikasi datasheet pelumas pada Bab 18A. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan garis Walther melewati titik tuang (pour point) lalu menganggap oli masih encer di suhu beku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Klasifikasi Fluida Non-Newtonian Independen Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan tiga perilaku utama fluida non-Newtonian yang viskositas tampaknya hanya bergantung pada laju geser saat itu.</p>
  <details>
  <summary><h3>A. Konsep viskositas tampak pada fluida non-Newtonian</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio tegangan terhadap laju geser ketika kurva aliran tidak lagi berupa garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung dan menafsirkan viskositas tampak pada dua laju geser berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Beda viskositas tampak $\eta_a = \tau / \dot{\gamma}$ terhadap viskositas diferensial $d\tau/d\dot{\gamma}$, serta kewajiban menyebut $\dot{\gamma}$ saat melaporkan nilai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas tampak $\eta_a(\dot{\gamma}) = \tau / \dot{\gamma}$ ($\text{Pa}\cdot\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur pasangan $(\dot{\gamma}, \tau)$ di berbagai kecepatan, hitung $\eta_a$ tiap titik, lalu sajikan kurva $\eta_a$ vs $\dot{\gamma}$ (lazimnya sumbu log–log).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saus tomat memiliki $\tau = 20\ \text{Pa}$ pada $\dot{\gamma} = 1\ \text{s}^{-1}$ ($\eta_a = 20\ \text{Pa}\cdot\text{s}$) dan $\tau = 45\ \text{Pa}$ pada $\dot{\gamma} = 100\ \text{s}^{-1}$ ($\eta_a = 0{,}45\ \text{Pa}\cdot\text{s}$). Latihan: hitung rasio penurunan $\eta_a$ tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena memori elastis dan tegangan normal pertama $N_1$ pada polimer pekat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis parametrik model hukum pangkat pada Bab 10A. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka viskositas cat = 500 cP tanpa mencantumkan laju geser atau nomor spindel pengukurnya.</p>
  </details>
  <details>
  <summary><h3>B. Perilaku pseudoplastik (shear-thinning)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme penurunan viskositas tampak saat laju geser diperbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali sifat pseudoplastik dari data uji serta memetakan manfaatnya dalam pemompaan.</p>
  <h4>Poin bahasan</h4>
  <p>Penyelarasan rantai/partikel searah aliran, pemecahan flok sementara, contoh nyata (cat, darah, krim, lumpur bor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pseudoplastik: $d\eta_a/d\dot{\gamma} < 0$; indeks perilaku $n < 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah nilai $\eta_a$ turun saat $\dot{\gamma}$ dinaikkan satu orde besaran; verifikasi pula apakah kurva kembali berimpit ketika laju geser diturunkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cat emulsi harus berkekentalan tinggi pada $\dot{\gamma} \approx 0{,}1\ \text{s}^{-1}$ agar tidak menetes, namun turun drastis pada $\dot{\gamma} \approx 10^4\ \text{s}^{-1}$ saat disapukan kuas. Latihan: sebutkan dua keuntungan sifat shear-thinning pada pompa lumpur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan konfigurasi molekul polimer rantai panjang dibahas pada reologi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dominan pada kurva empiris Bab 10A dan aplikasi pelapisan industri Bab 18C. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penurunan $\eta_a$ karena kenaikan laju geser dengan tiksotropi yang disebabkan oleh durasi pengadukan.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku dilatan (shear-thickening)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan kenaikan mendadak tahanan alir suspensi padat berkonsentrasi tinggi saat digeser cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi risiko penyumbatan dan kelebihan beban pompa pada fluida dilatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan klaster hidrodinamik (hydrocluster), dilatasi ruang antarpartikel, contoh suspensi pati jagung dan pasta keramik pekat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria dilatan: $d\eta_a/d\dot{\gamma} > 0$; indeks perilaku $n > 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati kurva aliran: jika tegangan geser meningkat lebih cepat dari linear terhadap $\dot{\gamma}$, kurangi laju geser kerja atau turunkan fraksi padatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suspensi pati pekat yang bisa dituang perlahan tiba-tiba mengeras bila diaduk cepat; kenaikan $\dot{\gamma}$ dari $5$ ke $50\ \text{s}^{-1}$ dapat menaikkan $\eta_a$ dari $1{,}2$ menjadi $6{,}0\ \text{Pa}\cdot\text{s}$. Latihan: hitung tegangan geser di kedua kondisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi discontinuous shear thickening pada sistem koloid khusus diulas hanya secara kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pembanding kontras terhadap perilaku pseudoplastik sebelum masuk ke fluida bertegangan luluh di Subbab 9D. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan putaran pengaduk untuk melancarkan suspensi dilatan sehingga justru memicu macet dan trip motor.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan luluh (yield stress) dan fluida viskoplastik</h3></summary>
  <p><strong>Catatan:</strong> Membahas zat yang bertindak seperti padatan di bawah ambang tegangan kritis lalu mengalir di atasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan ambang alir statis vs dinamis pada pasta, gemuk pelumas, dan beton segar.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\tau_y$, contoh pasta gigi, lumpur mineral, serta perdebatan ilmiah mengenai keberadaan true yield stress.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mulai mengalir: $|\tau| > \tau_y$ (Pa); jika $|\tau| \le \tau_y$ maka $\dot{\gamma} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji sapuan tegangan (stress sweep) dari rendah ke tinggi untuk menentukan batas perpindahan dari deformasi elastis menuju aliran stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasta gigi dengan $\tau_y \approx 120\ \text{Pa}$ tidak mengalir keluar dari tabung miring hanya oleh gravitasi, namun langsung mengalir ketika tabung diremas hingga $\tau > 120\ \text{Pa}$. Latihan: hitung tebal maksimum lapisan cat ($\rho = 1200\ \text{kg/m}^3$) pada dinding vertikal bila $\tau_y = 6\ \text{Pa}$ ($h_{\max} = \tau_y/(\rho g)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis struktur penahan dinding dan aliran sumbat (plug flow) tiga dimensi dibahas dalam literatur aliran multifasa.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan fisik langsung untuk model Bingham dan Herschel–Bulkley pada Bab 10B dan 10C. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan $\tau_y$ semata-mata dengan ekstrapolasi linear dari data laju geser sangat tinggi sehingga menaksir terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Peta diagnostik membedakan keempat kelas fluida</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri kurva aliran $\tau$–$\dot{\gamma}$ dan kurva viskositas $\eta_a$–$\dot{\gamma}$ secara visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengklasifikasikan sampel baru dari tabel lima pasangan data laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Cek kemiringan log–log, cek intersep sumbu $\tau$, serta pengecekan histeresis waktu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada plot log $\tau$ vs log $\dot{\gamma}$ tanpa $\tau_y$: kemiringan $n = 1$ (Newtonian), $n < 1$ (pseudoplastik), $n > 1$ (dilatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot $\tau$ vs $\dot{\gamma}$ skala linear dan log–log; periksa intersep nol, hitung selisih kemiringan antar-segmen, lalu pilih model paling sederhana yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel data $(\dot{\gamma}, \tau)$ = $(1, 5)$, $(10, 20)$, $(100, 80)$ menunjukkan rasio $\tau/\dot{\gamma}$ turun dari $5$ ke $2$ ke $0{,}8\ \text{Pa}\cdot\text{s}$ — ciri jelas pseudoplastik. Latihan: klasifikasikan data $(1, 12)$, $(10, 22)$, $(100, 122)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan prosedur pemisahan efek selip dinding; topik tersebut dibahas pada Bab 12E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan awal praktikum sebelum melakukan pencocokan parameter pada Bab 10. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan fluida bertegangan luluh dari satu titik bacaan terendah pada viskometer yang belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Model Reologi Empiris: Hukum Pangkat, Bingham, dan Herschel–Bulkley</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah kurva aliran laboratorium menjadi persamaan konstitutif terhitung beserta batas validitasnya.</p>
  <details>
  <summary><h3>A. Model hukum pangkat (Ostwald–de Waele)</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan persamaan dua parameter paling ringkas bagi fluida pseudoplastik dan dilatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengekstrak indeks konsistensi $K$ dan indeks aliran $n$ dari data eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\tau = K \dot{\gamma}^n$, viskositas tampak $\eta_a = K \dot{\gamma}^{n-1}$, dan linearisasi logaritma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks konsistensi $K$ ($\text{Pa}\cdot\text{s}^n$), indeks perilaku aliran $n$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot $\ln \tau$ terhadap $\ln \dot{\gamma}$; kemiringan garis adalah $n$ dan intersep adalah $\ln K$. Pastikan satuan $\dot{\gamma}$ dalam $\text{s}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data $\dot{\gamma}_1 = 10\ \text{s}^{-1}$ ($\tau_1 = 20\ \text{Pa}$) dan $\dot{\gamma}_2 = 100\ \text{s}^{-1}$ ($\tau_2 = 63{,}25\ \text{Pa}$) memberi $n = \ln(3{,}162)/\ln(10) = 0{,}500$ dan $K = 20 / 10^{0,5} = 6{,}32\ \text{Pa}\cdot\text{s}^{0,5}$. Latihan: hitung $\eta_a$ pada $\dot{\gamma} = 400\ \text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini tidak akurat di laju geser sangat rendah ($\to 0$) maupun sangat tinggi ($\to \infty$) karena memprediksi $\eta_a \to \infty$ atau $0$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bilangan Reynolds termodifikasi (Metzner–Reed) di Bab 16E. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satuan $K$ selalu sebagai $\text{Pa}\cdot\text{s}$ alih-alih $\text{Pa}\cdot\text{s}^n$.</p>
  </details>
  <details>
  <summary><h3>B. Model plastik Bingham</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan fluida dengan tegangan luluh yang selanjutnya memiliki perilaku linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung parameter $\tau_y$ dan viskositas plastik $\mu_p$ dari garis lurus aliran.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\tau = \tau_y + \mu_p \dot{\gamma}$ untuk $\tau > \tau_y$, aplikasi lumpur bor dan semen cair sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan luluh Bingham $\tau_y$ (Pa), viskositas plastik $\mu_p$ ($\text{Pa}\cdot\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan regresi linear pada segmen aliran stabil di plot $\tau$ vs $\dot{\gamma}$: intersep sumbu tegak ialah $\tau_y$ dan kemiringan garis ialah $\mu_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lumpur bor memiliki $\tau_y = 15\ \text{Pa}$ dan $\mu_p = 0{,}040\ \text{Pa}\cdot\text{s}$. Pada $\dot{\gamma} = 500\ \text{s}^{-1}$, $\tau = 15 + 20 = 35\ \text{Pa}$ sehingga $\eta_a = 0{,}070\ \text{Pa}\cdot\text{s}$. Latihan: hitung $\tau$ saat $\dot{\gamma} = 100\ \text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model Bingham tidak mampu menangkap kelengkungan shear-thinning pada pasta kompleks seperti saus atau krim.</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas secara langsung menjadi model tiga parameter Herschel–Bulkley pada Subbab 10C. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan viskositas plastik $\mu_p$ dengan viskositas tampak $\eta_a$, padahal $\eta_a = \mu_p + \tau_y/\dot{\gamma}$ selalu lebih besar dari $\mu_p$.</p>
  </details>
  <details>
  <summary><h3>C. Model Herschel–Bulkley tiga parameter</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tegangan luluh dan perilaku non-linear hukum pangkat dalam satu persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi dan membandingkan kecocokan model Herschel–Bulkley terhadap Bingham.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\tau = \tau_y + K\dot{\gamma}^n$, kasus khusus ($n=1$ kembali ke Bingham; $\tau_y=0$ kembali ke hukum pangkat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga parameter: $\tau_y$ (Pa), $K$ ($\text{Pa}\cdot\text{s}^n$), dan $n$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir $\tau_y$ awal dari uji tegangan rendah, lalu regresi linear $\ln(\tau - \tau_y)$ terhadap $\ln\dot{\gamma}$ untuk memperoleh $K$ dan $n$ atau pakai pencocokan kuadrat terkecil non-linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\tau_y = 10\ \text{Pa}$, $K = 4{,}0\ \text{Pa}\cdot\text{s}^{0,6}$, $n = 0{,}6$, maka pada $\dot{\gamma} = 100\ \text{s}^{-1}$ didapat $\tau = 10 + 4{,}0(15{,}85) = 73{,}4\ \text{Pa}$ dan $\eta_a = 0{,}734\ \text{Pa}\cdot\text{s}$. Latihan: bandingkan hasil pada $\dot{\gamma} = 1\ \text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sensitivitas tinggi antara ketiga parameter berarti ekstrapolasi di luar rentang uji berisiko menghasilkan galat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam evaluasi kasus fluida pangan dan lumpur pengeboran pada Bab 18C. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai $\tau_y$ awal lebih besar dari data $\tau$ terukur sehingga $\ln(\tau - \tau_y)$ tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>D. Model Carreau–Yasuda dan batas plato Newtonian</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan model halus yang menangkap viskositas nol-geser ($\eta_0$) dan tak-hingga ($\eta_\infty$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan model plato lebih realistis daripada hukum pangkat pada simulasi CFD.</p>
  <h4>Poin bahasan</h4>
  <p>Plato Newtonian rendah $\eta_0$, zona transisi shear-thinning, dan plato tinggi $\eta_\infty$; waktu relaksasi $\lambda_c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Carreau: $\frac{\eta - \eta_\infty}{\eta_0 - \eta_\infty} = [1 + (\lambda_c \dot{\gamma})^2]^{(n-1)/2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi $\eta_0$ di ujung kiri kurva datar, $\eta_\infty$ di ujung kanan (bila tercapai), lalu gunakan $\lambda_c$ sekitar kebalikan laju geser tikungan pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\eta_0 = 10\ \text{Pa}\cdot\text{s}$, $\eta_\infty = 0{,}01\ \text{Pa}\cdot\text{s}$, $\lambda_c = 1\ \text{s}$, $n = 0{,}4$, pada $\dot{\gamma} = 10\ \text{s}^{-1}$ diperoleh $\eta = 0{,}01 + 9{,}99(101)^{-0,3} = 2{,}51\ \text{Pa}\cdot\text{s}$. Latihan: hitung batas $\eta$ ketika $\dot{\gamma} \to 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan lanjutan polimer leleh bercabang dengan spektrum waktu relaksasi majemuk berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keterbatasan hukum pangkat yang telah ditunjukkan pada Subbab 10A dan menjadi rujukan validasi CFD Buku 12. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan $\eta_\infty = 0$ pada suspensi berair yang seharusnya dibatasi minimal oleh viskositas pelarut air ($\approx 1\ \text{mPa}\cdot\text{s}$).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan model empiris terbaik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off antara akurasi fit, jumlah parameter, dan risiko overfitting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih model reologi paling ringkas namun memadai bagi rentang laju geser alat kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Uji residual, prinsip parsimoni (lebih sedikit parameter bila galat setara), serta kecocokan rentang laju geser operasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif rata-rata $\text{MAPE} = \frac{100\%}{N}\sum |(\tau_{\text{uji}} - \tau_{\text{model}})/\tau_{\text{uji}}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji Newton terlebih dahulu; jika deviasi sistematis melebihi $5\%$, naik ke hukum pangkat atau Bingham; pakai Herschel–Bulkley atau Carreau hanya bila data memang menunjukkan luluh atau plato.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika hukum pangkat menghasilkan MAPE $3{,}2\%$ dan Herschel–Bulkley menghasilkan $2{,}9\%$ pada rentang pompa $50\text{–}500\ \text{s}^{-1}$, model hukum pangkat lebih disukai karena lebih sederhana dan stabil. Latihan: pilih model yang tepat bila $\eta_a$ konstan dalam rentang $1\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian statistik formal kriteria informasi Akaike (AIC) yang berada di wilayah statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip ini diterapkan langsung pada audit model fluida di Bab 19B. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan model 4 parameter pada hanya 4 titik data sehingga menghasilkan kurva yang berosilasi tanpa arti fisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fluida Bergantung Waktu: Tiksotropi, Reopeksi, dan Viscoelastisitas Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku transien di mana struktur internal fluida berubah seiring lamanya penggeseran atau istirahat.</p>
  <details>
  <summary><h3>A. Tiksotropi dan uji lingkaran histeresis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan viskositas terhadap waktu saat digeser konstan serta pemulihannya saat diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan tiksotropi sejati dari shear-thinning melalui pola loop naik–turun.</p>
  <h4>Poin bahasan</h4>
  <p>Kerusakan jaringan mikro reversible, luas area loop histeresis, serta keterbatasan interpretasi loop karena bergantung riwayat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiksotropi: $\partial \eta_a / \partial t < 0$ pada $\dot{\gamma}$ konstan, lalu $\eta_a$ pulih saat $\dot{\gamma} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tiga interval (3ITT): laju geser rendah (referensi) menuju laju geser tinggi (perusakan struktur) lalu laju geser rendah kembali (pemulihan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cat berbasis gel yang digeser tetap pada $\dot{\gamma} = 100\ \text{s}^{-1}$ turun dari $3{,}5$ menjadi $1{,}8\ \text{Pa}\cdot\text{s}$ dalam $60\ \text{s}$, lalu pulih ke $3{,}2\ \text{Pa}\cdot\text{s}$ setelah $5\ \text{menit}$ diam. Latihan: jelaskan mengapa down-curve selalu berada di bawah up-curve pada fluida tiksotropik.</p>
  <h4>Batas Cakupan</h4>
  <p>Kinetika reaksi pembentukan gel kimia irreversibel (seperti pengerasan epoksi) bukan tiksotropi murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan penting terhadap fluida shear-thinning yang telah dirumuskan pada Bab 9B. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan luas loop histeresis sebagai konstanta material universal, padahal nilainya berubah bila waktu ramp uji diubah.</p>
  </details>
  <details>
  <summary><h3>B. Reopeksi (anti-tiksotropi) pada suspensi tertentu</h3></summary>
  <p><strong>Catatan:</strong> Membahas kasus lebih jarang saat viskositas tampak justru meningkat terhadap waktu penggeseran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali gejala reopeksi dan mencegah kesalahan interpretasi pada uji pompa sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan jaringan terinduksi geseran lambat, contoh pasta gipsum tertentu dan larutan polimer pekat pada laju geser rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reopeksi: $\partial \eta_a / \partial t > 0$ pada $\dot{\gamma}$ konstan dengan pemulihan balik saat didiamkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau torsi terhadap waktu selama minimum beberapa menit; jika torsi naik stabil lalu kembali turun setelah istirahat panjang, catat indikasi reopeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu suspensi mineral uji pada $\dot{\gamma} = 10\ \text{s}^{-1}$ meningkat dari $0{,}8$ ke $1{,}4\ \text{Pa}\cdot\text{s}$ selama 3 menit tanpa mengalami penguapan pelarut. Latihan: bandingkan perbedaan arah perubahan antara tiksotropi dan reopeksi pada kurva $\eta_a(t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembentukan padatan permanen akibat koagulasi kimia tidak termasuk reopeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pasangan konsep sifat transien sebelum memasuki sifat elastis fluida pada Subbab 11C. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan viskositas akibat penguapan pelarut di reometer terbuka sebagai fenomena reopeksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar viskoelastisitas: model Maxwell dan Kelvin–Voigt</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kombinasi elemen pegas (elastis) dan peredam (viskos) untuk menggambarkan fluida ber-memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan respons relaksasi tegangan dan merangkak (creep) secara kualitatif dan dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Pegas Hooke ($G$), peredam Newton ($\eta$), waktu relaksasi $\lambda = \eta/G$, serta susunan seri (Maxwell) dan paralel (Kelvin–Voigt).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu relaksasi Maxwell $\lambda = \eta / G$ (s); modulus penyimpanan $G'$ (Pa) dan modulus rugi $G''$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada model Maxwell, jika regangan langkah $\gamma_0$ diterapkan mendadak, tegangan meluruh eksponensial menurut $\tau(t) = G\gamma_0 e^{-t/\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: larutan polimer ringan dengan $G = 50\ \text{Pa}$ dan $\eta = 10\ \text{Pa}\cdot\text{s}$ memiliki $\lambda = 0{,}20\ \text{s}$. Setelah $0{,}40\ \text{s}$ ($2\lambda$), tegangan tersisa $e^{-2} = 13{,}5\%$ dari nilai awal. Latihan: hitung $\lambda$ bila $\eta = 25\ \text{Pa}\cdot\text{s}$ dan $G = 100\ \text{Pa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Reologi polimer penuh, matriks spektrum Maxwell majemuk, dan uji Large Amplitude Oscillatory Shear (LAOS) berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi definisi bilangan Deborah pada Subbab 11D. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua cairan encer bebas dari efek elastis sama sekali pada frekuensi atau laju regangan ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Deborah sebagai indikator perilaku padat vs cair</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan waktu relaksasi material terhadap waktu karakteristik proses pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai apakah suatu fluida viskoelastis tampak lebih cair atau lebih padat pada sebuah proses.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\text{De} = \lambda / t_{\text{proses}}$, interpretasi $\text{De} \ll 1$ (perilaku cair) vs $\text{De} \gg 1$ (perilaku padat elastis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Deborah $\text{De} = \lambda / t_p$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan waktu relaksasi material $\lambda$ dan durasi kejadian proses $t_p$ (misal waktu tinggal di nozel), lalu hitung rasio keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mainan silikon silly putty ($\lambda \approx 1\ \text{s}$) memantul seperti bola karet saat dijatuhkan ($t_p \approx 0{,}01\ \text{s} \Rightarrow \text{De} = 100$), namun mengalir rata di meja selama $1\ \text{jam}$ ($t_p = 3600\ \text{s} \Rightarrow \text{De} = 2{,}8\times 10^{-4}$). Latihan: hitung $\text{De}$ untuk air ($\lambda \approx 10^{-12}\ \text{s}$) dalam nozel berdurasi $10^{-3}\ \text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis tegangan normal penuh dalam perancangan cetakan ekstrusi polimer.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta bilangan tak berdimensi bersama bilangan Mach (Bab 1E) dan Reynolds (Bab 16A). Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan material secara kaku sebagai selalu cair tanpa mempertimbangkan skala waktu pembebanan.</p>
  </details>
  <details>
  <summary><h3>E. Dampak industri: efek pemulihan struktur dan pemilihan pompa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat bergantung waktu terhadap masalah nyata di garis produksi cat, pangan, dan pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merekomendasikan langkah praktis penanganan fluida tiksotropik dalam penyimpanan dan startup pompa.</p>
  <h4>Poin bahasan</h4>
  <p>Pengendapan partikel saat diam, lonjakan torsi awal (startup torque), serta peran resirkulasi awal sebelum pembacaan data.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lonjakan start: $T_{\text{awal}} / T_{\text{tunak}}$ sering melebihi $2\text{–}4$ pada pasta tiksotropik setelah penyimpanan lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan prosedur pre-shear terkontrol di laboratorium dan siapkan toleransi torsi awal motor pompa saat startup dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengaduk yang beroperasi stabil di torsi $18\ \text{N}\cdot\text{m}$ dapat menuntut torsi puncak $45\ \text{N}\cdot\text{m}$ selama 10 detik pertama bila pasta dibiarkan mengendap semalaman. Latihan: sebutkan dua cara operasional untuk menjaga konsistensi sampel sebelum uji viskometer.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kurva karakteristik pompa sentrifugal dan perpindahan positif dibahas pada rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pemahaman tiksotropi langsung pada prosedur laboratorium Bab 12 dan studi kasus Bab 18C. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel langsung dari permukaan atas tangki fluida tiksotropik yang belum dihomogenisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengukuran Viskositas dan Reometri Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja, rentang ukur, dan sumber galat alat ukur viskositas mulai dari kapiler standar ISO hingga reometer rotasional.</p>
  <details>
  <summary><h3>A. Viskometer kapiler gelas menurut ISO 3104</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran viskositas kinematik berbasis waktu alir gravitasi pada suhu terkendali ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\nu$ dari waktu alir rata-rata dan konstanta kalibrasi kapiler.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis kapiler (Cannon–Fenske, Ubbelohde), prosedur manual (A) sebagai rujukan dan otomatis (B), toleransi penangas $\pm 0{,}02^\circ\text{C}$ pada $15\text{–}100^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan kerja $\nu = C \cdot t$, dengan $C$ konstanta kalibrasi ($\text{mm}^2/\text{s}^2$) dan $t$ waktu alir rata-rata (s); rentang metode $0{,}2\text{–}300.000\ \text{mm}^2/\text{s}$ dari $-20^\circ\text{C}$ hingga $+150^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kapiler agar $t > 200\ \text{s}$ (meminimalkan koreksi energi kinetik), pastikan tabung vertikal dalam $1^\circ$ (atau $0{,}3^\circ$ jika meniskus miring), ukur dua kali hingga konsisten, lalu hitung $\nu = C\cdot t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapiler berkonstanta $C = 0{,}1045\ \text{mm}^2/\text{s}^2$ menghasilkan waktu alir $242{,}6\ \text{s}$ pada $40^\circ\text{C}$. Didapat $\nu = 0{,}1045 \times 242{,}6 = 25{,}35\ \text{mm}^2/\text{s}$. Latihan: sebutkan alasan saringan sampel $\le 75\ \mu\text{m}$ wajib dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran viskositas kapiler gravitasi hanya ditujukan untuk cairan Newtonian; bukan untuk pasta bertegangan luluh.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan rumus konversi ke $\eta$ pada Bab 7B. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu tabung kapiler terlalu lebar sehingga waktu alir hanya $35\ \text{s}$ dan galat waktu reaksi operator membesar.</p>
  </details>
  <details>
  <summary><h3>B. Viskometer rotasional: silinder konsentris (Searle/Couette)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur torsi dan kecepatan sudut untuk memetakan viskositas dinamik fluida Newtonian maupun non-Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih rasio jari-jari silinder sesuai ISO 3219 dan menghitung $\tau$ serta $\dot{\gamma}$ dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem Searle (bob berputar) vs Couette (cup berputar), syarat celah sempit, serta koreksi efek ujung bawah kerucut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor geometri mengonversi kecepatan sudut $\omega$ menjadi $\dot{\gamma}$ dan torsi $T$ menjadi $\tau = T / (2\pi R_i^2 L)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang cup and bob, isi sampel hingga batas garis pengisian tepat, tunggu ekuilibrasi termal, lalu jalankan ramp laju geser bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bob berjari-jari $R_i = 13{,}5\ \text{mm}$ dan panjang $L = 40{,}0\ \text{mm}$ membaca torsi $T = 2{,}29\ \text{mN}\cdot\text{m}$. Tegangan geser di permukaan bob adalah $\tau = 2{,}29\times 10^{-3} / [2\pi (0{,}0135)^2 (0{,}040)] = 50{,}0\ \text{Pa}$. Latihan: hitung $\eta$ bila $\dot{\gamma} = 100\ \text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada putaran terlalu tinggi akan muncul pusaran Taylor yang menaikkan torsi semu; batas ini harus dicek pada setiap pengujian.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hubungan torsi–celah yang sudah diturunkan pada Bab 6D. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi sampel berlebih sehingga cairan menyentuh poros atas dan menambah torsi gesek palsu.</p>
  </details>
  <details>
  <summary><h3>C. Geometri kerucut–pelat (cone-and-plate)</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan laju geser hampir seragam di seluruh celah sempit dengan volume sampel sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\dot{\gamma}$ dan $\tau$ pada geometri kerucut–pelat ber-sudut kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut kerucut tipikal $\alpha = 1^\circ\text{–}2^\circ$, jarak pemotongan ujung (truncation), keuntungan keseragaman laju geser untuk fluida non-Newtonian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sudut kecil (radian): $\dot{\gamma} = \omega / \alpha$ dan $\tau = 3T / (2\pi R^3)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur gap sesuai spesifikasi pemotongan ujung kerucut, isi volume tepat hingga tepi tanpa tumpah (overfill), lalu bersihkan tepi sebelum pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berjari-jari $R = 25\ \text{mm}$ dan sudut $\alpha = 1^\circ = 0{,}01745\ \text{rad}$ berputar pada $\omega = 10\ \text{rad/s}$ menghasilkan $\dot{\gamma} = 573\ \text{s}^{-1}$ di seluruh radius. Latihan: hitung $\tau$ bila $T = 1{,}0\ \text{mN}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak cocok untuk suspensi berpartikel kasar karena ukuran partikel bisa menyamai atau melebihi celah dekat pusat kerucut.</p>
  <h4>Keterkaitan</h4>
  <p>Cocok digunakan untuk karakterisasi kurva model Bab 10 pada fluida halus atau bernilai ekonomis tinggi. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai geometri kerucut–pelat untuk bubur berisi partikel $0{,}2\ \text{mm}$ yang menggesek dan merusak permukaan presisi.</p>
  </details>
  <details>
  <summary><h3>D. Viskometer bola jatuh (falling-ball Stokes)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kecepatan terminal bola padat kecil dalam fluida kental laminar untuk menentukan $\mu$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\mu$ dari waktu jatuh bola dan memeriksa validitas bilangan Reynolds bola.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan gaya berat, gaya apung, dan hambatan Stokes ($6\pi\mu R V$); syarat $\text{Re}_d < 0{,}1$; koreksi efek dinding Faxén.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Stokes: $\mu = \frac{2 g R^2 (\rho_s - \rho_f)}{9 V_t}$, dengan $V_t$ kecepatan terminal ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan bola sudah melewati zona percepatan awal sebelum pencatatan waktu, ukur $\rho_s$ dan $\rho_f$, hitung $\mu$, lalu cek ulang $\text{Re}_d = \rho_f V_t (2R)/\mu < 0{,}1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola baja ($\rho_s = 7800\ \text{kg/m}^3$, $R = 2{,}0\ \text{mm}$) jatuh dengan $V_t = 0{,}030\ \text{m/s}$ dalam minyak ($\rho_f = 900\ \text{kg/m}^3$). Didapat $\mu = 2(9{,}81)(0{,}002)^2(6900) / (9 \times 0{,}030) = 2{,}01\ \text{Pa}\cdot\text{s}$, dan $\text{Re}_d = 0{,}054 < 0{,}1$ (sah). Latihan: sebutkan dampak jika tabung terlalu sempit terhadap nilai $V_t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $\text{Re}_d > 1$, gaya inersia dominan dan hukum Stokes tidak berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep hambatan kental dengan bilangan Reynolds pada Bab 16A. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan koreksi gaya apung sehingga memakai $\rho_s$ saja alih-alih $(\rho_s - \rho_f)$.</p>
  </details>
  <details>
  <summary><h3>E. Artefak uji reometri: selip dinding dan efek tepi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyimpangan instrumen yang sering disalahartikan sebagai sifat fisik fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeteksi gejala wall slip, fraktur tepi (edge fracture), dan turbulensi sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian pelat bergerigi (serrated), pengujian dua celah berbeda untuk mendeteksi selip, serta penutup pelarut (solvent trap) guna mencegah penguapan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda wall slip: pada plot $\tau$–$\dot{\gamma}$, kurva dengan celah lebih sempit selalu terletak lebih rendah daripada celah lebih lebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji ulang pada dua tinggi celah berbeda (misal $0{,}5\ \text{mm}$ dan $1{,}0\ \text{mm}$); jika kurva berimpit maka bebas selip, jika bergeser ganti ke geometri kasar atau vane.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasta emulsi halus yang diuji pada pelat baja licin memberi $\tau$ 30% lebih rendah dibanding pelat bergerigi pada $\dot{\gamma} = 1\ \text{s}^{-1}$, menandakan lapisan pelarut tipis melumasi dinding. Latihan: sebutkan langkah pencegahan penguapan pelarut saat uji di suhu $60^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma koreksi numerik Bagley dan Rabinowitsch untuk reometer kapiler bertekanan tinggi tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan data input sebelum pencocokan model pada Bab 10 dan audit data Bab 19. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan penurunan torsi tiba-tiba akibat sampel terlempar keluar celah (edge fracture) sebagai perilaku shear-thinning ekstrem.</p>
  </details>
  <details>
  <summary><h3>F. Kalibrasi, kendali suhu, dan ketidakpastian laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol verifikasi menggunakan minyak standar tersertifikasi sebelum pengujian rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar periksa mutu laboratorium viskositas sesuai praktik ISO 3104.</p>
  <h4>Poin bahasan</h4>
  <p>Minyak kalibrasi NIST/ISO, akurasi termometer kontak digital ($\pm 0{,}02^\circ\text{C}$ untuk rentang $0\text{–}100^\circ\text{C}$), ketidakpastian pewaktu $\pm 0{,}07\%$, dan pembersihan pelarut bebas residu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas terima verifikasi instrumen lazimnya selisih $\le 0{,}5\text{–}2\%$ terhadap sertifikat minyak acuan tergantung jenis alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan geometri memakai pelarut yang saling larut, keringkan sempurna, verifikasi titik nol torsi, cek suhu penangas dengan termometer rujukan, lalu uji minyak standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak referensi bernilai $44{,}0\ \text{cSt}$ pada $40^\circ\text{C}$ terbaca $43{,}6\ \text{cSt}$ pada viskometer otomatis (deviasi $-0{,}91\%$, masih dapat diterima untuk skrining industri). Latihan: hitung galat viskositas minyak jika suhu penangas meleset $+1^\circ\text{C}$ dengan sensitivitas $-4\%/^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan akreditasi laboratorium penuh ISO/IEC 17025 berada di luar cakupan teknis buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan angka penting dan ketidakpastian dari Bab 2D. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pelarut pembersih basa kuat ($\text{pH} > 10$) terus-menerus pada kapiler gelas yang dapat mengikis diameter kapiler dan mengubah konstanta $C$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Tegangan Permukaan dan Energi Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan asal molekuler gaya antarmuka cair–gas serta perhitungan beda tekanan di dalam gelembung dan tetesan lengkung.</p>
  <details>
  <summary><h3>A. Asal molekuler kohesi dan definisi tegangan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ketidakseimbangan gaya tarik molekul di permukaan bebas dengan energi permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan satuan setara $\text{N/m}$ dan $\text{J/m}^2$ serta menghitung kerja memperluas permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya tarik neto ke dalam cairan, analogi membran teregang, serta urutan besaran $\sigma$ air, alkohol, dan air raksa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan permukaan $\sigma = F / L = dW / dA$ ($\text{N/m}$ atau $\text{J/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk atau memperluas film cairan seluas $\Delta A$, hitung kerja minimum $W = \sigma \Delta A$ (kalikan 2 bila film tipis memiliki dua muka seperti gelembung sabun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air murni pada $20^\circ\text{C}$ memiliki $\sigma = 0{,}0728\ \text{N/m}$. Untuk meniup satu gelembung sabun ($\sigma = 0{,}025\ \text{N/m}$) berjari-jari $R = 0{,}02\ \text{m}$ (dua permukaan), $W = 2 \times 0{,}025 \times 4\pi(0{,}02)^2 = 2{,}51 \times 10^{-4}\ \text{J}$. Latihan: hitung kerja memecah tetesan air berdiameter $2\ \text{mm}$ menjadi $1000$ tetesan sama besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia fisik surfaktan micelle dan isoterm adsorpsi Gibbs berada di wilayah Kimia Permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan persamaan Young–Laplace pada Subbab 13B serta tinggi kapiler pada Bab 14. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor dua luas permukaan untuk lapisan gelembung sabun yang memiliki permukaan dalam dan luar.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Young–Laplace dan tekanan dalam tetesan/gelembung</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan lonjakan tekanan melintasi permukaan lengkung akibat komponen normal tegangan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung kelebihan tekanan di dalam tetesan cairan, gelembung gas dalam cair, dan gelembung sabun.</p>
  <h4>Poin bahasan</h4>
  <p>Kelengkungan utama $R_1, R_2$; beda kasus satu antarmuka ($2\sigma/R$) vs dua antarmuka ($4\sigma/R$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Young–Laplace: $\Delta p = \sigma(1/R_1 + 1/R_2)$; untuk bola penuh tetesan/gelembung terendam $\Delta p = 2\sigma/R$; untuk gelembung sabun $\Delta p = 4\sigma/R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi jumlah antarmuka cair–gas yang ada pada potongan benda bebas, lalu evaluasi $\Delta p$ dengan $R$ dalam meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tetesan air kabut ($\sigma = 0{,}0728\ \text{N/m}$) berdiameter $20\ \mu\text{m}$ ($R = 10\ \mu\text{m}$) mengalami tekanan dalam berlebih $\Delta p = 2(0{,}0728)/10^{-5} = 14{,}56\ \text{kPa}$. Latihan: hitung $\Delta p$ gelembung sabun berdiameter $4\ \text{cm}$ ($\sigma = 0{,}025\ \text{N/m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika osilasi tetesan jatuh atau pemecahan jet (Rayleigh–Plateau instability).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa gelembung mikro membutuhkan tekanan lebih besar untuk tumbuh saat kavitasi pada Bab 15C. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $4\sigma/R$ untuk gelembung udara di dalam tangki air yang hanya memiliki satu permukaan antarmuka.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh suhu dan kontaminan terhadap tegangan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan $\sigma$ akibat pemanasan hingga nol di titik kritis serta peran deterjen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai dampak suhu atau penambahan surfaktan terhadap pembasahan dan pembentukan busa.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi mendekati linear penurunan $\sigma$ air terhadap $T$, sifat $\sigma = 0$ pada titik kritis ($373{,}95^\circ\text{C}$ untuk air), efek pengotoran minyak/sabun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai acuan air NIST: $0{,}0756\ \text{N/m}$ ($0^\circ\text{C}$), $0{,}0728\ \text{N/m}$ ($20^\circ\text{C}$), $0{,}0589\ \text{N/m}$ ($100^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan data tabel suhu operasional; untuk larutan surfaktan selalu rujuk nilai terukur konsentrasi tertentu karena kurva melandai di atas CMC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan $\sigma$ air sebesar $19\%$ dari $20^\circ\text{C}$ ke $100^\circ\text{C}$ memudahkan pembasahan pada pencucian panas namun menurunkan tinggi kapiler hampir seperlima. Latihan: taksir $\sigma$ air pada $50^\circ\text{C}$ dengan interpolasi linear dari $20^\circ\text{C}$ dan $100^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran Marangoni akibat gradien termal permukaan dibahas hanya sebagai catatan fenomenologis.</p>
  <h4>Keterkaitan</h4>
  <p>Data $\sigma(T)$ langsung digunakan dalam evaluasi kapilaritas air panas di Bab 14B. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\sigma$ air murni laboratorium ($72{,}8\ \text{mN/m}$) untuk air limbah industri yang mengandung surfaktan.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Weber dan peran relatif inersia lawan kapilaritas</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan gaya tegangan permukaan mendominasi dibanding momentum aliran tetesan atau jet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung bilangan Weber pada sistem semprotan nozel dan aliran mikro.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\text{We} = \rho V^2 L / \sigma$, arti $\text{We} \ll 1$ (dominasi kapilaritas) vs $\text{We} \gg 1$ (dominasi inersia/pecahnya tetesan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Weber $\text{We} = \rho V^2 L / \sigma$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kecepatan relatif $V$, ukuran karakteristik $L$ (biasanya diameter tetesan atau nozel), serta $\rho$ dan $\sigma$ aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tetesan air ($\rho = 998{,}2$, $\sigma = 0{,}0728$) berdiameter $D = 1\ \text{mm}$ bergerak $V = 10\ \text{m/s}$ menghasilkan $\text{We} = 998{,}2(100)(0{,}001)/0{,}0728 = 1.371$, jauh di atas batas pecah sehingga tetesan rentan teratomisasi. Latihan: hitung $\text{We}$ pada $V = 0{,}2\ \text{m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Atomisasi semprotan bahan bakar dalam ruang bakar dibahas lebih lanjut pada rumpun Motor Bakar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan analisis tak berdimensi bagi bilangan Reynolds pada Bab 16A dan Buku 06. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter tabung besar sebagai $L$ saat mengevaluasi kestabilan tetesan kecil di udara.</p>
  </details>
  <details>
  <summary><h3>E. Metode dasar pengukuran tegangan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan teknik cincin Du Noüy, pelat Wilhelmy, dan analisis bentuk tetesan gantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih instrumen tensiometer yang sesuai untuk cairan murni maupun larutan surfaktan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip gaya tarik maksimum cincin platina, gaya pelat vertikal basah sempurna, dan pendant drop optik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pelat Wilhelmy ideal ($\theta = 0$): $F = \sigma \cdot P_{\text{basah}} = 2\sigma(w + t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan peralatan kaca dan cincin platina bebas lemak (pembersihan nyala), baca gaya tepat sebelum film pecah, dan terapkan faktor koreksi geometri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat platina lebar $w = 20\ \text{mm}$ dan tebal $t = 0{,}1\ \text{mm}$ ($P_{\text{basah}} = 0{,}0402\ \text{m}$) yang dicelupkan ke air murni $20^\circ\text{C}$ mengalami gaya tarik ke bawah $F = 0{,}0728 \times 0{,}0402 = 2{,}93\ \text{mN}$. Latihan: sebutkan satu keunggulan metode pendant drop untuk sampel bersuhu tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori faktor koreksi Huh–Mason lengkap untuk cincin Du Noüy dirujuk ke manual instrumen standar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman instrumen laboratorium bersama viskometer pada Bab 12. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh cincin platina dengan tangan kosong sehingga kontaminasi lemak menurunkan angka bacaan air hingga $15\ \text{mN/m}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kapilaritas, Sudut Kontak, dan Kenaikan Kolom Cair</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan keseimbangan tiga fase padat–cair–gas, pembasahan permukaan, dan perhitungan tinggi naik/turun kolom cairan di tabung sempit.</p>
  <details>
  <summary><h3>A. Keseimbangan Young dan sudut kontak pembasahan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan hidrofilisitas atau hidrofobisitas permukaan melalui sudut pertemuan meniskus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan cairan pembasah ($\theta < 90^\circ$) dari non-pembasah ($\theta > 90^\circ$).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Young pada padatan datar ideal, energi antarmuka $\sigma_{sg}, \sigma_{sl}, \sigma_{lg}$, contoh air–kaca vs raksa–kaca.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Young: $\cos\theta = (\sigma_{sg} - \sigma_{sl})/\sigma_{lg}$; sudut kontak $\theta$ diukur melalui fase cair.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai $\theta$: jika $\theta = 0^\circ$ pembasahan sempurna; $0^\circ < \theta < 90^\circ$ membasahi sebagian (meniskus cekung); $\theta > 90^\circ$ tidak membasahi (meniskus cembung).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air murni pada kaca bersih memiliki $\theta \approx 0^\circ$, pada polimer PTFE (Teflon) $\theta \approx 110^\circ$, sedangkan air raksa pada kaca $\theta \approx 130^\circ\text{–}140^\circ$. Latihan: jelaskan efek kekasaran permukaan terhadap sudut kontak tampak secara singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Histeresis sudut kontak maju/mundur pada permukaan mikro-berpola tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter langsung dalam rumus tinggi kenaikan kapiler Subbab 14B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut kontak melalui fase udara alih-alih fase cair sehingga nilai sudut tertukar suplemen ($180^\circ - \theta$).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rumus kenaikan dan penurunan kapiler tabung</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan gaya tegangan permukaan vertikal terhadap berat kolom cairan di dalam tabung silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung tinggi kenaikan air atau penurunan raksa dalam pipa kapiler.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan $\sigma (2\pi R)\cos\theta = \rho g (\pi R^2 h)$, berlakunya tanda negatif untuk raksa, dan syarat $R$ kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi kapiler $h = \frac{2\sigma\cos\theta}{\rho g R} = \frac{4\sigma\cos\theta}{\rho g D}$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $D$ atau $R$ dalam meter, $\theta$ sesuai pasangan cairan–dinding, dan nilai $\sigma$ serta $\rho$ sesuai suhu uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air $20^\circ\text{C}$ ($\sigma = 0{,}0728$, $\rho = 998{,}2$, $\theta = 0^\circ$) di tabung kaca $D = 1{,}0\ \text{mm}$ naik setinggi $h = 4(0{,}0728)/(998{,}2 \times 9{,}81 \times 0{,}001) = 0{,}0297\ \text{m}$ ($29{,}7\ \text{mm}$). Raksa ($\sigma = 0{,}485$, $\rho = 13.546$, $\theta = 130^\circ$) di tabung sama turun $h = -9{,}39\ \text{mm}$. Latihan: hitung $h$ air pada $D = 0{,}2\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi meniskus berbentuk segmen bola hanya akurat bila diameter tabung cukup kecil (bilangan Bond kecil).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rekomendasi diameter minimum tabung manometer di Buku 02. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif $\cos(130^\circ)$ sehingga mengira air raksa juga naik di dalam pipa kaca sempit.</p>
  </details>
  <details>
  <summary><h3>C. Kapilaritas di antara dua pelat sejajar sempit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kenaikan kapiler celah datar terhadap tabung silinder berdiameter sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung kenaikan cairan di celah retakan atau antara dua kaca mikroskop.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan gaya sepanjang dua sisi pelat $2L\sigma\cos\theta = \rho g (w L h)$, rasio tinggi 1:2 dibanding tabung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi celah sejajar $h = \frac{2\sigma\cos\theta}{\rho g w}$ (m), dengan $w$ jarak antar-pelat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa lebar $L$ saling meniadakan; evaluasi $h$ memakai jarak celah $w$ dalam meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air $20^\circ\text{C}$ ($\theta = 0^\circ$) di antara dua pelat kaca berjarak $w = 1{,}0\ \text{mm}$ naik setinggi $h = 2(0{,}0728)/(998{,}2 \times 9{,}81 \times 0{,}001) = 14{,}9\ \text{mm}$ — tepat separuh dari tabung $D = 1{,}0\ \text{mm}$. Latihan: hitung $w$ yang menghasilkan kenaikan $50\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Celah meruncing berbentuk baji (*wedge*) dengan profil permukaan hiperbolik hanya dicatat sebagai latihan konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna saat memahami rembesan cairan pelumas melalui celah segel statis. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jarak celah $w$ menghasilkan kenaikan yang persis sama dengan diameter tabung $D = w$.</p>
  </details>
  <details>
  <summary><h3>D. Panjang kapiler dan bilangan Bond</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas ukuran sistem ketika gaya gravitasi mengalahkan atau kalah dari gaya tegangan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan kapan efek kapilaritas boleh diabaikan dalam perancangan pipa dan tangki.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang kapiler $\ell_c = \sqrt{\sigma/(\rho g)}$, bilangan Bond $\text{Bo} = \rho g L^2 / \sigma$, batas desain manometer ($D \ge 10\ \text{mm}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kapiler $\ell_c$ (m); bilangan Bond $\text{Bo} = (L/\ell_c)^2$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\ell_c$ untuk cairan kerja (air $\approx 2{,}7\ \text{mm}$). Jika $L \gg \ell_c$ ($\text{Bo} \gg 1$), gravitasi mendominasi dan efek kapiler umumnya kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa air berdiameter $D = 50\ \text{mm}$ memberi $\text{Bo} = 998{,}2(9{,}81)(0{,}05)^2/0{,}0728 = 336$, sedangkan tinggi kapiler hanya $0{,}59\ \text{mm}$ (dapat diabaikan untuk pipa industri). Latihan: hitung $\ell_c$ untuk etanol ($\sigma = 0{,}022\ \text{N/m}$, $\rho = 789\ \text{kg/m}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perilaku fluida dalam mikrogravitasi ($\text{Bo} \approx 0$) di wahana antariksa berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kriteria jelas untuk menghindari kesalahan koreksi manometer di Buku 02. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus kenaikan kapiler bola pada pipa berdiameter $5\ \text{cm}$ tanpa menyadari bentuk meniskusnya tidak lagi sferis.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan dan mitigasi kesalahan kapilaritas pada manometer</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengatasi bias pembacaan kolom air dan raksa pada alat ukur tekanan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan batas diameter minimum tabung U atau menerapkan koreksi meniskus.</p>
  <h4>Poin bahasan</h4>
  <p>Pembacaan titik tengah meniskus, keseimbangan dua kaki tabung berdiameter identik, serta batas rekomendasi $D \ge 10\text{–}12\ \text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabung-U berdiameter identik $D_1 = D_2$, efek kapiler saling meniadakan ($\Delta h_{\text{kap}} = 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabung berdiameter seragam minimal $10\ \text{mm}$ bila cairan murni; bila terpaksa sempit dan tidak simetris, koreksi nilai $h$ menggunakan tabel atau rumus Subbab 14B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manometer diferensial air–udara menggunakan satu kaki $D_1 = 2\ \text{mm}$ ($h_1 = 14{,}9\ \text{mm}$) dan satu kaki $D_2 = 10\ \text{mm}$ ($h_2 = 3{,}0\ \text{mm}$) menimbulkan galat nol sebesar $11{,}9\ \text{mm}$ air ($\approx 117\ \text{Pa}$). Latihan: hitung galat tersebut bila digunakan air raksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rangkaian pengukuran tekanan gauge dan diferensial lengkap menjadi topik inti Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Buku 01 (sifat fluida) menuju Buku 02 (hidrostatika dan manometer). Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun reservoir manometer lebar yang disambung ke tabung kaca $2\ \text{mm}$ tanpa mengoreksi offset kenaikan kapiler.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tekanan Uap, Penguapan, dan Pengantar Kavitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesetimbangan fasa cair–uap melalui tekanan jenuh serta kriteria awal terjadinya kavitasi yang merusak mesin fluida.</p>
  <details>
  <summary><h3>A. Definisi tekanan uap jenuh dan ketergantungan suhu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesetimbangan laju penguapan dan kondensasi pada permukaan cairan dalam wadah tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca dan membandingkan tekanan uap air, bensin, dan refrigeran terhadap suhu kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva saturasi $p_v(T)$, pendidihan saat $p_{\text{lokal}} \le p_v$, serta lonjakan curam $p_v$ air pada suhu $20\text{–}100^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan uap jenuh $p_v$ (Pa mutlak) adalah tekanan minimum untuk mencegah cairan mendidih pada suhu $T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai $p_v$ mutlak dari tabel NIST sesuai suhu cairan setempat; jangan membandingkannya langsung dengan tekanan gauge sebelum menambahkan $p_{\text{atm}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air memiliki $p_v = 2{,}34\ \text{kPa}$ pada $20^\circ\text{C}$, $12{,}35\ \text{kPa}$ pada $50^\circ\text{C}$, dan $101{,}3\ \text{kPa}$ pada $100^\circ\text{C}$. Jadi air $50^\circ\text{C}$ sudah mendidih bila tekanan absolut turun ke $-89\ \text{kPa}$ gauge! Latihan: cari suhu didih air di puncak gunung ($p_{\text{atm}} = 70\ \text{kPa}$) dengan tabel NIST.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan entalpi penguapan dan siklus Rankine masuk wilayah rumpun Termodinamika Teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama syarat pencegahan kavitasi pada Subbab 15C. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tekanan uap mutlak ($2{,}34\ \text{kPa}$) dengan tekanan gauge negatif tanpa menyamakan basis tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Clausius–Clapeyron dan perkiraan Antoine</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi tekanan uap jenuh pada suhu antara memakai korelasi eksponensial ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung perkiraan $p_v$ cairan organik murni dalam rentang suhu operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk Clausius–Clapeyron linear $\ln(p_2/p_1) = -(\Delta H_{\text{vap}}/R_u)(1/T_2 - 1/T_1)$ dan persamaan Antoine $\log_{10} p_v = A - B/(T + C)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalor penguapan molar $\Delta H_{\text{vap}}$ (J/mol); suhu $T$ wajib dalam Kelvin untuk Clausius–Clapeyron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Antoine dengan konstanta sesuai satuan spesifiknya (biasanya mmHg atau bar dan $^\circ\text{C}$) serta periksa rentang suhu sahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air memiliki $\Delta H_{\text{vap}} \approx 40{,}65\ \text{kJ/mol}$ di sekitar $100^\circ\text{C}$. Dengan $p_1 = 101{,}3\ \text{kPa}$ pada $373{,}15\ \text{K}$, prediksi di $353{,}15\ \text{K}$ ($80^\circ\text{C}$) memberi $p_2 = 48{,}4\ \text{kPa}$ (nilai tabel akurat $47{,}4\ \text{kPa}$). Latihan: sebutkan penyebab galat kecil $2\%$ tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Campuran multi-komponen seperti bensin memerlukan analisis kurva distilasi dan tekanan uap Reid (RVP).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis bahaya penguapan cairan panas pada studi kasus Bab 18. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan Clausius–Clapeyron dengan $\Delta H_{\text{vap}}$ konstan akurat dari titik beku hingga titik kritis.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme kavitasi: pembentukan dan keruntuhan gelembung uap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan erosi pitting permukaan logam akibat runtuhnya gelembung uap di zona bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menguraikan tahapan terjadinya kavitasi serta membedakannya dari udara terlarut (*aeration*).</p>
  <h4>Poin bahasan</h4>
  <p>Zona tekanan rendah lokal, pertumbuhan gelembung pada inti nukleasi, ledakan ke dalam (*implosion*) asimetris membentuk *microjet*, suara berderak, getaran, dan erosi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan kavitasi $\sigma_c = (p_{\infty} - p_v) / (\frac{1}{2}\rho V^2)$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tekanan absolut minimum di sistem terhadap $p_v(T)$. Jika $p_{\min} \le p_v$, risiko kavitasi tinggi; evaluasi pula indeks $\sigma_c$ terhadap nilai kritis alat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air $20^\circ\text{C}$ ($p_v = 2{,}34\ \text{kPa}$) mengalir di sekitar sudu dengan $p_\infty = 100\ \text{kPa}$ dan $V = 12\ \text{m/s}$ memberi $\sigma_c = (100.000 - 2.340)/(0{,}5 \times 998{,}2 \times 144) = 1{,}36$. Jika kecepatan naik menjadi $20\ \text{m/s}$, $\sigma_c$ anjlok ke $0{,}49$ dan rawan kavitasi. Latihan: jelaskan efek pemanasan air ke $60^\circ\text{C}$ terhadap $\sigma_c$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kurva NPSH detail dan desain impeler pompa anti-kavitasi dibahas dalam rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung sifat $p_v$ (Bab 15A) dan $\sigma$ (Bab 13B) dengan batas operasional pompa. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kavitasi hanya terjadi ketika fluida mendidih secara menyeluruh karena panas, padahal sering terjadi pada air dingin di zona kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Penguapan dan pelepasan gas terlarut pada sistem tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gelembung udara yang keluar akibat penurunan tekanan dari uap cairan itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali gejala *outgassing* dan mencegah kehilangan prime pada pipa isap.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Henry kelarutan gas dalam cairan, titik jenuh udara dalam air/oli, serta dampak pada kinerja dan pengukuran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada hukum Henry sederhana, kelarutan gas $C = k_H p_{\text{gas}}$ sebanding dengan tekanan parsial gas di atas permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila muncul gelembung pada tekanan jauh di atas $p_v(T)$, periksa kemungkinan pelepasan udara terlarut atau kebocoran udara pada sambungan isap vakum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air jenuh udara pada $101\ \text{kPa}$ yang dialirkan ke ruang bertekanan $30\ \text{kPa}$ absolut melepaskan sekitar $70\%$ udara terlarutnya meskipun suhunya masih $20^\circ\text{C}$ ($p_v = 2{,}34\ \text{kPa}$). Latihan: sebutkan dua bahaya gelembung gas bebas bagi pembacaan rapat massa tabung-U.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan degasser industri dan penyerapan gas menara berpacking tidak dicakup di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan penurunan modulus bulk efektif pada Bab 5C. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pasti ada kavitasi uap setiap kali terlihat gelembung di pipa isap pompa, tanpa memeriksa apakah itu kebocoran udara luar.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria keselamatan operasional dan pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan praktis memilih suhu operasi dan tekanan minimum untuk menghindari pendidihan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun margin keamanan tekanan kerja terhadap $p_v$ pada sistem fluida teknik.</p>
  <h4>Poin bahasan</h4>
  <p>Margin tekanan terhadap $p_v$, pilihan fluida bertitik didih tinggi, pengendalian suhu maksimum tangki, serta pemantauan kebisingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin kavitasi praktis: $p_{\text{abs,min}} > p_v(T_{\max}) + \Delta p_{\text{margin}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan suhu operasi terburuk (musim panas atau beban puncak), baca $p_v(T_{\max})$, tambahkan margin aman (atau kurangi tinggi isap), lalu verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem pendingin air diijinkan bekerja hingga $80^\circ\text{C}$ ($p_v = 47{,}4\ \text{kPa}$). Agar terhindar dari pendidihan lokal dekat dinding panas, tekanan absolut minimum saluran isap dijaga di atas $100\ \text{kPa}$ (bukan vakum). Latihan: hitung margin tekanan bila tangki beroperasi di tekanan absolut $120\ \text{kPa}$ pada $60^\circ\text{C}$ ($p_v = 19{,}9\ \text{kPa}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis struktur ketahanan erosi material logam paduan (seperti baja tahan karat dupleks) berada di rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam audit fluida kerja sistem termal pada Bab 18B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain margin kavitasi berdasarkan suhu rata-rata $25^\circ\text{C}$ padahal saat beban penuh fluida mencapai $75^\circ\text{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Bilangan Reynolds sebagai Penunjuk Rezim Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bilangan Reynolds sebagai puncak aplikasi sifat $\rho$, $\mu$, dan $\nu$ untuk membedakan rezim laminar, transisi, dan turbulen.</p>
  <details>
  <summary><h3>A. Arti fisik rasio gaya inersia terhadap gaya viskos</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan makna fisis bilangan tak berdimensi terpenting dalam mekanika fluida teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\text{Re}$ dari kombinasi $(\rho, V, D, \mu)$ maupun $(V, D, \nu)$.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk $\text{Re} = \rho V D / \mu = V D / \nu$; interpretasi aliran sangat lambat (Stokes), laminar teratur, dan turbulen berpusaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds $\text{Re} = \frac{\rho V D}{\mu} = \frac{V D}{\nu}$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh masukan ke satuan SI dasar (m, m/s, $\text{kg/m}^3$, $\text{Pa}\cdot\text{s}$ atau $\text{m}^2/\text{s}$), lalu periksa bahwa hasil benar-benar tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air $20^\circ\text{C}$ ($\nu = 1{,}004\times 10^{-6}\ \text{m}^2/\text{s}$) mengalir $V = 0{,}04\ \text{m/s}$ dalam pipa $D = 0{,}05\ \text{m}$ menghasilkan $\text{Re} = 1.992$ (laminar). Jika $V = 0{,}5\ \text{m/s}$, $\text{Re} = 24.900$ (turbulen). Latihan: hitung kecepatan batas laminar untuk minyak ($\nu = 40\ \text{cSt}$) pada pipa $D = 25\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung faktor gesekan Darcy atau rugi head pipa; pembahasan penuh ada pada Buku 07–08.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh sifat $\rho$ (Bab 3), $\mu$, dan $\nu$ (Bab 6–7) ke dalam satu indeks rezim aliran. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari pipa alih-alih diameter sehingga nilai $\text{Re}$ menjadi separuh dari nilai standar tabel.</p>
  </details>
  <details>
  <summary><h3>B. Ambang rezim pada pipa, pelat datar, dan benda terendam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan panjang karakteristik dan nilai kritis $\text{Re}$ untuk geometri internal vs eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan rezim aliran pada pipa bundar, aliran di atas pelat, dan silinder/bola.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa bundar ($\text{Re}_{\text{cr}} \approx 2300$, turbulen penuh $> 4000$), pelat datar ($\text{Re}_{x,\text{cr}} \approx 5\times 10^5$), bola/silinder (pemisahan lapisan batas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang karakteristik $L_c$: diameter dalam $D$ untuk pipa bundar; jarak dari tepi depan $x$ untuk pelat datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih definisi $L_c$ dan ambang kritis sesuai jenis geometri aliran sebelum menyimpulkan status laminar atau turbulen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara $20^\circ\text{C}$ ($\nu = 1{,}51\times 10^{-5}\ \text{m}^2/\text{s}$) mengalir $V = 5\ \text{m/s}$ di atas pelat datar. Titik transisi terjadi di $x_{\text{cr}} = 5\times 10^5 \times 1{,}51\times 10^{-5} / 5 = 1{,}51\ \text{m}$. Latihan: hitung $\text{Re}_D$ untuk angin $10\ \text{m/s}$ melintasi tiang berdiameter $0{,}2\ \text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail struktur lapisan batas turbulen dan kurva koefisien drag $C_D$ lengkap dibahas pada Buku 09–10.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa pilihan $L_c$ menentukan perbandingan fisika yang sah pada Buku 06. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan ambang $\text{Re} = 2300$ milik pipa bundar untuk aliran udara di atas sayap pelat datar.</p>
  </details>
  <details>
  <summary><h3>C. Diameter hidraulik untuk saluran tidak bundar</h3></summary>
  <p><strong>Catatan:</strong> Memperluas penggunaan bilangan Reynolds ke saluran persegi, anulus, dan penampang terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung diameter hidraulik $D_h$ dan menentukan rezim aliran saluran non-sirkular.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $D_h = 4A/P_w$, verifikasi kembali ke lingkaran ($D_h = D$), persegi sisi $a$ ($D_h = a$), dan anulus ($D_h = D_o - D_i$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter hidraulik $D_h = \frac{4 A_c}{P_w}$ (m), dengan $A_c$ luas penampang aliran dan $P_w$ keliling basah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A_c$ dan $P_w$ (hanya dinding yang bersentuhan dengan fluida), evaluasi $D_h$, lalu substitusikan ke $\text{Re} = VD_h/\nu$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara persegi panjang $0{,}4\ \text{m} \times 0{,}2\ \text{m}$ memiliki $A_c = 0{,}08\ \text{m}^2$ dan $P_w = 1{,}2\ \text{m}$, sehingga $D_h = 0{,}267\ \text{m}$. Pada $V = 3\ \text{m/s}$ udara $20^\circ\text{C}$, $\text{Re} = 53.000$ (turbulen). Latihan: hitung $D_h$ untuk pipa anulus $D_o = 60\ \text{mm}$ dan $D_i = 40\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk saluran laminar berasio aspek ekstrem ($a/b > 4$), faktor gesekan memerlukan koreksi geometri khusus (Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Berguna saat menghitung rezim pada sistem pendingin atau penukar panas di Bab 18B. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang permukaan bebas air terbuka ke dalam keliling basah $P_w$ sehingga $D_h$ terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Zona transisi dan kepekaan terhadap gangguan masuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa angka $\text{Re} = 2300$ bukan dinding kaku yang langsung mengacak aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan ketidakpastian rezim di antara $\text{Re} = 2300\text{–}4000$ dalam perancangan.</p>
  <h4>Poin bahasan</h4>
  <p>Aliran laminar bertahan di atas $\text{Re} = 2300$ pada laboratorium sangat halus, namun di pipa industri turbulensi muncul akibat kekasaran dan getaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang transisi pipa bundar lazim: $2300 \le \text{Re} \le 4000$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil hitung jatuh di zona transisi, evaluasi batas aman konservatif (biasanya dengan mengasumsikan perilaku turbulen untuk perkiraan rugi gesekan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: debit pompa yang menghasilkan $\text{Re} = 3.100$ berada di zona transisi; ketidakpastian prediksi rugi tekanan bisa mencapai lebih dari dua kali lipat antara asumsi laminar vs turbulen. Latihan: sebutkan dua gangguan praktis yang mempercepat transisi menuju turbulen.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori kestabilan hidrodinamik linear Orr–Sommerfeld berada di luar ruang lingkup buku dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas model dan ketidakpastian pada Bab 19B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tepat di $\text{Re} = 2301$ aliran tiba-tiba berubah seragam menjadi turbulen penuh seperti di $\text{Re} = 10^5$.</p>
  </details>
  <details>
  <summary><h3>E. Bilangan Reynolds umum (Metzner–Reed) untuk fluida hukum pangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengeneralisasi kriteria transisi aliran pipa bagi fluida non-Newtonian pseudoplastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $\text{Re}_{\text{MR}}$ untuk menentukan rezim aliran suspensi dan pasta.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\text{Re}_{\text{MR}} = \frac{\rho V^{2-n} D^n}{8^{n-1} K \left(\frac{3n+1}{4n}\right)^n}$, reduksi kembali ke $\rho VD/\mu$ saat $n=1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks aliran $n$ dan konsistensi $K$ ($\text{Pa}\cdot\text{s}^n$) dari Bab 10A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $n=1$ mengembalikan $\text{Re}$ Newtonian. Evaluasi transisi laminar fluida *shear-thinning* bergeser sedikit di atas $2300$ (mendekati $2300 + 400(1-n)$ hingga $3000$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fluida hukum pangkat ($\rho = 1050$, $K = 0{,}5\ \text{Pa}\cdot\text{s}^{0,6}$, $n = 0{,}6$) mengalir $V = 1{,}0\ \text{m/s}$ dalam pipa $D = 0{,}05\ \text{m}$. Penyebut $8^{-0,4}(0{,}5)(2{,}8/2{,}4)^{0,6} = 0{,}239$, pembilang $1050(1)(0{,}05^{0,6}) = 174{,}0$, sehingga $\text{Re}_{\text{MR}} = 728$ (laminar). Latihan: uji rumus pada $n=1$, $K=\mu$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis penurunan tekanan Bingham penuh memakai bilangan Hedström dirujuk ke literatur khusus aliran lumpur.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan materi model reologi Bab 10A dengan klasifikasi rezim Bab 16A. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan viskositas tampak pada laju geser sembarang alih-alih $\text{Re}_{\text{MR}}$ sehingga salah menilai rezim laminar/turbulen.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh suhu operasional terhadap pergeseran bilangan Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemanasan cairan dapat mengubah aliran laminar menjadi turbulen tanpa mengubah kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi pergeseran rezim saat sistem dipanaskan dari kondisi startup dingin ke operasi penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan drastis $\text{Re}$ cairan akibat penurunan $\nu(T)$; penurunan ringan $\text{Re}$ gas saat suhu naik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $\text{Re}_2 / \text{Re}_1 = \nu_1 / \nu_2$ pada geometri dan kecepatan konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $\text{Re}$ pada kedua titik suhu ekstrem (dingin dan panas) untuk memeriksa kemungkinan perpindahan rezim selama siklus kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air dalam pipa pada kecepatan tetap memiliki $\text{Re} = 1.900$ di suhu $20^\circ\text{C}$ ($\nu = 1{,}004\ \text{mm}^2/\text{s}$). Saat dipanaskan ke $60^\circ\text{C}$ ($\nu = 0{,}475\ \text{mm}^2/\text{s}$), $\text{Re}$ melompat menjadi $4.016$ dan berpindah ke rezim turbulen! Latihan: hitung rasio perubahan $\text{Re}$ udara bila suhu naik dari $20^\circ\text{C}$ ke $200^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung perubahan rugi kalor akibat transisi turbulen (domain Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali konsep ketergantungan suhu (Bab 8) pada contoh audit praktis Bab 18. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan jenis aliran sekali saja di suhu kamar $20^\circ\text{C}$ padahal fluida sistem bekerja pada $80^\circ\text{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sifat Fluida Campuran, Suspensi, dan Emulsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan pencampuran rapat massa dan viskositas bagi larutan cair, suspensi partikel padat encer, serta emulsi minyak–air.</p>
  <details>
  <summary><h3>A. Rapat massa campuran cairan ideal dan larutan biner</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rapat massa campuran berdasarkan fraksi volume maupun fraksi massa komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan $\rho_{\text{camp}}$ tanpa tertukar antara rata-rata aritmetika dan harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi volume aditif $V_{\text{tot}} = V_1 + V_2$; fraksi volume $\phi_i$ memakai rata-rata berbobot biasa, sedangkan fraksi massa $w_i$ memakai rata-rata harmonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa campuran: $\rho_{\text{camp}} = \sum \phi_i \rho_i = \left(\sum w_i / \rho_i\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan data awal berbentuk fraksi volume atau fraksi massa. Jika terjadi kontraksi pencampuran (seperti etanol–air), gunakan tabel eksperimen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: campuran $50\%$ massa air ($\rho = 998$) dan $50\%$ massa glikol ($\rho = 1113$) menghasilkan $\rho_{\text{camp}} = [0{,}5/998 + 0{,}5/1113]^{-1} = 1052{,}4\ \text{kg/m}^3$. Latihan: hitung $\rho_{\text{camp}}$ jika campurannya $50\%$ volume.</p>
  <h4>Batas Cakupan</h4>
  <p>Volume molar parsial non-ideal dan panas pencampuran kimia dibahas pada Termodinamika Larutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus campuran gas dari Bab 4B. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmetika $0{,}5(\rho_1 + \rho_2)$ ketika data yang diberikan adalah fraksi massa.</p>
  </details>
  <details>
  <summary><h3>B. Viskositas campuran cairan: aturan Kendall–Monroe dan Grunberg–Nissan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa viskositas campuran tidak dapat dijumlahkan secara linear biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menaksir viskositas campuran dua minyak atau bahan bakar menggunakan korelasi logaritmik.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan pencampuran logaritmik Arrhenius $\ln\mu_{\text{camp}} = \sum x_i \ln\mu_i$, serta penyimpangan positif/negatif akibat interaksi antarmolekul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi sederhana: $\ln \mu_m \approx \sum w_i \ln \mu_i$ (basis massa) atau basis fraksi volume untuk minyak mineral sejenis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua viskositas komponen ke satuan yang sama pada suhu uji yang identik, ambil logaritma natural, hitung jumlah berbobot, lalu eksponensialkan kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pencampuran $50\%$ massa oli encer ($10\ \text{mPa}\cdot\text{s}$) dan $50\%$ oli kental ($100\ \text{mPa}\cdot\text{s}$) memberi $\ln\mu_m = 0{,}5\ln 10 + 0{,}5\ln 100 = 3{,}454 \Rightarrow \mu_m = 31{,}6\ \text{mPa}\cdot\text{s}$ (bukan rata-rata linear $55\ \text{mPa}\cdot\text{s}$). Latihan: hitung hasil bila proporsinya $70\%$ encer dan $30\%$ kental.</p>
  <h4>Batas Cakupan</h4>
  <p>Campuran yang membentuk emulsi dua fase tidak mengikuti aturan logaritmik larutan homogen ini.</p>
  <h4>Keterkaitan</h4>
  <p>Praktis dipakai saat mengestimasi sifat campuran biodiesel–diesel sesuai lingkup ISO 3104. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan secara linear dua angka cSt sehingga prediksi viskositas campuran jauh terlalu kental.</p>
  </details>
  <details>
  <summary><h3>C. Viskositas suspensi encer: persamaan Einstein</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kenaikan viskositas cairan Newton ketika disisipi partikel padat bulat keras tak berinteraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung kenaikan viskositas suspensi encer pada fraksi volume padatan rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Einstein $\eta_s = \eta_0 (1 + 2{,}5\phi)$, syarat validitas $\phi < 0{,}02\text{–}0{,}05$, partikel bulat kaku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi volume padatan $\phi = V_{\text{padat}} / V_{\text{tot}}$; viskositas fase kontinu $\eta_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah konsentrasi massa partikel ke fraksi volume memakai rapat massa padatan dan cairan, cek $\phi < 0{,}05$, lalu evaluasi $\eta_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air $20^\circ\text{C}$ ($\eta_0 = 1{,}002\ \text{mPa}\cdot\text{s}$) dengan $\phi = 0{,}02$ partikel silika bulat menghasilkan $\eta_s = 1{,}002(1 + 2{,}5 \times 0{,}02) = 1{,}052\ \text{mPa}\cdot\text{s}$ ($+5\%$). Latihan: hitung $\eta_s$ pada $\phi = 0{,}04$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh dipakai pada suspensi pekat ($\phi > 0{,}1$) karena interaksi antarmuka dan tumbukan partikel tidak lagi dapat diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk persamaan suspensi pekat Krieger–Dougherty pada Subbab 17D. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor $2{,}5\phi$ pada lumpur padat $\phi = 0{,}40$ yang viskositas nyatanya melonjak puluhan kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Suspensi pekat dan persamaan Krieger–Dougherty</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan lonjakan tajam viskositas saat fraksi padatan mendekati batas pengepakan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi ambang batas *jamming* suspensi mineral atau pasta keramik.</p>
  <h4>Poin bahasan</h4>
  <p>Batas pengepakan acak $\phi_m \approx 0{,}63\text{–}0{,}64$ untuk bola seragam, viskositas intrinsik $[\eta] \approx 2{,}5$, perilaku asimtotik saat $\phi \to \phi_m$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Krieger–Dougherty: $\eta_s = \eta_0 (1 - \phi/\phi_m)^{-[\eta]\phi_m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $\phi < \phi_m$ dan gunakan $[\eta] \phi_m \approx 1{,}6$ untuk bola seragam atau nilai eksperimen bagi partikel pipih/tak beraturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\phi_m = 0{,}64$ dan $[\eta] = 2{,}5$ (eksponen $-1{,}6$), pada $\phi = 0{,}40$ diperoleh $\eta_s / \eta_0 = (1 - 0{,}40/0{,}64)^{-1,6} = 4{,}80$; saat $\phi = 0{,}55$, rasio melonjak menjadi $22{,}9$. Latihan: hitung $\eta_s/\eta_0$ pada $\phi = 0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi ukuran partikel bimodal yang menaikkan $\phi_m$ dibahas secara lebih khusus di rekayasa serbuk dan keramik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa lumpur bor dan bubur beton berkepekatan tinggi memerlukan pengujian reometer (Bab 12). Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sedikit penambahan padatan dari $50\%$ ke $55\%$ hanya menaikkan viskositas sebesar $10\%$ secara linear.</p>
  </details>
  <details>
  <summary><h3>E. Emulsi cair–cair dan perubahan viskositas terhadap ukuran droplet</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan emulsi minyak-dalam-air (O/W) terhadap air-dalam-minyak (W/O) serta pengaruh surfaktan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi dampak fraksi volume terdispersi dan inversi fasa pada viskositas emulsi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi fasa kontinu vs terdispersi, rumus Taylor pengantar untuk droplet cair, stabilitas terhadap koalesensi, serta inversi fasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas emulsi mengikuti tren dominan fasa kontinu ketika $\phi$ kecil, namun berperilaku *shear-thinning* pada $\phi > 0{,}3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi fasa kontinu terlebih dahulu (misal uji kelarutan dalam air), ukur ukuran rata-rata droplet, lalu terapkan model viskositas sesuai fraksi terdispersinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: emulsi $20\%$ air dalam minyak (W/O) masih mendekati viskositas minyak pekat, sedangkan inversi menjadi $20\%$ minyak dalam air (O/W) menurunkan viskositas drastis mendekati air encer. Latihan: sebutkan dampak mengecilkan diameter droplet rata-rata pada fraksi volume tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Termodinamika kestabilan koloid DLVO dan pengujian *zeta potential* berada di ranah Kimia Koloid.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat antarmuka (Bab 13) dengan perilaku non-Newtonian suspensi/emulsi (Bab 9). Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan sifat fluida emulsi semata-mata berdasarkan komponen yang memiliki viskositas paling tinggi tanpa melihat mana fasa kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Rekayasa: Pemilihan Fluida dan Audit Sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep sifat fluida ke dalam enam kasus evaluasi praktis lintas disiplin teknik mesin.</p>
  <details>
  <summary><h3>A. Audit sifat pelumas sistem permesinan industri</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kecocokan kelas ISO VG, indeks viskositas, dan perubahan suhu operasi bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi apakah pelumas terpilih memenuhi batas viskositas saat startup dingin maupun beban puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi $\nu_{40}$, $\nu_{100}$, konversi ke $\eta$, pengecekan VI, dan pengaruh tekanan pada kontak lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat operasional lazim bantalan: $\nu_{\text{min}} \le \nu(T_{\text{operasi}}) \le \nu_{\text{max}}$ sesuai manual pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan rentang suhu start dan kerja, konversi kode ISO VG ke $\text{mm}^2/\text{s}$, evaluasi dengan Walther (Bab 8F), lalu bandingkan dengan batas bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan menuntut $\nu$ antara $12\text{–}35\ \text{cSt}$ pada $60^\circ\text{C}$. Oli ISO VG 46 ($\nu_{40}=46$, $\nu_{100}=6{,}8$) memberi taksiran $\approx 17{,}5\ \text{cSt}$ pada $60^\circ\text{C}$ sehingga memenuhi syarat. Latihan: periksa apakah ISO VG 100 terlalu kental di $60^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan tebal film pelumas minimum EHL lengkap diserahkan ke rumpun Perancangan Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3C, Bab 7B–C, dan Bab 8D–F. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih oli semata-mata berdasarkan viskositas suhu ruang tanpa mengecek nilainya pada suhu kerja bantalan $60\text{–}80^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Audit fluida pendingin berbasis campuran air–etilen glikol</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kompromi antara titik beku, kenaikan viskositas, dan risiko kavitasi pada radiator/chiller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan sifat termofisika larutan glikol $30\%$ dan $50\%$ terhadap air murni.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan $\rho$ dan $\mu$ larutan glikol, penurunan $\text{Re}$ pada debit sama, serta margin tekanan uap pada suhu puncak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio viskositas larutan 50% etilen glikol terhadap air pada $20^\circ\text{C}$ dapat mencapai sekitar $3{,}8$ kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\rho_{\text{camp}}$ dan $\mu_{\text{camp}}$ pada suhu kerja terendah dan tertinggi, evaluasi $\text{Re}$, lalu periksa margin $p_{\text{abs}} - p_v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti air murni ($\mu = 1{,}00\ \text{mPa}\cdot\text{s}$) dengan larutan etilen glikol $50\%$ ($\mu \approx 3{,}8\ \text{mPa}\cdot\text{s}$, $\rho \approx 1070\ \text{kg/m}^3$) menurunkan $\text{Re}$ hingga $72\%$ pada kecepatan alir tetap! Latihan: sebutkan dampak penurunan $\text{Re}$ tersebut terhadap rezim saluran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung laju perpindahan kalor konveksi pipa radiator secara kuantitatif (domain Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan metode campuran Bab 17A, kavitasi Bab 15E, dan pergeseran $\text{Re}$ Bab 16F. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data $\mu$ air murni saat merancang pompa sistem pendingin yang sebenarnya diisi larutan glikol pekat.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi aliran bahan pangan dan pasta non-Newtonian</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kurva laboratorium saus atau pasta menjadi parameter model dan cek rezim pemompaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung viskositas tampak pada laju geser pipa dan memeriksa nilai $\text{Re}_{\text{MR}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan model Herschel–Bulkley vs hukum pangkat, estimasi laju geser dinding pipa ($\approx 8V/D$ Newton), serta penentuan rezim.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran awal laju geser dinding aliran laminar pipa Newtonian $\dot{\gamma}_w = 8V/D$ ($\text{s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\dot{\gamma}_w$ perkiraan, evaluasi $\eta_a$ dari model reologi yang cocok pada Bab 10, periksa kemungkinan tiksotropi, lalu hitung $\text{Re}_{\text{MR}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasta ($\rho = 1100$, $K = 4{,}0\ \text{Pa}\cdot\text{s}^{0,5}$, $n = 0{,}5$) mengalir $V = 0{,}5\ \text{m/s}$ dalam pipa sanitasi $D = 0{,}05\ \text{m}$ ($\dot{\gamma}_w \approx 80\ \text{s}^{-1}$). Viskositas tampak $\eta_a \approx 0{,}447\ \text{Pa}\cdot\text{s}$ dan $\text{Re}_{\text{MR}} < 100$ (laminar kental). Latihan: hitung perubahan $\eta_a$ bila kecepatan dinaikkan dua kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan pompa sanitasi dan sertifikasi keamanan pangan (FDA/BPOM) tidak termasuk cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9, Bab 10, Bab 11E, dan Bab 16E. Sumber: Mezger (2020) [S-4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji pasta kental di satu kecepatan rendah ($5\ \text{rpm}$) lalu memasukkan angka itu untuk memperkirakan kerja pompa di laju geser tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Audit udara tekan dan gas pada kondisi operasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hukum gas nyata, kelembapan, dan koreksi Sutherland dalam perhitungan sifat gas industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan paket sifat ($\rho, \mu, \nu, c, \text{Ma}$) terpadu bagi desain sistem udara tekan.</p>
  <h4>Poin bahasan</h4>
  <p>Cek faktor kompresibilitas $Z$, koreksi uap air, perhitungan $\mu(T)$ Sutherland, dan verifikasi asumsi tak mampat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket sifat terpadu pada titik operasi $(p_{\text{abs}}, T)$: $\rho, \mu, \nu = \mu/\rho, c = \sqrt{kRT}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_R$ dan $p_R$ untuk memastikan $Z \approx 1$ (atau koreksi), hitung $\mu$ Sutherland, periksa cepat rambat bunyi $c$, lalu cek $\text{Ma}$ kecepatan aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara kering bertekanan $800\ \text{kPa}$ absolut pada $50^\circ\text{C}$ ($323{,}15\ \text{K}$) memiliki $\rho = 8{,}62\ \text{kg/m}^3$, $\mu = 1{,}96 \times 10^{-5}\ \text{Pa}\cdot\text{s}$, $\nu = 2{,}27 \times 10^{-6}\ \text{m}^2/\text{s}$, dan $c = 360{,}4\ \text{m/s}$. Latihan: hitung $\text{Re}$ bila udara mengalir $15\ \text{m/s}$ dalam pipa $D = 40\ \text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sizing kompresor, pengering udara, dan tangki penerima berada di rumpun lain.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4A–F, Bab 5D–E, dan Bab 8C. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $\nu$ udara atmosfer ($15{,}1\ \text{cSt}$) untuk udara bertekanan $8\ \text{bar}$ yang $\nu$-nya hampir delapan kali lebih kecil.</p>
  </details>
  <details>
  <summary><h3>E. Desain fluida kerja untuk sistem saluran mikro (microfluidics)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dominasi tegangan permukaan, kapilaritas, dan pemeriksaan ulang bilangan Knudsen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi sifat paling kritis pada saluran berdiameter di bawah $1\ \text{mm}$.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi $\text{Re}$ sangat kecil (laminar Stokes), bilangan Bond kecil ($\text{Bo} < 1$), tekanan Laplace besar, serta cek $\text{Kn}$ untuk gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada saluran $D = 100\ \mu\text{m}$, rasio luas permukaan terhadap volume ($4/D = 40.000\ \text{m}^{-1}$) sangat besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tiga angka tak berdimensi sekaligus: $\text{Kn}$ (kontinum), $\text{Re}$ (rezim laminar), dan $\text{Bo}$ atau $\text{We}$ (dominasi kapilaritas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir $V = 0{,}01\ \text{m/s}$ dalam kapiler $D = 100\ \mu\text{m}$ memberi $\text{Re} = 1{,}0$ (laminar murni), $\text{Bo} = 0{,}0013$ (kapilaritas mengalahkan gravitasi), dan tekanan kapiler pembasahan penuh $2{,}91\ \text{kPa}$. Latihan: hitung $\text{Kn}$ gas udara pada saluran selebar $1\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena elektro-osmotik dan fabrikasi chip PDMS berada di luar lingkup teknik mesin dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 1C, Bab 13B, Bab 14D, dan Bab 16A. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek gelembung mikro yang tersangkut di saluran sempit karena menganggap $\Delta p$ kapiler hanya beberapa pascal.</p>
  </details>
  <details>
  <summary><h3>F. Audit komparatif sifat untuk pemilihan fluida uji laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fluida model terbaik agar simulasi skala laboratorium mewakili kondisi prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyeimbangkan faktor rapat massa, viskositas, keselamatan, dan kestabilan suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pemilihan cairan uji (air, gliserol–air, minyak silikon), keamanan bahan, ketersediaan data NIST, dan stabilitas non-korosif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio viskositas kinematik target $\nu_{\text{model}} / \nu_{\text{prototipe}}$ dipakai untuk menyamakan bilangan Reynolds.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rentang $\text{Re}$ target, pilih cairan yang aman dan mudah dikendalikan suhunya, lalu verifikasi $\rho$ dan $\mu$ aktual menggunakan prosedur Bab 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila percobaan meja memerlukan cairan transparan dengan $\nu \approx 10\ \text{mm}^2/\text{s}$ pada $20^\circ\text{C}$ untuk mempertahankan aliran laminar pada kecepatan nyaman, campuran air–gliserin sekitar $60\%$ massa cocok karena aman dan tak berbau. Latihan: sebutkan dua alasan mengapa minyak tanah kurang ideal di laboratorium terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum kesamaan skala dinamis penuh (model–prototipe) dibahas mendalam pada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 01 langsung menuju perancangan eksperimen pada Buku 06. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih fluida beracun atau mudah menguap tanpa menimbang bahwa cairan aman dengan $\nu$ setara tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Validasi Data Sifat Fluida dan Batas Penerapan Model</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa audit mandiri agar sifat fluida yang digunakan dalam perhitungan rekayasa bebas dari salah satuan, asumsi usang, atau ekstrapolasi liar.</p>
  <details>
  <summary><h3>A. Daftar periksa audit satuan dan dimensi sebelum kalkulasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap baris data masukan sifat fluida seragam sebelum dimasukkan ke rumus atau perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melakukan audit lima langkah untuk menangkap kesalahan satuan klasik (cP, cSt, gauge, $^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi SI dasar, verifikasi tekanan mutlak vs gauge, verifikasi suhu Kelvin vs Celsius, verifikasi $D$ vs $R$, dan verifikasi suhu pasangan $(\rho, \nu)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pasangan satuan rawan tertukar: $1\ \text{cP} = 10^{-3}\ \text{Pa}\cdot\text{s}$, $1\ \text{cSt} = 10^{-6}\ \text{m}^2/\text{s}$, $1\ \text{bar} = 10^5\ \text{Pa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap variabel input dengan satuan aslinya, ubah seluruhnya ke SI dasar, periksa konsistensi dimensi rumus, dan bandingkan hasil terhadap jangkar Bab 7E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit menemukan data input $\rho = 0{,}87\ \text{g/cm}^3$ dimasukkan sebagai $0{,}87\ \text{kg/m}^3$ sehingga kehilangan gesek meleset faktor $1000$. Koreksi ke $870\ \text{kg/m}^3$ langsung memulihkan orde kewajaran. Latihan: audit ekspresi $\text{Re} = (850 \times 2 \times 0{,}05) / 0{,}04$ bila $0{,}04$ ternyata dalam centipoise.</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi skrip komputasi CFD otomatis dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum standar disiplin dimensi sejak Bab 2A–D. Sumber: Çengel &amp; Cimbala (2018) [S-1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dulu dengan angka campur satuan lalu mencoba memperbaiki pangkat sepuluh di hasil akhir.</p>
  </details>
  <details>
  <summary><h3>B. Matriks batas validitas seluruh model sifat fluida</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta batas berlakunya asumsi kontinum, gas ideal, Newton, hukum pangkat, Stokes, dan Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyebutkan minimal satu syarat gugur utama dari setiap persamaan kunci di buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Batas $\text{Kn} < 0{,}01$ (kontinum), $\text{Ma} < 0{,}3$ (tak mampat), $p_R \ll 1$ (gas ideal), $\dot{\gamma}$ terbatas (hukum pangkat), $\text{Re}_d < 0{,}1$ (Stokes), $D$ kecil (kapilaritas bola).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran satu ambang batas mengharuskan peralihan ke model koreksi yang lebih tinggi atau pengukuran langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memakai rumus apa pun, tuliskan daftar asumsi di samping persamaan lalu beri tanda cocok/gagal untuk kondisi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara bertekanan $15\ \text{MPa}$ pada $250\ \text{K}$ memiliki $p_R > 3$ sehingga asumsi gas ideal gagal dan wajib memakai faktor $Z$ (Bab 4D). Latihan: sebutkan syarat gagal model hukum Newton dan alternatifnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Model turbulensi dan diskritisasi numerik bukan bagian dari buku sifat fluida ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman akhir yang mengikat seluruh bab mulai dari Bab 1 hingga Bab 17. Sumber: White &amp; Xue (2021) [S-3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan sederhana yang dihafal di luar domain validitasnya semata-mata karena mudah dihitung.</p>
  </details>
  <details>
  <summary><h3>C. Sumber galat data katalog, literatur lama, dan interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengajari pembaca bersikap kritis terhadap perbedaan angka sifat antar-referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melacak penyebab deviasi data sifat antara lembar pabrikan, buku teks, dan basis data NIST.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan suhu acuan ($15^\circ\text{C}$ vs $20^\circ\text{C}$ vs $25^\circ\text{C}$), variasi kemurnian/aditif, serta bahaya ekstrapolasi di luar batas kurva.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih sifat antar-spesifikasi oli 'sejenis' dapat mencapai $10\text{–}20\%$ akibat perbedaan aditif atau asal minyak mentah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu catat sumber, edisi, suhu, dan tekanan setiap angka sifat yang dikutip; utamakan hasil uji langsung bila sensitivitas desain tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai $\mu$ air pada buku A tertulis $1{,}00\ \text{mPa}\cdot\text{s}$ ($20^\circ\text{C}$) dan pada buku B tertulis $0{,}89\ \text{mPa}\cdot\text{s}$ ($25^\circ\text{C}$) — keduanya benar, hanya beda suhu acuan $5^\circ\text{C}$. Latihan: sebutkan alasan tidak boleh mengutip angka tanpa mencantumkan suhu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi hukum atau sertifikasi mutu laboratorium pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran keterlacakan sumber yang dimulai sejak Bab 2E. Sumber: NIST Chemistry WebBook SRD 69 (2025) [S-6].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan rapat massa dari satu buku ($25^\circ\text{C}$) dengan viskositas dari buku lain ($15^\circ\text{C}$) pada satu baris hitungan.</p>
  </details>
  <details>
  <summary><h3>D. Transisi ke Buku 02–06: menggunakan sifat dalam analisis aliran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana data tervalidasi Buku 01 menjadi input bagi hidrostatika, kinematika, energi, dan momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan sifat fluida mana yang dibutuhkan pada setiap buku berikutnya dalam kelompok Mekanika Fluida.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 02 (memakai $\rho, \gamma, \sigma, \theta$), Buku 03 (kontinuitas $\rho$), Buku 04 (Bernoulli $\rho, \gamma, p_v$), Buku 05 (momentum $\rho$), Buku 06 (analisis dimensi $\rho, \mu, \sigma, c$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterkaitan struktural antar-buku mencegah pengulangan definisi panjang pada seri lanjutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu lembar ringkasan *Fluid Property Sheet* terverifikasi per proyek agar nilai $\rho, \mu, \nu, \sigma, p_v, E_v$ dipakai konsisten di semua tahap analisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk analisis pipa air $20^\circ\text{C}$, satu lembar sifat menetapkan $\rho = 998{,}2\ \text{kg/m}^3$, $\mu = 1{,}002\ \text{mPa}\cdot\text{s}$, $\sigma = 0{,}0728\ \text{N/m}$, $p_v = 2{,}34\ \text{kPa}$, dan $E_v = 2{,}18\ \text{GPa}$. Latihan: sebutkan tiga sifat Buku 01 yang paling krusial saat mendesain manometer di Buku 02.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke penurunan persamaan hidrostatika, Euler, Bernoulli, atau teorema transpor Reynolds.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup yang menyambungkan seluruh seri kelompok Mekanika Fluida. Sumber: Gerhart, Gerhart, &amp; Hochstein (2016) [S-2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti nilai $\rho$ air antara tahap hitung hidrostatika dan tahap hitung momentum dalam proyek yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan standar mutu dan dokumentasi teknis buku</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format baku tabel spesifikasi sifat fluida untuk laporan teknik dan buku ajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendokumentasikan data sifat fluida secara dapat diaudit dan diulang oleh pembaca lain.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen wajib tabel spesifikasi: nama/grade fluida, suhu, tekanan, $\rho$, $\mu$, $\nu$, ketidakpastian, dan rujukan standar/DOI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format rujukan sumber wajib memuat lembaga/penulis, tahun, judul, edisi, dan tautan/DOI resmi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampiran data setiap bab ditutup dengan pemeriksaan kesesuaian angka teks terhadap tabel serta verifikasi kembali seluruh rujukan primer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: entri valid memuat 'Air cair, $20{,}0^\circ\text{C}$, $101{,}325\ \text{kPa}$: $\rho = 998{,}2\ \text{kg/m}^3$, $\mu = 1{,}002\ \text{mPa}\cdot\text{s}$, $\nu = 1{,}004\ \text{mm}^2/\text{s}$, $\sigma = 0{,}0728\ \text{N/m}$ (sumber: NIST SRD 69, 2025)'. Latihan: lengkapi format entri serupa untuk oli ISO VG 46 pada $40^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Format tata letak cetak dan tipografi akhir di luar cakupan blueprint.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu kembali pada enam sumber primer resmi pada bagian Daftar Sumber Primer. Sumber: ISO 3104:2023 (2023) [S-5].</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tabel sifat fluida tanpa menyebutkan apakah tekanan tercatat sebagai absolut atau gauge.</p>
  </details>
</details>

<h2>Daftar Sumber Primer &amp; Rujukan Utama</h2>
<ul>
  <li><strong>[S-1]</strong> Çengel, Y. A., & Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (4th ed.). McGraw-Hill Education. ISBN-13: 978-1-259-69653-4. https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html</li>
  <li><strong>[S-2]</strong> Gerhart, P. M., Gerhart, A. L., & Hochstein, J. I. (2016). <em>Munson, Young and Okiishi's Fundamentals of Fluid Mechanics</em> (8th ed.). John Wiley & Sons. ISBN-13: 978-1-119-08070-1. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/munson-young-and-okiishi's-fundamentals-of-fluid-mechanics-8th-edition-p-9781119547990</li>
  <li><strong>[S-3]</strong> White, F. M., & Xue, H. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN-13: 978-1-260-25831-8. https://www.mheducation.com/highered/product/fluid-mechanics-white.html</li>
  <li><strong>[S-4]</strong> Mezger, T. G. (2020). <em>The Rheology Handbook: For Users of Rotational and Oscillatory Rheometers</em> (5th revised ed.). Vincentz Network. ISBN-13: 978-3-86630-864-0. https://shop.elsevier.com/books/the-rheology-handbook/mezger/978-3-86630-864-0</li>
  <li><strong>[S-5]</strong> International Organization for Standardization (ISO). (2023). <em>ISO 3104:2023 Petroleum products — Transparent and opaque liquids — Determination of kinematic viscosity and calculation of dynamic viscosity</em> (4th ed.). https://labcoda.pl/en/baza-wiedzy/lepkosc-kinematyczna-iso-3104</li>
  <li><strong>[S-6]</strong> National Institute of Standards and Technology (NIST). (2025). <em>NIST Chemistry WebBook: Thermophysical Properties of Fluid Systems</em> (SRD Number 69). DOI: https://doi.org/10.18434/T4D303. https://webbook.nist.gov/chemistry/fluid/</li>
</ul>
