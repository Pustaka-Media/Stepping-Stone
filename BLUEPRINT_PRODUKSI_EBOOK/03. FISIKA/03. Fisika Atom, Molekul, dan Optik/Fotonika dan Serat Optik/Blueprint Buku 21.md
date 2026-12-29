<h1>Komponen Fotonik: Detektor, Modulator, dan Penguat Optik</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Detektor foton (PIN, APD, UTC-PD), modulator optik (MZM, EAM, fotonika silikon, AOM, TO), penguat optik (EDFA, Raman, SOA), integrasi sistem koheren, dan keselamatan laser serat.</p>

<p><strong>Rujukan Utama:</strong> Saleh &amp; Teich (2019), Agrawal (2021), Hecht (2017), IEC 60825-1/2, dan OIF 400ZR / Co-Packaging Framework.</p>

<details>
<summary><h2>Bab 1: Peta Komponen Aktif dalam Sistem Fotonika</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peta Komponen Aktif dalam Sistem Fotonika melalui rangkaian materi: Peran detektor, modulator, dan penguat pada tautan optik, Antarmuka elektronik-ke-optik (E/O) dan optik-ke-elektronik (O/E), Persyaratan panjang gelombang pita O, C, dan L-band, Parameter kinerja utama: bandwidth, noise figure, dan dynamic range, Kaitan komponen fotonik aktif dengan hasil Buku 19 dan Buku 20.</p>

  <details>
  <summary><h3>A. Peran detektor, modulator, dan penguat pada tautan optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan fungsi ketiga komponen aktif utama dari pemancar hingga penerima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi ketiga komponen aktif utama dari pemancar hingga penerima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Peran detektor, modulator, dan penguat pada tautan optik</em>.</li><li>Fokus kajian teknis mengenai bab ini memetakan peran komponen aktif.</li><li>Mitigasi kesalahan desain praktis: memasang penguat optik di tempat yang seharusnya memakai kompensator dispersi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemancar menghasilkan cahaya termodulasi lewat modulator eksternal atau modulasi langsung; penguat optik memulihkan daya di tengah jalur tanpa konversi ke listrik; fotodetektor mengubah sinyal optik kembali menjadi arus listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi posisi setiap komponen pada diagram blok tautan; 2. Tentukan domain kerja (optik ke optik atau optik-listrik); 3. Hubungkan target kecepatan dan jarak dengan kelas perangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tautan $400\text{ km}$ memiliki rugi $80\text{ dB}$ dan dibagi $4$ span @ $20\text{ dB}$. Berapa penguat optik sebaris (in-line) yang dibutuhkan? <em>Kunci singkat:</em> $3$ penguat in-line (atau $4$ bila termasuk booster/preamp) masing-masing bergain $20\text{ dB}$. <em>Latihan:</em> Mengapa penguat optik jauh lebih efisien daripada repeater O-E-O pada sistem DWDM?</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini memetakan peran komponen aktif tanpa menguraikan teori pandu gelombang pasif (Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Antarmuka elektronik-ke-optik (E/O) dan optik-ke-elektronik (O/E)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3–4 &amp; Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang penguat optik di tempat yang seharusnya memakai kompensator dispersi.</p>

  </details>

  <details>
  <summary><h3>B. Antarmuka elektronik-ke-optik (E/O) dan optik-ke-elektronik (O/E)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami parameter dasar efisiensi konversi energi antara foton dan elektron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami parameter dasar efisiensi konversi energi antara foton dan elektron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Antarmuka elektronik-ke-optik (E/O) dan optik-ke-elektronik (O/E)</em>.</li><li>Fokus kajian teknis mengenai parameter konversi makro.</li><li>Mitigasi kesalahan desain praktis: menghitung arus foto penerima dengan memakai efisiensi kuantum eksternal langsung tanpa faktor $q/h\nu$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi E/O ditentukan oleh efisiensi kemiringan laser ($\text{W/A}$) atau tegangan setengah gelombang modulator ($V_\pi$); konversi O/E ditentukan oleh responsivitas fotodetektor ($\text{A/W}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya optik per satuan arus listrik untuk pemancar; 2. Hitung arus foto per satuan daya optik untuk penerima; 3. Evaluasi keterbatasan bandwidth RF pada kedua antarmuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotodioda memiliki responsivitas $\mathcal{R} = 0{,}85\text{ A/W}$ dan menerima daya $P = 0{,}20\text{ mW}$. Berapa arus foto $I_p$ yang dihasilkan? <em>Kunci singkat:</em> $I_p = 0{,}85 \times 0{,}20\times 10^{-3} = 170\,\mu\text{A}$. <em>Latihan:</em> Hitung $I_p$ jika daya terima turun menjadi $-20\text{ dBm}$ ($0{,}01\text{ mW}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameter konversi makro tanpa menurunkan probabilitas transisi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peran detektor, modulator, dan penguat pada tautan optik</em> dengan penerapan di <em>Persyaratan panjang gelombang pita O, C, dan L-band</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 17–18 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung arus foto penerima dengan memakai efisiensi kuantum eksternal langsung tanpa faktor $q/h\nu$.</p>

  </details>

  <details>
  <summary><h3>C. Persyaratan panjang gelombang pita O, C, dan L-band</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencocokkan celah pita semikonduktor dan dopan penguat terhadap jendela serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan celah pita semikonduktor dan dopan penguat terhadap jendela serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Persyaratan panjang gelombang pita O, C, dan L-band</em>.</li><li>Fokus kajian teknis mengenai pilihan material terhadap pita komunikasi.</li><li>Mitigasi kesalahan desain praktis: memilih fotodioda silikon murah untuk penerima serat jarak jauh di $1.550\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diode silikon bekerja baik pada $850\text{ nm}$ (celah pita $1{,}12\text{ eV}$), sedangkan jendela telekomunikasi $1.310\text{–}1.550\text{ nm}$ membutuhkan semikonduktor InGaAs ($\sim 0{,}75\text{ eV}$) dan penguat erbium (EDFA).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang gelombang cutoff $\lambda_g = 1.240 / E_g\text{ (eV)}$ dalam $\text{nm}$; 2. Pastikan $\lambda_{operasi} < \lambda_g$ agar foton terserap oleh fotodetektor; 3. Cocokkan jendela penguatan EDFA terhadap kanal DWDM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang gelombang potong maksimum ($\lambda_g$) silikon ($E_g = 1{,}12\text{ eV}$). <em>Kunci singkat:</em> $\lambda_g = 1.240 / 1{,}12 \approx 1.107\text{ nm}$. <em>Latihan:</em> Dapatkah fotodioda silikon mendeteksi cahaya $1.550\text{ nm}$ secara efisien?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan pilihan material terhadap pita komunikasi tanpa membahas penumbuhan epitaksi MOCVD.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Antarmuka elektronik-ke-optik (E/O) dan optik-ke-elektronik (O/E)</em> agar siap dipakai pada analisis <em>Parameter kinerja utama: bandwidth, noise figure, dan dynamic range</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 17–18 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih fotodioda silikon murah untuk penerima serat jarak jauh di $1.550\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>D. Parameter kinerja utama: bandwidth, noise figure, dan dynamic range</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca spesifikasi inti komponen fotonik pada datasheet sistem kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca spesifikasi inti komponen fotonik pada datasheet sistem kecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Parameter kinerja utama: bandwidth, noise figure, dan dynamic range</em>.</li><li>Fokus kajian teknis mengenai metrik tingkat sistem.</li><li>Mitigasi kesalahan desain praktis: hanya memeriksa penguatan (gain) penguat optik tanpa memantau angka noise figure dan daya jenuhnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth $3\text{ dB}$ membatasi laju simbol maksimum; Noise Figure (NF) mengukur penurunan SNR akibat derau internal; dynamic range menentukan rentang daya masukan dari batas sensitivitas hingga saturasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan bandwidth $f_{3dB}$ terhadap laju baud sinyal; 2. Pastikan $NF$ rendah pada tahap penguat/penerima pertama; 3. Cek margin linearitas agar bebas distorsi harmonik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sistem membutuhkan bandwidth $25\text{ GHz}$ dengan tiga tahap seri masing-masing sama, berapa kira-kira bandwidth tiap komponen agar total tetap $\sim 25\text{ GHz}$? <em>Kunci singkat:</em> Tiap komponen perlu $f_{3dB} \approx 25 / \sqrt{2^{1/3}-1} \approx 49\text{ GHz}$. <em>Latihan:</em> Komponen mana dalam rantai penerima yang paling menentukan total noise figure?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik tingkat sistem tanpa membahas derivasi derau kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Persyaratan panjang gelombang pita O, C, dan L-band</em> utuh, parameter di sini diteruskan ke <em>Kaitan komponen fotonik aktif dengan hasil Buku 19 dan Buku 20</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3–4 &amp; Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa penguatan (gain) penguat optik tanpa memantau angka noise figure dan daya jenuhnya.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan komponen fotonik aktif dengan hasil Buku 19 dan Buku 20</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan anggaran daya dan dispersi ke pemilihan perangkat aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan anggaran daya dan dispersi ke pemilihan perangkat aktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Kaitan komponen fotonik aktif dengan hasil Buku 19 dan Buku 20</em>.</li><li>Fokus kajian teknis mengenai keterkaitan antar-buku dalam cabang Fotonika dan Serat Optik.</li><li>Mitigasi kesalahan desain praktis: merancang modul optik terpisah tanpa memeriksa kompatibilitas panjang gelombang dan polarisasi serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat mode serat (Buku 19) menentukan efisiensi kopel ke komponen; atenuasi menentukan gain EDFA; sedangkan dispersi menentukan perlunya modulator eksternal rendah chirp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik nilai rugi span, dispersi total, dan $MFD$ dari analisis serat; 2. Terjemahkan menjadi target daya Tx, sensitivitas Rx, dan gain penguat; 3. Validasi kompatibilitas konektor dan polarisasi (PMF).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan $100\text{ km}$ memiliki rugi $22\text{ dB}$ dan dispersi $1.700\text{ ps/nm}$. Kombinasi tiga komponen aktif mana yang ideal? <em>Kunci singkat:</em> Modulator eksternal MZM/EML (rendah chirp), penguat EDFA ($22\text{ dB}$ gain), dan fotodetektor InGaAs/penerima koheren. <em>Latihan:</em> Mengapa PMF sering dipakai di input modulator MZM $\text{LiNbO}_3$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan keterkaitan antar-buku dalam cabang Fotonika dan Serat Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Parameter kinerja utama: bandwidth, noise figure, dan dynamic range</em> dan mendasari keputusan pada <em>Efek fotoelektrik internal pada sambungan p-n semikonduktor</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3–4 &amp; Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang modul optik terpisah tanpa memeriksa kompatibilitas panjang gelombang dan polarisasi serat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fisika Fotodetektor dan Efisiensi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fisika Fotodetektor dan Efisiensi Kuantum melalui rangkaian materi: Efek fotoelektrik internal pada sambungan p-n semikonduktor, Efisiensi kuantum ($\eta$) dan responsivitas ($\mathcal{R}$), Arus gelap (dark current) dan batas deteksi daya minimum, Waktu transit pembawa muatan dan batas kapasitansi RC, Linearitas, saturasi arus foto, dan Noise Equivalent Power (NEP).</p>

  <details>
  <summary><h3>A. Efek fotoelektrik internal pada sambungan p-n semikonduktor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana foton diserap untuk membangkitkan pasangan elektron-lubang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana foton diserap untuk membangkitkan pasangan elektron-lubang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efek fotoelektrik internal pada sambungan p-n semikonduktor</em>.</li><li>Fokus kajian teknis mengenai mekanisme serapan p-n dasar.</li><li>Mitigasi kesalahan desain praktis: mengoperasikan fotodetektor telekomunikasi berkecepatan tinggi pada bias nol sehingga kapasitansinya terlalu besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foton berenergi $h\nu \ge E_g$ yang masuk ke daerah deplesi membangkitkan pasangan pembawa muatan yang segera dipisahkan medan listrik bias mundur sehingga mengalir sebagai arus foto eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan $E_{foton} > E_g$ material penyerap; 2. Gunakan bias mundur untuk memperlebar daerah deplesi; 3. Hitung koefisien serapan $\alpha(\lambda)$ guna memilih tebal lapisan aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa energi foton cahaya $\lambda = 1.310\text{ nm}$ dalam eV? <em>Kunci singkat:</em> $1.240 / 1.310 \approx 0{,}947\text{ eV}$ (cukup diserap oleh InGaAs dengan $E_g \approx 0{,}75\text{ eV}$). <em>Latihan:</em> Hitung energi foton di $\lambda = 1.550\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas mekanisme serapan p-n dasar tanpa membahas dinamika transit carrier cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kaitan komponen fotonik aktif dengan hasil Buku 19 dan Buku 20</em>, uraian ini membuka jalan menuju <em>Efisiensi kuantum ($\eta$) dan responsivitas ($\mathcal{R}$)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (Semiconductor Photon Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan fotodetektor telekomunikasi berkecepatan tinggi pada bias nol sehingga kapasitansinya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Efisiensi kuantum ($\eta$) dan responsivitas ($\mathcal{R}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rasio konversi foton menjadi elektron dan arus foto per watt optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio konversi foton menjadi elektron dan arus foto per watt optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efisiensi kuantum ($\eta$) dan responsivitas ($\mathcal{R}$)</em>.</li><li>Fokus kajian teknis mengenai hubungan dasar $\eta$ dan $\mathcal{R}$.</li><li>Mitigasi kesalahan desain praktis: mengira responsivitas bernilai tetap di semua panjang gelombang meskipun $\eta$ sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kuantum $\eta$ adalah fraksi foton datang yang menghasilkan pasangan elektron-lubang terukur; responsivitas berhubungan langsung lewat $\mathcal{R} = \eta (q / h\nu) = \eta \lambda(\mu\text{m}) / 1{,}24\text{ A/W}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai $\eta$ dan $\lambda$ dalam $\mu\text{m}$; 2. Hitung $\mathcal{R} = \eta \lambda / 1{,}24$; 3. Kalikan $\mathcal{R}$ dengan daya optik masuk $P$ untuk memperoleh $I_p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotodioda InGaAs memiliki $\eta = 80\%$ pada $\lambda = 1{,}55\,\mu\text{m}$. Hitung responsivitasnya. <em>Kunci singkat:</em> $\mathcal{R} = 0{,}80 \times 1{,}55 / 1{,}24 = 1{,}00\text{ A/W}$. <em>Latihan:</em> Hitung responsivitas di $\lambda = 1{,}31\,\mu\text{m}$ bila $\eta = 80\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hubungan dasar $\eta$ dan $\mathcal{R}$ tanpa membahas lapisan antirefleksi AR.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Efek fotoelektrik internal pada sambungan p-n semikonduktor</em> dengan penerapan di <em>Arus gelap (dark current) dan batas deteksi daya minimum</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (Semiconductor Photon Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira responsivitas bernilai tetap di semua panjang gelombang meskipun $\eta$ sama.</p>

  </details>

  <details>
  <summary><h3>C. Arus gelap (dark current) dan batas deteksi daya minimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi arus bocor termal yang mengalir ketika tidak ada cahaya sama sekali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi arus bocor termal yang mengalir ketika tidak ada cahaya sama sekali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Arus gelap (dark current) dan batas deteksi daya minimum</em>.</li><li>Fokus kajian teknis mengenai arus gelap dasar.</li><li>Mitigasi kesalahan desain praktis: mengabaikan lonjakan arus gelap saat mengoperasikan detektor di dalam rak panas $60^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembawa muatan yang dibangkitkan secara termal di daerah deplesi menghasilkan arus gelap $I_d$ yang membatasi sensitivitas detektor, terutama pada suhu tinggi dan material bercelah pita sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai $I_d$ pada suhu ruang $25^\circ\text{C}$; 2. Ingat bahwa $I_d$ kira-kira berlipat ganda tiap kenaikan suhu $10^\circ\text{C}$; 3. Bandingkan $I_d$ terhadap arus foto sinyal minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotodioda memiliki $I_d = 10\text{ nA}$ pada $25^\circ\text{C}$. Perkirakan $I_d$ jika suhu naik ke $55^\circ\text{C}$ ($+30^\circ\text{C}$). <em>Kunci singkat:</em> $10 \times 2^3 = 80\text{ nA}$. <em>Latihan:</em> Mengapa pendinginan termoelektrik (TEC) kadang dipakai pada detektor inframerah ultra-sensitif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arus gelap dasar tanpa membahas noise figure rangkaian TIA.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efisiensi kuantum ($\eta$) dan responsivitas ($\mathcal{R}$)</em> agar siap dipakai pada analisis <em>Waktu transit pembawa muatan dan batas kapasitansi RC</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (Semiconductor Photon Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan arus gelap saat mengoperasikan detektor di dalam rak panas $60^\circ\text{C}$.</p>

  </details>

  <details>
  <summary><h3>D. Waktu transit pembawa muatan dan batas kapasitansi RC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan ketebalan lapisan aktif antara efisiensi kuantum tinggi dan kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan ketebalan lapisan aktif antara efisiensi kuantum tinggi dan kecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Waktu transit pembawa muatan dan batas kapasitansi RC</em>.</li><li>Fokus kajian teknis mengenai kompromi transit-RC dasar.</li><li>Mitigasi kesalahan desain praktis: memperbesar area aktif detektor demi mudah diselaraskan serat hingga bandwidth jatuh drastis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan deplesi tebal meningkatkan penyerapan ($\eta$) tetapi memperpanjang waktu transit elektron; lapisan tipis cepat tetapi memperbesar kapasitansi sambungan $C_j$ yang membatasi konstanta waktu $RC$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu transit $t_{tr} = W / v_{sat}$; 2. Hitung frekuensi potong RC $f_{RC} = 1 / (2\pi R_L C_j)$; 3. Optimalkan ketebalan $W$ agar kedua batas seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fotodetektor memiliki $C_j = 0{,}2\text{ pF}$ terhubung ke beban $R_L = 50\,\Omega$. Hitung batas bandwidth RC ($f_{3dB}$). <em>Kunci singkat:</em> $1 / (2\pi \times 50 \times 0{,}2\times 10^{-12}) \approx 15{,}9\text{ GHz}$. <em>Latihan:</em> Berapa $f_{3dB}$ bila $C_j$ diturunkan menjadi $0{,}05\text{ pF}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kompromi transit-RC dasar tanpa membahas waveguide photodiode 100G.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Arus gelap (dark current) dan batas deteksi daya minimum</em> utuh, parameter di sini diteruskan ke <em>Linearitas, saturasi arus foto, dan Noise Equivalent Power (NEP)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Optical Receivers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbesar area aktif detektor demi mudah diselaraskan serat hingga bandwidth jatuh drastis.</p>

  </details>

  <details>
  <summary><h3>E. Linearitas, saturasi arus foto, dan Noise Equivalent Power (NEP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan rentang daya kerja akurat antara lantai derau dan batas saturasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rentang daya kerja akurat antara lantai derau dan batas saturasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Linearitas, saturasi arus foto, dan Noise Equivalent Power (NEP)</em>.</li><li>Fokus kajian teknis mengenai metrik NEP dasar.</li><li>Mitigasi kesalahan desain praktis: menggunakan nilai NEP $1\text{ Hz}$ langsung tanpa mengalikannya dengan akar bandwidth penerima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NEP adalah daya optik masukan yang menghasilkan $SNR = 1$ pada bandwidth $1\text{ Hz}$ (satuan $\text{W}/\sqrt{\text{Hz}}$); pada daya sangat tinggi, efek space-charge menekan medan listrik dan menjenuhkan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya derau minimum $P_{min} = NEP \cdot \sqrt{B}$; 2. Pastikan daya kerja sinyal jauh di atas $P_{min}$ untuk target SNR; 3. Pastikan arus puncak di bawah ambang saturasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Detektor memiliki $NEP = 10^{-13}\text{ W}/\sqrt{\text{Hz}}$ pada bandwidth $B = 100\text{ MHz}$. Hitung daya minimum $P_{min}$. <em>Kunci singkat:</em> $10^{-13} \times \sqrt{10^8} = 10^{-9}\text{ W} = 1\text{ nW}$ ($-60\text{ dBm}$). <em>Latihan:</em> Hitung $P_{min}$ bila bandwidth dipersempit menjadi $1\text{ MHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik NEP dasar tanpa membahas analisis Q-factor digital (Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Waktu transit pembawa muatan dan batas kapasitansi RC</em> dan mendasari keputusan pada <em>Struktur fotodioda PIN dan keunggulan lapisan intrinsik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (Semiconductor Photon Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai NEP $1\text{ Hz}$ langsung tanpa mengalikannya dengan akar bandwidth penerima.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Fotodioda PIN, APD, dan Fotodetektor Kecepatan Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fotodioda PIN, APD, dan Fotodetektor Kecepatan Tinggi melalui rangkaian materi: Struktur fotodioda PIN dan keunggulan lapisan intrinsik, Avalanche Photodiode (APD) dan faktor penguatan internal ($M$), Excess noise factor ($F(M)$) dan rasio ionisasi ($k_A$) pada APD, Detektor UTC (Uni-Traveling-Carrier) dan Waveguide Photodiode, Transimpedance Amplifier (TIA) sebagai pasangan wajib fotodetektor.</p>

  <details>
  <summary><h3>A. Struktur fotodioda PIN dan keunggulan lapisan intrinsik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa menyisipkan lapisan intrinsik (i) memperbaiki efisiensi dan kecepatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa menyisipkan lapisan intrinsik (i) memperbaiki efisiensi dan kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Struktur fotodioda PIN dan keunggulan lapisan intrinsik</em>.</li><li>Fokus kajian teknis mengenai struktur PIN dasar.</li><li>Mitigasi kesalahan desain praktis: memilih PIN standar pada tautan panjang tanpa penguat di mana sensitivitas jauh lebih baik dicapai APD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan intrinsik lebar di antara semikonduktor p+ dan n+ menampung hampir seluruh medan listrik bias mundur sehingga lebih banyak foton terserap dengan kapasitansi sambungan yang jauh lebih rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan ketebalan deplesi PIN terhadap p-n biasa; 2. Evaluasi linearitas arus terhadap daya optik masuk; 3. Gunakan PIN untuk tautan jarak pendek-menengah yang hemat biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penyisipan lapisan intrinsik menaikkan ketebalan deplesi dari $0{,}5\,\mu\text{m}$ menjadi $2{,}5\,\mu\text{m}$, bagaimana perubahan kapasitansi sambungan $C_j = \varepsilon A / W$? <em>Kunci singkat:</em> Kapasitansi turun $5$ kali lipat sehingga bandwidth RC naik $5$ kali lipat. <em>Latihan:</em> Apa kelemahan utama PIN dibanding APD pada jarak sangat jauh?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur PIN dasar tanpa membahas desain packaging coaxial TO-can.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Linearitas, saturasi arus foto, dan Noise Equivalent Power (NEP)</em>, uraian ini membuka jalan menuju <em>Avalanche Photodiode (APD) dan faktor penguatan internal ($M$)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (PIN &amp; APD, hlmn. 760–795)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih PIN standar pada tautan panjang tanpa penguat di mana sensitivitas jauh lebih baik dicapai APD.</p>

  </details>

  <details>
  <summary><h3>B. Avalanche Photodiode (APD) dan faktor penguatan internal ($M$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penguatan arus internal akibat ionisasi tumbukan elektron di medan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penguatan arus internal akibat ionisasi tumbukan elektron di medan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Avalanche Photodiode (APD) dan faktor penguatan internal ($M$)</em>.</li><li>Fokus kajian teknis mengenai prinsip penguatan APD.</li><li>Mitigasi kesalahan desain praktis: memasang tegangan bias terlalu tinggi tanpa kendali suhu sehingga APD mengalami breakdown merusak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>APD bekerja dekat tegangan tembus (breakdown) sehingga elektron terakselerasi cukup kuat untuk membebaskan elektron baru (avalanche), menghasilkan faktor penguatan $M$ (umumnya $10\text{–}30$ untuk InGaAs) yang meningkatkan sensitivitas penerima $5\text{–}10\text{ dB}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kendalikan tegangan bias APD sangat stabil terhadap suhu; 2. Hitung responsivitas efektif $\mathcal{R}_{APD} = M \cdot \mathcal{R}$; 3. Perhitungkan faktor derau berlebih (excess noise factor $F(M)$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>APD memiliki $\mathcal{R} = 0{,}8\text{ A/W}$ dan dioperasikan pada penguatan $M = 15$. Berapa arus foto untuk daya masuk $10\,\mu\text{W}$? <em>Kunci singkat:</em> $I_p = 15 \times 0{,}8 \times 10\,\mu\text{W} = 120\,\mu\text{A}$. <em>Latihan:</em> Mengapa menaikkan $M$ setinggi mungkin ($>50$) justru dapat menurunkan SNR?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip penguatan APD tanpa membahas kompensasi bias termal otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Struktur fotodioda PIN dan keunggulan lapisan intrinsik</em> dengan penerapan di <em>Excess noise factor ($F(M)$) dan rasio ionisasi ($k_A$) pada APD</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Photodetectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tegangan bias terlalu tinggi tanpa kendali suhu sehingga APD mengalami breakdown merusak.</p>

  </details>

  <details>
  <summary><h3>C. Excess noise factor ($F(M)$) dan rasio ionisasi ($k_A$) pada APD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa silikon unggul secara derau dibanding InGaAs pada operasi APD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa silikon unggul secara derau dibanding InGaAs pada operasi APD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Excess noise factor ($F(M)$) dan rasio ionisasi ($k_A$) pada APD</em>.</li><li>Fokus kajian teknis mengenai model McIntyre dasar.</li><li>Mitigasi kesalahan desain praktis: mengasumsikan penguatan internal $M$ bebas derau sama sekali seperti pengali matematis ideal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat acak proses avalanche memunculkan derau tambahan $F(M) = k_A M + (1 - k_A)(2 - 1/M)$; silikon memiliki rasio ionisasi kecil ($k_A \approx 0{,}02$), sedangkan InGaAs lebih besar ($k_A \approx 0{,}5\text{–}0{,}7$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek nilai $k_A$ material semikonduktor; 2. Hitung $F(M)$ pada target $M$; 3. Pilih $M$ optimal di mana penguatan mengalahkan kenaikan derau termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $M = 10$, bandingkan $F(M)$ antara silikon ($k_A = 0{,}02$) dan InGaAs ($k_A = 0{,}5$). <em>Kunci singkat:</em> Silikon: $0{,}2 + 0{,}98(1{,}9) \approx 2{,}06$; InGaAs: $5{,}0 + 0{,}5(1{,}9) = 5{,}95$. <em>Latihan:</em> Apa dampak $F(M)$ lebih besar pada sensitivitas penerima?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model McIntyre dasar tanpa menurunkan distribusi statistik avalanche.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Avalanche Photodiode (APD) dan faktor penguatan internal ($M$)</em> agar siap dipakai pada analisis <em>Detektor UTC (Uni-Traveling-Carrier) dan Waveguide Photodiode</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Photodetectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penguatan internal $M$ bebas derau sama sekali seperti pengali matematis ideal.</p>

  </details>

  <details>
  <summary><h3>D. Detektor UTC (Uni-Traveling-Carrier) dan Waveguide Photodiode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal arsitektur detektor bandwidth $>40\text{–}100\text{ GHz}$ modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal arsitektur detektor bandwidth $>40\text{–}100\text{ GHz}$ modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Detektor UTC (Uni-Traveling-Carrier) dan Waveguide Photodiode</em>.</li><li>Fokus kajian teknis mengenai subbab ini memperkenalkan detektor ultra-cepat.</li><li>Mitigasi kesalahan desain praktis: memilih fotodioda permukaan biasa area besar untuk modul penerima $100\text{ Gbaud}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada fotodioda UTC, hanya elektron (yang berkecepatan tinggi) yang melintasi zona deplesi, bukan lubang lambat; waveguide photodiode memisahkan arah serapan cahaya (memanjang) dari arah kumpul arus (tipis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah datang cahaya (surface-illuminated vs edge/waveguide); 2. Evaluasi daya jenuh tinggi dan bandwidth $>50\text{ GHz}$; 3. Pilih untuk sistem 100G–400G koheren.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fotodioda memiliki lapisan transit setebal $W = 0{,}5\,\mu\text{m}$. Jika kecepatan saturasi elektron $v_e = 1{,}0\times 10^5\text{ m/s}$ dan lubang $v_h = 0{,}4\times 10^5\text{ m/s}$, hitung estimasi frekuensi transit ($f_{tr} \approx 0{,}44\,v/W$) masing-masing. <em>Kunci singkat:</em> Elektron menghasilkan $f_{tr,e} \approx 88\text{ GHz}$, sedangkan lubang hanya $f_{tr,h} \approx 35{,}2\text{ GHz}$; itulah sebabnya UTC-PD yang hanya memakai elektron melampaui bandwidth PIN biasa. <em>Latihan:</em> Hitung $f_{tr,e}$ bila ketebalan lapisan transit diperkecil menjadi $W = 0{,}25\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan detektor ultra-cepat tanpa membahas proses fabrikasi mesa sub-mikron.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Excess noise factor ($F(M)$) dan rasio ionisasi ($k_A$) pada APD</em> utuh, parameter di sini diteruskan ke <em>Transimpedance Amplifier (TIA) sebagai pasangan wajib fotodetektor</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 (PIN &amp; APD, hlmn. 760–795)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih fotodioda permukaan biasa area besar untuk modul penerima $100\text{ Gbaud}$.</p>

  </details>

  <details>
  <summary><h3>E. Transimpedance Amplifier (TIA) sebagai pasangan wajib fotodetektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkonversi arus foto lemah menjadi tegangan sinyal bersih berbandwidth lebar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkonversi arus foto lemah menjadi tegangan sinyal bersih berbandwidth lebar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Transimpedance Amplifier (TIA) sebagai pasangan wajib fotodetektor</em>.</li><li>Fokus kajian teknis mengenai fungsi blok TIA.</li><li>Mitigasi kesalahan desain praktis: menghubungkan fotodioda langsung ke resistor beban besar $10\text{ k}\Omega$ pada kecepatan gigabit sehingga sinyal terintegrasi rusak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian TIA mengubah arus foto $I_p$ menjadi tegangan keluaran $V_{out} = -I_p R_f$ dengan impedansi masukan rendah sehingga konstanta waktu RC di simpul fotodioda tetap kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai penguatan transimpedansi $R_f$ (satuan $\Omega$ atau $\text{dB}\Omega$); 2. Hitung tegangan keluaran $V_{out} = I_p \cdot R_f$; 3. Evaluasi kompromi antara derau termal $R_f$ besar dan bandwidth.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arus foto $I_p = 50\,\mu\text{A}$ masuk ke TIA dengan $R_f = 2\text{ k}\Omega$. Berapa tegangan keluaran $V_{out}$? <em>Kunci singkat:</em> $50 \times 10^{-6} \times 2.000 = 0{,}10\text{ V}$ ($100\text{ mV}$). <em>Latihan:</em> Berapa $V_{out}$ bila $I_p$ naik menjadi $500\,\mu\text{A}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi blok TIA tanpa membahas stabilitas fasa loop penguat operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Detektor UTC (Uni-Traveling-Carrier) dan Waveguide Photodiode</em> dan mendasari keputusan pada <em>Derau shot (kuantum) dan derau termal (Johnson-Nyquist) penerima</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Photodetectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan fotodioda langsung ke resistor beban besar $10\text{ k}\Omega$ pada kecepatan gigabit sehingga sinyal terintegrasi rusak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Derau Penerima Optik, SNR, BER, dan Sensitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Derau Penerima Optik, SNR, BER, dan Sensitivitas melalui rangkaian materi: Derau shot (kuantum) dan derau termal (Johnson-Nyquist) penerima, Signal-to-Noise Ratio (SNR) dan batas kuantum ideal, Faktor $Q$ dan hubungannya dengan Bit Error Rate (BER), Perbandingan sensitivitas penerima PIN vs APD pada laju 10G, Pengaruh Forward Error Correction (FEC) terhadap penguatan koding.</p>

  <details>
  <summary><h3>A. Derau shot (kuantum) dan derau termal (Johnson-Nyquist) penerima</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan batas derau sinyal cahaya dari derau elektronik rangkaian beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas derau sinyal cahaya dari derau elektronik rangkaian beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Derau shot (kuantum) dan derau termal (Johnson-Nyquist) penerima</em>.</li><li>Fokus kajian teknis mengenai dua sumber derau penerima fundamental.</li><li>Mitigasi kesalahan desain praktis: mengabaikan derau termal TIA ketika menghitung sensitivitas penerima PIN kecepatan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi arus derau shot adalah $\sigma_s^2 = 2 q (I_p + I_d) B$, sedangkan derau termal resistor beban adalah $\sigma_T^2 = (4 k_B T / R_L) F_n B$; pada penerima PIN biasa, derau termal umumnya jauh mendominasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\sigma_s^2$ untuk daya masuk dan bandwidth $B$; 2. Hitung $\sigma_T^2$ pada suhu $300\text{ K}$; 3. Bandingkan mana yang paling besar membatasi SNR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resistor beban $R_L = 50\,\Omega$ pada $T = 300\text{ K}$ ($4k_B T \approx 1{,}66 \times 10^{-20}\text{ J}$) dan $B = 10\text{ GHz}$. Hitung $\sigma_T$ (arus derau termal RMS, $F_n = 1$). <em>Kunci singkat:</em> $\sigma_T^2 = 3{,}31 \times 10^{-12}\text{ A}^2 \Rightarrow \sigma_T \approx 1{,}82\,\mu\text{A}$. <em>Latihan:</em> Berapa $\sigma_T$ bila $R_L$ dinaikkan ke $500\,\Omega$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dua sumber derau penerima fundamental tanpa membahas derau ASE EDFA (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Transimpedance Amplifier (TIA) sebagai pasangan wajib fotodetektor</em>, uraian ini membuka jalan menuju <em>Signal-to-Noise Ratio (SNR) dan batas kuantum ideal</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Receiver Sensitivity)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan derau termal TIA ketika menghitung sensitivitas penerima PIN kecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Signal-to-Noise Ratio (SNR) dan batas kuantum ideal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung SNR listrik penerima dan batas minimum foton per bit ideal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung SNR listrik penerima dan batas minimum foton per bit ideal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Signal-to-Noise Ratio (SNR) dan batas kuantum ideal</em>.</li><li>Fokus kajian teknis mengenai sNR biner OOK.</li><li>Mitigasi kesalahan desain praktis: menghitung $SNR_{dB}$ dengan $10\log_{10}(I_p / \sigma)$ alih-alih $20\log_{10}(I_p / \sigma)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SNR listrik dihitung dari rasio daya sinyal terhadap total derau: $SNR = I_p^2 / (\sigma_s^2 + \sigma_T^2)$; pada batas shot-noise ideal tanpa derau termal, deteksi biner memerlukan minimal sekitar $10$ foton/bit untuk $BER = 10^{-9}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung arus sinyal $I_p = \mathcal{R} P$; 2. Jumlahkan seluruh variansi derau ($\sigma_s^2 + \sigma_T^2$); 3. Ubah ke desibel $SNR_{dB} = 10\log_{10}(SNR)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arus sinyal $I_p = 50\,\mu\text{A}$ dan total derau RMS $\sigma = 5\,\mu\text{A}$. Hitung SNR linier dan dB. <em>Kunci singkat:</em> $SNR = (50/5)^2 = 100$ ($20\text{ dB}$). <em>Latihan:</em> Berapa dB SNR bila arus sinyal naik menjadi $100\,\mu\text{A}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas SNR biner OOK tanpa membahas teori kapasitas Shannon kanal koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Derau shot (kuantum) dan derau termal (Johnson-Nyquist) penerima</em> dengan penerapan di <em>Faktor $Q$ dan hubungannya dengan Bit Error Rate (BER)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Receiver Sensitivity)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $SNR_{dB}$ dengan $10\log_{10}(I_p / \sigma)$ alih-alih $20\log_{10}(I_p / \sigma)$.</p>

  </details>

  <details>
  <summary><h3>C. Faktor $Q$ dan hubungannya dengan Bit Error Rate (BER)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkonversi kualitas pembukaan diagram mata menjadi tingkat kesalahan bit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkonversi kualitas pembukaan diagram mata menjadi tingkat kesalahan bit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Faktor $Q$ dan hubungannya dengan Bit Error Rate (BER)</em>.</li><li>Fokus kajian teknis mengenai estimasi BER analitis NRZ.</li><li>Mitigasi kesalahan desain praktis: menyamakan batas BER pra-FEC sistem modern ($10^{-2}$–$10^{-3}$) dengan batas klasik $10^{-12}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada derau Gaussian biner, $Q = (I_1 - I_0) / (\sigma_1 + \sigma_0)$ dan $BER \approx (1 / (Q\sqrt{2\pi})) e^{-Q^2/2}$; nilai acuan klasik $Q = 6$ menghasilkan $BER \approx 10^{-9}$ dan $Q = 7$ memberi $BER \approx 10^{-12}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata dan simpangan baku level bit '1' dan bit '0'; 2. Hitung faktor $Q$; 3. Evaluasi BER (atau bandingkan terhadap ambang FEC $BER \approx 10^{-3}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $I_1 = 120\,\mu\text{A}$, $I_0 = 0$, dan $\sigma_1 = \sigma_0 = 10\,\mu\text{A}$, hitung faktor $Q$ dan perkiraan BER. <em>Kunci singkat:</em> $Q = 120 / 20 = 6{,}0 \Rightarrow BER \approx 10^{-9}$. <em>Latihan:</em> Berapa $Q$ jika derau meningkat menjadi $12\,\mu\text{A}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas estimasi BER analitis NRZ tanpa membahas kurva koreksi FEC RS/LDPC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Signal-to-Noise Ratio (SNR) dan batas kuantum ideal</em> agar siap dipakai pada analisis <em>Perbandingan sensitivitas penerima PIN vs APD pada laju 10G</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Receiver Sensitivity)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas BER pra-FEC sistem modern ($10^{-2}$–$10^{-3}$) dengan batas klasik $10^{-12}$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan sensitivitas penerima PIN vs APD pada laju 10G</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi keuntungan jarak tautan dari pemakaian fotodioda APD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keuntungan jarak tautan dari pemakaian fotodioda APD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perbandingan sensitivitas penerima PIN vs APD pada laju 10G</em>.</li><li>Fokus kajian teknis mengenai perbandingan sensitivitas 10G praktis.</li><li>Mitigasi kesalahan desain praktis: membandingkan sensitivitas dua modul yang diukur pada nilai BER berbeda (misal $10^{-3}$ vs $10^{-12}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kecepatan $10\text{ Gbps}$, penerima PIN standar memiliki sensitivitas sekitar $-18\text{ hingga }-14\text{ dBm}$, sedangkan APD mencapai $-24\text{ hingga }-26\text{ dBm}$ (tambahan anggaran $6\text{–}10\text{ dB}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca sensitivitas penerima pada target BER tertentu; 2. Hitung selisih dB antara APD dan PIN; 3. Bagi selisih dB dengan atenuasi serat untuk mengetahui tambahan jarak tempuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan sensitivitas sebesar $8\text{ dB}$ dari APD digunakan pada serat $0{,}20\text{ dB/km}$ di $1.550\text{ nm}$. Berapa kilometer tambahan jarak yang diperoleh? <em>Kunci singkat:</em> $8 / 0{,}20 = 40\text{ km}$. <em>Latihan:</em> Apakah harga APD lebih masuk akal dibanding memasang EDFA tambahan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan sensitivitas 10G praktis tanpa membahas pre-amplified EDFA receiver.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Faktor $Q$ dan hubungannya dengan Bit Error Rate (BER)</em> utuh, parameter di sini diteruskan ke <em>Pengaruh Forward Error Correction (FEC) terhadap penguatan koding</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Receiver Sensitivity)</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan sensitivitas dua modul yang diukur pada nilai BER berbeda (misal $10^{-3}$ vs $10^{-12}$).</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Forward Error Correction (FEC) terhadap penguatan koding</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana bit paritas digital menurunkan batas daya terima yang diperlukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana bit paritas digital menurunkan batas daya terima yang diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengaruh Forward Error Correction (FEC) terhadap penguatan koding</em>.</li><li>Fokus kajian teknis mengenai subbab ini mengenalkan manfaat FEC di tingkat sistem.</li><li>Mitigasi kesalahan desain praktis: lupa mengaktifkan FEC pada tautan jarak jauh batas kritis sehingga BER pra-FEC memicu putus paket.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menambahkan overhead $7\text{–}20\%$ bit koreksi kesalahan, penerima dapat bekerja pada BER pra-FEC $10^{-3}$ lalu membersihkannya menjadi $<10^{-15}$ pasca-FEC (memberi coding gain $5\text{–}11\text{ dB}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah transceiver mendukung FEC (RS-FEC atau Soft-Decision FEC); 2. Kurangi kebutuhan daya terima sebesar coding gain; 3. Hitung tambahan overhead laju simbol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah tautan memerlukan $100\text{ Gbps}$ data pengguna dan memakai SD-FEC ber-overhead $20\%$, berapa total laju bit garis (line rate)? <em>Kunci singkat:</em> $100 \times 1{,}20 = 120\text{ Gbps}$. <em>Latihan:</em> Mengapa coding gain $6\text{ dB}$ jauh lebih murah daripada menaikkan daya laser $4\times$ lipat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan manfaat FEC di tingkat sistem tanpa membahas teori aljabar kode Reed-Solomon.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan sensitivitas penerima PIN vs APD pada laju 10G</em> dan mendasari keputusan pada <em>Modulasi langsung (Direct Modulation) vs modulasi eksternal</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 (Receiver Sensitivity)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengaktifkan FEC pada tautan jarak jauh batas kritis sehingga BER pra-FEC memicu putus paket.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip Modulasi Cahaya dan Efek Elektro-Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Prinsip Modulasi Cahaya dan Efek Elektro-Optik melalui rangkaian materi: Modulasi langsung (Direct Modulation) vs modulasi eksternal, Efek elektro-optik linier (Pockels) pada kristal $\text{LiNbO}_3$, Efek elektro-absorpsi (Franz-Keldysh dan QCSE) pada EAM, Extinction Ratio (ER) dan pengaruhnya terhadap penalti daya, Efek plasma-dispersi pada modulator fotonika silikon.</p>

  <details>
  <summary><h3>A. Modulasi langsung (Direct Modulation) vs modulasi eksternal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kesederhanaan modulasi arus laser terhadap kebersihan spektrum eksternal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kesederhanaan modulasi arus laser terhadap kebersihan spektrum eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Modulasi langsung (Direct Modulation) vs modulasi eksternal</em>.</li><li>Fokus kajian teknis mengenai pemilihan skema modulasi.</li><li>Mitigasi kesalahan desain praktis: memakai laser modulasi langsung untuk tautan DWDM $80\text{ km}$ tanpa mempertimbangkan chirp.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi langsung menyalakan-mematikan arus injeksi laser (murah, kompak, tetapi menghasilkan chirp tinggi); modulasi eksternal membiarkan laser CW menyala stabil lalu memotong cahayanya di modulator luar (rendah chirp, laju sangat tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jarak tautan dan laju bit target; 2. Gunakan DML untuk $<10\text{ km}$ berbiaya rendah; 3. Gunakan modulator eksternal (MZM atau EAM) untuk jarak jauh dan format modulasi kompleks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser DFB dimodulasi langsung sehingga memiliki chirp adiabatik $\Delta\lambda_{chirp} = 0{,}15\text{ nm}$ pada serat $D = 17\text{ ps/(nm}\cdot\text{km)}$ sepanjang $80\text{ km}$. Hitung pelebaran pulsa $\Delta\tau = |D|\cdot L\cdot \Delta\lambda_{chirp}$ dibanding modulator eksternal ($\Delta\lambda \approx 0{,}01\text{ nm}$). <em>Kunci singkat:</em> Modulasi langsung menghasilkan $\Delta\tau = 17 \times 80 \times 0{,}15 = 204\text{ ps}$ (merusak bit $10\text{ Gbps}$ dengan slot $100\text{ ps}$), sedangkan modulator eksternal hanya $13{,}6\text{ ps}$. <em>Latihan:</em> Hitung batas jarak maksimum modulasi langsung bila batas pelebaran pulsa ditetapkan $50\text{ ps}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan skema modulasi tanpa membahas rangkaian driver RF bias-T.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh Forward Error Correction (FEC) terhadap penguatan koding</em>, uraian ini membuka jalan menuju <em>Efek elektro-optik linier (Pockels) pada kristal $\text{LiNbO}_3$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3 &amp; Bab 5 (External Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai laser modulasi langsung untuk tautan DWDM $80\text{ km}$ tanpa mempertimbangkan chirp.</p>

  </details>

  <details>
  <summary><h3>B. Efek elektro-optik linier (Pockels) pada kristal $\text{LiNbO}_3$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan indeks bias kristal akibat medan listrik luar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan indeks bias kristal akibat medan listrik luar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efek elektro-optik linier (Pockels) pada kristal $\text{LiNbO}_3$</em>.</li><li>Fokus kajian teknis mengenai efek Pockels dasar.</li><li>Mitigasi kesalahan desain praktis: menyuntikkan polarisasi acak ke modulator $\text{LiNbO}_3$ sehingga efisiensi modulasi turun drastis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kristal tak simetris pusat seperti litium niobat ($\text{LiNbO}_3$), medan listrik $E$ menggeser indeks bias secara linier: $\Delta n = -\frac{1}{2} n^3 r_{33} E$, memungkinkan kecepatan modulasi puluhan gigahertz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sumbu optik kristal dan orientasi polarisasi input; 2. Hitung tegangan yang diperlukan untuk pergeseran fase $\pi$ ($V_\pi$); 3. Pastikan elektroda travelling-wave menyamai kecepatan gelombang optik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modulator fase $\text{LiNbO}_3$ memiliki $V_\pi = 4{,}0\text{ V}$. Berapa tegangan yang diperlukan untuk menghasilkan pergeseran fase $\pi/2$? <em>Kunci singkat:</em> $V_\pi / 2 = 2{,}0\text{ V}$. <em>Latihan:</em> Mengapa desain elektroda panjang menurunkan nilai $V_\pi$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek Pockels dasar tanpa menurunkan tensor elektro-optik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Modulasi langsung (Direct Modulation) vs modulasi eksternal</em> dengan penerapan di <em>Efek elektro-absorpsi (Franz-Keldysh dan QCSE) pada EAM</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Electro-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan polarisasi acak ke modulator $\text{LiNbO}_3$ sehingga efisiensi modulasi turun drastis.</p>

  </details>

  <details>
  <summary><h3>C. Efek elektro-absorpsi (Franz-Keldysh dan QCSE) pada EAM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami prinsip kerja Electro-Absorption Modulator (EAM) yang mudah terintegrasi dengan laser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip kerja Electro-Absorption Modulator (EAM) yang mudah terintegrasi dengan laser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efek elektro-absorpsi (Franz-Keldysh dan QCSE) pada EAM</em>.</li><li>Fokus kajian teknis mengenai prinsip EAM.</li><li>Mitigasi kesalahan desain praktis: menggunakan EAM di luar jendela panjang gelombang optimalnya sehingga rasio extinction jatuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EAM mengubah tegangan bias mundur untuk menggeser tepi serapan pita semikonduktor Quantum Well, menyerap atau meneruskan cahaya laser sehingga dapat dibuat dalam satu cip kompak (EML).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan ukuran EAM (puluhan mikrometer) terhadap MZM (sentimeter); 2. Evaluasi rentang panjang gelombang kerja yang relatif sempit; 3. Cek extinction ratio dan sedikit chirp sisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah EAM dalam modul EML memerlukan ayunan tegangan puncak-ke-puncak $V_{pp} = 2{,}0\text{ V}$ untuk mencapai rasio ekstingsi $ER = 12\text{ dB}$, sedangkan MZM $\text{LiNbO}_3$ memiliki $V_\pi = 5{,}0\text{ V}$. Bandingkan daya penggerak RF ($P_{RF} = V_{rms}^2 / R$) pada beban $R = 50\,\Omega$ ($V_{rms} = V_{pp}/(2\sqrt{2})$). <em>Kunci singkat:</em> EAM hanya membutuhkan $P_{RF} = 10\text{ mW}$ ($+10\text{ dBm}$), jauh lebih hemat daripada MZM sebesar $62{,}5\text{ mW}$ ($+18\text{ dBm}$) atau hemat $8\text{ dB}$ ($84\%$). <em>Latihan:</em> Hitung daya RF yang dibutuhkan jika tegangan EAM diturunkan menjadi $V_{pp} = 1{,}5\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip EAM tanpa menguraikan fisika exciton sumur kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efek elektro-optik linier (Pockels) pada kristal $\text{LiNbO}_3$</em> agar siap dipakai pada analisis <em>Extinction Ratio (ER) dan pengaruhnya terhadap penalti daya</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Electro-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan EAM di luar jendela panjang gelombang optimalnya sehingga rasio extinction jatuh.</p>

  </details>

  <details>
  <summary><h3>D. Extinction Ratio (ER) dan pengaruhnya terhadap penalti daya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rasio kontras antara level daya bit '1' dan bit '0'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kontras antara level daya bit '1' dan bit '0'.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Extinction Ratio (ER) dan pengaruhnya terhadap penalti daya</em>.</li><li>Fokus kajian teknis mengenai definisi ER.</li><li>Mitigasi kesalahan desain praktis: membiarkan bias DC modulator bergeser akibat suhu sehingga extinction ratio merosot tajam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Extinction ratio $ER = P_1 / P_0$ ($ER_{dB} = 10\log_{10}(P_1/P_0)$) mengukur seberapa gelap kondisi '0' dibanding '1'; nilai ER terlalu rendah membuang daya optik pada bit nol dan menurunkan sensitivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur daya rata-rata level '1' ($P_1$) dan '0' ($P_0$) dari osiloskop optik; 2. Hitung $ER_{dB} = 10\log_{10}(P_1/P_0)$; 3. Targetkan $ER \ge 8\text{–}10\text{ dB}$ untuk tautan jarak jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Osiloskop mencatat $P_1 = 1{,}0\text{ mW}$ dan $P_0 = 0{,}1\text{ mW}$. Hitung extinction ratio dalam dB. <em>Kunci singkat:</em> $10\log_{10}(1{,}0/0{,}1) = 10\text{ dB}$. <em>Latihan:</em> Berapa nilai ER bila $P_0$ naik menjadi $0{,}25\text{ mW}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi ER tanpa menurunkan rumus power penalty eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Efek elektro-absorpsi (Franz-Keldysh dan QCSE) pada EAM</em> utuh, parameter di sini diteruskan ke <em>Efek plasma-dispersi pada modulator fotonika silikon</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3 &amp; Bab 5 (External Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan bias DC modulator bergeser akibat suhu sehingga extinction ratio merosot tajam.</p>

  </details>

  <details>
  <summary><h3>E. Efek plasma-dispersi pada modulator fotonika silikon</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal bagaimana injeksi atau deplesi pembawa muatan memodulasi indeks bias silikon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal bagaimana injeksi atau deplesi pembawa muatan memodulasi indeks bias silikon.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efek plasma-dispersi pada modulator fotonika silikon</em>.</li><li>Fokus kajian teknis mengenai subbab ini mengenalkan prinsip modulator silikon.</li><li>Mitigasi kesalahan desain praktis: menganggap silikon dapat dibuat menjadi modulator Pockels dengan rumus identik seperti $\text{LiNbO}_3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena silikon murni tidak memiliki efek Pockels, modulator silikon memanfaatkan perubahan rapat elektron/lubang (carrier depletion p-n junction) untuk mengubah indeks bias dan memodulasi sinyal hingga $>50\text{ Gbaud}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan efisiensi energi dan biaya wafer CMOS fotonika silikon; 2. Evaluasi tambahan rugi serapan pembawa bebas (free-carrier absorption); 3. Cocokkan untuk interkoneksi pusat data masif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada modulator fotonika silikon, perubahan konsentrasi elektron bebas $\Delta N_e = 1\times 10^{18}\text{ cm}^{-3}$ menghasilkan perubahan indeks bias efektif sekitar $\Delta n_{eff} \approx -1{,}8\times 10^{-3}$ pada $\lambda = 1.550\text{ nm}$. Hitung panjang lengan penggeser fase $L_\pi = \lambda / (2\,|\Delta n_{eff}|)$ agar tercapai pergeseran fase $\pi$. <em>Kunci singkat:</em> $L_\pi = 1{,}55\times 10^{-6} / (2 \times 1{,}8\times 10^{-3}) \approx 431\,\mu\text{m}$. <em>Latihan:</em> Berapa $L_\pi$ yang dibutuhkan jika pergeseran indeks bias efektif meningkat menjadi $|\Delta n_{eff}| = 3{,}0\times 10^{-3}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan prinsip modulator silikon tanpa membahas desain travelling-wave RF cip.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Extinction Ratio (ER) dan pengaruhnya terhadap penalti daya</em> dan mendasari keputusan pada <em>Prinsip interferometri dan fungsi transfer kosinus kuadrat MZM</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Electro-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap silikon dapat dibuat menjadi modulator Pockels dengan rumus identik seperti $\text{LiNbO}_3$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mach-Zehnder Modulator (MZM) dan Modulasi Koheren</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mach-Zehnder Modulator (MZM) dan Modulasi Koheren melalui rangkaian materi: Prinsip interferometri dan fungsi transfer kosinus kuadrat MZM, Operasi push-pull untuk operasi bebas chirp (zero-chirp), Modulator IQ untuk format modulasi tingkat tinggi (QPSK dan 16-QAM), Drift bias DC dan rangkaian kontrol umpan balik otomatis, Bandwidth elektro-optik dan pencocokan kecepatan elektroda travelling-wave.</p>

  <details>
  <summary><h3>A. Prinsip interferometri dan fungsi transfer kosinus kuadrat MZM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan daya keluaran modulator Mach-Zehnder terhadap tegangan bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan daya keluaran modulator Mach-Zehnder terhadap tegangan bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Prinsip interferometri dan fungsi transfer kosinus kuadrat MZM</em>.</li><li>Fokus kajian teknis mengenai fungsi transfer ideal MZM.</li><li>Mitigasi kesalahan desain praktis: lupa memperhitungkan rugi intrinsik quadrature $3\text{ dB}$ ditambah rugi sisip kristal saat menghitung anggaran daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cahaya masukan dibagi dua lengan sama besar, diberi beda fase $\Delta\phi = \pi V / V_\pi$, lalu digabung kembali menghasilkan daya keluar $P_{out} = P_{in} \cos^2(\Delta\phi / 2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan titik kerja bias DC (quadrature $V_\pi/2$ untuk modulasi intensitas linier, null $V_\pi$ untuk modulasi fase/BPSK); 2. Evaluasi ayunan tegangan puncak-ke-puncak; 3. Jaga stabilitas bias terhadap drift termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada modulator MZM dengan $P_{in} = 4\text{ mW}$ dan $V_\pi = 4\text{ V}$, berapa daya keluar $P_{out}$ pada titik bias quadrature ($V = 2\text{ V}$)? <em>Kunci singkat:</em> $4 \cos^2(\pi/4) = 4 \times 0{,}5 = 2{,}0\text{ mW}$ (rugi intrinsik $3\text{ dB}$!). <em>Latihan:</em> Berapa $P_{out}$ saat $V = 4\text{ V}$ (titik null)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi transfer ideal MZM tanpa membahas chirp tidak simetris lengan tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Efek plasma-dispersi pada modulator fotonika silikon</em>, uraian ini membuka jalan menuju <em>Operasi push-pull untuk operasi bebas chirp (zero-chirp)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Mach-Zehnder Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan rugi intrinsik quadrature $3\text{ dB}$ ditambah rugi sisip kristal saat menghitung anggaran daya.</p>

  </details>

  <details>
  <summary><h3>B. Operasi push-pull untuk operasi bebas chirp (zero-chirp)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana memberi tegangan berlawanan pada kedua lengan menghapus chirp fase.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana memberi tegangan berlawanan pada kedua lengan menghapus chirp fase.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Operasi push-pull untuk operasi bebas chirp (zero-chirp)</em>.</li><li>Fokus kajian teknis mengenai prinsip push-pull.</li><li>Mitigasi kesalahan desain praktis: membiarkan ketidakseimbangan panjang kedua lengan saat menguji klaim zero-chirp.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konfigurasi push-pull dual-drive, satu lengan menerima $+V/2$ dan lengan lain $-V/2$; perubahan fase bersih rata-rata saling meniadakan sehingga hanya amplitudo berubah tanpa menggeser frekuensi sesaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kesimetrisan panjang kedua lengan interferometer; 2. Terapkan sinyal listrik komplementer berlawanan fasa; 3. Evaluasi penurunan tegangan drive ($V_\pi$ efektif berkurang separuh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu lengan MZM membutuhkan $6\text{ V}$ untuk pergeseran $\pi$, berapa amplitudo tegangan per lengan bila digerakkan push-pull? <em>Kunci singkat:</em> Masing-masing $+3\text{ V}$ dan $-3\text{ V}$ (menghemat beban daya driver RF!). <em>Latihan:</em> Keuntungan spektral apa yang didapat dari operasi bebas chirp?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip push-pull tanpa membahas rangkaian penguat diferensial RF.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip interferometri dan fungsi transfer kosinus kuadrat MZM</em> dengan penerapan di <em>Modulator IQ untuk format modulasi tingkat tinggi (QPSK dan 16-QAM)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Mach-Zehnder Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ketidakseimbangan panjang kedua lengan saat menguji klaim zero-chirp.</p>

  </details>

  <details>
  <summary><h3>C. Modulator IQ untuk format modulasi tingkat tinggi (QPSK dan 16-QAM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan dua MZM paralel dengan geseran fase $90^\circ$ untuk mengontrol amplitudo dan fase.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dua MZM paralel dengan geseran fase $90^\circ$ untuk mengontrol amplitudo dan fase.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Modulator IQ untuk format modulasi tingkat tinggi (QPSK dan 16-QAM)</em>.</li><li>Fokus kajian teknis mengenai arsitektur modulator IQ.</li><li>Mitigasi kesalahan desain praktis: membiaskan MZM anak di titik quadrature ketika menjalankan modulasi koheren QPSK.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulator IQ menempatkan satu MZM di lengan In-phase (I) dan satu lagi di lengan Quadrature (Q) yang digeser $\pi/2$; ini memungkinkan penempatan simbol pada seluruh bidang kompleks (DP-QPSK, 16-QAM, 64-QAM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Biaskan kedua MZM anak tepat di titik null; 2. Biaskan cabang luar Q tepat $\pi/2$ relatif terhadap I; 3. Pasangkan dua modulator IQ dengan pemisah polarisasi untuk Dual-Polarization (DP).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Format Dual-Polarization 16-QAM (DP-16QAM) membawa berapa bit per simbol? <em>Kunci singkat:</em> 16-QAM $= 4$ bit/polarisasi $\times 2$ polarisasi $= 8$ bit/simbol. <em>Latihan:</em> Berapa baud rate yang diperlukan DP-16QAM untuk mencapai $400\text{ Gbps}$ data bersih?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arsitektur modulator IQ tanpa membahas algoritma DSP pemulihan fase.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Operasi push-pull untuk operasi bebas chirp (zero-chirp)</em> agar siap dipakai pada analisis <em>Drift bias DC dan rangkaian kontrol umpan balik otomatis</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Mach-Zehnder Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiaskan MZM anak di titik quadrature ketika menjalankan modulasi koheren QPSK.</p>

  </details>

  <details>
  <summary><h3>D. Drift bias DC dan rangkaian kontrol umpan balik otomatis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga titik kerja modulator tetap terkunci terhadap perubahan suhu dan waktu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga titik kerja modulator tetap terkunci terhadap perubahan suhu dan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Drift bias DC dan rangkaian kontrol umpan balik otomatis</em>.</li><li>Fokus kajian teknis mengenai kestabilan bias modulator.</li><li>Mitigasi kesalahan desain praktis: mematikan rangkaian automatic bias controller selama operasi panjang sehingga konstelasi sinyal hancur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan suhu lingkungan menggeser titik bias DC pada kristal $\text{LiNbO}_3$; pengendali otomatis (bias controller) menyuntikkan nada dither frekuensi rendah kecil untuk mengunci kembali titik quadrature atau null.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sadapan daya kecil ($1\text{–}5\%$) dari keluaran modulator ke fotodioda monitor; 2. Deteksi komponen harmonik nada dither; 3. Koreksi tegangan bias DC secara kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modulator MZM memiliki tegangan setengah gelombang $V_\pi = 3{,}0\text{ V}$ dan dioperasikan pada titik null ($\Delta\phi = \pi$). Jika terjadi drift bias DC sebesar $\Delta V = 0{,}3\text{ V}$ ($0{,}1\,V_\pi$), hitung persentase kebocoran daya pembawa residu memakai fungsi transfer $P_{out}/P_{in} = \cos^2(\Delta\phi/2)$. <em>Kunci singkat:</em> Karena $\Delta\phi = \pi + 0{,}1\pi$, maka $\cos^2(\pi/2 + 0{,}05\pi) = \sin^2(0{,}05\pi) \approx 0{,}0245$ atau sekitar $2{,}45\%$ daya bocor (setara $-16{,}1\text{ dB}$). <em>Latihan:</em> Hitung persentase kebocoran daya pembawa bila drift bias DC membesar dua kali lipat menjadi $\Delta V = 0{,}6\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kestabilan bias modulator tanpa membahas perancangan loop PID analog.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Modulator IQ untuk format modulasi tingkat tinggi (QPSK dan 16-QAM)</em> utuh, parameter di sini diteruskan ke <em>Bandwidth elektro-optik dan pencocokan kecepatan elektroda travelling-wave</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Mach-Zehnder Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan rangkaian automatic bias controller selama operasi panjang sehingga konstelasi sinyal hancur.</p>

  </details>

  <details>
  <summary><h3>E. Bandwidth elektro-optik dan pencocokan kecepatan elektroda travelling-wave</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa kecepatan gelombang listrik RF harus disamakan dengan gelombang cahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa kecepatan gelombang listrik RF harus disamakan dengan gelombang cahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Bandwidth elektro-optik dan pencocokan kecepatan elektroda travelling-wave</em>.</li><li>Fokus kajian teknis mengenai prinsip RF travelling-wave.</li><li>Mitigasi kesalahan desain praktis: mengabaikan terminasi impedansi $50\,\Omega$ pada ujung elektroda modulator kecepatan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada frekuensi $>20\text{ GHz}$, elektroda modulator diperlakukan sebagai saluran transmisi RF; jika kecepatan RF berbeda dari cahaya ($n_{RF} \ne n_{opt}$), pergeseran fase akan saling membatalkan sepanjang kristal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Desain impedansi karakteristik saluran RF mendekati $50\,\Omega$; 2. Rekayasalah geometri elektroda agar $n_{RF} \approx n_{opt}$; 3. Evaluasi kurva respon frekuensi $S_{21}$ elektro-optik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah modulator memiliki bandwidth $S_{21}$ ($3\text{ dB}$) sebesar $40\text{ GHz}$, apakah mampu membawa sinyal $32\text{ Gbaud}$ DP-QPSK dengan bersih? <em>Kunci singkat:</em> Ya, karena bandwidth melebihi kebutuhan Nyquist dasar ($16\text{ GHz}$) dengan margin cukup besar. <em>Latihan:</em> Apa akibatnya jika saluran RF tidak diakhiri beban terminasi $50\,\Omega$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip RF travelling-wave tanpa membahas simulasi elektromagnetik HFSS.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Drift bias DC dan rangkaian kontrol umpan balik otomatis</em> dan mendasari keputusan pada <em>Emisi spontan versus emisi terstimulasi dalam medium penguat</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Mach-Zehnder Modulators)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan terminasi impedansi $50\,\Omega$ pada ujung elektroda modulator kecepatan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip Dasar Penguatan Optik dan Emisi Terstimulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Prinsip Dasar Penguatan Optik dan Emisi Terstimulasi melalui rangkaian materi: Emisi spontan versus emisi terstimulasi dalam medium penguat, Penguatan (gain) linier, jenuh, dan daya keluaran saturasi ($P_{sat}$), Amplified Spontaneous Emission (ASE) dan perhitungan OSNR, Perbandingan penguat optik: EDFA, Raman, dan SOA, Penempatan penguat: Booster, In-Line, dan Pre-Amplifier.</p>

  <details>
  <summary><h3>A. Emisi spontan versus emisi terstimulasi dalam medium penguat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan sumber penguatan koheren dari sumber derau acak penguat optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sumber penguatan koheren dari sumber derau acak penguat optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Emisi spontan versus emisi terstimulasi dalam medium penguat</em>.</li><li>Fokus kajian teknis mengenai dasar kuantum penguatan optik.</li><li>Mitigasi kesalahan desain praktis: mengira penguat optik sempurna dapat dibuat dengan $NF = 0\text{ dB}$ sama sekali bebas derau.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat atom berada di tingkat energi atas (inversi populasi), foton sinyal datang memicu emisi terstimulasi yang sefasa dan searah (penguatan), sedangkan emisi spontan memancarkan foton acak (derau ASE).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Capai kondisi inversi populasi ($N_2 > N_1$) lewat pemompaan listrik atau optik; 2. Gunakan sinyal masuk untuk memicu foton kembar koheren; 3. Evaluasi derau emisi spontan teramplifikasi (ASE).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penguat optik bekerja pada penguatan tinggi $G = 25\text{ dB}$ ($316{,}2\times$) dengan faktor inversi populasi $n_{sp} = 1{,}4$ (ideal sempurna $n_{sp} = 1{,}0$). Hitung noise figure dalam desibel memakai $NF = 10\log_{10}(2\,n_{sp}\,(G-1)/G + 1/G)$. <em>Kunci singkat:</em> Untuk $n_{sp} = 1{,}0$ diperoleh $NF \approx 10\log_{10}(2{,}0) \approx 3{,}01\text{ dB}$ (batas kuantum); untuk $n_{sp} = 1{,}4$ diperoleh $NF \approx 10\log_{10}(2{,}794) \approx 4{,}46\text{ dB}$. <em>Latihan:</em> Hitung nilai $NF$ dalam dB jika $n_{sp}$ memburuk menjadi $2{,}0$ pada $G = 20\text{ dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar kuantum penguatan optik tanpa menurunkan persamaan Einstein rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Bandwidth elektro-optik dan pencocokan kecepatan elektroda travelling-wave</em>, uraian ini membuka jalan menuju <em>Penguatan (gain) linier, jenuh, dan daya keluaran saturasi ($P_{sat}$)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14 (Optical Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penguat optik sempurna dapat dibuat dengan $NF = 0\text{ dB}$ sama sekali bebas derau.</p>

  </details>

  <details>
  <summary><h3>B. Penguatan (gain) linier, jenuh, dan daya keluaran saturasi ($P_{sat}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana penguatan turun ketika daya sinyal masuk terlalu kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana penguatan turun ketika daya sinyal masuk terlalu kuat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penguatan (gain) linier, jenuh, dan daya keluaran saturasi ($P_{sat}$)</em>.</li><li>Fokus kajian teknis mengenai perilaku saturasi penguat umum.</li><li>Mitigasi kesalahan desain praktis: menjumlahkan $G_0$ dengan $P_{in}$ tinggi tanpa memeriksa batas daya saturasi keluaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sinyal kecil, gain bernilai konstan ($G_0$); saat daya keluaran mendekati daya saturasi ($P_{sat}$), laju konsumsi inversi populasi melampaui pemompaan sehingga gain turun $3\text{ dB}$ di titik $P_{sat}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur kurva $G$ terhadap $P_{out}$; 2. Pastikan total daya seluruh kanal WDM tidak melampaui rating $P_{out,max}$ penguat; 3. Manfaatkan mode AGC (Automatic Gain Control) agar gain tetap rata saat kanal ditambah/dikurangi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat memiliki gain sinyal kecil $G_0 = 25\text{ dB}$ dan daya keluaran maksimum $P_{out,max} = +20\text{ dBm}$. Jika daya masuk $P_{in} = 0\text{ dBm}$, berapa gain aktual yang diperoleh? <em>Kunci singkat:</em> Terpotong saturasi ke $+20\text{ dBm}$ sehingga gain aktual hanya $20 - 0 = 20\text{ dB}$. <em>Latihan:</em> Berapa $P_{in}$ maksimum agar tetap bekerja pada gain linier $25\text{ dB}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perilaku saturasi penguat umum tanpa membahas dinamika transien gain EDFA.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Emisi spontan versus emisi terstimulasi dalam medium penguat</em> dengan penerapan di <em>Amplified Spontaneous Emission (ASE) dan perhitungan OSNR</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Optical Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $G_0$ dengan $P_{in}$ tinggi tanpa memeriksa batas daya saturasi keluaran.</p>

  </details>

  <details>
  <summary><h3>C. Amplified Spontaneous Emission (ASE) dan perhitungan OSNR</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kualitas sinyal optik dari rasio daya sinyal terhadap daya derau ASE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas sinyal optik dari rasio daya sinyal terhadap daya derau ASE.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Amplified Spontaneous Emission (ASE) dan perhitungan OSNR</em>.</li><li>Fokus kajian teknis mengenai anggaran OSNR dasar.</li><li>Mitigasi kesalahan desain praktis: mengira selama daya sinyal kembali tinggi oleh penguat maka kualitas sinyal tetap murni seperti di pemancar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical Signal-to-Noise Ratio ($OSNR$) diukur pada bandwidth acuan standar $0{,}1\text{ nm}$ ($12{,}5\text{ GHz}$ di $1.550\text{ nm}$); makin banyak penguat seri, makin besar akumulasi ASE dan makin rendah OSNR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan rumus OSNR satu span: $OSNR_{dB} = 58 + P_{in,dBm} - NF_{dB}$; 2. Untuk $N$ span identik seri, kurangi sebesar $10\log_{10}(N)$; 3. Pastikan OSNR akhir melebihi ambang minimum transceiver.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memiliki $P_{in} = -15\text{ dBm}$ ke penguat ber-$NF = 5\text{ dB}$. Hitung OSNR setelah $1$ span dan setelah $10$ span identik. <em>Kunci singkat:</em> $1$ span: $58 - 15 - 5 = 38\text{ dB}$; $10$ span: $38 - 10\log_{10}(10) = 28\text{ dB}$. <em>Latihan:</em> Berapa OSNR setelah $100$ span identik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anggaran OSNR dasar tanpa membahas interaksi derau nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penguatan (gain) linier, jenuh, dan daya keluaran saturasi ($P_{sat}$)</em> agar siap dipakai pada analisis <em>Perbandingan penguat optik: EDFA, Raman, dan SOA</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Optical Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selama daya sinyal kembali tinggi oleh penguat maka kualitas sinyal tetap murni seperti di pemancar.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan penguat optik: EDFA, Raman, dan SOA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jenis penguat optik terbaik sesuai pita panjang gelombang dan aplikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis penguat optik terbaik sesuai pita panjang gelombang dan aplikasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perbandingan penguat optik: EDFA, Raman, dan SOA</em>.</li><li>Fokus kajian teknis mengenai subbab ini membandingkan tiga kelas penguat.</li><li>Mitigasi kesalahan desain praktis: memilih EDFA standar untuk menguatkan sinyal di jendela $1.310\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EDFA unggul mutlak pada C/L-band ber-NF rendah; penguat Raman menggunakan serat transmisi itu sendiri (gain terdistribusi dan sangat rendah derau efektif); SOA (semikonduktor) sangat kecil untuk integrasi cip fotonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan pita operasi (C/L untuk EDFA, sembarang pita untuk Raman/SOA); 2. Evaluasi kebutuhan integrasi cip vs jarak jauh; 3. Bandingkan efisiensi daya pompa dan risiko crosstalk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat mana yang dapat dioperasikan di luar pita $1.530\text{–}1.620\text{ nm}$ (misal di O-band $1.310\text{ nm}$) menggunakan serat transmisi biasa? <em>Kunci singkat:</em> Penguat Raman (dan SOA), karena EDFA terbatas pada transisi ion erbium. <em>Latihan:</em> Apa risiko keselamatan mata utama pada penguat Raman berdaya pompa tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan tiga kelas penguat tanpa membahas fisika terperinci tiap jenis (Bab 8–9).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Amplified Spontaneous Emission (ASE) dan perhitungan OSNR</em> utuh, parameter di sini diteruskan ke <em>Penempatan penguat: Booster, In-Line, dan Pre-Amplifier</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Optical Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih EDFA standar untuk menguatkan sinyal di jendela $1.310\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan penguat: Booster, In-Line, dan Pre-Amplifier</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami perbedaan spesifikasi desain berdasarkan posisi penguat di dalam tautan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perbedaan spesifikasi desain berdasarkan posisi penguat di dalam tautan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penempatan penguat: Booster, In-Line, dan Pre-Amplifier</em>.</li><li>Fokus kajian teknis mengenai perbandingan peran dan spesifikasi ($P_{out,sat}$, $G$, $NF$) untuk ketiga posisi penguat.</li><li>Mitigasi kesalahan desain praktis: menukar posisi booster ber-$NF$ tinggi ke depan penerima sangat lemah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Booster di sisi Tx dioptimalkan untuk daya keluar tinggi; In-line di tengah jalur menyeimbangkan gain dan NF; Pre-amplifier tepat di depan Rx dioptimalkan untuk noise figure serendah mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan booster setelah mux pemancar untuk mengompensasi rugi pasif dan menetapkan daya luncur ($P_{out,sat}$ tinggi); 2. Pasang penguat in-line di setiap interval span ($60\text{–}100\text{ km}$) dengan gain seimbang dan $NF$ rendah; 3. Pasang pre-amplifier tepat sebelum demux penerima untuk memaksimalkan sensitivitas deteksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga penguat EDFA disiapkan untuk tautan DWDM: Tipe X ($P_{out,sat} = +21\text{ dBm}$, $G = 14\text{ dB}$, $NF = 6{,}5\text{ dB}$), Tipe Y ($P_{out,sat} = +17\text{ dBm}$, $G = 22\text{ dB}$, $NF = 5{,}0\text{ dB}$), dan Tipe Z ($P_{out,sat} = +10\text{ dBm}$, $G = 25\text{ dB}$, $NF = 3{,}8\text{ dB}$). Cocokkan ketiganya ke posisi Booster, In-Line, dan Pre-Amp lalu hitung total penguatan bila masing-masing dipasang satu tahap. <em>Kunci singkat:</em> Tipe X sebagai Booster (daya jenuh tertinggi), Tipe Y sebagai In-Line (keseimbangan gain/NF), Tipe Z sebagai Pre-Amp (NF terendah); total gain kumulatif $14 + 22 + 25 = 61\text{ dB}$. <em>Latihan:</em> Hitung daya keluaran maksimum Booster Tipe X per kanal jika sistem membawa $40$ kanal DWDM setara ($10\log_{10}(40) \approx 16{,}0\text{ dB}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan peran dan spesifikasi ($P_{out,sat}$, $G$, $NF$) untuk ketiga posisi penguat tanpa menurunkan rumus Friis (dibahas di Bab 10D).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan penguat optik: EDFA, Raman, dan SOA</em> dan mendasari keputusan pada <em>Tingkat energi ion $\text{Er}^{3+}$ dan panjang gelombang pompa $980$ vs $1.480\text{ nm}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Optical Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi booster ber-$NF$ tinggi ke depan penerima sangat lemah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Erbium-Doped Fiber Amplifier (EDFA)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Erbium-Doped Fiber Amplifier (EDFA) melalui rangkaian materi: Tingkat energi ion $\text{Er}^{3+}$ dan panjang gelombang pompa $980$ vs $1.480\text{ nm}$, Arsitektur internal EDFA: isolator, kopler WDM, EDF, dan gain flattening filter, Ketidakrataan spektrum penguatan dan peran Gain Flattening Filter (GFF), Pengaturan panjang serat erbium optimal dan efek reabsorption, Transien gain saat kanal WDM putus atau ditambah (gain clamping).</p>

  <details>
  <summary><h3>A. Tingkat energi ion $\text{Er}^{3+}$ dan panjang gelombang pompa $980$ vs $1.480\text{ nm}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mekanisme tiga tingkat energi ion erbium dan perbedaan kedua pompa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mekanisme tiga tingkat energi ion erbium dan perbedaan kedua pompa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Tingkat energi ion $\text{Er}^{3+}$ dan panjang gelombang pompa $980$ vs $1.480\text{ nm}$</em>.</li><li>Fokus kajian teknis mengenai dasar pemompaan EDFA.</li><li>Mitigasi kesalahan desain praktis: mengira panjang gelombang pompa harus sama dengan panjang gelombang sinyal yang dikuatkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemompaan $980\text{ nm}$ menghasilkan inversi populasi lebih tinggi sehingga noise figure lebih rendah ($\sim 3{,}5\text{–}4{,}5\text{ dB}$, cocok untuk preamp); pompa $1.480\text{ nm}$ berdaya lebih efisien untuk penguat booster.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan panjang gelombang pompa dengan posisi penguat (preamp vs booster); 2. Pasangkan pompa melalui kopler WDM pasif; 3. Evaluasi pemanfaatan dual-stage EDFA ($980\text{ nm}$ depan + $1.480\text{ nm}$ belakang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio efisiensi foton kuantum ($\lambda_p / \lambda_s$) untuk pompa $980\text{ nm}$ dan $1.480\text{ nm}$ terhadap sinyal $1.550\text{ nm}$. <em>Kunci singkat:</em> Pompa $980\text{ nm}$: $980/1550 \approx 63\%$; pompa $1.480\text{ nm}$: $1480/1550 \approx 95\%$. <em>Latihan:</em> Mengapa pompa $980\text{ nm}$ tetap dipakai meski efisiensi kuantumnya lebih rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar pemompaan EDFA tanpa membahas persamaan laju radial serat erbium.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penempatan penguat: Booster, In-Line, dan Pre-Amplifier</em>, uraian ini membuka jalan menuju <em>Arsitektur internal EDFA: isolator, kopler WDM, EDF, dan gain flattening filter</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14 (EDFA &amp; Gain Flattening)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang gelombang pompa harus sama dengan panjang gelombang sinyal yang dikuatkan.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur internal EDFA: isolator, kopler WDM, EDF, dan gain flattening filter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali fungsi setiap komponen pasif di dalam kotak penguat EDFA.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi setiap komponen pasif di dalam kotak penguat EDFA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Arsitektur internal EDFA: isolator, kopler WDM, EDF, dan gain flattening filter</em>.</li><li>Fokus kajian teknis mengenai blok penyusun modul EDFA.</li><li>Mitigasi kesalahan desain praktis: memasang EDFA tanpa isolator input/output pada jaringan yang memiliki banyak konektor reflektif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolator optik mencegah pantulan balik memicu osilasi laser liar; kopler WDM menyuntikkan pompa; serat dopan erbium (EDF) sepanjang belasan meter memberi gain; GFF meratakan kurva gain melintasi C-band.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri arah aliran sinyal dari input hingga output melalui isolator; 2. Periksa lokasi filter perata gain (GFF); 3. Pastikan daya pantulan balik di ujung serat ditekan aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ujung konektor keluaran sebuah EDFA berdaya $+17\text{ dBm}$ ($50\text{ mW}$) terputus ke udara sehingga memantulkan $4\%$ (rugi balik $-14\text{ dB}$) akibat pantulan Fresnel. Jika isolator keluaran rusak ($0\text{ dB}$ isolasi) dibanding isolator normal ($35\text{ dB}$ isolasi), hitung daya pantulan yang kembali masuk ke serat EDF. <em>Kunci singkat:</em> Tanpa isolator, daya pantul $+17 - 14 = +3\text{ dBm}$ ($2\text{ mW}$) kembali ke EDF dan memicu osilasi laser; dengan isolator normal, daya pantul turun menjadi $+3 - 35 = -32\text{ dBm}$ ($0{,}63\,\mu\text{W}$). <em>Latihan:</em> Hitung daya pantul ke EDF bila isolator hanya memiliki isolasi $20\text{ dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas blok penyusun modul EDFA tanpa membahas rangkaian kendali arus laser pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Tingkat energi ion $\text{Er}^{3+}$ dan panjang gelombang pompa $980$ vs $1.480\text{ nm}$</em> dengan penerapan di <em>Ketidakrataan spektrum penguatan dan peran Gain Flattening Filter (GFF)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Erbium-Doped Fiber Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang EDFA tanpa isolator input/output pada jaringan yang memiliki banyak konektor reflektif.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakrataan spektrum penguatan dan peran Gain Flattening Filter (GFF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa gain EDFA harus diratakan sebelum dipasang berantai di DWDM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa gain EDFA harus diratakan sebelum dipasang berantai di DWDM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Ketidakrataan spektrum penguatan dan peran Gain Flattening Filter (GFF)</em>.</li><li>Fokus kajian teknis mengenai perataan spektral EDFA.</li><li>Mitigasi kesalahan desain praktis: menghitung anggaran DWDM hanya pada satu kanal tengah $1.550\text{ nm}$ tanpa memeriksa tepi pita $1.530\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa GFF, puncak gain erbium di $1.532\text{ nm}$ bisa lebih tinggi $5\text{–}8\text{ dB}$ dibanding lembah di $1.550\text{ nm}$; setelah melewati $10$ EDFA seri, selisih ini meledak menjadi puluhan dB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur profil gain spektral mentah melintasi pita C-band; 2. Desain GFF dengan rugi kebalikan bentuk kurva gain; 3. Verifikasi kerataan akhir (gain flatness $<1\text{ dB}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu EDFA tanpa GFF memiliki ketidakrataan gain $3\text{ dB}$, berapa selisih daya antar-kanal setelah melewati $10$ penguat serupa? <em>Kunci singkat:</em> $10 \times 3 = 30\text{ dB}$ ($1.000\times$ lipat ketimpangan daya!). <em>Latihan:</em> Bagaimana solusi lain untuk meratakan daya selain GFF tetap?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perataan spektral EDFA tanpa membahas fabrikasi filter kisi periode panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Arsitektur internal EDFA: isolator, kopler WDM, EDF, dan gain flattening filter</em> agar siap dipakai pada analisis <em>Pengaturan panjang serat erbium optimal dan efek reabsorption</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Erbium-Doped Fiber Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung anggaran DWDM hanya pada satu kanal tengah $1.550\text{ nm}$ tanpa memeriksa tepi pita $1.530\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>D. Pengaturan panjang serat erbium optimal dan efek reabsorption</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa serat erbium yang terlalu panjang justru melemahkan sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa serat erbium yang terlalu panjang justru melemahkan sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengaturan panjang serat erbium optimal dan efek reabsorption</em>.</li><li>Fokus kajian teknis mengenai dampak panjang EDF secara kualitatif-kuantitatif.</li><li>Mitigasi kesalahan desain praktis: menggunakan panjang EDF C-band standar untuk menguatkan pita L-band.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bagian belakang serat EDF yang terlalu panjang, daya pompa sudah habis sehingga ion erbium tidak lagi terinversi dan mulai menyerap kembali sinyal di $1.530\text{ nm}$ (self-absorption).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sesuaikan panjang EDF (umumnya $5\text{–}30\text{ m}$) terhadap daya pompa dan pita (C vs L-band); 2. Untuk L-band ($1.570\text{–}1.610\text{ nm}$), gunakan serat jauh lebih panjang untuk menggeser spektrum; 3. Verifikasi NF minimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah EDFA dirancang dengan panjang EDF optimal $L_{opt} = 10\text{ m}$ menghasilkan penguatan $G = 20\text{ dB}$ pada $1.532\text{ nm}$. Jika panjang serat ditambah berlebihan menjadi $18\text{ m}$ dengan daya pompa tetap sehingga $8\text{ m}$ terakhir tidak terpompa dan menimbulkan reabsorpsi $0{,}9\text{ dB/m}$, hitung penguatan bersih aktualnya. <em>Kunci singkat:</em> Reabsorpsi sebesar $8 \times 0{,}9 = 7{,}2\text{ dB}$ menurunkan penguatan bersih menjadi $20 - 7{,}2 = 12{,}8\text{ dB}$. <em>Latihan:</em> Hitung kehilangan penguatan bersih jika panjang berlebih hanya $4\text{ m}$ dengan koefisien serapan ulang yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak panjang EDF secara kualitatif-kuantitatif tanpa simulasi ODE spasial.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Ketidakrataan spektrum penguatan dan peran Gain Flattening Filter (GFF)</em> utuh, parameter di sini diteruskan ke <em>Transien gain saat kanal WDM putus atau ditambah (gain clamping)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14 (EDFA &amp; Gain Flattening)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang EDF C-band standar untuk menguatkan pita L-band.</p>

  </details>

  <details>
  <summary><h3>E. Transien gain saat kanal WDM putus atau ditambah (gain clamping)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah lonjakan daya merusak ketika separuh kanal WDM tiba-tiba padam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah lonjakan daya merusak ketika separuh kanal WDM tiba-tiba padam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Transien gain saat kanal WDM putus atau ditambah (gain clamping)</em>.</li><li>Fokus kajian teknis mengenai dinamika transien EDFA.</li><li>Mitigasi kesalahan desain praktis: mengoperasikan penguat jaringan DWDM dinamis dalam mode daya keluaran tetap (APC) bukan gain tetap (AGC).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $40$ dari $80$ kanal terputus tiba-tiba, seluruh daya pompa EDFA seketika mengalir ke $40$ kanal tersisa sehingga dayanya melonjak $+3\text{ dB}$ dalam hitungan mikrodetik dan memicu nonlinearitas atau kerusakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan mode AGC cepat di EDFA agar gain tetap konstan; 2. Gunakan sinyal pompa terpantau loop umpan balik mikrodetik; 3. Uji skenario drop $90\%$ kanal di laboratorium.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $70$ dari $80$ kanal tiba-tiba hilang pada penguat berdaya keluaran tetap, berapa dB lonjakan daya yang dialami $10$ kanal tersisa? <em>Kunci singkat:</em> $10\log_{10}(80/10) \approx +9{,}0\text{ dB}$ ($8\times$ lipat daya!). <em>Latihan:</em> Apa akibatnya bagi penerima di ujung jalur bila AGC gagal merespons?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dinamika transien EDFA tanpa membahas algoritma kontrol PID mikrodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengaturan panjang serat erbium optimal dan efek reabsorption</em> dan mendasari keputusan pada <em>Prinsip hamburan Raman terstimulasi (SRS) untuk penguatan optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Erbium-Doped Fiber Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan penguat jaringan DWDM dinamis dalam mode daya keluaran tetap (APC) bukan gain tetap (AGC).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Penguat Raman dan Semiconductor Optical Amplifier (SOA)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penguat Raman dan Semiconductor Optical Amplifier (SOA) melalui rangkaian materi: Prinsip hamburan Raman terstimulasi (SRS) untuk penguatan optik, Penguatan terdistribusi Raman dan perbaikan noise figure efektif, Keselamatan daya tinggi dan fenomena fiber fuse pada penguat Raman, Prinsip kerja Semiconductor Optical Amplifier (SOA), Keterbatasan SOA pada WDM: crosstalk XGM dan noise figure lebih tinggi.</p>

  <details>
  <summary><h3>A. Prinsip hamburan Raman terstimulasi (SRS) untuk penguatan optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana pompa berdaya tinggi memindahkan energi ke sinyal di frekuensi lebih rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana pompa berdaya tinggi memindahkan energi ke sinyal di frekuensi lebih rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Prinsip hamburan Raman terstimulasi (SRS) untuk penguatan optik</em>.</li><li>Fokus kajian teknis mengenai fisika dasar Raman.</li><li>Mitigasi kesalahan desain praktis: memilih panjang gelombang pompa lebih panjang daripada sinyal untuk mengharapkan penguatan Stokes.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada penguat Raman, foton pompa menyumbangkan sebagian energi ke getaran molekul silika (phonon) lalu memperkuat foton sinyal yang bergeser sekitar $13{,}2\text{ THz}$ ($\sim 100\text{ nm}$ di $1.550\text{ nm}$) ke panjang gelombang lebih panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih panjang gelombang pompa $\sim 100\text{ nm}$ lebih pendek dari sinyal (misal $1.450\text{ nm}$ untuk $1.550\text{ nm}$); 2. Evaluasi panjang interaksi $L_{eff}$; 3. Gunakan pompa multi-panjang gelombang untuk pita lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ingin menguatkan sinyal di $\lambda_s = 1.550\text{ nm}$ dengan pergeseran Raman $\Delta\lambda \approx 100\text{ nm}$, di mana panjang gelombang pompa $\lambda_p$ harus ditaruh? <em>Kunci singkat:</em> Sekitar $1.450\text{ nm}$. <em>Latihan:</em> Mengapa penguat Raman dapat bekerja di pita panjang gelombang mana pun selama laser pompa tersedia?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fisika dasar Raman tanpa menurunkan koefisien gain polarisasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Transien gain saat kanal WDM putus atau ditambah (gain clamping)</em>, uraian ini membuka jalan menuju <em>Penguatan terdistribusi Raman dan perbaikan noise figure efektif</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Raman &amp; Semiconductor Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih panjang gelombang pompa lebih panjang daripada sinyal untuk mengharapkan penguatan Stokes.</p>

  </details>

  <details>
  <summary><h3>B. Penguatan terdistribusi Raman dan perbaikan noise figure efektif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa Raman backward-pumping memberi OSNR lebih baik daripada EDFA terpusat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa Raman backward-pumping memberi OSNR lebih baik daripada EDFA terpusat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penguatan terdistribusi Raman dan perbaikan noise figure efektif</em>.</li><li>Fokus kajian teknis mengenai keunggulan sistem Raman terdistribusi.</li><li>Mitigasi kesalahan desain praktis: menghubungkan pompa Raman daya tinggi ($500\text{ mW}$) pada konektor kotor sehingga ujung serat langsung terbakar (fiber fuse).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyuntikkan pompa Raman berlawanan arah dari ujung penerima ke dalam serat transmisi sendiri, sinyal diperkuat sejak masih berjarak puluhan kilometer sebelum jatuh ke lantai derau, menghasilkan $NF_{eff}$ negatif ($-1\text{ hingga }-3\text{ dB}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan konfigurasi backward-pumping agar fluktuasi pompa tidak menular langsung ke sinyal; 2. Hitung peningkatan margin OSNR dibanding EDFA saja; 3. Kombinasikan hybrid Raman + EDFA untuk span ultra-panjang ($>150\text{ km}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah span jarak jauh $160\text{ km}$ ($\alpha = 0{,}20\text{ dB/km}$, rugi total $32\text{ dB}$) menggunakan EDFA murni ($P_{out} = +2\text{ dBm}$, $P_{in} = -30\text{ dBm}$, $NF = 5\text{ dB}$). Jika penguat hybrid Raman backward-pumped memberikan $NF_{eff} = -1\text{ dB}$ (membaik $6\text{ dB}$), hitung peningkatan $OSNR$ akhir di penerima. <em>Kunci singkat:</em> $OSNR_{EDFA} = 58 - 30 - 5 = 23\text{ dB}$, sedangkan $OSNR_{hybrid} = 58 - 30 - (-1) = 29\text{ dB}$ (peningkatan bersih $+6\text{ dB}$). <em>Latihan:</em> Hitung $OSNR$ akhir jika $NF_{eff}$ hybrid Raman bernilai $+0{,}5\text{ dB}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keunggulan sistem Raman terdistribusi tanpa membahas optimasi power spectral pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip hamburan Raman terstimulasi (SRS) untuk penguatan optik</em> dengan penerapan di <em>Keselamatan daya tinggi dan fenomena fiber fuse pada penguat Raman</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Raman &amp; Semiconductor Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pompa Raman daya tinggi ($500\text{ mW}$) pada konektor kotor sehingga ujung serat langsung terbakar (fiber fuse).</p>

  </details>

  <details>
  <summary><h3>C. Keselamatan daya tinggi dan fenomena fiber fuse pada penguat Raman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi risiko bahaya mata Kelas 4 dan kerusakan katastropik kabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi risiko bahaya mata Kelas 4 dan kerusakan katastropik kabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Keselamatan daya tinggi dan fenomena fiber fuse pada penguat Raman</em>.</li><li>Fokus kajian teknis mengenai protokol keselamatan praktis Raman.</li><li>Mitigasi kesalahan desain praktis: melepas patch cord pada port pompa Raman aktif tanpa mematikan laser atau sistem APR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya pompa Raman ratusan miliwatt hingga watt jauh melampaui batas aman mata ($>10\text{ mW}$) dan dapat memicu gelombang leleh plasma berjalan (fiber fuse) bila ada debu atau tekukan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang interlock pengaman otomatis (APR: Automatic Power Reduction) saat kabel putus; 2. Wajibkan inspeksi kebersihan konektor sebelum menyalakan pompa; 3. Gunakan kacamata pelindung khusus pita $1.450\text{ nm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya pompa Raman $1{,}0\text{ W}$ melewati inti SMF seluas $80\,\mu\text{m}^2$. Hitung kerapatan daya rata-rata di inti. <em>Kunci singkat:</em> $1{,}0 / (8 \times 10^{-7}\text{ cm}^2) = 1{,}25\text{ MW/cm}^2$! <em>Latihan:</em> Apa yang terjadi bila seseorang menatap langsung ujung serat tanpa kacamata pelindung?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas protokol keselamatan praktis Raman tanpa membahas regulasi ANSI Z136 rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penguatan terdistribusi Raman dan perbaikan noise figure efektif</em> agar siap dipakai pada analisis <em>Prinsip kerja Semiconductor Optical Amplifier (SOA)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Raman &amp; Semiconductor Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas patch cord pada port pompa Raman aktif tanpa mematikan laser atau sistem APR.</p>

  </details>

  <details>
  <summary><h3>D. Prinsip kerja Semiconductor Optical Amplifier (SOA)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami penguatan optik berbasis injeksi arus listrik pada pandu gelombang semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami penguatan optik berbasis injeksi arus listrik pada pandu gelombang semikonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Prinsip kerja Semiconductor Optical Amplifier (SOA)</em>.</li><li>Fokus kajian teknis mengenai struktur dan fungsi SOA.</li><li>Mitigasi kesalahan desain praktis: menggunakan SOA tanpa mempertimbangkan efek crosstalk antar-kanal akibat waktu hidup pembawa singkat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SOA menyerupai dioda laser yang kedua ujungnya dilapisi anti-refleksi kuat agar tidak berosilasi sendiri; ia berukuran sangat kompak, mudah diintegrasi ke cip fotonik, dan dapat bekerja cepat sebagai sakelar gerbang optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri arus injeksi DC di atas ambang transparansi; 2. Pastikan reflektansi ujung sangat kecil ($<10^{-4}$) untuk menekan riak gain; 3. Evaluasi keterbatasan noise figure dan saturasi cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rongga dioda laser Fabry-Perot biasanya memiliki reflektansi faset $R \approx 30\%$, sedangkan SOA mewajibkan lapisan antirefleksi ekstrem agar riak penguatan (*gain ripple*) tetap kecil. Hitung rugi pantulan dalam dB jika reflektansi faset SOA ditekan menjadi $R = 10^{-4}$ ($0{,}01\%$) dan bandingkan dengan laser Fabry-Perot. <em>Kunci singkat:</em> Reflektansi SOA setara $-10\log_{10}(10^{-4}) = 40\text{ dB}$ rugi balik (laser FP hanya $5{,}2\text{ dB}$), selisih $34{,}8\text{ dB}$ sehingga SOA tidak berosilasi menjadi laser. <em>Latihan:</em> Berapa rugi balik faset jika reflektansi lapisan AR hanya mencapai $R = 10^{-3}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur dan fungsi SOA tanpa menguraikan persamaan pembawa muatan cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Keselamatan daya tinggi dan fenomena fiber fuse pada penguat Raman</em> utuh, parameter di sini diteruskan ke <em>Keterbatasan SOA pada WDM: crosstalk XGM dan noise figure lebih tinggi</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14 &amp; Bab 21 (Raman &amp; SOA)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SOA tanpa mempertimbangkan efek crosstalk antar-kanal akibat waktu hidup pembawa singkat.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan SOA pada WDM: crosstalk XGM dan noise figure lebih tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memutuskan kapan SOA sebaiknya dipakai atau dihindari dibanding EDFA.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan SOA sebaiknya dipakai atau dihindari dibanding EDFA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Keterbatasan SOA pada WDM: crosstalk XGM dan noise figure lebih tinggi</em>.</li><li>Fokus kajian teknis mengenai subbab ini memfokuskan pada kompromi praktis SOA vs EDFA.</li><li>Mitigasi kesalahan desain praktis: memasang beberapa SOA berantai di jaringan DWDM panjang sehingga crosstalk XGM menghancurkan sinyal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena waktu hidup pembawa semikonduktor sangat pendek ($\sim 100\text{ ps}$), perubahan daya satu kanal langsung memodulasi penguatan kanal lain (Cross-Gain Modulation/XGM); selain itu $NF$ SOA ($6\text{–}9\text{ dB}$) lebih buruk dari EDFA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari memakai SOA jenuh untuk menguatkan puluhan kanal WDM intensitas tinggi sekaligus; 2. Manfaatkan SOA pada kanal tunggal, pre-amp kompak terintegrasi, atau sakelar optik; 3. Pilih EDFA untuk tulang punggung DWDM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan $NF$ tipikal EDFA ($4{,}5\text{ dB}$) terhadap SOA ($8{,}0\text{ dB}$). Berapa dB penalti OSNR jika mengganti EDFA dengan SOA? <em>Kunci singkat:</em> Penalti sebesar $3{,}5\text{ dB}$ per penguat. <em>Latihan:</em> Pada situasi apa sifat cepat pembawa SOA justru menjadi keuntungan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada kompromi praktis SOA vs EDFA tanpa membahas aplikasi konversi panjang gelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Prinsip kerja Semiconductor Optical Amplifier (SOA)</em> dan mendasari keputusan pada <em>Desain rantai $N$ span EDFA identik dengan kompensasi penuh rugi</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (Raman &amp; Semiconductor Amplifiers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang beberapa SOA berantai di jaringan DWDM panjang sehingga crosstalk XGM menghancurkan sinyal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penguat Berantai, Budget OSNR, dan Tautan Jarak Jauh</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penguat Berantai, Budget OSNR, dan Tautan Jarak Jauh melalui rangkaian materi: Desain rantai $N$ span EDFA identik dengan kompensasi penuh rugi, Mengoptimalkan panjang jarak antar-penguat (span length), Penentuan daya luncur optimal (sweet spot OSNR vs nonlinearitas), Noise figure efektif dari penguat berantai (rumus Friis), Perancangan margin OSNR untuk penuaan sistem dan perbaikan kabel.</p>

  <details>
  <summary><h3>A. Desain rantai $N$ span EDFA identik dengan kompensasi penuh rugi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung daya luncur, gain, dan total akumulasi derau ASE pada $N$ span.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya luncur, gain, dan total akumulasi derau ASE pada $N$ span.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Desain rantai $N$ span EDFA identik dengan kompensasi penuh rugi</em>.</li><li>Fokus kajian teknis mengenai rantai EDFA ideal.</li><li>Mitigasi kesalahan desain praktis: menghitung $OSNR$ satu span lalu lupa mengurangi $10\log_{10}(N)$ untuk sistem multi-span.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika setiap penguat tepat mengganti rugi satu span ($G = e^{\alpha L}$), daya sinyal tetap sama di setiap ujung span, sementara daya derau ASE bertambah secara linier sehingga $OSNR$ turun sebesar $10\log_{10}(N)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi per span $L_{span} = \alpha L$; 2. Setel gain tiap EDFA sama dengan $L_{span}$; 3. Hitung $OSNR(N) = 58 + P_{in} - NF - 10\log_{10}(N)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur $800\text{ km}$ dibagi $10$ span @ $80\text{ km}$ ($0{,}22\text{ dB/km}$, rugi $17{,}6\text{ dB}$). Jika $P_{out} = +2\text{ dBm}$ ($P_{in} = -15{,}6\text{ dBm}$) dan $NF = 5\text{ dB}$, hitung $OSNR$ akhir. <em>Kunci singkat:</em> $58 - 15{,}6 - 5 - 10 = 27{,}4\text{ dB}$. <em>Latihan:</em> Berapa $OSNR$ bila dibagi menjadi $16$ span @ $50\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rantai EDFA ideal tanpa membahas nonlinearitas Kerr jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keterbatasan SOA pada WDM: crosstalk XGM dan noise figure lebih tinggi</em>, uraian ini membuka jalan menuju <em>Mengoptimalkan panjang jarak antar-penguat (span length)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (System Applications &amp; OSNR)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $OSNR$ satu span lalu lupa mengurangi $10\log_{10}(N)$ untuk sistem multi-span.</p>

  </details>

  <details>
  <summary><h3>B. Mengoptimalkan panjang jarak antar-penguat (span length)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan biaya pembangunan hut penguat terhadap penurunan tajam OSNR.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan biaya pembangunan hut penguat terhadap penurunan tajam OSNR.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Mengoptimalkan panjang jarak antar-penguat (span length)</em>.</li><li>Fokus kajian teknis mengenai optimasi jarak span linier.</li><li>Mitigasi kesalahan desain praktis: memperpanjang jarak span melewati $120\text{ km}$ tanpa mempertimbangkan jatuhnya $OSNR$ di bawah ambang penerima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memperpendek jarak antar-penguat dari $100\text{ km}$ ke $50\text{ km}$ memangkas rugi per span $10\text{ dB}$ dan menaikkan $OSNR$ akhir sekitar $+7\text{ dB}$, namun menggandakan jumlah stasiun dan biaya perawatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan dua pilihan jarak span (misal $80\text{ km}$ vs $100\text{ km}$); 2. Hitung $OSNR$ akhir dan margin nonlinear kedua opsi; 3. Pilih jarak terpanjang yang masih menyisakan margin $OSNR$ aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jalur total $1.000\text{ km}$, bandingkan jumlah penguat dan rugi span ($0{,}20\text{ dB/km}$) untuk span $100\text{ km}$ ($10$ span) vs $50\text{ km}$ ($20$ span). <em>Kunci singkat:</em> $100\text{ km}$: $20\text{ dB/span}$; $50\text{ km}$: $10\text{ dB/span}$ (selisih $+7\text{ dB}$ OSNR setelah dikurangi $+3\text{ dB}$ dari $2\times$ jumlah span!). <em>Latihan:</em> Kapan span pendek wajib dipilih meski lebih mahal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas optimasi jarak span linier tanpa membahas anggaran konstruksi sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Desain rantai $N$ span EDFA identik dengan kompensasi penuh rugi</em> dengan penerapan di <em>Penentuan daya luncur optimal (sweet spot OSNR vs nonlinearitas)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (System Applications &amp; OSNR)</p>

  <h4>Kesalahan umum</h4>
  <p>Memperpanjang jarak span melewati $120\text{ km}$ tanpa mempertimbangkan jatuhnya $OSNR$ di bawah ambang penerima.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan daya luncur optimal (sweet spot OSNR vs nonlinearitas)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa kurva kualitas sinyal terhadap daya berbentuk lonceng terbalik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa kurva kualitas sinyal terhadap daya berbentuk lonceng terbalik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penentuan daya luncur optimal (sweet spot OSNR vs nonlinearitas)</em>.</li><li>Fokus kajian teknis mengenai konsep sweet spot daya.</li><li>Mitigasi kesalahan desain praktis: menyetel daya luncur ke batas maksimum penguat dengan asumsi 'makin kuat selalu makin bagus'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di daya terlalu rendah, kualitas sinyal rusak oleh derau ASE (OSNR buruk); di daya terlalu tinggi, efek nonlinear Kerr (SPM/XPM/FWM) mendominasi; titik puncak optimal berada tepat di perpotongan keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot perkiraan $Q$-factor atau BER terhadap daya luncur per kanal ($P_{ch}$); 2. Kenali kemiringan linier (kiri) dan jatuh tajam nonlinear (kanan); 3. Operasikan sistem di dekat titik optimum dikurangi margin aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan DWDM, $P_{ch} = -2\text{ dBm}$ memberi $Q = 10\text{ dB}$, $P_{ch} = +1\text{ dBm}$ memberi $Q = 12\text{ dB}$, dan $P_{ch} = +4\text{ dBm}$ turun ke $Q = 9\text{ dB}$. Di mana titik operasi optimal? <em>Kunci singkat:</em> Sekitar $+1\text{ dBm}$ per kanal. <em>Latihan:</em> Mengapa menaikkan daya pompa EDFA saat terjadi gangguan belum tentu memperbaiki BER?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep sweet spot daya tanpa menurunkan persamaan Gaussian Noise penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Mengoptimalkan panjang jarak antar-penguat (span length)</em> agar siap dipakai pada analisis <em>Noise figure efektif dari penguat berantai (rumus Friis)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (System Applications &amp; OSNR)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel daya luncur ke batas maksimum penguat dengan asumsi 'makin kuat selalu makin bagus'.</p>

  </details>

  <details>
  <summary><h3>D. Noise figure efektif dari penguat berantai (rumus Friis)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung dampak urutan pemasangan penguat dan elemen pasif terhadap NF total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dampak urutan pemasangan penguat dan elemen pasif terhadap NF total.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Noise figure efektif dari penguat berantai (rumus Friis)</em>.</li><li>Fokus kajian teknis mengenai kaidah Friis optik.</li><li>Mitigasi kesalahan desain praktis: memasang VOA atau DCF langsung di depan input preamp untuk meredam daya lemah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut rumus Friis $F_{tot} = F_1 + (F_2 - 1)/G_1$, setiap elemen pasif berugi $L$ di depan penguat pertama langsung menaikkan $NF$ sistem sebesar rugi tersebut dalam desibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan seluruh gain dan noise figure ke skala linier; 2. Hitung $F_{tot}$ dari depan ke belakang; 3. Letakkan elemen berugi besar (seperti DCF atau mux) di mid-stage atau setelah preamp.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah filter berugi $L = 3\text{ dB}$ dipasang tepat di depan preamp ber-$NF = 4\text{ dB}$, berapa $NF$ efektif gabungan keduanya? <em>Kunci singkat:</em> $3 + 4 = 7\text{ dB}$ (sangat merugikan OSNR!). <em>Latihan:</em> Di mana posisi ideal filter/DCF pada penguat dua tahap?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kaidah Friis optik tanpa menurunkan batas kuantum ASE.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penentuan daya luncur optimal (sweet spot OSNR vs nonlinearitas)</em> utuh, parameter di sini diteruskan ke <em>Perancangan margin OSNR untuk penuaan sistem dan perbaikan kabel</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (System Applications &amp; OSNR)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VOA atau DCF langsung di depan input preamp untuk meredam daya lemah.</p>

  </details>

  <details>
  <summary><h3>E. Perancangan margin OSNR untuk penuaan sistem dan perbaikan kabel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyisakan cadangan kualitas sinyal agar jaringan tetap hidup sepanjang $15\text{–}20\text{ tahun}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisakan cadangan kualitas sinyal agar jaringan tetap hidup sepanjang $15\text{–}20\text{ tahun}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perancangan margin OSNR untuk penuaan sistem dan perbaikan kabel</em>.</li><li>Fokus kajian teknis mengenai margin desain OSNR akhir.</li><li>Mitigasi kesalahan desain praktis: merancang jaringan tepat di batas minimum $OSNR$ awal (BOL) sehingga langsung gagal saat menua.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sama seperti anggaran daya, anggaran $OSNR$ wajib menyisakan margin (biasanya $2\text{–}3\text{ dB}$) guna menyerap kenaikan rugi kabel tua, penuaan laser pompa, dan tambahan sambungan perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $OSNR$ akhir sistem (EOL: end-of-life); 2. Kurangi dengan batas $OSNR$ minimum transceiver (pada target BER pra-FEC); 3. Pastikan sisa margin minimal $2\text{–}3\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan memiliki $OSNR_{EOL} = 18\text{ dB}$, sedangkan modul koheren 100G membutuhkan minimum $OSNR = 14\text{ dB}$. Berapa margin $OSNR$ yang tersedia? <em>Kunci singkat:</em> $18 - 14 = 4\text{ dB}$ (sangat aman). <em>Latihan:</em> Apa dampaknya jika $2$ insiden perbaikan menambah rugi $2\text{ dB}$ pada satu span?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas margin desain OSNR akhir tanpa membahas manajemen alarm NMS.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Noise figure efektif dari penguat berantai (rumus Friis)</em> dan mendasari keputusan pada <em>Prinsip difraksi Bragg pada Modulator Akusto-Optik (AOM)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (System Applications &amp; OSNR)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jaringan tepat di batas minimum $OSNR$ awal (BOL) sehingga langsung gagal saat menua.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Modulator Akusto-Optik (AOM) dan Magneto-Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Modulator Akusto-Optik (AOM) dan Magneto-Optik melalui rangkaian materi: Prinsip difraksi Bragg pada Modulator Akusto-Optik (AOM), Efek Faraday dan prinsip kerja isolator optik non-resiprokal, Sirkulator optik tiga dan empat port untuk jaringan dua arah, Modulator termo-optik dan sakelar lambat berbasis pemanas mikro, Perbandingan ringkas modulator EO, EAM, AOM, dan TO.</p>

  <details>
  <summary><h3>A. Prinsip difraksi Bragg pada Modulator Akusto-Optik (AOM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana gelombang suara ultrasonik bertindak sebagai kisi difraksi bergerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana gelombang suara ultrasonik bertindak sebagai kisi difraksi bergerak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Prinsip difraksi Bragg pada Modulator Akusto-Optik (AOM)</em>.</li><li>Fokus kajian teknis mengenai prinsip dasar AOM.</li><li>Mitigasi kesalahan desain praktis: memakai AOM untuk modulasi komunikasi $10\text{ Gbps}$ padahal kecepatannya dibatasi waktu lintas akustik (MHz).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transduser piezoelektrik membangkitkan gelombang akustik di kristal yang memodulasi indeks bias secara periodik; berkas cahaya yang datang pada sudut Bragg terbelokkan dan bergeser frekuensinya sebesar frekuensi RF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang gelombang akustik $\Lambda_a = v_a / f_{RF}$; 2. Atur sudut datang ke sudut Bragg $\sin\theta_B = \lambda / (2n\Lambda_a)$; 3. Kendalikan amplitudo RF untuk memodulasi intensitas difraksi orde-1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kristal $\text{TeO}_2$ memiliki $v_a = 4.200\text{ m/s}$ digerakkan RF $f_{RF} = 100\text{ MHz}$. Hitung panjang gelombang akustik $\Lambda_a$. <em>Kunci singkat:</em> $\Lambda_a = 4200 / 10^8 = 42\,\mu\text{m}$. <em>Latihan:</em> Berapa pergeseran frekuensi optik berkas difraksi orde $+1$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dasar AOM tanpa membahas aplikasi Q-switching laser solid-state.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perancangan margin OSNR untuk penuaan sistem dan perbaikan kabel</em>, uraian ini membuka jalan menuju <em>Efek Faraday dan prinsip kerja isolator optik non-resiprokal</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Acousto-Optics &amp; Thermo-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai AOM untuk modulasi komunikasi $10\text{ Gbps}$ padahal kecepatannya dibatasi waktu lintas akustik (MHz).</p>

  </details>

  <details>
  <summary><h3>B. Efek Faraday dan prinsip kerja isolator optik non-resiprokal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa cahaya hanya diizinkan lewat satu arah untuk melindungi laser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa cahaya hanya diizinkan lewat satu arah untuk melindungi laser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Efek Faraday dan prinsip kerja isolator optik non-resiprokal</em>.</li><li>Fokus kajian teknis mengenai isolator magneto-optik.</li><li>Mitigasi kesalahan desain praktis: mengabaikan isolator pada laser semikonduktor DFB berkoherensi tinggi sehingga pantulan kecil memicu hopping mode.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan magnet sejajar arah rambat memutar bidang polarisasi cahaya sebesar $45^\circ$ melalui efek Faraday secara non-resiprokal; kombinasi dua polarizer bersudut $45^\circ$ meneruskan cahaya maju dan memblokir pantulan balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah panah maju pada badan isolator; 2. Pastikan insertion loss arah maju kecil ($<0{,}5\text{–}1{,}0\text{ dB}$); 3. Verifikasi isolasi arah balik ($>30\text{–}50\text{ dB}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Isolator memiliki rugi maju $0{,}5\text{ dB}$ dan isolasi balik $40\text{ dB}$. Bila pantulan balik $1\text{ mW}$ masuk dari keluaran, berapa daya yang berhasil kembali ke laser? <em>Kunci singkat:</em> $10^{-4} \times 1\text{ mW} = 0{,}1\,\mu\text{W}$ ($-40\text{ dBm}$). <em>Latihan:</em> Apa risiko memasang isolator optik terbalik arah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas isolator magneto-optik tanpa menguraikan fisika domain magnet YIG.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip difraksi Bragg pada Modulator Akusto-Optik (AOM)</em> dengan penerapan di <em>Sirkulator optik tiga dan empat port untuk jaringan dua arah</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Acousto-Optics &amp; Thermo-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan isolator pada laser semikonduktor DFB berkoherensi tinggi sehingga pantulan kecil memicu hopping mode.</p>

  </details>

  <details>
  <summary><h3>C. Sirkulator optik tiga dan empat port untuk jaringan dua arah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan perutean non-resiprokal untuk memisahkan sinyal maju dan pantulan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan perutean non-resiprokal untuk memisahkan sinyal maju dan pantulan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Sirkulator optik tiga dan empat port untuk jaringan dua arah</em>.</li><li>Fokus kajian teknis mengenai fungsi sirkulator tiga port.</li><li>Mitigasi kesalahan desain praktis: menukar port 2 dan port 3 sehingga sinyal pantulan FBG hilang terblokir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulator optik mengarahkan cahaya dari Port 1 ke Port 2, dan dari Port 2 ke Port 3 dengan isolasi tinggi kembali ke Port 1; sangat ideal dipasangkan dengan kisi Bragg (FBG/CFBG) atau transmisi dua arah satu serat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan arah siklus port ($1\to 2\to 3$); 2. Pastikan rugi antar-port sesuai anggaran daya; 3. Evaluasi crosstalk antar-arah pada panjang gelombang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah tautan FBG memakai sirkulator ($0{,}8\text{ dB}$ per lintasan), berapa total rugi sirkulator saat sinyal masuk (Port $1\to 2$) lalu kembali terpantul (Port $2\to 3$)? <em>Kunci singkat:</em> $2 \times 0{,}8 = 1{,}6\text{ dB}$ (jauh lebih hemat dibanding splitter $50:50$ yang rugi $6\text{ dB}$ bolak-balik!). <em>Latihan:</em> Berapa dB penghematan dibanding splitter $3\text{ dB}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi sirkulator tiga port tanpa membahas konstruksi kristal birefringent internal.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efek Faraday dan prinsip kerja isolator optik non-resiprokal</em> agar siap dipakai pada analisis <em>Modulator termo-optik dan sakelar lambat berbasis pemanas mikro</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Acousto-Optics &amp; Thermo-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar port 2 dan port 3 sehingga sinyal pantulan FBG hilang terblokir.</p>

  </details>

  <details>
  <summary><h3>D. Modulator termo-optik dan sakelar lambat berbasis pemanas mikro</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan koefisien termo-optik ($dn/dT$) untuk penyetelan fase statis berrugi rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan koefisien termo-optik ($dn/dT$) untuk penyetelan fase statis berrugi rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Modulator termo-optik dan sakelar lambat berbasis pemanas mikro</em>.</li><li>Fokus kajian teknis mengenai penyetelan termo-optik praktis.</li><li>Mitigasi kesalahan desain praktis: menempatkan dua pemanas termo-optik bersebelahan terlalu rapat tanpa parit isolasi termal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada fotonika silikon ($dn/dT \approx 1{,}86 \times 10^{-4}/^\circ\text{C}$), pemanas logam tipis di atas waveguide menggeser fase sebesar $\pi$ hanya dengan beberapa miliwatt daya untuk switch, VOA, dan kalibrasi cincin resonator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung perubahan indeks $\Delta n = (dn/dT)\Delta T$; 2. Pastikan isolasi termal antar-elemen agar tidak terjadi crosstalk panas; 3. Gunakan untuk kecepatan mikrodetik hingga milidetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa kenaikan suhu $\Delta T$ agar silikon sepanjang $L = 100\,\mu\text{m}$ menghasilkan pergeseran fase $\pi$ pada $\lambda = 1{,}55\,\mu\text{m}$ ($\Delta n = \lambda / (2L)$)? <em>Kunci singkat:</em> $\Delta n = 1{,}55 / 200 = 0{,}00775$; $\Delta T = 0{,}00775 / (1{,}86 \times 10^{-4}) \approx 41{,}7^\circ\text{C}$. <em>Latihan:</em> Mengapa modulator termo-optik tidak cocok untuk laju data gigabit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyetelan termo-optik praktis tanpa membahas simulasi termal konduksi 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sirkulator optik tiga dan empat port untuk jaringan dua arah</em> utuh, parameter di sini diteruskan ke <em>Perbandingan ringkas modulator EO, EAM, AOM, dan TO</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Acousto-Optics &amp; Thermo-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan dua pemanas termo-optik bersebelahan terlalu rapat tanpa parit isolasi termal.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan ringkas modulator EO, EAM, AOM, dan TO</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih teknologi modulasi paling tepat berdasarkan kecepatan, rugi, dan biaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknologi modulasi paling tepat berdasarkan kecepatan, rugi, dan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perbandingan ringkas modulator EO, EAM, AOM, dan TO</em>.</li><li>Fokus kajian teknis mengenai subbab ini menyintesis pilihan jenis modulator lintas Bab 5, 6, dan 11.</li><li>Mitigasi kesalahan desain praktis: memakai pemanas termo-optik untuk aplikasi pemodulasian pulsa nanodetik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MZM EO unggul untuk $>40\text{ GHz}$ rendah chirp; EAM unggul untuk integrasi kompak EML; AOM unggul untuk pergeseran frekuensi dan Q-switching; termo-optik unggul untuk penyetelan fase lambat berbiaya rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan target frekuensi modulasi (Hz–MHz vs GHz); 2. Evaluasi apakah butuh kendali fase murni atau hanya intensitas; 3. Cocokkan rugi sisip dan anggaran daya listrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan heterodin membutuhkan pergeseran frekuensi berkas laser sebesar $80\text{ MHz}$ menggunakan Modulator Akusto-Optik (AOM), sedangkan sakelar rute termal (TO) memiliki waktu naik $t_r = 2\text{ ms}$. Hitung estimasi bandwidth termal TO ($f_{3dB} \approx 0{,}35 / t_r$) dan bandingkan terhadap bandwidth AOM $80\text{ MHz}$. <em>Kunci singkat:</em> Bandwidth TO hanya $f_{3dB} \approx 0{,}35 / (2\times 10^{-3}) = 175\text{ Hz}$, sehingga AOM sekitar $4{,}57\times 10^5$ kali lebih cepat untuk modulasi/pergeseran frekuensi. <em>Latihan:</em> Hitung estimasi bandwidth modulator elektro-optik (EO) dengan waktu naik $t_r = 10\text{ ps}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis pilihan jenis modulator lintas Bab 5, 6, dan 11.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Modulator termo-optik dan sakelar lambat berbasis pemanas mikro</em> dan mendasari keputusan pada <em>Perbandingan LED, laser Fabry-Perot (FP), DFB, dan VCSEL</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 20 (Acousto-Optics &amp; Thermo-Optics)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pemanas termo-optik untuk aplikasi pemodulasian pulsa nanodetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sumber Cahaya Terkait: Dioda Laser (LD) dan LED (Ringkas)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sumber Cahaya Terkait: Dioda Laser (LD) dan LED (Ringkas) melalui rangkaian materi: Perbandingan LED, laser Fabry-Perot (FP), DFB, dan VCSEL, Arus ambang ($I_{th}$), efisiensi kemiringan, dan ketergantungan suhu, Stabilitas panjang gelombang laser DWDM dengan pendingin TEC, Laser tunable pita lebar untuk fleksibilitas jaringan modern, Kaitan lebar garis laser (linewidth) terhadap sistem deteksi koheren.</p>

  <details>
  <summary><h3>A. Perbandingan LED, laser Fabry-Perot (FP), DFB, dan VCSEL</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jenis sumber optik tepat berdasarkan lebar spektrum dan biaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis sumber optik tepat berdasarkan lebar spektrum dan biaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perbandingan LED, laser Fabry-Perot (FP), DFB, dan VCSEL</em>.</li><li>Fokus kajian teknis mengenai subbab ini merangkum pilihan sumber cahaya sebagai pasangan modulator dan penguat.</li><li>Mitigasi kesalahan desain praktis: memakai LED murah untuk tautan single-mode jarak puluhan kilometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LED murah namun berlebar spektrum $40\text{ nm}$ (hanya jarak pendek multimode); laser FP ($2\text{–}3\text{ nm}$) cukup untuk jarak menengah; DFB ($<0{,}1\text{ nm}$) standar tunggal DWDM; VCSEL sangat efisien untuk pusat data $850\text{ nm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas dispersi kromatik/modal jalur; 2. Cocokkan biaya modul terhadap target jarak; 3. Evaluasi kebutuhan pendinginan TEC untuk stabilitas panjang gelombang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumber $1.550\text{ nm}$ harus mentransmisikan $10\text{ Gbps}$ sejauh $40\text{ km}$ pada serat G.652 ($D = 17\text{ ps/(nm}\cdot\text{km)}$). Bandingkan pelebaran pulsa antara laser Fabry-Perot ($\Delta\lambda = 3{,}0\text{ nm}$) dan laser DFB ($\Delta\lambda = 0{,}02\text{ nm}$). <em>Kunci singkat:</em> Laser FP mengalami $\Delta\tau = 17 \times 40 \times 3{,}0 = 2.040\text{ ps}$ ($20{,}4$ kali lebar slot bit $100\text{ ps}$, gagal), sedangkan laser DFB hanya $13{,}6\text{ ps}$ ($13{,}6\%$ slot bit, lolos). <em>Latihan:</em> Hitung pelebaran pulsa pada jarak yang sama jika memakai LED berlebar spektrum $\Delta\lambda = 40\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum pilihan sumber cahaya sebagai pasangan modulator dan penguat tanpa membahas fisika rongga laser penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perbandingan ringkas modulator EO, EAM, AOM, dan TO</em>, uraian ini membuka jalan menuju <em>Arus ambang ($I_{th}$), efisiensi kemiringan, dan ketergantungan suhu</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 16–17 (Semiconductor Lasers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai LED murah untuk tautan single-mode jarak puluhan kilometer.</p>

  </details>

  <details>
  <summary><h3>B. Arus ambang ($I_{th}$), efisiensi kemiringan, dan ketergantungan suhu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca kurva daya-arus ($L-I$) dioda laser untuk mengatur arus bias kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva daya-arus ($L-I$) dioda laser untuk mengatur arus bias kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Arus ambang ($I_{th}$), efisiensi kemiringan, dan ketergantungan suhu</em>.</li><li>Fokus kajian teknis mengenai kurva $L-I$ praktis.</li><li>Mitigasi kesalahan desain praktis: membiarkan arus bias jatuh di bawah $I_{th}$ pada bit '0' yang memicu turn-on delay dan chirp besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda laser hanya memancarkan cahaya koheren di atas arus ambang ($I > I_{th}$); kenaikan suhu meningkatkan $I_{th}$ secara eksponensial sehingga laser komunikasi DWDM dilengkapi pendingin TEC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur titik lutut $I_{th}$ dari kurva $L-I$; 2. Hitung efisiensi kemiringan $\eta_s = \Delta P / \Delta I$; 3. Setel titik kerja aman di atas $I_{th}$ namun di bawah batas daya maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser memiliki $I_{th} = 15\text{ mA}$ dan efisiensi kemiringan $0{,}25\text{ mW/mA}$. Berapa daya keluaran pada arus injeksi $I = 35\text{ mA}$? <em>Kunci singkat:</em> $P = 0{,}25 \times (35 - 15) = 5{,}0\text{ mW}$. <em>Latihan:</em> Berapa daya jika $I_{th}$ naik menjadi $25\text{ mA}$ akibat panas pada arus sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kurva $L-I$ praktis tanpa menurunkan persamaan laju pembawa laser.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perbandingan LED, laser Fabry-Perot (FP), DFB, dan VCSEL</em> dengan penerapan di <em>Stabilitas panjang gelombang laser DWDM dengan pendingin TEC</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 16–17 (Semiconductor Lasers)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan arus bias jatuh di bawah $I_{th}$ pada bit '0' yang memicu turn-on delay dan chirp besar.</p>

  </details>

  <details>
  <summary><h3>C. Stabilitas panjang gelombang laser DWDM dengan pendingin TEC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengendalikan pergeseran panjang gelombang akibat suhu agar tidak keluar dari grid ITU-T.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan pergeseran panjang gelombang akibat suhu agar tidak keluar dari grid ITU-T.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Stabilitas panjang gelombang laser DWDM dengan pendingin TEC</em>.</li><li>Fokus kajian teknis mengenai kebutuhan stabilisasi termal DWDM.</li><li>Mitigasi kesalahan desain praktis: menggunakan laser tak didinginkan pada jaringan DWDM spasi $50\text{ GHz}$ atau $100\text{ GHz}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa pengendali suhu, panjang gelombang laser DFB bergeser sekitar $+0{,}1\text{ nm/}^\circ\text{C}$; pada grid DWDM rapat $50\text{ GHz}$ ($0{,}4\text{ nm}$), kenaikan $4^\circ\text{C}$ saja langsung menabrak kanal tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau suhu chip laser memakai termistor internal; 2. Gunakan elemen Peltier (TEC) untuk mengunci suhu chip $\pm 0{,}1^\circ\text{C}$; 3. Gunakan wavelength locker etalon untuk sistem DWDM padat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser DWDM memiliki drift $0{,}1\text{ nm/}^\circ\text{C}$. Jika batas izin pergeseran adalah $\pm 0{,}05\text{ nm}$, berapa toleransi kestabilan suhu maksimum? <em>Kunci singkat:</em> $\pm 0{,}05 / 0{,}1 = \pm 0{,}5^\circ\text{C}$. <em>Latihan:</em> Mengapa sistem CWDM (spasi $20\text{ nm}$) tidak membutuhkan TEC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kebutuhan stabilisasi termal DWDM tanpa merancang rangkaian kontrol TEC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Arus ambang ($I_{th}$), efisiensi kemiringan, dan ketergantungan suhu</em> agar siap dipakai pada analisis <em>Laser tunable pita lebar untuk fleksibilitas jaringan modern</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3 (Optical Transmitters)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan laser tak didinginkan pada jaringan DWDM spasi $50\text{ GHz}$ atau $100\text{ GHz}$.</p>

  </details>

  <details>
  <summary><h3>D. Laser tunable pita lebar untuk fleksibilitas jaringan modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal kemudahan pemeliharaan inventori dengan satu modul yang dapat menyetel kanal mana saja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal kemudahan pemeliharaan inventori dengan satu modul yang dapat menyetel kanal mana saja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Laser tunable pita lebar untuk fleksibilitas jaringan modern</em>.</li><li>Fokus kajian teknis mengenai subbab ini mengenalkan manfaat laser tunable.</li><li>Mitigasi kesalahan desain praktis: menyetel panjang gelombang laser tunable di luar pita filter mux yang sudah terpasang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser tunable (seperti struktur SG-DBR atau external cavity) dapat memilih seluruh $80\text{–}96$ kanal C-band secara digital sehingga operator tidak perlu menyimpan puluhan spare transceiver berbeda warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek rentang tuning (misal penuh C-band $1.530\text{–}1.565\text{ nm}$); 2. Evaluasi linewidth ($<100\text{ kHz}$ untuk koheren); 3. Verifikasi kecepatan tuning.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator memiliki jaringan DWDM $80$ kanal. Jika beralih ke transceiver tunable, berapa persen penghematan jenis SKU suku cadang laser yang wajib disimpan? <em>Kunci singkat:</em> Dari $80$ jenis warna menjadi $1$ SKU tunggal ($98{,}75\%$ reduksi variasi!). <em>Latihan:</em> Apa dampak tambahan bila memakai modul tunable pada jaringan rekonfigurasi otomatis ROADM?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan manfaat laser tunable tanpa membahas fisika cermin sampled-grating.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Stabilitas panjang gelombang laser DWDM dengan pendingin TEC</em> utuh, parameter di sini diteruskan ke <em>Kaitan lebar garis laser (linewidth) terhadap sistem deteksi koheren</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3 (Optical Transmitters)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel panjang gelombang laser tunable di luar pita filter mux yang sudah terpasang.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan lebar garis laser (linewidth) terhadap sistem deteksi koheren</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa modulasi fase QPSK/QAM menuntut laser ber-linewidth sangat sempit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa modulasi fase QPSK/QAM menuntut laser ber-linewidth sangat sempit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Kaitan lebar garis laser (linewidth) terhadap sistem deteksi koheren</em>.</li><li>Fokus kajian teknis mengenai pengaruh linewidth pada komunikasi koheren.</li><li>Mitigasi kesalahan desain praktis: memakai laser Fabry-Perot multi-mode pada interferometer jarak jauh atau penerima koheren.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran fase acak dari derau fase laser (linewidth) merusak posisi simbol di konstelasi koheren; format 16-QAM dan 64-QAM umumnya membutuhkan laser ber-linewidth $<100\text{ kHz}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan linewidth laser DFB standar ($\sim 1\text{–}5\text{ MHz}$) terhadap ECL ($<100\text{ kHz}$); 2. Cocokkan terhadap kebutuhan modulasi target; 3. Evaluasi kapasitas koreksi fase DSP penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung koherensi waktu kasar $\tau_c \approx 1 / (\pi \Delta\nu)$ untuk laser ECL ber-linewidth $\Delta\nu = 100\text{ kHz}$. <em>Kunci singkat:</em> $1 / (\pi \times 10^5) \approx 3{,}18\,\mu\text{s}$ (panjang koherensi di serat $\approx 650\text{ m}$!). <em>Latihan:</em> Hitung $\tau_c$ untuk DFB biasa $\Delta\nu = 5\text{ MHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengaruh linewidth pada komunikasi koheren tanpa membahas mekanisme faktor Henry $\alpha_H$.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Laser tunable pita lebar untuk fleksibilitas jaringan modern</em> dan mendasari keputusan pada <em>Prinsip pencampuran sinyal masuk dengan Local Oscillator (LO)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 16–17 (Semiconductor Lasers)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai laser Fabry-Perot multi-mode pada interferometer jarak jauh atau penerima koheren.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Penerima Koheren dan Deteksi Homodin/Heterodin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penerima Koheren dan Deteksi Homodin/Heterodin melalui rangkaian materi: Prinsip pencampuran sinyal masuk dengan Local Oscillator (LO), Peran $90^\circ$ Optical Hybrid dan Balanced Photodetector, Sensitivitas mendekati batas shot-noise dan pemisahan polarisasi, Perbandingan Direct Detection (IM/DD) vs Koheren, Transceiver pluggable koheren modern (400G ZR/ZR+).</p>

  <details>
  <summary><h3>A. Prinsip pencampuran sinyal masuk dengan Local Oscillator (LO)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana deteksi koheren menangkap amplitudo sekaligus fase optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana deteksi koheren menangkap amplitudo sekaligus fase optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Prinsip pencampuran sinyal masuk dengan Local Oscillator (LO)</em>.</li><li>Fokus kajian teknis mengenai prinsip pencampuran koheren.</li><li>Mitigasi kesalahan desain praktis: mengira deteksi langsung (direct detection) biasa mampu membedakan pergeseran fase $0^\circ$ dan $180^\circ$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penerima koheren menggabungkan sinyal lemah ($E_s$) dengan laser lokal kuat ($E_{LO}$); suku silang $2\sqrt{P_s P_{LO}} \cos(\Delta\omega t + \Delta\phi)$ memperkuat sinyal jauh di atas lantai derau termal penerima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan $90^\circ$ optical hybrid untuk memisahkan komponen I dan Q; 2. Gunakan balanced photodetector untuk menekan derau intensitas LO; 3. Ekstrak fase dan amplitudo lewat ADC & DSP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $P_s = 1\,\mu\text{W}$ dan $P_{LO} = 10\text{ mW}$, hitung amplitudo suku silang daya ekuivalen ($2\sqrt{P_s P_{LO}}$). <em>Kunci singkat:</em> $2\sqrt{10^{-6} \times 10^{-2}} = 2 \times 10^{-4}\text{ W} = 200\,\mu\text{W}$ ($200\times$ lebih besar dari $P_s$ sendiri!). <em>Latihan:</em> Apa beda frekuensi antara homodin ($\Delta\omega = 0$) dan heterodin?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip pencampuran koheren tanpa menurunkan algoritma kompensasi CFO DSP.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kaitan lebar garis laser (linewidth) terhadap sistem deteksi koheren</em>, uraian ini membuka jalan menuju <em>Peran $90^\circ$ Optical Hybrid dan Balanced Photodetector</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 10 (Coherent Lightwave Systems)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira deteksi langsung (direct detection) biasa mampu membedakan pergeseran fase $0^\circ$ dan $180^\circ$.</p>

  </details>

  <details>
  <summary><h3>B. Peran $90^\circ$ Optical Hybrid dan Balanced Photodetector</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan komponen In-phase (I) dan Quadrature (Q) sambil menolak derau DC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen In-phase (I) dan Quadrature (Q) sambil menolak derau DC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Peran $90^\circ$ Optical Hybrid dan Balanced Photodetector</em>.</li><li>Fokus kajian teknis mengenai blok optik penerima koheren.</li><li>Mitigasi kesalahan desain praktis: menggunakan satu fotodioda tunggal pada penerima koheren sehingga arus DC LO langsung menjenuhkan TIA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hybrid $90^\circ$ menghasilkan empat keluaran berbeda fase $0^\circ, 90^\circ, 180^\circ, 270^\circ$; sepasang fotodioda seimbang mengurangkan pasangan $180^\circ$ untuk menghapus suku DC kuat dan derau laser LO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan panjang lengan internal hybrid simetris; 2. Pasangkan dua fotodioda identik secara seri (balanced pair); 3. Verifikasi Common-Mode Rejection Ratio (CMRR) tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kedua fotodioda seimbang memiliki CMRR sebesar $25\text{ dB}$, berapa kali lebih kecil derau amplitudo LO yang lolos dibanding detektor tunggal? <em>Kunci singkat:</em> $10^{2{,}5} \approx 316$ kali lebih kecil daya deraunya. <em>Latihan:</em> Apa akibatnya jika responsivitas kedua fotodioda tidak sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas blok optik penerima koheren tanpa membahas desain IC ADC kecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip pencampuran sinyal masuk dengan Local Oscillator (LO)</em> dengan penerapan di <em>Sensitivitas mendekati batas shot-noise dan pemisahan polarisasi</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 24 (Optical Fiber Communications)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu fotodioda tunggal pada penerima koheren sehingga arus DC LO langsung menjenuhkan TIA.</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas mendekati batas shot-noise dan pemisahan polarisasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa penerima koheren unggul jauh dalam kapasitas dan sensitivitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa penerima koheren unggul jauh dalam kapasitas dan sensitivitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Sensitivitas mendekati batas shot-noise dan pemisahan polarisasi</em>.</li><li>Fokus kajian teknis mengenai kapasitas penerima koheren.</li><li>Mitigasi kesalahan desain praktis: memakai PMF di seluruh rute panjang padahal penerima koheren sudah memisahkan polarisasi secara digital.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena daya LO yang besar membuat derau shot LO mendominasi derau termal, penerima koheren mudah mendekati batas kuantum; Polarization Beam Splitter (PBS) memisahkan dua polarisasi X dan Y secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan daya LO cukup untuk mengalahkan derau termal TIA; 2. Gunakan PBS di kedua jalur sinyal dan LO; 3. Serahkan pelacakan rotasi polarisasi serat kepada blok DSP $2\times 2$ MIMO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila penerima koheren dual-polarization beroperasi pada $64\text{ Gbaud}$ DP-16QAM ($8$ bit/simbol), berapa total laju bit mentahnya? <em>Kunci singkat:</em> $64 \times 8 = 512\text{ Gbps}$ dari satu panjang gelombang tunggal! <em>Latihan:</em> Berapa laju bersih bila overhead FEC adalah $20\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kapasitas penerima koheren tanpa membahas detail algoritma equalizer CMA.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Peran $90^\circ$ Optical Hybrid dan Balanced Photodetector</em> agar siap dipakai pada analisis <em>Perbandingan Direct Detection (IM/DD) vs Koheren</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 10 (Coherent Lightwave Systems)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai PMF di seluruh rute panjang padahal penerima koheren sudah memisahkan polarisasi secara digital.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Direct Detection (IM/DD) vs Koheren</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih arsitektur penerima yang seimbang antara biaya, konsumsi daya, dan jangkauan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur penerima yang seimbang antara biaya, konsumsi daya, dan jangkauan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Perbandingan Direct Detection (IM/DD) vs Koheren</em>.</li><li>Fokus kajian teknis mengenai subbab ini membandingkan kedua arsitektur penerima.</li><li>Mitigasi kesalahan desain praktis: memasang transceiver koheren mahal dan boros listrik di dalam koneksi antar-rak sejauh $50\text{ m}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IM/DD (OOK atau PAM4) sangat murah dan hemat daya untuk pusat data pendek ($<10\text{ km}$); koheren menjadi standar wajib untuk jarak menengah-jauh ($>40\text{–}80\text{ km}$) dan tulang punggung berkapasitas terabit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jarak tempuh dan anggaran daya listrik per bit (pJ/bit); 2. Evaluasi kebutuhan kompensasi dispersi dan OSNR; 3. Pilih IM/DD untuk rak pendek dan koheren untuk metro/long-haul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul IM/DD 100G memakan $3{,}5\text{ W}$, sedangkan modul koheren 100G ZR memakan $14\text{ W}$. Berapa persen lebih hemat daya IM/DD pada jarak $2\text{ km}$? <em>Kunci singkat:</em> $(14 - 3{,}5)/14 = 75\%$ lebih hemat daya! <em>Latihan:</em> Mengapa koheren tetap wajib pada tautan $1.000\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan kedua arsitektur penerima tanpa membahas standar optik 800G IEEE.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sensitivitas mendekati batas shot-noise dan pemisahan polarisasi</em> utuh, parameter di sini diteruskan ke <em>Transceiver pluggable koheren modern (400G ZR/ZR+)</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 10 (Coherent Lightwave Systems)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang transceiver koheren mahal dan boros listrik di dalam koneksi antar-rak sejauh $50\text{ m}$.</p>

  </details>

  <details>
  <summary><h3>E. Transceiver pluggable koheren modern (400G ZR/ZR+)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal tren miniaturisasi seluruh rantai koheren ke dalam modul sebesar jari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal tren miniaturisasi seluruh rantai koheren ke dalam modul sebesar jari.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Transceiver pluggable koheren modern (400G ZR/ZR+)</em>.</li><li>Fokus kajian teknis mengenai evolusi modul koheren ringkas.</li><li>Mitigasi kesalahan desain praktis: memasukkan modul pluggable ZR berdaya tinggi ke switch lama yang pasokan pendinginnya tidak mencukupi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemajuan fotonika silikon dan CMOS DSP nanometer kecil memungkinkan seluruh laser tunable, modulator IQ, $90^\circ$ hybrid, dan DSP masuk ke modul pluggable QSFP-DD 400G yang langsung dicolok ke router.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi daya dan pendinginan slot QSFP-DD router; 2. Cek batas jangkauan (ZR $80\text{–}120\text{ km}$ vs ZR+ $>500\text{ km}$); 3. Hubungkan langsung ke sistem line DWDM terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu slot 400G ZR menggantikan $4$ port 100G terpisah. Berapa persen penghematan ruang panel depan? <em>Kunci singkat:</em> Sekitar $75\%$ lebih ringkas per kapasitas terpasang. <em>Latihan:</em> Apa tantangan manajemen panas utama pada modul pluggable berdaya $>20\text{ W}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evolusi modul koheren ringkas tanpa membahas spesifikasi elektrik CMIS.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan Direct Detection (IM/DD) vs Koheren</em> dan mendasari keputusan pada <em>Pengukuran responsivitas, dark current, dan bandwidth fotodetektor</em>. <em>Sumber:</em> OIF (2020), <em>Implementation Agreement 400ZR (OIF-400ZR-01.0)</em>, Optical Internetworking Forum, <a href="https://www.oiforum.com/technical-work/implementation-agreements-ias/">tautan OIF</a></p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan modul pluggable ZR berdaya tinggi ke switch lama yang pasokan pendinginnya tidak mencukupi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Karakterisasi dan Pengujian Komponen Fotonik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Karakterisasi dan Pengujian Komponen Fotonik melalui rangkaian materi: Pengukuran responsivitas, dark current, dan bandwidth fotodetektor, Pengukuran kurva transfer, $V_\pi$, dan extinction ratio modulator, Pengukuran gain, $P_{sat}$, dan Noise Figure EDFA dengan OSA, Uji diagram mata (eye diagram) dan pengukuran BER menggunakan BERT, Pengendalian elektrostatis (ESD) saat menangani komponen aktif.</p>

  <details>
  <summary><h3>A. Pengukuran responsivitas, dark current, dan bandwidth fotodetektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi kinerja O/E detektor memakai laser stabil dan Vector Network Analyzer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kinerja O/E detektor memakai laser stabil dan Vector Network Analyzer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengukuran responsivitas, dark current, dan bandwidth fotodetektor</em>.</li><li>Fokus kajian teknis mengenai karakterisasi dasar detektor.</li><li>Mitigasi kesalahan desain praktis: membaca titik $-6\text{ dB}$ listrik sebagai bandwidth $3\text{ dB}$ (terkecoh beda definisi optik vs listrik).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran DC (sumber terkalibrasi + SMU) mendapatkan $\mathcal{R}$ dan $I_d$; pengukuran RF dengan VNA atau lightwave component analyzer (LCA) memetakan respon frekuensi $S_{21}$ untuk menemukan batas $f_{3dB}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur $I_d$ dalam kondisi gelap penuh; 2. Suntikkan daya optik diketahui dan ukur arus foto $I_p$; 3. Sapu frekuensi modulasi RF untuk memplot kurva penurunan $3\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat frekuensi RF naik, respon daya listrik $S_{21}$ turun dari $0\text{ dB}$ ke $-3\text{ dB}$ pada $22\text{ GHz}$ dan $-6\text{ dB}$ pada $35\text{ GHz}$. Berapa bandwidth $3\text{ dB}$ detektor? <em>Kunci singkat:</em> $22\text{ GHz}$. <em>Latihan:</em> Jika daya optik turun $3\text{ dB}$, berapa dB daya listrik RF keluar detektor ($\propto I_p^2$) ikut turun?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas karakterisasi dasar detektor tanpa membahas kalibrasi de-embedding probe RF.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Transceiver pluggable koheren modern (400G ZR/ZR+)</em>, uraian ini membuka jalan menuju <em>Pengukuran kurva transfer, $V_\pi$, dan extinction ratio modulator</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 &amp; Bab 24 (Receiver Characterization)</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca titik $-6\text{ dB}$ listrik sebagai bandwidth $3\text{ dB}$ (terkecoh beda definisi optik vs listrik).</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran kurva transfer, $V_\pi$, dan extinction ratio modulator</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji modulator MZM menggunakan penyapuan tegangan DC dan osiloskop optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji modulator MZM menggunakan penyapuan tegangan DC dan osiloskop optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengukuran kurva transfer, $V_\pi$, dan extinction ratio modulator</em>.</li><li>Fokus kajian teknis mengenai uji statis modulator.</li><li>Mitigasi kesalahan desain praktis: mengukur $V_\pi$ pada kondisi polarisasi masukan melenceng sehingga lembah nol tidak pernah tercapai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyapu tegangan DC pelan melewati beberapa periode penuh, jarak tegangan dari puncak terang maksimum ke lembah gelap minimum tepat sama dengan $V_\pi$, dan rasio keduanya adalah $ER$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan polarisasi masukan sejajar sumbu utama kristal; 2. Sapu tegangan DC dari $-V_\pi$ ke $+2V_\pi$ sambil merekam daya keluar; 3. Catat $V_\pi$, $IL$ di puncak, dan $ER$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sapuan DC, puncak daya terjadi di $V = 1{,}2\text{ V}$ ($P = 2{,}0\text{ mW}$) dan lembah minimum di $V = 5{,}4\text{ V}$ ($P = 0{,}02\text{ mW}$). Hitung $V_\pi$ dan $ER_{dB}$. <em>Kunci singkat:</em> $V_\pi = 5{,}4 - 1{,}2 = 4{,}2\text{ V}$; $ER = 10\log_{10}(2/0{,}02) = 20\text{ dB}$. <em>Latihan:</em> Di tegangan berapa titik bias quadrature terletak?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas uji statis modulator tanpa membahas uji chirp dinamis $\alpha$-parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran responsivitas, dark current, dan bandwidth fotodetektor</em> dengan penerapan di <em>Pengukuran gain, $P_{sat}$, dan Noise Figure EDFA dengan OSA</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 &amp; Bab 24 (Receiver Characterization)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $V_\pi$ pada kondisi polarisasi masukan melenceng sehingga lembah nol tidak pernah tercapai.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran gain, $P_{sat}$, dan Noise Figure EDFA dengan OSA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji kinerja penguat optik melalui metode interpolasi spektrum ASE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kinerja penguat optik melalui metode interpolasi spektrum ASE.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengukuran gain, $P_{sat}$, dan Noise Figure EDFA dengan OSA</em>.</li><li>Fokus kajian teknis mengenai uji OSA standar EDFA.</li><li>Mitigasi kesalahan desain praktis: lupa mengurangi rugi patch cord pengujian sehingga gain terukur terlalu rendah dan NF terlalu tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical Spectrum Analyzer (OSA) mengukur daya sinyal masuk/keluar untuk menghitung gain ($G$) sekaligus memantau tingkat lantai derau ASE di dekat puncak sinyal untuk menghitung Noise Figure ($NF$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalibrasi rugi jumper pengukuran terlebih dulu; 2. Ukur daya sinyal masuk dan keluar pada daya rendah dan tinggi; 3. Ekstrak daya ASE di pita resolusi $0{,}1\text{ nm}$ guna menghitung $NF$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya masuk sinyal $-20\text{ dBm}$, keluaran $+5\text{ dBm}$ (sebelum koreksi ASE kecil). Berapa gain sinyal EDFA tersebut? <em>Kunci singkat:</em> $+5 - (-20) = 25\text{ dB}$. <em>Latihan:</em> Mengapa metode interpolasi OSA kadang kurang akurat di sistem sinyal terpotong filter rapat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas uji OSA standar EDFA tanpa membahas metode time-domain extinction.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengukuran kurva transfer, $V_\pi$, dan extinction ratio modulator</em> agar siap dipakai pada analisis <em>Uji diagram mata (eye diagram) dan pengukuran BER menggunakan BERT</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (System Testing)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi rugi patch cord pengujian sehingga gain terukur terlalu rendah dan NF terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Uji diagram mata (eye diagram) dan pengukuran BER menggunakan BERT</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kualitas transmisi digital menyeluruh dari pemancar hingga penerima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas transmisi digital menyeluruh dari pemancar hingga penerima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Uji diagram mata (eye diagram) dan pengukuran BER menggunakan BERT</em>.</li><li>Fokus kajian teknis mengenai verifikasi kualitas bit.</li><li>Mitigasi kesalahan desain praktis: menguji tautan memakai pola bit sederhana berulang seperti 101010 yang tidak memicu efek ISI nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram mata menumpuk ribuan periode bit untuk memperlihatkan bukaan vertikal (margin derau/ER), bukaan horizontal (jitter waktu), serta kemiringan tepi naik/turun; BERT menghitung laju error aktual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pola uji PRBS (misal PRBS31) untuk mensimulasikan trafik acak; 2. Periksa pembukaan mata, jitter RMS, dan extinction ratio; 3. Turunkan daya lewat VOA untuk memplot kurva BER vs $P_{Rx}$ (waterfall curve).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran kurva waterfall menunjukkan BER $10^{-9}$ tercapai di $-18\text{ dBm}$ tanpa serat, dan di $-16{,}5\text{ dBm}$ setelah melewati $40\text{ km}$. Berapa besar penalti daya dispersi? <em>Kunci singkat:</em> $(-16{,}5) - (-18) = 1{,}5\text{ dB}$. <em>Latihan:</em> Apa fungsi membandingkan pola PRBS pendek vs PRBS panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas verifikasi kualitas bit tanpa membahas analisis jitter deterministik RJ/DJ.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran gain, $P_{sat}$, dan Noise Figure EDFA dengan OSA</em> utuh, parameter di sini diteruskan ke <em>Pengendalian elektrostatis (ESD) saat menangani komponen aktif</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (System Testing)</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji tautan memakai pola bit sederhana berulang seperti 101010 yang tidak memicu efek ISI nyata.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian elektrostatis (ESD) saat menangani komponen aktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melindungi dioda laser dan fotodioda sensitif dari kerusakan muatan statis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi dioda laser dan fotodioda sensitif dari kerusakan muatan statis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pengendalian elektrostatis (ESD) saat menangani komponen aktif</em>.</li><li>Fokus kajian teknis mengenai perlindungan ESD laboratorium.</li><li>Mitigasi kesalahan desain praktis: menyentuh kaki laser atau papan modul SFP+ di atas meja plastik biasa tanpa gelang ground.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen semikonduktor fotonik kecepatan tinggi sangat rentan rusak permanen akibat lonjakan listrik statis (ESD) sekecil puluhan hingga ratusan volt yang tidak terasa oleh tangan manusia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wajibkan gelang ESD terpentanahan dan alas meja konduktif; 2. Simpan modul dalam kantong pelindung ESD; 3. Hubungkan semua pin secara aman selama penyolderan dan inspeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tegangan ESD minimum yang dapat dirasakan kulit manusia sekitar $3.000\text{ V}$, sedangkan ambang rusak dioda laser sensitif dapat serendah $100\text{–}250\text{ V}$. Berapa kali lebih rendah ambang rusaknya dibanding rasa sentuhan kita? <em>Kunci singkat:</em> $12$ hingga $30$ kali lebih rendah (rusak tanpa terasa sama sekali!). <em>Latihan:</em> Mengapa kerusakan ESD parsial (latent defect) paling berbahaya di produksi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perlindungan ESD laboratorium tanpa membahas audit standar ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Uji diagram mata (eye diagram) dan pengukuran BER menggunakan BERT</em> dan mendasari keputusan pada <em>Penggabungan detektor, modulator, dan pandu gelombang pada satu cip PIC</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 &amp; Bab 24 (Receiver Characterization)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh kaki laser atau papan modul SFP+ di atas meja plastik biasa tanpa gelang ground.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komponen Fotonik Terintegrasi (PIC) dan Kemajuan Modern</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Komponen Fotonik Terintegrasi (PIC) dan Kemajuan Modern melalui rangkaian materi: Penggabungan detektor, modulator, dan pandu gelombang pada satu cip PIC, Resonator cincin mikro (micro-ring resonator) untuk filter dan modulasi, Co-Packaged Optics (CPO) untuk pusat data AI skala besar, Detektor foton tunggal (SPAD dan SNSPD) untuk fotonik kuantum, Tantangan keandalan dan pengujian burn-in komponen fotonik.</p>

  <details>
  <summary><h3>A. Penggabungan detektor, modulator, dan pandu gelombang pada satu cip PIC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami efisiensi biaya dan daya dari integrasi fotonik skala besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami efisiensi biaya dan daya dari integrasi fotonik skala besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penggabungan detektor, modulator, dan pandu gelombang pada satu cip PIC</em>.</li><li>Fokus kajian teknis mengenai gambaran besar PIC.</li><li>Mitigasi kesalahan desain praktis: mengira seluruh laser aktif mudah ditumbuhkan langsung di atas silikon murni tanpa heterointegrasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Photonic Integrated Circuit (PIC) menyatukan puluhan hingga ratusan komponen (splitter, MZM, PD, filter) pada satu wafer InP atau silikon (SOI), memangkas rugi kopel antar-serat dan konsumsi energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih platform (InP untuk laser/SOA aktif, SOI untuk biaya rendah CMOS, SiN untuk rugi ultra-rendah); 2. Evaluasi tantangan pengemasan listrik-optik (co-packaged optics); 3. Verifikasi manajemen panas cip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cip PIC mengintegrasikan $8$ modulator dan $8$ detektor tanpa $16$ konektor serat luar ($0{,}5\text{ dB}$/konektor). Berapa rugi total konektor luar yang berhasil dihilangkan? <em>Kunci singkat:</em> $16 \times 0{,}5 = 8{,}0\text{ dB}$ penghematan rugi lintasan agregat. <em>Latihan:</em> Apa kelemahan utama platform silikon murni dibanding InP?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas gambaran besar PIC tanpa membahas tata letak GDSII masker.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengendalian elektrostatis (ESD) saat menangani komponen aktif</em>, uraian ini membuka jalan menuju <em>Resonator cincin mikro (micro-ring resonator) untuk filter dan modulasi</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 22–24 (Photonic Integrated Circuits)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh laser aktif mudah ditumbuhkan langsung di atas silikon murni tanpa heterointegrasi.</p>

  </details>

  <details>
  <summary><h3>B. Resonator cincin mikro (micro-ring resonator) untuk filter dan modulasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung jarak spektral bebas (FSR) dari keliling cincin pandu gelombang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak spektral bebas (FSR) dari keliling cincin pandu gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Resonator cincin mikro (micro-ring resonator) untuk filter dan modulasi</em>.</li><li>Fokus kajian teknis mengenai prinsip dasar micro-ring.</li><li>Mitigasi kesalahan desain praktis: mengabaikan stabilisasi suhu pada micro-ring silikon yang resonansinya sangat mudah bergeser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cincin mikro menyaring atau memodulasi satu panjang gelombang resonan sempit ($m\lambda = n_{eff} L$) dalam ukuran hanya puluhan mikrometer, jauh lebih ringkas daripada modulator MZM sentimeter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung keliling cincin $L = 2\pi R$; 2. Hitung $FSR \approx \lambda^2 / (n_g L)$; 3. Siapkan pemanas mikro lokal untuk mengunci resonansi terhadap variasi suhu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cincin silikon ($n_g = 4{,}2$) beradius $R = 10\,\mu\text{m}$ ($L \approx 62{,}8\,\mu\text{m}$) bekerja di $\lambda = 1{,}55\,\mu\text{m}$. Hitung $FSR$ dalam nm. <em>Kunci singkat:</em> $(1{,}55)^2 / (4{,}2 \times 62{,}8) \approx 0{,}0091\,\mu\text{m} = 9{,}1\text{ nm}$. <em>Latihan:</em> Bagaimana perubahan $FSR$ jika radius diperbesar menjadi $20\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dasar micro-ring tanpa membahas kopling kritis analitis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penggabungan detektor, modulator, dan pandu gelombang pada satu cip PIC</em> dengan penerapan di <em>Co-Packaged Optics (CPO) untuk pusat data AI skala besar</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 22–24 (Photonic Integrated Circuits)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan stabilisasi suhu pada micro-ring silikon yang resonansinya sangat mudah bergeser.</p>

  </details>

  <details>
  <summary><h3>C. Co-Packaged Optics (CPO) untuk pusat data AI skala besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami pemindahan komponen optik tepat ke sebelah chip prosesor/switch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pemindahan komponen optik tepat ke sebelah chip prosesor/switch.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Co-Packaged Optics (CPO) untuk pusat data AI skala besar</em>.</li><li>Fokus kajian teknis mengenai tren CPO industri.</li><li>Mitigasi kesalahan desain praktis: membiarkan laser panas bekerja di sebelah inti prosesor bersuhu $90^\circ\text{C}$ tanpa manajemen termal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat laju switch mencapai $51{,}2\text{ Tbps}$, jalur tembaga PCB menjadi terlalu boros daya dan rugi tinggi; CPO menempatkan mesin fotonik tepat pada substrat paket ASIC guna memangkas energi per bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan panjang jalur listrik tembaga (cm vs mm); 2. Evaluasi tantangan pendinginan cairan di paket padat; 3. Pertimbangkan pemakaian laser eksternal yang mudah diganti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika CPO menurunkan konsumsi daya interkoneksi dari $20\text{ pJ/bit}$ menjadi $5\text{ pJ/bit}$ pada switch $50\text{ Tbps}$, berapa watt daya yang dihemat? <em>Kunci singkat:</em> $(20 - 5)\times 10^{-12} \times 50\times 10^{12} = 750\text{ W}$ per satu unit switch! <em>Latihan:</em> Mengapa sumber laser sering tetap ditaruh di panel depan yang mudah diganti pada arsitektur CPO?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tren CPO industri tanpa membahas rekayasa pengemasan 2.5D/3D interposer.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Resonator cincin mikro (micro-ring resonator) untuk filter dan modulasi</em> agar siap dipakai pada analisis <em>Detektor foton tunggal (SPAD dan SNSPD) untuk fotonik kuantum</em>. <em>Sumber:</em> OIF (2022), <em>Co-Packaging Framework Document</em> (Co-Packaged Optics untuk switch skala tinggi), <a href="https://www.oiforum.com/technical-work/hot-topics/co-packaging-2/">tautan OIF CPO</a></p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan laser panas bekerja di sebelah inti prosesor bersuhu $90^\circ\text{C}$ tanpa manajemen termal.</p>

  </details>

  <details>
  <summary><h3>D. Detektor foton tunggal (SPAD dan SNSPD) untuk fotonik kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal batas akhir deteksi cahaya hingga satu foton tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal batas akhir deteksi cahaya hingga satu foton tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Detektor foton tunggal (SPAD dan SNSPD) untuk fotonik kuantum</em>.</li><li>Fokus kajian teknis mengenai subbab ini mengenalkan detektor foton tunggal.</li><li>Mitigasi kesalahan desain praktis: mengira fotodioda PIN standar dapat membedakan kedatangan satu foton tunggal dari derau termal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Single-Photon Avalanche Diode (SPAD) bekerja di atas tegangan breakdown (mode Geiger), sedangkan SNSPD superkonduktor menawarkan efisiensi deteksi $>90\%$ dan dark count ultra-rendah pada suhu kriogenik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan efisiensi deteksi, dark count rate (DCR), dan dead time; 2. Pilih SPAD untuk aplikasi LiDAR kompak suhu ruang; 3. Pilih SNSPD untuk komunikasi dan komputasi kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem SPAD dengan dead time $50\text{ ns}$, berapa laju hitung maksimum teoritisnya? <em>Kunci singkat:</em> $1 / (50 \times 10^{-9}) = 20\text{ juta foton/detik}$ ($20\text{ Mcps}$). <em>Latihan:</em> Apa risiko jika intensitas cahaya masuk melampaui kapasitas hitung tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan detektor foton tunggal tanpa membahas kriostat helium SNSPD.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Co-Packaged Optics (CPO) untuk pusat data AI skala besar</em> utuh, parameter di sini diteruskan ke <em>Tantangan keandalan dan pengujian burn-in komponen fotonik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 22–24 (Photonic Integrated Circuits)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fotodioda PIN standar dapat membedakan kedatangan satu foton tunggal dari derau termal.</p>

  </details>

  <details>
  <summary><h3>E. Tantangan keandalan dan pengujian burn-in komponen fotonik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjamin umur pakai puluhan tahun pada jaringan telekomunikasi bawah laut dan tulang punggung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin umur pakai puluhan tahun pada jaringan telekomunikasi bawah laut dan tulang punggung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Tantangan keandalan dan pengujian burn-in komponen fotonik</em>.</li><li>Fokus kajian teknis mengenai metrik keandalan dasar.</li><li>Mitigasi kesalahan desain praktis: menggunakan komponen fotonik kelas laboratorium tanpa sertifikasi GR-468 untuk kabel bawah laut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian dipercepat (accelerated aging) pada suhu tinggi dan arus tinggi menyaring cacat dini laser, pompa EDFA, dan modulator sesuai standar Telcordia GR-468 guna mencapai angka kegagalan FIT sangat rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan burn-in suhu tinggi untuk menyaring kematian dini (infant mortality); 2. Hitung estimasi waktu rata-rata antar-kegagalan (MTTF); 3. Siapkan redundansi proteksi $1+1$ pada simpul kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu perangkat memiliki laju kegagalan $100\text{ FIT}$ ($100$ gagal per $10^9$ jam). Hitung MTTF-nya dalam tahun ($1\text{ tahun} \approx 8.760\text{ jam}$). <em>Kunci singkat:</em> $MTTF = 10^9 / 100 = 10^7\text{ jam} \approx 1.142\text{ tahun}$. <em>Latihan:</em> Jika $10$ komponen serupa dipasang seri, berapa total FIT sistem?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik keandalan dasar tanpa menguraikan pemodelan Arrhenius penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Detektor foton tunggal (SPAD dan SNSPD) untuk fotonik kuantum</em> dan mendasari keputusan pada <em>Studi kasus 1: Merancang penerima PIN + TIA untuk tautan $10\text{ Gbps}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 3 &amp; Bab 10 (Integrated Transceivers)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan komponen fotonik kelas laboratorium tanpa sertifikasi GR-468 untuk kabel bawah laut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Desain Sub-Sistem Komponen Fotonik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Desain Sub-Sistem Komponen Fotonik melalui rangkaian materi: Studi kasus 1: Merancang penerima PIN + TIA untuk tautan $10\text{ Gbps}$, Studi kasus 2: Memilih penguat EDFA untuk span tunggal $120\text{ km}$, Studi kasus 3: Tautan pemancar MZM rendah chirp untuk jarak $80\text{ km}$, Studi kasus 4: Meningkatkan jangkauan span $180\text{ km}$ dengan hybrid Raman+EDFA, Studi kasus 5: Evaluasi biaya dan performa PIN vs APD vs Preamp-EDFA.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Merancang penerima PIN + TIA untuk tautan $10\text{ Gbps}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung arus foto, tegangan keluaran TIA, dan margin SNR penerima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus foto, tegangan keluaran TIA, dan margin SNR penerima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Studi kasus 1: Merancang penerima PIN + TIA untuk tautan $10\text{ Gbps}$</em>.</li><li>Fokus kajian teknis mengenai kalkulasi desain blok penerima.</li><li>Mitigasi kesalahan desain praktis: mengabaikan lonjakan tegangan saturasi TIA pada daya tinggi sehingga sinyal terpotong (clipping).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memilih fotodioda InGaAs berkapasitansi rendah ($<0{,}15\text{ pF}$) dipasangkan TIA noise rendah, penerima mampu mencapai sensitivitas $-18\text{ dBm}$ pada $BER = 10^{-12}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah daya terima minimum $-18\text{ dBm}$ ke $\mu\text{W}$; 2. Hitung arus foto $I_p = \mathcal{R} P$; 3. Hitung tegangan sinyal keluaran $V_{out} = I_p R_f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $P_{Rx} = -18\text{ dBm}$ ($15{,}8\,\mu\text{W}$), $\mathcal{R} = 0{,}85\text{ A/W}$, dan $R_f = 1{,}5\text{ k}\Omega$, hitung $I_p$ dan $V_{out}$. <em>Kunci singkat:</em> $I_p \approx 13{,}4\,\mu\text{A}$; $V_{out} \approx 20{,}1\text{ mV}$. <em>Latihan:</em> Berapa $V_{out}$ saat daya masuk mencapai batas overload $0\text{ dBm}$ ($1\text{ mW}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi desain blok penerima tanpa membahas tata letak PCB RF.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Tantangan keandalan dan pengujian burn-in komponen fotonik</em>, uraian ini membuka jalan menuju <em>Studi kasus 2: Memilih penguat EDFA untuk span tunggal $120\text{ km}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (Noise &amp; BER Measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan tegangan saturasi TIA pada daya tinggi sehingga sinyal terpotong (clipping).</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Memilih penguat EDFA untuk span tunggal $120\text{ km}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung gain, daya saturasi, dan OSNR untuk tautan DWDM 40 kanal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gain, daya saturasi, dan OSNR untuk tautan DWDM 40 kanal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Studi kasus 2: Memilih penguat EDFA untuk span tunggal $120\text{ km}$</em>.</li><li>Fokus kajian teknis mengenai sizing daya WDM penguat.</li><li>Mitigasi kesalahan desain praktis: memilih EDFA berdaya saturasi $+15\text{ dBm}$ untuk $40$ kanal bertarget $+2\text{ dBm/kanal}$ sehingga semua kanal terpotong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan WDM $40$ kanal, total daya keluaran EDFA harus dihitung dari jumlah daya seluruh kanal ($+10\log_{10}(40) \approx +16\text{ dB}$ di atas daya per kanal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi span $120\text{ km}$ ($0{,}22\text{ dB/km}$); 2. Hitung total daya masukan gabungan $40$ kanal; 3. Pilih spesifikasi $P_{out,sat}$ dan mode AGC penguat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila tiap kanal membutuhkan $+2\text{ dBm}$ saat diluncurkan ke serat, berapa total daya keluaran EDFA untuk $40$ kanal DWDM? <em>Kunci singkat:</em> $+2 + 10\log_{10}(40) \approx +2 + 16{,}0 = +18{,}0\text{ dBm}$ ($\sim 63\text{ mW}$). <em>Latihan:</em> Berapa daya keluaran total jika jumlah kanal digandakan menjadi $80$ kanal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sizing daya WDM penguat tanpa membahas optimasi GFF spektral.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Studi kasus 1: Merancang penerima PIN + TIA untuk tautan $10\text{ Gbps}$</em> dengan penerapan di <em>Studi kasus 3: Tautan pemancar MZM rendah chirp untuk jarak $80\text{ km}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (Noise &amp; BER Measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih EDFA berdaya saturasi $+15\text{ dBm}$ untuk $40$ kanal bertarget $+2\text{ dBm/kanal}$ sehingga semua kanal terpotong.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Tautan pemancar MZM rendah chirp untuk jarak $80\text{ km}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan anggaran daya dan batas dispersi antara DML dan MZM eksternal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan anggaran daya dan batas dispersi antara DML dan MZM eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Studi kasus 3: Tautan pemancar MZM rendah chirp untuk jarak $80\text{ km}$</em>.</li><li>Fokus kajian teknis mengenai anggaran pemancar eksternal.</li><li>Mitigasi kesalahan desain praktis: lupa memperhitungkan rugi sisip total modulator eksternal saat memilih daya laser CW.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulator eksternal MZM menambah rugi sisip ($5\text{–}7\text{ dB}$), namun menghapus chirp sehingga memungkinkan transmisi bersih melewati $1.360\text{ ps/nm}$ di $1.550\text{ nm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya keluaran bersih setelah rugi sisip modulator; 2. Tambahkan penguat booster bila perlu untuk mencapai $+3\text{ dBm}$; 3. Bandingkan batas dispersi terhadap DML.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser CW $+10\text{ dBm}$ masuk ke MZM berugi sisip total $6\text{ dB}$ (termasuk rugi quadrature $3\text{ dB}$). Berapa daya optik keluar ke serat? <em>Kunci singkat:</em> $+10 - 6 = +4\text{ dBm}$ ($\sim 2{,}5\text{ mW}$). <em>Latihan:</em> Berapa tambahan rugi jika polarisasi laser tidak selaras $45^\circ$ ke input MZM?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anggaran pemancar eksternal tanpa membahas desain driver linear RF.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Studi kasus 2: Memilih penguat EDFA untuk span tunggal $120\text{ km}$</em> agar siap dipakai pada analisis <em>Studi kasus 4: Meningkatkan jangkauan span $180\text{ km}$ dengan hybrid Raman+EDFA</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 18 &amp; Bab 24 (High-Speed Characterization)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan rugi sisip total modulator eksternal saat memilih daya laser CW.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Meningkatkan jangkauan span $180\text{ km}$ dengan hybrid Raman+EDFA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan penguatan terdistribusi Raman untuk menyelamatkan margin OSNR.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan penguatan terdistribusi Raman untuk menyelamatkan margin OSNR.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Studi kasus 4: Meningkatkan jangkauan span $180\text{ km}$ dengan hybrid Raman+EDFA</em>.</li><li>Fokus kajian teknis mengenai desain gabungan hybrid.</li><li>Mitigasi kesalahan desain praktis: mencoba menutup rugi $36\text{ dB}$ memakai satu EDFA saja di ujung penerima sehingga OSNR jatuh jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada span ultra-panjang tanpa lokasi stasiun tengah (seperti melintasi selat), penguatan Raman backward-pumping mengangkat daya sinyal sebelum mencapai stasiun penerima sehingga OSNR naik signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi total span ($180 \times 0{,}20 = 36\text{ dB}$); 2. Bagi penguatan antara Raman ($\sim 12\text{ dB}$) dan EDFA ($\sim 24\text{ dB}$); 3. Verifikasi kebersihan konektor pompa daya tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $12\text{ dB}$ gain diberikan oleh Raman backward-pumping dan $24\text{ dB}$ oleh EDFA, berapa total pemulihan rugi span? <em>Kunci singkat:</em> $12 + 24 = 36\text{ dB}$ tepat menutup rugi $180\text{ km}$. <em>Latihan:</em> Sebutkan $1$ pemeriksaan keselamatan wajib sebelum menghidupkan pompa Raman.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas desain gabungan hybrid tanpa menurunkan kurva distribusi pompa spasial.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Studi kasus 3: Tautan pemancar MZM rendah chirp untuk jarak $80\text{ km}$</em> utuh, parameter di sini diteruskan ke <em>Studi kasus 5: Evaluasi biaya dan performa PIN vs APD vs Preamp-EDFA</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (Noise &amp; BER Measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menutup rugi $36\text{ dB}$ memakai satu EDFA saja di ujung penerima sehingga OSNR jatuh jauh.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi biaya dan performa PIN vs APD vs Preamp-EDFA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun matriks keputusan penerima berdasarkan jarak dan anggaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan penerima berdasarkan jarak dan anggaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Studi kasus 5: Evaluasi biaya dan performa PIN vs APD vs Preamp-EDFA</em>.</li><li>Fokus kajian teknis mengenai subbab ini membandingkan opsi penerima.</li><li>Mitigasi kesalahan desain praktis: memasang preamp-EDFA mahal pada tautan pendek di mana fotodioda PIN biasa sudah berlimpah margin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $<20\text{ km}$ gunakan PIN murah; untuk $20\text{–}60\text{ km}$ gunakan APD ($+8\text{ dB}$ sensitivitas); untuk $>80\text{ km}$ gunakan preamp-EDFA atau penerima koheren.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi total tautan dan bandingkan terhadap sensitivitas ketiga opsi; 2. Bandingkan harga modul, konsumsi listrik, dan kompleksitas pemeliharaan; 3. Pilih opsi paling hemat yang tetap memiliki margin $\ge 3\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan $50\text{ km}$ memiliki rugi total $19\text{ dB}$ dan $P_{Tx} = 0\text{ dBm}$. Bila PIN sensitivitas $-17\text{ dBm}$ dan APD $-25\text{ dBm}$, mana yang wajib dipilih? <em>Kunci singkat:</em> APD ($P_{Rx} = -19\text{ dBm}$, margin $+6\text{ dB}$), karena PIN gagal ($2\text{ dB}$ kurang!). <em>Latihan:</em> Kapan preamp-EDFA menjadi pilihan yang lebih unggul dari APD?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan opsi penerima tanpa membahas struktur biaya kontrak operator.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Studi kasus 4: Meningkatkan jangkauan span $180\text{ km}$ dengan hybrid Raman+EDFA</em> dan mendasari keputusan pada <em>Klasifikasi keselamatan laser dan bahaya cahaya tak kasatmata $1.550\text{ nm}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4 &amp; Bab 6 (Noise &amp; BER Measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang preamp-EDFA mahal pada tautan pendek di mana fotodioda PIN biasa sudah berlimpah margin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keselamatan Laser, Penanganan, dan Praktik Laboratorium</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Keselamatan Laser, Penanganan, dan Praktik Laboratorium melalui rangkaian materi: Klasifikasi keselamatan laser dan bahaya cahaya tak kasatmata $1.550\text{ nm}$, Penanganan ujung serat tajam dan wadah pembuangan kaca khusus, Inspeksi mikroskop optik yang aman pada serat berpotensi aktif, Manajemen daya dan disipasi panas pada rak amplifier dan laser pompa, Pencatatan log laboratorium dan kalibrasi alat ukur berkala.</p>

  <details>
  <summary><h3>A. Klasifikasi keselamatan laser dan bahaya cahaya tak kasatmata $1.550\text{ nm}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali potensi cedera mata permanen dari sumber optik inframerah tanpa refleks kedip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali potensi cedera mata permanen dari sumber optik inframerah tanpa refleks kedip.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Klasifikasi keselamatan laser dan bahaya cahaya tak kasatmata $1.550\text{ nm}$</em>.</li><li>Fokus kajian teknis mengenai keselamatan praktis laboratorium fotonik.</li><li>Mitigasi kesalahan desain praktis: melihat langsung ujung patch cord aktif untuk mengecek apakah ada cahaya merah menyala.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang telekomunikasi ($1.310$ dan $1.550\text{ nm}$) tidak terlihat mata manusia sehingga tidak memicu refleks menutup mata; kacamata pelindung khusus pita IR dan aturan tak pernah menatap ujung serat wajib dipatuhi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek label kelas laser (Class 1, 1M, 3B, atau 4); 2. Matikan sumber atau aktifkan interlock sebelum melepas konektor berdaya tinggi; 3. Gunakan kartu pendeteksi IR atau kamera CCD untuk memeriksa berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser $1.550\text{ nm}$ berdaya $+23\text{ dBm}$ ($200\text{ mW}$) termasuk kategori aman atau berbahaya bagi mata? <em>Kunci singkat:</em> Sangat berbahaya (Class 3B; melampaui ambang aman $10\text{ mW}$ sehingga wajib kacamata pelindung dan prosedur ketat). <em>Latihan:</em> Mengapa cahaya $1.550\text{ nm}$ lebih terserap kornea dibanding retina?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keselamatan praktis laboratorium fotonik tanpa menguraikan dokumen penuh IEC 60825.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Studi kasus 5: Evaluasi biaya dan performa PIN vs APD vs Preamp-EDFA</em>, uraian ini membuka jalan menuju <em>Penanganan ujung serat tajam dan wadah pembuangan kaca khusus</em>. <em>Sumber:</em> IEC (2014/2021), <em>IEC 60825-1: Safety of laser products</em> &amp; <em>IEC 60825-2: Safety of optical fibre communication systems</em>; ANSI Z136.1, <a href="https://webstore.iec.ch/en/publication/3587">tautan IEC</a></p>

  <h4>Kesalahan umum</h4>
  <p>Melihat langsung ujung patch cord aktif untuk mengecek apakah ada cahaya merah menyala.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan ujung serat tajam dan wadah pembuangan kaca khusus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah serpihan silika mikro masuk ke kulit atau aliran darah operator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah serpihan silika mikro masuk ke kulit atau aliran darah operator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penanganan ujung serat tajam dan wadah pembuangan kaca khusus</em>.</li><li>Fokus kajian teknis mengenai protokol kebersihan fisik bengkel serat.</li><li>Mitigasi kesalahan desain praktis: membiarkan potongan sisa cleaving jatuh bebas ke karpet atau pakaian kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potongan ujung serat pasca-cleaving sangat tipis, tajam, hampir tak terlihat mata, dan tidak mudah keluar dari kulit; selalu gunakan alas gelap dan buang segera ke kotak sampah tajam tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong serat di atas tatakan hitam agar potongan mudah terlihat; 2. Gunakan pinset untuk memungut sisa potongan serat; 3. Masukkan segera ke sharps container berlabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sesi penyambungan $12$ inti serat optik menghasilkan $24$ potongan serpihan kaca (ujung kupas dan potong) berdiameter $125\,\mu\text{m}$ dan panjang rata-rata $8\text{ mm}$. Hitung total panjang serat kaca bebas yang wajib masuk ke wadah pembuangan *sharps container* berlabel. <em>Kunci singkat:</em> Total panjang serpihan $24 \times 8\text{ mm} = 192\text{ mm}$ ($19{,}2\text{ cm}$); volume kaca mikro $\approx 0{,}0024\text{ cm}^3$ sehingga nyaris tak terlihat dengan mata telanjang di atas meja. <em>Latihan:</em> Berapa total serpihan kaca yang harus didata setelah teknisi menyambung kabel tulang punggung $96$ core?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas protokol kebersihan fisik bengkel serat tanpa membahas prosedur bedah medis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Klasifikasi keselamatan laser dan bahaya cahaya tak kasatmata $1.550\text{ nm}$</em> dengan penerapan di <em>Inspeksi mikroskop optik yang aman pada serat berpotensi aktif</em>. <em>Sumber:</em> IEC (2014/2021), <em>IEC 60825-1: Safety of laser products</em> &amp; <em>IEC 60825-2: Safety of optical fibre communication systems</em>; ANSI Z136.1, <a href="https://webstore.iec.ch/en/publication/3587">tautan IEC</a></p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan potongan sisa cleaving jatuh bebas ke karpet atau pakaian kerja.</p>

  </details>

  <details>
  <summary><h3>C. Inspeksi mikroskop optik yang aman pada serat berpotensi aktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih mikroskop video digital daripada mikroskop optik langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mikroskop video digital daripada mikroskop optik langsung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Inspeksi mikroskop optik yang aman pada serat berpotensi aktif</em>.</li><li>Fokus kajian teknis mengenai keselamatan inspeksi konektor.</li><li>Mitigasi kesalahan desain praktis: menggunakan loupe perbesaran mata telanjang pada patch cord yang terhubung ke modul EDFA aktif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melihat ujung serat aktif lewat mikroskop optik lensa biasa justru memfokuskan seluruh energi laser langsung ke mata; selalu gunakan mikroskop video USB/layar digital untuk memeriksa konektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi daya optik mati dengan power meter sebelum inspeksi; 2. Gunakan fiber scope berbasis kamera digital; 3. Bersihkan ferrule hanya dengan alat standar dan inspeksi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat aktif memancarkan daya $P = 10\text{ mW}$ ($+10\text{ dBm}$) dengan diameter bidang mode $MFD = 10\,\mu\text{m}$ (luas $A_1 \approx 7{,}85\times 10^{-7}\text{ cm}^2$). Hitung kerapatan daya ($I = P/A$) di ujung konektor dan bandingkan bila berkas terfokus oleh lensa optik ke retina berdiameter $20\,\mu\text{m}$ ($A_2 \approx 3{,}14\times 10^{-6}\text{ cm}^2$). <em>Kunci singkat:</em> Rapat daya di ujung serat mencapai $\sim 12{,}7\text{ kW/cm}^2$ dan di titik fokus retina tetap sangat tinggi ($\sim 3{,}18\text{ kW/cm}^2$), jauh melampaui ambang kerusakan termal mata sehingga inspeksi wajib memakai mikroskop video digital. <em>Latihan:</em> Hitung rapat daya di ujung serat apabila daya optik dinaikkan menjadi $50\text{ mW}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keselamatan inspeksi konektor tanpa membahas standar kebersihan IEC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penanganan ujung serat tajam dan wadah pembuangan kaca khusus</em> agar siap dipakai pada analisis <em>Manajemen daya dan disipasi panas pada rak amplifier dan laser pompa</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (High-Power Safety Considerations)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan loupe perbesaran mata telanjang pada patch cord yang terhubung ke modul EDFA aktif.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen daya dan disipasi panas pada rak amplifier dan laser pompa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga suhu kerja laser dan penguat agar panjang gelombang dan umur pakai stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga suhu kerja laser dan penguat agar panjang gelombang dan umur pakai stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Manajemen daya dan disipasi panas pada rak amplifier dan laser pompa</em>.</li><li>Fokus kajian teknis mengenai manajemen panas praktis.</li><li>Mitigasi kesalahan desain praktis: menumpuk modul transceiver berdaya tinggi di rak tertutup tanpa sirkulasi kipas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi konversi listrik-ke-optik laser pompa umumnya $15\text{–}30\%$, artinya mayoritas daya listrik berubah menjadi panas; aliran udara pendingin rak dan heatsink wajib terjaga bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ventilasi depan-belakang rak bebas hambatan; 2. Bersihkan filter debu kipas secara berkala; 3. Pantau suhu modul melalui sistem telemetri DOM/DDM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu laser pompa menghasilkan daya optik $1{,}0\text{ W}$ dengan efisiensi listrik-ke-optik $25\%$. Berapa watt panas buangan yang harus dibuang heatsink? <em>Kunci singkat:</em> Daya listrik $= 1{,}0 / 0{,}25 = 4{,}0\text{ W}$; panas buangan $= 4{,}0 - 1{,}0 = 3{,}0\text{ W}$. <em>Latihan:</em> Bagaimana dampak suhu tinggi terhadap arus ambang ($I_{th}$) dan umur laser?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manajemen panas praktis tanpa membahas perancangan sirip heatsink fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Inspeksi mikroskop optik yang aman pada serat berpotensi aktif</em> utuh, parameter di sini diteruskan ke <em>Pencatatan log laboratorium dan kalibrasi alat ukur berkala</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 15 (Laser Beam Properties)</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk modul transceiver berdaya tinggi di rak tertutup tanpa sirkulasi kipas.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan log laboratorium dan kalibrasi alat ukur berkala</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga ketertelusuran hasil pengukuran daya, spektrum, dan responsivitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga ketertelusuran hasil pengukuran daya, spektrum, dan responsivitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Pencatatan log laboratorium dan kalibrasi alat ukur berkala</em>.</li><li>Fokus kajian teknis mengenai disiplin metrologi laboratorium.</li><li>Mitigasi kesalahan desain praktis: mengukur laser $850\text{ nm}$ menggunakan OPM yang masih disetel pada $1.550\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Power meter, OSA, dan sumber laser acuan mengalami pergeseran kecil seiring waktu; kalibrasi tahunan dan pencatatan lengkap nomor seri alat menjamin keabsahan seluruh data pengujian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tanggal jatuh tempo kalibrasi sebelum memulai pengujian resmi; 2. Catat faktor panjang gelombang yang disetel di power meter; 3. Simpan grafik spektrum dan tabel data mentah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah power meter disetel pada $\lambda = 1.310\text{ nm}$ tetapi dipakai mengukur laser $1.550\text{ nm}$ ($\mathcal{R}$ berbeda sekitar $15\%$). Apa dampak pada pembacaan daya? <em>Kunci singkat:</em> Pembacaan daya meleset sekitar $0{,}6\text{–}0{,}8\text{ dB}$ karena perbedaan responsivitas InGaAs. <em>Latihan:</em> Mengapa setelan panjang gelombang di OPM wajib dicek sebelum mencatat hasil?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin metrologi laboratorium tanpa membahas audit ISO/IEC 17025 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Manajemen daya dan disipasi panas pada rak amplifier dan laser pompa</em> dan mendasari keputusan pada <em>Peta besar integrasi Buku 19, 20, dan 21 dalam satu tautan lengkap</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 6 (High-Power Safety Considerations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur laser $850\text{ nm}$ menggunakan OPM yang masih disetel pada $1.550\text{ nm}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Seri Fotonika dan Evaluasi Komprehensif Buku 21</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Seri Fotonika dan Evaluasi Komprehensif Buku 21 melalui rangkaian materi: Peta besar integrasi Buku 19, 20, dan 21 dalam satu tautan lengkap, Lembar rumus inti detektor, modulator, dan penguat optik, Evaluasi terpadu 1: Anggaran daya, gain EDFA, dan OSNR 6 span panjang, Evaluasi terpadu 2: Diagnosa lengkap kerusakan modul fotonik, Penutup Buku 21 dan penuntasan seri Fotonika dan Serat Optik, Lampiran panduan cepat memilih PIN, APD, MZM, EAM, EDFA, dan Raman.</p>

  <details>
  <summary><h3>A. Peta besar integrasi Buku 19, 20, dan 21 dalam satu tautan lengkap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan pandu gelombang, propagasi serat, dan komponen aktif menjadi satu sistem utuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan pandu gelombang, propagasi serat, dan komponen aktif menjadi satu sistem utuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Peta besar integrasi Buku 19, 20, dan 21 dalam satu tautan lengkap</em>.</li><li>Fokus kajian teknis mengenai subbab ini merangkum integrasi akhir tiga buku cabang Fotonika dan Serat Optik.</li><li>Mitigasi kesalahan desain praktis: memilih setiap perangkat secara terpisah tanpa memverifikasi anggaran daya dan OSNR ujung-ke-ujung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser + modulator (Buku 21) menyuntikkan sinyal ke mode pandu gelombang serat (Buku 19), melintasi atenuasi dan dispersi (Buku 20), diperkuat oleh EDFA/Raman, lalu diubah kembali oleh fotodetektor/penerima koheren (Buku 21).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari target jarak, kecepatan, dan BER; 2. Pilih kelas serat dan hitung batas rugi/dispersi; 3. Pilih konfigurasi laser, modulator, penguat, dan detektor yang paling efisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tautan DWDM jarak $320\text{ km}$ ($4$ span @ $80\text{ km}$, $\alpha = 0{,}21\text{ dB/km}$, $D = 17\text{ ps/(nm}\cdot\text{km)}$) membutuhkan integrasi hasil Buku 19–21. Hitung rugi total serat dan dispersi kromatik kumulatif yang harus dikompensasi oleh komponen aktif Buku 21. <em>Kunci singkat:</em> Rugi total $320 \times 0{,}21 = 67{,}2\text{ dB}$ ($16{,}8\text{ dB/span}$, dikompensasi oleh penguat EDFA) dan dispersi kumulatif $320 \times 17 = 5.440\text{ ps/nm}$ (ditangani modulator eksternal rendah chirp dan DSP koheren). <em>Latihan:</em> Berapa total gain penguat jika setiap span memiliki tambahan rugi konektor dan sambungan $1{,}2\text{ dB}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum integrasi akhir tiga buku cabang Fotonika dan Serat Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pencatatan log laboratorium dan kalibrasi alat ukur berkala</em>, uraian ini membuka jalan menuju <em>Lembar rumus inti detektor, modulator, dan penguat optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4, 6 &amp; 10 (Link Engineering)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih setiap perangkat secara terpisah tanpa memverifikasi anggaran daya dan OSNR ujung-ke-ujung.</p>

  </details>

  <details>
  <summary><h3>B. Lembar rumus inti detektor, modulator, dan penguat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum persamaan kunci perangkat aktif sebagai referensi cepat insinyur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum persamaan kunci perangkat aktif sebagai referensi cepat insinyur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Lembar rumus inti detektor, modulator, dan penguat optik</em>.</li><li>Fokus kajian teknis mengenai subbab ini merangkum rumus referensi.</li><li>Mitigasi kesalahan desain praktis: mencampur nilai noise figure dB langsung ke dalam rumus Friis tanpa mengkonversi ke skala linier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula inti mencakup $\mathcal{R} = \eta\lambda(\mu\text{m})/1{,}24$, $I_p = \mathcal{R}P$, $\sigma_s^2 = 2qIB$, $\sigma_T^2 = (4k_BT/R_L)B$, $P_{out} = P_{in}\cos^2(\pi V/(2V_\pi))$, $OSNR = 58 + P_{in} - NF - 10\log_{10}(N)$, dan $Q = (I_1-I_0)/(\sigma_1+\sigma_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan ($\text{A/W}$, $\text{V}$, $\text{dBm}$, $\text{dB}$); 2. Bedakan perhitungan linier vs logaritmik; 3. Validasi kewajaran hasil terhadap datasheet industri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat: fotodioda memiliki $\eta = 75\%$ di $\lambda = 1{,}55\,\mu\text{m}$. Hitung $\mathcal{R}$. <em>Kunci singkat:</em> $0{,}75 \times 1{,}55 / 1{,}24 \approx 0{,}938\text{ A/W}$. <em>Latihan:</em> Hitung $I_p$ bila daya terima $0{,}1\text{ mW}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum rumus referensi tanpa menurunkan ulang mekanika kuantum semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta besar integrasi Buku 19, 20, dan 21 dalam satu tautan lengkap</em> dengan penerapan di <em>Evaluasi terpadu 1: Anggaran daya, gain EDFA, dan OSNR 6 span panjang</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14, 18, 20 &amp; 24 (Integrated Systems)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai noise figure dB langsung ke dalam rumus Friis tanpa mengkonversi ke skala linier.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 1: Anggaran daya, gain EDFA, dan OSNR 6 span panjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan seluruh perhitungan penguat dan detektor pada satu kasus transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan seluruh perhitungan penguat dan detektor pada satu kasus transmisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Evaluasi terpadu 1: Anggaran daya, gain EDFA, dan OSNR 6 span panjang</em>.</li><li>Fokus kajian teknis mengenai sintesis seluruh hitungan sistem penguat Buku 21.</li><li>Mitigasi kesalahan desain praktis: melupakan pengurangan $10\log_{10}(N)$ saat mengevaluasi OSNR jaringan multi-span.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi terpadu memeriksa apakah sistem $8$ span memiliki gain cukup, daya di bawah batas saturasi, $OSNR$ akhir lulus target koheren, dan daya terima masuk jendela kerja fotodioda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi per span dan daya masukan penguat ($P_{in} = P_{out} - L_{span}$); 2. Hitung $OSNR$ akhir setelah $6$ span identik; 3. Evaluasi daya terima di detektor dan margin terhadap sensitivitas penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur tulang punggung $600\text{ km}$ dibagi $6$ span @ $100\text{ km}$ ($\alpha = 0{,}20\text{ dB/km}$, rugi $20{,}0\text{ dB/span}$). Jika daya luncur $P_{out} = +4\text{ dBm}$ ($P_{in} = -16{,}0\text{ dBm}$), penguat EDFA memiliki $NF = 4{,}5\text{ dB}$, serta rugi demux akhir $4{,}0\text{ dB}$ dengan sensitivitas detektor $-18\text{ dBm}$, hitung $OSNR$ akhir dan margin daya terima. <em>Kunci singkat:</em> $OSNR = 58 - 16{,}0 - 4{,}5 - 10\log_{10}(6) = 37{,}5 - 7{,}78 \approx 29{,}7\text{ dB}$; daya terima setelah demux $+4 - 4{,}0 = 0\text{ dBm}$ (margin $18\text{ dB}$ di atas sensitivitas). <em>Latihan:</em> Hitung ulang $OSNR$ akhir bila jumlah span diperpanjang menjadi $12$ span identik ($1.200\text{ km}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji sintesis seluruh hitungan sistem penguat Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Lembar rumus inti detektor, modulator, dan penguat optik</em> agar siap dipakai pada analisis <em>Evaluasi terpadu 2: Diagnosa lengkap kerusakan modul fotonik</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4, 6 &amp; 10 (Link Engineering)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengurangan $10\log_{10}(N)$ saat mengevaluasi OSNR jaringan multi-span.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi terpadu 2: Diagnosa lengkap kerusakan modul fotonik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan logika pemecahan masalah pada kasus daya terima hilang atau BER naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan logika pemecahan masalah pada kasus daya terima hilang atau BER naik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Evaluasi terpadu 2: Diagnosa lengkap kerusakan modul fotonik</em>.</li><li>Fokus kajian teknis mengenai alur troubleshooting terpadu lintas komponen aktif.</li><li>Mitigasi kesalahan desain praktis: langsung mengganti kabel serat ketika daya terima normal dan masalahnya ada di OSNR atau bias modulator.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat BER melonjak, periksa berurutan: daya optik masuk (OPM), kebersihan konektor, spektrum dan OSNR (OSA), bias DC modulator, arus pompa EDFA, serta suhu perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan apakah masalah berasal dari pemancar, serat, penguat, atau penerima; 2. Ukur titik uji satu per satu dari hulu ke hilir; 3. Catat akar masalah dan perbaikan permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tautan 100G koheren mencatat daya terima normal $-10\text{ dBm}$, tetapi nilai $OSNR$ anjlok dari $22\text{ dB}$ menjadi $14\text{ dB}$ sehingga pra-FEC $BER$ melampaui ambang batas $2\times 10^{-2}$. Hitung defisit margin $OSNR$ dan identifikasi langkah isolasi perangkat yang paling prioritas. <em>Kunci singkat:</em> Defisit $OSNR$ sebesar $22 - 14 = 8\text{ dB}$ (terjadi degradasi $6{,}3\times$ pada rasio sinyal-terhadap-derau), umumnya dipicu penurunan daya luncur sebelum penguat, kenaikan $NF$ EDFA, atau drift bias MZM; periksa daya masukan tiap span secara berurutan. <em>Latihan:</em> Jika $1\text{ dB}$ rugi sisipan ekstra terjadi sebelum preamp pertama, berapa penurunan $OSNR$ yang ditimbulkannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alur troubleshooting terpadu lintas komponen aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 1: Anggaran daya, gain EDFA, dan OSNR 6 span panjang</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 21 dan penuntasan seri Fotonika dan Serat Optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4, 6 &amp; 10 (Link Engineering)</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti kabel serat ketika daya terima normal dan masalahnya ada di OSNR atau bias modulator.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 21 dan penuntasan seri Fotonika dan Serat Optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum pencapaian belajar Buku 19 hingga Buku 21 sebagai fondasi sistem optik modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum pencapaian belajar Buku 19 hingga Buku 21 sebagai fondasi sistem optik modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Penutup Buku 21 dan penuntasan seri Fotonika dan Serat Optik</em>.</li><li>Fokus kajian teknis mengenai seluruh cakupan Buku 21 (<em>Komponen Fotonik</em>).</li><li>Mitigasi kesalahan desain praktis: memperlakukan sistem fotonika sebagai kotak hitam tanpa memahami fisika komponen di dalamnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari teori dasar pandu gelombang hingga fotodetektor koheren, modulator elektro-optik, dan penguat EDFA/Raman, pembaca kini memiliki bekal rekayasa menyeluruh untuk merancang dan memelihara sistem fotonika modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan ketiga lembar rumus (Buku 19, 20, dan 21) sebagai acuan terpadu; 2. Praktikkan simulasi anggaran daya dan OSNR pada kasus nyata; 3. Lanjutkan ke topik fotonika kuantum atau laser lanjut di buku berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkum anggaran kinerja satu tautan akhir: laser DFB ($P_{out} = +10\text{ dBm}$), modulator MZM (rugi sisipan $4{,}5\text{ dB}$), serat $80\text{ km}$ (rugi $16{,}0\text{ dB}$), EDFA preamp ($G = 18\text{ dB}$), dan fotodetektor InGaAs ($\mathcal{R} = 0{,}85\text{ A/W}$). Hitung daya optik tiba di detektor dan arus foto yang dihasilkan. <em>Kunci singkat:</em> Daya optik di detektor $+10 - 4{,}5 - 16{,}0 + 18 = +7{,}5\text{ dBm}$ ($\approx 5{,}62\text{ mW}$), sehingga arus foto $I_p = 0{,}85 \times 5{,}62\times 10^{-3} \approx 4{,}78\text{ mA}$ (aman atau perlu atenuator bila batas jenuh Rx $+3\text{ dBm}$). <em>Latihan:</em> Berapa nilai atenuator optik tetap (dB) yang perlu dipasang agar daya terima turun menjadi $0\text{ dBm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 21 (<em>Komponen Fotonik</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Evaluasi terpadu 2: Diagnosa lengkap kerusakan modul fotonik</em> dan mendasari keputusan pada <em>Lampiran panduan cepat memilih PIN, APD, MZM, EAM, EDFA, dan Raman</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019), <em>Fundamentals of Photonics</em>, ed. 3, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/fundamentals-of-photonics-2-volume-set-3rd-edition-p-9781119506874">tautan penerbit</a>, Bab 14, 18, 20 &amp; 24 (Integrated Systems)</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan sistem fotonika sebagai kotak hitam tanpa memahami fisika komponen di dalamnya.</p>

  </details>

  <details>
  <summary><h3>F. Lampiran panduan cepat memilih PIN, APD, MZM, EAM, EDFA, dan Raman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyediakan tabel acuan praktis ringkas untuk keputusan desain awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan tabel acuan praktis ringkas untuk keputusan desain awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan dan parameter kerja utama pada topik <em>Lampiran panduan cepat memilih PIN, APD, MZM, EAM, EDFA, dan Raman</em>.</li><li>Fokus kajian teknis mengenai subbab lampiran ini mengakhiri seluruh Buku 21 dengan panduan keputusan praktis.</li><li>Mitigasi kesalahan desain praktis: memilih konfigurasi jarak jauh mahal untuk tautan intra-kampus pendek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan PIN+DML untuk tautan pendek hemat biaya, APD/EAM untuk menengah ($20\text{–}60\text{ km}$), MZM+EDFA untuk DWDM metro/long-haul, serta hybrid Raman+koheren untuk bentang ultra-panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jarak, laju bit, dan pita panjang gelombang; 2. Cek ketersediaan daya listrik dan biaya; 3. Validasi dengan anggaran daya, dispersi, dan OSNR lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan antar-kota $400\text{ km}$ ($5$ span @ $80\text{ km}$, rugi $17{,}0\text{ dB/span}$) membawa $40\times 100\text{G}$ DWDM. Hitung total kapasitas agregat dan estimasi total penguatan EDFA yang harus disuplai sepanjang jalur (di luar rugi mux/demux akhir). <em>Kunci singkat:</em> Kapasitas agregat $40 \times 100\text{ Gbps} = 4{,}0\text{ Tbps}$, dan total penguatan terdistribusi $5 \times 17{,}0 = 85{,}0\text{ dB}$ dengan kombinasi baku transceiver koheren (MZM IQ), EDFA in-line, dan detektor koheren InGaAs. <em>Latihan:</em> Hitung total penguatan jalur jika jarak antar-kota ditambah $2$ span lagi menjadi $560\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab lampiran ini mengakhiri seluruh Buku 21 dengan panduan keputusan praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 21 dan penuntasan seri Fotonika dan Serat Optik</em> ke tahap perancangan akhir. <em>Sumber:</em> Agrawal, G. P. (2021), <em>Fiber-Optic Communication Systems</em>, ed. 5, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/fiber-optic-communication-systems-5th-edition-p-9781119737360">tautan penerbit</a>, Bab 4, 6 &amp; 10 (Link Engineering)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih konfigurasi jarak jauh mahal untuk tautan intra-kampus pendek.</p>

  </details>

</details>
