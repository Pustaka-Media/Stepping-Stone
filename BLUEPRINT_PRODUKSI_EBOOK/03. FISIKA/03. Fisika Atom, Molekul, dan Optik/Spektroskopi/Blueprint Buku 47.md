<h1>Spektroskopi Absorpsi Atom (AAS) dan Analisis Unsur</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Batas Cakupan:</strong> Atomisasi nyala dan graphite furnace; garis resonansi logam; koreksi latar; aplikasi analisis logam di air dan makanan. TIDAK membahas ICP-MS secara detail (belum dialokasikan - kandidat buku baru).</p>

<h2>Daftar Pustaka Utama</h2>

<ol>

  <li>Skoog, D. A., Holler, F. J., &amp; Crouch, S. R. (2018). <em>Principles of Instrumental Analysis</em> (7th ed.). Cengage Learning. ISBN 978-1-305-57721-3. <a href="https://www.cengage.com/c/principles-of-instrumental-analysis-7e-skoog-holler-crouch/9781305577213">https://www.cengage.com/c/principles-of-instrumental-analysis-7e-skoog-holler-crouch/9781305577213</a></li>

</ol>

<details>
<summary><h2>Bab 1: Prinsip Dasar Absorpsi Atom dan Garis Resonansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan transisi elektronik atom bebas fase gas yang menyerap foton pada panjang gelombang resonansi khas masing-masing unsur logam.</p>

  <details>
  <summary><h3>A. Hukum Beer-Lambert pada uap atom bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung absorbansi A dari rasio intensitas cahaya masuk I_0 dan keluar I_t melewati sel atomisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>A = log10(I_0 / I_t) = -log10(T)</li>
    <li>Hubungan linear A = ε b c atau A = k N_0 b</li>
    <li>Penyimpangan linearitas pada konsentrasi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Absorbansi atomik menyatakan berkurangnya intensitas sinar garis resonansi akibat penyerapan oleh atom logam netral di keadaan dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A = -log10(I_t / I_0). Langkah: ukur sinyal gelap, sinyal blanko I_0, dan sinyal sampel I_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika transmisi T = I_t/I_0 = 0,40, maka A = -log10(0,40) = 0,398. Latihan: Hitung T saat absorbansi A = 0,301. Kunci: 0,500 (50%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada cahaya monokromatik sempit di sekitar garis resonansi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar seluruh analisis kuantitatif AAS di Bab 12. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Populasi keadaan dasar dan distribusi Boltzmann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio populasi atom tereksitasi N_1 terhadap keadaan dasar N_0 sebagai fungsi suhu nyala api.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>N_1/N_0 = (g_1/g_0) exp(-ΔE / k_B T)</li>
    <li>Pada suhu 2000-3000 K hampir 100% atom tetap di keadaan dasar</li>
    <li>Keunggulan sensitivitas AAS atas emisi nyala pada unsur UV</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi Boltzmann membuktikan bahwa hampir seluruh atom logam dalam nyala berada pada tingkat dasar sehingga siap menyerap foton resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N_1/N_0 = (g_1/g_0) exp(-hc / (λ k_B T)). Langkah: ubah panjang gelombang λ ke meter dan T ke Kelvin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Na (λ = 589 nm, g_1/g_0 = 2) pada T = 2500 K, N_1/N_0 = 2 × exp(-9,77) = 1,14 × 10^-4. Latihan: Hitung N_1/N_0 untuk Zn (λ = 213,9 nm) pada 2500 K. Kunci: ~10^-11 (nyaris nol).</p>

  <h4>Batas Cakupan</h4>
  <p>Keseimbangan termodinamika lokal di dalam plasma nyala.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan stabilitas sinyal absorpsi terhadap fluktuasi kecil suhu. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Garis resonansi khas logam berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi panjang gelombang analitik utama untuk Pb, Cd, Cu, Fe, Zn, dan Hg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pb: 217,0 nm atau 283,3 nm</li>
    <li>Cd: 228,8 nm; Zn: 213,9 nm; Cu: 324,8 nm</li>
    <li>Pemilihan garis sekunder untuk sampel berkonsentrasi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap unsur logam memiliki susunan tingkat energi kuantum unik sehingga panjang gelombang absorpsinya bertindak sebagai sidik jari spesifik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E = hc / λ. Langkah: gunakan garis paling sensitif untuk konsentrasi renik dan garis sekunder untuk konsentrasi tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi foton garis resonansi Cd pada λ = 228,8 nm adalah E = 1240 / 228,8 = 5,42 eV. Latihan: Hitung energi foton garis Cu 324,8 nm. Kunci: 3,82 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ICP-MS (kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pemilihan lampu katoda berongga di Bab 2. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Lebar garis atom dan syarat sumber cahaya sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan lebar garis absorpsi atomik (~0,002 nm) terhadap lebar pita monokromator konvensional (~0,5 nm).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar garis alami ~10^-5 nm</li>
    <li>Pelebaran Doppler dan tekanan di nyala ~0,002-0,005 nm</li>
    <li>Sumber kontinu biasa gagal karena rasio pita 1:250</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Monokromator UV-Vis biasa tidak mampu mengisolasi garis absorpsi atom yang teramat sempit sehingga AAS wajib memakai sumber garis berlebar lebih kecil dari garis absorpsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat AAS: Δλ_sumber &lt; Δλ_absorpsi. Langkah: bandingkan suhu lampu (~300-500 K) dengan suhu nyala (2500 K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika garis serapan 0,002 nm diukur oleh celah monokromator 0,20 nm, 99% cahaya tidak terserap sehingga kepekaan hilang. Latihan: Mengapa lampu kontinu bisa dipakai hanya di korektor latar? Kunci: Mengukur rerata pita lebar.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan pelebaran Zeeman magnetik di sini (dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi perancangan lampu katoda berongga Bab 2. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Pelebaran Doppler dan pelebaran Lorentz tekanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung magnitudo pelebaran Doppler termal pada atom logam panas di dalam sel atomisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Δν_D = (ν_0 / c) √(8 k_B T ln 2 / m)</li>
    <li>Pelebaran tekanan (Lorentz) akibat tumbukan gas pembakaran</li>
    <li>Pergeseran kecil pusat garis pada tekanan atmosfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerak termal acak atom pada suhu ribuan Kelvin memperlebar garis absorpsi secara simetris mengikuti profil Gaussian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δλ_D = 7,16 × 10^-7 λ √(T / M), dengan M massa molar (g/mol). Langkah: substitusi T dalam Kelvin dan λ dalam nm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Cu (M = 63,55, λ = 324,8 nm) pada T = 2500 K, Δλ_D = 1,46 pm. Latihan: Hitung Δλ_D untuk Zn (M = 65,38, λ = 213,9 nm) pada 2500 K. Kunci: 0,95 pm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan profil garis non-relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemahaman batas resolusi optik AAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan AAS, AES, dan pengantar batas ICP-MS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan prinsip absorpsi, emisi nyala, dan batas cakupan spektrometri massa plasma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>AAS mengukur pelemahan sinar sumber luar</li>
    <li>AES mengukur cahaya yang dipancarkan atom panas</li>
    <li>ICP-MS tidak dibahas rinci pada buku ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AAS menawarkan ketahanan interferensi spektral sangat tinggi dan biaya operasional rendah dibandingkan metode multi-unsur plasma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio S/N AAS tinggi untuk unsur dengan ΔE &gt; 3,5 eV. Langkah: pilih metode berdasarkan batas deteksi dan anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unsur Zn (213,9 nm, 5,8 eV) jauh lebih sensitif diukur dengan AAS dibanding AES nyala karena populasi tereksitasi nyala hampir nol. Latihan: Mengapa buku ini tidak menguraikan ICP-MS secara detail? Kunci: Sesuai batas cakupan resmi buku.</p>

  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas ICP-MS secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan posisi AAS dalam keluarga spektroskopi atom. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sumber Cahaya Garis: Lampu Katoda Berongga dan EDL</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konstruksi lampu emisi garis tajam yang menjadi jantung selektivitas AAS.</p>

  <details>
  <summary><h3>A. Konstruksi lampu katoda berongga (HCL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan proses sputtering atom logam katoda oleh ion gas mulia bertegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anoda wolfram dan katoda silinder berlapis logam analit</li>
    <li>Gas pengisi neon atau argon bertekanan 1-5 Torr</li>
    <li>Tahapan: ionisasi, sputtering, eksitasi, emisi garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat tegangan 300-400 V dipasang, ion Ar⁺ atau Ne⁺ menumbuk katoda melepaskan atom logam netral yang kemudian tereksitasi dan memancarkan garis resonansi sangat sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu efektif atom di HCL jauh lebih rendah dari nyala (~500 K). Langkah: pilih arus lampu sesuai rekomendasi produsen (5-15 mA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus HCL terlalu tinggi (&gt;20 mA) memperlebar garis akibat self-absorption sehingga menurunkan sensitivitas. Latihan: Apa fungsi jendela kuarsa pada HCL? Kunci: Meneruskan cahaya UV di bawah 300 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas HCL standar elemen tunggal dan multi-elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat agar hukum Beer-Lambert tetap linier. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Fenomena self-absorption dan pelebaran garis lampu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis efek pelemahan sensitivitas ketika atom dingin di tepi lampu menyerap balik foton dari pusat katoda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat garis emisi mengalami cekungan (self-reversal)</li>
    <li>Menurunkan kemiringan kurva kalibrasi</li>
    <li>Memendekkan rentang linear absorbansi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika arus lampu berlebih, uap atom padat di luar rongga menyerap kembali panjang gelombang puncak sehingga menurunkan rasio cahaya yang dapat diserap sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: I_arus harus dijaga minimum selama rasio S/N memadai. Langkah: kurangi arus HCL bila kurva kalibrasi cepat melengkung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan arus lampu Pb dari 8 mA menjadi 20 mA dapat memangkas sensitivitas absorbansi hingga 25%. Latihan: Apa efek arus berlebih terhadap umur pakai HCL? Kunci: Mempercepat penguapan katoda dan memperpendek umur lampu.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan modulasi elektronik lampu.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan pengoperasian praktis di laboratorium. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Lampu pelepasan tanpa elektroda (EDL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan intensitas tinggi dan kestabilan EDL terhadap HCL untuk unsur mudah menguap seperti As, Se, dan Hg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabung kuarsa tertutup berisi garam logam dan argon</li>
    <li>Eksitasi menggunakan medan gelombang radio (RF) atau microwave</li>
    <li>Intensitas 5-100 kali lebih kuat daripada HCL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EDL menghasilkan garis sangat terang dengan lebar garis tetap sempit untuk unsur-unsur UV jauh yang garis HCL-nya lemah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Operasi RF membutuhkan waktu pemanasan awal (warm-up) 15-30 menit. Langkah: pantau kestabilan baseline sebelum analisis sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk analisis arsenik (193,7 nm) dan selenium (196,0 nm), EDL menurunkan batas deteksi hingga 3 kali lipat dibanding HCL standar. Latihan: Sebutkan dua unsur volatil yang cocok memakai EDL. Kunci: Arsenik (As) dan Selenium (Se) atau Merkuri (Hg).</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan catu daya RF eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif penting pada analisis unsur toksik renik. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Modulasi chopper mekanis dan elektronik lampu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara membedakan cahaya sumber dari emisi panas nyala api yang tidak diinginkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lampu dipulsa pada frekuensi tertentu (mis. 50-285 Hz)</li>
    <li>Detektor lock-in hanya menguatkan sinyal AC sefase lampu</li>
    <li>Emisi DC kontinu dari nyala api ditolak sepenuhnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa modulasi, foton yang dipancarkan sendiri oleh atom nyala akan terbaca sebagai transmisi palsu sehingga mengacaukan absorbansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal_bersih = Sinyal(lampu ON + nyala) - Sinyal(lampu OFF + nyala). Langkah: pastikan frekuensi modulasi bukan kelipatan 50/60 Hz listrik PLN.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika nyala memancarkan 15% sinyal latar DC, amplifikasi lock-in meniadakan seluruh kontribusi DC tersebut. Latihan: Mengapa chopper tidak dipakai jika lampu sudah dimodulasi secara elektronik? Kunci: Modulasi arus pulsa langsung lebih efisien dan tanpa komponen bergerak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan prinsip deteksi sinkron.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat akibat nyala terang atau tungku grafit pijar. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan celah lampu dan perawatan optik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur penyelarasan sumbu lampu agar melewati titik konsentrasi atom maksimum di nyala atau tungku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi vertikal lampu di atas slot burner ~5-10 mm</li>
    <li>Optimasi arus dan keselarasan cermin hingga energi maks</li>
    <li>Pembersihan debu jendela kuarsa dengan etanol murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelarasan sumbu sinar optik yang tepat langsung meningkatkan absorbansi dan menurunkan derau baseline.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δh optimum bergantung pada jenis unsur (oksidatif vs reduktif). Langkah: geser ketinggian burner sambil memantau absorbansi larutan standar tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unsur yang mudah membentuk oksida tahan panas (Cr, Mo) diukur tepat dekat ujung kerucut biru kaya bahan bakar. Latihan: Apa dampak jendela kuarsa tergores pada sinyal? Kunci: Menurunkan energi cahaya dan menaikkan derau.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan perawatan harian instrumen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menuju atomisasi nyala. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Atomisasi Nyala (FAAS): Nebulizer dan Jenis Nyala</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas proses pengubahan larutan sampel cair menjadi awan atom bebas di dalam nyala api laminer.</p>

  <details>
  <summary><h3>A. Tahapan atomisasi larutan di dalam nyala api</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan lima tahapan fisis mulai dari nebulisasi hingga terbentuknya atom logam gas netral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nebulisasi → desolvasi → volatilisasi → disosiasi → atomisasi</li>
    <li>Hanya sekitar 5-10% sampel cair mencapai nyala</li>
    <li>Sisa 90-95% tetesan besar terbuang lewat drain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atomisasi adalah langkah penentu efisiensi AAS karena absorbansi hanya terjadi pada atom netral bebas, bukan ion maupun molekul oksida.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi nebulisasi η = V_nyala / V_aspirasi. Langkah: cek laju hisap larutan sekitar 4-6 mL/menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika laju aspirasi 5 mL/min dan hanya 0,4 mL/min mencapai nyala, efisiensi nebulisasi η = 8,0%. Latihan: Apa yang terjadi jika terlalu banyak uap air masuk ke nyala? Kunci: Menurunkan suhu nyala dan merusak atomisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sistem nebulizer pneumatik konsentris.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar batas sensitivitas mg/L pada FAAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi ruang semprot premix dan spoiler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran flow spoiler dan glass impact bead dalam menyaring tetesan aerosol besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetesan &gt;10 μm menabrak dinding dan mengalir keluar</li>
    <li>Tetesan halus &lt;5 μm bercampur homogen dengan gas bakar</li>
    <li>Mengurangi derau sinyal akibat ledakan partikel besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang semprot premix menstabilkan ukuran aerosol agar proses desolvasi di dalam nyala berlangsung seragam dan tenang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diameter potong efektif d_cut ~5-10 μm. Langkah: jaga perangkap air (drain trap) terisi cairan guna mencegah gas bakar keluar dan meledak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghilangkan tetesan di atas 10 μm meningkatkan presisi (RSD) dari 5% menjadi di bawah 1%. Latihan: Mengapa gas campuran premix tidak boleh mundur ke ruang semprot? Kunci: Mencegah ledakan balik (flashback).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur keselamatan ruang bakar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemilihan rasio gas bakar di subbab C. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Nyala udara-asetilena versus dinitrogen oksida-asetilena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan suhu maksimum dan sifat kimia kedua jenis nyala api utama FAAS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Udara-asetilena: 2100-2400°C (cocok untuk Pb, Cu, Fe, Zn, Cd)</li>
    <li>N_2O-asetilena: 2600-2800°C (cocok untuk Al, Si, Ti, V, Ba)</li>
    <li>Nyala tinggi memecah oksida refraktori tetapi meningkatkan ionisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan kombinasi bahan bakar-oksidator harus mengimbangi kemampuan memecah senyawa oksida kuat dengan risiko ionisasi berlebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔT antara N_2O-asetilena dan udara-asetilena sekitar 400-500°C. Langkah: selalu ganti kepala burner ke celah lebih sempit (5 cm) saat memakai N_2O.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aluminium membentuk oksida Al_2O_3 sangat stabil yang nyaris tidak teratomisasi pada udara-asetilena sehingga wajib memakai N_2O-asetilena. Latihan: Jenis nyala mana yang tepat untuk analisis rutin Zn dalam air minum? Kunci: Udara-asetilena.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nyala hidrogen-udara historis.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci menghindari interferensi kimia refraktori. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Stoikiometri nyala: oksidatif (lean) vs reduktif (rich)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur perbandingan aliran bahan bakar terhadap oksidan untuk mengoptimalkan populasi atom bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyala lean (biru jernih): kaya oksigen, lebih dingin</li>
    <li>Nyala rich (kuning terang): kaya bahan bakar, mereduksi oksida</li>
    <li>Optimasi rasio C_2H_2/udara memaksimalkan sinyal logam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logam yang mudah teroksidasi seperti kromium dan timah membutuhkan lingkungan reduktif kaya karbon agar tetap berbentuk atom bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio bahan bakar/oksidan memengaruhi suhu serta tekanan parsial atom O. Langkah: pantau warna kerucut nyala dan sinyal standar saat penyetelan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyesuaian nyala sedikit rich meningkatkan absorbansi Cr hingga 2 kali lipat karena menekan pembentukan Cr_2O_3. Latihan: Mengapa nyala terlalu rich mengganggu panjang gelombang UV jauh? Kunci: Partikel jelaga dan radikal menyerap/menghamburkan sinar UV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan operasional burner slot 10 cm.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk optimasi per unsur. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Keunggulan dan keterbatasan sensitivitas FAAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kecepatan, ketangguhan matriks, serta batas deteksi khas ppm hingga sub-ppm pada FAAS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis cepat (5-15 detik per sampel)</li>
    <li>Volume sampel relatif besar (2-5 mL)</li>
    <li>Batas deteksi tipikal 0,005-0,5 mg/L</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FAAS adalah kuda beban analisis rutin karena tahan matriks kotor dan murah, namun kurang peka dibanding tungku grafit untuk analisis renik ppb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Presisi tipikal FAAS: RSD 0,5-2%. Langkah: pilih FAAS bila kadar analit di atas ~0,1 mg/L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengukur Pb dalam air limbah pada kadar 0,5 mg/L, FAAS sudah sangat memadai tanpa perlu tungku grafit. Latihan: Berapa kira-kira persentase sampel terbuang di drain FAAS? Kunci: 90-95%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi pembanding menuju GFAAS di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi mulus ke teknologi atomisasi elektrotermal. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Atomisasi Tungku Grafit (GFAAS / ETAAS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik atomisasi elektrotermal tanpa nyala yang mampu mencapai batas deteksi μg/L (ppb) dengan volume mikroliter.</p>

  <details>
  <summary><h3>A. Konstruksi tabung grafit berlapis pirolitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi tabung grafit pemanas tahanan listrik dan aliran gas argon pelindung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang tabung ~20-30 mm, diameter ~6 mm</li>
    <li>Volume injeksi sampel mikro 10-50 μL</li>
    <li>Aliran gas Ar eksternal mencegah pembakaran grafit oleh O_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan grafit pirolitik menutup pori-pori permukaan sehingga mencegah logam membentuk karbida stabil atau meresap ke dinding tabung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemanasan Joule: P = I² R. Langkah: pastikan aliran gas Ar tetap aktif saat tabung panas di atas 300°C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hanya 20 μL sampel serum darah cukup untuk analisis Pb pada GFAAS dibanding minimal 2 mL di FAAS. Latihan: Mengapa udara tidak boleh masuk saat atomisasi 2500°C? Kunci: Tabung grafit akan terbakar habis menjadi CO_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan desain tabung standar dan THGA.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan program suhu bertahap di subbab B. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Program suhu empat tahap: drying, pyrolysis, atomization, clean-out</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang profil suhu dan waktu untuk menguapkan pelarut, membuang matriks, dan mengatomisasi analit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Drying (100-120°C): uapkan air perlahan tanpa memercik</li>
    <li>2. Pyrolysis/Ashing (400-1200°C): buang matriks organik/garam</li>
    <li>3. Atomization (1800-2700°C): hasilkan awan atom sesaat</li>
    <li>4. Clean-out (2500-2800°C): bersihkan residu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan utama GFAAS terletak pada kemampuannya memisahkan matriks pengganggu sebelum atom analit dilepaskan ke lintasan optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurva pyrolysis-atomization dipakai memilih T_pyr maksimum tanpa kehilangan analit. Langkah: hentikan aliran Ar internal (gas-stop) saat atomisasi untuk memperpanjang waktu tinggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada analisis Pb tanpa modifier, kehilangan mulai terjadi di atas 500°C; dengan modifier Pd/Mg, T_pyr dapat dinaikkan hingga 1000°C. Latihan: Apa akibat tahap drying terlalu cepat di atas 150°C? Kunci: Sampel mendidih dan memercik (spattering), merusak presisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan konduksi panas numerik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penggunaan chemical modifier Bab 5. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Konsep platform L&#x27;vov untuk atomisasi isotermal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan meletakkan sampel di atas lempeng grafit kecil terisolasi agar menguap ke lingkungan gas yang sudah panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Platform hanya terpanaskan oleh radiasi dinding tabung</li>
    <li>Penundaan penguapan sampel hingga gas mencapai suhu stabil</li>
    <li>Mengurangi kondensasi ulang dan interferensi fase uap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Platform L&#x27;vov menciptakan kondisi Stabilized Temperature Platform Furnace (STPF) yang secara dramatis menekan interferensi matriks garam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔT_tunda membuat uap analit masuk saat dinding dan gas Ar telah isotermal. Langkah: gunakan integrasi luas puncak (peak area) bukan tinggi puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks air laut berkadar NaCl tinggi, platform L&#x27;vov bersama integrasi luas puncak memangkas ralat interferensi dari 40% menjadi di bawah 5%. Latihan: Mengapa tinggi puncak kurang cocok dibanding luas puncak pada GFAAS? Kunci: Laju pelepasan uap bergantung pada matriks.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar baku GFAAS modern.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci presisi tinggi pada analisis makanan dan darah. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Efisiensi atomisasi dan waktu tinggal uap atom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sensitivitas GFAAS (100-1000 kali lebih peka) terhadap FAAS dari peningkatan waktu tinggal atom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi transfer sampel mendekati 100% (tanpa drain)</li>
    <li>Waktu tinggal awan atom ~0,5-2 detik (vs ~1 ms di nyala)</li>
    <li>Menghasilkan absorbansi puncak tajam sementara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh 20 μL sampel masuk ke ruang sempit dan bertahan hampir seribu kali lebih lama di jalur cahaya, batas deteksi GFAAS anjlok ke tingkat ppb hingga sub-ppb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gain sensitivitas ≈ (η_GF / η_F) × (τ_GF / τ_F). Langkah: periksa bahwa mode gas-stop selalu aktif saat tahap atomisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan efisiensi sampel 10× dikalikan pengurangan kecepatan keluar gas memberi peningkatan massa karakteristik hingga lebih dari 100 kali. Latihan: Hitung massa analit dalam 20 μL larutan 5 μg/L (ppb). Kunci: 100 pikogram (pg).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan pesanan besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan volume kecil ke konsep characteristic mass. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Massa karakteristik m0 pada GFAAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung massa analit (pikogram) yang menghasilkan sinyal absorbansi terintegrasi sebesar 0,0044 s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>m_0 = (m_sampel × 0,0044) / Q_A</li>
    <li>Menjadi indikator kualitas tabung, optik, dan kondisi suhu</li>
    <li>Bandingkan m_0 terukur dengan spesifikasi pabrik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai m_0 (characteristic mass) adalah standar kalibrasi performa intrinsik instrumen GFAAS yang tidak bergantung pada volume pipet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>m_0 = (c × V × 0,0044 s) / A_int. Langkah: konversi konsentrasi ke pg/μL lalu kalikan volume μL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 20 μL standar Pb 10 μg/L (200 pg) memberi luas puncak Q_A = 0,088 s, maka m_0 = (200 × 0,0044) / 0,088 = 10,0 pg. Latihan: Hitung m_0 bila Q_A hanya 0,044 s. Kunci: 20,0 pg (sensitivitas turun separuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar verifikasi performa rutin laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum membahas modifikasi kimia. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Modifier Kimia dan Optimasi Suhu Pirolisis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penambahan zat kimia khusus guna menstabilkan analit volatil dan mempermudah penguapan matriks pengganggu.</p>

  <details>
  <summary><h3>A. Prinsip kerja modifier kimia pada GFAAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua mekanisme utama modifier: menahan analit agar tahan panas atau mempercepat penguapan matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan aloi atau senyawa intermetalik bertitik didih tinggi</li>
    <li>Pengubahan matriks NaCl menjadi garam lebih mudah menguap</li>
    <li>Standar universal: campuran paladium nitrat dan magnesium nitrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modifier kimia memperlebar celah suhu antara tahap pembuangan matriks (pyrolysis) dan tahap pelepasan atom analit (atomization).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_pyr(maks) naik 300-600°C setelah penambahan modifier. Langkah: pilih massa modifier ~5-15 μg Pd per injeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Pb, garam PbCl_2 menguap di 500°C; penambahan Pd membentuk fasa Pd-Pb yang bertahan utuh hingga 1000°C sehingga matriks garam dapat dibuang lebih dulu. Latihan: Apa dampak jika dosis modifier terlalu besar? Kunci: Meningkatkan absorbansi latar dan residu tabung.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus atomisasi elektrotermal GFAAS.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep platform L&#x27;vov Bab 4. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Modifier paladium-magnesium untuk analit volatil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan campuran Pd(NO_3)_2 + Mg(NO_3)_2 pada unsur mudah hilang seperti As, Se, Pb, Cd, dan Bi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pd direduksi menjadi logam mikro saat pirolisis</li>
    <li>Mg(NO_3)_2 membentuk MgO berpori yang menahan difusi cepat</li>
    <li>Memungkinkan program suhu seragam lintas matriks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modifier universal Pd/Mg bekerja untuk lebih dari dua puluh unsur sehingga menyederhanakan analisis rutin multi-elemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio massa lazim: 5 μg Pd + 3 μg Mg(NO_3)_2 per 20 μL sampel. Langkah: lakukan uji perolehan kembali (spike recovery) untuk memastikan kecocokan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada analisis selenium (Se) di air minum, penambahan Pd/Mg menaikkan suhu pirolisis aman dari 200°C menjadi 1100°C. Latihan: Mengapa Cd tanpa modifier sulit dipisahkan dari matriks NaCl? Kunci: Cd dan NaCl menguap pada rentang suhu berdekatan (~600-800°C).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak cocok jika paladium sendiri menjadi analit.</p>

  <h4>Keterkaitan</h4>
  <p>Standar resmi berbagai metode EPA. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Modifier pembuang matriks amonium nitrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan NH_4NO_3 untuk mengubah matriks klorida (NaCl) yang mengganggu menjadi gas yang mudah keluar sebelum atomisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi: NaCl + NH_4NO_3 → NaNO_3 + NH_4Cl</li>
    <li>NH_4Cl menyublim pada ~335°C</li>
    <li>NaNO_3 terurai pada ~380°C (jauh di bawah NaCl 1413°C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengubahan matriks klorida yang membandel mengurangi drastis sinyal latar molekuler di bawah 250 nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_uap(NH_4Cl) &lt;&lt; T_uap(NaCl). Langkah: tambahkan larutan NH_4NO_3 konsentrasi 1-5% langsung ke sampel air asin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada analisis Cd dalam air laut, tanpa NH_4NO_3 sinyal latar NaCl meluap; dengan modifier, NaCl tersingkir sebelum suhu 500°C. Latihan: Produk reaksi manakah yang menyublim pada 335°C? Kunci: NH_4Cl.</p>

  <h4>Batas Cakupan</h4>
  <p>Hati-hati pada kontaminasi Pb renik dalam reagen NH_4NO_3.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi klasik matriks berkadar garam tinggi. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Penyusunan kurva optimasi pyrolysis dan atomization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan T_pyr dan T_atom optimal dari grafik absorbansi versus suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu T_pyr dinaikkan bertahap sampai sinyal mulai turun</li>
    <li>Pilih T_pyr 50-100°C di bawah titik penurunan (margin aman)</li>
    <li>Pilih T_atom terendah yang memberi puncak simetris cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva ganda optimasi memastikan matriks bersih maksimal sekaligus meminimalkan keausan tabung grafit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot: Sumbu X = suhu (°C), Sumbu Y = Q_A (s). Langkah: ukur titik tiap kenaikan 100°C untuk memetakan dataran stabil (plateau).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika luas puncak stabil pada T_pyr 400-1000°C lalu anjlok di 1100°C, pilih T_pyr = 900°C untuk analisis. Latihan: Mengapa T_atom tidak sebaiknya selalu disetel pada maksimum 2800°C? Kunci: Mempercepat kerusakan tabung dan menurunkan waktu tinggal atom.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pengembangan metode baru.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat kehilangan analit. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi kehilangan analit melalui uji spike recovery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persen perolehan kembali (%R) untuk membuktikan tidak ada kehilangan analit selama tahap pirolisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>%R = [(C_spike_sample - C_sample) / C_spike_added] × 100%</li>
    <li>Kriteria terima lazim: 85-115% (atau 90-110% untuk air)</li>
    <li>Membedakan kehilangan uap dari interferensi matriks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji recovery merupakan validasi empiris pamungkas bahwa modifier dan program suhu bekerja akurat pada matriks sampel nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>%R = [(A_s+sp - A_s) / A_sp] × 100%. Langkah: tambahkan spike kecil pada konsentrasi dekat pertengahan kurva kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel air memberi 4,2 μg/L Pb; setelah ditambah spike 10,0 μg/L terbaca 13,9 μg/L. Maka %R = (13,9 - 4,2)/10,0 = 97,0%. Latihan: Hitung %R jika terbaca 12,1 μg/L. Kunci: 79,0% (gagal ambang 85%).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian dari jaminan mutu QA/QC.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 ke Bab 13 tentang validasi metode. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik Pembentukan Hidrida dan Uap Dingin (HGAAS &amp; CVAAS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik atomisasi kimia khusus untuk unsur As, Se, Sb, Bi, dan Hg yang memberi batas deteksi ultra-rendah.</p>

  <details>
  <summary><h3>A. Prinsip kimia pembangkitan hidrida (HGAAS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan reaksi reduksi ion analit memakai NaBH_4 dalam suasana asam untuk menghasilkan gas hidrida volatil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi: As(III) + NaBH_4 + H⁺ → AsH_3(g) + H_2(g)</li>
    <li>Gas hidrida disapu Ar ke sel kuarsa berpemanas (~900°C)</li>
    <li>Pemisahan fisik penuh dari matriks cair pengganggu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HGAAS menyalurkan hampir seluruh analit dalam bentuk gas ke lintasan optik tanpa gangguan garam atau molekul matriks padat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi transpor gas mendekati 90-100%. Langkah: lakukan pra-reduksi As(V) menjadi As(III) dengan KI dan asam askorbat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: As(V) bereaksi jauh lebih lambat dengan NaBH_4; pra-reduksi menyamakan laju pembentukan arsina AsH_3 sehingga sinyal akurat. Latihan: Sebutkan tiga unsur pembentuk hidrida utama selain As. Kunci: Se, Sb, Bi (atau Sn, Te, Ge).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus unsur pembentuk hidrida kovalen volatil.</p>

  <h4>Keterkaitan</h4>
  <p>Menekan interferensi matriks air limbah dan makanan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Spektroskopi uap dingin merkuri (CVAAS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan reduksi Hg²⁺ menjadi uap logam Hg⁰ pada suhu ruang tanpa memerlukan nyala maupun tungku panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi: Hg²⁺ + SnCl_2 → Hg⁰(g) + Sn⁴⁺</li>
    <li>Hg⁰ bersifat monoatomik stabil di suhu kamar</li>
    <li>Dilewatkan melalui sel kuarsa berjendela optik pada λ = 253,7 nm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Merkuri adalah satu-satunya logam yang bertekanan uap tinggi pada suhu ruang sehingga dapat diukur langsung sebagai uap atomik dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas deteksi CVAAS mencapai &lt; 0,05 μg/L (ppt). Langkah: oksidasi seluruh merkuri organik (metilmerkuri) ke Hg²⁺ saat destruksi basah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Volume sampel besar 10-20 mL dapat disapu uapnya ke sel kuarsa panjang 15 cm sehingga sensitivitas melonjak drastis. Latihan: Mengapa Hg tidak diukur efektif di FAAS biasa? Kunci: Kehilangan volatil dan batas deteksi FAAS terlalu tinggi (~0,5 mg/L).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas amalgamasi emas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Standar baku pemantauan merkuri lingkungan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Interferensi logam transisi pada pembangkitan hidrida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi gangguan ion Cu²⁺, Ni²⁺, dan Fe³⁺ yang mereduksi sinyal hidrida dengan menangkap gas analit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Logam transisi mengendap menjadi logam halus katalis</li>
    <li>Menguraikan gas AsH_3 sebelum keluar dari labu reaksi</li>
    <li>Diperbaiki lewat masking agent seperti thiourea atau KI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan logam transisi berlebih dalam sampel industri atau batuan dapat memicu penurunan sinyal As dan Se hingga lebih dari 50%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efek ditekan oleh penambahan HCl pekat atau ligan pengkelat. Langkah: uji recovery bila kadar Cu atau Ni sampel di atas 10 mg/L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan 1% thiourea/asam askorbat mengikat Cu²⁺ sehingga recovery AsH_3 kembali di atas 95%. Latihan: Apa tanda visual interferensi logam transisi parah saat NaBH_4 masuk? Kunci: Terbentuk endapan hitam halus.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya matriks tinggi logam berat.</p>

  <h4>Keterkaitan</h4>
  <p>Penting pada sampel air tambang dan tanah. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan batas deteksi dan volume sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sensitivitas HGAAS/CVAAS terhadap FAAS dan GFAAS dalam tabel parameter praktis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FAAS: ~10-500 μg/L</li>
    <li>GFAAS: ~0,1-5 μg/L</li>
    <li>HGAAS/CVAAS: ~0,01-0,5 μg/L</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan fasa gas-cair serta kapasitas volume sampel besar menjadikan metode hidrida dan uap dingin jauh melampaui FAAS untuk unsur target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor peningkatan = (V_HG / V_GF) × efisiensi. Langkah: pilih metode berdasarkan unsur target dan baku mutu air minum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baku mutu merkuri air minum WHO 6 μg/L (dan banyak negara 1 μg/L) terlalu rendah untuk FAAS tetapi sangat mudah diukur CVAAS. Latihan: Berapa nanogram Hg dalam 10 mL sampel berkadar 0,1 μg/L? Kunci: 1,0 ng.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan praktis batas kuantifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan memilih teknik atomisasi yang tepat. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan penanganan gas hidrida beracun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan protokol pembuangan gas arsina (AsH_3) dan uap merkuri menggunakan lemari asam dan scrubber.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>AsH_3 dan SbH_3 sangat beracun di atas 0,05 ppm</li>
    <li>Gunakan lemari asam berkecepatan aliran baik</li>
    <li>Saringan karbon aktif terimpregnasi sulfur untuk menangkap uap Hg</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh reaksi menghasilkan gas beracun volatil dalam jumlah kecil, sistem pembuangan tertutup wajib dioperasikan sebelum analisis dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kebocoran selang gas menggunakan aliran Ar sebelum menambahkan sampel. Langkah: pastikan saluran buang bermuara ke exhaust.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan perangkap larutan KMnO_4/H_2SO_4 atau karbon aktif mencegah lepasnya uap Hg ke ruang laboratorium. Latihan: Gas pembawa apa yang dipakai untuk menyapu hidrida ke sel kuarsa? Kunci: Gas inert Argon (Ar) atau Nitrogen (N_2).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar K3 laboratorium kimia analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan masuk ke sistem optik. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Monokromator dan Sistem Deteksi Fotomultiplier</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen pemilah panjang gelombang dan pengubah sinyal foton menjadi arus listrik terukur.</p>

  <details>
  <summary><h3>A. Arsitektur monokromator Czerny-Turner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi celah masuk, dua cermin cekung kolimator/fokus, kisi difraksi, dan celah keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi difraksi memisahkan panjang gelombang analitik dari garis non-resonan HCL</li>
    <li>Resolusi spektral tipikal 0,2-2,0 nm</li>
    <li>Monokromator AAS bukan untuk mempersempit garis serapan, melainkan menyaring garis tetangga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peran utama monokromator dalam AAS adalah membuang garis emisi non-absorptif dari logam katoda atau gas pengisi agar tidak mengencerkan sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>n λ = d (sin α + sin β). Langkah: pilih lebar celah lebih sempit (0,2 nm) untuk spektrum kaya garis seperti Fe atau Co.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada analisis Ni (232,0 nm), garis non-resonan tetangga di 231,6 nm ikut lolos jika celah terlalu lebar (1,0 nm), merusak linearitas kalibrasi. Latihan: Mengapa celah 0,7 nm lazim dipakai untuk Pb 283,3 nm? Kunci: Spektrum Pb jarang garis dekat sehingga celah lebar memberi S/N lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Abaikan optik echelle resolusi ultra-tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemilihan parameter slit width. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Efek lebar celah terhadap energi dan linearitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kompromi antara kekuatan cahaya (S/N) dan selektivitas spektral saat mengubah lebar celah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah lebar: foton banyak, derau rendah, tetapi rawan garis pengganggu</li>
    <li>Celah sempit: pemisahan tajam, linearitas baik, tetapi derau lebih tinggi</li>
    <li>Lebar pita spektral SBW = D^-1 × w</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih lebar celah optimum bergantung pada kerapatan spektrum emisi logam target dari lampu HCL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>SBW = w / (f / d). Langkah: ikuti lebar celah baku tabel instrumen sebelum menyesuaikan kondisi khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dispersi linier kebalikan adalah 1,6 nm/mm dan lebar celah 0,5 mm, maka SBW = 0,8 nm. Latihan: Hitung SBW untuk lebar celah 0,125 mm. Kunci: 0,2 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan instrumen standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah melengkungnya kurva kalibrasi. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Tabung fotomultiplier (PMT) dan penguatan elektron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan prinsip efek fotolistrik dan penggandaan elektron berantai pada dinoda PMT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Foton menumbuk fotokatoda melepaskan elektron primer</li>
    <li>Rangkaian 8-12 dinoda memperbesar arus hingga 10^6 kali</li>
    <li>Kepekaan sangat tinggi di daerah UV 190-400 nm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PMT mengubah kilatan cahaya lemah pada panjang gelombang UV jauh menjadi sinyal arus listrik kuat dengan derau termal minimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penguatan G = δ^n (δ hasil sekunder per dinoda, n jumlah dinoda). Langkah: jaga tegangan tinggi PMT agar tidak jenuh oleh cahaya berlebih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PMT dengan 10 dinoda dan rasio pancar sekunder δ = 4 memberi penguatan G = 4^10 ≈ 1,05 × 10^6. Latihan: Hitung penguatan jika δ = 3 dan n = 8. Kunci: 6.561.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detektor array CCD secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Alat pengukur intensitas I_0 dan I_t. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Optik jalur tunggal (single-beam) vs jalur ganda (double-beam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kestabilan koreksi pergeseran intensitas lampu pada kedua konfigurasi optik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Single-beam: seluruh cahaya melewati nyala (cahaya lebih kuat)</li>
    <li>Double-beam: cermin pemisah membagi berkas sampel dan referensi</li>
    <li>Double-beam mengompensasi drift intensitas lampu seketika</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem double-beam sangat berguna pada analisis jangka panjang karena fluktuasi daya lampu langsung dibagi dengan kanal referensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio A = log10(I_ref / I_samp). Langkah: perhatikan bahwa double-beam mengorbankan sekitar 50% energi cahaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila daya lampu turun 5% akibat pemanasan, sistem single-beam mencatat kesalahan absorbansi palsu +0,022, sedangkan double-beam tetap 0,000. Latihan: Hitung kesalahan ΔA pada single-beam jika I_0 turun 10%. Kunci: +0,046.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembandingan arsitektur instrumen komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Penting dalam pengoperasian otomatis multisampel. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Rasio sinyal terhadap derau (S/N) dan batas deteksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas deteksi instrumen (LOD) dari simpangan baku sinyal blanko σ_blank.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>LOD = 3 σ_blank / m (m = kemiringan kurva kalibrasi)</li>
    <li>LOQ = 10 σ_blank / m</li>
    <li>Peningkatan waktu integrasi menurunkan derau ∝ 1/√t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan derau elektronik dan optik merupakan cara langsung mempertajam batas deteksi analisis logam renik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>S/N ∝ √N_integrasi. Langkah: rata-ratakan beberapa pembacaan blanko untuk mengukur σ_blank yang realistis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika σ_blank = 0,0005 dan kemiringan m = 0,050 L/mg, maka LOD = 3(0,0005)/0,050 = 0,030 mg/L. Latihan: Hitung LOQ pada data tersebut. Kunci: 0,100 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi IUPAC standar.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada validasi metode Bab 13. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Interferensi Spektral dan Koreksi Latar Deuterium</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan sumber penyerapan cahaya palsu oleh molekul matriks dan hamburan partikel beserta koreksinya dengan lampu deuterium.</p>

  <details>
  <summary><h3>A. Asal mula absorbansi latar belakang non-spesifik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyerapan pita molekul lebar dan hamburan partikel asap dari absorpsi garis atomik sempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Absorbansi molekul (NaCl, CaOH, PO) berupa pita kontinu lebar</li>
    <li>Hamburan partikel mengikuti hukum Rayleigh ∝ 1/λ⁴</li>
    <li>Paling parah terjadi di wilayah UV di bawah 250 nm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa koreksi latar, setiap penyerapan molekul matriks dijumlahkan ke absorbansi analit sehingga menghasilkan angka kadar palsu yang terlalu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_total = A_atom + A_latar. Langkah: perhatikan bahwa hamburan 1/λ⁴ naik 16 kali lipat ketika λ turun dari 400 nm ke 200 nm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partikel jelaga pada 213,9 nm (Zn) menghamburkan cahaya lebih dari 5 kali lebih kuat dibanding pada 324,8 nm (Cu). Latihan: Mengapa koreksi latar wajib untuk analisis Pb 217 nm? Kunci: Sinyal latar UV sangat besar akibat absorpsi garam dan hamburan.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan prinsip koreksi Bab 8 dan 9.</p>

  <h4>Keterkaitan</h4>
  <p>Masalah utama pada matriks makanan, darah, dan air laut. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Prinsip kerja korektor latar lampu deuterium (D2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan penggunaan sumber kontinu UV untuk mengukur rata-rata absorbansi latar di dalam celah monokromator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lampu HCL mengukur A_atom + A_latar (pita 0,002 nm)</li>
    <li>Lampu D_2 kontinu mengukur hanya A_latar (pita 0,2-1,0 nm)</li>
    <li>Pengurangan elektronik menghasilkan A_atom murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena garis atom hanya menutupi kurang dari 1% lebar pita monokromator, serapan atom terhadap lampu deuterium kontinu dapat diabaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_koreksi = A_HCL - A_D2. Langkah: pastikan posisi berkas HCL dan D_2 tumpang tindih sempurna di dalam nyala atau tungku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila A_HCL = 0,450 dan A_D2 = 0,300, maka absorbansi atom sejati adalah 0,150. Latihan: Jika A_D2 melampaui 0,8, apakah koreksi D_2 masih andal? Kunci: Tidak, rawan kesalahan penyelarasan dan derau tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bekerja efektif di daerah UV (190-350 nm).</p>

  <h4>Keterkaitan</h4>
  <p>Teknik koreksi latar paling populer di AAS ekonomis. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan koreksi D2 pada rentang tampak dan latar terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi ketika koreksi deuterium gagal, misalnya di atas 350 nm atau adanya latar berpita tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Intensitas lampu D_2 merosot tajam di atas 350 nm</li>
    <li>Latar terstruktur (mis. molekul PO pada 213,9 nm) tidak merata</li>
    <li>Kesalahan koreksi berlebih (over-correction) atau kurang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korektor D_2 mengasumsikan absorbansi latar datar di seluruh lebar celah monokromator; jika ada pita molekul tajam atau unsur pengganggu dekat garis analit, D_2 akan meleset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat muncul bila A_latar(λ_analit) ≠ rerata A_latar(SBW). Langkah: periksa garis Fe/Se atau matriks fosfat untuk risiko latar terstruktur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada analisis Se (196,0 nm) dalam matriks tinggi fosfat (darah/tulang), pita PO menyebabkan over-correction sehingga memicu sinyal negatif palsu. Latihan: Korektor apa yang mampu mengatasi latar terstruktur? Kunci: Koreksi latar Zeeman (Bab 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas fisis koreksi lampu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi penggunaan efek Zeeman di Bab 9. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Keselarasan berkas HCL dan D2 di dalam atomisator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur pengecekan tumpang tindih kedua berkas optik guna mencegah kesalahan pengurangan sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan filter optik atau kawat penguji untuk membandingkan lokasi sinar</li>
    <li>Ketidaksejajaran kecil memicu kesalahan parah pada GFAAS</li>
    <li>Penyetelan cermin semi-transparan (beam splitter)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika berkas D_2 melewati area nyala yang sedikit berbeda daripada berkas HCL, absorbansi latar yang diukur tidak lagi mewakili gangguan sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat: ΔA_koreksi = 0 saat sinyal latar murni diinjeksi. Langkah: uji dengan larutan NaCl 1% murni (tanpa analit) untuk memverifikasi sinyal kembali ke nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila larutan NaCl murni memberi sisa sinyal +0,050 meski D_2 aktif, penyelarasan cermin D_2 harus dikalibrasi ulang. Latihan: Apa dampak bila energi lampu HCL dan D_2 tidak seimbang? Kunci: Derau baseline melonjak tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Perawatan rutin instrumen UV.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah wajib sebelum menganalisis sampel kotor. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Interferensi tumpang tindih garis atom langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kasus langka ketika dua unsur berbeda memiliki garis emisi/absorpsi berjarak kurang dari 0,01 nm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: garis Fe pada 213,859 nm dekat Zn 213,856 nm</li>
    <li>Contoh lain: garis Eu pada 324,75 nm dekat Cu 324,75 nm</li>
    <li>Tidak dapat diatasi oleh D_2 maupun monokromator standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika interferensi garis langsung terjadi, satu-satunya solusi adalah memilih panjang gelombang alternatif yang bersih atau memisahkan matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih garis sekunder saat rasio interferen/analit ekstrem. Langkah: selalu rujuk tabel interferensi spektral resmi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis Zn dalam paduan baja berkadar Fe 99% dapat sedikit terganggu di 213,9 nm sehingga perlu pengecekan garis sekunder atau standar bermiripan matriks. Latihan: Mengapa D_2 tidak dapat menghilangkan tumpang tindih garis atom? Kunci: Latarnya berupa garis sempit tepat di λ analit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya terjadi pada pasangan unsur spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menuju koreksi Zeeman. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Koreksi Latar Efek Zeeman dan Smith-Hieftje</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik koreksi latar paling mutakhir yang mampu menghilangkan latar terstruktur hingga absorbansi latar 2,0.</p>

  <details>
  <summary><h3>A. Prinsip efek Zeeman dalam koreksi latar AAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pemecahan tingkat energi atom oleh medan magnet kuat (~0,8-1,0 Tesla) menjadi komponen π dan σ±.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen π sejajar medan tetap di panjang gelombang asal</li>
    <li>Komponen σ± bergeser jauh dari garis resonansi saat B ON</li>
    <li>Memakai lampu HCL tunggal (penyelarasan optik sempurna)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat medan magnet AC dinyalakan pada tungku grafit, atom analit bergeser dari resonansi lampu sehingga hanya latar matriks murni yang diukur tepat di panjang gelombang yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>B_AC biasanya ~0,8 T dengan frekuensi 50/60 Hz. Langkah: pisahkan komponen π memakai polarisator atau geser ke σ±.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena pengukuran latar dan total memakai berkas dari satu lampu yang sama, masalah ketidaksejajaran berkas D_2 hilang sepenuhnya. Latihan: Berapa panjang gelombang jangkauan kerja korektor Zeeman? Kunci: Seluruh rentang (UV hingga tampak/NIR).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada AC Zeeman di tungku grafit.</p>

  <h4>Keterkaitan</h4>
  <p>Standar emas GFAAS modern. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Koreksi latar terstruktur dan kapasitas tinggi Zeeman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan Zeeman dalam menghilangkan latar molekul tajam (mis. PO pada Se) dan A_latar hingga 2,0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur latar tepat pada λ = λ_0 tanpa merata-rata pita lebar</li>
    <li>Mampu mengoreksi absorbansi latar &gt; 1,5</li>
    <li>Efektif pada matriks darah, urin, tulang, dan air laut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena pengukuran latar terjadi tepat di posisi spektrum analit, pita molekul terstruktur seperti PO terhapus bersih tanpa menimbulkan sinyal negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_koreksi = A(B=OFF) - A(B=ON). Langkah: pastikan pergeseran Zeeman Δλ_Z jauh lebih besar dari lebar garis serapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis Se (196,0 nm) dalam urin berkadar fosfat tinggi memberi recovery akurat 98% dengan Zeeman dibanding meleset jauh dengan D_2. Latihan: Mengapa D_2 sering gagal pada A_latar = 1,5 sedangkan Zeeman berhasil? Kunci: Zeeman tidak butuh dua sumber berbeda yang sulit diseimbangkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan performa praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengatasi kendala utama analisis klinis dan biologis. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Fenomena rollover pada kurva kalibrasi Zeeman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan melengkung baliknya kurva kalibrasi ke bawah pada konsentrasi sangat tinggi akibat tumpang tindih sayap garis σ±.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada c sangat tinggi, sayap σ± melebar hingga kembali menyerap sinar B=ON</li>
    <li>A(B=ON) ikut naik sehingga selisih A(OFF)-A(ON) justru turun</li>
    <li>Satu nilai absorbansi dapat sesuai dengan dua konsentrasi berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rollover adalah keunikan korektor Zeeman yang wajib diwaspadai agar sampel pekat tidak salah dibaca sebagai sampel encer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aman: selalu bekerja di bawah 70% absorbansi rollover puncak. Langkah: aktifkan pengawasan bentuk profil puncak atomisasi di perangkat lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila puncak absorbansi Zn mencapai maksimum 1,8 lalu turun di konsentrasi tinggi, sampel yang terbaca 1,2 perlu diencerkan untuk memastikan ia bukan di sisi kanan puncak. Latihan: Apa tanda khas rollover pada bentuk puncak waktu GFAAS? Kunci: Muncul puncak terbelah dua (split peak).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek khusus konsentrasi ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Peringatan penting QA/QC. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Prinsip koreksi Smith-Hieftje (self-reversal lampu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan modulasi arus tinggi sesaat pada HCL agar garis emisi mengalami pembalikan diri untuk mengukur latar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus rendah: garis emisi tajam mengukur A_atom + A_latar</li>
    <li>Arus tinggi (pulsa singkat): garis melebar dan cekung mengukur A_latar</li>
    <li>Tidak membutuhkan magnet berat maupun lampu D_2 tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Smith-Hieftje memakai satu sumber HCL tanpa magnet sehingga jauh lebih ringan dan ekonomis namun memiliki sedikit kehilangan sensitivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas berkurang ~20-40% akibat sisa absorpsi sayap garis saat arus tinggi. Langkah: periksa kompatibilitas umur lampu HCL untuk pulsa arus tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koreksi Smith-Hieftje bekerja baik untuk Pb dan Cu pada matriks sedang hingga di wilayah tampak. Latihan: Bagaimana posisi kedua berkas optik pada Smith-Hieftje? Kunci: Satu lampu sehingga otomatis sejajar sempurna.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif menengah antara D_2 dan Zeeman.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan korektor instrumen. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan korektor latar sesuai jenis matriks sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan praktis memilih antara tanpa korektor, D_2, Smith-Hieftje, atau Zeeman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Air bersih/sederhana di daerah tampak: tanpa korektor atau D_2</li>
    <li>Air minum/limbah UV biasa: D_2 memadai</li>
    <li>Darah, urin, tulang, air laut, fosfat tinggi: wajib Zeeman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih korektor latar yang tepat mengoptimalkan keseimbangan antara akurasi analisis dan biaya operasional laboratorium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan: cek panjang gelombang (UV/Vis) dan kerumitan matriks. Langkah: selalu verifikasi pakai certified reference material (CRM).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis K (766,5 nm) tidak dapat memakai D_2 karena intensitas D_2 habis di daerah merah; bila butuh koreksi gunakan Zeeman atau Smith-Hieftje. Latihan: Korektor apa yang terbaik untuk analisis Pb dalam darah utuh dengan GFAAS? Kunci: Efek Zeeman.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup rangkaian bahasan interferensi spektral.</p>

  <h4>Keterkaitan</h4>
  <p>Beralih ke interferensi kimia dan ionisasi di Bab 10. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Interferensi Kimia dan Ionisasi beserta Penanganannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas gangguan non-spektral yang mengurangi jumlah atom bebas di dalam nyala akibat pembentukan senyawa stabil atau ionisasi berlebih.</p>

  <details>
  <summary><h3>A. Interferensi kimia pembentukan senyawa refraktori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis contoh klasik gangguan fosfat (PO_4³⁻) dan silikat pada analisis kalsium di nyala udara-asetilena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ca²⁺ bereaksi dengan PO_4³⁻ membentuk kalsium pirofosfat tahan panas</li>
    <li>Menurunkan populasi atom bebas Ca dan sinyal absorbansi</li>
    <li>Tidak bisa dikoreksi oleh D_2 maupun Zeeman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari gangguan spektral, interferensi kimia secara fisik menahan analit tetap terikat dalam bentuk padatan atau molekul stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan releasing agent seperti garam Lantanum (La³⁺) atau Stronsium (Sr²⁺). Langkah: gunakan La(NO_3)_3 berlebih 0,1-1%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ion La³⁺ lebih suka mengikat fosfat membentuk LaPO_4 sehingga membebaskan Ca²⁺ untuk teratomisasi sempurna. Latihan: Mengapa korektor Zeeman gagal mengatasi gangguan fosfat pada Ca? Kunci: Karena ini gangguan kimia (bukan cahaya latar palsu).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus gangguan fasa terkondensasi/uap.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci analisis Ca dan Mg dalam susu serta air sadah. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan zat pelindung (protective agent) seperti EDTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara ligan pengkelat membungkus ion logam agar tidak bereaksi dengan anion pengganggu selama pengeringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>EDTA membentuk kompleks larut stabil dengan kation logam</li>
    <li>Mencegah pembentukan oksida/fosfat saat penguapan aerosol</li>
    <li>Mudah terurai bersih menjadi atom logam pada suhu nyala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protective agent menawarkan perlindungan komplementer ketika releasing agent saja kurang memadai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio molar EDTA : analit harus berlebih jauh. Langkah: atur pH larutan agar kelat EDTA terbentuk sempurna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan EDTA 0,5% menjaga kestabilan atomisasi Ca dan Mg pada sampel pupuk kaya fosfat. Latihan: Apa perbedaan fungsi releasing agent dan protective agent? Kunci: Releasing agent mengikat pengganggu; protective agent mengikat analit.</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan luas pada FAAS.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya pilihan mitigasi matriks. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Interferensi ionisasi pada logam alkali dan alkali tanah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi ionisasi α unsur berenergi ionisasi rendah (Na, K, Cs, Ba) dalam nyala panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>M(g) ⇌ M⁺(g) + e⁻ menggeser populasi dari atom netral</li>
    <li>Ion M⁺ tidak menyerap garis resonansi atom netral M⁰</li>
    <li>Paling parah terjadi di nyala N_2O-asetilena (2800°C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi suhu nyala dan semakin rendah energi ionisasi logam, semakin besar fraksi atom yang berubah menjadi ion sehingga meredam sinyal absorpsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Saha mengatur kesetimbangan ionisasi. Langkah: tambahkan ionization suppressor seperti garam CsCl atau KCl (0,1-0,2%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nyala N_2O-asetilena, lebih dari 80% atom barium (Ba) dapat terionisasi bila tanpa penekan ionisasi; penambahan 1000 mg/L K⁺ menggeser balik reaksi ke kiri. Latihan: Unsur mana yang lebih parah terionisasi di nyala panas, K (IE=4,34 eV) atau Zn (IE=9,39 eV)? Kunci: K.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip asas Le Chatelier dalam plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib untuk analisis Ba, Sr, Ca di N_2O-asetilena. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Interferensi fisik akibat perbedaan viskositas matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi galat laju hisap nebulizer yang disebabkan oleh sampel kental (sirup, minyak, larutan garam pekat).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju aspirasi berbanding terbalik dengan viskositas cairan</li>
    <li>Pelarut organik meningkatkan laju alir dan efisiensi kabut</li>
    <li>Diperbaiki lewat pengenceran atau metode adisi standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan viskositas dan tegangan permukaan mengubah jumlah aerosol yang mencapai nyala per detik meskipun konsentrasi logamnya sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: bandingkan kemiringan kurva standar air vs kurva adisi standar sampel. Langkah: bila kemiringan berbeda &gt;10%, wajib gunakan adisi standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel jus buah berkadar gula tinggi memiliki viskositas lebih besar sehingga laju alir turun 15%, menghasilkan pembacaan kadar logam palsu 15% lebih rendah. Latihan: Apa solusi paling sederhana mengatasi matriks sedikit kental? Kunci: Pengenceran memadai atau adisi standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Gangguan transpor mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan teknik kalibrasi Bab 12. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan taksonomi interferensi dan solusinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat kelas gangguan (spektral, kimia, ionisasi, fisik) dalam satu panduan diagnostik cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektral → D_2 / Zeeman / Smith-Hieftje</li>
    <li>Kimia → La³⁺ / EDTA / nyala lebih panas</li>
    <li>Ionisasi → Cs⁺ / K⁺ suppressor; Fisik → adisi standar / pengenceran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali jenis interferensi sebelum bereksperimen menghemat waktu analisis dan menjamin ketepatan data hasil uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnostik: cek dulu apakah sinyal palsu naik (spektral) atau turun (kimia/ionisasi/viskositas). Langkah: lakukan uji spike recovery untuk konfirmasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal Ca turun pada sampel tulang mengarah ke interferensi kimia fosfat sehingga solusinya adalah penambahan LaCl_3. Latihan: Jika sinyal Ba di N_2O-asetilena turun drastis pada sampel murni, gangguan apa yang terjadi? Kunci: Ionisasi (tambahkan K⁺/Cs⁺).</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan cepat meja laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan masuk preparasi sampel. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Preparasi Sampel dan Destruksi Matriks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik mengubah sampel padat atau kompleks (makanan, tanah, air limbah) menjadi larutan jernih bebas pengganggu.</p>

  <details>
  <summary><h3>A. Destruksi basah asam kuat pada pelat pemanas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan proses oksidasi bahan organik menggunakan HNO_3 pekat bersama H_2O_2 atau HCl.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HNO_3 melarutkan hampir seluruh logam berat sebagai nitrat</li>
    <li>H_2O_2 membantu oksidasi lemak dan protein</li>
    <li>Hindari kehilangan unsur volatil akibat penguapan kering</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Destruksi basah memecah molekul organik yang memerangkap ion logam sehingga seluruh logam hadir sebagai ion terlarut bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor pengenceran DF = V_akhir / m_sampel (atau V_akhir / V_awal). Langkah: selalu sertakan blanko reagen yang menjalani pemanasan identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel ikan 0,500 g didestruksi dan diencerkan ke labu ukur 50,0 mL memberi DF = 100 mL/g. Jika terbaca 0,20 mg/L Pb, kadar dalam ikan adalah 20,0 mg/kg. Latihan: Hitung kadar jika terbaca 0,05 mg/L. Kunci: 5,0 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Kelebihan: cepat dan sederhana; kelemahan: risiko kontaminasi dari volume asam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode destruksi microwave yang lebih aman. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Destruksi tertutup menggunakan gelombang mikro</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi, keamanan, dan bebas kehilangan unsur volatil pada sistem vessel tertutup microwave.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tekanan tinggi menaikkan titik didih asam hingga 200-240°C</li>
    <li>Pemecahan matriks lengkap dalam 20-40 menit</li>
    <li>Mencegah kabut asam dan hilangnya Hg, As, Se</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Microwave digestion tertutup adalah metode standar modern karena memangkas konsumsi asam dan mempertahankan seluruh unsur volatil di dalam wadah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: selalu dinginkan vessel hingga suhu kamar sebelum dibuka untuk menghindari ledakan uap. Langkah: timbang tepat 0,2-0,5 g sampel kering.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemulihan merkuri dari sampel ikan melonjak dari 65% (destruksi terbuka) menjadi 98% (microwave tertutup). Latihan: Mengapa massa sampel organik tidak boleh berlebih di vessel tertutup? Kunci: Mencegah tekanan gas CO_2 dan NO_x melebihi batas keselamatan vessel.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar metode EPA 3051A dan 3052.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci analisis akurat unsur toksik pada makanan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Pengabuan kering (dry ashing) dalam tanur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pembakaran sampel padat pada 450-550°C diikuti pelarutan abu dengan asam nitrat encer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sederhana untuk sampel organik bervolume besar</li>
    <li>Tidak cocok untuk unsur volatil (Hg, As, Se, Cd berlebih)</li>
    <li>Risiko adsorpsi logam pada dinding cawan porselen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengabuan kering bebas dari risiko ledakan asam tetapi membutuhkan kontrol ketat suhu agar tidak menguapkan analit target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih cawan kuarsa atau platina untuk meminimalkan kontaminasi silang. Langkah: arangkan sampel perlahan sebelum masuk suhu tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengabuan kering daging pada 550°C efektif untuk Fe, Cu, dan Zn tetapi dapat menghilangkan lebih dari 90% merkuri. Latihan: Mengapa cawan dibiarkan mendingin sebelum abu ditetesi asam? Kunci: Mencegah percikan dan retak cawan.</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk unsur tahan panas.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif ekonomis laboratorium pangan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Kontaminasi blanko dan pencucian peralatan gelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan protokol perendaman asam nitrat 10% dan penggunaan air ultramurni (18,2 MΩ·cm) guna menekan kontaminasi renik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontaminasi Zn, Fe, dan Pb sering berasal dari debu atau tutup botol</li>
    <li>Rendam labu ukur dalam HNO_3 10% minimal semalam</li>
    <li>Gunakan reagen grade Suprapur untuk analisis ppb</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas analisis ppb, debu laboratorium atau pipet yang kurang bersih dapat memberi sinyal lebih besar daripada analit sampel sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal_bersih = Sinyal_sampel - Sinyal_blanko. Langkah: analisis minimal dua blanko metode pada setiap batch sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika blanko metode terbaca 1,5 μg/L Pb padahal target deteksi 1 μg/L, sumber kontaminasi reagen/air wajib diatasi sebelum analisis dilanjutkan. Latihan: Berapa resistivitas baku air ultramurni laboratorium? Kunci: 18,2 MΩ·cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Penting khusus GFAAS dan CVAAS.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian dari jaminan mutu analisis. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan faktor pengenceran dan konversi satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi pembacaan konsentrasi instrumen (mg/L atau μg/L) ke basis massa sampel kering atau basah (mg/kg).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>C_sampel(mg/kg) = [C_baca(mg/L) × V_akhir(L)] / m_sampel(kg)</li>
    <li>Atau praktis: C_baca × V_akhir(mL) / m_sampel(g)</li>
    <li>Sertakan faktor pengenceran tambahan bila sampel diencerkan ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan konversi satuan atau lupa memasukkan faktor pengenceran merupakan penyebab kesalahan pelaporan paling umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 mg/kg = 1 ppm = 1000 μg/kg (ppb). Langkah: pastikan satuan volume dan massa saling membatalkan secara tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1,00 g sampel kering dilarutkan dalam 25,0 mL lalu diencerkan 5× memberi C_baca = 0,40 mg/L. Kadar asli = 0,40 × 25,0 × 5 / 1,00 = 50,0 mg/kg. Latihan: Hitung kadar jika tanpa pengenceran 5× dan C_baca = 0,80 mg/L. Kunci: 20,0 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Kewajiban cek dimensi satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pelaporan hasil akhir Bab 15-16. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Metode Kalibrasi Kuantitatif pada AAS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik mengubah data absorbansi terukur menjadi angka konsentrasi akurat dengan ketidakpastian terkontrol.</p>

  <details>
  <summary><h3>A. Kurva kalibrasi eksternal linear dan batasannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun garis regresi A = m c + b dari 5-6 larutan standar bertingkat yang sesuai rentang kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien determinasi R² ≥ 0,995 atau 0,999</li>
    <li>Rentang linear tipikal hingga A ≈ 0,5-0,8</li>
    <li>Tidak boleh mengekstrapolasi sampel di atas standar tertinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalibrasi eksternal adalah metode paling cepat apabila matriks sampel sederhana dan cocok dengan matriks pelarut standar (mis. air minum).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>c_sampel = (A_sampel - b) / m. Langkah: encerkan sampel jika absorbansi melebihi standar tertinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regresi A = 0,080 c + 0,002. Untuk A_sampel = 0,242, maka c = (0,242 - 0,002)/0,080 = 3,00 mg/L. Latihan: Hitung c bila A = 0,402. Kunci: 5,00 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Rentan kesalahan jika matriks sampel kental atau asin.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi metode adisi standar di subbab B. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Metode adisi standar untuk matriks kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konsentrasi awal sampel C_x dari perpotongan sumbu x negatif ketika seri spike standar ditambahkan langsung ke matriks sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengompensasi interferensi fisik dan kimia multiplikatif</li>
    <li>Plot absorbansi terhadap konsentrasi standar yang ditambahkan</li>
    <li>C_x = b / m (nilai mutlak perpotongan sumbu x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengukur respons standar di dalam matriks sampel asli, kemiringan kurva otomatis mewakili efek gangguan matriks tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A = m (C_x + C_std) ⇒ C_x = b / m. Langkah: pastikan seluruh volume akhir sama (mis. 25 mL) agar faktor pengenceran seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan adisi standar A = 0,050 C_std + 0,150 memberi C_x = 0,150 / 0,050 = 3,00 mg/L (koreksi pengenceran bila ada). Latihan: Hitung C_x jika A = 0,040 C_std + 0,100. Kunci: 2,50 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak dapat memperbaiki interferensi latar aditif (spektral).</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dipakai untuk kecap, air laut, dan limbah pekat. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Koreksi kelengkungan kurva kalibrasi tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sebab non-linearitas Beer-Lambert pada absorbansi tinggi dan penggunaan regresi polinomial kuadratik terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan akibat cahaya nyasar dan lebar garis terbatas</li>
    <li>Regresi kuadratik atau rasional dapat memperluas rentang sedikit</li>
    <li>Pengenceran selalu lebih disarankan daripada pemodelan lengkung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Beer-Lambert adalah hukum batas untuk konsentrasi rendah; kelengkungan di atas A = 0,7 dapat menurunkan ketelitian pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal mendekati datar menaikkan ketidakpastian δc/c secara drastis. Langkah: idealnya pertahankan pembacaan di 0,05 &lt; A &lt; 0,6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kemiringan turun separuh pada A = 1,2, derau 0,002 menimbulkan ralat konsentrasi 2 kali lebih besar. Latihan: Apa langkah paling aman jika sampel memberi A = 1,5? Kunci: Encerkan sampel agar jatuh di tengah kurva linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik baku laboratorium terakreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian angka pelaporan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan larutan blanko dan drift correction</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau kestabilan titik nol dan satu standar tengah (CCV) setiap 10 sampel selama analisis panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blanko kalibrasi mengoreksi kontribusi asam dan air</li>
    <li>Standar cek berkelanjutan (CCV) memastikan drift &lt; ±10%</li>
    <li>Reslope otomatis jika pergeseran melampaui batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu nyala dan aliran gas dapat sedikit berubah setelah puluhan menit sehingga pemeriksaan berkala menjaga integritas data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Drift (%) = [(C_CCV - C_benar) / C_benar] × 100%. Langkah: hentikan dan kalibrasi ulang bila drift melebihi ±10%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Standar cek 1,00 mg/L terbaca 0,88 mg/L menunjukkan drift -12%, sehingga kelompok sampel terakhir wajib diukur ulang. Latihan: Hitung % drift jika terbaca 1,06 mg/L. Kunci: +6% (masih diterima).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian dari protokol QA/QC ISO 17025.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keterulangan hasil. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan ketepatan kalibrasi eksternal vs adisi standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kriteria kapan memilih metode eksternal cepat dan kapan mengorbankan waktu untuk adisi standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksternal: cepat, presisi baik pada matriks encer/sederhana</li>
    <li>Adisi standar: lebih lambat (4 tabung per sampel), bebas bias matriks</li>
    <li>Uji perbandingan kemiringan (slope ratio)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kemiringan antara kedua kurva menentukan secara objektif ada tidaknya interferensi matriks multiplikatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio = m_adisi / m_eksternal. Langkah: jika rasio berada di luar 0,90-1,10, gunakan metode adisi standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila m_eksternal = 0,100 dan m_adisi = 0,078 (rasio 0,78), terjadi supresi matriks sebesar 22% sehingga kalibrasi eksternal pasti bias rendah. Latihan: Jika rasio 0,98, apakah kalibrasi eksternal aman? Kunci: Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pengambilan keputusan metode analisis. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Validasi Metode dan Jaminan Mutu (QA/QC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum parameter uji wajib agar hasil analisis AAS dapat diterima secara hukum dan akreditasi laboratorium.</p>

  <details>
  <summary><h3>A. Uji presisi: keterulangan (repeatability) dan RSD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung simpangan baku relatif (%RSD) dari pengukuran ulang satu sampel seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>%RSD = (s / x̄) × 100%</li>
    <li>Batas terima umum FAAS: &lt; 5%; GFAAS: &lt; 10%</li>
    <li>Memisahkan presisi instrumen dari variasi preparasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Presisi mengukur seberapa dekat hasil pengukuran berulang satu sama lain, meskipun tidak otomatis menjamin akurasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>s = √[Σ(x_i - x̄)² / (n - 1)]. Langkah: lakukan minimal 6-7 ulangan untuk uji validasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 6 hasil ukur Pb memberi rata-rata 2,00 mg/L dan s = 0,04 mg/L, maka %RSD = 2,0%. Latihan: Hitung %RSD bila x̄ = 10,0 μg/L dan s = 0,60 μg/L. Kunci: 6,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter dasar verifikasi metode.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji akurasi di subbab B. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Uji akurasi memakai Certified Reference Material (CRM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan nilai ukur terhadap nilai bersertifikat CRM beserta rentang ketidakpastiannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bias = C_ukur - C_CRM</li>
    <li>%Recovery = (C_ukur / C_CRM) × 100%</li>
    <li>Cek kriteria |C_ukur - C_CRM| ≤ 2 σ_gabungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CRM adalah sampel nyata bersertifikat internasional (mis. NIST) yang menguji ketepatan seluruh rantai dari penimbangan hingga pembacaan AAS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria terima umum: 85-115% untuk kadar renik. Langkah: pilih CRM berjenis matriks mirip (mis. CRM ikan atau air sungai).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CRM air menunjukkan Pb = 25,0 ± 1,0 μg/L; hasil uji memberi 24,2 μg/L (%R = 96,8%, bias -0,8 μg/L). Latihan: Hitung %R jika terbaca 27,5 μg/L. Kunci: 110,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar akreditasi ISO/IEC 17025.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti paling sah keabsahan metode. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Batas deteksi metode (MDL) dan batas kuantifikasi (LOQ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MDL dari simpangan baku 7 replikat sampel berkonsentrasi rendah mendekati batas deteksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MDL = t_(n-1, 0,99) × s (untuk n=7, t = 3,143)</li>
    <li>LOQ praktis ≈ 10 s</li>
    <li>Beda antara LOD instrumen (hanya blanko) dan MDL (seluruh proses)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MDL mencakup seluruh variasi penimbangan, destruksi, dan pengenceran sehingga jauh lebih realistis dibandingkan LOD instrumen murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MDL = 3,143 × s (n = 7). Langkah: jangan laporkan angka di bawah LOQ sebagai nilai pasti tanpa keterangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tujuh ulangan air spike memberi simpangan baku s = 0,80 μg/L ⇒ MDL = 3,143 × 0,80 = 2,51 μg/L. Latihan: Hitung perkiraan LOQ data tersebut. Kunci: 8,00 μg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur baku EPA 40 CFR 136.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metrik kualitas Bab 7. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Estimasi ketidakpastian pengukuran gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kontribusi penimbangan, labu ukur, kemurnian standar, dan presisi regresi ke ketidakpastian diperluas U.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>u_c = √(u_1² + u_2² + ...)</li>
    <li>U = k × u_c (faktor cakupan k = 2 untuk tingkat kepercayaan ~95%)</li>
    <li>Pelaporan hasil baku: C ± U mg/L</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyertakan angka ketidakpastian U memberi informasi batas kepercayaan ilmiah bagi pengambil keputusan regulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>u_rel = √(Σ (u_i/x_i)²). Langkah: identifikasi dua penyumbang ketidakpastian terbesar (biasanya kurva kalibrasi dan destruksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika u_c relatif = 4,0% pada kadar 10,0 mg/L, maka u_c = 0,40 mg/L dan U (k=2) = 0,80 mg/L (lapor: 10,0 ± 0,8 mg/L). Latihan: Hitung U bila u_c = 0,25 μg/L dan k = 2. Kunci: 0,50 μg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan pendekatan GUM.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan laporan laboratorium. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Bagan kendali Shewhart untuk pemantauan harian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun batas peringatan (±2s) dan batas tindakan (±3s) guna mendeteksi penyimpangan sistemis sejak dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis tengah = nilai rata-rata target CCV/CRM</li>
    <li>Keluar ±2s: waspada; keluar ±3s: hentikan analisis</li>
    <li>Mendeteksi tren drift bertahap lampu atau gas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagan kendali menjaga keandalan operasional laboratorium sepanjang tahun tanpa menunggu kegagalan besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>UCL = x̄ + 3s; LCL = x̄ - 3s. Langkah: plot nilai CCV tiap hari secara berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika x̄ = 10,0 μg/L dan s = 0,4 μg/L, batas tindakan atas UCL = 11,2 dan bawah LCL = 8,8 μg/L. Latihan: Apa batas peringatan atas (+2s)? Kunci: 10,8 μg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian penutup QA/QC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas aplikasi nyata Bab 14-16. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Analisis Logam Berat pada Air dan Lingkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penerapan AAS untuk pengujian baku mutu air minum, air permukaan, dan air limbah industri.</p>

  <details>
  <summary><h3>A. Analisis timbal (Pb) dan kadmium (Cd) dalam air minum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur pengujian renik Pb dan Cd guna memeriksa kepatuhan ambang batas kesehatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baku mutu WHO: Pb 10 μg/L, Cd 3 μg/L</li>
    <li>Wajib memakai GFAAS dengan modifier Pd/Mg atau korektor Zeeman</li>
    <li>Pengasaman sampel lapangan dengan HNO_3 hingga pH &lt; 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ambang toksisitas logam berat di air minum berada pada skala μg/L, pengawetan sampel dan pilihan GFAAS menjadi mutlak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan sampel di botol polietilena bebas logam pada pH &lt; 2 agar logam tidak menempel di dinding wadah. Langkah: saring sampel dengan membran 0,45 μm untuk logam terlarut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel air minum memberi luas puncak setara 14,5 μg/L Pb → melebihi batas WHO 10 μg/L sehingga tidak layak konsumsi. Latihan: Teknik apa yang paling tepat untuk Cd 1 μg/L? Kunci: GFAAS dengan modifier Pd/Mg.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai standar APHA/SMEWW.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak pentingnya batas deteksi rendah. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Penentuan kromium (Cr) dan tembaga (Cu) pada air limbah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur konsentrasi logam transisi limbah industri dengan FAAS memakai nyala yang dioptimalkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cu (324,8 nm) mudah diukur di udara-asetilena lean</li>
    <li>Cr (357,9 nm) butuh nyala sedikit rich (reduktif)</li>
    <li>Penyaringan padatan tersuspensi atau destruksi total sesuai regulasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Limbah industri umumnya berkadar mg/L sehingga FAAS menjadi alat cepat dan tangguh untuk pemantauan harian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kadar total = terlarut + partikulat setelah destruksi asam. Langkah: bedakan laporan antara Cr terlarut dan Cr total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel limbah elektroplating diencerkan 20× lalu diukur Cu = 1,50 mg/L ⇒ kadar asli 30,0 mg/L. Latihan: Mengapa Fe pengganggu perlu dicek pada Cr? Kunci: Fe menekan atomisasi Cr di nyala udara-asetilena.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pemantauan baku mutu limbah.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis stoikiometri nyala Bab 3. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Analisis besi (Fe), mangan (Mn), dan seng (Zn) dalam air tanah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kadar mineral logam sekunder penyebab rasa, warna, dan kerak pipa air sumur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fe: 248,3 nm; Mn: 279,5 nm; Zn: 213,9 nm</li>
    <li>Sensitivitas FAAS sangat cocok untuk kisaran 0,1-5 mg/L</li>
    <li>Waspadai kontaminasi debu pada analisis Zn</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan rutin Fe, Mn, dan Zn membantu menentukan kapasitas unit aerasi atau filtrasi instalasi pengolahan air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek interferensi garis jika Fe sangat tinggi terhadap Mn atau Zn. Langkah: selalu ukur blanko botol sampel lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Air tanah terbaca Fe = 1,8 mg/L (melebihi batas estetika 0,3 mg/L) sehingga membutuhkan unit oksidasi-filtrasi. Latihan: Berapa panjang gelombang utama Mn? Kunci: 279,5 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan kualitas air bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas FAAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Analisis arsenik (As) dan merkuri (Hg) pada badan air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan HGAAS dan CVAAS untuk mendeteksi dua racun kronis utama di sungai dan sumur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baku mutu WHO: As 10 μg/L, Hg 6 μg/L</li>
    <li>As wajib melalui pra-reduksi As(V) → As(III)</li>
    <li>Hg wajib melalui oksidasi destruksi sebelum reduksi SnCl_2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keduanya sangat volatil dan toksik sehingga teknik pemisahan fasa gas memberikan jaminan sensitivitas tertinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji spike recovery wajib di setiap batch sungai kaya bahan organik. Langkah: gunakan koreksi latar pada HGAAS jika perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel air sumur diencerkan 2× memberi pembacaan As = 8,2 μg/L ⇒ kadar asli 16,4 μg/L (melampaui batas 10 μg/L). Latihan: Panjang gelombang resonansi utama Hg? Kunci: 253,7 nm.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Krusial bagi kesehatan masyarakat. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Penentuan logam berat dalam ekstrak tanah dan sedimen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan digesti aqua regia (HCl:HNO_3 3:1) guna mengevaluasi pencemaran logam pada sedimen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan sampel kering homogen ayak &lt; 2 mm</li>
    <li>aqua regia mengekstrak logam tersedia lingkungan</li>
    <li>Pengenceran bertahap menyesuaikan matriks tinggi Fe dan Al</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sedimen berfungsi sebagai penyimpan jangka panjang limbah logam berat sehingga profil kadarnya merekam sejarah pencemaran daerah aliran sungai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>C_tanah(mg/kg) = (C_baca × V_mL) / m_kering(g). Langkah: nyatakan selalu atas dasar berat kering (dry weight).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,500 g sedimen kering diekstrak ke 50,0 mL memberi Zn = 1,20 mg/L ⇒ kadar 120 mg/kg. Latihan: Hitung kadar bila massa kering hanya 0,250 g dengan C_baca sama. Kunci: 240 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas digesti HF total silikat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi lingkungan Bab 14. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Analisis Logam dalam Makanan dan Produk Pertanian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan AAS pada uji keamanan pangan (Pb, Cd, Hg, As) dan kecukupan mineral gizi (Fe, Ca, Zn).</p>

  <details>
  <summary><h3>A. Pengujian mineral gizi Ca, Mg, Fe, dan Zn pada susu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kadar kalsium dan mineral esensial dengan menambahkan La³⁺ guna mematahkan gangguan fosfat susu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susu mengandung lemak dan fosfat tinggi pengganggu Ca</li>
    <li>Destruksi microwave atau pengabuan kering sebelum pembacaan FAAS</li>
    <li>Tambahkan LaCl_3 0,5-1% pada seluruh larutan standar dan sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis gizi memerlukan presisi tinggi dan pencegahan interferensi fosfat agar angka label nutrisi akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>100 mL susu ≈ 120 mg Ca. Langkah: encerkan sampel hingga Ca berada dalam rentang 1-5 mg/L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1,00 mL susu didestruksi ke 50,0 mL lalu diencerkan 10× (DF total 500) memberi C_baca = 2,40 mg/L Ca ⇒ 120 mg Ca per 100 mL. Latihan: Mengapa lantanum harus ditambahkan ke standar Ca juga? Kunci: Agar matriks standar setara dengan sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh utama pemanfaatan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk industri pangan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Deteksi cemaran Pb dan Cd pada beras dan sayuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan GFAAS untuk mengontrol batas maksimum cemaran logam berat pangan sesuai standar Codex/BPOM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tipikal Pb/Cd beras ~0,2-0,4 mg/kg</li>
    <li>Sampel dihaluskan homogen lalu didestruksi microwave tertutup</li>
    <li>Modifier Pd/Mg menaikkan suhu pirolisis membuang karbon</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanaman padi mudah mengakumulasi kadmium dari tanah sawah tercemar sehingga uji AAS berkala penting bagi ketahanan pangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung atas basis massa kering atau massa siap konsumsi sesuai aturan. Langkah: sertakan CRM tepung beras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,500 g beras didestruksi ke 25,0 mL memberi pembacaan GFAAS 6,0 μg/L Cd ⇒ 0,30 mg/kg. Latihan: Apakah 0,30 mg/kg lolos jika batas maksimum 0,40 mg/kg? Kunci: Lolos.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi kesehatan pangan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4-5. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan merkuri pada ikan dan hasil laut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan CVAAS untuk memastikan kadar merkuri total ikan predator tidak melebihi batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ikan predator besar rentan bioakumulasi metilmerkuri</li>
    <li>Destruksi asam kuat mengubah metilmerkuri menjadi Hg²⁺ anorganik</li>
    <li>Reduksi SnCl_2 melepaskan uap Hg⁰ di suhu ruang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CVAAS memberikan analisis merkuri cepat dan berbiaya murah bagi laboratorium karantina perikanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas aman umum (mis. 0,5 mg/kg untuk ikan umum, 1,0 mg/kg untuk predator). Langkah: hindari pemanasan terbuka agar Hg tidak menguap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,250 g daging tuna didestruksi ke 50,0 mL lalu diencerkan 10× (DF = 2000 mL/g) memberi C_baca = 0,35 μg/L ⇒ 0,70 mg/kg. Latihan: Hitung kadar jika C_baca = 0,20 μg/L. Kunci: 0,40 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Krusial untuk ekspor perikanan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh nyata nilai tambah CVAAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Analisis arsenik total pada pangan dan teh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur arsenik total dengan HGAAS setelah destruksi lengkap menjadi asam arsenat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HGAAS mengukur total semua spesies As setelah destruksi</li>
    <li>Tidak membedakan As anorganik toksik dari arsenobetaina laut</li>
    <li>Untuk spesiasi diperlukan gabungan HPLC-ICP-MS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami batasan pengukuran total mencegah salah tafsir toksisitas pada produk laut yang kaya arsenik organik tidak beracun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>As total = As anorganik + As organik. Langkah: konfirmasi hasil tinggi pada produk laut dengan metode spesiasi bila tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumput laut dapat mengandung &gt;20 mg/kg As total tetapi sebagian besar berupa arsenosugar kurang toksik. Latihan: Mengapa destruksi sempurna wajib sebelum HGAAS? Kunci: Agar senyawa organoarsenik berubah menjadi ion As anorganik pembentuk AsH_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan batas analitik jujur.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan AAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Penentuan tembaga dan besi dalam minyak goreng</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi matriks viskos hidrokarbon dengan pengenceran pelarut organik (MIBK) atau destruksi total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minyak tidak larut dalam air sehingga tidak bisa langsung disedot FAAS</li>
    <li>Larutkan dalam pelarut organik seperti MIBK atau xylene</li>
    <li>Gunakan standar logam organometalik yang larut minyak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis logam pro-oksidan seperti Cu dan Fe sangat penting karena mempercepat ketengikan minyak nabati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva standar organik agar viskositas dan nyala setimbang. Langkah: kurangi aliran asetilena saat membakar pelarut organik karena pelarut sendiri berfungsi sebagai bahan bakar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keberadaan Fe &gt; 1,5 mg/kg menurunkan umur simpan minyak kelapa sawit secara drastis. Latihan: Mengapa standar air tidak boleh dipakai langsung untuk sampel minyak terlarut MIBK? Kunci: Perbedaan viskositas dan efisiensi nebulisasi sangat besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi industri oleokimia.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi pangan Bab 15. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Klinis, Farmasi, dan Industri Material</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau pemanfaatan AAS di luar air dan makanan, termasuk uji darah, obat, dan paduan logam.</p>

  <details>
  <summary><h3>A. Pemantauan kadar timbal dalam darah (BLL) dengan GFAAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan protokol skrining keracunan Pb pada pekerja dan anak melalui sampel darah utuh bervolume mikroliter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup 100 μL darah diencerkan dengan Triton X-100 dan modifier</li>
    <li>Wajib memakai korektor Zeeman akibat matriks tinggi protein dan garam</li>
    <li>Ambang perhatian medis umumnya di bawah 3,5-5 μg/dL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GFAAS berteknologi Zeeman telah puluhan tahun menjadi tulang punggung deteksi dini paparan timbal di klinik kesehatan kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 μg/dL = 10 μg/L. Langkah: cegah kontaminasi Pb kulit dengan mencuci area tusukan jarum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengenceran 1:10 darah memberi pembacaan GFAAS 4,0 μg/L ⇒ kadar darah asli 40 μg/L (4,0 μg/dL). Latihan: Konversikan 10 μg/dL ke μg/L. Kunci: 100 μg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi toksikologi klinis.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh terbaik manfaat matriks mikro. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Analisis unsur pengotor katalis dalam bahan baku farmasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji sisa logam berat seperti Pd, Pt, Pb, dan Ni pada obat jadi agar sesuai standar USP/ICH Q3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar farmasi membatasi residu katalis logam sangat ketat</li>
    <li>Destruksi microwave menjamin pelarutan matriks eksipien</li>
    <li>Verifikasi spike recovery 80-120% pada konsentrasi ambang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian AAS tetap banyak dipakai untuk kendali mutu elemen tunggal spesifik pada industri farmasi menengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode yang tervalidasi penuh sesuai monografi farmakope. Langkah: periksa spesifikasi batas harian PDE tiap unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika batas sisa Pb dalam tablet 500 mg adalah 0,5 μg/g, total maksimum Pb per tablet hanya 0,25 μg. Latihan: Mengapa GFAAS dipilih untuk uji sisa Pd skala ppb? Kunci: Sensitivitas tinggi pada volume sampel kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan QA farmasi.</p>

  <h4>Keterkaitan</h4>
  <p>Standar kepatuhan industri obat. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Pengujian kadar emas dan perak pada sampel tambang (fire assay + AAS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kombinasi peleburan kuplasi dengan pembacaan FAAS untuk menentukan kadar logam mulia dalam bijih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Logam mulia dilarutkan dengan aqua regia setelah isolasi</li>
    <li>Panjang gelombang Au: 242,8 nm; Ag: 328,1 nm</li>
    <li>Presisi tinggi pada kadar 0,1-100 g/ton</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan keandalan ekstraksi aqua regia dan ketelitian FAAS membuat AAS menjadi metode baku eksplorasi pertambangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 g/ton = 1 mg/kg = 1 ppm. Langkah: hindari pengendapan kembali AgCl dengan menjaga konsentrasi HCl tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel batuan 30,0 g dilebur dan dilarutkan ke 25,0 mL memberi Au = 2,40 mg/L ⇒ kadar bijih = 2,00 g/ton. Latihan: Hitung kadar jika Au terbaca 6,00 mg/L. Kunci: 5,00 g/ton.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi industri pertambangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan ketangguhan FAAS di lapangan. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Analisis pelumas mesin bekas (wear metals)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keausan dini bantalan dan piston dengan memantau lonjakan Fe, Cu, Pb, Cr, dan Al dalam oli bekas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampel oli diencerkan pelarut organik (kerosene/MIBK)</li>
    <li>Lonjakan Fe menandakan aus silinder; Cu/Pb menandakan aus bantalan</li>
    <li>Pemantauan tren rutin mencegah kerusakan fatal mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis oli bekas dengan AAS memungkinkan perawatan prediktif mesin pesawat, kapal, dan alat berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dilakukan terhadap tren kenaikan kadar antar interval jam kerja. Langkah: selalu ukur oli baru sebagai baseline.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kadar Fe melonjak dari 12 mg/kg menjadi 85 mg/kg dalam 200 jam kerja menandakan gesekan abnormal. Latihan: Unsur mana yang lazim mengindikasikan aus bantalan tembaga-timbal? Kunci: Cu dan Pb.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan spektroskopi dengan teknik mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh aplikasi lintas disiplin. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Penentuan unsur utama dalam paduan logam baja dan kuningan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pengenceran bertingkat pada larutan baja/kuningan untuk menguji komposisi Cu, Zn, Mn, dan Ni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan panjang gelombang kurang sensitif agar tidak terlalu encer</li>
    <li>Perhatikan potensi tumpang tindih garis Fe terhadap unsur kelumit</li>
    <li>Pelarutan sempurna menggunakan campuran HCl/HNO_3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau XRD/OES sering dipakai di pabrik baja besar, AAS tetap menjadi acuan kalibrasi basah yang sangat akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kadar (%) = [C_baca(mg/L) × V(L) / m(mg)] × 100%. Langkah: cek akurasi dengan standar paduan logam (NIST steel).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kuningan 0,200 g dilarutkan dalam 1000 mL lalu diencerkan 20× memberi Cu = 6,50 mg/L ⇒ kadar Cu = 65,0%. Latihan: Hitung sisa %Zn bila dianggap kuningan biner murni. Kunci: 35,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan industri metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup ragam aplikasi Bab 14-16. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pemecahan Masalah (Troubleshooting) Operasional AAS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnostik cepat terhadap kendala umum sinyal rendah, derau tinggi, dan melencengnya kalibrasi.</p>

  <details>
  <summary><h3>A. Diagnosis sensitivitas turun atau absorbansi rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri akar masalah mulai dari sumbu lampu, laju nebulizer, rasio gas, hingga posisi slot burner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa penyumbatan kapiler nebulizer dengan kawat pembersih</li>
    <li>Cek sudut penyelarasan bola tumbuk (impact bead)</li>
    <li>Evaluasi kebocoran gas atau umur tabung grafit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan sensitivitas lebih dari 20% dari spesifikasi standar harus segera diatasi sebelum melanjutkan pembacaan sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik: ukur standar Cu 2 mg/L (target A ≈ 0,20-0,25 pada FAAS). Langkah: cek mekanis satu per satu dari sumber ke detektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika energi lampu stabil tetapi A(Cu 2 mg/L) turun ke 0,08, hampir pasti nebulizer tersumbat atau tinggi burner bergeser. Latihan: Apa pemeriksaan pertama jika seluruh unsur mendadak turun sensitivitasnya? Kunci: Sistem nebulisasi/aliran gas/tinggi burner.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan meja teknisi.</p>

  <h4>Keterkaitan</h4>
  <p>Memangkas waktu henti instrumen. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Penanganan derau baseline dan drift sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi sinyal goyang akibat gelembung gas, kerak di celah burner, lampu tua, atau fluktuasi tegangan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bersihkan slot burner dari endapan karbon/garam</li>
    <li>Periksa kelancaran aliran drain (efek gurgling)</li>
    <li>Berikan waktu pemanasan lampu 15-30 menit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derau baseline yang berlebihan langsung memperburuk batas deteksi (LOD) dan keterulangan pengukuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: ukur simpangan baku blanko selama 10 pembacaan berurutan. Langkah: nyalakan stabilisator tegangan (UPS) bila listrik kurang stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terdengar bunyi gelembung di selang pembuangan menyebabkan tekanan ruang semprot berdenyut dan sinyal melompat ±0,02 A. Latihan: Bagaimana cara membersihkan endapan garam membandel di slot burner? Kunci: Matikan nyala, dinginkan, bersihkan lembut dengan pelat logam lunak/sikat tipis.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan kerusakan komponen optik.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci kestabilan analisis panjang. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Mengatasi sinyal negatif palsu dan over-correction</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis penyebab nilai absorbansi turun di bawah nol saat memakai korektor D_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksejajaran berkas HCL dan D_2</li>
    <li>Latar terstruktur melampaui batas toleransi D_2</li>
    <li>Blanko ternyata lebih terkontaminasi daripada sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal negatif merupakan alarm jelas adanya kesalahan koreksi latar atau blanko terkontaminasi yang wajib dihentikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang energi absolut lampu D_2 dan HCL serta nolkan (auto-zero) pada blanko murni. Langkah: uji dengan larutan analit murni tanpa matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel berkadar fosfat tinggi, Se 196 nm menunjukkan A = -0,040 akibat over-correction D_2. Latihan: Jika blanko air terkontaminasi Fe dan sampel sangat murni, apa tanda absorbansinya? Kunci: Bernilai negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan langsung ke Bab 8-9.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pelaporan angka mustahil. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Perawatan tabung grafit dan tanda akhir umur pakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali indikator degradasi tabung grafit melalui pelebaran puncak, naiknya m_0, dan munculnya ekor panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Umur pakai tipikal: 200-500 penembakan (lebih pendek di suhu tinggi)</li>
    <li>Retak mikro menaikkan hambatan listrik dan menurunkan suhu nyata</li>
    <li>Lakukan penggantian tabung sebelum presisi memburuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabung grafit adalah bahan habis pakai utama pada GFAAS yang kinerjanya wajib dipantau lewat grafik m_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti tabung bila nilai m_0 naik &gt; 30% atau %RSD &gt; 10%. Langkah: kondisikan tabung baru dengan siklus pembakaran bertahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabung baru memberi Pb m_0 = 10 pg; setelah 400 tembakan naik ke 16 pg (naik 60%) sehingga tabung wajib diganti. Latihan: Apa dampak matriks asam pekat (&gt;5% HNO_3) terhadap umur tabung? Kunci: Mempercepat korosi dan memperpendek umur tabung.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen biaya operasional lab.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan keandalan jangka panjang. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan kerja nyala api dan gas bertekanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan prosedur darurat, pemeliharaan perangkap drain, dan aturan penyimpanan silinder asetilena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaga silinder asetilena selalu tegak dan jauh dari panas</li>
    <li>Jangan gunakan pipa tembaga murni untuk asetilena (risiko asetilida meledak)</li>
    <li>Selalu periksa penuhnya U-trap drain sebelum menyalakan api</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keselamatan adalah syarat mutlak saat mengoperasikan nyala 2800°C bersama gas mudah terbakar di dalam ruang tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan kerja maksimum asetilena tidak boleh melebihi 15 psi (103 kPa). Langkah: lakukan uji kebocoran sambungan memakai air sabun secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan tabung tembaga pada jalur asetilena dapat membentuk tembaga asetilida yang meledak spontan akibat getaran. Latihan: Apa akibat bila U-trap drain dibiarkan kering? Kunci: Risiko kilas balik nyala (flashback) ke ruang semprot.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur K3 baku AAS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek operasional. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Metode AAS dan Perbandingan Masa Depan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai keputusan analisis AAS serta menegaskan posisi batas cakupannya.</p>

  <details>
  <summary><h3>A. Matriks keputusan pemilihan FAAS, GFAAS, HGAAS, dan CVAAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknik atomisasi paling optimal berdasarkan unsur target, perkiraan kadar, dan volume sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FAAS: cepat, kadar mg/L, volume mL</li>
    <li>GFAAS: ultra-peka μg/L, volume μL</li>
    <li>HGAAS/CVAAS: unsur volatil khusus sub-μg/L</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu teknik AAS tunggal yang terbaik untuk semua kasus; keahlian analis terletak pada kecocokan metode dengan kebutuhan sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: (1) unsur target, (2) ambang regulasi, (3) matriks, (4) volume sampel. Langkah: pilih metode tercepat yang masih memenuhi LOQ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengukur Zn 1,5 mg/L cukup FAAS; mengukur Pb 2 μg/L wajib GFAAS; mengukur Hg 0,2 μg/L terbaik CVAAS. Latihan: Pilih teknik terbaik untuk 20 μL darah anak uji Pb. Kunci: GFAAS Zeeman.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis menyeluruh Bab 3-6.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan ringkas praktisi. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>B. Rangkuman alur kerja lengkap analisis dari sampel ke laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan tahapan sampling, destruksi, kalibrasi, koreksi latar, QA/QC, hingga pelaporan C ± U.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sampling &amp; pengawetan → Destruksi → Pengenceran</li>
    <li>Optimasi instrumen &amp; koreksi latar → Kalibrasi → Uji CRM/Spike</li>
    <li>Perhitungan DF → Pelaporan C ± U</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin menjalankan seluruh mata rantai ini menjamin angka yang dihasilkan sah secara ilmiah dan dapat dipertanggungjawabkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap ralat di satu tahap diteruskan ke tahap berikutnya. Langkah: catat semua data penimbangan, volume, dan faktor pengenceran dalam logbook.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keberhasilan CRM 98% mengonfirmasi bahwa kombinasi destruksi microwave, Pd/Mg, Zeeman, dan kurva kalibrasi bekerja harmonis. Latihan: Mengapa pengujian sampel tidak boleh dilanjutkan jika CCV keluar &gt; ±10%? Kunci: Mengindikasikan drift signifikan yang merusak akurasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Peta jalan audit laboratorium. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>C. Kelebihan dan keterbatasan intrinsik AAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi secara jujur keunggulan biaya dan kesederhanaan AAS dibanding sifatnya yang sekuensial satu unsur per waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: murah, selektif tinggi, tahan matriks kotor</li>
    <li>Keterbatasan: analisis lambat untuk banyak unsur sekaligus</li>
    <li>Rentang linear dinamis relatif sempit (2 orde)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk laboratorium yang menguji 1-5 unsur pada puluhan sampel per hari, AAS sering tetap lebih ekonomis daripada sistem multi-unsur mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan: AAS ~2 orde linear vs teknik plasma multi-unsur ~5-6 orde. Langkah: sesuaikan investasi alat dengan beban kerja laboratorium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kebutuhan rutin hanya Pb, Cd, dan Hg pada makanan, paket AAS+GFAAS+CVAAS jauh lebih hemat biaya gas argon dibanding plasma induksi. Latihan: Sebutkan satu kelemahan utama kecepatan analisis AAS. Kunci: Pengukuran umumnya satu unsur per satu waktu (sekuensial).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi objektif teknologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian posisi AAS. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>D. Perkembangan AAS sumber kontinu resolusi tinggi (HR-CS AAS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal sekilas inovasi lampu xenon busur pendek bersama monokromator resolusi ultra-tinggi tanpa pergantian HCL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu lampu xenon kontinu untuk seluruh unsur (190-900 nm)</li>
    <li>Detektor array CCD resolusi 2 pm memisahkan garis latar</li>
    <li>Dapat melihat spektrum 3D sekitar garis analit secara langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HR-CS AAS memodernisasi teknik klasik dengan kemampuan koreksi latar simultan pikometer dan analisis molekul non-logam (F, Cl, S).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi λ/Δλ &gt; 140.000. Langkah: pahami ia sebagai evolusi teknologi AAS yang tetap memakai dasar hukum Beer-Lambert yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada HR-CS AAS, tumpang tindih garis Fe dan Zn yang tak teratasi D_2 dapat dilihat jelas terpisah pada layar spektrum 3D. Latihan: Apa pengganti puluhan lampu HCL pada HR-CS AAS? Kunci: Satu lampu busur pendek xenon.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan wawasan instrumen mutakhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan relevansi AAS di era modern. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

  <details>
  <summary><h3>E. Penegasan batas cakupan dan kandidat pengembangan buku baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup buku dengan menegaskan bahwa ICP-MS tetap berada di luar cakupan dan membuka jalur ke spektroskopi EPR (Buku 48).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh sasaran AAS (nyala, GFAAS, koreksi latar, air/makanan) tuntas</li>
    <li>ICP-MS tidak dibahas rinci (kandidat buku baru)</li>
    <li>Lanjut ke Spektroskopi EPR di Buku 48</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tuntasnya prinsip AAS untuk analisis unsur, seri spektroskopi berikutnya beralih ke resonansi spin elektron (EPR) untuk studi radikal bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rute lanjut: AAS (Buku 47) → EPR (Buku 48) → Fluoresensi (Buku 49). Langkah: arsipkan tabel panjang gelombang dan QA/QC sebagai bekal analitik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila suatu sampel menuntut deteksi serentak 30 unsur pada kadar ppq-ppt, analisis harus dialihkan ke ICP-MS. Latihan: Apa fokus utama Buku 48 berikutnya? Kunci: Spektroskopi EPR (Electron Spin Resonance) untuk radikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai batas cakupan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup resmi Blueprint Buku 47. Sumber rujukan: Skoog, Holler, &amp; Crouch (2018), Principles of Instrumental Analysis, 7th ed. (ISBN 978-1-305-57721-3).</p>

  </details>

</details>
