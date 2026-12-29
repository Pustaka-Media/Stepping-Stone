<h1>Sensor Serat Optik: FBG, Interferometer, dan Distribusi Suhu</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Fiber Bragg Grating (FBG); sensor regangan, suhu, dan tekanan; interferometer serat optik (Fabry–Pérot, Mach–Zehnder, Michelson, Sagnac); penginderaan terdistribusi (Raman DTS, Brillouin BOTDR/BOTDA, Rayleigh OFDR/Φ-OTDR); serta aplikasi pemantauan struktur, energi, dan medis. TIDAK membahas perancangan rangkaian elektronik atau sensor listrik murni (dibahas pada Bidang 04 Kelistrikan), penurunan teori gelombang pandu dasar (Buku 19), maupun lidar jarak jauh (Buku 25).</p>

<details>
<summary><h2>Peta Sumber Primer &amp; Otoritatif</h2></summary>
<p><strong>Catatan:</strong> Seluruh persamaan, parameter material silika, spesifikasi standar, dan studi kasus pada blueprint ini ditelusuri ke daftar pustaka primer di bawah.</p>
<ul>
<li><strong>[S-1] Kashyap, R. (2010).</strong> <em>Fiber Bragg Gratings</em> (2nd ed.). Academic Press. ISBN 978-0-12-372579-0.</li>
<li><strong>[S-2] Othonos, A., &amp; Kalli, K. (1999).</strong> <em>Fiber Bragg Gratings: Fundamentals and Applications in Telecommunications and Sensing</em>. Artech House. ISBN 0-89006-344-3.</li>
<li><strong>[S-3] Udd, E., &amp; Spillman, W. B., Jr. (Eds.). (2011).</strong> <em>Fiber Optic Sensors: An Introduction for Engineers and Scientists</em> (2nd ed.). Wiley. ISBN 978-0-470-12684-4.</li>
<li><strong>[S-4] Hartog, A. H. (2017).</strong> <em>An Introduction to Distributed Optical Fibre Sensors</em>. CRC Press. ISBN 978-1-4822-5957-5. DOI: 10.1201/9781315119014.</li>
<li><strong>[S-5] Bao, X., &amp; Chen, L. (2012).</strong> Recent progress in distributed fiber optic sensors based on Brillouin scattering. <em>Sensors</em>, 12(7), 8601–8639. DOI: 10.3390/s120708601.</li>
<li><strong>[S-6] IEC 61757 &amp; IEC 60825 Series.</strong> IEC 61757-1-1:2020 (regangan FBG); IEC 61757-2-2:2016 (DTS suhu); IEC 61757-3-2:2022 (akustik/getaran terdistribusi); IEC 61757-6-1:2024 (perpindahan FBG); IEC 60825-1:2014 (Ed. 3) &amp; IEC 60825-2:2021 (keselamatan laser sistem serat optik).</li>
<li><strong>[S-7] Dakin, J. P., &amp; Pratt, D. J. (1985).</strong> Distributed optical fibre Raman temperature sensor using a semiconductor light source and detector. <em>Electronics Letters</em>, 21(13), 569–570. DOI: 10.1049/el:19850402.</li>
<li><strong>[S-8] Measures, R. M. (2001).</strong> <em>Structural Monitoring with Fiber Optic Technology</em>. Academic Press.</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Prinsip Dasar Penginderaan Serat Optik dan Arsitektur Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan taksonomi transduser serat optik, mekanisme modulasi optik, dan anggaran daya dasar tanpa mengulang penurunan persamaan Maxwell dan mode LP dari Buku 19.</p>
  <details>
  <summary><h3>A. Klasifikasi Sensor Intrinsik dan Ekstrinsik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan interaksi besaran ukur langsung di dalam inti serat versus penggunaan serat hanya sebagai saluran cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan rancangan sensor optik ke dalam kelas intrinsik, ekstrinsik, titik, kuasi-terdistribusi, dan terdistribusi penuh berdasarkan lokasi transduksi [S-3].</p>
  <h4>Poin bahasan</h4><p>Peran inti silika sebagai elemen pengindera; sel kosong atau rongga udara eksternal; pemetaan aplikasi titik tunggal, larik WDM, dan jalur menerus kilometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulasi di dalam pandu gelombang ($L_{\text{sens}}$); keterkaitan antara jarak penginderaan, jumlah titik $N$, dan resolusi spasial $\Delta z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis keputusan: (1) identifikasi apakah parameter fisis mengubah $n_{\text{eff}}$ atau $L$ di dalam inti; (2) bila ya, klasifikasikan sebagai intrinsik; (3) tentukan kebutuhan pemetaan spasial ($N=1$ titik, $N>1$ kuasi-terdistribusi, atau kontinu $\Delta z$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah jembatan sepanjang $400\text{ m}$ dipantau menggunakan $N=20$ titik FBG (jarak rata-rata $20\text{ m}$, kuasi-terdistribusi) atau satu serat BOTDA beresolusi $\Delta z=1{,}0\text{ m}$ ($400$ segmen terdistribusi). Latihan: klasifikasikan sensor tekanan rongga udara di ujung serat (EFPI) dan jelaskan alasan pemilihannya untuk ruang bakar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi serat optik khusus atau detektor elektronik pengkondisi sinyal (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju Bab 2 (FBG), Bab 7 (interferometer), dan Bab 11 (terdistribusi).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kuasi-terdistribusi dengan terdistribusi penuh padahal ruang di antara dua FBG tidak teramati.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Modulasi: Intensitas, Panjang Gelombang, Fasa, dan Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat kanal informasi optik beserta ketahanannya terhadap fluktuasi daya sumber dan rugi tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi trade-off sensitivitas, rentang dinamik, dan imunitas derau daya pada keempat skema modulasi [S-3].</p>
  <h4>Poin bahasan</h4><p>Modulasi intensitas ($\Delta I$), pergeseran spektral ($\Delta\lambda$), interferensi fasa ($\Delta\phi$), dan perubahan keadaan polarisasi (SOP) akibat birefrinjen.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya optik $P$, panjang gelombang $\lambda$, fasa $\phi=2\pi n_{\text{eff}} L/\lambda$, dan retardansi fasa polarisasi $\Delta\Gamma = 2\pi \Delta n L/\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kepekaan relatif terhadap fluktuasi sumber $\delta P/P$: pada sensor intensitas galat daya langsung terbaca sebagai galat ukur, sedangkan pada sensor FBG galat daya tidak menggeser pusat puncak $\lambda_B$ selama rasio sinyal terhadap derau (SNR) memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila rugi konektor berubah sebesar $1{,}0\text{ dB}$, daya tertransmisi turun ke $10^{-1{,}0/10}=0{,}794$ atau berkurang $20{,}6\%$. Pada sensor intensitas sederhana tanpa referensi, hal ini terbaca sebagai galat penuh $20{,}6\%$, sedangkan pada FBG puncak $1550\text{ nm}$ tetap tidak bergeser. Latihan: hitung penurunan persentase daya untuk rugi tekuk makro $0{,}5\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks Jones atau parameter Stokes secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa buku ini memprioritaskan modulasi panjang gelombang (FBG) dan fasa (interferometer).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor intensitas selalu gagal di lapangan; skema dua panjang gelombang referensi dapat meredam sebagian derau daya.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Daya Optik untuk Jalur Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas rugi maksimum yang masih dapat ditangani interogator sebelum sinyal tenggelam dalam derau detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun anggaran daya ujung-ke-ujung dalam satuan dB dan dBm untuk tautan sensor reflektif maupun transmisif [S-3], [S-4].</p>
  <h4>Poin bahasan</h4><p>Daya luncur $P_0$, rugi serat $\alpha L$, rugi sambungan/konektor, rugi penyisipan kopler/sirkulator, reflektansi efektif $R$, dan sensitivitas penerima $P_{\text{min}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_r\,[\text{dBm}] = P_0\,[\text{dBm}] - L_{\text{tot}}\,[\text{dB}]$ dengan $L_{\text{tot}} = 2\alpha L + L_{\text{konektor}} + L_{\text{sirk}} + 10\log_{10}(1/R)$ untuk mode pantul satu ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh rugi lintasan pergi dan pulang (faktor $2$ untuk sensor reflektif), lalu pastikan margin daya $M = P_r - P_{\text{min}} \ge 3\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumber $P_0=+3{,}0\text{ dBm}$, serat SMF-28 sepanjang $L=5{,}0\text{ km}$ ($\alpha=0{,}20\text{ dB/km}$, rugi pergi-pulang $2{,}0\text{ dB}$), $2$ konektor ($0{,}5\text{ dB}$ tiap lintasan, total $2{,}0\text{ dB}$), sirkulator $1{,}8\text{ dB}$, dan FBG reflektansi $R=0{,}20$ (rugi $-10\log_{10}0{,}20=6{,}99\text{ dB}$). Daya kembali $P_r = 3{,}0 - 12{,}79 = -9{,}79\text{ dBm}$. Bila $P_{\text{min}}=-25\text{ dBm}$, margin $15{,}21\text{ dB}$. Latihan: tentukan panjang serat maksimum bila margin minimal $6\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail derau tembak atau termal penguat transimpedansi (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang saat merancang jaringan FBG (Bab 6) dan DTS jarak jauh (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rugi serat dan konektor dengan faktor $2$ pada konfigurasi pantul (refleksi).</p>
  </details>
  <details>
  <summary><h3>D. Resolusi, Akurasi, Presisi, Histeresis, dan Rentang Dinamik</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan metrik metrologi sensor serat optik agar spesifikasi antar-teknologi dapat dibandingkan secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan resolusi spektral/fasa, presisi berulang, bias sistematis, histeresis mekanik, dan batas ukur [S-6].</p>
  <h4>Poin bahasan</h4><p>Histeresis siklus beban–lepas beban, derau dasar sistem ($\sigma$), batas deteksi ($3\sigma$), serta linearitas kuadrat terkecil ($R^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi regangan $\delta\varepsilon = \delta\lambda / K_\varepsilon$, rentang dinamik $\text{DR} = 20\log_{10}(\varepsilon_{\text{max}}/\delta\varepsilon)$ (atau $10\log_{10}$ dalam satuan daya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung simpangan baku dari $N\ge 30$ pembacaan stasioner untuk menyatakan presisi, lalu bandingkan titik puncak naik dan turun guna memperoleh histeresis maksimum dalam persen skala penuh (%FS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah interogator FBG memiliki presisi panjang gelombang $\delta\lambda=1{,}0\text{ pm}$ dan sensitivitas $K_\varepsilon=1{,}21\text{ pm}/\mu\varepsilon$. Resolusi regangannya $\delta\varepsilon=1{,}0/1{,}21=0{,}83\,\mu\varepsilon$. Pada rentang ukur maksimum $\varepsilon_{\text{max}}=3000\,\mu\varepsilon$, rentang dinamik besaran ukur adalah $3000/0{,}83=3614$ atau $20\log_{10}(3614)=71{,}2\text{ dB}$. Latihan: hitung resolusi suhu bila $K_T=11{,}2\text{ pm/K}$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian sertifikasi formal sesuai IEC 61757 dibahas lebih rinci pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pelaporan angka ketidakpastian di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi tampilan perangkat lunak ($0{,}1\text{ pm}$) dengan akurasi fisik sistem.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan Keterbatasan Fisik Dibandingkan Pengukur Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara objektif kapan sensor serat optik unggul dan kapan sensor logam/piezoelektrik tetap lebih masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks kelayakan teknis berbasis lingkungan operasi, imunitas interferensi elektromagnetik (EMI), berat, dan biaya instalasi [S-3], [S-8].</p>
  <h4>Poin bahasan</h4><p>Imunitas EMI/RFI pada lingkungan tegangan tinggi atau MRI; ketahanan korosi kimia; ukuran serat $125\,\mu\text{m}$; kerentanan terhadap tekuk tajam, retak lelah kaca, dan kebutuhan interogator khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari tekuk aman minimum $R_{\text{min}}$, tegangan tarik uji (<em>proof test</em>) standar silika $100\text{ kpsi}\approx 0{,}69\text{ GPa}$ ($\varepsilon\approx 1\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan: bandingkan suhu kerja, keberadaan medan magnet/RF kuat, jumlah titik per kabel, dan kerentanan mekanik sebelum menetapkan jenis serat dan jaket pelindung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serat silika standar SMF-28 dengan modulus Young $E\approx 72\text{ GPa}$ dan batas regangan uji $1\%$ menahan gaya tarik sekitar $F=E\cdot\varepsilon\cdot A$ dengan luas penampang $A=\pi(62{,}5\times 10^{-6})^2=1{,}227\times 10^{-8}\text{ m}^2$, yaitu $F\approx 8{,}84\text{ N}$. Latihan: hitung gaya pada batas regangan operasional aman $0{,}2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan biaya pasar vendor atau spesifikasi produk komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan sensor pada aplikasi Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap serat silika tidak bisa putus atau bebas perawatan tanpa pelindung mekanik.</p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Lapisan Pelindung dan Batas Suhu Kerja Serat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kecocokan material jaket serat terhadap rentang suhu operasi, kelembapan, dan metode pengikatan mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih pelapis akrilat, polimida, karbon kedap hidrogen, atau logam berdasarkan suhu operasi maksimum dan lingkungan kimia [S-3], [S-4].</p>
  <h4>Poin bahasan</h4><p>Pelapis akrilat ganda standar, polimida suhu tinggi, lapisan karbon hermetik, dan selubung logam tipis untuk aplikasi ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu kerja $T_{\text{max}}$: akrilat ($\approx 85\,^\circ\text{C}$), polimida ($\approx 300\,^\circ\text{C}$), aluminium ($\approx 400\,^\circ\text{C}$), dan emas ($\approx 700\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis pemilihan: (1) tetapkan suhu operasi puncak dan durasi paparan; (2) periksa keberadaan gas hidrogen atau uap kimia korosif; (3) pilih pelapis berkoefisien transfer regangan tinggi bila serat ditempel langsung ke struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sensor FBG yang dipasang di dalam reaktor bersuhu $220\,^\circ\text{C}$ akan mengalami pelunakan dan <em>creep</em> perekat jika memakai akrilat ($T_{\text{max}}=85\,^\circ\text{C}$); dengan polimida ($T_{\text{max}}=300\,^\circ\text{C}$), margin keamanan termal mencapai $80\,^\circ\text{C}$ ($36\%$ di atas suhu kerja). Latihan: tentukan jenis lapisan serat untuk sumur uap panas bumi bersuhu $320\,^\circ\text{C}$ yang mengandung hidrogen terlarut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kimia polimerisasi lapisan serat atau pelindung kabel luar ruang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan kemasan di Bab 5 serta kondisi sumur ekstrem di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai serat berpelapis akrilat lunak pada proses pemanasan di atas $100\,^\circ\text{C}$ sehingga nilai kalibrasi bergeser permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teori Mode Terkopel pada Fiber Bragg Grating (FBG)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kondisi resonansi Bragg, koefisien kopling, dan spektrum reflektansi kisi seragam sebagai inti fisis sensor FBG.</p>
  <details>
  <summary><h3>A. Syarat Resonansi Bragg dan Modulasi Indeks Bias Periodik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kisi periodik dalam inti serat memantulkan satu pita sempit panjang gelombang secara konstruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan Bragg dari kekekalan momentum gelombang optik maju dan mundur [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Modulasi indeks inti $\delta n_{\text{eff}}(z)=\overline{\delta n_{\text{eff}}}\{1+v\cos[(2\pi/\Lambda)z]\}$, periode kisi $\Lambda$, dan indeks efektif mode terpandu $n_{\text{eff}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi pencocokan fasa: $\beta_{\text{maju}} - \beta_{\text{mundur}} = 2\pi/\Lambda \implies \lambda_B = 2 n_{\text{eff}} \Lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai $n_{\text{eff}}$ pada panjang gelombang operasi (misalnya $1550\text{ nm}$) dan hitung periode kisi $\Lambda = \lambda_B / (2 n_{\text{eff}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menghasilkan $\lambda_B=1550{,}0\text{ nm}$ pada serat mode tunggal dengan $n_{\text{eff}}=1{,}4680$, periode kisi yang diperlukan adalah $\Lambda = 1550{,}0 / (2\times 1{,}4680) = 527{,}93\text{ nm}$. Latihan: hitung $\lambda_B$ bila kisi yang sama ditulis pada serat dengan $n_{\text{eff}}=1{,}4520$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mode Bessel $LP_{01}$ yang sudah dibahas di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi perhitungan sensitivitas di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $2$ karena pantulan Bragg adalah proses bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Mode Terkopel untuk Kisi Seragam</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pertukaran daya kontinu antara gelombang maju $R(z)$ dan mundur $S(z)$ di sepanjang kisi berpanjang $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan dan memecahkan persamaan diferensial mode terkopel orde satu untuk profil reflektansi FBG seragam [S-1].</p>
  <h4>Poin bahasan</h4><p>Amplitudo maju $R(z)$, amplitudo mundur $S(z)$, ketidaksesuaian fasa (<em>detuning</em>) $\hat{\sigma}$, dan koefisien kopling AC $\kappa$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{dR}{dz} = i\hat{\sigma}R + i\kappa S$, $\frac{dS}{dz} = -i\hat{\sigma}S - i\kappa^* R$; reflektansi puncak pada $\hat{\sigma}=0$: $R_{\text{max}} = \tanh^2(\kappa L)$, dengan $\kappa = \frac{\pi}{\lambda_B} v \overline{\delta n_{\text{eff}}} \eta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung parameter $\kappa L$ dari modulasi indeks $\Delta n$ dan panjang kisi $L$, lalu evaluasi $R_{\text{max}}=\tanh^2(\kappa L)$ dan transmisi $T=1-R_{\text{max}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FBG dengan panjang $L=10{,}0\text{ mm}$, $\lambda_B=1550\text{ nm}$, visibilitas $v=1$, $\eta=0{,}80$, dan $\overline{\delta n_{\text{eff}}}=1{,}0\times 10^{-4}$ memiliki $\kappa = \pi(1{,}0\times 10^{-4})(0{,}80)/(1{,}55\times 10^{-6}) = 162{,}1\text{ m}^{-1}$. Maka $\kappa L=1{,}621$ dan $R_{\text{max}}=\tanh^2(1{,}621)=0{,}855$ ($85{,}5\%$). Latihan: tentukan $L$ agar $R_{\text{max}}=99\%$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kisi seragam tanpa <em>chirp</em> maupun apodisasi.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke kisi apodisasi dan <em>chirped</em> pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor tumpang tindih mode inti $\eta$ sehingga nilai reflektansi terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Lebar Pita Spektral dan Reflektansi Kisi Lemah versus Kuat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar spektrum pantulan untuk menentukan jarak kanal minimal dalam larik sensor WDM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung lebar pita antara nol pertama ($\Delta\lambda_0$) dan mengklasifikasikan kisi lemah ($\kappa L \ll 1$) versus kuat ($\kappa L \gg 1$) [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Lebar pita nol-ke-nol $\Delta\lambda_0$, bilangan gelombang kisi, serta batas asimtotik kisi lemah dan kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda_0 = \frac{\lambda_B^2}{\pi n_{\text{eff}} L} \sqrt{(\kappa L)^2 + \pi^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $\kappa L$ terhadap $\pi$: bila $\kappa L \ll \pi$, $\Delta\lambda_0 \approx \lambda_B^2/(n_{\text{eff}}L)$ (batas panjang kisi); bila $\kappa L \gg \pi$, $\Delta\lambda_0 \approx \lambda_B^2\kappa/(\pi n_{\text{eff}})$ (batas kekuatan indeks).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\lambda_B=1550\text{ nm}$, $n_{\text{eff}}=1{,}468$, $L=10{,}0\text{ mm}$, dan $\kappa L=1{,}621$, diperoleh $\frac{\lambda_B^2}{\pi n_{\text{eff}}L}=0{,}0521\text{ nm}$ dan $\sqrt{1{,}621^2+\pi^2}=3{,}535$, sehingga $\Delta\lambda_0=0{,}184\text{ nm}$. Latihan: hitung $\Delta\lambda_0$ bila $\kappa L$ dinaikkan menjadi $5{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi spektrum FWHM berbasis metode matriks transfer numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Menentukan jarak kanal spektral minimum pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan lebar pita nol-ke-nol $\Delta\lambda_0$ dengan <em>full width at half maximum</em> (FWHM).</p>
  </details>
  <details>
  <summary><h3>D. Tanggapan Fasa dan Tunda Grup pada FBG</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil fasa pantulan dan tunda grup untuk keperluan sensor interferometrik berbasis FBG maupun kisi <em>chirped</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan koefisien pantulan kompleks $r(\lambda)=|r|e^{i\theta}$ dengan tunda grup $\tau_g$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Fasa pantulan $\theta(\omega)$, tunda grup $\tau_g = -d\theta/d\omega$, dan dispersi kromatik kisi $D_g = d\tau_g/d\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_g = -\frac{\lambda^2}{2\pi c} \frac{d\theta}{d\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi gradien fasa terhadap panjang gelombang di sekitar puncak Bragg; pada kisi seragam $\tau_g$ simetris di tengah pita henti (<em>stop band</em>), sedangkan pada kisi <em>chirped</em> $\tau_g$ berubah hampir linear terhadap $\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika fasa pantulan berubah sebesar $\Delta\theta=\pi\text{ rad}$ dalam rentang $\Delta\lambda=0{,}20\text{ nm}$ di sekitar $\lambda=1550\text{ nm}$, maka $|\tau_g| \approx \frac{(1{,}55\times 10^{-6})^2}{2\pi(2{,}998\times 10^8)}\cdot \frac{\pi}{2{,}0\times 10^{-10}} = 20{,}0\text{ ps}$. Latihan: jelaskan arti fisis tunda grup $20\text{ ps}$ terhadap panjang penetrasi efektif di dalam kisi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kompensasi dispersi telekomunikasi berada di luar cakupan (Buku 20/23).</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pemahaman sensor FBG <em>chirped</em> dan pergeseran fasa pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh daya pantul FBG selalu berasal dari permukaan depan ($z=0$) kisi.</p>
  </details>
  <details>
  <summary><h3>E. Metode Matriks Transfer untuk Kisi Non-Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kerangka numerik untuk menganalisis kisi dengan profil indeks, periode, atau gradien regangan yang berubah sepanjang $z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mempartisi kisi sepanjang $L$ menjadi $M$ segmen seragam dan mengalikan matriks $2\times 2$ untuk menghitung spektrum pantulan [S-1].</p>
  <h4>Poin bahasan</h4><p>Matriks transfer segmen $F_k$, kondisi batas $R(-L/2)=1$ dan $S(+L/2)=0$, serta panjang segmen $\Delta z = L/M$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\begin{bmatrix}R_0 \\ S_0\end{bmatrix} = F_1 F_2 \cdots F_M \begin{bmatrix}R_M \\ S_M\end{bmatrix}$, dengan $r = S_0 / R_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $M$ sehingga variasi $\Delta n$ dan $\Lambda$ pada tiap segmen cukup kecil ($M\ge 50$ untuk kisi terregang tidak seragam), lalu kalikan seluruh matriks untuk setiap titik panjang gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah FBG sepanjang $L=10\text{ mm}$ yang ditempel pada ujung retak memiliki regangan $0$ hingga $1000\,\mu\varepsilon$ ($\Delta\lambda_B \approx 1{,}21\text{ nm}$). Dengan membagi menjadi $M=50$ segmen ($\Delta z=0{,}20\text{ mm}$), tiap segmen hanya mengalami perubahan regangan $20\,\mu\varepsilon$ ($24{,}2\text{ pm}$), jauh di bawah lebar pita lokal sehingga aproksimasi seragam valid. Latihan: tentukan $M$ minimum bila gradien regangan menjadi dua kali lebih curam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kode implementasi perangkat lunak lengkap.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memahami spektrum terbelah akibat gradien regangan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai terlalu sedikit segmen ($M<10$) sehingga menimbulkan <em>rippling</em> numerik palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fabrikasi, Fotosensitivitas, dan Jenis-Jenis Kisi Bragg</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana kisi ditulis secara permanen ke dalam kaca silika serta ragam geometri kisi untuk fungsi penginderaan khusus.</p>
  <details>
  <summary><h3>A. Fotosensitivitas Kaca Silika Berdoping Germanium dan Hidrogen Loading</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme perubahan indeks bias permanen ketika serat terpapar sinar ultraviolet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan fotosensitivitas serat Ge-doped standar, B/Ge co-doped, dan serat yang diberi pemuatan hidrogen bertekanan tinggi [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Pusat cacat kekurangan oksigen Ge (GODC) pada pita serapan $\sim 242\text{ nm}$, <em>hydrogen loading</em> pada $100\text{--}150\text{ bar}$, serta stabilisasi termal (<em>annealing</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Besar modulasi indeks $\Delta n$ meningkat dari orde $10^{-5}$ (serat telekomunikasi standar) menjadi $10^{-3}$ setelah pemuatan hidrogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pra-penulisan: (1) masukkan serat ke ruang bertekanan $\text{H}_2$ hingga jenuh; (2) tulis kisi menggunakan laser UV; (3) lakukan <em>annealing</em> pada suhu di atas suhu operasi untuk mengeluarkan $\text{H}_2$ bebas dan mengunci kisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran panjang gelombang akibat pemuatan hidrogen murni dapat mencapai sekitar $0{,}5\text{--}1{,}0\text{ nm}$ selama difusi keluar; bila $\lambda_B=1550{,}8\text{ nm}$ saat penulisan dan turun ke $1550{,}0\text{ nm}$ pasca-<em>annealing</em>, pergeseran bersihnya $-0{,}8\text{ nm}$. Latihan: mengapa proses <em>annealing</em> wajib dilakukan sebelum kalibrasi sensor suhu tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kimia reaksi cacat kaca secara kuantum (Bidang 07 Kimia).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keandalan termal sensor FBG di Bab 4 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi FBG segera setelah penulisan tanpa membuang sisa hidrogen terlarut.</p>
  </details>
  <details>
  <summary><h3>B. Metode Phase Mask dan Interferometer Holografik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teknik fabrikasi kisi menggunakan masker fasa difraktif versus interferensi dua berkas laser bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung periode kisi serat dari periode <em>phase mask</em> dan sudut konvergensi dua berkas UV [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Periode masker fasa $\Lambda_{\text{pm}}$, urutan difraksi $\pm 1$, serta sudut setengah antar-berkas $\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode <em>phase mask</em>: $\Lambda = \Lambda_{\text{pm}}/2$. Metode holografik: $\Lambda = \lambda_{\text{UV}}/(2\sin\theta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>phase mask</em>, pastikan komponen orde nol ditekan ($<3\%$); untuk holografik, ubah sudut $\theta$ guna menyetel $\lambda_B$ secara kontinu tanpa mengganti masker.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menulis kisi $\Lambda=527{,}93\text{ nm}$ ($\lambda_B=1550\text{ nm}$, $n_{\text{eff}}=1{,}468$), periode <em>phase mask</em> yang dibutuhkan adalah $\Lambda_{\text{pm}}=2\times 527{,}93=1055{,}86\text{ nm}$. Bila memakai laser UV $\lambda_{\text{UV}}=244\text{ nm}$ pada metode holografik, sudut setengah berkas adalah $\theta = \arcsin(244/(2\times 527{,}93)) = 13{,}36^\circ$. Latihan: hitung $\theta$ untuk laser KrF $248\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optika fabrikasi litografi <em>phase mask</em> itu sendiri.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan produksi massal larik WDM di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira periode kisi sama dengan periode masker fasa ($\Lambda = \Lambda_{\text{pm}}$).</p>
  </details>
  <details>
  <summary><h3>C. Penulisan Titik-demi-Titik Laser Femtodetik untuk Suhu Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penulisan kisi Tipe II menggunakan pulsa laser femtodetik inframerah yang tahan melampaui $800\,^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kisi Tipe I (fotosensitivitas standar, terhapus $\sim 300\text{--}500\,^\circ\text{C}$) dan kisi Tipe II (modifikasi fisik kerusakan mikro, tahan hingga $\sim 1000\,^\circ\text{C}$) [S-1].</p>
  <h4>Poin bahasan</h4><p>Ionisasi multifoton pada fokus pulsa femtodetik (misalnya $\lambda=800\text{ nm}$), penulisan <em>through-the-coating</em> (TTC), serta kestabilan jangka panjang di atas $600\,^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode kisi orde ke-$m$: $\lambda_B = 2 n_{\text{eff}} \Lambda / m$ (umumnya $m=1$ atau $m=2$ pada <em>point-by-point</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penulisan orde ke-$2$ ($m=2$) ketika resolusi langkah translasi mekanik membatasi ukuran fokus mikroskop; perhatikan rugi hamburan yang lebih tinggi dibanding Tipe I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada orde ke-$2$ ($m=2$) untuk $\lambda_B=1550\text{ nm}$ dan $n_{\text{eff}}=1{,}468$, jarak translasi antar-pulsa adalah $\Lambda = 2\times 1550 / (2\times 1{,}468) = 1055{,}86\text{ nm} \approx 1{,}06\,\mu\text{m}$. Latihan: hitung $\Lambda$ untuk orde ke-$3$ ($m=3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanika plasma ionisasi laser femtodetik.</p>
  <h4>Keterkaitan</h4><p>Menopang aplikasi sensor turbin dan tungku pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai kisi Tipe I standar pada suhu $700\,^\circ\text{C}$ sehingga reflektansi hilang perlahan.</p>
  </details>
  <details>
  <summary><h3>D. Kisi Apodisasi, Chirped, dan Tilted FBG</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan variasi struktur kisi untuk menekan <em>sidelobe</em>, mengukur profil regangan spasial, atau mengindera indeks bias luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan desain profil kisi (apodisasi, <em>chirp</em>, kemiringan $\theta_t$) dengan fungsi sensor spesifiknya [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Apodisasi Gaussian/raised-cosine penekan <em>sidelobe</em>; <em>chirped</em> FBG (periode $\Lambda(z)$ berubah linear); <em>tilted</em> FBG (TFBG) yang mengopel ke mode kelongsong (<em>cladding modes</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada TFBG, resonansi mode kelongsong ke-$j$ memenuhi $\lambda_{\text{clad},j} = (n_{\text{eff,core}} + n_{\text{eff,clad},j})\Lambda / \cos\theta_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih apodisasi saat kanal WDM berdekatan agar tidak saling mengganggu; pilih TFBG saat memerlukan referensi suhu intrinsik (puncak inti Bragg) sekaligus pengukuran indeks bias cairan luar (selubung mode kelongsong).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>chirped</em> FBG dengan variasi periode $\Delta\Lambda=10\text{ nm}$ di sekitar $528\text{ nm}$ menghasilkan lebar pita pantulan $\Delta\lambda_B \approx 2(1{,}468)(10) = 29{,}4\text{ nm}$, cukup lebar untuk memetakan posisi beban tekan di sepanjang panjang kisi. Latihan: sebutkan mengapa puncak inti pada TFBG kebal terhadap perubahan indeks bias cairan di luar kelongsong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penginderaan biosensor berbasis SPR/TFBG tingkat lanjut secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan dekopling suhu pada Bab 5 dan sensor medis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan FBG standar tanpa pengikisan kelongsong (<em>etching</em>) atau kemiringan untuk mengukur indeks bias cairan luar.</p>
  </details>
  <details>
  <summary><h3>E. Long Period Grating (LPG) versus Fiber Bragg Grating</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kisi berperiode ratusan mikrometer yang bekerja pada mode transmisi dengan kisi Bragg reflektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan mekanisme kopling ko-propagasi mode inti–kelongsong pada LPG dengan kontra-propagasi pada FBG [S-1], [S-3].</p>
  <h4>Poin bahasan</h4><p>Periode kisi LPG $\Lambda_{\text{LPG}} \sim 100\text{--}1000\,\mu\text{m}$, spektrum cekungan transmisi, serta sensitivitas tinggi terhadap indeks bias ambien dan kelengkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi pencocokan fasa LPG: $\lambda_{\text{res}}^{(m)} = (n_{\text{eff,core}} - n_{\text{eff,clad}}^{(m)}) \Lambda_{\text{LPG}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih indeks ($\Delta n_{\text{eff}} \sim 10^{-3}\text{--}10^{-2}$) terhadap penjumlahan pada FBG ($2 n_{\text{eff}} \approx 2{,}94$); ini menjelaskan mengapa periode LPG ratusan kali lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $n_{\text{eff,core}}=1{,}468$, $n_{\text{eff,clad}}^{(m)}=1{,}463$ ($\Delta n_{\text{eff}}=0{,}005$), dan target resonansi $\lambda=1550\text{ nm}$, periode LPG adalah $\Lambda_{\text{LPG}} = 1{,}55\times 10^{-6} / 0{,}005 = 310\,\mu\text{m}$. Latihan: hitung $\lambda_{\text{res}}$ jika $\Delta n_{\text{eff}}$ turun akibat kenaikan indeks bias larutan luar.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas sebagai pembanding arsitektur terhadap FBG.</p>
  <h4>Keterkaitan</h4><p>Menutup spektrum ragam kisi serat sebelum masuk ke pemodelan sensitivitas di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira LPG dapat dirangkai secara reflektif satu ujung tanpa cermin ujung serat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sensitivitas Regangan, Suhu, dan Tekanan pada FBG</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan mengkalibrasi koefisien sensitivitas linear maupun non-linear FBG terhadap tiga besaran fisis utama.</p>
  <details>
  <summary><h3>A. Sensitivitas Regangan Aksial dan Efek Fotoelastik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respons pergeseran panjang gelombang Bragg terhadap regangan tarik maupun tekan aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien sensitivitas regangan $K_\varepsilon$ menggunakan konstanta fotoelastik silika [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Regangan aksial $\varepsilon_z = \Delta L/L$, konstanta fotoelastik efektif $p_e$, rasio Poisson silika $\nu=0{,}17$, koefisien Pockels $p_{11}=0{,}113$, $p_{12}=0{,}252$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta\lambda_B}{\lambda_B} = (1 - p_e)\varepsilon_z$, dengan $p_e = \frac{n_{\text{eff}}^2}{2}[p_{12} - \nu(p_{11}+p_{12})] \approx 0{,}22$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\lambda_B$ dan $p_e$ untuk memperoleh kepekaan dalam satuan $\text{pm}/\mu\varepsilon$ ($1\,\mu\varepsilon = 10^{-6}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda_B=1550\text{ nm}$ dan $p_e=0{,}22$, kepekaan teoretis adalah $K_\varepsilon = 1550\times 0{,}78\times 10^{-3} = 1{,}209\text{ pm}/\mu\varepsilon$. Bila batang mengalami regangan tarik $\varepsilon=800\,\mu\varepsilon$, pergeseran puncak Bragg adalah $\Delta\lambda_B = 800\times 1{,}209 = 967{,}2\text{ pm} = 0{,}967\text{ nm}$. Latihan: hitung $K_\varepsilon$ pada pita operasi $850\text{ nm}$ dan $1310\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi regangan aksial seragam; efek regangan transversal ditinjau pada subbab tekanan dan polarisasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi konstanta kerja utama di Bab 5, 6, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $1{,}2\text{ pm}/\mu\varepsilon$ pada pita $850\text{ nm}$ atau $1310\text{ nm}$ tanpa menskalakan terhadap $\lambda_B$.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas Suhu, Ekspansi Termal, dan Efek Termo-Optik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi perubahan panjang fisik dan perubahan indeks bias terhadap pergeseran suhu FBG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien sensitivitas suhu $K_T$ dan menjelaskan mengapa efek termo-optik mendominasi silika [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi termal silika $\alpha_\Lambda = 0{,}55\times 10^{-6}\text{ K}^{-1}$, koefisien termo-optik $\zeta = \frac{1}{n_{\text{eff}}}\frac{dn_{\text{eff}}}{dT} \approx 6{,}67\times 10^{-6}\text{ K}^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta\lambda_B}{\lambda_B} = (\alpha_\Lambda + \zeta)\Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio $\zeta/\alpha_\Lambda \approx 12{,}1$; pada serat telanjang sekitar $92\%$ pergeseran suhu berasal dari perubahan indeks bias, bukan pemuaian panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda_B=1550\text{ nm}$, $K_T = 1550\times (0{,}55+6{,}67)\times 10^{-3} = 11{,}19\text{ pm/K}$ (sekitar $10\text{--}11\text{ pm/K}$ di lapangan). Kenaikan suhu $\Delta T=+50\,^\circ\text{C}$ menggeser puncak sebesar $\Delta\lambda_B = 50\times 11{,}19 = 559{,}6\text{ pm} \approx 0{,}560\text{ nm}$. Latihan: berapa $\mu\varepsilon$ regangan semu yang setara dengan perubahan suhu $10\,^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Pada rentang kriogenik ($<100\text{ K}$) atau suhu sangat tinggi ($>500\,^\circ\text{C}$), $\zeta(T)$ bersifat non-linear dan wajib dikalibrasi polinomial.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan masalah silang-sensitivitas (<em>cross-sensitivity</em>) pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FBG yang ditempel pada baja tetap memiliki $K_T \approx 11{,}2\text{ pm/K}$ padahal ekspansi termal baja ($11\times 10^{-6}\text{ K}^{-1}$) ikut meregangkan serat.</p>
  </details>
  <details>
  <summary><h3>C. Respons Terhadap Tekanan Hidrostatik dan Sensitivitas Terkemas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa FBG telanjang sangat tidak peka terhadap tekanan hidrostatik dan bagaimana pengemasan memperkuatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pergeseran Bragg akibat tekanan hidrostatik $P$ pada serat silika telanjang [S-2], [S-3].</p>
  <h4>Poin bahasan</h4><p>Modulus Young $E=72\text{ GPa}$, rasio Poisson $\nu=0{,}17$, kompresibilitas silika, dan transduser diafragma/polimer penguat tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta\lambda_B}{\lambda_B} = -\frac{(1-2\nu)}{E}P + \frac{n_{\text{eff}}^2}{2E}(1-2\nu)(2p_{12}+p_{11})P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sensitivitas hidrostatik serat telanjang (orde $-3\text{ pm/MPa}$); bila kebutuhan resolusi adalah kPa, desain kemasan mekanik untuk mengubah tekanan menjadi regangan aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $E=72\text{ GPa}$, $\nu=0{,}17$, $p_{11}=0{,}113$, $p_{12}=0{,}252$, $n_{\text{eff}}=1{,}468$, diperoleh faktor negatif sekitar $-3{,}07\times 10^{-6}\text{ MPa}^{-1}$, sehingga pada $\lambda_B=1550\text{ nm}$ sensitivitasnya hanya $\approx -4{,}76\text{ pm/MPa}$ ($-0{,}00476\text{ pm/kPa}$). Pada tekanan $10\text{ MPa}$ ($\approx 100\text{ bar}$), pergeseran hanya $-47{,}6\text{ pm}$. Latihan: hitung tekanan yang diperlukan untuk menyamai efek suhu $1\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga (FEA) rangka logam transduser secara rinci.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi aplikasi tekanan sumur minyak (Bab 18) dan tekanan intrakranial/vaskular medis (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan FBG tanpa kemasan penguat tekanan untuk mengukur tekanan fluida orde kPa.</p>
  </details>
  <details>
  <summary><h3>D. Regangan Transversal dan Efek Birefrinjen (Pemisahan Puncak)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi ketika beban samping (kompresi diametral) memecah puncak Bragg menjadi dua puncak polarisasi ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung selisih panjang gelombang antara mode polarisasi cepat dan lambat akibat perbedaan regangan $\varepsilon_x \ne \varepsilon_y$ [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Birefrinjen induksi tegangan $\Delta n = n_x - n_y$, sumbu polarisasi utama $x$ dan $y$, serta pemisahan puncak $\Delta\lambda_{xy}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda_{xy} = 2\Lambda(n_x - n_y) = \lambda_B \frac{n_{\text{eff}}^2}{2}(p_{12}-p_{11})(\varepsilon_y - \varepsilon_x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemisahan puncak sebagai indikator beban tekan transversal pada komposit atau bantalan; pastikan lebar pita interogator cukup untuk membedakan dua puncak yang saling berdekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila selisih regangan transversal mencapai $\varepsilon_y - \varepsilon_x = 1000\,\mu\varepsilon$ pada $\lambda_B=1550\text{ nm}$ dengan $n_{\text{eff}}=1{,}468$ dan $p_{12}-p_{11}=0{,}139$, maka pemisahan dua puncak adalah $\Delta\lambda_{xy} = 1550\times \frac{1{,}468^2}{2}\times 0{,}139\times 10^{-3} = 232{,}1\text{ pm}$. Latihan: jelaskan efeknya bila interogator hanya melacak satu titik maksimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas serat penahan polarisasi (PMF) khusus sebagai sensor suhu ganda (ditinjau di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pemantauan komposit tertanam di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan pelebaran atau terbelahnya puncak Bragg sebagai kerusakan kisi padahal disebabkan beban tekan lateral.</p>
  </details>
  <details>
  <summary><h3>E. Non-Linearitas pada Suhu Tinggi dan Regangan Besar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan batas validitas model linear ketika sensor bekerja di suhu kriogenik, tungku industri, atau regangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan koreksi polinomial orde dua pada kalibrasi suhu dan mengevaluasi batas regangan mekanik serat [S-1], [S-6].</p>
  <h4>Poin bahasan</h4><p>Koefisien linear $K_T^{(1)}$ dan kuadratik $K_T^{(2)}$, rentang regangan elastis silika, serta efek <em>creep</em> perekat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda_B(\Delta T) = K_T^{(1)}\Delta T + K_T^{(2)}(\Delta T)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan regresi polinomial minimal tiga titik kalibrasi (atau lima titik pada rentang lebar $>200\,^\circ\text{C}$) dan periksa residu maksimum terhadap target akurasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila model linear $11{,}2\text{ pm/K}$ dipakai pada $\Delta T=300\,^\circ\text{C}$ sementara suku kuadratik nyata adalah $K_T^{(2)}=0{,}010\text{ pm/K}^2$, galat sistematis akibat mengabaikan non-linearitas adalah $0{,}010\times 300^2 = 900\text{ pm}$ ($\approx 80\,^\circ\text{C}$). Latihan: hitung residu galat pada $\Delta T=50\,^\circ\text{C}$ dan tentukan kapan koreksi kuadratik wajib.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas relaksasi termal kisi Tipe I (yang telah dibahas pada Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan prosedur kalibrasi Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kemiringan kalibrasi suhu ruang ($20\text{--}60\,^\circ\text{C}$) langsung ke suhu $400\,^\circ\text{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teknik Dekopling Regangan–Suhu dan Kemasan Sensor FBG</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecahkan tantangan paling krusial dalam aplikasi lapangan: memisahkan perubahan regangan mekanik sejati dari pergeseran termal.</p>
  <details>
  <summary><h3>A. Metode FBG Referensi Bebas Regangan (Isolasi Mekanik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi paling praktis dan andal untuk kompensasi suhu menggunakan dua FBG yang berdekatan secara termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung regangan mekanik terkoreksi $\varepsilon$ dengan mengurangkan pembacaan sensor kompensasi suhu [S-2], [S-8].</p>
  <h4>Poin bahasan</h4><p>FBG aktif ($\lambda_{B1}$ terikat ke struktur) dan FBG referensi ($\lambda_{B2}$ terbungkus tabung kapiler bebas regangan di lokasi yang sama).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T = \Delta\lambda_{B2}/K_{T2}$ dan $\varepsilon = (\Delta\lambda_{B1} - K_{T1}\Delta T)/K_{\varepsilon 1}$; bila koefisien identik dan struktur memiliki $\alpha_s$, sertakan efek pemuaian struktur bebas $\alpha_s\Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua FBG berada pada kesetimbangan termal yang sama (jarak sedekat mungkin) dan tabung kapiler cukup kaku sehingga bebas dari regangan struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: struktur baja ($\alpha_s=11\times 10^{-6}\text{ K}^{-1}$) mengalami $\Delta T=+20\,^\circ\text{C}$. FBG referensi bebas regangan bergeser $\Delta\lambda_{B2}=20\times 11{,}2=224\text{ pm}$. FBG aktif pada baja bergeser total $\Delta\lambda_{B1}=680\text{ pm}$. Regangan total termasuk ekspansi termal baja adalah $(680-224)/1{,}21 = 376{,}9\,\mu\varepsilon$; regangan mekanik murni (akibat beban) adalah $376{,}9 - (20\times 11) = 156{,}9\,\mu\varepsilon$. Latihan: ulangi bila struktur adalah beton ($\alpha_s=10\times 10^{-6}\text{ K}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan selubung metalik kedap air tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Metode dasar sebelum melangkah ke matriks dual-parameter.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan pemuaian termal struktur bebas ($\alpha_s\Delta T$) sehingga suhu dianggap menimbulkan tegangan mekanik palsu.</p>
  </details>
  <details>
  <summary><h3>B. Metode Matriks Dual-Panjang Gelombang dan Dual-Kisi</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan inversi matriks $2\times 2$ untuk memisahkan $\Delta T$ dan $\varepsilon$ dari dua FBG yang memiliki sensitivitas berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung angka kondisi (<em>condition number</em>) matriks sensitivitas dan perambatan galat pembacaan interogator [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Matriks sensitivitas $\mathbf{K}$, determinan $D = K_{\varepsilon 1}K_{T2} - K_{\varepsilon 2}K_{T1}$, serta amplifikasi galat saat $D$ mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>$\begin{bmatrix}\Delta\lambda_1 \\ \Delta\lambda_2\end{bmatrix} = \begin{bmatrix}K_{\varepsilon 1}&K_{T1} \\ K_{\varepsilon 2}&K_{T2}\end{bmatrix}\begin{bmatrix}\varepsilon \\ \Delta T\end{bmatrix} \implies \begin{bmatrix}\varepsilon \\ \Delta T\end{bmatrix} = \frac{1}{D}\begin{bmatrix}K_{T2}&-K_{T1} \\ -K_{\varepsilon 2}&K_{\varepsilon 1}\end{bmatrix}\begin{bmatrix}\Delta\lambda_1 \\ \Delta\lambda_2\end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi determinan $D$ dan galat maksimum $|\delta\varepsilon|$ serta $|\delta T|$ dari ketidakpastian bacaan $\delta\lambda_1, \delta\lambda_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan FBG $1550\text{ nm}$ dan $850\text{ nm}$ memiliki $K_{\varepsilon 1}=1{,}21$, $K_{T1}=11{,}2$, $K_{\varepsilon 2}=0{,}66$, $K_{T2}=6{,}3$ (dalam $\text{pm}/\mu\varepsilon$ dan $\text{pm/K}$). Determinan $D = (1{,}21)(6{,}3)-(0{,}66)(11{,}2)=0{,}231$. Bila galat bacaan $\delta\lambda=1\text{ pm}$, galat terburuk suhu dapat mencapai $(1{,}21+0{,}66)/0{,}231 \approx 8{,}1\text{ K}$! Ini menunjukkan matriks buruk (<em>ill-conditioned</em>) untuk dua FBG silika murni. Latihan: hitung ulang galat suhu bila $K_{T2}$ ditingkatkan menjadi $20\text{ pm/K}$ melalui lapisan polimer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi berbasis pembelajaran mesin multi-sensor.</p>
  <h4>Keterkaitan</h4><p>Konsep pengkondisian matriks ini muncul kembali pada dekopling Brillouin (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan matriks dual-wavelength tanpa memeriksa amplifikasi galat dari determinan yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Kisi FBG pada Serat Penahan Polarisasi dan Serat Berdiameter Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mengulas alternatif fisik satu-titik (<em>single-point</em>) untuk meningkatkan determinan dekopling regangan–suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan keunggulan dan kerumitan integrasi FBG pada serat <em>birefringent</em> (PMF), <em>dual-diameter</em>, atau <em>tilted</em> FBG [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Sumbu cepat–lambat pada PMF (Panda/Bow-tie), <em>splicing</em> serat berbeda diameter inti/kelongsong, dan stabilitas perekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <em>stepped-diameter</em> FBG, rasio luas penampang menghasilkan perbedaan regangan $\varepsilon_2 / \varepsilon_1 = (d_1/d_2)^2$ sementara suhu tetap sama ($T_1=T_2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sambungan berdiameter berbeda ketika membutuhkan sensitivitas regangan berbeda tajam ($d_2/d_1=1{,}5\implies$ rasio $K_\varepsilon$ sebesar $2{,}25$) tanpa menambah kompleksitas polarisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FBG pada dua segmen berdiameter $d_1=80\,\mu\text{m}$ dan $d_2=125\,\mu\text{m}$ yang menerima gaya tarik sama $F$ mengalami rasio regangan $\varepsilon_1/\varepsilon_2 = (125/80)^2 = 2{,}44$. Dengan $K_T=11{,}2\text{ pm/K}$ dan $K_{\varepsilon 2}=1{,}21\text{ pm}/\mu\varepsilon$, $K_{\varepsilon 1}=2{,}95\text{ pm}/\mu\varepsilon$, sehingga $D = (2{,}95-1{,}21)(11{,}2)=19{,}5$ — jauh lebih baik daripada pasangan $1550/850\text{ nm}$. Latihan: hitung amplifikasi galat suhu untuk $\delta\lambda=1\text{ pm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail manufaktur serat PMF Panda atau Bow-tie.</p>
  <h4>Keterkaitan</h4><p>Alternatif langsung untuk subbab matriks dual-wavelength.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan konsentrasi tegangan di sambungan fusi (<em>splice</em>) dua serat berdiameter berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Efek Transfer Regangan dan Lapisan Perekat (Shear-Lag)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bagaimana ketebalan dan kekakuan perekat epoksi atau lapisan akrilat memengaruhi regangan yang benar-benar sampai ke inti serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung koefisien transfer regangan efektif menggunakan model <em>shear-lag</em> satu dimensi [S-8].</p>
  <h4>Poin bahasan</h4><p>Modulus geser perekat $G_p$, ketebalan lapisan perekat $h_p$, jari-jari luar kelongsong $r_f$, dan parameter konstanta redaman geser $\beta_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_f(z) = \varepsilon_s \left[1 - \frac{\cosh(\beta_s z)}{\cosh(\beta_s L_b/2)}\right]$ dengan $L_b$ panjang ikatan efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan panjang ikatan $L_b$ jauh lebih besar daripada panjang kisi $L$ dan gunakan perekat tipis dengan modulus geser tinggi (polimida atau epoksi struktural) agar $\varepsilon_f/\varepsilon_s \to 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila parameter transfer memberikan $\beta_s L_b/2 = 4{,}0$, maka di tengah kisi ($z=0$) rasio regangan yang ditransfer adalah $1 - 1/\cosh(4{,}0) = 1 - 1/27{,}31 = 0{,}963$ ($96{,}3\%$). Bila panjang ikatan dipendekkan hingga $\beta_s L_b/2=2{,}0$, transfer turun menjadi $1 - 1/3{,}76 = 73{,}4\%$. Latihan: jelaskan mengapa lapisan akrilat lunak menghasilkan nilai $\beta_s$ kecil dan menyebabkan distorsi spektrum.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan diferensial kesetimbangan geser dua dimensi secara penuh.</p>
  <h4>Keterkaitan</h4><p>Kritsis untuk validitas pemasangan sensor di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menempel FBG hanya tepat di atas panjang $10\text{ mm}$ kisinya di atas jaket akrilat lunak tanpa mengupas lapisan luar.</p>
  </details>
  <details>
  <summary><h3>E. Kemasan Mekanik untuk Penguatan Suhu, Regangan, dan Lingkungan Keras</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prinsip desain kemasan penguat (<em>transducer packaging</em>) guna melindungi serat tanpa merusak keterulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penguatan sensitivitas suhu menggunakan substrat logam berekspansi tinggi (aluminium/tembaga) [S-3], [S-8].</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi termal (CTE) substrat $\alpha_{\text{sub}}$, titik las atau epoksi suhu tinggi, dan perlindungan korosi/kelembapan.</p>
  <h4>Definisi &amp; notasi</h4><p>$K_{T,\text{kemas}} = \lambda_B [\zeta + \alpha_\Lambda + (1-p_e)(\alpha_{\text{sub}} - \alpha_\Lambda)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih substrat dengan CTE besar (misalnya aluminium $\alpha_{\text{sub}}=23\times 10^{-6}\text{ K}^{-1}$) bila membutuhkan sensor suhu berkepekaan tinggi, atau material Invar ($\alpha_{\text{sub}}\approx 1{,}2\times 10^{-6}\text{ K}^{-1}$) untuk stabilitas termal tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FBG $1550\text{ nm}$ yang direkatkan kaku pada batang aluminium ($\alpha_{\text{sub}}=23\times 10^{-6}\text{ K}^{-1}$) mengalami penguatan kepekaan suhu menjadi $K_{T,\text{kemas}} = 1550[6{,}67+0{,}55+0{,}78(23-0{,}55)]\times 10^{-3} = 38{,}3\text{ pm/K}$ ($3{,}4\times$ lipat serat telanjang). Latihan: hitung kepekaan suhu pada pelat baja tahan karat ($\alpha_{\text{sub}}=16\times 10^{-6}\text{ K}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanik detail baut, las laser, atau rumah baja tahan karat mengikuti praktik rekayasa mesin (Bidang 02).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sensor siap pakai untuk jaringan multi-titik di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan CTE jangka panjang antara perekat dan logam yang dapat memicu <em>creep</em> atau lepas rekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Multipleksing dan Interogasi Array FBG (WDM dan TDM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghubungkan puluhan hingga ratusan sensor FBG pada satu serat optik dan metode pembacaan spektral cepat.</p>
  <details>
  <summary><h3>A. Multipleksing Pembagian Panjang Gelombang (WDM)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas maksimum jumlah FBG yang dapat dirangkai seri pada satu pita sumber optik lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan jumlah sensor $N_{\text{WDM}}$ berdasarkan lebar pita sumber, jendela ayunan $\Delta\lambda_{\text{max}}$, dan pita penjaga (<em>guard band</em>) [S-2], [S-3].</p>
  <h4>Poin bahasan</h4><p>Lebar pita sumber $\Delta\lambda_{\text{src}}$, alokasi kanal $\Delta\lambda_{\text{ch}}$, pergeseran puncak maksimum $\pm\Delta\lambda_{\text{max}}$, dan <em>guard band</em> $\Delta\lambda_g$.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{\text{WDM}} = \left\lfloor \frac{\Delta\lambda_{\text{src}}}{2\Delta\lambda_{\text{max}} + \Delta\lambda_g} \right\rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rentang suhu dan regangan terburuk di lapangan terlebih dahulu agar tidak terjadi tumpang tindih spektral (<em>spectral overlap</em>) antar-kanal yang bertetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah interogator pita-C memiliki lebar pita $\Delta\lambda_{\text{src}}=40\text{ nm}$ ($1528\text{--}1568\text{ nm}$). Jika tiap sensor dirancang untuk regangan $\pm 1000\,\mu\varepsilon$ ($\pm 1{,}21\text{ nm}$) dan suhu $\pm 20\,^\circ\text{C}$ ($\pm 0{,}22\text{ nm}$), maka ayunan puncak $\Delta\lambda_{\text{max}}=1{,}43\text{ nm}$. Dengan <em>guard band</em> $\Delta\lambda_g=0{,}50\text{ nm}$, alokasi kanal $3{,}36\text{ nm}$, sehingga maksimum $N_{\text{WDM}}=\lfloor 40/3{,}36\rfloor=11$ sensor. Latihan: berapa kapasitas bila pita diperluas ke C+L ($80\text{ nm}$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penguat pita lebar EDFA/SLED (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Fondasi perancangan jaringan pemantauan struktur di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua FBG tanpa <em>guard band</em> yang cukup sehingga puncaknya bertumpuk saat suhu ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Multipleksing Pembagian Waktu (TDM) dan Efek Bayangan Spektral</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana puluhan hingga ratusan FBG berpanjang gelombang sama dapat dibedakan berdasarkan waktu tunda pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jarak minimum antar-FBG dari lebar pulsa laser serta mengevaluasi distorsi <em>spectral shadowing</em> [S-2], [S-3].</p>
  <h4>Poin bahasan</h4><p>Lebar pulsa optik $\tau_p$, jarak fisik minimum $d_{\text{min}}$, reflektansi rendah $R\ll 1$, dan efek redaman spektral bertingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{min}} = \frac{c\tau_p}{2 n_{\text{eff}}}$; untuk $N$ FBG berpanjang gelombang identik dengan reflektansi $R$, daya balik sensor ke-$N$ sebanding dengan $R(1-R)^{2(N-1)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih FBG bereflektansi sangat rendah ($R\approx 0{,}1\%\text{--}1\%$) pada larik TDM besar agar redaman kumulatif dari sensor depan tidak menenggelamkan sensor paling belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan lebar pulsa laser $\tau_p=10\text{ ns}$ dan $n_{\text{eff}}=1{,}468$, jarak fisik minimum agar pantulan dua FBG tidak bertumpuk adalah $d_{\text{min}} = \frac{2{,}998\times 10^8 \times 10\times 10^{-9}}{2\times 1{,}468} = 1{,}02\text{ m}$. Jika $N=100$ FBG bereflektansi $R=0{,}5\%$ dipasang seri, faktor atenuasi ke sensor terakhir adalah $(1-0{,}005)^{198}=0{,}371$ ($-4{,}31\text{ dB}$). Latihan: hitung atenuasi bila $R$ dinaikkan ke $5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail sakelar optik atau sirkuit pencacah waktu cepat (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Dikombinasikan dengan WDM untuk membentuk larik hibrida ribuan titik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan FBG bereflektansi tinggi ($>50\%$) dalam rantai TDM panjang.</p>
  </details>
  <details>
  <summary><h3>C. Interogator Filter Fabry–Pérot Tertala dan Laser Penyapu (Swept Laser)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua arsitektur pembacaan spektral paling umum dalam industri sensor FBG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi trade-off kecepatan sapuan (Hz–kHz), daya optik per kanal, resolusi, dan stabilitas kalibrasi panjang gelombang [S-2], [S-3].</p>
  <h4>Poin bahasan</h4><p>Filter Fabry–Pérot tertala (FFP-TF) berpasangan dengan sumber pita lebar (SLED) versus laser penyapu (<em>swept-wavelength laser</em>) berkecepatan tinggi; sel referensi gas HCN/acetylene.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju akuisisi $f_s$ menentukan frekuensi getaran Nyquist maksimum yang dapat diamati: $f_{\text{max}} = f_s / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan laser penyapu ketika memerlukan rasio SNR tinggi dan jarak jauh ($>10\text{ km}$) untuk ratusan sensor; gunakan sel gas referensi mutlak untuk menghilangkan <em>drift</em> piezoelektrik filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memantau frekuensi getaran jembatan hingga $50\text{ Hz}$ dengan aman, dipilih laju sapuan minimal $f_s\ge 5\times f_{\text{max}}=250\text{ Hz}$ (umumnya $1\text{ kHz}$). Pada $f_s=1\text{ kHz}$ dan rentang sapuan $40\text{ nm}$, kecepatan sapuan spektral adalah $40.000\text{ nm/s}$. Latihan: hitung selisih waktu antara pembacaan FBG di $1530\text{ nm}$ dan $1560\text{ nm}$ pada sapuan linear $1\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penggerak piezoelektrik atau kontrol PID laser.</p>
  <h4>Keterkaitan</h4><p>Menentukan kemampuan akuisisi dinamis di Bab 17 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>drift</em> termal filter penyapu karena mengandalkan pembacaan tegangan PZT tanpa sel referensi panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Interogator Berbasis Spektrometer CCD/InGaAs</h3></summary>
  <p><strong>Catatan:</strong> Mengulas arsitektur solid-state tanpa bagian bergerak untuk pembacaan FBG berkecepatan tinggi dan tahan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi piksel spektral dan menjelaskan peningkatan presisi melalui <em>centroid</em> atau pemasangan kurva Gaussian [S-2], [S-3].</p>
  <h4>Poin bahasan</h4><p>Kisi difraksi tetap, larik fotodioda InGaAs ($N_{\text{px}}=512$ atau $1024$ piksel), dispersi linear, dan interpolasi <em>sub-pixel</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi piksel $\Delta\lambda_{\text{px}} = \Delta\lambda_{\text{src}}/N_{\text{px}}$; algoritma <em>centroid</em>: $\lambda_c = \frac{\sum \lambda_i I_i}{\sum I_i}$ di atas ambang derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lebar puncak FBG mencakup sedikitnya $3\text{--}5$ piksel agar interpolasi <em>centroid</em> dapat menekan galat penentuan puncak hingga $<1/50$ ukuran piksel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spektrometer pita $40\text{ nm}$ dengan larik $512$ piksel memiliki $\Delta\lambda_{\text{px}} = 40/512 = 78{,}1\text{ pm/piksel}$. Dengan algoritma <em>centroid</em> (faktor peningkatan $1/50$ piksel), resolusi penentuan puncak mencapai $\approx 1{,}56\text{ pm}$ ($\approx 1{,}3\,\mu\varepsilon$). Latihan: hitung jumlah piksel minimum yang dibutuhkan untuk lebar puncak $0{,}25\text{ nm}$ agar stabil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas noise bacaan elektronik array InGaAs (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif kuat terhadap FFP-TF pada aplikasi pesawat dan kereta api.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lebar puncak FBG yang lebih sempit daripada satu piksel sehingga menghasilkan galat <em>peak-locking</em> periodik.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Berbasis Filter Sisi (Edge Filter) dan Pembagian Daya Rasio</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik interogasi sangat cepat (MHz) untuk sensor FBG tunggal menggunakan filter optik miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan kemiringan transmisi filter dengan sensitivitas tegangan dan rentang linier pergeseran Bragg [S-3].</p>
  <h4>Poin bahasan</h4><p>Kopler pembagi $50:50$, saluran sinyal tersaring $P_1$, saluran referensi $P_0$, dan rasio ternormalisasi $r_f = P_1/P_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daerah linear filter sisi: $\Delta\lambda_B = \Delta r_f / (dr_f/d\lambda)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan normalisasi rasio $P_1/P_0$ agar kebal terhadap fluktuasi daya sumber; batasi ayunan regangan di dalam daerah kemiringan linear filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>edge filter</em> memiliki transmisi berubah linear dari $10\%$ ke $90\%$ sepanjang $\Delta\lambda=2{,}0\text{ nm}$ (kemiringan $0{,}40\text{ nm}^{-1}$). Jika pergeseran FBG adalah $50\text{ pm}$ ($0{,}050\text{ nm}$), perubahan rasio ternormalisasi adalah $\Delta r_f = 0{,}020$ ($2{,}0\%$ skala penuh). Latihan: hitung rentang regangan maksimum sebelum puncak FBG keluar dari daerah linear $2{,}0\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk satu atau sedikit sensor dengan frekuensi sangat tinggi (ultrasonik/akustik).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembacaan FBG cepat menuju interferometer pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai saluran $P_1$ tanpa saluran referensi $P_0$ sehingga rugi tekuk kabel langsung dianggap getaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Interferometer Fabry–Pérot Serat Optik (EFPI dan IFPI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rongga interferensi mini di ujung atau di dalam serat optik untuk pengukuran tekanan, suhu ekstrem, dan perpindahan sub-nanometer.</p>
  <details>
  <summary><h3>A. Prinsip Interferensi Dua Berkas dan Rongga Fabry–Pérot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan pola rumbai (<em>fringes</em>) pantulan pada rongga udara atau silika paralel dengan reflektansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan intensitas reflektansi, <em>Free Spectral Range</em> (FSR), dan koefisien finesse rongga [S-3].</p>
  <h4>Poin bahasan</h4><p>Panjang rongga $L_c$, indeks bias medium pengisi $n_c$, reflektansi cermin $R_1, R_2$, dan selisih fasa bolak-balik $\delta = 4\pi n_c L_c/\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi dua berkas ($R_1,R_2 \ll 1$): $I_r(\lambda) \approx I_0[R_1 + R_2 - 2\sqrt{R_1 R_2}\cos(4\pi n_c L_c/\lambda)]$; jarak antar-puncak $\text{FSR} = \frac{\lambda^2}{2 n_c L_c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jarak dua puncak berurutan $\lambda_1$ dan $\lambda_2$ dalam spektrum pantulan untuk mengekstrak panjang rongga absolut $L_c = \frac{\lambda_1\lambda_2}{2 n_c |\lambda_2-\lambda_1|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga udara ($n_c=1{,}00$) dengan panjang $L_c=50{,}0\,\mu\text{m}$ di sekitar $\lambda=1550\text{ nm}$ menghasilkan $\text{FSR} = \frac{(1{,}55\times 10^{-6})^2}{2(1{,}00)(50\times 10^{-6})} = 24{,}03\text{ nm}$. Perubahan rongga sebesar $\Delta L_c=1{,}0\,\mu\text{m}$ menggeser puncak interferensi sebesar $\Delta\lambda = \lambda\frac{\Delta L_c}{L_c} = 31{,}0\text{ nm}$. Latihan: hitung FSR bila rongga diisi silika ($n_c=1{,}468$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi Airy multi-pantulan untuk rongga finesse tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar desain sensor EFPI dan IFPI pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa medium kaca pada ujung serat memberikan pergeseran fasa pantul $\pi$ sehingga bentuk rumus memiliki tanda minus pada suku interferensi.</p>
  </details>
  <details>
  <summary><h3>B. Extrinsic Fabry–Pérot Interferometer (EFPI)</h3></summary>
  <p><strong>Catatan:</strong> Membahas konstruksi rongga udara di luar serat yang diapit oleh ujung serat dan diafragma pemantul untuk sensor tekanan dan perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung sensitivitas perpindahan dan memodelkan berkurangnya visibilitas rumbai akibat divergensi berkas [S-3].</p>
  <h4>Poin bahasan</h4><p>Ujung serat <em>cleaved</em>, selubung kapiler kaca/silika, diafragma elastis, serta sudut divergensi Gaussian dari NA serat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk diafragma bundar berjari-jari $a$, ketebalan $h$, modulus Young $E$, defleksi pusat akibat tekanan $P$ adalah $\Delta L_c = \frac{3(1-\nu^2)a^4}{16 E h^3}P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga panjang rongga $L_c$ tetap pendek ($<150\,\mu\text{m}$) agar berkas yang memantul balik dari diafragma tetap masuk ke inti mode tunggal tanpa menurunkan kontras rumbai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diafragma silika ($E=72\text{ GPa}$, $\nu=0{,}17$) berjari-jari $a=1{,}0\text{ mm}$ dan tebal $h=50\,\mu\text{m}$ yang menerima tekanan $P=10\text{ kPa}$ mengalami defleksi $\Delta L_c = \frac{3(1-0{,}17^2)(10^{-3})^4(10^4)}{16(72\times 10^9)(50\times 10^{-6})^3} = 0{,}202\,\mu\text{m}$. Pada rongga $L_c=40\,\mu\text{m}$ ($\lambda=1550\text{ nm}$), ini menggeser spektrum sebesar $7{,}84\text{ nm}$. Latihan: hitung defleksi jika ketebalan diafragma digandakan menjadi $100\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi mikromesin MEMS silikon untuk diafragma.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk sensor kateter tekanan medis di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai rongga udara terlalu panjang tanpa lensa kolimator sehingga sinyal balik melemah drastis.</p>
  </details>
  <details>
  <summary><h3>C. Intrinsic Fabry–Pérot Interferometer (IFPI) Berbasis FBG atau Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rongga internal yang dibentuk langsung di dalam inti serat menggunakan sepasang cermin atau dua FBG identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan karakteristik suhu/regangan IFPI versus EFPI, terutama ketahanan kopling cahaya dan kemudahan pengemasan [S-3].</p>
  <h4>Poin bahasan</h4><p>Rongga silika solid, dua sambungan <em>splice</em> reflektif tipis ($\text{TiO}_2$), atau sepasang FBG kembar berjarak $L_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada IFPI, perubahan fasa total meliputi perubahan indeks sekaligus panjang: $\frac{\Delta\phi}{\phi} = (1 - p_e)\varepsilon + (\alpha_\Lambda + \zeta)\Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih EFPI bila menginginkan sensor regangan/tekanan yang sangat tidak peka terhadap suhu (karena $dn/dT$ udara kecil); pilih IFPI bila menginginkan kekuatan mekanik tinggi di sepanjang satu serat tanpa tabung kapiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah IFPI sepanjang $L_c=2{,}0\text{ mm}$ dalam silika ($n_c=1{,}468$) memiliki kepekaan suhu relatif yang sama dengan FBG ($\approx 7{,}22\times 10^{-6}\text{ K}^{-1}$), sehingga pada $\lambda=1550\text{ nm}$ perubahan fasa per kelvin adalah $\Delta\phi/\Delta T = \frac{4\pi(1{,}468)(2\times 10^{-3})}{1{,}55\times 10^{-6}}(7{,}22\times 10^{-6}) = 0{,}172\text{ rad/K}$. Latihan: hitung $\Delta\phi/\Delta\varepsilon$ untuk IFPI yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laser serat berbasis rongga Fabry–Pérot.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju multipleksing rongga panjang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menganggap IFPI bebas dari sensitivitas suhu seperti EFPI rongga udara.</p>
  </details>
  <details>
  <summary><h3>D. Pembacaan Interferometer Cahaya Putih (White-Light Interferometry)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik ekstraksi panjang rongga absolut $L_c$ dengan menggunakan sumber spektrum lebar dan spektrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan metode pelacakan puncak (<em>peak tracking</em>) dari transformasi Fourier/korelasi silang untuk menghindari ambiguitas $2\pi$ [S-3].</p>
  <h4>Poin bahasan</h4><p>Sumber SLED pita lebar, spektrometer resolusi tinggi, puncak pembungkus selubung interferensi, dan ketidakpastian absolut $L_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain bilangan gelombang $k=2\pi/\lambda$, spektrum adalah fungsi kosinus dengan frekuensi spasial $2 n_c L_c$: transformasi Fourier $I(k) \mapsto \tilde{I}(L)$ langsung memunculkan puncak di $L_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah data spektrum dari domain $\lambda$ ke domain bilangan gelombang $k=2\pi/\lambda$ melalui resampling merata sebelum menjalankan FFT guna mencegah pelebaran puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spektrometer dengan rentang $1520\text{--}1580\text{ nm}$ ($\Delta k = 2\pi(1/1520-1/1580)\times 10^9 = 1{,}57\times 10^5\text{ rad/m}$) memiliki resolusi perubahan panjang optik $\delta(n_c L_c) \approx \pi/\Delta k = 20{,}0\,\mu\text{m}$ dengan FFT biasa, yang dapat dipertajam menjadi sub-nanometer melalui pencocokan fasa lokal. Latihan: mengapa spektrum harus di-resample seragam dalam $k$, bukan $\lambda$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pembukaan fasa Hilbert atau <em>phase-shifting</em> secara mendalam (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode interogasi standar sensor EFPI komersial di bidang energi dan medis.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan FFT langsung terhadap array sumbu $\lambda$ yang seragam sehingga menghasilkan puncak melebar dan bias.</p>
  </details>
  <details>
  <summary><h3>E. Efek Multirongga dan Sensor Hibrida EFPI–FBG</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menggabungkan satu sensor FBG suhu tepat di belakang rongga EFPI untuk pengukuran tekanan dan suhu serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memisahkan spektrum berfrekuensi cepat (EFPI) dari puncak sempit (FBG) dalam satu jejak optik tunggal [S-3].</p>
  <h4>Poin bahasan</h4><p>Filter panjang gelombang pemisah, dekopling suhu ekspansi kapiler EFPI, dan rancangan sensor tunggal berdiameter $<250\,\mu\text{m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang rongga terkoreksi suhu: $L_c(P,T) = L_{c0} + S_P P + S_T \Delta T$, dengan $\Delta T$ diperoleh mandiri dari pergeseran FBG di dekat rongga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur FSR rongga EFPI jauh lebih besar daripada lebar pita FBG ($\text{FSR} > 10\text{ nm}$) dan jauhkan $\lambda_B$ FBG dari puncak atau lembah ekstrem yang dapat merusak visibilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ekspansi termal kapiler kaca memberikan sensitivitas suhu sisa pada EFPI sebesar $S_T = 20\text{ nm/K}$ sementara tekanan menghasilkan $S_P = 20\text{ nm/kPa}$, kenaikan suhu $5\,^\circ\text{C}$ tanpa kompensasi menimbulkan galat tekanan $5\text{ kPa}$. Pembacaan FBG pendamping dengan resolusi $0{,}1\,^\circ\text{C}$ menekan galat suhu sisa menjadi $0{,}1\text{ kPa}$. Latihan: sebutkan strategi mencegah pantulan FBG menenggelamkan sinyal EFPI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multipleksing puluhan rongga EFPI.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan interferometer satu-titik sebelum masuk ke interferometer dua-lengan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan FBG terlalu jauh dari kepala EFPI sehingga terdapat perbedaan suhu yang membatalkan kompensasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Interferometer Mach–Zehnder dan Michelson Serat Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua interferometer dua-lengan klasik berbasis kopler $2\times 2$ untuk penginderaan akustik, getaran, indeks bias, dan suhu.</p>
  <details>
  <summary><h3>A. Konfigurasi Mach–Zehnder Serat (MZI) dan Kondisi Pengaturan Lengan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalannya berkas cahaya melalui dua kopler $2\times 2$ dengan satu lengan pengindera dan satu lengan referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pergeseran fasa optik $\Delta\phi$ dan sensitivitas minimum berdasarkan panjang lengan $L_s$ [S-3].</p>
  <h4>Poin bahasan</h4><p>Kopler pembagi $3\text{ dB}$, panjang lengan pengindera $L_s$ dan referensi $L_r$, perbedaan jalur optik $\text{OPD} = n_{\text{eff}}(L_s-L_r)$, serta titik kuadratur ($\phi_0=\pi/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_1 = \frac{I_0}{2}(1 + V\cos\phi)$, $I_2 = \frac{I_0}{2}(1 - V\cos\phi)$, dengan $\phi = \frac{2\pi}{\lambda}n_{\text{eff}}(L_s - L_r)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasikan MZI di titik kuadratur ($\phi_0 = (2m+1)\pi/2$) di mana $|dI/d\phi|$ bernilai maksimum dan respons terhadap sinyal kecil $\delta\phi$ bersifat linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan pengindera MZI sepanjang $L_s=1{,}0\text{ m}$ ($n_{\text{eff}}=1{,}468$, $\lambda=1550\text{ nm}$) yang diberi regangan $\varepsilon=1{,}0\,\mu\varepsilon$ mengalami perubahan fasa $\Delta\phi = \frac{2\pi(1{,}468)(1{,}0)}{1{,}55\times 10^{-6}}(0{,}78\times 10^{-6}) = 4{,}64\text{ rad}$ — jauh lebih peka dibanding satu FBG. Latihan: berapa $\text{rad}$ pergeseran fasa untuk perubahan suhu $0{,}01\,^\circ\text{C}$ pada lengan yang sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modulator Mach–Zehnder elektro-optik yang sudah diuraikan di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman sensor akustik bawah air (hidrofon) dan pembanding Michelson.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua keluaran kopler memiliki fasa sama; kekekalan energi memaksa perbedaan fasa $\pi$ antara kedua port.</p>
  </details>
  <details>
  <summary><h3>B. Interferometer Michelson Serat Optik (MI)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas konfigurasi satu kopler $2\times 2$ dengan dua cermin ujung serat sehingga berkas melewati lengan pengindera dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan sensitivitas dua-lintasan MI terhadap MZI serta menganalisis kebutuhan cermin pemutar Faraday [S-3].</p>
  <h4>Poin bahasan</h4><p>Kopler tunggal $2\times 2$, cermin ujung <em>Faraday Rotator Mirror</em> (FRM), panjang lengan $L_s$ dan $L_r$, serta penghindaran <em>polarization fading</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_{\text{MI}} = \frac{4\pi}{\lambda}n_{\text{eff}}(L_s - L_r) = 2\phi_{\text{MZI}}$ untuk selisih panjang lengan fisik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang <em>Faraday Rotator Mirror</em> ($45^\circ$ rotasi satu arah, $90^\circ$ pulang-pergi) di kedua ujung lengan agar keadaan polarisasi kedua berkas kembali ortogonal secara otomatis dan membasmi <em>polarization fading</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah MI memiliki lengan pengindera $L_s=0{,}50\text{ m}$ dan mengalami regangan $1{,}0\,\mu\varepsilon$, pergeseran fasanya sama dengan MZI sepanjang $1{,}0\text{ m}$, yaitu $4{,}64\text{ rad}$ (faktor $2$ akibat lintasan pergi-pulang). Latihan: sebutkan kerugian utama MI terkait pantulan balik menuju sumber laser.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail optika kristal Faraday isolator.</p>
  <h4>Keterkaitan</h4><p>Konsep FRM relevan untuk stabilitas interferometer di lapangan (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan isolator optik di keluaran laser pada MI sehingga pantulan balik memicu instabilitas frekuensi laser.</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Modal In-Line (SMF–MMF–SMF dan Taper)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan MZI kompak dalam satu garis serat tanpa kopler terpisah dengan memanfaatkan interferensi mode inti dan kelongsong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jarak antar-cekungan spektral dari selisih indeks efektif dua mode $\Delta n_{\text{eff}}$ [S-3].</p>
  <h4>Poin bahasan</h4><p>Segmen serat mode jamak (MMF) atau <em>taper</em> adiabatik, selisih indeks $\Delta n_{\text{eff}}$, dan panjang segmen pengindera $L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi interferensi destruktif: $\Delta\phi = \frac{2\pi}{\lambda}\Delta n_{\text{eff}} L = (2m+1)\pi$; jarak antar-cekungan $\Delta\lambda = \frac{\lambda^2}{\Delta n_{\text{eff}} L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan struktur in-line ini untuk pengukuran indeks bias cairan ambien (karena mode kelongsong peka terhadap indeks luar sementara mode inti terisolasi) dalam ukuran milimeter hingga sentimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: interferometer in-line sepanjang $L=20{,}0\text{ mm}$ dengan $\Delta n_{\text{eff}}=0{,}0040$ pada $\lambda=1550\text{ nm}$ menghasilkan jarak antar-cekungan spektral $\Delta\lambda = \frac{(1{,}55\times 10^{-6})^2}{0{,}0040\times 0{,}020} = 30{,}0\text{ nm}$. Latihan: hitung panjang $L$ yang diperlukan agar $\Delta\lambda=15{,}0\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis numerik <em>beam propagation method</em> (BPM) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju sensor indeks bias biologis di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang koherensi yang sangat kecil diperlukan; justru karena $\Delta n_{\text{eff}}$ kecil, panjang koherensi sumber tidak seketat MZI lengan tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>D. Koherensi Sumber, Efek Drift Termal, dan Visibilitas Rumbai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara lebar spektrum sumber optik, perbedaan jalur optik (OPD), dan hilangnya kontras rumbai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung panjang koherensi sumber $L_{\text{coh}}$ dan batas ketidakseimbangan lengan maksimum $\Delta L_{\text{max}}$ [S-3].</p>
  <h4>Poin bahasan</h4><p>Panjang koherensi $L_{\text{coh}} \approx \lambda^2/\Delta\lambda_{\text{FWHM}}$, visibilitas rumbai $V(\text{OPD})$, dan redaman termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{OPD} = n_{\text{eff}}|L_s - L_r| \ll L_{\text{coh}}$ untuk menjaga $V\approx 1$ (untuk sumber Gaussian, $V$ turun ke $e^{-1}$ pada $\text{OPD}\sim L_{\text{coh}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan jenis sumber dengan arsitektur: sumber SLED lebar ($L_{\text{coh}}\sim 50\,\mu\text{m}$) wajib memakai lengan hampir seimbang; laser pita sempit ($\Delta\nu\sim 10\text{ kHz}$, $L_{\text{coh}}\sim \text{km}$) memungkinkan lengan referensi pendek dan kabel sensor sangat panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah SLED pada $1550\text{ nm}$ dengan lebar pita $\Delta\lambda=40\text{ nm}$ memiliki panjang koherensi $L_{\text{coh}} \approx (1550)^2/40 = 60{,}1\,\mu\text{m}$. Dalam serat ($n_{\text{eff}}=1{,}468$), selisih panjang lengan fisik $|L_s-L_r|$ harus $<40{,}9\,\mu\text{m}$ agar rumbai terlihat jelas. Latihan: hitung $L_{\text{coh}}$ untuk laser DFB berlebar pita $\Delta\nu=1\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail derau fasa laser (Buku 21/25).</p>
  <h4>Keterkaitan</h4><p>Menentukan persyaratan sumber pada Bab 9 dan 10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan SLED pita lebar ke MZI dengan selisih lengan $1\text{ cm}$ dan menganggap sistem rusak karena tidak ada rumbai.</p>
  </details>
  <details>
  <summary><h3>E. Pemudaran Polarisasi (Polarization Fading) dan Mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa gangguan tekuk pada salah satu lengan interferometer dua-arah dapat melenyapkan sinyal interferensi sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor visibilitas akibat ketidakcocokan sudut polarisasi $\psi$ serta memilih teknik mitigasi aktif atau pasif [S-3].</p>
  <h4>Poin bahasan</h4><p>Birefrinjen acak serat standar, sudut relatif pada bola Poincaré, serat PMF, FRM (khusus MI), dan deteksi <em>polarization diversity</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$V = V_0 |\cos(\psi/2)|$, sehingga sinyal hilang total ($V=0$) ketika kedua berkas tiba saling ortogonal ($\psi=\pi$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk MI, wajib pasang FRM; untuk MZI, gunakan serat penahan polarisasi (PMF) atau tiga fotodetektor pemisah polarisasi yang dijumlahkan secara kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gangguan mekanik pada kabel pengumpan memutar salah satu berkas sehingga selisih sudut pada bola Poincaré menjadi $\psi=120^\circ$, visibilitas rumbai turun menjadi $V=V_0\cos(60^\circ)=0{,}50 V_0$ (rugi daya sinyal interferensi $-6{,}0\text{ dB}$). Latihan: berapa kerugian dB pada $\psi=160^\circ$?</p>
  <h4>Batas Cakupan</h4><p>Penurunan aljabar bola Poincaré dan matriks Mueller tidak dilakukan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan stabilisasi polarisasi yang turut dipakai pada giroskop Sagnac (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira pemudaran polarisasi hanya terjadi pada serat jarak puluhan kilometer padahal tekukan kecil pada lengan $1\text{ m}$ sudah cukup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interferometer Sagnac dan Giroskop Serat Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah interferometer lintasan-tertutup (resiprokal) yang kebal terhadap <em>drift</em> termal lambat untuk pengukuran laju sudut dan gangguan getaran cepat.</p>
  <details>
  <summary><h3>A. Efek Sagnac dan Pergeseran Fasa Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selisih waktu tempuh dua berkas yang merambat berlawanan arah (*CW* dan <em>CCW</em>) di dalam kumparan serat berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pergeseran fasa Sagnac $\Delta\phi_S$ dan faktor skala giroskop serat optik (FOG) [S-3].</p>
  <h4>Poin bahasan</h4><p>Jari-jari kumparan $R$, panjang total serat $L$, jumlah lilitan $N=L/(2\pi R)$, luas kumparan $A=\pi R^2$, dan laju rotasi sudut $\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi_S = \frac{4\pi L R}{\lambda c}\Omega = \frac{8\pi N A}{\lambda c}\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa indeks bias $n$ saling meniadakan dalam pergeseran fasa Sagnac vakum ekuivalen; tingkatkan faktor skala dengan memperbesar $L$ dan $R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: giroskop serat optik memiliki $L=1000\text{ m}$, $R=0{,}050\text{ m}$, dan $\lambda=1550\text{ nm}$. Untuk rotasi bumi sebesar $\Omega_E = 15{,}04^\circ/\text{jam} = 7{,}29\times 10^{-5}\text{ rad/s}$, pergeseran fasa Sagnac adalah $\Delta\phi_S = \frac{4\pi(1000)(0{,}050)(7{,}29\times 10^{-5})}{(1{,}55\times 10^{-6})(2{,}998\times 10^8)} = 9{,}86\times 10^{-5}\text{ rad} \approx 98{,}6\,\mu\text{rad}$. Latihan: hitung $L$ minimum agar $\Delta\phi_S=1{,}0\text{ mrad}$ pada $\Omega=1{,}0^\circ/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan relativistik umum metrik ruang-waktu berputar dibahas di cabang Fisika Relativitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung subbab arsitektur FOG dan lokasi gangguan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor indeks bias $n$ sebagai pengali tambahan pada rumus pergeseran fasa Sagnac.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Minimum-Reciprocal untuk Giroskop Serat Optik (FOG)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa konfigurasi satu kopler sederhana memiliki bias fasa palsu dan bagaimana menambahkan kopler kedua serta polarisator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi syarat resiprositas pada lintasan CW dan CCW agar gangguan statis saling meniadakan [S-3].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi dua kopler (atau <em>Y-junction</em> optik terpadu), polarisator tunggal di port umum, dan modulator fasa <em>open-loop</em> maupun <em>closed-loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran interferensi tanpa bias: $I(\Delta\phi_S) = \frac{I_0}{2}(1 + \cos\Delta\phi_S)$, di mana kemiringan di $\Delta\phi_S=0$ bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan modulasi fasa sinusoidal $f_m = c/(2 n_{\text{eff}} L)$ (frekuensi tepat / <em>eigenfrequency</em>) di salah satu ujung kumparan untuk memindahkan titik operasi ke kuadratur dan mendeteksi tanda arah rotasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kumparan sepanjang $L=1000\text{ m}$ ($n_{\text{eff}}=1{,}468$), waktu tempuh satu putaran adalah $\tau = n_{\text{eff}}L/c = 4{,}90\,\mu\text{s}$, sehingga frekuensi tepat modulator adalah $f_m = 1/(2\tau) = 102{,}1\text{ kHz}$. Latihan: hitung $f_m$ untuk kumparan mini sepanjang $L=200\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail rancangan sirkuit umpan balik digital <em>closed-loop</em> (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kepekaan fase di sekitar nol pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sinyal dari port keluaran kedua kopler tunggal tanpa memastikan kedua berkas melewati jumlah pantulan/transmisi kopler yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Efek Shupe (Gradien Suhu Waktu-Varian) dan Lilitan Kuadrupol</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana perubahan suhu tidak merata di sepanjang kumparan menghasilkan fasa palsu meskipun lintasan bersimetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan secara fisis efek Shupe dan bagaimana teknik penggulungan kuadrupol (Q-winding) menekannya [S-3].</p>
  <h4>Poin bahasan</h4><p>Laju perubahan suhu $dT/dt$, jarak titik dari tengah kumparan $(L/2 - z)$, dan penggulungan bolak-balik simetris lapisan ganjil–genap.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi_{\text{Shupe}} = \frac{2\pi}{\lambda}\left(\frac{dn}{dT}+n\alpha\right)\int_0^{L/2} \frac{dT(z)}{dt}\frac{L-2z}{c/n}dz$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pasangan titik berjarak sama dari pusat kumparan ($z$ dan $L-z$) berdekatan secara fisik di dalam gulungan melalui pola kuadrupol agar keduanya mengalami $dT/dt$ identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua berkas yang melewati titik $z=0$ dan $z=L$ terpisah waktu $\tau=4{,}90\,\mu\text{s}$ (untuk $L=1000\text{ m}$). Jika suhu di satu sisi berubah cepat $1{,}0\text{ K/s}$ sementara sisi lain $0\text{ K/s}$, perbedaan suhu efektif selama selisih waktu itu adalah $4{,}90\,\mu\text{K}$. Meskipun kecil, hal itu menggeser fasa orde $10^{-5}\text{ rad}$ — setara kecepatan putar bumi! Latihan: mengapa efek Shupe tidak terjadi bila perubahan suhu seragam di seluruh kumparan?</p>
  <h4>Batas Cakupan</h4><p>Model difusi panas 3D dalam kumparan tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata mengapa FOG kelas navigasi wajib menggunakan pelindung termal dan penggulungan khusus.</p>
  <h4>Kesalahan umum</h4><p>Menggulung serat selapis demi selapis dari satu ujung ke ujung lain (penggulungan heliks biasa) sehingga gradien termal langsung menjadi <em>drift</em> arah.</p>
  </details>
  <details>
  <summary><h3>D. Efek Non-Linear Kerr dan Sumber SLED Pita Lebar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penggunaan laser koheren tinggi justru merusak FOG melalui hamburan balik Rayleigh dan efek Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan ketidakseimbangan intensitas $I_{\text{CW}} \ne I_{\text{CCW}}$ dengan bias fasa non-resiprokal Kerr [S-3].</p>
  <h4>Poin bahasan</h4><p>Koefisien indeks non-linear silika $n_2 \approx 2{,}6\times 10^{-20}\text{ m}^2/\text{W}$, koherensi rendah SLED/ASE, dan rasio pembagian kopler.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih fasa Kerr proporsional dengan $(P_{\text{CW}} - P_{\text{CCW}})$ untuk gelombang kontinu koheren, namun teredam saat memakai sumber pita lebar acak (ASE/SLED) karena statistik intensitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sumber ASE/SLED berpita lebar sekaligus untuk memangkas koherensi parasitik dari pantulan Rayleigh dan menekan bias Kerr hingga di bawah batas derau tembak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika selisih daya hanya $\Delta P = 10\,\mu\text{W}$ dalam inti efektif $A_{\text{eff}}=80\,\mu\text{m}^2$ ($L=1000\text{ m}$, $\lambda=1550\text{ nm}$, $n_2=2{,}6\times 10^{-20}\text{ m}^2/\text{W}$), pergeseran fasa Kerr untuk laser CW adalah $\Delta\phi_{\text{Kerr}} = \frac{2\pi n_2 L \Delta P}{\lambda A_{\text{eff}}} = 1{,}32\times 10^{-5}\text{ rad}$, cukup untuk mengacaukan pembacaan rotasi bumi. Latihan: hitung penurunan bias bila ketidakseimbangan daya ditekan menjadi $1\,\mu\text{W}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas soliton atau efek non-linear Kerr telekomunikasi (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Melengkapi batasan sumber optik untuk seluruh interferometer presisi.</p>
  <h4>Kesalahan umum</h4><p>Memakai laser DFB pita sangat sempit di dalam FOG tanpa menyadari ledakan derau hamburan Rayleigh dan Kerr.</p>
  </details>
  <details>
  <summary><h3>E. Loop Sagnac sebagai Sensor Gangguan dan Deteksi Lokasi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ketergantungan fasa Sagnac terhadap posisi gangguan waktu-varian $z$ untuk melokalisasi getaran atau kebocoran pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan lokasi gangguan dari perbandingan frekuensi atau sinyal interferensi ganda Sagnac–Michelson [S-3], [S-4].</p>
  <h4>Poin bahasan</h4><p>Posisi gangguan $z$ dari salah satu ujung loop sepanjang $L$, komponen gangguan frekuensi $\omega_d$, dan pergeseran fasa proporsional jarak dari titik tengah loop.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi_d(t) \propto \sin\!\left[\frac{\omega_d n_{\text{eff}}}{c}\left(\frac{L}{2}-z\right)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika gangguan terjadi tepat di titik tengah ($z=L/2$), kedua berkas tiba bersamaan sehingga sinyal saling meniadakan; untuk melokalisasi $z$, gabungkan dua loop dengan titik tengah berbeda atau kombinasikan Sagnac dengan Mach–Zehnder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran pipa berfrekuensi $f_d=10\text{ kHz}$ ($\omega_d=6{,}28\times 10^4\text{ rad/s}$) di ujung loop $L=10\text{ km}$ ($z=0$, $L/2=5000\text{ m}$) memberi sudut tunda $\frac{\omega_d n_{\text{eff}} L}{2c} = 1{,}54\text{ rad}$ ($\sin(1{,}54)\approx 1{,}00$, sensitivitas maksimum!). Latihan: pada frekuensi berapa muncul titik buta (<em>null frequency</em>) pertama pada lokasi $z=0$?</p>
  <h4>Batas Cakupan</h4><p>Sensor getaran terdistribusi Rayleigh ($\Phi$-OTDR) yang lebih fleksibel dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian interferometer klasik sebelum beralih ke demodulasi fasa di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap loop Sagnac tunggal mampu mendeteksi semua getaran di sepanjang kabel dengan kepekaan merata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengolahan Sinyal Interferometrik dan Pembukaan Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan cara mengubah variasi intensitas kosinus yang ambigu menjadi data besaran fisis linear bernilai kontinu.</p>
  <details>
  <summary><h3>A. Demodulasi Phase-Generated Carrier (PGC) untuk Interferometer Pasif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik modulasi fasa frekuensi pembawa $C\cos(\omega_c t)$ untuk membangkitkan pasangan sinyal kuadratur ($I$ dan $Q$) tanpa umpan balik aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan kedalaman modulasi optimal $C=2{,}63\text{ rad}$ agar amplitudo harmonik pertama dan kedua seimbang [S-3].</p>
  <h4>Poin bahasan</h4><p>Sinyal pembawa $\omega_c$, fungsi Bessel jenis pertama $J_1(C)$ dan $J_2(C)$, deteksi sinkron (pencampuran dan tapis lolos-rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_1 = -k V J_1(C)\sin\phi_s$, $V_2 = -k V J_2(C)\cos\phi_s$; dipilih $C\approx 2{,}63\text{ rad}$ sehingga $J_1(C)=J_2(C)\approx 0{,}462$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pencampuran sinyal fotodetektor dengan $\cos(\omega_c t)$ dan $\cos(2\omega_c t)$, tapis lolos-rendah untuk membuang komponen frekuensi tinggi, lalu lanjutkan dengan algoritma $\text{atan2}$ atau <em>differentiate-and-cross-multiply</em> (DCM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila sinyal terukur menghasilkan $V_1 = 0{,}231\text{ V}$ dan $V_2 = -0{,}231\text{ V}$ setelah tapis lolos-rendah, maka $\phi_s = \text{atan2}(-V_1, -V_2) = \text{atan2}(-0{,}231, 0{,}231) = -0{,}785\text{ rad}$ ($-45^\circ$). Latihan: jelaskan efeknya bila kedalaman modulasi $C$ meleset menjadi $1{,}84\text{ rad}$ ($J_1(1{,}84)=0{,}582$, $J_2(1{,}84)=0{,}316$).</p>
  <h4>Batas Cakupan</h4><p>Implementasi digital FPGA/DSP untuk pencampur tidak dibahas (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode standar pembacaan hidrofon MZI/MI dan $\Phi$-OTDR.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketergantungan $J_1(C)$ dan $J_2(C)$ terhadap perubahan panjang lengan/laser sehingga muncul distorsi elips pada diagram Lissajous.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Heterodin dan Homodin Kuadratur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan demodulasi berbasis kopler $3\times 3$ pasif (homodin) versus penggeser frekuensi akusto-optik (heterodin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pergeseran fasa dari tiga keluaran kopler $3\times 3$ bersimetri [S-3].</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa instrinsik $120^\circ$ ($2\pi/3$) pada kopler $3\times 3$, frekuensi antara IF dari AOM (<em>Acousto-Optic Modulator</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kopler $3\times 3$ simetris ($I_k = A + B\cos(\phi + 2\pi(k-1)/3)$): $\tan\phi = \frac{\sqrt{3}(I_2 - I_3)}{2I_1 - I_2 - I_3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kopler $3\times 3$ ketika memerlukan kepekaan tinggi tanpa komponen aktif di ujung sensor; gunakan heterodin AOM ketika membutuhkan kekebalan penuh terhadap derau intensitas frekuensi rendah ($1/f$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga port keluaran kopler $3\times 3$ pada suatu saat terbaca $I_1=0{,}80$, $I_2=0{,}35$, dan $I_3=0{,}35$. Maka $2I_1-I_2-I_3=0{,}90$ dan $I_2-I_3=0$, sehingga $\phi = \text{atan2}(0, 0{,}90)=0\text{ rad}$. Bila $I_1=0{,}35$, $I_2=0{,}77$, $I_3=0{,}38$, diperoleh $\phi \approx \text{atan2}(\sqrt{3}(0{,}39), -0{,}45) = 2{,}15\text{ rad}$. Latihan: buktikan bahwa suku DC $A$ tereliminasi sempurna dari persamaan rasio.</p>
  <h4>Batas Cakupan</h4><p>Rincian fisik sel akusto-optik (AOM) diuraikan di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Sangat populer untuk sensor getaran/akustik berbasis serat optik.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ketiga cabang kopler $3\times 3$ di lapangan selalu tepat $120^\circ$ dan memiliki rugi sama tanpa kalibrasi awal.</p>
  </details>
  <details>
  <summary><h3>C. Pembukaan Fasa (Phase Unwrapping) dan Lompatan $2\pi$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memulihkan fasa kontinu $\phi_u(t)$ dari fasa terbungkus (<em>wrapped</em>) $\phi_w(t) \in (-\pi, \pi]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi lompatan fasa $>\pi$ dan mengevaluasi syarat laju pencuplikan agar pembukaan fasa tidak gagal [S-3].</p>
  <h4>Poin bahasan</h4><p>Fasa terbungkus $\phi_w[k]$, selisih antar-sampel $\Delta\phi_w[k] = \phi_w[k] - \phi_w[k-1]$, batas Nyquist fasa $|\phi_u[k]-\phi_u[k-1]| < \pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Delta\phi_w > \pi$, kurangi $2\pi$; jika $\Delta\phi_w < -\pi$, tambahkan $2\pi$; lalu akumulasikan ke $\phi_u[k]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan laju pencuplikan $f_s$ mencukupi perubahan fasa maksimum ($f_s > 2\cdot |d\phi/dt|_{\text{max}} / (2\pi)$ atau minimal $4$ sampel per periode rumbai).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: urutan tiga nilai fasa terbungkus adalah $[2{,}70, -2{,}95, -2{,}40]\text{ rad}$. Selisih mentah pertama adalah $-2{,}95 - 2{,}70 = -5{,}65 < -\pi$; maka tambahkan $2\pi=6{,}283$ sehingga kenaikan sejati adalah $+0{,}633\text{ rad}$, dan fasa kontinu menjadi $[2{,}70, 3{,}333, 3{,}883]\text{ rad}$. Latihan: apa yang terjadi jika perubahan fasa sejati per sampel sebesar $+3{,}5\text{ rad}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembukaan fasa spasial 2D untuk pencitraan optik.</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan di seluruh pengolahan data FPI, MZI, MI, dan $\Phi$-OTDR.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>unwrap</em> pada sinyal yang berderau tinggi tanpa tapis awal sehingga satu lonjakan derau memicu kesalahan pergeseran $2\pi$ permanen.</p>
  </details>
  <details>
  <summary><h3>D. Batas Derau Fasa dan Sensitivitas Deteksi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi sinyal terkecil yang dapat dideteksi interferometer berdasarkan lantai derau termal, <em>shot noise</em>, dan derau fasa laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi regangan atau tekanan ekuivalen dalam satuan $\text{rad}/\sqrt{\text{Hz}}$ [S-3], [S-4].</p>
  <h4>Poin bahasan</h4><p>Rapat spektral derau fasa $S_\phi^{1/2}$ ($\text{rad}/\sqrt{\text{Hz}}$), derau tembak kuantum (<em>shot noise</em>), dan derau fasa laser $\propto \Delta\nu\cdot \tau^2$ pada interferometer tak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas <em>shot noise</em> fasa pada kuadratur: $\delta\phi_{\text{shot}} = \sqrt{\frac{2q\Delta f}{\mathcal{R} P_0}}$ dengan $\mathcal{R}$ responsivitas detektor dan $\Delta f$ lebar pita.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan lebar pita deteksi $\Delta f$ bila memantau sinyal nada tunggal, dan minimalkan ketidakseimbangan jalur optik agar derau frekuensi laser tidak berubah menjadi derau fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fotodetektor InGaAs ($\mathcal{R}=0{,}90\text{ A/W}$) menerima daya optik rata-rata $P_0=0{,}50\text{ mW}$ dalam lebar pita $\Delta f=1\text{ Hz}$. Batas <em>shot noise</em> fasa adalah $\delta\phi_{\text{shot}} = \sqrt{\frac{2(1{,}602\times 10^{-19})(1)}{0{,}90\times 5{,}0\times 10^{-4}}} = 2{,}67\times 10^{-8}\text{ rad}/\sqrt{\text{Hz}}$. Latihan: berapa kali lipat perbaikan SNR fasa bila daya dinaikkan menjadi $2{,}0\text{ mW}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail derau penguat elektronik (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kinerja sensor seismik/akustik di Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan spesifikasi $\delta\phi$ dua sensor tanpa menyertakan satuan akar lebar pita ($\sqrt{\text{Hz}}$).</p>
  </details>
  <details>
  <summary><h3>E. Pembangkitan Kurva Lissajous dan Kalibrasi Non-Linearitas Optik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur diagnostik praktis untuk mendeteksi ketidakseimbangan amplitudo, offset DC, dan galat ortogonalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi bentuk elips miring pada plot $I$ versus $Q$ dan melakukan koreksi penormalan <em>ellipse fitting</em> [S-3].</p>
  <h4>Poin bahasan</h4><p>Sumbu elips $(A_I, A_Q)$, offset DC $(O_I, O_Q)$, dan deviasi sudut kuadratur $\delta\alpha$ dari $90^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model terdistorsi: $I = O_I + A_I\cos\phi$, $Q = O_Q + A_Q\sin(\phi + \delta\alpha)$; setelah estimasi parameter melalui <em>least-squares fitting</em>, fasa murni dipulihkan dengan $\phi = \text{atan2}\!\left(\frac{Q-O_Q}{A_Q} - \frac{I-O_I}{A_I}\sin\delta\alpha, \frac{I-O_I}{A_I}\cos\delta\alpha\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar sinyal minimal satu siklus $2\pi$, lakukan pencocokan elips Heydemann, lalu terapkan transformasi koreksi lingkaran sebelum memanggil $\text{atan2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika galat kuadratur mencapai $\delta\alpha=10^\circ$ tanpa koreksi sementara amplitudo dan offset sudah nol, maka pada $\phi=0^\circ$ ($I=1$, $Q=\sin 10^\circ=0{,}174$) perhitungan langsung $\text{atan2}(Q,I)$ memberikan galat $+9{,}85^\circ$ ($0{,}172\text{ rad}$). Latihan: bagaimana pengaruh offset DC sebesar $10\%$ dari amplitudo terhadap galat fasa maksimum?</p>
  <h4>Batas Cakupan</h4><p>Algoritma komputasi optimasi non-linear lanjutan diserahkan ke Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian sensor titik dan interferometer; berikutnya beralih ke penginderaan terdistribusi (Bab 11–16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan amplitudo $I$ dan $Q$ hanya menggeser skala linear padahal menimbulkan harmonik palsu $2\phi$ pada keluaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hamburan Balik Spontan dalam Serat: Rayleigh, Brillouin, dan Raman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga mekanisme hamburan balik di dalam kaca silika yang memungkinkan seluruh bentang serat berfungsi sebagai sensor kontinu tanpa kisi.</p>
  <details>
  <summary><h3>A. Spektrum Hamburan Balik Spontan dan Pergeseran Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan intensitas relatif, lebar garis, dan kepekaan fisis hamburan elastik (Rayleigh) versus non-elastik (Brillouin dan Raman).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan komponen spektral Rayleigh, Brillouin Stokes/anti-Stokes, dan Raman Stokes/anti-Stokes pada serat silika [S-4].</p>
  <h4>Poin bahasan</h4><p>Pita pusat Rayleigh ($\Delta\nu=0$), doublet Brillouin ($\Delta\nu_B\approx\pm 10{,}8\text{ GHz}$ pada $1550\text{ nm}$), dan pita lebar Raman ($\Delta\nu_R\approx\pm 13{,}2\text{ THz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam satuan panjang gelombang di sekitar $1550\text{ nm}$, pergeseran Brillouin adalah $\Delta\lambda_B\approx 0{,}087\text{ nm}$ sedangkan Raman mencapai $\Delta\lambda_R\approx \pm 100\text{ nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kebutuhan besaran ukur ke kanal hamburan: pilih Raman anti-Stokes untuk suhu murni bebas regangan; pilih Brillouin untuk regangan dan suhu jarak jauh; pilih Rayleigh koheren untuk getaran akustik dan presisi sub-milimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda=1550\text{ nm}$ ($f_0 = 193{,}4\text{ THz}$), pergeseran Raman $\Delta\nu_R = 13{,}2\text{ THz}$ menghasilkan pita Stokes di $f_S = 180{,}2\text{ THz}$ ($\lambda_S = 1663{,}7\text{ nm}$) dan anti-Stokes di $f_{AS} = 206{,}6\text{ THz}$ ($\lambda_{AS} = 1451{,}1\text{ nm}$). Latihan: hitung selisih panjang gelombang Brillouin untuk $\Delta\nu_B = 10{,}8\text{ GHz}$ di sekitar $1550\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tensor polarisabilitas kuantum hamburan cahaya (Buku 20/Fisika Kuantum).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual untuk seluruh Bab 12 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap intensitas Raman setara Rayleigh; faktanya daya balik Raman sekitar $30\text{ dB}$ lebih lemah daripada Rayleigh.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Time-of-Flight (OTDR) dan Resolusi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara lebar pulsa laser, laju pencuplikan penerima, dan kemampuan memisahkan dua titik sepanjang serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi spasial $\Delta z$ dan laju pengulangan pulsa maksimum $f_{\text{rep}}$ agar tidak terjadi ambiguitas tumpang tindih pulsa [S-4].</p>
  <h4>Poin bahasan</h4><p>Panjang serat $L$, lebar pulsa optik $\tau_p$, kecepatan grup efektif $v_g = c/n_g$ ($n_g\approx 1{,}468$), dan posisi peristiwa $z = c t/(2 n_g)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta z = \frac{c\tau_p}{2 n_g}$; laju pengulangan maksimum $f_{\text{rep,max}} = \frac{c}{2 n_g L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lebar pulsa lebih sempit untuk mempertajam resolusi spasial, tetapi kompensasi penurunan energi pulsa dengan perataan (<em>averaging</em>) lebih banyak agar SNR terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serat sepanjang $L=10{,}0\text{ km}$ ($n_g=1{,}468$) memiliki waktu tempuh pergi-pulang $T_{\text{rt}} = \frac{2(1{,}468)(10^4)}{2{,}998\times 10^8} = 97{,}93\,\mu\text{s}$, sehingga laju pulsa maksimum adalah $f_{\text{rep,max}}=10{,}21\text{ kHz}$. Untuk resolusi spasial $\Delta z=1{,}0\text{ m}$, lebar pulsa harus $\tau_p = 9{,}79\text{ ns}$. Latihan: hitung $f_{\text{rep,max}}$ untuk serat $50\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail deteksi dead-zone konektor telekomunikasi (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Berlaku pada ROTDR (Bab 12), BOTDR (Bab 13), BOTDA (Bab 14), dan $\Phi$-OTDR (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memancarkan pulsa terlalu cepat ($f_{\text{rep}} > f_{\text{rep,max}}$) sehingga gema ujung belakang serat bercampur dengan pulsa berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Tangkapan Hamburan Balik dan Anggaran Daya Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya balik absolut yang sangat kecil (orde pikowatt–nanowatt) dari setiap elemen resolusi $\Delta z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi pengaruh apertur numerik (NA) dan rugi serat terhadap daya balik Rayleigh serta Raman [S-4].</p>
  <h4>Poin bahasan</h4><p>Koefisien hamburan Rayleigh $\alpha_R$, fraksi tangkapan balik $S = \frac{1}{4}\left(\frac{\text{NA}}{n_{\text{core}}}\right)^2$ (sekitar $10^{-3}$ untuk SMF), dan daya puncak pulsa $P_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_b(z) = P_p \cdot (\alpha_R S v_g \tau_p / 2) \cdot e^{-2\alpha z}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih rugi pergi-pulang ($2\alpha z$) terhadap batas sensitivitas detektor guna menentukan jangkauan maksimum sebelum diperlukan penguat EDFA atau perataan panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk serat SMF-28 dengan $\alpha=0{,}20\text{ dB/km}$ sepanjang $20\text{ km}$, atenuasi pergi-pulang mencapai $2\times 0{,}20\times 20 = 8{,}0\text{ dB}$ (daya balik turun ke $15{,}8\%$ dari nilai dekat pangkal serat). Latihan: hitung atenuasi pergi-pulang di ujung serat $40\text{ km}$ pada pita $1550\text{ nm}$ versus $1064\text{ nm}$ ($\alpha\approx 1{,}0\text{ dB/km}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan faktor tangkapan balik eksak berbasis integral profil indeks Bessel.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas jangkauan Raman DTS (Bab 12) dan BOTDR (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas ambang efek non-linear (SRS/SBS) ketika menaikkan daya puncak pulsa $P_p$.</p>
  </details>
  <details>
  <summary><h3>D. Batas Daya Non-Linear: Stimulated Raman dan Brillouin Scattering</h3></summary>
  <p><strong>Catatan:</strong> Menentukan daya puncak maksimum yang dapat diluncurkan ke serat sebelum distorsi non-linear mengacaukan profil suhu atau regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ambang daya SBS dan SRS untuk serat mode tunggal sepanjang $L_{\text{eff}}$ [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Panjang efektif $L_{\text{eff}} = (1-e^{-\alpha L})/\alpha$, luas efektif inti $A_{\text{eff}}$, koefisien penguatan Brillouin $g_B\approx 5\times 10^{-11}\text{ m/W}$, dan Raman $g_R\approx 1\times 10^{-13}\text{ m/W}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang quasi-CW: $P_{\text{SBS}} \approx \frac{21 A_{\text{eff}}}{g_B L_{\text{eff}}}$ (CW) atau lebih tinggi untuk pulsa pendek; $P_{\text{SRS}} \approx \frac{16 A_{\text{eff}}}{g_R L_{\text{eff}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi daya puncak pulsa di bawah ambang SBS/SRS (atau perlebar spektrum laser pompa pada Raman DTS) agar kurva peluruhan eksponensial tidak melengkung secara non-linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada serat SMF-28 ($A_{\text{eff}}=80\,\mu\text{m}^2$, $L_{\text{eff}}=20\text{ km}=2\times 10^4\text{ m}$), ambang SBS untuk gelombang kontinu adalah $P_{\text{SBS}} \approx \frac{21(8\times 10^{-11})}{(5\times 10^{-11})(2\times 10^4)} = 1{,}68\text{ mW}$ (untuk pulsa sempit $10\text{ ns}$ ambangnya naik ke ratusan miliwatt). Latihan: hitung ambang SRS CW pada serat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penguat Raman telekomunikasi (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Relevan langsung untuk optimasi energi pulsa pada Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan daya pulsa secara membabi buta untuk memperbaiki SNR hingga memicu pengurasan pompa (<em>pump depletion</em>).</p>
  </details>
  <details>
  <summary><h3>E. Perataan Sinyal (Averaging) dan Peningkatan Rasio Sinyal-terhadap-Derau</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi trade-off fundamental antara waktu pengukuran total, resolusi spasial, dan resolusi suhu/regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah perataan $M$ yang dibutuhkan guna menekan simpangan baku derau hingga target akurasi [S-4].</p>
  <h4>Poin bahasan</h4><p>Derau acak putih tak berkorelasi, jumlah jejak terukur $M$, dan peningkatan $\text{SNR}_V$ sebesar $\sqrt{M}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_M = \sigma_1 / \sqrt{M}$; waktu akuisisi total $t_{\text{acq}} \approx M / f_{\text{rep}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor $4$ pada jumlah perataan (dan waktu akuisisi) setiap kali ingin memangkas derau suhu sebesar setengahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satu jejak OTDR memiliki simpangan baku suhu $\sigma_1 = 8{,}0\text{ K}$ dan target sistem adalah $\sigma_M \le 0{,}5\text{ K}$, diperlukan perataan $M = (8{,}0/0{,}5)^2 = 256$ jejak. Pada $f_{\text{rep}}=10\text{ kHz}$, $256$ jejak hanya memakan $25{,}6\text{ ms}$; untuk target $0{,}1\text{ K}$ waktu naik $25\times$ menjadi $0{,}64\text{ s}$. Latihan: hitung waktu akuisisi bila jarak serat $40\text{ km}$ dan $M=16.384$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengkodean pulsa Golay atau Simplex (dibahas singkat pada Bab 12/14).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan segitiga trade-off (jarak, resolusi spasial, waktu ukur) di seluruh sensor terdistribusi.</p>
  <h4>Kesalahan umum</h4><p>Menilai spesifikasi resolusi suhu DTS ($0{,}1\,^\circ\text{C}$) tanpa melihat apakah data itu butuh waktu perataan $1\text{ detik}$ atau $10\text{ menit}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sensor Suhu Terdistribusi Raman (ROTDR / DTS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem pengukuran suhu terdistribusi paling mapan secara industri berbasis rasio hamburan Raman Stokes dan anti-Stokes.</p>
  <details>
  <summary><h3>A. Rasio Raman Anti-Stokes terhadap Stokes dan Statistik Bose–Einstein</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan suhu mutlak $T(z)$ dari perbandingan populasi fonon optik termal di dalam silika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio intensitas $R(T)$ dan sensitivitas suhu relatif Raman DTS [S-4], [S-7].</p>
  <h4>Poin bahasan</h4><p>Frekuensi pergeseran Raman silika $\Delta\nu_R \approx 13{,}2\text{ THz}$, konstanta Planck $h$, konstanta Boltzmann $k_B$, dan suhu mutlak $T$ (K).</p>
  <h4>Definisi &amp; notasi</h4><p>$R(T) = \frac{I_{AS}}{I_S} = \left(\frac{\lambda_S}{\lambda_{AS}}\right)^4 \exp\!\left(-\frac{h\Delta\nu_R}{k_B T}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung parameter energi fonon $h\Delta\nu_R / k_B \approx 633\text{ K}$; diferensiasikan untuk memperoleh sensitivitas relatif $\frac{1}{R}\frac{dR}{dT} = \frac{h\Delta\nu_R}{k_B T^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu ruang $T=300\text{ K}$, sensitivitas relatif rasio Raman adalah $\frac{633}{300^2} = 0{,}00703\text{ K}^{-1}$ ($0{,}70\%\text{ per K}$). Pada suhu $600\text{ K}$, sensitivitas turun menjadi $\frac{633}{600^2} = 0{,}18\%\text{ per K}$. Latihan: hitung rasio perubahan $I_{AS}/I_S$ ketika suhu naik dari $293\text{ K}$ ke $343\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi pergeseran puncak tunggal; spektrum Raman silika sebenarnya berupa pita lebar sehingga digunakan integrasi pita tapis WDM.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kalibrasi suhu dan koreksi redaman pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan derajat Celsius ($^\circ\text{C}$) secara langsung di dalam eksponensial Boltzmann alih-alih kelvin (K).</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Atenuasi Diferensial ($\Delta\alpha$) Sepanjang Serat</h3></summary>
  <p><strong>Catatan:</strong> Menangani perbedaan rugi propagasi antara pita panjang gelombang Stokes dan anti-Stokes yang menyebabkan kemiringan suhu semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan persamaan ekstraksi suhu $T(z)$ yang telah dikoreksi terhadap $\Delta\alpha = \alpha_{AS} - \alpha_S$ [S-4], [S-7].</p>
  <h4>Poin bahasan</h4><p>Koefisien rugi diferensial $\Delta\alpha$ (dalam $\text{Np/m}$ atau $\text{dB/km}$), posisi jarak $z$, dan suku kalibrasi alat $C_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{T(z)} = \frac{1}{T_0} - \frac{k_B}{h\Delta\nu_R}\left[\ln\!\left(\frac{R(z)}{R(0)}\right) + \Delta\alpha\, z\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi kumparan referensi di dekat pangkal dan ujung serat (atau metode <em>double-ended</em>) untuk mengukur nilai nyata $\Delta\alpha$ pada kabel yang terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada serat MMF pita $1064\text{ nm}$, bila $\Delta\alpha = 0{,}20\text{ dB/km} = 0{,}0461\text{ Np/km}$ sepanjang $z=10\text{ km}$, faktor koreksi $\Delta\alpha z = 0{,}461$. Tanpa koreksi pada $T_0=300\text{ K}$, suhu terbaca meleset sebesar $\Delta T \approx -0{,}461/0{,}00703 \approx -65{,}6\text{ K}$! Latihan: hitung galat suhu bila $\Delta\alpha$ meleset $0{,}02\text{ dB/km}$ pada jarak $5\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek tekuk lokal (<em>step loss</em>) secara terpisah (ditinjau pada subbab <em>double-ended</em>).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak validasi lapangan DTS sesuai IEC 61757-2-2 (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\Delta\alpha$ dari lembar data pabrik tanpa mengukur ulang pasca-instalasi kabel.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Single-Ended versus Double-Ended DTS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi pengukuran satu arah terhadap pengukuran dua arah dari kedua ujung loop serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana metode <em>double-ended</em> secara otomatis membatalkan rugi diferensial dan <em>step loss</em> akibat sambungan [S-4].</p>
  <h4>Poin bahasan</h4><p>Rasio maju $R_f(z)$ dari $z=0$ dan mundur $R_b(z)$ dari $z=L$; rata-rata geometrik $\sqrt{R_f(z)R_b(z)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sqrt{R_f(z)R_b(z)} = R_0 e^{-\frac{h\Delta\nu_R}{k_B T(z)}} e^{-\frac{1}{2}\Delta\alpha L}$ — faktor jarak $z$ hilang sempurna!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan arsitektur <em>double-ended</em> pada instalasi kabel yang rentan mengalami tekukan baru atau degradasi hidrogen (<em>hydrogen darkening</em>) selama masa pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah sambungan di $z=2{,}0\text{ km}$ pada loop $L=5{,}0\text{ km}$ mengalami kenaikan rugi diferensial lokal sebesar $0{,}15\text{ dB}$ ($0{,}0345\text{ Np}$), konfigurasi <em>single-ended</em> menunjukkan lonjakan suhu semu sekitar $4{,}9\text{ K}$ untuk seluruh titik $z>2{,}0\text{ km}$, sedangkan <em>double-ended</em> meredam bias posisi tersebut menjadi nol. Latihan: sebutkan kekurangan utama instalasi <em>double-ended</em> terkait konsumsi panjang kabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur <em>loop-back</em> paralel dengan sakelar optik.</p>
  <h4>Keterkaitan</h4><p>Penting untuk aplikasi sumur panas bumi dan terowongan kabel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan ujung serat ke dua kanal berbeda tanpa menyamakan kalibrasi panjang kabel $L$ secara tepat.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Serat Mode Jamak (MMF) versus Mode Tunggal (SMF) pada DTS</h3></summary>
  <p><strong>Catatan:</strong> Menimbang keunggulan tangkapan daya balik MMF $50/125\,\mu\text{m}$ terhadap jangkauan jauh rendah rugi SMF $9/125\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan dispersi modal, koefisien rugi, dan panjang maksimum efektif antara MMF dan SMF pada DTS [S-4].</p>
  <h4>Poin bahasan</h4><p>Apertur numerik MMF ($\text{NA}\approx 0{,}20$) versus SMF ($\text{NA}\approx 0{,}14$), dispersi antar-mode MMF yang melebarkan pulsa di atas $5\text{ km}$, dan penguat pada $1550\text{ nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi tangkapan balik $S_{\text{MMF}}/S_{\text{SMF}} \approx (\text{NA}_{\text{MMF}}/\text{NA}_{\text{SMF}})^2 \approx 2{,}0$ (belum termasuk daya luncur laser yang jauh lebih besar ke MMF tanpa batas non-linear).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih MMF pita $1064\text{ nm}$ untuk jangkauan $<5\text{--}10\text{ km}$ dengan resolusi spasial tajam ($0{,}5\text{--}1\text{ m}$); pilih SMF pita $1550\text{ nm}$ untuk jangkauan panjang ($20\text{--}40\text{ km}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jarak $1\text{ km}$ dengan MMF $50/125$ ber-dispersi modal $2{,}0\text{ ns/km}$ dan lebar pulsa awal $\tau_p=5{,}0\text{ ns}$, lebar pulsa efektif di ujung menjadi $\sqrt{5^2+2^2}=5{,}39\text{ ns}$ ($\Delta z\approx 0{,}55\text{ m}$). Namun pada jarak $10\text{ km}$, dispersi $20\text{ ns}$ melebarkan pulsa menjadi $20{,}6\text{ ns}$ ($\Delta z\approx 2{,}1\text{ m}$)! Latihan: pada jarak berapa dispersi modal mulai melampaui lebar pulsa awal $5{,}0\text{ ns}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail profil indeks <em>graded-index</em> (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman desain kabel sensor terdistribusi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih MMF untuk jalur pipa transmisi $30\text{ km}$ dan berharap resolusi spasial tetap $1\text{ m}$ di ujung jauh.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Kumparan Referensi, Efek Titik Panas, dan Pengkodean Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Membahas teknik lapangan untuk mengunci akurasi mutlak DTS dan meningkatkan SNR tanpa merusak resolusi spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji tangki es/air hangat untuk kalibrasi <em>gain/offset</em> serta memahami prinsip pengkodean pulsa Simplex/Golay [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Kumparan referensi internal ($T_{\text{int}}$), kumparan eksternal berpanjang $\ge 10\times \Delta z$, dan korelasi kode biner berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan SNR amplitudo melalui kode Simplex sepanjang $N_{\text{code}}$ bit adalah $\frac{N_{\text{code}}+1}{2\sqrt{N_{\text{code}}}} \approx \frac{\sqrt{N_{\text{code}}}}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gulung sedikitnya $15\text{--}30\text{ m}$ serat referensi pada suhu stabil yang dipantau termometer terkalibrasi (PT100); gunakan kode Simplex saat perlu memangkas waktu ukur pada jarak $>10\text{ km}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila panjang kode Simplex $N_{\text{code}}=255$ bit digunakan pada DTS $10\text{ km}$, peningkatan SNR adalah $\frac{256}{2\sqrt{255}} = 8{,}02\times$ ($+9{,}0\text{ dB}$ optik), sehingga waktu perataan dapat dipangkas hingga sekitar $64\times$ lebih cepat. Latihan: mengapa panjang kumparan referensi minimal harus berkali-kali lipat resolusi spasial $\Delta z$?</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis matriks Hadamard dan dekoding Golay berada di ranah pemrosesan sinyal digital (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan prosedur pengujian IEC 61757-2-2 pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya memakai satu titik kalibrasi ($T_{\text{offset}}$) tanpa memvalidasi kemiringan skala suhu pada dua suhu berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sensor Regangan dan Suhu Terdistribusi Brillouin (BOTDR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik satu-ujung (<em>single-ended</em>) berbasis hamburan Brillouin spontan yang ideal ketika akses hanya tersedia pada satu ujung kabel.</p>
  <details>
  <summary><h3>A. Pergeseran Frekuensi Brillouin (BFS) dan Kecepatan Akustik Silika</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan frekuensi Brillouin $\nu_B$ terhadap kecepatan gelombang akustik longitudinal $V_a$ dan indeks bias inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung $\nu_B$ teoretis dan menjelaskan sensitivitasnya terhadap regangan maupun suhu [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Frekuensi Brillouin $\nu_B$, kecepatan akustik silika $V_a \approx 5960\text{ m/s}$, indeks efektif $n_{\text{eff}}$, dan panjang gelombang pompa $\lambda_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nu_B = \frac{2 n_{\text{eff}} V_a}{\lambda_p}$; variasi linear: $\Delta\nu_B = C_\varepsilon \varepsilon + C_T \Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada serat SMF-28 standar pada $\lambda_p=1550\text{ nm}$, gunakan nilai awal tipikal $\nu_{B0}\approx 10{,}8\text{--}11{,}0\text{ GHz}$, $C_\varepsilon \approx 0{,}049\text{ MHz}/\mu\varepsilon$, dan $C_T \approx 1{,}07\text{ MHz/K}$ (wajib dikalibrasi ulang tiap batch serat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $n_{\text{eff}}=1{,}468$, $V_a=5960\text{ m/s}$, dan $\lambda_p=1550\text{ nm}$, diperoleh $\nu_B = \frac{2(1{,}468)(5960)}{1{,}55\times 10^{-6}} = 11{,}29\text{ GHz}$ (sedikit lebih tinggi dari SMF-28 terdoping Ge yang sekitar $10{,}85\text{ GHz}$). Kenaikan regangan $\varepsilon=500\,\mu\varepsilon$ menggeser $\nu_B$ sebesar $+24{,}5\text{ MHz}$. Latihan: berapa $\mu\varepsilon$ regangan semu akibat perubahan suhu $\Delta T=+10\text{ K}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan gelombang akustik–optik elektrostriksi secara penuh.</p>
  <h4>Keterkaitan</h4><p>Konstanta $C_\varepsilon$ dan $C_T$ ini dipakai ulang di Bab 14 (BOTDA) dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\nu_{B0}=10{,}85\text{ GHz}$ untuk semua jenis serat; serat terdoping tinggi atau <em>dispersion-shifted</em> bisa berbeda ratusan MHz.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Penguatan Brillouin (BGS) dan Profil Lorentzian</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk garis spektral Brillouin beserta batas pelebaran garis ketika lebar pulsa dipersempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pelebaran efektif BGS akibat konvolusi lebar garis intrinsik ($\approx 30\text{ MHz}$) dengan spektrum pulsa pompa [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Lebar garis intrinsik Brillouin $\Delta\nu_{B,\text{int}} \approx 30\text{ MHz}$, lebar spektrum pulsa $\Delta\nu_p \approx 1/\tau_p$, serta fungsi Lorentzian.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_B(\nu) = \frac{g_{B0}}{1 + [2(\nu-\nu_B)/\Delta\nu_B]^2}$; perkiraan lebar garis efektif $\Delta\nu_{B,\text{eff}} \approx \sqrt{\Delta\nu_{B,\text{int}}^2 + (1/\tau_p)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan batas fisik resolusi spasial $1\text{ m}$ ($\tau_p=10\text{ ns}$): karena $1/\tau_p=100\text{ MHz}$, spektrum melebar drastis sehingga ketidakpastian pencarian puncak $\nu_B$ meningkat tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pulsa $\tau_p=50\text{ ns}$ ($\Delta z\approx 5{,}1\text{ m}$, $1/\tau_p=20\text{ MHz}$), lebar garis efektif adalah $\sqrt{30^2+20^2}=36{,}1\text{ MHz}$. Bila pulsa dipersempit ke $\tau_p=10\text{ ns}$ ($\Delta z\approx 1{,}0\text{ m}$, $1/\tau_p=100\text{ MHz}$), lebar garis meledak ke $\sqrt{30^2+100^2}=104{,}4\text{ MHz}$. Latihan: mengapa BOTDR konvensional jarang mencapai resolusi spasial di bawah $1\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>pre-pump</em> dan <em>pulse-pair</em> dibahas pada Bab 14 (BOTDA).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas fundamental ketepatan pencarian puncak di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pulsa $5\text{ ns}$ pada BOTDR sambil berharap akurasi frekuensi Brillouin tetap $1\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Koheren Heterodin pada BOTDR</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa BOTDR memerlukan osilator lokal (LO) dan deteksi frekuensi radio (RF) untuk mengisolasi pita Brillouin yang hanya berjarak $0{,}087\text{ nm}$ dari Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan deteksi koheren terhadap pemfilteran optik langsung (<em>Fabry–Pérot/FPI</em>) dalam hal sensitivitas dan kompleksitas [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Osilator lokal (LO), pencampur koheren, <em>bandpass filter</em> RF pada $10\text{--}12\text{ GHz}$, dan pemindaian frekuensi $\nu$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus fotodetektor mengandung komponen beat $I_{\text{IF}} \propto 2\sqrt{P_B P_{\text{LO}}}\cos(2\pi f_{\text{IF}} t)$ yang menguatkan sinyal Brillouin sangat lemah jauh di atas derau termal penerima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sapu frekuensi LO atau tapis RF secara bertahap (misalnya langkah $2\text{--}5\text{ MHz}$ pada rentang $10{,}5\text{--}11{,}3\text{ GHz}$), lalu rekam jejak waktu untuk membangun peta 2D $(z, \nu)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila rentang frekuensi Brillouin dipindai dari $10{,}6\text{ GHz}$ hingga $11{,}2\text{ GHz}$ ($600\text{ MHz}$) dengan langkah $5\text{ MHz}$, diperlukan $121$ titik frekuensi. Jika tiap frekuensi membutuhkan $M=2000$ perataan pada $f_{\text{rep}}=2\text{ kHz}$ ($1\text{ s}$/frekuensi), total waktu ukur adalah $121\text{ s}$ ($\approx 2\text{ menit}$). Latihan: hitung penghematan waktu bila langkah frekuensi dinaikkan ke $10\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian penguat derau rendah RF (LNA) dan pencampur microwave dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa BOTDR memiliki waktu ukur lebih lambat daripada DTS namun hanya perlu satu ujung serat.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memisahkan puncak Brillouin dari Rayleigh menggunakan filter WDM tipis telekomunikasi biasa.</p>
  </details>
  <details>
  <summary><h3>D. Pengacakan Polarisasi (Polarization Scrambling) pada BOTDR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketergantungan sinyal beat heterodin terhadap keselarasan polarisasi cahaya balik dan osilator lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung peredaman sinyal akibat ketidakcocokan polarisasi dan menerapkan <em>polarization scrambler</em> atau penerima diversitas [S-4].</p>
  <h4>Poin bahasan</h4><p>Fluktuasi birefrinjen acak sepanjang serat, <em>polarization scrambler</em>, serta deteksi <em>polarization diversity</em> (dua cabang ortogonal $H$ dan $V$).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pencampuran koheren $m_p = \cos^2(\psi/2)$; dengan dua cabang ortogonal $I_{\text{tot}}^2 = I_H^2 + I_V^2$, sinyal selalu bernilai penuh bebas pudar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penerima diversitas polarisasi pada sistem pengukuran cepat; gunakan pengacak polarisasi (<em>scrambler</em>) bila waktu perataan cukup panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika polarisasi cahaya balik berotasi $90^\circ$ ($\psi=180^\circ$) relatif terhadap osilator lokal pada sistem satu polarisasi, efisiensi beat turun ke $0$ (puncak Brillouin menghilang!). Dengan penerima diversitas, jika kanal $H$ turun ke $0$, kanal $V$ menerima $100\%$ daya sinyal sehingga jumlah kuadrat tetap konstan. Latihan: mengapa sinyal Rayleigh turut terpengaruh fenomena yang sama pada $\Phi$-OTDR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail fisik pengacak polarisasi kristal lithium niobate.</p>
  <h4>Keterkaitan</h4><p>Juga krusial pada interaksi pompa–probe BOTDA di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan amplitudo lokal pada BOTDR sebagai kerusakan kabel padahal murni akibat rotasi polarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Algoritma Pencarian Puncak dan Estimasi Ketidakpastian BFS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metode pencocokan kurva Lorentzian, Gaussian, pseudo-Voigt, dan korelasi silang untuk mengekstrak $\nu_B(z)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung simpangan baku estimasi frekuensi Brillouin $\sigma_{\nu_B}$ dari lebar garis $\Delta\nu_B$, langkah frekuensi $\delta\nu$, dan SNR [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Pencocokan kurva non-linear kuadrat terkecil, bobot Lorentzian vs Gaussian, dan kriteria batas galat puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar garis efektif $\Delta\nu_B$, langkah pindai $\delta\nu$, rasio sinyal-terhadap-derau $\text{SNR}$, dan batas ketidakpastian $\sigma_{\nu_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi Cramér–Rao ketidakpastian puncak Brillouin: $\sigma_{\nu_B} \approx \frac{\sqrt{3}}{2}\frac{\Delta\nu_B}{\text{SNR}}\sqrt{\frac{\delta\nu}{\Delta\nu_B}}$; gunakan model pseudo-Voigt saat pulsa pendek karena profil merupakan konvolusi Lorentzian dan Gaussian/sinc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\Delta\nu_B=40\text{ MHz}$, $\text{SNR}=20$ ($13\text{ dB}$ optik / $26\text{ dB}$ daya listrik), dan langkah pindai $\delta\nu=4\text{ MHz}$, diperoleh $\sigma_{\nu_B} \approx 0{,}866\times \frac{40}{20}\times \sqrt{0{,}10} = 0{,}55\text{ MHz}$ — setara ketidakpastian regangan $\approx 11{,}2\,\mu\varepsilon$ atau suhu $\approx 0{,}51\text{ K}$. Latihan: hitung $\sigma_{\nu_B}$ jika SNR turun menjadi $5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode jaringan saraf tiruan (<em>deep learning</em>) untuk ekstraksi puncak Brillouin.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penilaian kinerja BOTDR dan BOTDA di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menentukan $\nu_B$ hanya dari titik maksimum diskret (<em>argmax</em>) sehingga galat dibatasi oleh langkah pindai $\delta\nu$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Domain Waktu Brillouin Terstimulasi (BOTDA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan arsitektur loop dua-ujung yang memanfaatkan penguatan Brillouin terstimulasi guna meningkatkan SNR puluhan dB dibanding BOTDR.</p>
  <details>
  <summary><h3>A. Fisika Hamburan Brillouin Terstimulasi (SBS) Pompa–Probe</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi dua gelombang kontra-propagasi (pulsa pompa dan gelombang kontinu probe) yang diperkuat oleh kisi akustik elektrostriksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung pergeseran daya probe $\Delta P_{\text{pr}}$ pada puncak resonansi Brillouin $\nu_p - \nu_{\text{pr}} = \nu_B$ [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Penguatan Brillouin terstimulasi, ambang SBS kontra-propagasi, dan interaksi gelombang akustik longitudinal.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pulsa pompa $P_p$, daya probe CW $P_{\text{pr}}$, koefisien penguatan $g_B$, panjang interaksi $\Delta z$, dan luas efektif inti $A_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rezim penguatan kecil: $G_B(z) = \frac{g_B P_p(z) \Delta z}{A_{\text{eff}}}$; untuk $\Delta P_{\text{pr}}/P_{\text{pr}} \approx G_B(z)$. Pastikan selisih frekuensi terkunci di sekitar $\Delta\nu \approx 10{,}8\text{ GHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa pompa $P_p=100\text{ mW}$ ($\tau_p=10\text{ ns}$, $\Delta z=1{,}0\text{ m}$) di dalam serat SMF-28 ($A_{\text{eff}}=80\,\mu\text{m}^2$, $g_B=5\times 10^{-11}\text{ m/W}$) menghasilkan penguatan $G_B = \frac{(5\times 10^{-11})(0{,}10)(1{,}0)}{8\times 10^{-11}} = 0{,}0625$ ($6{,}25\%$ perubahan daya probe). Latihan: hitung penguatan jika $\Delta z=5{,}0\text{ m}$ dan $P_p=50\text{ mW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan terkopel non-linear SBS penuh dalam rezim saturasi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan jarak jauh ($>50\text{ km}$) dan kecepatan BOTDA terhadap BOTDR.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas non-linear modulasi instabilitas (MI) dan <em>self-phase modulation</em> saat menaikkan daya pompa.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Dual-Sideband Probe untuk Mencegah Pengurasan Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa penggunaan dua <em>sideband</em> probe (Stokes dan anti-Stokes) menjaga energi pulsa pompa tetap utuh di sepanjang serat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan BOTDA <em>single-sideband</em> (SSB) terhadap <em>dual-sideband</em> (DSB) dalam menekan <em>pump depletion</em> dan efek non-lokal [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Modulator elektro-optik Mach–Zehnder (MZM) mode <em>carrier-suppressed</em>, keseimbangan daya <em>sideband</em>, dan penyaringan sisi penerima.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sideband</em> bawah (penguatan Stokes), <em>sideband</em> atas (serapan anti-Stokes), dan bias non-lokal $\Delta\nu_{\text{NL}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada konfigurasi DSB seimbang, daya yang diambil dari pulsa pompa oleh <em>sideband</em> Stokes dikembalikan oleh <em>sideband</em> anti-Stokes sehingga profil daya pompa meluruh linear ($e^{-\alpha z}$). Saring satu <em>sideband</em> sebelum fotodetektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada serat $40\text{ km}$, tanpa DSB pengurasan pompa dapat mencapai $>20\%$ sehingga menggeser frekuensi Brillouin terukur beberapa MHz di ujung serat. Dengan DSB seimbang, bias non-lokal ditekan hingga $<0{,}5\text{ MHz}$ ($\approx 10\,\mu\varepsilon$). Latihan: jelaskan mengapa kedua <em>sideband</em> tidak boleh tiba bersama ke fotodetektor tanpa penyaringan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan bias otomatis MZM (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Krusial pada pemantauan pipa transmisi gas dan kabel bawah laut puluhan kilometer.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan penyaring <em>sideband</em> di penerima sehingga sinyal penguatan dan serapan saling menghapus.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Differential Pulse-Width Pair (DPP-BOTDA) untuk Resolusi Sub-Meter</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi batas lebar garis $10\text{ ns}$ menggunakan pengurangan dua jejak pulsa panjang yang hanya berselisih sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi spasial efektif dan ketajaman lebar garis dari pasangan pulsa $\tau_1$ dan $\tau_2$ [S-5].</p>
  <h4>Poin bahasan</h4><p>Pembentukan fonon akustik oleh pulsa awal panjang dan ekstraksi respon spasial tajam dari pengurangan dua jejak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulsa panjang pertama $\tau_1$ (misalnya $50\text{ ns}$) dan kedua $\tau_2$ (misalnya $48\text{ ns}$); selisih $\Delta\tau = \tau_1 - \tau_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi spasial efektif $\Delta z = \frac{c(\tau_1 - \tau_2)}{2 n_g}$ sambil menjaga lebar garis spektral sempit ($\sim 30\text{--}40\text{ MHz}$). Akuisisi berurutan kedua jejak pada tiap frekuensi lalu kurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan pulsa $\tau_1=50\text{ ns}$ dan $\tau_2=48\text{ ns}$ ($\Delta\tau=2{,}0\text{ ns}$) menghasilkan resolusi spasial $\Delta z = \frac{(2{,}998\times 10^8)(2\times 10^{-9})}{2(1{,}468)} = 0{,}204\text{ m}$ ($20{,}4\text{ cm}$). Latihan: berapa $\Delta\tau$ yang dibutuhkan untuk resolusi $10\text{ cm}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik BOCDA secara penuh.</p>
  <h4>Keterkaitan</h4><p>Membuka pintu pemantauan retak lokal pada beton dan sayap pesawat (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memilih selisih $\Delta\tau$ yang terlalu kecil dibanding <em>rise time</em> modulator sehingga mengurangi SNR secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan Jangkauan Jauh dengan Penguatan Raman Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana menggabungkan penguatan Raman sepanjang serat dengan BOTDA agar jangkauan melampaui $100\text{ km}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan trade-off antara penguatan Raman, derau ASE, dan penguatan ulang (<em>repeater</em>) optik [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi pompa Raman kedua arah ($1455\text{ nm}$), penyeimbangan profil daya pompa $1550\text{ nm}$, dan batas SBS.</p>
  <h4>Definisi &amp; notasi</h4><p>Atenuasi efektif $\alpha_{\text{eff}}(z) = \alpha - g_R P_{\text{R,pump}}(z)$ dan rugi satu arah $\alpha L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penguatan Raman terdistribusi ketika jangkauan melewati $\sim 50\text{ km}$ (rugi dua arah $>20\text{ dB}$); jaga daya pompa di bawah ambang <em>lasing</em> parasitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada loop $100\text{ km}$ ($\alpha=0{,}20\text{ dB/km}$), rugi satu arah adalah $20\text{ dB}$. Tanpa penguatan, daya pompa di ujung jauh menyusut ke $1\%$; dengan pompa Raman dua arah berkompensasi $+10\text{ dB}$ per sisi, SNR ujung jauh pulih signifikan. Latihan: sebutkan risiko keselamatan mata saat menyuntikkan pompa Raman berdaya ratusan miliwatt.</p>
  <h4>Batas Cakupan</h4><p>Analisis desain pompa Raman tingkat lanjut diserahkan ke Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menutup keluarga sensor Brillouin sebelum berpindah ke Rayleigh (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan daya pompa Raman terlalu tinggi sehingga memicu <em>lasing</em> parasitik dari pantulan konektor.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kinerja BOTDR versus BOTDA</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks keputusan teknis untuk memilih arsitektur Brillouin terbaik sesuai akses kabel, jarak, dan target resolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara BOTDR dan BOTDA berdasarkan topologi akses (satu ujung vs loop), ketahanan terhadap putus kabel, dan resolusi spasial [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Topologi satu ujung vs loop tertutup, SNR relatif, ketahanan terhadap putus kabel, dan kecepatan pindai.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator keputusan: ketahanan putus kabel ($R_{\text{break}}$), panjang loop $L_{\text{loop}}$, dan target akurasi frekuensi $\sigma_{\nu_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis keputusan: bila kabel putus di tengah, BOTDR tetap memantau dari pangkal hingga titik putus, sedangkan BOTDA kehilangan seluruh jalur hingga loop disambung kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memantau pipa transmisi bawah tanah $25\text{ km}$ dengan target resolusi $1\text{ m}$ dan akurasi suhu $0{,}5\text{ K}$, BOTDA lebih unggul karena SNR lebih tinggi dan waktu ukur lebih singkat. Untuk lereng rawan longsor dengan risiko putus kabel, BOTDR satu-ujung lebih aman. Latihan: susun kriteria pemilihan untuk terowongan kabel listrik sepanjang $12\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terhadap DTS Raman dan $\Phi$-OTDR diselesaikan di Bab 15 dan 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi transisi ke penginderaan Rayleigh di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih BOTDA tanpa merencanakan jalur serat kembali (<em>return fiber</em>) yang terlindungi dari gangguan mekanik yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sensor Terdistribusi Rayleigh dan Akustik (OFDR dan Φ-OTDR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan dua teknik berbasis hamburan balik Rayleigh koheren: OFDR beresolusi sub-milimeter dan $\Phi$-OTDR untuk getaran akustik jarak puluhan kilometer.</p>
  <details>
  <summary><h3>A. Optical Frequency-Domain Reflectometry (OFDR) Berbasis Laser Penyapu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip interferensi sinyal balik Rayleigh dengan osilator lokal ketika frekuensi laser disapu secara linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi spasial teoritis $\Delta z$ OFDR dari rentang sapuan panjang gelombang $\Delta\lambda$ [S-4].</p>
  <h4>Poin bahasan</h4><p>Laser penyapu (<em>tunable laser</em>), interferometer bantu koreksi non-linearitas sapuan, dan transformasi Fourier cepat (FFT).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sapuan $\gamma$ (Hz/s), frekuensi beat $f_b = 2\gamma n_g z/c$, dan rentang sapuan $\Delta\lambda$ ($\Delta\nu$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta z = \frac{c}{2 n_g \Delta\nu} = \frac{\lambda^2}{2 n_g \Delta\lambda}$; terapkan koreksi sapuan non-linear sebelum FFT untuk menjaga ketajaman puncak jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sapuan laser $\Delta\lambda=40\text{ nm}$ di sekitar $\lambda=1550\text{ nm}$ ($n_g=1{,}468$) memberikan resolusi dasar $\Delta z = \frac{(1{,}55\times 10^{-6})^2}{2(1{,}468)(40\times 10^{-9})} = 20{,}5\,\mu\text{m}$. Setelah pengelompokan jendela korelasi ($100\text{--}200$ titik), resolusi pengukuran nyata menjadi $2\text{--}5\text{ mm}$. Latihan: hitung resolusi dasar jika $\Delta\lambda=10\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan FPGA interferometer bantu secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari BOTDA, OFDR unggul pada struktur kompak ($<50\text{--}100\text{ m}$).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang koherensi laser sehingga sinyal balik jauh berubah menjadi derau lantai.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Silang Sidik Jari Rayleigh untuk Regangan dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan bagaimana pola acak reflektansi Rayleigh bertindak sebagai kisi Bragg lemah kontinu di sepanjang serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonversi pergeseran spektral korelasi silang $\Delta\lambda$ menjadi regangan dan suhu menggunakan koefisien mirip FBG [S-4].</p>
  <h4>Poin bahasan</h4><p>Perekaman jejak referensi (<em>baseline</em>), jendela segmen spasial, dan pencarian puncak korelasi silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran frekuensi $\Delta\nu$, panjang gelombang $\lambda$, dan koefisien fotoelastik $p_e$ serta termo-optik $\zeta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$-\frac{\Delta\nu}{\nu} = \frac{\Delta\lambda}{\lambda} = (1-p_e)\varepsilon + (\alpha_\Lambda + \zeta)\Delta T$. Geser spektrum segmen saat terbebani terhadap referensi lalu cari puncak korelasi tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada SMF-28 di pita $1550\text{ nm}$ ($\nu=193{,}4\text{ THz}$), koefisien pergeseran frekuensi Rayleigh adalah $\approx -0{,}151\text{ GHz}/\mu\varepsilon$ dan $\approx -1{,}40\text{ GHz/K}$. Pergeseran puncak $\Delta\nu = -15{,}1\text{ GHz}$ menunjukkan regangan $+100\,\mu\varepsilon$ (pada suhu konstan). Latihan: berapa GHz pergeseran untuk kenaikan suhu $+25\text{ K}$?</p>
  <h4>Batas Cakupan</h4><p>Pada regangan sangat besar ($>10.000\,\mu\varepsilon$), pola spektral dapat terdekorasi sehingga perlu pembaruan <em>baseline</em> bertahap.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan fisika fotoelastik dan termo-optik antara FBG (Bab 4) dan OFDR.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan serat tanpa penyangga mekanik kuat sehingga regangan dan suhu bercampur tanpa referensi.</p>
  </details>
  <details>
  <summary><h3>C. Phase-Sensitive OTDR ($\Phi$-OTDR) untuk Penginderaan Akustik (DAS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pulsa koheren berlebar pita sempit memunculkan pola <em>speckle</em> interferensi yang sangat peka terhadap getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan deteksi intensitas diferensial (DVS kualitatif) dari ekstraksi fasa kuantitatif (DAS) [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Laser berlebar garis sempit ($\Delta\nu\sim 1\text{--}10\text{ kHz}$), <em>gauge length</em> $L_g$, dan ekstraksi fasa akustik.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pulsa $\tau_p$, laju pengulangan $f_{\text{rep}}$, lebar pita akustik Nyquist $f_{\text{max}}=f_{\text{rep}}/2$, dan beda fasa $\Delta\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta\phi = \frac{4\pi n_{\text{eff}} L_g}{\lambda}(1-p_e)\varepsilon(t)$; kurangkan fasa antara dua posisi berjarak $L_g$ ($5\text{--}20\text{ m}$) untuk mengeliminasi derau fasa laser bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kabel $20\text{ km}$, laju pulsa maksimum $f_{\text{rep}}\approx 5{,}1\text{ kHz}$ ($f_{\text{max}}=2{,}55\text{ kHz}$). Dengan $L_g=10\text{ m}$, getaran mikro $10\text{ n}\varepsilon$ ($10^{-8}$) sudah menghasilkan $\Delta\phi = \frac{4\pi(1{,}468)(10)}{1{,}55\times 10^{-6}}(0{,}78\times 10^{-8}) = 0{,}93\text{ rad}$. Latihan: hitung $f_{\text{max}}$ bila panjang kabel ditingkatkan ke $50\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan <em>machine learning</em> klasifikasi intrusi (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Diatur secara internasional oleh IEC 61757-3-2:2022 (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\Phi$-OTDR berbasis amplitudo semata untuk mengukur getaran secara linear; respons amplitudo acak bersifat non-linear.</p>
  </details>
  <details>
  <summary><h3>D. Interference Fading dan Pemilihan Gauge Length ($L_g$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis timbulnya titik pudar acak pada sinyal Rayleigh koheren dan bagaimana <em>gauge length</em> memengaruhi respons gelombang akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung respons frekuensi spasial akibat pemilihan $L_g$ dan memilih teknik mitigasi <em>fading</em> [S-4].</p>
  <h4>Poin bahasan</h4><p>Mitigasi <em>interference fading</em> multi-frekuensi, dispersi frekuensi akustik tanah, dan efek filter spasial $L_g$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang akustik $\lambda_a = v_a / f_a$, kecepatan akustik tanah $v_a$, dan panjang tolok ukur $L_g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons teredam nol saat $L_g = m\lambda_a$ (<em>notch frequency</em>); sensitivitas optimum dicapai saat $L_g \approx \lambda_a/2$. Gunakan <em>frequency agility</em> untuk membasmi titik buta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelombang seismik permukaan dalam tanah memiliki $v_a=1000\text{ m/s}$ dan $f_a=50\text{ Hz}$ ($\lambda_a=20\text{ m}$). Panjang $L_g$ optimal adalah $10\text{ m}$; jika dipilih $L_g=20\text{ m}$, sinyal jatuh ke nol! Latihan: hitung frekuensi <em>notch</em> pertama bila $L_g=10\text{ m}$ dan $v_a=2000\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan statistik distribusi Rayleigh untuk probabilitas <em>deep fading</em>.</p>
  <h4>Keterkaitan</h4><p>Menentukan desain pemantauan rel kereta, pipa, dan seismologi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih <em>gauge length</em> terlalu besar demi menaikkan SNR hingga memotong komponen frekuensi akustik tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Terpadu: OFDR vs $\Phi$-OTDR vs Raman vs Brillouin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta perbandingan lintas teknologi terdistribusi agar pembaca dapat memilih arsitektur optimal untuk tiap kelas masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan keempat teknologi terdistribusi berdasarkan besaran ukur, jangkauan, resolusi spasial, dan kecepatan [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Sintesis karakteristik Raman DTS, Brillouin BOTDR/BOTDA, Rayleigh OFDR, dan Rayleigh $\Phi$-OTDR.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding: besaran utama ($T$, $\varepsilon$, getaran), jarak maksimum $L_{\text{max}}$, resolusi $\Delta z$, rasio $L_{\text{max}}/\Delta z$, dan lebar pita $f_{\text{max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan: Raman (suhu murni, $<30\text{ km}$, $\sim 1\text{ m}$); Brillouin ($T$ dan $\varepsilon$, hingga $50\text{--}100\text{ km}$, $\sim 0{,}2\text{--}2\text{ m}$); OFDR ($T$ dan $\varepsilon$, $<100\text{ m}$, mm); $\Phi$-OTDR (akustik, $>50\text{ km}$, $5\text{--}10\text{ m}$, kHz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memetakan panas baterai kendaraan listrik pada panjang kabel $10\text{ m}$ dengan resolusi spasial $5\text{ mm}$ ($L/\Delta z=2000$), OFDR adalah pilihan satu-satunya yang memenuhi syarat. Untuk mendeteksi penggalian liar di sepanjang pipa $40\text{ km}$ secara real-time, $\Phi$-OTDR menjadi pilihan utama. Latihan: tentukan pilihan untuk bendungan beton $2\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Detail aplikasi spesifik ditinjau pada Bab 17–19.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teknologi terdistribusi sebelum masuk ke pemisahan regangan–suhu (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mencari satu teknologi tunggal yang dapat memecahkan semua masalah jangkauan jauh, resolusi milimeter, sekaligus kHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pemisahan Regangan–Suhu pada Sensor Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecahkan persoalan sensitivitas silang regangan–suhu pada skala kilometer menggunakan kombinasi mekanisme hamburan dan konfigurasi kabel.</p>
  <details>
  <summary><h3>A. Desain Kabel Terisolasi Regangan (Loose Tube) versus Terikat Kaku (Tight Buffered)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan solusi rekayasa kabel paling praktis dan andal untuk memisahkan suhu dan regangan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana struktur tabung longgar berisi gel meredam transfer regangan mekanik ke serat pengukur suhu [S-4].</p>
  <h4>Poin bahasan</h4><p>Pemasangan kabel hibrida berisi serat <em>loose tube</em> (bebas regangan) berdampingan dengan serat <em>tight buffered</em> (terikat kaku).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang serat berlebih (<em>excess fiber length</em>, EFL $0{,}2\text{--}1\%$) dan pergeseran frekuensi $\Delta\nu_{B,A}, \Delta\nu_{B,B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Serat A: $\Delta\nu_{B,A} = C_T \Delta T$; serat B: $\Delta\nu_{B,B} = C_\varepsilon \varepsilon + C_T \Delta T$. Kurangkan langsung pembacaan serat A dari serat B setelah penyelarasan spasial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik pipa $z=4{,}50\text{ km}$, serat <em>loose tube</em> menunjukkan $+21{,}4\text{ MHz}$ ($\Delta T=+20{,}0\text{ K}$) sementara serat <em>tight buffered</em> menunjukkan $+45{,}9\text{ MHz}$. Regangan murni adalah $(45{,}9-21{,}4)/0{,}049 = +500\,\mu\varepsilon$. Latihan: apa yang terjadi jika regangan tanah melebihi batas EFL $0{,}5\%$ pada serat <em>loose tube</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail ekstrusi polimer pembuatan kabel optik luar ruang.</p>
  <h4>Keterkaitan</h4><p>Pendekatan baku industri pada proyek pipa dan lereng (Bab 17 dan 18).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan panjang fisik akibat EFL sehingga indeks posisi $z$ serat A dan serat B bergeser beberapa meter di ujung kabel.</p>
  </details>
  <details>
  <summary><h3>B. Hibrida Raman–Brillouin dalam Satu Serat Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Raman anti-Stokes (kebal regangan) untuk mengoreksi suhu secara eksak pada pengukuran Brillouin di serat yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung matriks dekopling hibrida Raman–Brillouin beserta perambatan ketidakpastiannya [S-4].</p>
  <h4>Poin bahasan</h4><p>Integrasi dua kanal hamburan pada satu jalur serat optik untuk menghemat pemasangan kabel tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu independen $T_R(z)$ dari Raman DTS, frekuensi Brillouin $\nu_B(z)$, dan ketidakpastian $\delta T_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\varepsilon(z) = \frac{\Delta\nu_B(z) - C_T [T_R(z) - T_0]}{C_\varepsilon}$; rambatan galat regangan $\delta\varepsilon = C_T \delta T_R / C_\varepsilon$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $C_T=1{,}07\text{ MHz/K}$ dan $C_\varepsilon=0{,}049\text{ MHz}/\mu\varepsilon$, setiap galat suhu $1{,}0\text{ K}$ dari Raman DTS memicu galat regangan $21{,}8\,\mu\varepsilon$. Bila $\delta T_R=\pm 0{,}5\text{ K}$, maka $\delta\varepsilon=\pm 10{,}9\,\mu\varepsilon$. Latihan: berapa akurasi suhu Raman yang diperlukan bila target akurasi regangan $\pm 5\,\mu\varepsilon$?</p>
  <h4>Batas Cakupan</h4><p>Penggabungan perangkat keras laser pulsa ganda tidak dirinci secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Alternatif elegan saat hanya tersedia satu serat terpasang di sumur atau jembatan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi spasial Raman dan Brillouin tanpa melakukan <em>smoothing</em> sebelum pengurangan titik demi titik.</p>
  </details>
  <details>
  <summary><h3>C. Metode Daya dan Frekuensi Brillouin Bersamaan (Power–BFS)</h3></summary>
  <p><strong>Catatan:</strong> Mengeksploitasi kenyataan bahwa intensitas hamburan Brillouin spontan Landau–Placzek bergantung berbeda terhadap $T$ dan $\varepsilon$ dibanding $\nu_B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi angka kondisi matriks $2\times 2$ antara pergeseran frekuensi Brillouin dan perubahan intensitas spontan [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Rasio Landau–Placzek dan ketergantungan suhu yang kuat pada amplitudo Brillouin spontan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas daya $C_{P,\varepsilon} \approx -0{,}0009\%/\mu\varepsilon$ dan $C_{P,T} \approx +0{,}36\%/\text{K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\begin{bmatrix}\Delta\nu_B \\ \Delta P_B/P_B\end{bmatrix} = \begin{bmatrix}C_\varepsilon & C_T \\ C_{P,\varepsilon} & C_{P,T}\end{bmatrix}\begin{bmatrix}\varepsilon \\ \Delta T\end{bmatrix}$; normalkan terhadap jejak Rayleigh untuk meredam fluktuasi daya sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena koefisien intensitas terhadap suhu ($+0{,}36\%/\text{K}$) sangat dominan, galat pengukuran daya relatif $0{,}36\%$ setara galat suhu $\approx 1{,}0\text{ K}$ (dan galat regangan $\approx 22\,\mu\varepsilon$). Latihan: mengapa kemunculan rugi tekuk baru ($0{,}1\text{ dB}$) merusak metode ini jika tanpa referensi <em>double-ended</em>?</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas daya tidak stabil untuk BOTDA terstimulasi sehingga terbatas pada BOTDR spontan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesamaan konsep matriks kondisi dengan FBG dual-parameter di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perubahan daya Brillouin tanpa menormalkannya terhadap jejak hamburan Rayleigh.</p>
  </details>
  <details>
  <summary><h3>D. Serat Khusus: LEAF, Multi-Puncak Brillouin, dan Multi-Core</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pemanfaatan dua puncak resonansi Brillouin berbeda dalam serat LEAF atau inti berbeda dalam <em>multi-core fiber</em> (MCF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana dua mode akustik atau perbedaan radius lengkung pada MCF memisahkan suhu dan regangan [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi dua puncak spektral Brillouin pada serat khusus serta geometri inti pusat–luar pada MCF.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak inti luar terhadap pusat $r_c$, kelengkungan $\kappa_b$, dan regangan lentur $\varepsilon_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\varepsilon_b = r_c \kappa_b \cos\theta$; selisih regangan inti luar terhadap inti pusat langsung memisahkan kelengkungan bebas suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCF dengan $r_c=35\,\mu\text{m}$ yang dilengkungkan dengan jari-jari $R_b=0{,}10\text{ m}$ ($\kappa_b=10\text{ m}^{-1}$) menghasilkan $\varepsilon_b = 350\,\mu\varepsilon$ — setara pergeseran Brillouin $17{,}2\text{ MHz}$ (atau pergeseran FBG $423\text{ pm}$). Latihan: hitung regangan pada $R_b=0{,}50\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan <em>fan-out</em> kopling optik untuk MCF tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknologi <em>shape sensing</em> medis pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>twist</em> (puntiran) aksial serat yang memutar sudut orientasi $\theta$ inti luar di sepanjang kabel.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi Kurva dan Kesalahan Registrasi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi galat yang muncul ketika dua sinyal pengindera tidak tepat sejajar secara spasial pada daerah gradien suhu/regangan curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung galat dekopling akibat selisih posisi $\delta z$ antara dua saluran pada gradien termal lokal [S-4].</p>
  <h4>Poin bahasan</h4><p>Kalibrasi posisi spasial menggunakan <em>marker</em> suhu/regangan tajam serta dampak perbedaan indeks bias grup.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih posisi $\delta z$, gradien suhu $dT/dz$, dan perambatan bias ke regangan $\delta\varepsilon_{\text{reg}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\delta T_{\text{reg}} \approx |dT/dz|\delta z \implies \delta\varepsilon_{\text{reg}} = (C_T/C_\varepsilon)\delta T_{\text{reg}}$. Sejajarkan dua jejak hingga presisi $<0{,}1\Delta z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua serat berbeda indeks bias ($n_1=1{,}468$, $n_2=1{,}470$) pada panjang $10\text{ km}$ tidak dikoreksi, selisih posisi jarak mencapai $\Delta z = 10000\times (0{,}002/1{,}468) = 13{,}6\text{ m}$. Pada gradien $2\text{ K/m}$, galat regangan semu meledak menjadi ratusan $\mu\varepsilon$. Latihan: hitung selisih posisi pada kabel $2\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter Kalman atau algoritma registrasi adaptif.</p>
  <h4>Keterkaitan</h4><p>Menutup landasan teori dan teknologi sensor sebelum memasuki bab aplikasi (Bab 17–19).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua serat dalam satu kabel komposit memiliki indeks grup $n_g$ identik hingga empat desimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemantauan Kesehatan Struktur (SHM) Sipil dan Komposit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep FBG, EFPI, dan sensor terdistribusi ke jembatan, bendungan, gedung, serta struktur komposit kedirgantaraan.</p>
  <details>
  <summary><h3>A. Jaringan FBG untuk Jembatan: Regangan, Lendutan, dan Frekuensi Modal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penempatan sensor regangan FBG di titik kritis jembatan dan metode integrasi lengkungan menjadi lendutan balok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkonversi regangan permukaan serat bawah/atas $\varepsilon$ pada balok menjadi kelengkungan dan frekuensi alami getaran jembatan [S-8].</p>
  <h4>Poin bahasan</h4><p>Penempatan pasangan sensor atas–bawah gelagar, pemantauan frekuensi modal dinamis, dan kompensasi termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi penampang balok $h$, kelengkungan $\kappa(x) = (\varepsilon_{\text{bawah}} - \varepsilon_{\text{atas}})/h$, dan lendutan tengah $w_{\text{max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi ganda $\frac{d^2 w}{dx^2} = -\kappa(x)$ dengan syarat batas tumpuan sederhana ($w(0)=w(L)=0$); hitung FFT regangan dinamis untuk melacak pergeseran frekuensi alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada gelagar beton bertinggi $h=1{,}20\text{ m}$, bacaan serat bawah $+120\,\mu\varepsilon$ dan atas $-60\,\mu\varepsilon$ memberi $\kappa = 1{,}50\times 10^{-4}\text{ m}^{-1}$. Untuk bentang $L=20\text{ m}$ berprofil sinusoidal, lendutan tengah $w_{\text{max}} \approx \kappa L^2/\pi^2 = 6{,}08\text{ mm}$. Latihan: mengapa pergeseran suhu $+5\text{ K}$ yang identik di atas dan bawah tidak mengubah $\kappa$?</p>
  <h4>Batas Cakupan</h4><p>Analisis desain struktur beton atau baja lengkap mengikuti Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4, 5, dan 6 pada skenario teknik nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengukur regangan hanya pada satu sisi gelagar sehingga tidak dapat memisahkan lentur dari gaya aksial dan pemuaian termal.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Retak Dini pada Beton dengan Sensor Terdistribusi dan Kisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemampuan deteksi retak lokal memakai FBG tertanam versus serat BOTDA/OFDR yang direkatkan menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung lebar bukaan retak ($w_{\text{crack}}$) dari integrasi lonjakan regangan lokal di sepanjang segmen serat [S-4], [S-8].</p>
  <h4>Poin bahasan</h4><p>Pengikatan serat pada permukaan beton bertulang, profil regangan puncak, dan pendeteksian dini lokasi retak.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang lekat/lepas (<em>debonded length</em>), profil regangan $\varepsilon(z)$, dan lebar bukaan retak $w_{\text{crack}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$w_{\text{crack}} = \int_{z_1}^{z_2} \varepsilon(z)\,dz$; pilih jaket serat tipis agar retak mikro memunculkan puncak jelas tanpa memutuskan serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor OFDR beresolusi $5\text{ mm}$ melintasi retak beton dan merekam puncak regangan segitiga bertinggi $4000\,\mu\varepsilon$ ($4\times 10^{-3}$) dan lebar alas $100\text{ mm}$ ($0{,}10\text{ m}$). Luas segitiga memberi $w_{\text{crack}} = \frac{1}{2}(0{,}10)(4\times 10^{-3}) = 0{,}20\text{ mm}$. Latihan: hitung lebar bukaan bila BOTDR beresolusi $1\text{ m}$ membaca puncak rata-rata $200\,\mu\varepsilon$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika retak fraktur beton menurut kode SNI/ACI (Bidang 10).</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan keunggulan OFDR dan DPP-BOTDA (Bab 14–15).</p>
  <h4>Kesalahan umum</h4><p>Menanam FBG terlalu dekat di luar zona retak tanpa menyadari bahwa FBG mungkin melewatkan retak sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Struktur Komposit Tertanam (CFRP) dan Kedirgantaraan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan integrasi FBG berdiameter kecil langsung di antara lapisan serat karbon selama proses <em>curing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai risiko pemisahan puncak Bragg (birefrinjen) dan pembengkakan lubang lokal pada laminat komposit [S-2], [S-8].</p>
  <h4>Poin bahasan</h4><p>Orientasi penanaman sejajar serat karbon, pemilihan lapisan polimida suhu tinggi, dan pengukuran regangan sisa pasca-<em>curing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Serat tipis $80\,\mu\text{m}$, lapisan polimida ($180\text{--}300\,^\circ\text{C}$), dan pergeseran awal $\Delta\lambda_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur regangan sisa termal saat pendinginan dari suhu <em>curing</em> $T_c$ ke suhu ruang $T_0$ menggunakan pergeseran $\Delta\lambda_B$ yang sudah dikompensasi suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FBG $1550\text{ nm}$ tertanam dalam CFRP yang menunjukkan pergeseran bersih $-600\text{ pm}$ pasca-<em>curing</em> mengindikasikan regangan tekan sisa sebesar $-600/1{,}21 = -495{,}9\,\mu\varepsilon$. Latihan: mengapa lapisan akrilat standar gagal digunakan pada proses <em>autoclave</em> $180\,^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika laminat klasik komposit (Bidang 02 Teknik Mesin).</p>
  <h4>Keterkaitan</h4><p>Menautkan konsep birefrinjen Bab 4 ke aplikasi kedirgantaraan.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan serat optik tegak lurus terhadap serat karbon sehingga menimbulkan kantong resin dan melemahkan laminat.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Bendungan, Lereng, dan Geoteknik dengan BOTDR/DTS</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kabel terdistribusi untuk mendeteksi rembesan air (melalui anomali suhu) dan pergeseran tanah dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan anomali gradien suhu lokal DTS dengan kecepatan rembesan air di dalam tubuh bendungan tanah [S-4].</p>
  <h4>Poin bahasan</h4><p>Metode panas pasif musiman versus kabel panas aktif (<em>active heated cable</em>), serta pemantauan deformasi bidang gelincir lereng.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pemanasan linier $q$ (W/m), kenaikan suhu tunak $\Delta T$, dan konduktivitas termal tanah jenuh vs kering.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang kabel ganda (panas aktif + regangan) di zona hilir bendungan dan sepanjang bidang gelincir lereng guna deteksi dini ganda rembesan dan deformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada daya pemanasan kabel $q=15\text{ W/m}$, zona tanah jenuh air mengalami kenaikan suhu tunak $\Delta T=3{,}0\text{ K}$ dibanding tanah kering $\Delta T=9{,}0\text{ K}$ akibat konveksi dan konduktivitas termal air yang jauh lebih tinggi. Latihan: jelaskan fungsi serat <em>loose tube</em> vs <em>tight buffered</em> pada pemantauan lereng.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kestabilan lereng Mohr–Coulomb (Bidang 10).</p>
  <h4>Keterkaitan</h4><p>Memadukan DTS (Bab 12) dan Brillouin (Bab 13) dalam satu sistem geoteknik.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan suhu pasif tanpa menguji apakah selisih suhu alami air waduk dan tanah cukup besar untuk terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Integritas Termal Beton Massa (Mass Concrete) Saat Pengecoran</h3></summary>
  <p><strong>Catatan:</strong> Memantau panas hidrasi semen dan perbedaan suhu inti–permukaan beton selama 7–28 hari pertama guna mencegah retak termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan sensor DTS atau larik FBG untuk menjaga batas perbedaan suhu $\Delta T_{\text{maks}}$ antar-inti dan permukaan beton [S-4], [S-8].</p>
  <h4>Poin bahasan</h4><p>Peta panas 3D selama hidrasi semen, pengendalian pendinginan permukaan, dan pemantauan fondasi jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih suhu $\Delta T = T_{\text{inti}} - T_{\text{perm}}$, koefisien muai beton $\alpha_{\text{beton}}$, dan regangan termal terhambat $\varepsilon_{\text{th}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\varepsilon_{\text{th}} = \alpha_{\text{beton}}\Delta T$; jaga $\Delta T \le 20\,^\circ\text{C}$ agar $\varepsilon_{\text{th}}$ tidak melampaui regangan tarik batas beton muda ($\sim 100\text{--}150\,\mu\varepsilon$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada beton dengan $\alpha_{\text{beton}}=10\times 10^{-6}\text{ K}^{-1}$, jika inti mencapai $68\,^\circ\text{C}$ dan permukaan $42\,^\circ\text{C}$ ($\Delta T=26\,^\circ\text{C}$), regangan termal potensial mencapai $260\,\mu\varepsilon$ — jauh melampaui batas aman! Latihan: berapa batas $\Delta T$ maksimum bila regangan tarik aman dibatasi $150\,\mu\varepsilon$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komposisi kimia semen rendah panas (Bidang 07/10).</p>
  <h4>Keterkaitan</h4><p>Contoh aplikasi sederhana namun berdampak besar bagi DTS Raman.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ujung kabel DTS terbuka terhadap kelembapan beton cair tanpa penyegelan kedap air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Energi, Minyak–Gas, dan Kabel Tenaga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan peran krusial sensor serat optik tahan suhu tinggi dan bebas percikan listrik pada jaringan kabel tegangan tinggi, pipa, serta sumur energi.</p>
  <details>
  <summary><h3>A. Dynamic Thermal Rating (DTR) Kabel Tenaga Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan DTS Raman yang terintegrasi di dalam selubung kabel bawah tanah/laut untuk mengoptimalkan kapasitas hantar arus secara real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan kapasitas arus aman ketika suhu titik terpanas (<em>hot spot</em>) sepanjang kabel diketahui secara kontinu [S-4].</p>
  <h4>Poin bahasan</h4><p>Integrasi serat DTS di selubung kabel daya XLPE, identifikasi <em>hot spot</em> persilangan termal, dan optimasi pembebanan dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu konduktor maksimum $T_{\text{konduktor,max}}$ ($90\,^\circ\text{C}$ untuk XLPE), suhu tanah $T_{\text{tanah}}$, rugi Joule $I^2 R_{\text{AC}}$, dan resistivitas termal $R_{\text{th,tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{\text{max}} \propto \sqrt{\frac{T_{\text{konduktor,max}} - T_{\text{tanah}}}{R_{\text{AC}} R_{\text{th,tot}}}}$; evaluasi titik terpanas sepanjang jalur guna mengatur batas arus aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila suhu titik terpanas terbaca $70\,^\circ\text{C}$, batas XLPE $90\,^\circ\text{C}$, dan suhu tanah $25\,^\circ\text{C}$, rasio daya panas tersisa adalah $(90-25)/(70-25)=1{,}444$, memungkinkan kenaikan arus hingga $\sqrt{1{,}444}=1{,}20\times$ ($+20\%$). Latihan: hitung penurunan arus aman bila suhu ambien naik dari $25\,^\circ\text{C}$ ke $35\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail arus kabel menurut IEC 60287 dibahas pada Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Salah satu pasar komersial terbesar bagi DTS Raman (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur suhu pada sambungan gardu induk sementara <em>hot spot</em> sesungguhnya berada di tengah jalur tanah kering.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Kebocoran Pipa dan Intruksi Pihak Ketiga (DAS + DTS)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan deteksi suara aliran keluar ($\Phi$-OTDR) dan perubahan suhu tanah lokal (DTS) untuk menurunkan laju alarm palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tanda tangan termal kebocoran gas (efek Joule–Thomson mendingin) versus cairan minyak/uap panas [S-4].</p>
  <h4>Poin bahasan</h4><p>Koinsidensi spasial–temporal sinyal akustik DAS dan anomali suhu DTS untuk deteksi kebocoran pipa transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendinginan Joule–Thomson gas bertekanan ($\Delta T/\Delta P\approx -0{,}45\text{ K/bar}$ untuk gas alam) dan syarat koinsidensi $|z_{\text{DAS}}-z_{\text{DTS}}|<10\text{ m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan kabel di kuadran bawah untuk pipa cairan dan kuadran atas/samping untuk gas; aktifkan alarm kritis hanya bila anomali suara dan suhu bertemu di lokasi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas alam keluar dari tekanan $50\text{ bar}$ ke atmosfer ($1\text{ bar}$) mengalami penurunan suhu Joule–Thomson $\Delta T \approx -0{,}45\times 49 = -22{,}1\text{ K}$, sangat mudah melewati lantai derau DTS ($\pm 0{,}5\text{ K}$). Latihan: sebutkan tanda termal bila pipa mengangkut minyak mentah panas $60\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Sistem katup penutup darurat SCADA berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan DTS (Bab 12) dan $\Phi$-OTDR (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel sensor terlalu jauh ($>1\text{ m}$) dalam tanah berpasir kering sehingga respons termal tertunda berjam-jam.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Sumur Minyak, Gas, dan Panas Bumi (Geothermal)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas tantangan suhu ekstrem ($>200\text{--}350\,^\circ\text{C}$), tekanan tinggi, dan penggelapan hidrogen (<em>hydrogen darkening</em>) di dasar sumur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis lapisan serat (polimida, karbon kedap hidrogen, atau berlapis emas) serta metode koreksi <em>double-ended</em> untuk sumur dalam [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketahanan termal pelapis serat, mekanisme penggelapan hidrogen, dan arsitektur pompa serat di tabung kapiler baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Serapan difusi hidrogen pada pita OH/$1240\text{ nm}$, lapisan <em>hermetic carbon coating</em>, polimida ($300\,^\circ\text{C}$), dan emas ($700\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konfigurasi DTS <em>double-ended</em> agar penggelapan hidrogen sepanjang sumur dikompensasi otomatis oleh rasio dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumur panas bumi sedalam $2500\text{ m}$ bersuhu $260\,^\circ\text{C}$ dan tekanan $\sim 25\text{ MPa}$ akan langsung menghancurkan akrilat standar ($85\,^\circ\text{C}$); wajib dipakai serat berlapis polimida atau emas dalam tabung Inconel/SS316L. Latihan: mengapa lapisan karbon tetap perlu dievaluasi di atas suhu $250\,^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi pengeboran atau rekayasa reservoir panas bumi.</p>
  <h4>Keterkaitan</h4><p>Menautkan stabilitas kisi Tipe II (Bab 3) dan koreksi <em>double-ended</em> (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan serat telekomunikasi standar berjaket akrilat untuk pengujian sumur bertekanan dan bersuhu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Transformator Daya dan Generator Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan imunitas EMI sempurna dan sifat dielektrik kaca silika untuk mengukur <em>hot spot</em> langsung di dalam belitan tembaga transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih sensor suhu titik (FBG atau GaAs/EFPI) yang aman dari busur listrik pada lingkungan medan listrik tinggi [S-3].</p>
  <h4>Poin bahasan</h4><p>Pemasangan kabel dielektrik murni di dalam minyak transformator panas guna melacak laju penuaan termal isolasi selulosa.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <em>hot spot</em> belitan, aturan penuaan termal Arrhenius/Montsinger ($6\text{--}8\,^\circ\text{C}$ mempercepat penuaan $2\times$), dan batas suhu minyak ($100\text{--}140\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh bagian di dalam tangki minyak bebas komponen logam konduktif dan telah lolos uji rendam minyak panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sensor FBG mendeteksi <em>hot spot</em> belitan dapat diturunkan dari $118\,^\circ\text{C}$ ke $110\,^\circ\text{C}$ lewat pendinginan aktif tepat waktu, laju penuaan kertas isolasi melambat sekitar $2\times$ lipat. Latihan: mengapa termokopel logam tidak boleh ditempel langsung pada belitan $150\text{ kV}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan isolasi transformator daya (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menggarisbawahi keunggulan mutlak imunitas EMI pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai selubung logam pelindung pada FBG di dalam tangki transformator sehingga justru memicu peluahan sebagian (<em>partial discharge</em>).</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Bilah Turbin Angin dan Struktur Lepas Pantai</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan larik FBG tahan petir dan tahan lelah siklik ($>10^8$ siklus) untuk memantau lentur bilah turbin angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan ketahanan lelah mekanik sensor serat optik terhadap <em>strain gauge</em> foil logam pada beban siklik tinggi [S-8].</p>
  <h4>Poin bahasan</h4><p>Pemasangan bebas konduktor anti-petir pada bilah $50\text{--}80\text{ m}$, penggunaan <em>fiber optic rotary joint</em> (FORJ), dan pemantauan akar bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju putaran turbin (rpm), jumlah siklus beban gravitasi $N_{\text{sik}}$, dan fluktuasi regangan puncak-ke-puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanam FBG pada akar bilah dan titik sepertiga bentang; salurkan sinyal dari hub berputar ke nacelle lewat FORJ atau interogator kompak hub.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada turbin $12\text{ rpm}$, bilah mengalami $12\times 60\times 24\times 365 = 6{,}31\times 10^6$ siklus per tahun ($\approx 1{,}26\times 10^8$ siklus dalam $20$ tahun). Fluktuasi $1000\,\mu\varepsilon$ pada $0{,}2\text{ Hz}$ menghasilkan ayunan Bragg $1{,}21\text{ nm}$. Latihan: hitung total siklus $20$ tahun untuk turbin $15\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aerodinamika bilah turbin (Bidang 02).</p>
  <h4>Keterkaitan</h4><p>Menautkan pemantauan struktur komposit (Bab 17) dengan energi terbarukan.</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel pengumpan optik berpelindung baja konduktif di sepanjang bilah turbin sehingga mengundang sambaran petir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sensor Serat Optik untuk Aplikasi Medis dan Biomedis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan serat berdiameter sub-milimeter, biokompatibel, dan kebal MRI untuk pengukuran tekanan, suhu, bentuk kateter, serta terapi termal.</p>
  <details>
  <summary><h3>A. Sensor Tekanan Intra-Vaskular, Intrakranial, dan Urodinamik (EFPI)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas miniaturisasi rongga Fabry–Pérot berdiameter $125\text{--}300\,\mu\text{m}$ di ujung kateter untuk pengukuran tekanan tubuh secara real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung resolusi tekanan EFPI mini dalam satuan $\text{mmHg}$ dan memverifikasi keamanan listriknya terhadap arus bocor jantung [S-3].</p>
  <h4>Poin bahasan</h4><p>Miniaturisasi EFPI bebas logam pada kateter medis serta kalibrasi tekanan sebelum sterilisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi $1\text{ mmHg} = 133{,}32\text{ Pa}$, rentang klinis ($0\text{--}300\text{ mmHg}$ atau $0\text{--}40\text{ kPa}$), dan target resolusi $\le 0{,}5\text{ mmHg}$ ($66{,}7\text{ Pa}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung defleksi minimum yang wajib terdeteksi: $\delta L_c = S_P \cdot \delta P_{\text{target}}$, lalu kompensasi suhu tubuh ($37\,^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: EFPI berkepekaan $S_P = 20\text{ nm/kPa}$ mengalami defleksi total $800\text{ nm}$ pada $40\text{ kPa}$ ($300\text{ mmHg}$). Untuk resolusi $0{,}5\text{ mmHg}$ ($66{,}7\text{ Pa}$), dibutuhkan resolusi deteksi $\delta L_c \le 1{,}33\text{ nm}$. Latihan: hitung $\delta L_c$ untuk tekanan intrakranial beresolusi $0{,}1\text{ mmHg}$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perizinan alat kesehatan (FDA/IEC 60601-1) dan uji klinis berada di luar cakupan (Bidang 05).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung sensor EFPI (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan indeks bias dan tekanan saat kalibrasi di udara dibandingkan perendaman cairan tubuh.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan Suhu Real-Time Selama MRI dan Ablasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa serat optik bebas logam menjadi pilihan utama di dalam ruang medan magnet MRI ($1{,}5\text{--}7\text{ T}$) untuk mencegah luka bakar induksi RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan pemetaan suhu multi-titik larik FBG versus resolusi milimeter OFDR selama prosedur ablasi laser/RF tumor [S-3], [S-4].</p>
  <h4>Poin bahasan</h4><p>Penggunaan serat <em>MR-safe</em> non-feromagnetik di sekitar jarum ablasi untuk memetakan profil suhu 1D secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu ablasi ($37\text{--}100\,^\circ\text{C}$), resolusi spasial $1\text{--}5\text{ mm}$, dan akurasi klinis $\pm 0{,}5\,^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang larik FBG pendek (jarak $2\text{--}5\text{ mm}$) atau serat OFDR sepanjang jarum ablasi; konversikan $\Delta\lambda_B$ langsung ke suhu jaringan dengan koefisien terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu jaringan dari $37\,^\circ\text{C}$ ke $62\,^\circ\text{C}$ ($\Delta T=+25\,^\circ\text{C}$) menggeser puncak FBG bebas regangan sebesar $25\times 11{,}2 = 280\text{ pm}$. Bila akurasi sistem $\pm 5\text{ pm}$, akurasi suhu adalah $\pm 0{,}45\,^\circ\text{C}$. Latihan: mengapa termokopel logam berbahaya di dalam ruang MRI?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kerusakan termal sel biologis (Arrhenius jaringan) secara medis (Bidang 05).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan OFDR (Bab 15) dan larik FBG (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan selubung logam pelindung pada FBG suhu saat bekerja di dalam MRI sehingga memicu pemanasan arus eddy.</p>
  </details>
  <details>
  <summary><h3>C. Pelacakan Bentuk 3D Kateter (Shape Sensing) dengan MCF dan FBG</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan bagaimana serat <em>multi-core</em> berisi puluhan FBG di setiap inti merekonstruksi kurva ruang 3D instrumen bedah minimal invasif tanpa sinar-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kelengkungan lokal $\kappa_b$ dan arah lentur $\theta$ dari bacaan tiga inti luar yang terpisah $120^\circ$ [S-4].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi serat <em>multi-core</em> (1 inti pusat + 3 inti luar) dan integrasi inkremental Frenet–Serret.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari inti luar $r_c$, sudut orientasi $\theta_i$, dan regangan $\varepsilon_i = \varepsilon_{\text{aksial}} + \varepsilon_T + r_c\kappa_b\cos(\theta-\theta_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan pembacaan inti pusat dari tiap inti luar untuk meniadakan suhu dan regangan aksial serentak, lalu ekstrak vektor kelengkungan $(\kappa_x, \kappa_y)$ di setiap stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga inti luar terpisah $120^\circ$ pada $r_c=35\,\mu\text{m}$. Jika inti 1 ($\theta_1=0^\circ$) berselisih $+350\,\mu\varepsilon$ terhadap inti pusat sedangkan inti 2 dan 3 masing-masing $-175\,\mu\varepsilon$, maka $\kappa_b = 350\times 10^{-6}/(35\times 10^{-6}) = 10{,}0\text{ m}^{-1}$ (jari-jari lengkung $10{,}0\text{ cm}$). Latihan: hitung $\kappa_b$ bila selisih inti 1 hanya $+70\,\mu\varepsilon$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas visualisasi 3D bedah robotik (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menyatukan FBG (Bab 4) dengan konsep MCF (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kalibrasi sudut puntir (<em>twist</em>) instrumen sehingga posisi ujung kateter melenceng secara kumulatif.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Gaya Ujung Instrumen Bedah dan Biomekanika</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemasangan 3–4 FBG di sekeliling jarum biopsi atau ujung kateter ablasi jantung untuk mengukur gaya kontak jaringan secara real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengubah bacaan regangan menjadi gaya tekan aksial dan momen lentur lateral pada orde milinewton (mN) [S-3], [S-8].</p>
  <h4>Poin bahasan</h4><p>Penempatan 3 FBG simetris di sekeliling tabung nitinol untuk memisahkan gaya aksial dari momen lentur lateral.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus Young $E$, luas penampang $A$, momen inersia $I$, serta lengan momen $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya aksial $F_z = E A \bar{\varepsilon}$; gaya lateral $F_\perp = E I \Delta\varepsilon / (r_{\text{FBG}} d)$. Lakukan kalibrasi empiris 3-sumbu dengan beban standar mN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung nitinol ($A=0{,}30\text{ mm}^2$, $E=40\text{ GPa}$) yang menerima gaya tekan aksial $F=0{,}10\text{ N}$ ($100\text{ mN}$) mengalami regangan rata-rata $\varepsilon = 0{,}10/(40\times 10^9 \times 3\times 10^{-7}) = 8{,}33\,\mu\varepsilon$, menggeser puncak FBG $1550\text{ nm}$ sebesar $-10{,}1\text{ pm}$. Latihan: mengapa sensor gaya lateral jauh lebih peka dibanding aksial pada tabung tipis?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biomekanika jaringan lunak (Bidang 05/06).</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian sensor klinis berbasis FBG.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pergeseran suhu mendadak saat instrumen berpindah dari ruang operasi ($22\,^\circ\text{C}$) ke dalam tubuh ($37\,^\circ\text{C}$).</p>
  </details>
  <details>
  <summary><h3>E. Biosensor Indeks Bias Berbasis Tilted FBG dan Serat Terkikis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat bagaimana mode kelongsong pada TFBG atau FBG terkikis (<em>etched</em>) mendeteksi perubahan indeks bias cairan biologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaitkan pergeseran panjang gelombang mode kelongsong terhadap perubahan indeks bias larutan ($\text{nm/RIU}$) [S-1], [S-3].</p>
  <h4>Poin bahasan</h4><p>Pengukuran indeks bias larutan biologis menggunakan interaksi gelombang evanesen mode kelongsong dan kompensasi suhu intrinsik inti.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan indeks bias (RIU), sensitivitas $S_{\text{RI}} = d\lambda/dn_{\text{amb}}$, dan batas deteksi (LOD).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{LOD} = \delta\lambda / S_{\text{RI}}$; pantau puncak inti Bragg serentak untuk meniadakan efek suhu sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor TFBG dengan $S_{\text{RI}} = 50\text{ nm/RIU}$ pada pita air ($n\approx 1{,}33$) dan resolusi interogator $\delta\lambda = 5\text{ pm}$ ($0{,}005\text{ nm}$) menghasilkan batas deteksi $\text{LOD} = 0{,}005/50 = 1{,}0\times 10^{-4}\text{ RIU}$. Latihan: hitung kebutuhan $\delta\lambda$ untuk mencapai LOD $10^{-5}\text{ RIU}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimiawi fungsionalisasi antibodi permukaan (Bidang 06/07).</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi medis sebelum masuk ke kalibrasi, standar, dan keselamatan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek perubahan suhu cairan ($\sim -10^{-4}\text{ RIU/K}$ untuk air) yang dapat menyamarkan sinyal analit biologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kalibrasi, Ketidakpastian, Standar IEC 61757, dan Keselamatan Laser</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum prosedur pengujian mutu metrologi, pelaporan ketidakpastian pengukuran sesuai GUM, standar internasional IEC 61757, serta keselamatan laser serat.</p>
  <details>
  <summary><h3>A. Arsitektur Standar Internasional IEC 61757 untuk Sensor Serat Optik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dokumen standar IEC 61757 yang relevan untuk spesifikasi, terminologi, dan pengujian sensor titik maupun terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi bagian standar IEC 61757 yang berlaku bagi sensor regang FBG, perpindahan FBG, suhu DTS, dan getaran DAS [S-6].</p>
  <h4>Poin bahasan</h4><p>IEC 61757-1 (umum), IEC 61757-1-1:2020 (regangan FBG), IEC 61757-2-2:2016 (DTS suhu), IEC 61757-3-2:2022 (DAS akustik), IEC 61757-6-1:2024 (perpindahan FBG).</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut uji baku IEC: kelas sensor, akurasi statis, resolusi spasial $\Delta z_{10\text{--}90}$, keterulangan, stabilitas jangka panjang, dan batas lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan kepatuhan: tentukan terlebih dahulu kelas sensor (titik/terdistribusi) dan besaran ukur utama sebelum memilih protokol uji karakteristik sesuai dokumen bagian IEC 61757.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam pengadaan sistem DTS kabel tenaga, wajib dicantumkan metode pengujian resolusi spasial $10\%\text{--}90\%$ dan akurasi suhu sesuai IEC 61757-2-2:2016 agar perbandingan antar-vendor objektif. Latihan: standar bagian mana yang mengatur sensor perpindahan berbasis FBG?</p>
  <h4>Batas Cakupan</h4><p>Tidak mereproduksi isi berhak cipta dari dokumen standar IEC.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung metrologi untuk seluruh sistem Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencantumkan kata 'sesuai standar IEC' pada dokumen teknis tanpa menyebut nomor bagian dan tahun edisi.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Uji Resolusi Spasial (10%–90% Step Response) pada DTS/DSS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode eksperimen baku untuk membuktikan resolusi spasial aktual sistem sensor terdistribusi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan pengujian lompatan suhu tajam (kolam es–air hangat) dan menentukan resolusi spasial terukur dari lebar transisi $10\%\text{--}90\%$ [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Uji tangki suhu stabil terkalibrasi (es–air hangat), pembacaan profil tangga, dan validasi klaim lebar pulsa pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi lompatan suhu $\Delta T$, posisi ambang $10\%$ dan $90\%$, serta lebar transisi $\Delta z_{10\text{--}90}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta z_{10\text{--}90} = z(T_1 + 0{,}9\Delta T) - z(T_1 + 0{,}1\Delta T)$; jaga panjang serat di tiap bak minimal $5\times$ resolusi spasial nominal agar <em>plateau</em> tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serat DTS dimasukkan dari udara ($25\,^\circ\text{C}$) ke bak air panas ($65\,^\circ\text{C}$, $\Delta T=40\,^\circ\text{C}$). Posisi $29\,^\circ\text{C}$ ($10\%$) di $z=1000{,}4\text{ m}$ dan $61\,^\circ\text{C}$ ($90\%$) di $z=1001{,}6\text{ m}$, memberi $\Delta z_{10\text{--}90}=1{,}2\text{ m}$. Latihan: berapa panjang serat minimal di bak agar tidak terjadi efek <em>undershoot</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji efek cacat titik opsional Lampiran B IEC 61757-2-2.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi klaim lebar pulsa teoretis Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Mengukur resolusi spasial dari jarak antar-titik sampel digital alih-alih uji respons tangga $10\%\text{--}90\%$.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Ketidakpastian Pengukuran Terpadu (Pendekatan GUM)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ketidakpastian Tipe A (statistik pengulangan) dan Tipe B (kalibrasi, resolusi alat, drift) ke dalam ketidakpastian diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ketidakpastian baku gabungan $u_c$ dan ketidakpastian diperluas $U=k u_c$ ($k=2$, tingkat kepercayaan $\sim 95\%$) untuk pengukuran regangan FBG [S-6].</p>
  <h4>Poin bahasan</h4><p>Identifikasi sumber galat acak dan sistematis, tabel kontribusi varians, serta faktor cakupan $k=2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian pembacaan $u_\lambda$, kalibrasi $u_K$, kompensasi suhu $u_T$, dan ketidakpastian gabungan $u_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_c(\varepsilon) = \sqrt{\left(\frac{u_\lambda}{K_\varepsilon}\right)^2 + \left(\frac{\varepsilon u_K}{K_\varepsilon}\right)^2 + \left(\frac{K_T u_T}{K_\varepsilon}\right)^2}$; $U = 2 u_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\varepsilon=1000\,\mu\varepsilon$ dengan $K_\varepsilon=1{,}21\text{ pm}/\mu\varepsilon$, $K_T=11{,}2\text{ pm/K}$, $u_\lambda=1{,}5\text{ pm}$, $u_K=0{,}01\text{ pm}/\mu\varepsilon$, dan $u_T=0{,}2\text{ K}$, kontribusi berturut-turut $1{,}24$, $8{,}26$, dan $1{,}85\,\mu\varepsilon$. Maka $u_c=8{,}56\,\mu\varepsilon$ dan $U=17{,}1\,\mu\varepsilon$ ($k=2$). Latihan: komponen mana yang mendominasi pada regangan kecil $\varepsilon=50\,\mu\varepsilon$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Monte Carlo untuk distribusi non-normal.</p>
  <h4>Keterkaitan</h4><p>Menyeragamkan pelaporan kualitas hasil ukur di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh batas kesalahan secara linear tanpa memeriksa asumsi ketidakterkaitan kuadratik.</p>
  </details>
  <details>
  <summary><h3>D. Uji Ketahanan Lingkungan, Siklus Termal, dan Histeresis</h3></summary>
  <p><strong>Catatan:</strong> Merancang protokol validasi jangka panjang agar sensor tetap konsisten setelah jutaan siklus beban dan paparan kelembapan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi stabilitas titik nol (<em>zero drift</em>), histeresis siklus, dan pengikatan perekat pasca-penuaan dipercepat [S-6], [S-8].</p>
  <h4>Poin bahasan</h4><p>Siklus termal, paparan kelembapan $85\,^\circ\text{C}/85\%\text{ RH}$, pra-pembebanan, dan uji lelah siklik.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih maksimum kurva naik–turun, skala penuh $y_{\text{FS}}$, dan persen histeresis $H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H = \frac{\max|y_{\text{naik}}(x) - y_{\text{turun}}(x)|}{y_{\text{FS}}} \times 100\%$; lakukan minimal $3$ siklus pra-pembebanan sebelum pengambilan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor regangan berentang penuh $3000\,\mu\varepsilon$ dengan selisih naik–turun terbesar $9{,}0\,\mu\varepsilon$ memiliki histeresis $H = (9{,}0/3000)\times 100\% = 0{,}30\%\text{ FS}$. Latihan: sebutkan penyebab fisik utama jika histeresis meningkat tajam pasca-uji panas–lembap.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji getaran kejut mekanik penuh mengacu IEC 60068-2 di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain kemasan sensor pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kelayakan sensor lapangan hanya berdasarkan satu kali pembacaan di laboratorium suhu ruang.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Laser dan Sistem Serat Optik (IEC 60825-1 &amp; IEC 60825-2)</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan prosedur kerja aman terhadap radiasi inframerah tak kasat mata ($1064\text{--}1650\text{ nm}$) dari interogator berdaya tinggi maupun pompa Raman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kelas laser (1, 1M, 3R, 3B, 4) serta menerapkan prosedur aman inspeksi ujung konektor serat [S-6].</p>
  <h4>Poin bahasan</h4><p>Prosedur <em>interlock</em>, pemakaian tutup pelindung port, mikroskop video digital (IEC 61300-3-35), dan penanganan aman serpihan kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas emisi terakses (AEL), <em>Hazard Level</em> sistem serat (IEC 60825-2:2021), dan rapat daya inti $I = P/A_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan laser sebelum melepas konektor; jangan pernah menatap ujung serat aktif dengan lup/mikroskop langsung. Hitung rapat daya untuk menilai risiko cedera mata dan <em>fiber fuse</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ujung serat mode tunggal $P=10\text{ mW}$ ($A_{\text{eff}}=80\,\mu\text{m}^2$), rapat daya mencapai $I = 1{,}25\times 10^8\text{ W/m}^2$ ($12{,}5\text{ kW/cm}^2$). Latihan: mengapa serpihan kaca silika pasca-<em>cleaving</em> merupakan bahaya K3 tersendiri?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail MPE kornea/retina penuh mengacu pada dokumen IEC 60825-1:2014 resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup buku dengan tanggung jawab operasional standar rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lup pembesar mata untuk memeriksa apakah sebuah port serat $1550\text{ nm}$ sedang menyala karena radiasi inframerah tak kasat mata.</p>
  </details>
</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Daftar pustaka konsisten dengan label sitasi <code>[S-1]</code> hingga <code>[S-8]</code> di seluruh bab.</p>
<ol>
<li><strong>[S-1]</strong> Kashyap, R. (2010). <em>Fiber Bragg Gratings</em> (2nd ed.). Burlington, MA: Academic Press. ISBN 978-0-12-372579-0.</li>
<li><strong>[S-2]</strong> Othonos, A., &amp; Kalli, K. (1999). <em>Fiber Bragg Gratings: Fundamentals and Applications in Telecommunications and Sensing</em>. Norwood, MA: Artech House. ISBN 0-89006-344-3.</li>
<li><strong>[S-3]</strong> Udd, E., &amp; Spillman, W. B., Jr. (Eds.). (2011). <em>Fiber Optic Sensors: An Introduction for Engineers and Scientists</em> (2nd ed.). Hoboken, NJ: Wiley. ISBN 978-0-470-12684-4.</li>
<li><strong>[S-4]</strong> Hartog, A. H. (2017). <em>An Introduction to Distributed Optical Fibre Sensors</em>. Boca Raton, FL: CRC Press. ISBN 978-1-4822-5957-5. DOI: 10.1201/9781315119014.</li>
<li><strong>[S-5]</strong> Bao, X., &amp; Chen, L. (2012). Recent progress in distributed fiber optic sensors based on Brillouin scattering. <em>Sensors</em>, 12(7), 8601–8639. DOI: 10.3390/s120708601.</li>
<li><strong>[S-6]</strong> International Electrotechnical Commission (IEC). <em>IEC 61757 Fibre optic sensors</em> (Part 1-1:2020, Part 2-2:2016, Part 3-2:2022, Part 6-1:2024) serta <em>IEC 60825-1:2014</em> (Ed. 3) dan <em>IEC 60825-2:2021</em> (keselamatan laser sistem serat optik).</li>
<li><strong>[S-7]</strong> Dakin, J. P., &amp; Pratt, D. J. (1985). Distributed optical fibre Raman temperature sensor using a semiconductor light source and detector. <em>Electronics Letters</em>, 21(13), 569–570. DOI: 10.1049/el:19850402.</li>
<li><strong>[S-8]</strong> Measures, R. M. (2001). <em>Structural Monitoring with Fiber Optic Technology</em>. London: Academic Press.</li>
</ol>
</details>
