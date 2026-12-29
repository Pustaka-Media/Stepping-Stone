<h1>Atenuasi dan Dispersi pada Serat Optik</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan bahasan pada mekanisme rugi daya (atenuasi) dan pelebaran pulsa (dispersi) serat optik: skala dB/dBm, hamburan Rayleigh, serapan UV/IR/OH, rugi tekuk makro/mikro, dispersi intermodal, kromatik, PMD, kompensasi dispersi (DCF/CFBG/DSP), link power & rise-time budget, pengukuran OLTS/OTDR/CD/PMD, sistem WDM, komponen pasif, pulsa pendek/soliton, keandalan lingkungan, dan standar ITU-T. Pemanduan gelombang dibahas di Buku 19, dan komponen aktif dibahas di Buku 21.</p>

<p><strong>Rujukan Utama:</strong> Saleh, B. E. A. &amp; Teich, M. C. (2019) <em>Fundamentals of Photonics</em> (3rd ed., John Wiley &amp; Sons); Agrawal, G. P. (2021) <em>Fiber-Optic Communication Systems</em> (5th ed., John Wiley &amp; Sons); Hecht, E. (2017) <em>Optics</em> (5th ed., Pearson).</p>

<details>
<summary><h2>Bab 1: Dasar Atenuasi dan Skala Desibel pada Serat Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dasar Atenuasi dan Skala Desibel pada Serat Optik melalui rangkaian materi: Hukum Beer-Lambert dan definisi koefisien atenuasi ($\alpha$), Satuan dBm, dB, dan aturan cepat penjumlahan anggaran daya, Spektrum atenuasi silika dari $800\text{ nm}$ hingga $1.700\text{ nm}$, Klasifikasi rugi intrinsik versus ekstrinsik serat, Pengantar hubungan atenuasi terhadap batas jarak tautan.</p>

  <details>
  <summary><h3>A. Hukum Beer-Lambert dan definisi koefisien atenuasi ($\alpha$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peluruhan daya optik eksponensial di sepanjang serat optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluruhan daya optik eksponensial di sepanjang serat optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hukum Beer-Lambert dan definisi koefisien atenuasi ($\alpha$).</li><li>Alur verifikasi teknis: Catat daya masukan $P_0$ dan daya keluaran $P(L)$; kemudian Konversikan $\alpha_{dB} \approx 4{,}343 \alpha_{lin}$ bila diperlukan.</li><li>Titik kendali utama: dalam praktik telekomunikasi digunakan satuan $\text{dB/km}$ yaitu $\alpha_{dB} = (10/L)\log_{10}(P_0/P(L))$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya optik meluruh sesuai $P(z) = P_0 e^{-\alpha_{lin} z}$; dalam praktik telekomunikasi digunakan satuan $\text{dB/km}$ yaitu $\alpha_{dB} = (10/L)\log_{10}(P_0/P(L))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat daya masukan $P_0$ dan daya keluaran $P(L)$; 2. Gunakan rasio logaritmik basis 10 dibagi panjang $L$ (km); 3. Konversikan $\alpha_{dB} \approx 4{,}343 \alpha_{lin}$ bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya masuk $P_0 = 2{,}0\text{ mW}$ turun menjadi $P(L) = 0{,}20\text{ mW}$ setelah $L = 40\text{ km}$. Hitung koefisien atenuasi $\alpha_{dB}$. <em>Kunci singkat:</em> $\alpha_{dB} = (10/40)\log_{10}(10) = 0{,}25\text{ dB/km}$. <em>Latihan:</em> Berapa daya tersisa bila jarak diperpanjang menjadi $80\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi pada mekanisme rugi daya serat optik tanpa menguraikan penguat optik EDFA (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Satuan dBm, dB, dan aturan cepat penjumlahan anggaran daya</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma natural ($\ln$) pada perhitungan desibel sehingga angka meleset faktor $2{,}3$.</p>

  </details>

  <details>
  <summary><h3>B. Satuan dBm, dB, dan aturan cepat penjumlahan anggaran daya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkonversi daya absolut miliwatt ke dBm dan menjumlahkan rugi jalur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkonversi daya absolut miliwatt ke dBm dan menjumlahkan rugi jalur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Satuan dBm, dB, dan aturan cepat penjumlahan anggaran daya.</li><li>Alur verifikasi teknis: Ubah daya pemancar $P_{Tx}$ ke dBm; kemudian Bandingkan hasil terhadap sensitivitas penerima $P_{Rx}$.</li><li>Langkah penentuan akhir: Bandingkan hasil terhadap sensitivitas penerima $P_{Rx}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan dBm menyatakan daya absolut relatif terhadap $1\text{ mW}$ ($P_{dBm} = 10\log_{10}(P_{mW})$), sedangkan dB menyatakan selisih/rasio relatif sehingga seluruh rugi serat, konektor, dan splice cukup dikurangkan langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah daya pemancar $P_{Tx}$ ke dBm; 2. Kurangi total rugi serat, sambungan, konektor, dan margin sistem; 3. Bandingkan hasil terhadap sensitivitas penerima $P_{Rx}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemancar $P_{Tx} = +3\text{ dBm}$ ($2\text{ mW}$) melewati rugi serat $12\text{ dB}$ dan rugi konektor $2\text{ dB}$. Hitung daya terima dalam dBm dan mW. <em>Kunci singkat:</em> $+3 - 14 = -11\text{ dBm}$ ($\approx 0{,}079\text{ mW}$). <em>Latihan:</em> Hitung selisih daya jika pemancar ditingkatkan menjadi $+6\text{ dBm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konversi dBm praktis tanpa membahas noise termal penerima (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Hukum Beer-Lambert dan definisi koefisien atenuasi ($\alpha$)</em> dengan penerapan di <em>Spektrum atenuasi silika dari $800\text{ nm}$ hingga $1.700\text{ nm}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua nilai dBm secara aritmetik biasa ($0\text{ dBm} + 0\text{ dBm} = 0\text{ dBm}$? seharusnya $+3\text{ dBm}$).</p>

  </details>

  <details>
  <summary><h3>C. Spektrum atenuasi silika dari $800\text{ nm}$ hingga $1.700\text{ nm}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan tiga jendela transmisi utama berdasarkan nilai redaman per kilometer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga jendela transmisi utama berdasarkan nilai redaman per kilometer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Spektrum atenuasi silika dari $800\text{ nm}$ hingga $1.700\text{ nm}$.</li><li>Alur verifikasi teknis: Identifikasi pita operasi (O, E, S, C, L, U-band ITU-T); kemudian Evaluasi jarak tempuh maksimum sebelum penguatan ulang.</li><li>Langkah penentuan akhir: Evaluasi jarak tempuh maksimum sebelum penguatan ulang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada serat silika murni modern, atenuasi khas berada di sekitar $2{,}5\text{–}3{,}0\text{ dB/km}$ ($850\text{ nm}$), $0{,}35\text{ dB/km}$ ($1.310\text{ nm}$), dan mencapai minimum global $\sim 0{,}18\text{–}0{,}20\text{ dB/km}$ di $1.550\text{ nm}$ (C-band).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pita operasi (O, E, S, C, L, U-band ITU-T); 2. Baca koefisien atenuasi khas pada panjang gelombang tersebut; 3. Evaluasi jarak tempuh maksimum sebelum penguatan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tautan $100\text{ km}$ tanpa penguat, hitung selisih rugi serat murni antara $1.310\text{ nm}$ ($0{,}35\text{ dB/km}$) dan $1.550\text{ nm}$ ($0{,}20\text{ dB/km}$). <em>Kunci singkat:</em> $100 \times (0{,}35 - 0{,}20) = 15\text{ dB}$ ($31{,}6\times$ daya terima lebih besar di $1.550\text{ nm}$!). <em>Latihan:</em> Hitung rugi total di $850\text{ nm}$ ($2{,}5\text{ dB/km}$) untuk $4\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kurva redaman spektral silika tanpa membahas serat inframerah tengah non-silika.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Satuan dBm, dB, dan aturan cepat penjumlahan anggaran daya</em> agar siap dipakai pada analisis <em>Klasifikasi rugi intrinsik versus ekstrinsik serat</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih jendela $1.310\text{ nm}$ untuk tautan pasif antar-kota $80\text{ km}$ sehingga anggaran daya cepat habis.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi rugi intrinsik versus ekstrinsik serat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan batas fisika dasar kaca dari rugi akibat pemasangan atau fabrikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas fisika dasar kaca dari rugi akibat pemasangan atau fabrikasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi rugi intrinsik versus ekstrinsik serat.</li><li>Alur verifikasi teknis: Kelompokkan kontributor rugi menjadi intrinsik atau ekstrinsik; kemudian Fokus optimasi lapangan pada menekan rugi ekstrinsik.</li><li>Titik kendali utama: rugi ekstrinsik mencakup serapan pengotor $\text{OH}^-$ / ion logam, rugi tekuk makro/mikro, serta rugi sambungan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi intrinsik mencakup hamburan Rayleigh, serapan UV, dan serapan IR ikatan Si-O; rugi ekstrinsik mencakup serapan pengotor $\text{OH}^-$ / ion logam, rugi tekuk makro/mikro, serta rugi sambungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan kontributor rugi menjadi intrinsik atau ekstrinsik; 2. Ketahui bahwa rugi intrinsik menetapkan lantai minimum tak terhindarkan; 3. Fokus optimasi lapangan pada menekan rugi ekstrinsik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah serat silika memiliki rugi total $0{,}22\text{ dB/km}$ di $1.550\text{ nm}$, di mana rugi Rayleigh menyumbang $0{,}15\text{ dB/km}$. Berapa porsi gabungan serapan IR dan rugi ekstrinsik? <em>Kunci singkat:</em> $0{,}22 - 0{,}15 = 0{,}07\text{ dB/km}$. <em>Latihan:</em> Mengapa kemajuan fabrikasi modern tidak dapat menurunkan rugi silika jauh di bawah $0{,}14\text{ dB/km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan klasifikasi mekanisme rugi tanpa menghitung integral hamburan Mie.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Spektrum atenuasi silika dari $800\text{ nm}$ hingga $1.700\text{ nm}$</em> utuh, parameter di sini diteruskan ke <em>Pengantar hubungan atenuasi terhadap batas jarak tautan</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan cacat instalasi pada redaman Rayleigh alami yang memang melekat pada kaca silika.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar hubungan atenuasi terhadap batas jarak tautan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan tautan attenuation-limited versus dispersion-limited.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tautan attenuation-limited versus dispersion-limited.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengantar hubungan atenuasi terhadap batas jarak tautan.</li><li>Alur verifikasi teknis: Hitung jarak maksimum berbasis anggaran daya ($L_{att}$); kemudian Pilih nilai terkecil sebagai batas nyata tautan.</li><li>Titik kendali utama: pada laju bit tinggi ($\ge 10\text{ Gbps}$), pelebaran pulsa dispersi sering membatasi jarak lebih dulu daripada atenuasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada laju bit rendah, jarak maksimum dibatasi oleh sensitivitas penerima akibat atenuasi; pada laju bit tinggi ($\ge 10\text{ Gbps}$), pelebaran pulsa dispersi sering membatasi jarak lebih dulu daripada atenuasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak maksimum berbasis anggaran daya ($L_{att}$); 2. Hitung jarak maksimum berbasis dispersi ($L_{disp}$); 3. Pilih nilai terkecil sebagai batas nyata tautan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah tautan memiliki $L_{att} = 100\text{ km}$ tetapi $L_{disp} = 60\text{ km}$, tautan tersebut tergolong apa? <em>Kunci singkat:</em> Dispersion-limited (dibatasi dispersi pada $60\text{ km}$). <em>Latihan:</em> Solusi apa yang meningkatkan $L_{disp}$ tanpa mengubah daya pemancar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan kedua batas tautan utama yang dirinci sepanjang Bab 2 sampai Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Klasifikasi rugi intrinsik versus ekstrinsik serat</em> dan mendasari keputusan pada <em>Hamburan Rayleigh dan hukum ketergantungan $\lambda^{-4}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah penguat daya terus-menerus pada sistem yang sebenarnya dibatasi oleh dispersi kromatik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme Atenuasi Intrinsik (Rayleigh, UV, dan IR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mekanisme Atenuasi Intrinsik (Rayleigh, UV, dan IR) melalui rangkaian materi: Hamburan Rayleigh dan hukum ketergantungan $\lambda^{-4}$, Serapan ultraviolet (UV) dan tepi pita elektronik silika, Serapan inframerah (IR) oleh getaran ikatan molekul Si-O, Serapan pengotor ion $\text{OH}^-$ (water peak) dan serat zero-water-peak, Penyerapan akibat pengotor ion logam transisi dan hidrogen.</p>

  <details>
  <summary><h3>A. Hamburan Rayleigh dan hukum ketergantungan $\lambda^{-4}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penurunan redaman hamburan saat panjang gelombang diperpanjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan redaman hamburan saat panjang gelombang diperpanjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hamburan Rayleigh dan hukum ketergantungan $\lambda^{-4}$.</li><li>Alur verifikasi teknis: Gunakan nilai referensi $\alpha_R(\lambda_1)$ untuk memperkirakan $\alpha_R(\lambda_2) = \alpha_R(\lambda_1)(\lambda_1/\lambda_2)^4$; kemudian Pilih panjang gelombang panjang untuk menekan hamburan.</li><li>Langkah penentuan akhir: Pilih panjang gelombang panjang untuk menekan hamburan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluktuasi kepadatan dan komposisi skala sub-panjang gelombang yang membeku saat penarikan kaca memicu hamburan Rayleigh sebesar $\alpha_R \approx A_R / \lambda^4$ (sekitar $0{,}15\text{ dB/km}$ di $1.550\text{ nm}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai referensi $\alpha_R(\lambda_1)$ untuk memperkirakan $\alpha_R(\lambda_2) = \alpha_R(\lambda_1)(\lambda_1/\lambda_2)^4$; 2. Evaluasi kenaikan redaman bila memakai dopan $\text{GeO}_2$ berlebih; 3. Pilih panjang gelombang panjang untuk menekan hamburan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hamburan Rayleigh di $1.310\text{ nm}$ adalah $0{,}30\text{ dB/km}$, hitung perkiraannya di $1.550\text{ nm}$. <em>Kunci singkat:</em> $0{,}30 \times (1310/1550)^4 \approx 0{,}30 \times 0{,}510 \approx 0{,}153\text{ dB/km}$. <em>Latihan:</em> Berapa taksirannya di $850\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hamburan elastis Rayleigh tanpa membahas hamburan Brillouin/Raman.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengantar hubungan atenuasi terhadap batas jarak tautan</em>, uraian ini membuka jalan menuju <em>Serapan ultraviolet (UV) dan tepi pita elektronik silika</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hamburan Rayleigh berbanding terbalik linier ($1/\lambda$) terhadap panjang gelombang.</p>

  </details>

  <details>
  <summary><h3>B. Serapan ultraviolet (UV) dan tepi pita elektronik silika</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa redaman melonjak tajam di bawah $600\text{ nm}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa redaman melonjak tajam di bawah $600\text{ nm}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serapan ultraviolet (UV) dan tepi pita elektronik silika.</li><li>Alur verifikasi teknis: Hitung energi foton $E = hc/\lambda$ dalam $\text{eV}$; kemudian Pahami mengapa jendela komunikasi dijauhkan di inframerah dekat.</li><li>Langkah penentuan akhir: Pahami mengapa jendela komunikasi dijauhkan di inframerah dekat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi foton di daerah UV mampu mengeksitasi elektron valensi kaca silika ke pita konduksi (ekor Urbach), menyebabkan atenuasi eksponensial meningkat menuju panjang gelombang pendek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi foton $E = hc/\lambda$ dalam $\text{eV}$; 2. Bandingkan dengan energi celah pita silika ($\sim 9\text{ eV}$); 3. Pahami mengapa jendela komunikasi dijauhkan di inframerah dekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi foton pada $\lambda = 1.550\text{ nm}$ ($hc \approx 1.240\text{ eV}\cdot\text{nm}$) dibanding $\lambda = 400\text{ nm}$. <em>Kunci singkat:</em> $1.550\text{ nm} \approx 0{,}80\text{ eV}$; $400\text{ nm} \approx 3{,}10\text{ eV}$. <em>Latihan:</em> Berapa energi foton pada jendela $850\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ekor serapan UV kaca silika tanpa membahas fotonik semikonduktor detektor (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Hamburan Rayleigh dan hukum ketergantungan $\lambda^{-4}$</em> dengan penerapan di <em>Serapan inframerah (IR) oleh getaran ikatan molekul Si-O</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan serapan UV ketika merancang serat untuk aplikasi sensor fluoresensi pendek.</p>

  </details>

  <details>
  <summary><h3>C. Serapan inframerah (IR) oleh getaran ikatan molekul Si-O</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan batas atas jendela transmisi silika di atas $1.600\text{ nm}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas atas jendela transmisi silika di atas $1.600\text{ nm}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serapan inframerah (IR) oleh getaran ikatan molekul Si-O.</li><li>Alur verifikasi teknis: Identifikasi posisi minimum global hasil persilangan turunnya Rayleigh dan naiknya ekor IR; kemudian Gunakan serat non-silika bila bekerja di $>2\,\mu\text{m}$.</li><li>Langkah penentuan akhir: Gunakan serat non-silika bila bekerja di $>2\,\mu\text{m}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foton inframerah memicu resonansi getaran kisi kristal/molekul Si-O (puncak utama di sekitar $9\,\mu\text{m}$), tetapi ekor serapan eksponensialnya mulai naik drastis melampaui $1.600\text{ nm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi posisi minimum global hasil persilangan turunnya Rayleigh dan naiknya ekor IR; 2. Periksa spesifikasi rugi pada U-band ($1.625\text{–}1.675\text{ nm}$); 3. Gunakan serat non-silika bila bekerja di $>2\,\mu\text{m}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika serapan IR kira-kira $0{,}02\text{ dB/km}$ di $1.550\text{ nm}$ tetapi naik ke $0{,}10\text{ dB/km}$ di $1.650\text{ nm}$, berapa persen kenaikan serapan IR tersebut? <em>Kunci singkat:</em> Naik $5$ kali lipat ($+400\%$). <em>Latihan:</em> Mengapa jendela $1.550\text{ nm}$ menjadi titik kompromi terbaik antara Rayleigh dan IR?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batas IR intrinsik silika tanpa membahas sintesis kaca ZBLAN.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Serapan ultraviolet (UV) dan tepi pita elektronik silika</em> agar siap dipakai pada analisis <em>Serapan pengotor ion $\text{OH}^-$ (water peak) dan serat zero-water-peak</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap memperpanjang $\lambda$ ke $2.500\text{ nm}$ akan selalu terus menurunkan atenuasi serat silika.</p>

  </details>

  <details>
  <summary><h3>D. Serapan pengotor ion $\text{OH}^-$ (water peak) dan serat zero-water-peak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi dampak puncak serapan air di $1.383\text{ nm}$ terhadap kapasitas CWDM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak puncak serapan air di $1.383\text{ nm}$ terhadap kapasitas CWDM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serapan pengotor ion $\text{OH}^-$ (water peak) dan serat zero-water-peak.</li><li>Alur verifikasi teknis: Periksa datasheet serat apakah memenuhi standar ITU-T G.652D (low water peak); kemudian Evaluasi kelayakan kanal CWDM $1.390\text{ nm}$ dan $1.410\text{ nm}$.</li><li>Titik kendali utama: serat modern G.652D (zero-water-peak) menekan puncak ini agar pita E-band terbuka untuk CWDM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa kelembapan membentuk gugus $\text{OH}^-$ yang memiliki puncak vibrasi overtone kuat pada $1.383\text{ nm}$; serat modern G.652D (zero-water-peak) menekan puncak ini agar pita E-band terbuka untuk CWDM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa datasheet serat apakah memenuhi standar ITU-T G.652D (low water peak); 2. Waspadai penuaan hidrogen pada serat lama di lingkungan basah; 3. Evaluasi kelayakan kanal CWDM $1.390\text{ nm}$ dan $1.410\text{ nm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat G.652B lama, puncak air di $1.383\text{ nm}$ mencapai $2{,}0\text{ dB/km}$ sedangkan pada G.652D $<0{,}31\text{ dB/km}$. Berapa selisih rugi pada tautan $20\text{ km}$? <em>Kunci singkat:</em> $20 \times (2{,}0 - 0{,}31) = 33{,}8\text{ dB}$! <em>Latihan:</em> Kanal CWDM mana yang langsung terdampak jika memakai serat G.652B lama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas puncak serapan OH dalam silika tanpa membahas kimia pengeringan preform MCVD.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Serapan inframerah (IR) oleh getaran ikatan molekul Si-O</em> utuh, parameter di sini diteruskan ke <em>Penyerapan akibat pengotor ion logam transisi dan hidrogen</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang transceiver CWDM di pita $1.370\text{–}1.410\text{ nm}$ pada kabel tua tanpa mengecek apakah tipenya G.652D.</p>

  </details>

  <details>
  <summary><h3>E. Penyerapan akibat pengotor ion logam transisi dan hidrogen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami pengaruh jangka panjang difusi gas hidrogen ke dalam kaca silika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pengaruh jangka panjang difusi gas hidrogen ke dalam kaca silika.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyerapan akibat pengotor ion logam transisi dan hidrogen.</li><li>Alur verifikasi teknis: Pastikan kemurnian preform tingkat ppb; kemudian Pantau kenaikan redaman berkala di $1.240\text{ nm}$ dan $1.383\text{ nm}$.</li><li>Titik kendali utama: sementara difusi gas hidrogen bawah laut atau sumur minyak dapat membentuk ikatan baru Si-OH yang menaikkan rugi perlahan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ion seperti $\text{Fe}^{2+}, \text{Cu}^{2+}, \text{Cr}^{3+}$ menyerap cahaya pada pita terlihat hingga inframerah dekat; sementara difusi gas hidrogen bawah laut atau sumur minyak dapat membentuk ikatan baru Si-OH yang menaikkan rugi perlahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kemurnian preform tingkat ppb; 2. Gunakan lapisan karbon hermetik untuk aplikasi serat bawah laut atau minyak-gas; 3. Pantau kenaikan redaman berkala di $1.240\text{ nm}$ dan $1.383\text{ nm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kabel serat bawah laut mengalami kenaikan atenuasi $+0{,}01\text{ dB/km}$ setelah $10\text{ tahun}$ pada panjang $1.000\text{ km}$. Berapa total tambahan rugi sistem? <em>Kunci singkat:</em> $1000 \times 0{,}01 = 10\text{ dB}$. <em>Latihan:</em> Bagaimana desain kabel bawah laut mencegah masalah ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penuaan kimia serat tanpa membahas prosedur perbaikan kapal kabel.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serapan pengotor ion $\text{OH}^-$ (water peak) dan serat zero-water-peak</em> dan mendasari keputusan pada <em>Fisika kebocoran mode saat serat ditekuk melampaui batas kritis</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan margin penuaan serat (aging margin) dalam anggaran daya tautan jangka panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rugi Tekuk Makro (Macrobending) dan Mikro (Microbending)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rugi Tekuk Makro (Macrobending) dan Mikro (Microbending) melalui rangkaian materi: Fisika kebocoran mode saat serat ditekuk melampaui batas kritis, Pengukuran sensitivitas tekuk pada $1.310$, $1.550$, dan $1.625\text{ nm}$, Mekanisme microbending akibat tekanan lateral dan permukaan kasar, Serat tahan tekuk ITU-T G.657 dan desain parit indeks (trench-assisted), Pengaruh suhu dingin dan regangan mekanis terhadap stabilitas atenuasi.</p>

  <details>
  <summary><h3>A. Fisika kebocoran mode saat serat ditekuk melampaui batas kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa medan evanescent di sisi luar lengkungan terpaksa meradiasi keluar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa medan evanescent di sisi luar lengkungan terpaksa meradiasi keluar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Fisika kebocoran mode saat serat ditekuk melampaui batas kritis.</li><li>Alur verifikasi teknis: Identifikasi radius tekuk aktual $R$; kemudian Pastikan $R \ge R_{min}$ sesuai datasheet (umumnya $30\text{ mm}$ untuk G.652).</li><li>Titik kendali utama: energi di luar radius radiasi akhirnya bocor keluar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika serat ditekuk beradius $R$, bagian muka gelombang di sisi luar lengkungan harus melaju lebih cepat dari kecepatan cahaya di selubung ($c/n_2$) agar tetap sefasa; energi di luar radius radiasi akhirnya bocor keluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi radius tekuk aktual $R$; 2. Bandingkan dengan radius kritis $R_c \propto \lambda / \Delta^{3/2}$; 3. Pastikan $R \ge R_{min}$ sesuai datasheet (umumnya $30\text{ mm}$ untuk G.652).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa rugi tekuk makro meningkat eksponensial ketika radius $R$ diperkecil dari $20\text{ mm}$ ke $5\text{ mm}$? <em>Kunci singkat:</em> Karena radius radiasi mendekati batas inti sehingga porsi daya gelombang evanescent yang terpancar naik drastis. <em>Latihan:</em> Bandingkan nilai $R_c$ pada $\lambda = 1.310\text{ nm}$ vs $1.550\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep fisik radiasi tekuk tanpa menurunkan integral fungsi Airy lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyerapan akibat pengotor ion logam transisi dan hidrogen</em>, uraian ini membuka jalan menuju <em>Pengukuran sensitivitas tekuk pada $1.310$, $1.550$, dan $1.625\text{ nm}$</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel serat dengan cable tie plastik ditarik terlalu kencang hingga menekuk inti lokal.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran sensitivitas tekuk pada $1.310$, $1.550$, dan $1.625\text{ nm}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan perbandingan rugi antar-panjang gelombang untuk mendeteksi tekukan lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan perbandingan rugi antar-panjang gelombang untuk mendeteksi tekukan lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran sensitivitas tekuk pada $1.310$, $1.550$, dan $1.625\text{ nm}$.</li><li>Alur verifikasi teknis: Ukur rugi titik curiga pada dua panjang gelombang ($1.310$ dan $1.550\text{ nm}$); kemudian Longgarkan gulungan kabel di kotak sambungan.</li><li>Langkah penentuan akhir: Longgarkan gulungan kabel di kotak sambungan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengukuran OTDR atau OPM menunjukkan rugi jauh lebih besar di $1.550/1.625\text{ nm}$ daripada $1.310\text{ nm}$ pada titik yang sama, itu tanda pasti adanya tekukan makro (macrobend), bukan sambungan kotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rugi titik curiga pada dua panjang gelombang ($1.310$ dan $1.550\text{ nm}$); 2. Jika selisih rugi besar ($>0{,}5\text{ dB}$ lebih buruk di $1.550\text{ nm}$), diagnosa sebagai tekukan; 3. Longgarkan gulungan kabel di kotak sambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik sambungan di tiang menunjukkan rugi $0{,}1\text{ dB}$ di $1.310\text{ nm}$ tetapi melonjak menjadi $1{,}8\text{ dB}$ di $1.550\text{ nm}$. Apa penyebab paling mungkin? <em>Kunci singkat:</em> Tekukan makro (macrobend) akibat lilitan terlalu rapat di dalam closure. <em>Latihan:</em> Bagaimana ciri rugi jika penyebabnya adalah ujung splice kotor atau patah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosa tekuk dual-wavelength praktis tanpa membahas perangkat lunak analisis OTDR.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Fisika kebocoran mode saat serat ditekuk melampaui batas kritis</em> dengan penerapan di <em>Mekanisme microbending akibat tekanan lateral dan permukaan kasar</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penggalian ulang dan pemotongan splice padahal hanya perlu melonggarkan lilitan di dalam kotak.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme microbending akibat tekanan lateral dan permukaan kasar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal distorsi acak skala sub-milimeter yang mengkopel daya ke mode radiasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal distorsi acak skala sub-milimeter yang mengkopel daya ke mode radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Mekanisme microbending akibat tekanan lateral dan permukaan kasar.</li><li>Alur verifikasi teknis: Pilih lapisan primer akrilat dalam yang lunak sebagai bantalan peredam tekanan; kemudian Evaluasi sensitivitas suhu dingin ekstrem.</li><li>Titik kendali utama: hal ini menaikkan rugi terutama pada serat berinti lebar atau $NA$ rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Microbending terjadi ketika serat ditekan terhadap permukaan kasar atau saat jaket menyusut dingin tidak merata; hal ini menaikkan rugi terutama pada serat berinti lebar atau $NA$ rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih lapisan primer akrilat dalam yang lunak sebagai bantalan peredam tekanan; 2. Hindari membebani kabel dengan tumpukan berat di baki kabel; 3. Evaluasi sensitivitas suhu dingin ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika serat mengalami microbending seragam sebesar $0{,}05\text{ dB/km}$ sepanjang $40\text{ km}$, berapa tambahan rugi total tautan? <em>Kunci singkat:</em> $40 \times 0{,}05 = 2{,}0\text{ dB}$. <em>Latihan:</em> Berapa persen daya terima berkurang akibat tambahan $2{,}0\text{ dB}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fenomena microbend operasional tanpa membahas teori mode terkopel statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengukuran sensitivitas tekuk pada $1.310$, $1.550$, dan $1.625\text{ nm}$</em> agar siap dipakai pada analisis <em>Serat tahan tekuk ITU-T G.657 dan desain parit indeks (trench-assisted)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kabel tight-buffer tipis tanpa bantalan tambahan di bawah injakan lantai atau penjepit logam keras.</p>

  </details>

  <details>
  <summary><h3>D. Serat tahan tekuk ITU-T G.657 dan desain parit indeks (trench-assisted)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kinerja rugi tekuk kelas G.657.A1, A2, dan B3 untuk instalasi FTTH.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kinerja rugi tekuk kelas G.657.A1, A2, dan B3 untuk instalasi FTTH.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat tahan tekuk ITU-T G.657 dan desain parit indeks (trench-assisted).</li><li>Alur verifikasi teknis: Identifikasi kelas instalasi (drop cable luar vs dalam ruangan sudut tajam); kemudian Pastikan kompatibilitas penyambungan terhadap G.652D.</li><li>Langkah penentuan akhir: Pastikan kompatibilitas penyambungan terhadap G.652D.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan parit berindeks bias rendah mengelilingi inti menekan ekor gelombang evanescent sehingga menekan rugi tekuk di $1.550\text{ nm}$ menjadi $<0{,}03\text{ dB}$ per lilitan pada radius $7{,}5\text{–}10\text{ mm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kelas instalasi (drop cable luar vs dalam ruangan sudut tajam); 2. Cocokkan spesifikasi radius tekuk minimum ($10, 7{,}5$, atau $5\text{ mm}$); 3. Pastikan kompatibilitas penyambungan terhadap G.652D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan FTTH melewati $6$ sudut dinding tajam ($R = 10\text{ mm}$). Jika G.652D rugi $1{,}0\text{ dB/sudut}$ sedangkan G.657.A2 rugi $0{,}05\text{ dB/sudut}$, berapa selisih rugi total? <em>Kunci singkat:</em> $6 \times (1{,}0 - 0{,}05) = 5{,}7\text{ dB}$. <em>Latihan:</em> Mengapa selisih ini sangat penting bagi splitter rasio $1:32$ atau $1:64$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan standar tekuk praktis tanpa membahas fabrikasi doping fluorin.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Mekanisme microbending akibat tekanan lateral dan permukaan kasar</em> utuh, parameter di sini diteruskan ke <em>Pengaruh suhu dingin dan regangan mekanis terhadap stabilitas atenuasi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa menekuk G.657 melebihi batas lelah mekanis kaca sehingga serat patah beberapa bulan kemudian.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh suhu dingin dan regangan mekanis terhadap stabilitas atenuasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi kenaikan rugi kabel luar ruang pada variasi musim ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi kenaikan rugi kabel luar ruang pada variasi musim ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh suhu dingin dan regangan mekanis terhadap stabilitas atenuasi.</li><li>Alur verifikasi teknis: Gunakan desain kabel loose-tube berisi serat sedikit lebih panjang (excess fiber length); kemudian Uji perubahan redaman pada ruang uji termal.</li><li>Langkah penentuan akhir: Uji perubahan redaman pada ruang uji termal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan koefisien muai termal antara kaca silika ($0{,}55 \times 10^{-6}/^\circ\text{C}$) dan selubung polimer ($\sim 100 \times 10^{-6}/^\circ\text{C}$) dapat menyebabkan pengerutan dan tekuk mikro saat suhu turun drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan desain kabel loose-tube berisi serat sedikit lebih panjang (excess fiber length); 2. Periksa rentang suhu operasi datasheet (misal $-40^\circ\text{C}$ hingga $+70^\circ\text{C}$); 3. Uji perubahan redaman pada ruang uji termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa kali lipat lebih besar koefisien muai polimer jaket ($\sim 100 \times 10^{-6}$) dibanding kaca silika ($0{,}55 \times 10^{-6}$)? <em>Kunci singkat:</em> Lebih dari $180$ kali lipat lebih besar! <em>Latihan:</em> Apa fungsi ruang longgar di dalam tabung loose-tube?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kestabilan termal atenuasi tanpa membahas perhitungan mekanika kekuatan tarik kawat baja.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serat tahan tekuk ITU-T G.657 dan desain parit indeks (trench-assisted)</em> dan mendasari keputusan pada <em>Perbedaan waktu tempuh sinar aksial vs sinar sudut kritis</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kabel ketat (tight-buffer) tanpa pelindung di luar ruangan bersuhu beku ekstrem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Dispersi Intermodal (Modal Dispersion) pada Serat Multimode</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dispersi Intermodal (Modal Dispersion) pada Serat Multimode melalui rangkaian materi: Perbedaan waktu tempuh sinar aksial vs sinar sudut kritis, Pengurangan dispersi modal oleh profil graded-index parabolik, Produk bandwidth-jarak ($B \cdot L$) dan laju bit maksimum, Efek mode coupling dan hukum akar panjang ($\sqrt{L}$), Pengaruh kondisi peluncuran (OFL vs RML/EMB) dari LED vs VCSEL.</p>

  <details>
  <summary><h3>A. Perbedaan waktu tempuh sinar aksial vs sinar sudut kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan pelebaran pulsa maksimum per satuan panjang pada serat step-index.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan pelebaran pulsa maksimum per satuan panjang pada serat step-index.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan waktu tempuh sinar aksial vs sinar sudut kritis.</li><li>Alur verifikasi teknis: Masukkan $n_1$ dan $\Delta$ (atau $NA$); kemudian Konversikan ke satuan $\text{ns/km}$.</li><li>Langkah penentuan akhir: Konversikan ke satuan $\text{ns/km}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinar lurus aksial menempuh jarak $L$ dengan waktu $t_{min} = L n_1 / c$, sedangkan sinar terpantul pada sudut kritis menempuh $L / \sin\theta_c = L n_1 / n_2$, menghasilkan selisih $\Delta T / L = (n_1 / c) (n_1/n_2 - 1) \approx n_1 \Delta / c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan $n_1$ dan $\Delta$ (atau $NA$); 2. Hitung $\Delta T_{SI} / L \approx (n_1 \Delta) / c$ (atau $NA^2 / (2 n_1 c)$); 3. Konversikan ke satuan $\text{ns/km}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat multimode step-index memiliki $n_1 = 1{,}48$ dan $\Delta = 0{,}01$. Hitung pelebaran pulsa per kilometer. <em>Kunci singkat:</em> $\Delta T/L \approx (1{,}48 \times 0{,}01) / (3 \times 10^8) \approx 49{,}3\text{ ns/km}$. <em>Latihan:</em> Hitung pelebaran pulsa jika $\Delta$ diperkecil menjadi $0{,}005$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dispersi modal step-index murni tanpa membahas pencampuran mode acak.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh suhu dingin dan regangan mekanis terhadap stabilitas atenuasi</em>, uraian ini membuka jalan menuju <em>Pengurangan dispersi modal oleh profil graded-index parabolik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus step-index untuk memprediksi bandwidth serat graded-index modern OM3/OM4.</p>

  </details>

  <details>
  <summary><h3>B. Pengurangan dispersi modal oleh profil graded-index parabolik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lompatan bandwidth ketika beralih dari step-index ke graded-index.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lompatan bandwidth ketika beralih dari step-index ke graded-index.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengurangan dispersi modal oleh profil graded-index parabolik.</li><li>Alur verifikasi teknis: Hitung faktor peningkatan $8/\Delta$; kemudian Bandingkan dengan step-index untuk panjang sama.</li><li>Langkah penentuan akhir: Bandingkan dengan step-index untuk panjang sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan profil indeks parabolik optimal ($\alpha \approx 2 - 2\Delta$), pelebaran pulsa menyusut drastis menjadi $\Delta T_{GI} / L \approx n_1 \Delta^2 / (8c)$, yaitu faktor $8/\Delta$ lebih kecil dari step-index.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung faktor peningkatan $8/\Delta$; 2. Hitung $\Delta T_{GI} / L = n_1 \Delta^2 / (8c)$; 3. Bandingkan dengan step-index untuk panjang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n_1 = 1{,}48$ dan $\Delta = 0{,}01$, hitung pelebaran pulsa graded-index parabolik per km. <em>Kunci singkat:</em> $(1{,}48 \times 10^{-4}) / (8 \times 3 \times 10^8) \approx 61{,}7\text{ ps/km}$ (turun hampir $800\times$ lipat!). <em>Latihan:</em> Berapa faktor perbandingan antara step-index ($49{,}3\text{ ns/km}$) dan graded-index ($61{,}7\text{ ps/km}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rumus ideal profil optimal tanpa membahas cacat pembuatan profil tengah (center dip).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perbedaan waktu tempuh sinar aksial vs sinar sudut kritis</em> dengan penerapan di <em>Produk bandwidth-jarak ($B \cdot L$) dan laju bit maksimum</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua serat multimode $50\,\mu\text{m}$ memiliki dispersi modal sebesar $50\text{ ns/km}$.</p>

  </details>

  <details>
  <summary><h3>C. Produk bandwidth-jarak ($B \cdot L$) dan laju bit maksimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan batas laju data digital dari spesifikasi bandwidth serat multimode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas laju data digital dari spesifikasi bandwidth serat multimode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Produk bandwidth-jarak ($B \cdot L$) dan laju bit maksimum.</li><li>Alur verifikasi teknis: Baca nilai $B \cdot L$ (misal $2.000\text{ MHz}\cdot\text{km}$ untuk OM3); kemudian Evaluasi kecukupan terhadap laju bit target.</li><li>Langkah penentuan akhir: Evaluasi kecukupan terhadap laju bit target.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghindari tumpang tindih antar-simbol (ISI), batas produk bandwidth-jarak didekati oleh $B \cdot L \approx 1 / (2 \Delta T/L)$ atau secara konservatif $0{,}35 / \sigma_{RMS}$ (dalam satuan $\text{MHz}\cdot\text{km}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai $B \cdot L$ (misal $2.000\text{ MHz}\cdot\text{km}$ untuk OM3); 2. Bagi dengan jarak tautan $L$ dalam km; 3. Evaluasi kecukupan terhadap laju bit target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat OM3 memiliki bandwidth modal efektif $2.000\text{ MHz}\cdot\text{km}$. Berapa bandwidth maksimum yang tersedia pada jarak $0{,}5\text{ km}$ ($500\text{ m}$)? <em>Kunci singkat:</em> $2.000 / 0{,}5 = 4.000\text{ MHz}$ ($4\text{ GHz}$). <em>Latihan:</em> Berapa jarak maksimum bila dibutuhkan bandwidth $10\text{ GHz}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batas bandwidth linear tanpa membahas modulasi PAM4 bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengurangan dispersi modal oleh profil graded-index parabolik</em> agar siap dipakai pada analisis <em>Efek mode coupling dan hukum akar panjang ($\sqrt{L}$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $B \cdot L$ dengan jarak alih-alih membaginya saat menghitung bandwidth sisa.</p>

  </details>

  <details>
  <summary><h3>D. Efek mode coupling dan hukum akar panjang ($\sqrt{L}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa pelebaran pulsa multimode panjang tumbuh lebih lambat dari linier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa pelebaran pulsa multimode panjang tumbuh lebih lambat dari linier.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Efek mode coupling dan hukum akar panjang ($\sqrt{L}$).</li><li>Alur verifikasi teknis: Gunakan model linier ($\propto L$) untuk perkiraan konservatif serat pendek; kemudian Validasi dengan uji transmisi aktual.</li><li>Langkah penentuan akhir: Validasi dengan uji transmisi aktual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di atas panjang kesetimbangan (equilibrium mode length), ketidaksempurnaan mikro memicu pertukaran energi antar-mode sehingga pertumbuhan pelebaran pulsa berubah dari $\propto L$ menjadi $\propto L^\gamma$ ($\gamma \approx 0{,}5\text{–}0{,}8$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan model linier ($\propto L$) untuk perkiraan konservatif serat pendek; 2. Gunakan eksponen empiris pabrikan (umumnya $0{,}7\text{–}0{,}8$) untuk jarak menengah; 3. Validasi dengan uji transmisi aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pelebaran pulsa terukur $20\text{ ns}$ pada $1\text{ km}$, bandingkan prediksi pada $4\text{ km}$ antara model linier ($\gamma = 1$) dan mode coupling ($\gamma = 0{,}5$). <em>Kunci singkat:</em> Linier $= 80\text{ ns}$; $\sqrt{L}$ $= 20 \times \sqrt{4} = 40\text{ ns}$. <em>Latihan:</em> Mengapa insinyur tidak mengandalkan penuh angka $\gamma = 0{,}5$ untuk desain aman?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fenomena pencampuran mode empiris tanpa membahas persamaan difusi daya Gloge.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Produk bandwidth-jarak ($B \cdot L$) dan laju bit maksimum</em> utuh, parameter di sini diteruskan ke <em>Pengaruh kondisi peluncuran (OFL vs RML/EMB) dari LED vs VCSEL</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pencampuran mode terjadi sempurna tanpa disertai sedikit pun tambahan rugi microbending.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh kondisi peluncuran (OFL vs RML/EMB) dari LED vs VCSEL</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa sumber laser VCSEL sempit memberi bandwidth lebih tinggi dari LED.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa sumber laser VCSEL sempit memberi bandwidth lebih tinggi dari LED.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh kondisi peluncuran (OFL vs RML/EMB) dari LED vs VCSEL.</li><li>Alur verifikasi teknis: Pastikan jenis sumber pemancar (LED vs VCSEL) cocok dengan kelas serat; kemudian Hindari meluncurkan laser tepat di pusat cacat index-dip.</li><li>Titik kendali utama: laser VCSEL hanya mengeksitasi sekelompok kecil mode tengah sehingga bandwidth modal efektif (EMB) jauh lebih tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LED mengisi seluruh mode termasuk mode tepi berkecepatan jauh berbeda (Overfilled Launch / OFL); laser VCSEL hanya mengeksitasi sekelompok kecil mode tengah sehingga bandwidth modal efektif (EMB) jauh lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan jenis sumber pemancar (LED vs VCSEL) cocok dengan kelas serat; 2. Gunakan nilai EMB untuk tautan laser $850\text{ nm}$ (OM3/OM4); 3. Hindari meluncurkan laser tepat di pusat cacat index-dip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat OM3 memiliki spesifikasi OFL $1.500\text{ MHz}\cdot\text{km}$ tetapi EMB (VCSEL) $2.000\text{ MHz}\cdot\text{km}$. Berapa persen kenaikan bandwidth efektif? <em>Kunci singkat:</em> $(2000 - 1500)/1500 \approx 33{,}3\%$. <em>Latihan:</em> Mengapa serat OM1/OM2 lama tidak dianjurkan untuk sistem 10G VCSEL jarak jauh?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kondisi peluncuran sumber pada multimode tanpa membahas desain modul transceiver.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Efek mode coupling dan hukum akar panjang ($\sqrt{L}$)</em> dan mendasari keputusan pada <em>Dispersi material dari persamaan Sellmeier kaca silika</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai spesifikasi EMB untuk perhitungan tautan yang masih memakai LED murah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Dispersi Kromatik (Dispersi Material dan Pandu Gelombang)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dispersi Kromatik (Dispersi Material dan Pandu Gelombang) melalui rangkaian materi: Dispersi material dari persamaan Sellmeier kaca silika, Dispersi pandu gelombang ($D_w$) dan interaksi dengan bilangan $V$, Dispersi total $D(\lambda)$, slope dispersi ($S$), dan $\lambda_0$, Parameter dispersi kecepatan grup ($\beta_2$) dan panjang dispersi ($L_D$), Pengaruh lebar spektrum sumber (LED vs FP vs DFB) pada pelebaran pulsa.</p>

  <details>
  <summary><h3>A. Dispersi material dari persamaan Sellmeier kaca silika</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa panjang gelombang berbeda memiliki indeks bias berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa panjang gelombang berbeda memiliki indeks bias berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dispersi material dari persamaan Sellmeier kaca silika.</li><li>Alur verifikasi teknis: Hitung koefisien dispersi material $D_m = -(\lambda/c)(d^2n/d\lambda^2)$; kemudian Kalikan dengan lebar spektrum sumber dan panjang serat.</li><li>Langkah penentuan akhir: Kalikan dengan lebar spektrum sumber dan panjang serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Respons dipol elektron kaca silika terhadap frekuensi cahaya menyebabkan indeks bias berubah terhadap $\lambda$ ($dn/d\lambda$ dan $d^2n/d\lambda^2$), sehingga komponen spektrum berbeda tiba di waktu berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung koefisien dispersi material $D_m = -(\lambda/c)(d^2n/d\lambda^2)$; 2. Perhatikan titik nol dispersi material silika murni di sekitar $1.270\text{ nm}$; 3. Kalikan dengan lebar spektrum sumber dan panjang serat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\lambda = 1.550\text{ nm}$, dispersi material silika $D_m \approx +22\text{ ps/(nm}\cdot\text{km)}$. Jika sumber laser memiliki lebar garis $\Delta\lambda = 2\text{ nm}$ sepanjang $50\text{ km}$, berapa pelebaran pulsa material? <em>Kunci singkat:</em> $22 \times 2 \times 50 = 2.200\text{ ps} = 2{,}2\text{ ns}$. <em>Latihan:</em> Hitung pelebaran bila laser diganti sumber pita sempit $\Delta\lambda = 0{,}1\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dispersi material tanpa menurunkan tabel konstanta Sellmeier tiga suku.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh kondisi peluncuran (OFL vs RML/EMB) dari LED vs VCSEL</em>, uraian ini membuka jalan menuju <em>Dispersi pandu gelombang ($D_w$) dan interaksi dengan bilangan $V$</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dispersi kromatik hilang total begitu menggunakan serat single-mode.</p>

  </details>

  <details>
  <summary><h3>B. Dispersi pandu gelombang ($D_w$) dan interaksi dengan bilangan $V$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana geometri pengurungan inti menciptakan dispersi negatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana geometri pengurungan inti menciptakan dispersi negatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dispersi pandu gelombang ($D_w$) dan interaksi dengan bilangan $V$.</li><li>Alur verifikasi teknis: Evaluasi tanda negatif $D_w$ (umumnya $-3\text{ hingga }-6\text{ ps/(nm}\cdot\text{km)}$ pada G.652 di $1.550\text{ nm}$); kemudian Evaluasi pergeseran panjang gelombang dispersi nol.</li><li>Langkah penentuan akhir: Evaluasi pergeseran panjang gelombang dispersi nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan distribusi daya antara inti ($n_1$) dan selubung ($n_2$) seiring perubahan $\lambda$ menyebabkan konstanta propagasi efektif berubah, menghasilkan dispersi pandu gelombang negatif $D_w \propto -\Delta (d^2(Vb)/dV^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi tanda negatif $D_w$ (umumnya $-3\text{ hingga }-6\text{ ps/(nm}\cdot\text{km)}$ pada G.652 di $1.550\text{ nm}$); 2. Jumlahkan dengan dispersi material positif $D_m$; 3. Evaluasi pergeseran panjang gelombang dispersi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di $\lambda = 1.550\text{ nm}$ pada serat G.652, jika $D_m \approx +22\text{ ps/(nm}\cdot\text{km)}$ dan $D_w \approx -5\text{ ps/(nm}\cdot\text{km)}$, berapa dispersi kromatik total $D$? <em>Kunci singkat:</em> $D = D_m + D_w = +17\text{ ps/(nm}\cdot\text{km)}$. <em>Latihan:</em> Apa yang terjadi pada panjang gelombang dispersi nol jika $|D_w|$ sengaja diperbesar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penjumlahan $D_m$ dan $D_w$ tanpa menurunkan turunan kedua kurva $b(V)$.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Dispersi material dari persamaan Sellmeier kaca silika</em> dengan penerapan di <em>Dispersi total $D(\lambda)$, slope dispersi ($S$), dan $\lambda_0$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif pada $D_w$ saat menjumlahkan dengan $D_m$ di atas $1.270\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>C. Dispersi total $D(\lambda)$, slope dispersi ($S$), dan $\lambda_0$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung nilai dispersi di sekitar titik dispersi nol ($\lambda_0$) dan C-band.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai dispersi di sekitar titik dispersi nol ($\lambda_0$) dan C-band.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dispersi total $D(\lambda)$, slope dispersi ($S$), dan $\lambda_0$.</li><li>Alur verifikasi teknis: Gunakan nilai $D \approx 17\text{ ps/(nm}\cdot\text{km)}$ untuk G.652 di $1.550\text{ nm}$; kemudian Hitung $\Delta T = |D| \cdot \Delta\lambda \cdot L$.</li><li>Titik kendali utama: di dekat $\lambda_0$, $D(\lambda) \approx S_0 (\lambda - \lambda_0)$ (atau formula Sellmeier standar ITU-T).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada serat G.652, $\lambda_0 \approx 1.310\text{ nm}$ dan slope dispersi $S_0 \approx 0{,}09\text{ ps/(nm}^2\cdot\text{km)}$; di dekat $\lambda_0$, $D(\lambda) \approx S_0 (\lambda - \lambda_0)$ (atau formula Sellmeier standar ITU-T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai $D \approx 17\text{ ps/(nm}\cdot\text{km)}$ untuk G.652 di $1.550\text{ nm}$; 2. Gunakan pendekatan $S_0(\lambda - \lambda_0)$ di dekat $1.310\text{ nm}$; 3. Hitung $\Delta T = |D| \cdot \Delta\lambda \cdot L$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat G.652 ($\lambda_0 = 1.310\text{ nm}$, $S_0 = 0{,}09\text{ ps/(nm}^2\cdot\text{km)}$), hitung perkiraan dispersi di $\lambda = 1.330\text{ nm}$. <em>Kunci singkat:</em> $0{,}09 \times (1330 - 1310) = 1{,}8\text{ ps/(nm}\cdot\text{km)}$. <em>Latihan:</em> Bandingkan nilai tersebut dengan $\lambda = 1.550\text{ nm}$ ($17\text{ ps/(nm}\cdot\text{km)}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembacaan parameter $D$ dan $S$ standar ITU-T tanpa membahas dispersi orde ketiga $\beta_3$.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Dispersi pandu gelombang ($D_w$) dan interaksi dengan bilangan $V$</em> agar siap dipakai pada analisis <em>Parameter dispersi kecepatan grup ($\beta_2$) dan panjang dispersi ($L_D$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan dispersi nol tepat di $1.310\text{ nm}$ berlaku untuk semua kanal pita lebar di sekitarnya.</p>

  </details>

  <details>
  <summary><h3>D. Parameter dispersi kecepatan grup ($\beta_2$) dan panjang dispersi ($L_D$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan satuan teknik $D$ ($\text{ps/(nm}\cdot\text{km)}$) dengan parameter fisika $\beta_2$ ($\text{ps}^2/\text{km}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan satuan teknik $D$ ($\text{ps/(nm}\cdot\text{km)}$) dengan parameter fisika $\beta_2$ ($\text{ps}^2/\text{km}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Parameter dispersi kecepatan grup ($\beta_2$) dan panjang dispersi ($L_D$).</li><li>Alur verifikasi teknis: Konversikan $D$ ke $\beta_2$ menggunakan faktor $-\lambda^2/(2\pi c)$; kemudian Hitung $L_D = T_0^2 / |\beta_2|$.</li><li>Titik kendali utama: panjang dispersi $L_D = T_0^2 / |\beta_2|$ menunjukkan jarak di mana pulsa Gaussian tanpa chirp melebar sebesar $\sqrt{2}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam persamaan propagasi pulsa digunakan $\beta_2 = -(\lambda^2 / 2\pi c) D$; panjang dispersi $L_D = T_0^2 / |\beta_2|$ menunjukkan jarak di mana pulsa Gaussian tanpa chirp melebar sebesar $\sqrt{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan $D$ ke $\beta_2$ menggunakan faktor $-\lambda^2/(2\pi c)$; 2. Perhatikan bahwa $D > 0$ (anomalous dispersion di $1.550\text{ nm}$) berarti $\beta_2 < 0$; 3. Hitung $L_D = T_0^2 / |\beta_2|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk G.652 di $1.550\text{ nm}$ ($D \approx +17\text{ ps/(nm}\cdot\text{km)}$, $\beta_2 \approx -21{,}7\text{ ps}^2/\text{km}$), hitung $L_D$ bagi pulsa $T_0 = 50\text{ ps}$. <em>Kunci singkat:</em> $L_D = 50^2 / 21{,}7 \approx 115\text{ km}$. <em>Latihan:</em> Berapa $L_D$ jika lebar pulsa dipersempit menjadi $T_0 = 5\text{ ps}$ ($10\times$ lebih cepat)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hubungan $D$, $\beta_2$, dan $L_D$ tanpa membahas evolusi soliton.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Dispersi total $D(\lambda)$, slope dispersi ($S$), dan $\lambda_0$</em> utuh, parameter di sini diteruskan ke <em>Pengaruh lebar spektrum sumber (LED vs FP vs DFB) pada pelebaran pulsa</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada hubungan antara $\beta_2$ dan $D$ saat menentukan rezim dispersi normal vs anomal.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh lebar spektrum sumber (LED vs FP vs DFB) pada pelebaran pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi penghematan dispersi drastis saat beralih ke laser pita sempit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penghematan dispersi drastis saat beralih ke laser pita sempit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh lebar spektrum sumber (LED vs FP vs DFB) pada pelebaran pulsa.</li><li>Alur verifikasi teknis: Baca lebar spektrum $\Delta\lambda$ (FWHM atau RMS) pada datasheet pemancar; kemudian Bandingkan $\Delta T$ dengan batas $0{,}25 / B$ (seperempat periode bit).</li><li>Langkah penentuan akhir: Bandingkan $\Delta T$ dengan batas $0{,}25 / B$ (seperempat periode bit).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelebaran pulsa kromatik berbanding lurus dengan lebar spektrum $\Delta\lambda$: LED ($40\text{ nm}$) sangat cepat melebar, laser Fabry-Perot ($2\text{–}3\text{ nm}$) sedang, sedangkan laser DFB ($<0{,}1\text{ nm}$) memungkinkan jarak jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca lebar spektrum $\Delta\lambda$ (FWHM atau RMS) pada datasheet pemancar; 2. Hitung $\Delta T = |D| \cdot \Delta\lambda \cdot L$; 3. Bandingkan $\Delta T$ dengan batas $0{,}25 / B$ (seperempat periode bit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan $40\text{ km}$ G.652 di $1.550\text{ nm}$ ($D = 17$), bandingkan pelebaran pulsa laser FP ($\Delta\lambda = 2\text{ nm}$) vs DFB ($\Delta\lambda = 0{,}1\text{ nm}$). <em>Kunci singkat:</em> FP $= 1.360\text{ ps}$ ($1{,}36\text{ ns}$); DFB $= 68\text{ ps}$. <em>Latihan:</em> Apakah laser FP masih layak dipakai untuk laju $10\text{ Gbps}$ ($T_b = 100\text{ ps}$) di jarak tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batas sumber inkohoren/multi-mode terhadap dispersi tanpa membahas chirp modulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Parameter dispersi kecepatan grup ($\beta_2$) dan panjang dispersi ($L_D$)</em> dan mendasari keputusan pada <em>Asal fisik PMD dari ketidakbulatan inti acak sepanjang serat</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih laser Fabry-Perot murah untuk tautan $10\text{ Gbps}$ jarak $40\text{ km}$ di $1.550\text{ nm}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Polarization Mode Dispersion (PMD) dan Efek Orde Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Polarization Mode Dispersion (PMD) dan Efek Orde Tinggi melalui rangkaian materi: Asal fisik PMD dari ketidakbulatan inti acak sepanjang serat, Perbedaan kabel serat lama (1990-an) vs serat modern rendah PMD, Penjumlahan total seluruh sumber dispersi dalam satu tautan, Dampak dispersi terhadap penalti daya (dispersion power penalty), Pengantar chirp laser modulasi langsung dan pelebaran pulsa negatif.</p>

  <details>
  <summary><h3>A. Asal fisik PMD dari ketidakbulatan inti acak sepanjang serat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana dua polarisasi ortogonal mengalami beda waktu tiba acak (DGD).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana dua polarisasi ortogonal mengalami beda waktu tiba acak (DGD).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Asal fisik PMD dari ketidakbulatan inti acak sepanjang serat.</li><li>Alur verifikasi teknis: Baca koefisien PMD kabel ($\text{ps}/\sqrt{\text{km}}$); kemudian Pastikan DGD rata-rata di bawah $\sim 10\%$ periode bit ($0{,}1 T_b$).</li><li>Titik kendali utama: menghasilkan selisih waktu tunda grup diferensial (DGD) yang tumbuh sebanding dengan $\sqrt{L}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakbulatan geometri kecil dan tegangan acak sepanjang kabel membuat sumbu cepat/lambat berubah acak; menghasilkan selisih waktu tunda grup diferensial (DGD) yang tumbuh sebanding dengan $\sqrt{L}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca koefisien PMD kabel ($\text{ps}/\sqrt{\text{km}}$); 2. Hitung rata-rata DGD $= PMD \times \sqrt{L}$; 3. Pastikan DGD rata-rata di bawah $\sim 10\%$ periode bit ($0{,}1 T_b$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat modern memiliki koefisien $PMD = 0{,}1\text{ ps}/\sqrt{\text{km}}$. Hitung DGD rata-rata pada panjang $L = 400\text{ km}$. <em>Kunci singkat:</em> $0{,}1 \times \sqrt{400} = 2{,}0\text{ ps}$. <em>Latihan:</em> Pada laju $100\text{ Gbps}$ ($T_b = 10\text{ ps}$), berapa persen dari periode bit nilai tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas PMD orde pertama tanpa membahas distribusi Maxwellian DGD statistik rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh lebar spektrum sumber (LED vs FP vs DFB) pada pelebaran pulsa</em>, uraian ini membuka jalan menuju <em>Perbedaan kabel serat lama (1990-an) vs serat modern rendah PMD</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan koefisien PMD secara linier dengan panjang $L$ alih-alih $\sqrt{L}$.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan kabel serat lama (1990-an) vs serat modern rendah PMD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kelayakan infrastruktur kabel lama saat di-upgrade ke $40\text{G}/100\text{G}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan infrastruktur kabel lama saat di-upgrade ke $40\text{G}/100\text{G}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan kabel serat lama (1990-an) vs serat modern rendah PMD.</li><li>Alur verifikasi teknis: Lakukan uji PMD lapangan sebelum meng-upgrade tautan ke $\ge 40\text{ Gbps}$; kemudian Evaluasi penggantian segmen paling buruk.</li><li>Titik kendali utama: sedangkan serat modern G.652D memiliki PMD $<0{,}1\text{ ps}/\sqrt{\text{km}}$ (PMD spun fiber).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel tua produksi awal sering memiliki koefisien PMD $0{,}5\text{–}2{,}0\text{ ps}/\sqrt{\text{km}}$ akibat non-circularity besar; sedangkan serat modern G.652D memiliki PMD $<0{,}1\text{ ps}/\sqrt{\text{km}}$ (PMD spun fiber).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji PMD lapangan sebelum meng-upgrade tautan ke $\ge 40\text{ Gbps}$; 2. Gunakan teknik kompensasi DSP pada transceiver koheren bila PMD tinggi; 3. Evaluasi penggantian segmen paling buruk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel lama memiliki $PMD = 1{,}0\text{ ps}/\sqrt{\text{km}}$ sepanjang $400\text{ km}$ ($DGD = 20\text{ ps}$). Apakah sistem NRZ 40G konvensional ($T_b = 25\text{ ps}$) tanpa DSP dapat berjalan? <em>Kunci singkat:</em> Tidak; DGD mencapai $80\%$ periode bit sehingga memicu outage acak parah. <em>Latihan:</em> Berapa batas jarak aman jika syarat $DGD \le 0{,}1 T_b$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak upgrade kecepatan pada kabel tua tanpa membahas equalizer optik mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Asal fisik PMD dari ketidakbulatan inti acak sepanjang serat</em> dengan penerapan di <em>Penjumlahan total seluruh sumber dispersi dalam satu tautan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh kabel single-mode lama otomatis mendukung kecepatan 100G sama baiknya dengan G.652D baru.</p>

  </details>

  <details>
  <summary><h3>C. Penjumlahan total seluruh sumber dispersi dalam satu tautan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan dispersi modal, kromatik, dan PMD secara kuadrat (RSS).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dispersi modal, kromatik, dan PMD secara kuadrat (RSS).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penjumlahan total seluruh sumber dispersi dalam satu tautan.</li><li>Alur verifikasi teknis: Hitung masing-masing kontribusi pelebaran dalam satuan sama (ps atau ns); kemudian Tarik akar untuk memperoleh $\sigma_{total}$.</li><li>Langkah penentuan akhir: Tarik akar untuk memperoleh $\sigma_{total}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena mekanisme pelebaran pulsa berbeda bersifat independen secara statistik, total pelebaran RMS dihitung secara akar jumlah kuadrat: $\sigma_{total} = \sqrt{\sigma_{modal}^2 + \sigma_{krom}^2 + \sigma_{PMD}^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung masing-masing kontribusi pelebaran dalam satuan sama (ps atau ns); 2. Kuadratkan dan jumlahkan seluruh kontribusi; 3. Tarik akar untuk memperoleh $\sigma_{total}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan SMF, tercatat $\sigma_{krom} = 24\text{ ps}$ dan $\sigma_{PMD} = 7\text{ ps}$. Hitung $\sigma_{total}$. <em>Kunci singkat:</em> $\sqrt{24^2 + 7^2} = \sqrt{625} = 25\text{ ps}$. <em>Latihan:</em> Komponen mana yang mendominasi anggaran dispersi tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kombinasi RSS standar tanpa membahas interaksi nonlinear SPM-CD.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perbedaan kabel serat lama (1990-an) vs serat modern rendah PMD</em> agar siap dipakai pada analisis <em>Dampak dispersi terhadap penalti daya (dispersion power penalty)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung secara aljabar seluruh nilai pelebaran sehingga menghasilkan estimasi terlalu pesimis.</p>

  </details>

  <details>
  <summary><h3>D. Dampak dispersi terhadap penalti daya (dispersion power penalty)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai berapa dB tambahan daya diperlukan untuk menutup pelebaran pulsa kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai berapa dB tambahan daya diperlukan untuk menutup pelebaran pulsa kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dampak dispersi terhadap penalti daya (dispersion power penalty).</li><li>Alur verifikasi teknis: Tentukan toleransi penalti dispersi maksimum pada anggaran daya (misal $1\text{ dB}$); kemudian Pastikan $|D| \cdot L$ di bawah batas toleransi.</li><li>Titik kendali utama: untuk mengembalikan BER sama, penerima membutuhkan daya lebih tinggi (biasanya dijaga $<1\text{–}2\text{ dB}$ penalti).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelebaran pulsa membagi energi simbol ke slot bit tetangga (ISI) sehingga menurunkan tinggi bukaan diagram mata (eye opening); untuk mengembalikan BER sama, penerima membutuhkan daya lebih tinggi (biasanya dijaga $<1\text{–}2\text{ dB}$ penalti).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan toleransi penalti dispersi maksimum pada anggaran daya (misal $1\text{ dB}$); 2. Periksa spesifikasi toleransi dispersi transceiver (satuan $\text{ps/nm}$); 3. Pastikan $|D| \cdot L$ di bawah batas toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul SFP+ 10G memiliki toleransi dispersi $800\text{ ps/nm}$ pada penalti $1\text{ dB}$. Berapa jarak maksimum di serat G.652 ($D = 17\text{ ps/(nm}\cdot\text{km)}$)? <em>Kunci singkat:</em> $800 / 17 \approx 47{,}1\text{ km}$. <em>Latihan:</em> Berapa batas jaraknya jika toleransi modul hanya $400\text{ ps/nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep batas dispersi transceiver tanpa menurunkan fungsi error BER.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penjumlahan total seluruh sumber dispersi dalam satu tautan</em> utuh, parameter di sini diteruskan ke <em>Pengantar chirp laser modulasi langsung dan pelebaran pulsa negatif</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dispersion penalty $1\text{–}2\text{ dB}$ saat menyusun link power budget batas ketat.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar chirp laser modulasi langsung dan pelebaran pulsa negatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana perubahan arus laser langsung menggeser panjang gelombang sesaat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana perubahan arus laser langsung menggeser panjang gelombang sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengantar chirp laser modulasi langsung dan pelebaran pulsa negatif.</li><li>Alur verifikasi teknis: Bedakan laser modulasi langsung (DML) vs modulasi eksternal (EML); kemudian Evaluasi interaksi chirp dengan tanda $D$.</li><li>Langkah penentuan akhir: Evaluasi interaksi chirp dengan tanda $D$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi langsung arus pada laser DFB mengubah rapat pembawa muatan dan indeks bias rongga, menghasilkan pergeseran frekuensi sesaat (chirp) yang memperlebar spektrum efektif jauh melampaui linewidth statis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan laser modulasi langsung (DML) vs modulasi eksternal (EML); 2. Gunakan EML untuk tautan $>10\text{–}40\text{ km}$ agar bebas chirp; 3. Evaluasi interaksi chirp dengan tanda $D$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa tautan 10G jarak $80\text{ km}$ (ER/ZR) selalu memakai modulator eksternal EML dibanding DML? <em>Kunci singkat:</em> Karena DML memiliki chirp besar yang berinteraksi dengan dispersi kromatik sehingga pulsa cepat melebar. <em>Latihan:</em> Apa keuntungan utama DML pada jarak pendek ($<10\text{ km}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan chirp laser tanpa membahas persamaan laju laser (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Dampak dispersi terhadap penalti daya (dispersion power penalty)</em> dan mendasari keputusan pada <em>Prinsip Dispersion-Compensating Fiber (DCF) berdispersi negatif besar</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka linewidth statis laser (MHz) untuk menghitung dispersi saat laser dimodulasi langsung kecepatan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kompensasi Dispersi (DCF, FBG, dan DSP Koheren)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompensasi Dispersi (DCF, FBG, dan DSP Koheren) melalui rangkaian materi: Prinsip Dispersion-Compensating Fiber (DCF) berdispersi negatif besar, Chirped Fiber Bragg Grating (CFBG) untuk kompensasi kompak, Serat Dispersion-Shifted (DSF) dan Non-Zero DSF (NZ-DSF), Kompensasi dispersi elektronik melalui DSP pada penerima koheren, Pra-kompensasi di pemancar dan optimalisasi peta dispersi.</p>

  <details>
  <summary><h3>A. Prinsip Dispersion-Compensating Fiber (DCF) berdispersi negatif besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung panjang DCF yang tepat untuk meniadakan dispersi positif serat G.652.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang DCF yang tepat untuk meniadakan dispersi positif serat G.652.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip Dispersion-Compensating Fiber (DCF) berdispersi negatif besar.</li><li>Alur verifikasi teknis: Hitung total dispersi kumulatif jalur $D_1 L_1$; kemudian Masukkan rugi sisip DCF ke dalam anggaran daya.</li><li>Langkah penentuan akhir: Masukkan rugi sisip DCF ke dalam anggaran daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DCF memiliki dispersi negatif besar ($D_{DCF} \approx -80\text{ hingga }-100\text{ ps/(nm}\cdot\text{km)}$) sehingga panjang pendeknya membatalkan dispersi positif panjang serat transmisi: $D_1 L_1 + D_{DCF} L_{DCF} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total dispersi kumulatif jalur $D_1 L_1$; 2. Bagi dengan $|D_{DCF}|$ untuk memperoleh panjang DCF; 3. Masukkan rugi sisip DCF ke dalam anggaran daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan G.652 sepanjang $80\text{ km}$ ($D_1 = +17$) dikompensasi memakai DCF ($D_{DCF} = -80$). Hitung panjang DCF. <em>Kunci singkat:</em> $L_{DCF} = (17 \times 80) / 80 = 17\text{ km}$. <em>Latihan:</em> Berapa tambahan rugi daya bila atenuasi DCF $0{,}5\text{ dB/km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kompensasi dispersi pasif serat tanpa membahas penguat EDFA kompensator (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengantar chirp laser modulasi langsung dan pelebaran pulsa negatif</em>, uraian ini membuka jalan menuju <em>Chirped Fiber Bragg Grating (CFBG) untuk kompensasi kompak</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan rugi sisip DCF ($6\text{–}10\text{ dB}$) ke perhitungan anggaran daya.</p>

  </details>

  <details>
  <summary><h3>B. Chirped Fiber Bragg Grating (CFBG) untuk kompensasi kompak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana kisi Bragg berperiode berubah memantulkan warna berbeda di posisi berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana kisi Bragg berperiode berubah memantulkan warna berbeda di posisi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Chirped Fiber Bragg Grating (CFBG) untuk kompensasi kompak.</li><li>Alur verifikasi teknis: Tentukan pita panjang gelombang kanal target; kemudian Gunakan sirkulator optik untuk memisahkan sinyal pantulan.</li><li>Langkah penentuan akhir: Gunakan sirkulator optik untuk memisahkan sinyal pantulan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada CFBG, periode kisi berubah sepanjang serat sehingga panjang gelombang lambat menempuh jarak lebih pendek dibanding yang cepat, menghasilkan kompensasi dispersi besar dalam modul seukuran kotak kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan pita panjang gelombang kanal target; 2. Pastikan nilai dispersi terkompensasi cocok dengan jalur; 3. Gunakan sirkulator optik untuk memisahkan sinyal pantulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah modul CFBG memberi kompensasi $-1.360\text{ ps/nm}$, berapa kilometer serat G.652 ($D = +17$) yang dapat dinetralkan penuh? <em>Kunci singkat:</em> $1.360 / 17 = 80\text{ km}$. <em>Latihan:</em> Sebutkan $1$ keunggulan CFBG dibanding gulungan DCF sepanjang $17\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip kompensator CFBG tanpa membahas fabrikasi topeng fase laser UV.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip Dispersion-Compensating Fiber (DCF) berdispersi negatif besar</em> dengan penerapan di <em>Serat Dispersion-Shifted (DSF) dan Non-Zero DSF (NZ-DSF)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang CFBG tanpa sirkulator optik rendah rugi sehingga daya sinyal banyak terbuang.</p>

  </details>

  <details>
  <summary><h3>C. Serat Dispersion-Shifted (DSF) dan Non-Zero DSF (NZ-DSF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa sedikit dispersi sengaja dipertahankan untuk mencegah FWM pada WDM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa sedikit dispersi sengaja dipertahankan untuk mencegah FWM pada WDM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat Dispersion-Shifted (DSF) dan Non-Zero DSF (NZ-DSF).</li><li>Alur verifikasi teknis: Periksa apakah sistem memakai satu kanal atau banyak kanal WDM; kemudian Evaluasi kecocokan terhadap standar G.652D/G.655.</li><li>Titik kendali utama: NZ-DSF (G.655) menjaga dispersi kecil ($2\text{–}6\text{ ps/(nm}\cdot\text{km)}$) agar bebas FWM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DSF (G.653) menggeser titik dispersi nol ke $1.550\text{ nm}$, namun dispersi nol memicu pencampuran empat gelombang (FWM) parah pada WDM; NZ-DSF (G.655) menjaga dispersi kecil ($2\text{–}6\text{ ps/(nm}\cdot\text{km)}$) agar bebas FWM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah sistem memakai satu kanal atau banyak kanal WDM; 2. Pilih NZ-DSF untuk menekan FWM sambil menjaga dispersi moderat; 3. Evaluasi kecocokan terhadap standar G.652D/G.655.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak $100\text{ km}$ di $1.550\text{ nm}$, bandingkan dispersi kumulatif G.652 ($D = 17$) terhadap NZ-DSF ($D = 4$). <em>Kunci singkat:</em> G.652 $= 1.700\text{ ps/nm}$; NZ-DSF $= 400\text{ ps/nm}$ ($76{,}5\%$ lebih kecil). <em>Latihan:</em> Mengapa DSF ($D = 0$) tidak disukai untuk jaringan DWDM modern?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pilihan jenis serat komersial tanpa menurunkan persamaan FWM nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Chirped Fiber Bragg Grating (CFBG) untuk kompensasi kompak</em> agar siap dipakai pada analisis <em>Kompensasi dispersi elektronik melalui DSP pada penerima koheren</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai serat G.653 (DSF) untuk jaringan DWDM rapat pita C-band sehingga crosstalk FWM merusak sinyal.</p>

  </details>

  <details>
  <summary><h3>D. Kompensasi dispersi elektronik melalui DSP pada penerima koheren</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana filter digital menggantikan gulungan DCF fisik pada 100G–400G.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana filter digital menggantikan gulungan DCF fisik pada 100G–400G.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kompensasi dispersi elektronik melalui DSP pada penerima koheren.</li><li>Alur verifikasi teknis: Baca batas kompensasi dispersi digital (satuan $\text{ps/nm}$) transceiver koheren; kemudian Eliminasi DCF fisik untuk memangkas rugi dan nonlinearitas.</li><li>Langkah penentuan akhir: Eliminasi DCF fisik untuk memangkas rugi dan nonlinearitas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penerima koheren menangkap amplitudo sekaligus fase optik, memungkinkan prosesor sinyal digital (DSP) membalikkan fungsi transfer dispersi kromatik $H^{-1}(\omega) = e^{-j \beta_2 L \omega^2 / 2}$ secara fleksibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca batas kompensasi dispersi digital (satuan $\text{ps/nm}$) transceiver koheren; 2. Hitung dispersi total jalur $|D| \cdot L$; 3. Eliminasi DCF fisik untuk memangkas rugi dan nonlinearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transceiver koheren mampu mengkompensasi dispersi hingga $40.000\text{ ps/nm}$. Berapa jarak maksimum serat G.652 ($D = 17$) tanpa DCF fisik? <em>Kunci singkat:</em> $40.000 / 17 \approx 2.353\text{ km}$. <em>Latihan:</em> Mengapa penghapusan DCF juga menghemat jumlah penguat optik di jalur?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep kompensasi DSP tanpa membahas arsitektur FPGA filter FIR.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Serat Dispersion-Shifted (DSF) dan Non-Zero DSF (NZ-DSF)</em> utuh, parameter di sini diteruskan ke <em>Pra-kompensasi di pemancar dan optimalisasi peta dispersi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memasang DCF tua pada tautan koheren 100G sehingga justru menambah rugi sisip tak perlu.</p>

  </details>

  <details>
  <summary><h3>E. Pra-kompensasi di pemancar dan optimalisasi peta dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai pembagian kompensasi di awal, tengah, dan akhir tautan panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pembagian kompensasi di awal, tengah, dan akhir tautan panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pra-kompensasi di pemancar dan optimalisasi peta dispersi.</li><li>Alur verifikasi teknis: Tentukan total panjang span dan jumlah penguat; kemudian Uji kestabilan BER terhadap variasi daya masuk.</li><li>Langkah penentuan akhir: Uji kestabilan BER terhadap variasi daya masuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem jarak jauh dengan penguat berulang, menyebarkan modul kompensasi secara periodik (dispersion map) menjaga daya puncak tetap rendah sehingga menekan interaksi nonlinear SPM dan XPM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan total panjang span dan jumlah penguat; 2. Sisakan sedikit residual dispersi di akhir jalur; 3. Uji kestabilan BER terhadap variasi daya masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur $400\text{ km}$ terdiri atas $4$ span @ $100\text{ km}$ ($D = 17$). Bila tiap span dikompensasi $90\%$, berapa residual dispersi kumulatif di ujung penerima? <em>Kunci singkat:</em> $10\% \times 4 \times 1.700 = 680\text{ ps/nm}$. <em>Latihan:</em> Berapa total dispersi jika tanpa kompensasi sama sekali?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip peta dispersi makro tanpa membahas optimasi simulasi split-step.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kompensasi dispersi elektronik melalui DSP pada penerima koheren</em> dan mendasari keputusan pada <em>Penyusunan link power budget lengkap dari pemancar ke penerima</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan kompensasi tepat $100\%$ di setiap span sehingga penumpukan FWM meningkat tajam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Anggaran Daya Optik (Link Power Budget) dan Rise-Time Budget</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Anggaran Daya Optik (Link Power Budget) dan Rise-Time Budget melalui rangkaian materi: Penyusunan link power budget lengkap dari pemancar ke penerima, Menghindari saturasi penerima (receiver overload), Penyusunan anggaran waktu naik (rise-time budget) sistem digital, Anggaran daya jaringan pasif FTTH GPON/XGS-PON dengan splitter, Penentuan panjang jarak maksimum tautan gabungan daya dan dispersi.</p>

  <details>
  <summary><h3>A. Penyusunan link power budget lengkap dari pemancar ke penerima</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan margin daya aman untuk menjamin komunikasi stabil sepanjang umur kabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan margin daya aman untuk menjamin komunikasi stabil sepanjang umur kabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyusunan link power budget lengkap dari pemancar ke penerima.</li><li>Alur verifikasi teknis: Catat $P_{Tx}$ minimum dan sensitivitas $P_{Rx}$ maksimum dari datasheet; kemudian Verifikasi sisa margin minimal $3\text{ dB}$.</li><li>Langkah penentuan akhir: Verifikasi sisa margin minimal $3\text{ dB}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran daya menghitung selisih $P_{Tx} - P_{Rx} \ge \alpha L + N_c \alpha_c + N_s \alpha_s + M_s$, di mana $M_s$ adalah margin cadangan sistem ($3\text{–}6\text{ dB}$) untuk penuaan, perbaikan sambungan baru, dan variasi suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat $P_{Tx}$ minimum dan sensitivitas $P_{Rx}$ maksimum dari datasheet; 2. Jumlahkan seluruh rugi serat, konektor, splice, splitter, dan penalti dispersi; 3. Verifikasi sisa margin minimal $3\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan $50\text{ km}$ ($0{,}22\text{ dB/km}$), $4$ konektor ($0{,}5\text{ dB}$), $10$ splice ($0{,}1\text{ dB}$), margin $3\text{ dB}$. Hitung total rugi wajib. <em>Kunci singkat:</em> $11{,}0 + 2{,}0 + 1{,}0 + 3{,}0 = 17{,}0\text{ dB}$. <em>Latihan:</em> Jika $P_{Tx} = 0\text{ dBm}$, berapa minimum sensitivitas penerima $P_{Rx}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas budget daya pasif tanpa membahas penguatan OSNR EDFA (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pra-kompensasi di pemancar dan optimalisasi peta dispersi</em>, uraian ini membuka jalan menuju <em>Menghindari saturasi penerima (receiver overload)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyisakan margin $3\text{ dB}$ sehingga tautan langsung putus begitu ada satu splice perbaikan baru.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari saturasi penerima (receiver overload)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan daya terima tidak terlalu kuat ketika jarak kabel sangat pendek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan daya terima tidak terlalu kuat ketika jarak kabel sangat pendek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Menghindari saturasi penerima (receiver overload).</li><li>Alur verifikasi teknis: Bandingkan $P_{Tx}$ maksimum terhadap batas overload $P_{sat}$ penerima; kemudian Verifikasi daya aktual menggunakan optical power meter.</li><li>Langkah penentuan akhir: Verifikasi daya aktual menggunakan optical power meter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modul optik jarak jauh (LR/ER/ZR) berdaya pancar tinggi dapat merusak atau menjenuhkan fotodioda jika dihubungkan langsung ke patch cord pendek tanpa atenuator optik tetap (VOA/pad).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $P_{Tx}$ maksimum terhadap batas overload $P_{sat}$ penerima; 2. Jika $P_{Tx} - \text{rugi} > P_{sat}$, pasang atenuator optik tetap; 3. Verifikasi daya aktual menggunakan optical power meter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transceiver ZR ($P_{Tx} = +4\text{ dBm}$, overload $-7\text{ dBm}$) diuji memakai kabel pendek $2\text{ m}$ (rugi $0{,}5\text{ dB}$). Berapa dB atenuator minimum yang wajib dipasang? <em>Kunci singkat:</em> Daya tiba $+3{,}5\text{ dBm}$; perlu atenuasi $>10{,}5\text{ dB}$ (pasang atenuator $15\text{ dB}$ agar aman). <em>Latihan:</em> Apa gejala penerima bila mengalami saturasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas proteksi batas atas penerima tanpa membahas konstruksi fisik atenuator.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penyusunan link power budget lengkap dari pemancar ke penerima</em> dengan penerapan di <em>Penyusunan anggaran waktu naik (rise-time budget) sistem digital</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan langsung port SFP+ ER/ZR dengan patch cord $1\text{ m}$ saat uji meja laboratorium.</p>

  </details>

  <details>
  <summary><h3>C. Penyusunan anggaran waktu naik (rise-time budget) sistem digital</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi batas kecepatan sistem dari gabungan waktu naik pemancar, serat, dan penerima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas kecepatan sistem dari gabungan waktu naik pemancar, serat, dan penerima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyusunan anggaran waktu naik (rise-time budget) sistem digital.</li><li>Alur verifikasi teknis: Catat $t_{Tx}$ dan $t_{Rx}$ dari spesifikasi perangkat; kemudian Bandingkan $t_{sys}$ terhadap batas $0{,}7 T_b$ (NRZ) atau $0{,}35 T_b$ (RZ).</li><li>Titik kendali utama: untuk sinyal NRZ, aturan praktis menuntut $t_{sys} \le 0{,}7 / B$ (70% periode bit).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu naik sistem dihitung secara RSS: $t_{sys} = \sqrt{t_{Tx}^2 + t_{modal}^2 + t_{krom}^2 + t_{Rx}^2}$; untuk sinyal NRZ, aturan praktis menuntut $t_{sys} \le 0{,}7 / B$ (70% periode bit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat $t_{Tx}$ dan $t_{Rx}$ dari spesifikasi perangkat; 2. Hitung $t_{modal}$ dan $t_{krom}$ sepanjang $L$; 3. Bandingkan $t_{sys}$ terhadap batas $0{,}7 T_b$ (NRZ) atau $0{,}35 T_b$ (RZ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem NRZ $1\text{ Gbps}$ ($T_b = 1.000\text{ ps}$, batas $700\text{ ps}$) memiliki $t_{Tx} = 200\text{ ps}$, $t_{Rx} = 250\text{ ps}$, $t_{krom} = 150\text{ ps}$, $t_{modal} = 0$. Hitung $t_{sys}$. <em>Kunci singkat:</em> $\sqrt{200^2 + 250^2 + 150^2} = \sqrt{125.000} \approx 354\text{ ps} \le 700\text{ ps}$ (lulus!). <em>Latihan:</em> Berapa $t_{sys}$ jika $t_{modal} = 500\text{ ps}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anggaran waktu naik klasik NRZ tanpa membahas equalizer PAM4.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Menghindari saturasi penerima (receiver overload)</em> agar siap dipakai pada analisis <em>Anggaran daya jaringan pasif FTTH GPON/XGS-PON dengan splitter</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kelayakan sistem hanya dari anggaran daya tanpa memeriksa apakah rise-time memenuhi target laju bit.</p>

  </details>

  <details>
  <summary><h3>D. Anggaran daya jaringan pasif FTTH GPON/XGS-PON dengan splitter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung total rugi pada arsitektur point-to-multipoint bersplitter $1:32$ atau $1:64$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total rugi pada arsitektur point-to-multipoint bersplitter $1:32$ atau $1:64$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Anggaran daya jaringan pasif FTTH GPON/XGS-PON dengan splitter.</li><li>Alur verifikasi teknis: Pilih kelas daya optik OLT/ONU (Class B+ $28\text{ dB}$ atau Class C+ $32\text{ dB}$); kemudian Sisakan margin minimal $2\text{–}3\text{ dB}$.</li><li>Langkah penentuan akhir: Sisakan margin minimal $2\text{–}3\text{ dB}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Splitter pasif mendominasi anggaran daya FTTH: $1:32$ memotong sekitar $17\text{ dB}$ (termasuk excess loss), sedangkan $1:64$ memotong sekitar $20{,}5\text{ dB}$, menyisakan sekitar $8\text{–}10\text{ dB}$ untuk kabel dan konektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih kelas daya optik OLT/ONU (Class B+ $28\text{ dB}$ atau Class C+ $32\text{ dB}$); 2. Kurangi rugi splitter, serat ($1{,}490/1{,}310\text{ nm}$), dan sambungan; 3. Sisakan margin minimal $2\text{–}3\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan GPON Class B+ (anggaran $28\text{ dB}$) memakai splitter $1:32$ ($17\text{ dB}$), $6$ konektor ($0{,}5\text{ dB}$), dan margin $3\text{ dB}$. Berapa sisa anggaran daya untuk kabel serat ($0{,}35\text{ dB/km}$ di $1.310\text{ nm}$)? <em>Kunci singkat:</em> Sisa $= 28 - 23 = 5\text{ dB}$; jarak maksimum $= 5 / 0{,}35 \approx 14{,}3\text{ km}$. <em>Latihan:</em> Berapa jarak maksimum jika naik ke Class C+ ($32\text{ dB}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anggaran daya fisik PON tanpa membahas protokol TDMA alokasi bandwidth.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penyusunan anggaran waktu naik (rise-time budget) sistem digital</em> utuh, parameter di sini diteruskan ke <em>Penentuan panjang jarak maksimum tautan gabungan daya dan dispersi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka atenuasi $1.550\text{ nm}$ ($0{,}2\text{ dB/km}$) untuk menghitung jalur upstream $1.310\text{ nm}$ ($0{,}35\text{ dB/km}$).</p>

  </details>

  <details>
  <summary><h3>E. Penentuan panjang jarak maksimum tautan gabungan daya dan dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memplot grafik jarak versus laju bit untuk melihat wilayah operasi aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memplot grafik jarak versus laju bit untuk melihat wilayah operasi aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan panjang jarak maksimum tautan gabungan daya dan dispersi.</li><li>Alur verifikasi teknis: Hitung $L_{att}$ dan $L_{disp}$ pada beberapa laju bit ($1, 10, 40, 100\text{ Gbps}$); kemudian Tentukan apakah dibutuhkan penguat optik atau kompensator dispersi.</li><li>Langkah penentuan akhir: Tentukan apakah dibutuhkan penguat optik atau kompensator dispersi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memplot kurva $L_{att}(B)$ dan $L_{disp}(B)$ pada satu sumbu log-log, titik potong keduanya menandai transisi dari sistem terbatas daya menuju sistem terbatas dispersi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $L_{att}$ dan $L_{disp}$ pada beberapa laju bit ($1, 10, 40, 100\text{ Gbps}$); 2. Ambil batas bawah kedua kurva; 3. Tentukan apakah dibutuhkan penguat optik atau kompensator dispersi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan tertentu $L_{att} = 80\text{ km}$ dan $L_{disp} = 40\text{ km}$. Jika penguat EDFA dipasang sehingga $L_{att}$ naik ke $160\text{ km}$, apakah jarak tautan ikut naik? <em>Kunci singkat:</em> Tidak; jarak tetap terkunci di $40\text{ km}$ sampai dispersinya dikompensasi. <em>Latihan:</em> Langkah apa yang harus dipasangkan bersama EDFA agar mencapai $160\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis kurva batas tautan dasar tanpa membahas simulasi transmisi koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Anggaran daya jaringan pasif FTTH GPON/XGS-PON dengan splitter</em> dan mendasari keputusan pada <em>Metode cut-back laboratorium sebagai standar acuan atenuasi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli penguat daya tinggi untuk memperpanjang jarak tautan yang sudah terbentur batas dispersi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pengukuran Atenuasi (Cut-Back, Insertion Loss, dan OTDR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran Atenuasi (Cut-Back, Insertion Loss, dan OTDR) melalui rangkaian materi: Metode cut-back laboratorium sebagai standar acuan atenuasi, Pengukuran insertion loss lapangan dengan Light Source & Power Meter (OLTS), Interpretasi kurva OTDR: slope, event rugi, event reflektif, dan gainer, Dead zone OTDR (event dan attenuation dead zone) dan launch fiber, Pengukuran Optical Return Loss (ORL) dan dampak pantulan ganda.</p>

  <details>
  <summary><h3>A. Metode cut-back laboratorium sebagai standar acuan atenuasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur koefisien redaman intrinsik serat tanpa terganggu rugi kopel masukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur koefisien redaman intrinsik serat tanpa terganggu rugi kopel masukan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Metode cut-back laboratorium sebagai standar acuan atenuasi.</li><li>Alur verifikasi teknis: Pasang serat panjang ke sumber stabil dan catat $P_2$; kemudian Hitung $\alpha = (10/(L_2 - L_1))\log_{10}(P_1/P_2)$.</li><li>Langkah penentuan akhir: Hitung $\alpha = (10/(L_2 - L_1))\log_{10}(P_1/P_2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode cut-back mengukur daya keluar dari serat panjang ($P_2$), lalu memotong serat di dekat sumber ($L_1 \approx 2\text{ m}$) untuk mengukur daya acuan ($P_1$) tanpa melepas penyambungan ke sumber cahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang serat panjang ke sumber stabil dan catat $P_2$; 2. Potong serat sekitar $2\text{ m}$ dari sumber (tanpa mengubah kopling!) lalu ukur $P_1$; 3. Hitung $\alpha = (10/(L_2 - L_1))\log_{10}(P_1/P_2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya panjang $L_2 = 10\text{ km}$ terukur $P_2 = -12{,}0\text{ dBm}$, dan pasca-potong ($2\text{ m}$) terukur $P_1 = -10{,}0\text{ dBm}$. Hitung $\alpha$. <em>Kunci singkat:</em> $\alpha = (10 - (-12) \text{? } (-10 - (-12))) / 10 = 2{,}0 / 10 = 0{,}20\text{ dB/km}$. <em>Latihan:</em> Mengapa metode cut-back merusak serat sehingga tidak dipakai di kabel terpasang lapangan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prosedur laboratorium destruktif tanpa membahas konfigurasi optik standar IEC 60793.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan panjang jarak maksimum tautan gabungan daya dan dispersi</em>, uraian ini membuka jalan menuju <em>Pengukuran insertion loss lapangan dengan Light Source & Power Meter (OLTS)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas lalu memasang kembali konektor ke sumber saat memotong sehingga nilai $P_1$ berubah tidak valid.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran insertion loss lapangan dengan Light Source & Power Meter (OLTS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur total rugi jalur terpasang secara akurat dan non-destruktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur total rugi jalur terpasang secara akurat dan non-destruktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran insertion loss lapangan dengan Light Source & Power Meter (OLTS).</li><li>Alur verifikasi teknis: Bersihkan seluruh ferrule konektor; kemudian Hubungkan jalur teruji dan catat rugi total pada $1.310$ dan $1.550\text{ nm}$.</li><li>Langkah penentuan akhir: Hubungkan jalur teruji dan catat rugi total pada $1.310$ dan $1.550\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OLTS (Optical Loss Test Set) membandingkan referensi patch cord (zeroing) dengan total daya melewati jalur kabel terpasang, memberikan angka rugi total paling akurat dibanding OTDR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan seluruh ferrule konektor; 2. Lakukan kalibrasi referensi nol dengan patch cord acuan; 3. Hubungkan jalur teruji dan catat rugi total pada $1.310$ dan $1.550\text{ nm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi nol, meter membaca $-3{,}0\text{ dBm}$. Saat dihubungkan ke jalur $10\text{ km}$, pembacaan menjadi $-7{,}5\text{ dBm}$. Berapa rugi sisip (insertion loss) jalur? <em>Kunci singkat:</em> $(-3{,}0) - (-7{,}5) = 4{,}5\text{ dB}$. <em>Latihan:</em> Bandingkan apakah $4{,}5\text{ dB}$ wajar jika terdiri atas $10\text{ km}$ ($0{,}22\text{ dB/km}$) plus $4$ konektor ($0{,}5\text{ dB}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengukuran daya dua ujung OLTS tanpa membahas sertifikasi Tier-2 OTDR.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Metode cut-back laboratorium sebagai standar acuan atenuasi</em> dengan penerapan di <em>Interpretasi kurva OTDR: slope, event rugi, event reflektif, dan gainer</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membersihkan ujung konektor referensi sehingga hasil rugi menjadi terlalu kecil atau bahkan bernilai negatif.</p>

  </details>

  <details>
  <summary><h3>C. Interpretasi kurva OTDR: slope, event rugi, event reflektif, dan gainer</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca grafik hamburan balik OTDR untuk memetakan kesehatan tiap kilometer kabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca grafik hamburan balik OTDR untuk memetakan kesehatan tiap kilometer kabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Interpretasi kurva OTDR: slope, event rugi, event reflektif, dan gainer.</li><li>Alur verifikasi teknis: Lakukan pengukuran dua arah (A-to-B dan B-to-A) untuk menghilangkan ilusi gainer; kemudian Pastikan lebar pulsa cukup pendek untuk memisahkan event berdekatan.</li><li>Titik kendali utama: penurunan anak tangga tanpa lonjakan menunjukkan splice.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan garis lurus menunjukkan atenuasi serat ($\text{dB/km}$); penurunan anak tangga tanpa lonjakan menunjukkan splice; lonjakan tajam menunjukkan konektor atau ujung patah; event gainer palsu terjadi akibat sambungan dua $MFD$ berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan pengukuran dua arah (A-to-B dan B-to-A) untuk menghilangkan ilusi gainer; 2. Rata-ratakan nilai rugi setiap splice dari kedua arah; 3. Pastikan lebar pulsa cukup pendek untuk memisahkan event berdekatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran OTDR di satu splice membaca $+0{,}15\text{ dB}$ (gainer) dari arah A ke B, dan $-0{,}25\text{ dB}$ dari arah B ke A. Berapa rugi sebenarnya splice tersebut? <em>Kunci singkat:</em> Rata-rata dari kedua arah: $(-0{,}15 + 0{,}25)/2 = 0{,}05\text{ dB}$ rugi sejati. <em>Latihan:</em> Mengapa event gainer bisa terjadi secara fisik pada hamburan balik Rayleigh?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembacaan jejak OTDR tanpa membahas desain sirkuit penerima APD OTDR.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengukuran insertion loss lapangan dengan Light Source & Power Meter (OLTS)</em> agar siap dipakai pada analisis <em>Dead zone OTDR (event dan attenuation dead zone) dan launch fiber</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas splice hanya dari satu arah sehingga menolak sambungan baik atau meloloskan sambungan buruk.</p>

  </details>

  <details>
  <summary><h3>D. Dead zone OTDR (event dan attenuation dead zone) dan launch fiber</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa OTDR memerlukan kabel peluncur (launch fiber) di awal dan akhir jalur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa OTDR memerlukan kabel peluncur (launch fiber) di awal dan akhir jalur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dead zone OTDR (event dan attenuation dead zone) dan launch fiber.</li><li>Alur verifikasi teknis: Pilih lebar pulsa pendek untuk meminimalkan dead zone pada jalur pendek; kemudian Verifikasi kedua konektor terluar terbaca jelas.</li><li>Titik kendali utama: launch fiber menggeser konektor awal keluar dari zona buta.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pantulan Fresnel kuat di konektor pertama menjenuhkan detektor OTDR sementara waktu sehingga menciptakan zona buta (dead zone) sepanjang beberapa meter hingga puluhan meter; launch fiber menggeser konektor awal keluar dari zona buta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih lebar pulsa pendek untuk meminimalkan dead zone pada jalur pendek; 2. Pasang launch fiber ($100\text{–}500\text{ m}$) di depan port OTDR dan receive fiber di ujung jauh; 3. Verifikasi kedua konektor terluar terbaca jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika lebar pulsa OTDR adalah $\tau = 100\text{ ns}$, hitung resolusi spasial minimum ($c\tau / (2n_g)$, $n_g = 1{,}468$). <em>Kunci singkat:</em> $(3 \times 10^8 \times 10^{-7}) / (2 \times 1{,}468) \approx 10{,}2\text{ m}$. <em>Latihan:</em> Berapa lebar pulsa yang harus dipilih bila ingin memisahkan dua konektor berjarak $2\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek dead zone praktis tanpa membahas DSP denoising OTDR.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Interpretasi kurva OTDR: slope, event rugi, event reflektif, dan gainer</em> utuh, parameter di sini diteruskan ke <em>Pengukuran Optical Return Loss (ORL) dan dampak pantulan ganda</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kabel gedung $100\text{ m}$ langsung ke OTDR tanpa launch fiber sehingga konektor awal tak terukur.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran Optical Return Loss (ORL) dan dampak pantulan ganda</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga tingkat pantulan balik total tetap aman bagi laser DFB berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga tingkat pantulan balik total tetap aman bagi laser DFB berkecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran Optical Return Loss (ORL) dan dampak pantulan ganda.</li><li>Alur verifikasi teknis: Pastikan semua konektor bersih dan dipoles UPC/APC sesuai standar; kemudian Targetkan $ORL \ge 35\text{–}50\text{ dB}$ untuk tautan sensitif.</li><li>Titik kendali utama: pantulan tinggi mengacaukan stabilitas laser dan memicu noise RIN.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ORL mengukur rasio daya yang dikirim terhadap seluruh daya yang terpantul kembali (baik Fresnel maupun hamburan Rayleigh); pantulan tinggi mengacaukan stabilitas laser dan memicu noise RIN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua konektor bersih dan dipoles UPC/APC sesuai standar; 2. Ukur ORL jalur pada $1.310$ dan $1.550\text{ nm}$; 3. Targetkan $ORL \ge 35\text{–}50\text{ dB}$ untuk tautan sensitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika daya kirim $+0\text{ dBm}$ ($1\text{ mW}$) dan daya pantul kembali $-40\text{ dBm}$ ($0{,}1\,\mu\text{W}$), berapa nilai ORL sistem? <em>Kunci singkat:</em> $0 - (-40) = 40\text{ dB}$. <em>Latihan:</em> Apakah satu konektor PC terbuka di ujung kabel akan menaikkan atau menurunkan nilai ORL?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ukuran pantulan balik total tanpa membahas perancangan isolator optik (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Dead zone OTDR (event dan attenuation dead zone) dan launch fiber</em> dan mendasari keputusan pada <em>Metode pergeseran fase (phase-shift method) untuk dispersi kromatik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ujung serat aktif terbuka tanpa tutup terminator sehingga pantulan Fresnel $4\%$ mengganggu jaringan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengukuran Dispersi Kromatik dan PMD di Lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran Dispersi Kromatik dan PMD di Lapangan melalui rangkaian materi: Metode pergeseran fase (phase-shift method) untuk dispersi kromatik, Metode pulsa waktu tempuh (time-of-flight) pada serat panjang, Pengukuran PMD dengan metode Jones Matrix Eigenanalysis (JME), Metode interferometri untuk pengujian PMD lapangan cepat, Pencatatan laporan sertifikasi tautan dan ambang lulus ITU-T.</p>

  <details>
  <summary><h3>A. Metode pergeseran fase (phase-shift method) untuk dispersi kromatik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami prinsip baku pengujian $D(\lambda)$ pada kabel terpasang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip baku pengujian $D(\lambda)$ pada kabel terpasang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Metode pergeseran fase (phase-shift method) untuk dispersi kromatik.</li><li>Alur verifikasi teknis: Pindai panjang gelombang laser tunable melewati pita C/L; kemudian Turunkan kurva $\tau(\lambda)$ untuk memperoleh $D(\lambda)$.</li><li>Titik kendali utama: beda fase sinyal RF di ujung penerima langsung memberikan perubahan waktu tunda grup $\tau(\lambda)$ sehingga $D(\lambda) = (1/L)(d\tau/d\lambda)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal optik dimodulasi RF pada beberapa panjang gelombang terkalibrasi; beda fase sinyal RF di ujung penerima langsung memberikan perubahan waktu tunda grup $\tau(\lambda)$ sehingga $D(\lambda) = (1/L)(d\tau/d\lambda)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai panjang gelombang laser tunable melewati pita C/L; 2. Rekam beda fase RF $\Delta\phi$ untuk menghitung $\Delta\tau = \Delta\phi / (2\pi f_m)$; 3. Turunkan kurva $\tau(\lambda)$ untuk memperoleh $D(\lambda)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulasi RF $f_m = 1{,}0\text{ GHz}$ mengalami beda fase $\Delta\phi = 36^\circ$ ($0{,}1$ siklus) saat $\lambda$ digeser $10\text{ nm}$ sepanjang $50\text{ km}$. Hitung $D$. <em>Kunci singkat:</em> $\Delta\tau = 0{,}1 / 10^9 = 100\text{ ps}$; $D = 100 / (10 \times 50) = 0{,}20\text{ ps/(nm}\cdot\text{km)}$. <em>Latihan:</em> Hitung $\Delta\phi$ jika $D = 17\text{ ps/(nm}\cdot\text{km)}$ pada jarak sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metode phase-shift CD tanpa membahas kalibrasi laser interferometer laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran Optical Return Loss (ORL) dan dampak pantulan ganda</em>, uraian ini membuka jalan menuju <em>Metode pulsa waktu tempuh (time-of-flight) pada serat panjang</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai frekuensi modulasi RF terlalu tinggi pada serat panjang sehingga terjadi ambiguitas lipatan fase $>360^\circ$.</p>

  </details>

  <details>
  <summary><h3>B. Metode pulsa waktu tempuh (time-of-flight) pada serat panjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kesederhanaan metode pulsa dengan ketelitian metode phase-shift.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kesederhanaan metode pulsa dengan ketelitian metode phase-shift.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Metode pulsa waktu tempuh (time-of-flight) pada serat panjang.</li><li>Alur verifikasi teknis: Kirim pulsa optik berjarak spektral jelas; kemudian Bagi $\Delta t / (L \cdot \Delta\lambda)$ untuk mendapatkan nilai $D$ rata-rata.</li><li>Titik kendali utama: cocok untuk serat sangat panjang dengan dispersi total besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa sangat pendek pada beberapa panjang gelombang berbeda dikirim serentak dan diukur selisih waktu tibanya di osiloskop cepat; cocok untuk serat sangat panjang dengan dispersi total besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirim pulsa optik berjarak spektral jelas; 2. Ukur jeda waktu tiba $\Delta t$ antar-pulsa; 3. Bagi $\Delta t / (L \cdot \Delta\lambda)$ untuk mendapatkan nilai $D$ rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pulsa berjarak $\Delta\lambda = 20\text{ nm}$ tiba berselisih $\Delta t = 3{,}4\text{ ns}$ setelah $L = 10\text{ km}$. Hitung dispersi rata-rata $D$. <em>Kunci singkat:</em> $D = 3.400\text{ ps} / (10 \times 20) = 17{,}0\text{ ps/(nm}\cdot\text{km)}$. <em>Latihan:</em> Mengapa metode ini kurang akurat untuk serat pendek $<1\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengukuran pulsa CD dasar tanpa membahas penguncian mode laser femtosecond.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Metode pergeseran fase (phase-shift method) untuk dispersi kromatik</em> dengan penerapan di <em>Pengukuran PMD dengan metode Jones Matrix Eigenanalysis (JME)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pelebaran pulsa oleh detektor saat menghitung selisih puncak waktu tiba.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran PMD dengan metode Jones Matrix Eigenanalysis (JME)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana respon polarisasi terhadap frekuensi mengungkap nilai DGD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana respon polarisasi terhadap frekuensi mengungkap nilai DGD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran PMD dengan metode Jones Matrix Eigenanalysis (JME).</li><li>Alur verifikasi teknis: Suntikkan tiga keadaan polarisasi referensi berurutan; kemudian Hitung rata-rata DGD melintasi pita C-band.</li><li>Langkah penentuan akhir: Hitung rata-rata DGD melintasi pita C-band.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode JME mengukur matriks Jones serat pada beberapa pasangan frekuensi optik berdekatan untuk menghitung nilai eigen yang langsung menentukan besar DGD dan arah sumbu utama PSP (Principal States of Polarization).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Suntikkan tiga keadaan polarisasi referensi berurutan; 2. Ukur vektor polarisasi keluar di setiap langkah frekuensi; 3. Hitung rata-rata DGD melintasi pita C-band.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengukuran $200\text{ km}$, diperoleh rata-rata $DGD = 2{,}83\text{ ps}$. Hitung koefisien PMD kabel. <em>Kunci singkat:</em> $PMD = 2{,}83 / \sqrt{200} = 2{,}83 / 14{,}14 \approx 0{,}20\text{ ps}/\sqrt{\text{km}}$. <em>Latihan:</em> Berapa prediksi $DGD$ pada $800\text{ km}$ serat sejenis?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip JME secara ringkas tanpa menguraikan aljabar vektor Stokes penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Metode pulsa waktu tempuh (time-of-flight) pada serat panjang</em> agar siap dipakai pada analisis <em>Metode interferometri untuk pengujian PMD lapangan cepat</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur PMD hanya pada satu panjang gelombang tunggal sehingga menangkap fluktuasi sesaat bukan rata-rata.</p>

  </details>

  <details>
  <summary><h3>D. Metode interferometri untuk pengujian PMD lapangan cepat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur PMD kabel luar ruang yang terus bergetar dengan sumber pita lebar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur PMD kabel luar ruang yang terus bergetar dengan sumber pita lebar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Metode interferometri untuk pengujian PMD lapangan cepat.</li><li>Alur verifikasi teknis: Hubungkan sumber broadband ke ujung kabel; kemudian Hitung lebar amplop interferogram sebagai rata-rata DGD.</li><li>Langkah penentuan akhir: Hitung lebar amplop interferogram sebagai rata-rata DGD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran interferometri memakai sumber LED/ASE pita lebar dan interferometer Michelson sehingga jauh lebih kebal terhadap getaran mekanis angin atau lalu lintas dibanding JME.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan sumber broadband ke ujung kabel; 2. Pindai cermin interferometer di ujung penerima untuk mendapatkan pola interferogram; 3. Hitung lebar amplop interferogram sebagai rata-rata DGD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kabel udara yang bergoyang tertiup angin lebih cocok diuji PMD memakai metode interferometri dibanding JME? <em>Kunci singkat:</em> Karena interferometri memindai secara cepat dengan sumber pita lebar sehingga tidak rusak oleh perubahan polarisasi lambat akibat angin. <em>Latihan:</em> Berapa batas panjang kabel khas yang mampu diukur metode ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan operasional metode PMD tanpa membahas desain optik interferometer.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran PMD dengan metode Jones Matrix Eigenanalysis (JME)</em> utuh, parameter di sini diteruskan ke <em>Pencatatan laporan sertifikasi tautan dan ambang lulus ITU-T</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai PMD kabel terpasang selalu tetap sepanjang musim panas dan musim dingin.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan laporan sertifikasi tautan dan ambang lulus ITU-T</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun dokumen serah terima pengukuran atenuasi, CD, dan PMD yang rapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumen serah terima pengukuran atenuasi, CD, dan PMD yang rapi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencatatan laporan sertifikasi tautan dan ambang lulus ITU-T.</li><li>Alur verifikasi teknis: Verifikasi seluruh nilai terhadap batas kontrak ITU-T (misal $<0{,}22\text{ dB/km}$ di $1.550\text{ nm}$, $PMD < 0{,}2\text{ ps}/\sqrt{\text{km}}$); kemudian Tandai jelas setiap segmen yang mendekati ambang batas.</li><li>Langkah penentuan akhir: Tandai jelas setiap segmen yang mendekati ambang batas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan serah terima memuat data OTDR dua arah, insertion loss OLTS, ORL, CD, dan PMD lengkap dengan kalibrasi alat serta tanggal uji sebagai baseline perawatan jangka panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi seluruh nilai terhadap batas kontrak ITU-T (misal $<0{,}22\text{ dB/km}$ di $1.550\text{ nm}$, $PMD < 0{,}2\text{ ps}/\sqrt{\text{km}}$); 2. Lampirkan berkas mentah .sor OTDR; 3. Tandai jelas setiap segmen yang mendekati ambang batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $20$ segmen serat yang diuji, $19$ memiliki rugi $\le 0{,}22\text{ dB/km}$ dan $1$ segmen tercatat $0{,}35\text{ dB/km}$ di $1.550\text{ nm}$. Apakah proyek boleh diterima penuh? <em>Kunci singkat:</em> Belum; segmen anomali tersebut wajib diinspeksi ulang karena selisih $+0{,}13\text{ dB/km}$ mengindikasikan tekukan atau cacat. <em>Latihan:</em> Mengapa file mentah .sor wajib disimpan selain cetakan PDF?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dokumentasi penerimaan kabel tanpa membahas kontrak hukum SLA operator.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Metode interferometri untuk pengujian PMD lapangan cepat</em> dan mendasari keputusan pada <em>Studi kasus 1: Tautan metro 10G jarak $80\text{ km}$ tanpa penguat</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima jaringan serat baru hanya berdasarkan ping data hijau tanpa menguji atenuasi dan PMD aktual.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi Kasus Atenuasi dan Dispersi pada Jaringan Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Atenuasi dan Dispersi pada Jaringan Nyata melalui rangkaian materi: Studi kasus 1: Tautan metro 10G jarak $80\text{ km}$ tanpa penguat, Studi kasus 2: Upgrade tautan $10\text{G}$ ke $100\text{G}$ koheren, Studi kasus 3: Diagnosa rugi misterius pada tautan FTTH baru, Studi kasus 4: Pengaruh suhu ekstrem terhadap rugi kabel udara sepanjang $15\text{ km}$, Studi kasus 5: Membandingkan OM4 vs OS2 pada tautan data center $300\text{ m}$.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Tautan metro 10G jarak $80\text{ km}$ tanpa penguat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji apakah sistem 10G ER/ZR layak tanpa DCF atau penguat optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah sistem 10G ER/ZR layak tanpa DCF atau penguat optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 1: Tautan metro 10G jarak $80\text{ km}$ tanpa penguat.</li><li>Alur verifikasi teknis: Hitung total rugi serat, konektor, splice, dan margin $3\text{ dB}$; kemudian Periksa batas daya terima dan overload.</li><li>Titik kendali utama: transceiver ZR ($1.600\text{ ps/nm}$ toleransi) dapat menutup keduanya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $80\text{ km}$ serat G.652 ($D = 17$, $\alpha = 0{,}22\text{ dB/km}$), rugi serat mencapai $17{,}6\text{ dB}$ dan dispersi kumulatif $1.360\text{ ps/nm}$; transceiver ZR ($1.600\text{ ps/nm}$ toleransi) dapat menutup keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total rugi serat, konektor, splice, dan margin $3\text{ dB}$; 2. Bandingkan $|D| \cdot L$ terhadap batas dispersi modul; 3. Periksa batas daya terima dan overload.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung total anggaran rugi untuk $80\text{ km}$ ($0{,}22\text{ dB/km}$), $4$ konektor ($0{,}5\text{ dB}$), $16$ splice ($0{,}05\text{ dB}$), dan margin $3\text{ dB}$. <em>Kunci singkat:</em> $17{,}6 + 2{,}0 + 0{,}8 + 3{,}0 = 23{,}4\text{ dB}$ (cocok untuk modul kelas ZR beranggaran $24\text{–}28\text{ dB}$). <em>Latihan:</em> Apakah modul 10G ER (toleransi $800\text{ ps/nm}$) cukup untuk $80\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas studi kelayakan pasif 10G tanpa membahas desain amplifier jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pencatatan laporan sertifikasi tautan dan ambang lulus ITU-T</em>, uraian ini membuka jalan menuju <em>Studi kasus 2: Upgrade tautan $10\text{G}$ ke $100\text{G}$ koheren</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih modul 10G LR ($10\text{ km}$) untuk $80\text{ km}$ atau melupakan batas dispersi pada 10G.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Upgrade tautan $10\text{G}$ ke $100\text{G}$ koheren</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kesiapan serat lama ketika laju bit melonjak sepuluh kali lipat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kesiapan serat lama ketika laju bit melonjak sepuluh kali lipat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 2: Upgrade tautan $10\text{G}$ ke $100\text{G}$ koheren.</li><li>Alur verifikasi teknis: Hitung baud rate baru dari modulasi DP-QPSK ($4$ bit per simbol); kemudian Periksa kecukupan OSNR di ujung penerima.</li><li>Langkah penentuan akhir: Periksa kecukupan OSNR di ujung penerima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transisi dari NRZ 10G ke DP-QPSK 100G menurunkan laju simbol (baud rate) dan memanfaatkan DSP koheren sehingga justru jauh lebih kebal terhadap dispersi kromatik dan PMD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung baud rate baru dari modulasi DP-QPSK ($4$ bit per simbol); 2. Evaluasi kemampuan kompensasi CD/PMD DSP; 3. Periksa kecukupan OSNR di ujung penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulasi DP-QPSK mengkodekan $4$ bit per simbol. Berapa baud rate yang diperlukan untuk membawa $100\text{ Gbps}$? <em>Kunci singkat:</em> $100 / 4 = 25\text{ Gbaud}$ (sebelum tambahan overhead FEC). <em>Latihan:</em> Bandingkan periode simbol $25\text{ Gbaud}$ ($40\text{ ps}$) terhadap NRZ 100G murni ($10\text{ ps}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak dispersi saat upgrade 100G tanpa membahas koreksi error FEC.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Studi kasus 1: Tautan metro 10G jarak $80\text{ km}$ tanpa penguat</em> dengan penerapan di <em>Studi kasus 3: Diagnosa rugi misterius pada tautan FTTH baru</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira upgrade ke 100G koheren wajib memasang ulang gulungan DCF fisik di setiap simpul.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Diagnosa rugi misterius pada tautan FTTH baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memecahkan kasus penurunan daya terima mendadak menggunakan data OTDR dual-wavelength.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan kasus penurunan daya terima mendadak menggunakan data OTDR dual-wavelength.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 3: Diagnosa rugi misterius pada tautan FTTH baru.</li><li>Alur verifikasi teknis: Bandingkan hasil rugi $1.310$ dan $1.550\text{ nm}$; kemudian Ulangi tes pasca-perapian gulungan untuk memastikan kembali normal.</li><li>Langkah penentuan akhir: Ulangi tes pasca-perapian gulungan untuk memastikan kembali normal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak OTDR memperlihatkan lonjakan rugi tajam tepat di kotak ODP hanya pada panjang gelombang $1.550/1.625\text{ nm}$, mengarah ke kabel drop G.652 yang terjepit terlalu rapat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan hasil rugi $1.310$ dan $1.550\text{ nm}$; 2. Isolasi jarak fisik kotak sambungan bermasalah; 3. Ulangi tes pasca-perapian gulungan untuk memastikan kembali normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah gulungan kabel dirapikan, rugi di $1.550\text{ nm}$ turun dari $2{,}5\text{ dB}$ menjadi $0{,}1\text{ dB}$. Berapa persen kenaikan daya terima di rumah pelanggan? <em>Kunci singkat:</em> Kenaikan $+2{,}4\text{ dB}$ setara faktor $10^{0{,}24} \approx 1{,}74$ kali lipat daya lebih besar ($+74\%$). <em>Latihan:</em> Mengapa pemeriksaan di $1.625\text{ nm}$ lebih cepat mengungkap potensi tekuk masa depan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosa lapangan FTTH tanpa membahas konfigurasi OLT software.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Studi kasus 2: Upgrade tautan $10\text{G}$ ke $100\text{G}$ koheren</em> agar siap dipakai pada analisis <em>Studi kasus 4: Pengaruh suhu ekstrem terhadap rugi kabel udara sepanjang $15\text{ km}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti ONT pelanggan saat masalah sebenarnya adalah macrobend di kotak distribusi tiang.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Pengaruh suhu ekstrem terhadap rugi kabel udara sepanjang $15\text{ km}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi fluktuasi harian redaman kabel yang terpapar sinar matahari dan hujan dingin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi fluktuasi harian redaman kabel yang terpapar sinar matahari dan hujan dingin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 4: Pengaruh suhu ekstrem terhadap rugi kabel udara sepanjang $15\text{ km}$.</li><li>Alur verifikasi teknis: Catat selisih daya terima siang vs malam selama satu minggu; kemudian Periksa kekencangan klem gantung tiang.</li><li>Titik kendali utama: tanpa desain excess fiber length memadai, tegangan tarik musiman dapat menambah rugi mikro $0{,}02\text{–}0{,}05\text{ dB/km}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel udara (ADSS) mengalami pemuaian siang dan penyusutan malam; tanpa desain excess fiber length memadai, tegangan tarik musiman dapat menambah rugi mikro $0{,}02\text{–}0{,}05\text{ dB/km}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat selisih daya terima siang vs malam selama satu minggu; 2. Bandingkan dengan spesifikasi margin suhu kabel; 3. Periksa kekencangan klem gantung tiang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tautan udara $15\text{ km}$, perubahan suhu menaikkan atenuasi sebesar $0{,}04\text{ dB/km}$. Berapa tambahan rugi total tautan saat puncak malam dingin? <em>Kunci singkat:</em> $15 \times 0{,}04 = 0{,}60\text{ dB}$. <em>Latihan:</em> Mengapa anggaran margin $3\text{ dB}$ sangat penting bagi kabel udara?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek termal tautan udara tanpa membahas analisis lenturan tiang mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Studi kasus 3: Diagnosa rugi misterius pada tautan FTTH baru</em> utuh, parameter di sini diteruskan ke <em>Studi kasus 5: Membandingkan OM4 vs OS2 pada tautan data center $300\text{ m}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur ambang alarm penerima terlalu mepet dengan daya normal siang hari.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Membandingkan OM4 vs OS2 pada tautan data center $300\text{ m}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi keseimbangan biaya, dispersi modal, dan kemudahan migrasi 10G–400G.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keseimbangan biaya, dispersi modal, dan kemudahan migrasi 10G–400G.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 5: Membandingkan OM4 vs OS2 pada tautan data center $300\text{ m}$.</li><li>Alur verifikasi teknis: Bandingkan rugi total kedua opsi pada jarak $300\text{ m}$; kemudian Pertimbangkan total biaya (kabel + transceiver).</li><li>Titik kendali utama: single-mode OS2 menawarkan ketiadaan dispersi modal untuk peningkatan jangka panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jarak $300\text{ m}$, dispersi modal membatasi OM4 saat menuju kecepatan sangat tinggi ($>100\text{G}$); single-mode OS2 menawarkan ketiadaan dispersi modal untuk peningkatan jangka panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan rugi total kedua opsi pada jarak $300\text{ m}$; 2. Evaluasi batas dispersi modal OM4 vs dispersi kromatik OS2; 3. Pertimbangkan total biaya (kabel + transceiver).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rugi serat murni untuk jarak $300\text{ m}$ ($0{,}3\text{ km}$) pada OM4 ($850\text{ nm}$, $3{,}0\text{ dB/km}$) dibanding OS2 ($1.310\text{ nm}$, $0{,}35\text{ dB/km}$). <em>Kunci singkat:</em> OM4 $= 0{,}90\text{ dB}$; OS2 $= 0{,}105\text{ dB}$. <em>Latihan:</em> Komponen biaya mana yang justru sering membuat OM4 masih dipilih di jarak pendek?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan aspek teknis-ekonomis dua media tanpa membahas arsitektur spine-leaf.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Studi kasus 4: Pengaruh suhu ekstrem terhadap rugi kabel udara sepanjang $15\text{ km}$</em> dan mendasari keputusan pada <em>Peta hubungan mekanisme atenuasi, dispersi, dan batas tautan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kabel multimode hanya berdasarkan harga kabel per meter tanpa menghitung batas migrasi kecepatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Rangkuman Atenuasi dan Dispersi serta Transisi ke Buku 21</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rangkuman Atenuasi dan Dispersi serta Transisi ke Buku 21 melalui rangkaian materi: Peta hubungan mekanisme atenuasi, dispersi, dan batas tautan, Lembar rumus inti atenuasi dan dispersi serat optik, Daftar periksa pencegahan rugi lapangan dan cacat instalasi, Kesalahan analisis umum dalam perancangan anggaran daya dan dispersi, Penutup Buku 20 dan jembatan menuju Komponen Fotonik (Buku 21).</p>

  <details>
  <summary><h3>A. Peta hubungan mekanisme atenuasi, dispersi, dan batas tautan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan seluruh faktor pembatas jarak dan laju bit pada satu kerangka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh faktor pembatas jarak dan laju bit pada satu kerangka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta hubungan mekanisme atenuasi, dispersi, dan batas tautan.</li><li>Alur verifikasi teknis: Mulai dari spesifikasi panjang dan laju bit target; kemudian Pilih komponen aktif penguat atau kompensator bila batas terlewati.</li><li>Titik kendali utama: dispersi modal, kromatik, dan PMD menentukan batas kecepatan ($L_{disp}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rayleigh, UV, IR, $\text{OH}^-$, dan tekukan menentukan batas daya ($L_{att}$); dispersi modal, kromatik, dan PMD menentukan batas kecepatan ($L_{disp}$); keduanya menentukan arsitektur penguat dan kompensator di Buku 21.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari spesifikasi panjang dan laju bit target; 2. Lakukan link power budget dan rise-time/dispersion budget; 3. Pilih komponen aktif penguat atau kompensator bila batas terlewati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah tautan gagal mencapai target karena kedua batas ($L_{att}$ dan $L_{disp}$) terlampaui, dua perangkat aktif/pasif apa yang wajib ditambah? <em>Kunci singkat:</em> Penguat optik (misal EDFA) untuk mengatasi atenuasi dan kompensator dispersi (DCF/CFBG/DSP) untuk mengatasi dispersi. <em>Latihan:</em> Mengapa menguatkan sinyal saja tidak memperbaiki pulsa yang sudah bertumpuk ISI?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis seluruh cakupan teknis Bab 1–11 Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Studi kasus 5: Membandingkan OM4 vs OS2 pada tautan data center $300\text{ m}$</em>, uraian ini membuka jalan menuju <em>Lembar rumus inti atenuasi dan dispersi serat optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan anggaran daya tanpa memeriksa apakah dispersi kromatik masih aman.</p>

  </details>

  <details>
  <summary><h3>B. Lembar rumus inti atenuasi dan dispersi serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum persamaan kunci sebagai referensi cepat perancang jaringan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum persamaan kunci sebagai referensi cepat perancang jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lembar rumus inti atenuasi dan dispersi serat optik.</li><li>Alur verifikasi teknis: Cek satuan ($\text{dB/km}$, $\text{ps/(nm}\cdot\text{km)}$, $\text{ps}/\sqrt{\text{km}}$); kemudian Verifikasi tanda logaritmik dB.</li><li>Langkah penentuan akhir: Verifikasi tanda logaritmik dB.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus inti mencakup $\alpha_{dB} = (10/L)\log_{10}(P_0/P)$, $\alpha_R \propto \lambda^{-4}$, $\Delta T_{SI}/L \approx n_1\Delta/c$, $\Delta T_{GI}/L \approx n_1\Delta^2/(8c)$, $\Delta T_{CD} = |D|\Delta\lambda L$, dan $DGD = PMD\sqrt{L}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek satuan ($\text{dB/km}$, $\text{ps/(nm}\cdot\text{km)}$, $\text{ps}/\sqrt{\text{km}}$); 2. Bedakan pertumbuhan linier ($L$) vs akar ($\sqrt{L}$); 3. Verifikasi tanda logaritmik dB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat: serat $L = 100\text{ km}$ dengan $PMD = 0{,}2\text{ ps}/\sqrt{\text{km}}$. Hitung rata-rata $DGD$. <em>Kunci singkat:</em> $0{,}2 \times \sqrt{100} = 2{,}0\text{ ps}$. <em>Latihan:</em> Hitung $DGD$ untuk jarak $25\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum rumus referensi tanpa menurunkan ulang deret Sellmeier.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta hubungan mekanisme atenuasi, dispersi, dan batas tautan</em> dengan penerapan di <em>Daftar periksa pencegahan rugi lapangan dan cacat instalasi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan akar panjang $\sqrt{L}$ untuk dispersi kromatik yang sebenarnya tumbuh linier terhadap $L$.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa pencegahan rugi lapangan dan cacat instalasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan kualitas instalasi kabel memenuhi anggaran desain sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kualitas instalasi kabel memenuhi anggaran desain sejak hari pertama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Daftar periksa pencegahan rugi lapangan dan cacat instalasi.</li><li>Alur verifikasi teknis: Inspeksi visual setiap konektor dengan mikroskop sebelum dicolok; kemudian Simpan hasil OLTS dan OTDR dua arah.</li><li>Langkah penentuan akhir: Simpan hasil OLTS dan OTDR dua arah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencegahan utama mencakup pembersihan ferrule wajib, tidak melampaui radius tekuk minimum, memakai G.657 di ruang sempit, uji OTDR dua arah, dan menjaga dokumentasi baseline.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi visual setiap konektor dengan mikroskop sebelum dicolok; 2. Rapikan lilitan di kotak closure bebas ikatan tajam; 3. Simpan hasil OLTS dan OTDR dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu konektor berdebu dapat menambah rugi $2{,}0\text{ dB}$. Jika sebuah jalur memiliki $4$ konektor kotor semacam itu, berapa persen daya yang hilang akibat debu semata? <em>Kunci singkat:</em> Total rugi $8{,}0\text{ dB}$ ($1 - 10^{-0{,}8} \approx 84\%$ daya hilang!). <em>Latihan:</em> Berapa penghematan biaya pemeliharaan dari memiliki alat pembersih satu-klik sederhana?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ceklis praktis mutu instalasi tanpa membahas audit keselamatan galian.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Lembar rumus inti atenuasi dan dispersi serat optik</em> agar siap dipakai pada analisis <em>Kesalahan analisis umum dalam perancangan anggaran daya dan dispersi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyemprotkan napas mulut untuk membersihkan konektor optik sehingga meninggalkan lapisan lembap berminyak.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan analisis umum dalam perancangan anggaran daya dan dispersi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengoreksi kekeliruan klasik yang sering muncul pada proyek awal serat optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi kekeliruan klasik yang sering muncul pada proyek awal serat optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kesalahan analisis umum dalam perancangan anggaran daya dan dispersi.</li><li>Alur verifikasi teknis: Periksa ulang satuan di setiap baris tabel anggaran daya; kemudian Verifikasi baik batas bawah sensitivitas maupun batas atas overload.</li><li>Langkah penentuan akhir: Verifikasi baik batas bawah sensitivitas maupun batas atas overload.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tersering: mencampur dBm dengan dB, memakai rugi $1.550\text{ nm}$ untuk jalur $1.310\text{ nm}$, melupakan margin penuaan, dan mengabaikan batas overload penerima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ulang satuan di setiap baris tabel anggaran daya; 2. Gunakan nilai kasus terburuk (worst-case datasheet), bukan nilai tipikal; 3. Verifikasi baik batas bawah sensitivitas maupun batas atas overload.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi menghitung total daya: $P_{Tx} = +3\text{ dBm}$, rugi $= 15\text{ dB}$, lalu menulis $P_{Rx} = -12\text{ dB}$. Apa kesalahan notasi satuannya? <em>Kunci singkat:</em> Daya terima absolut harus bersatuan **dBm** ($-12\text{ dBm}$), bukan dB. <em>Latihan:</em> Ubah $-12\text{ dBm}$ ke dalam miliwatt.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini meluruskan kesalahan umum perhitungan tautan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Daftar periksa pencegahan rugi lapangan dan cacat instalasi</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 20 dan jembatan menuju Komponen Fotonik (Buku 21)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka rugi tipikal pabrik pada dokumen kontrak tanpa menyisakan margin penuaan.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 20 dan jembatan menuju Komponen Fotonik (Buku 21)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menutup bahasan propagasi serat pasif dan mengantarkan pembaca ke perangkat aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup bahasan propagasi serat pasif dan mengantarkan pembaca ke perangkat aktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup Buku 20 dan jembatan menuju Komponen Fotonik (Buku 21).</li><li>Alur verifikasi teknis: Bawa angka batas daya terima ($P_{Rx}$) dan penalti dispersi ke perancangan penerima; kemudian Lanjutkan langsung ke Buku 21.</li><li>Langkah penentuan akhir: Lanjutkan langsung ke Buku 21.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memahami cara kerja pandu gelombang (Buku 19) serta atenuasi dan dispersi (Buku 20), langkah terakhir dalam seri ini adalah memahami perangkat pembangkit, pemodulasi, penguat, dan pendeteksi sinyal di Buku 21.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bawa angka batas daya terima ($P_{Rx}$) dan penalti dispersi ke perancangan penerima; 2. Catat pita C-band ($1.530\text{–}1.565\text{ nm}$) sebagai domain utama penguat EDFA; 3. Lanjutkan langsung ke Buku 21.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa penguat optik EDFA menjadi pasangan sempurna bagi jendela atenuasi terendah serat silika ($1.550\text{ nm}$)? <em>Kunci singkat:</em> Karena ion erbium ($\text{Er}^{3+}$) secara alami memiliki pita penguatan tepat di $1.530\text{–}1.565\text{ nm}$ (C-band), persis di lembah rugi silika terendah! <em>Latihan:</em> Apa fungsi fotodetektor di ujung paling akhir tautan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini mengakhiri cakupan Buku 20 dan mengantarkan langsung ke Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kesalahan analisis umum dalam perancangan anggaran daya dan dispersi</em> dan mendasari keputusan pada <em>Pengaruh perbedaan nilai $D(\lambda)$ antar-kanal pita C-band dan L-band</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang penguat daya tinggi tanpa mengecek sensitivitas dan noise figure penerima (Buku 21).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Dispersi pada Sistem WDM dan DWDM</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dispersi pada Sistem WDM dan DWDM melalui rangkaian materi: Pengaruh perbedaan nilai $D(\lambda)$ antar-kanal pita C-band dan L-band, Perbandingan CWDM (spasi $20\text{ nm}$) vs DWDM (spasi $0{,}8/0{,}4\text{ nm}$), Pencampuran empat gelombang (FWM) dan peran dispersi lokal kecil, Cross-Phase Modulation (XPM) antar-kanal berdekatan, Efek rugi bergantung polarisasi (PDL) pada tautan pasif WDM.</p>

  <details>
  <summary><h3>A. Pengaruh perbedaan nilai $D(\lambda)$ antar-kanal pita C-band dan L-band</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa satu panjang DCF tetap tidak mengkompensasi semua kanal sama rata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa satu panjang DCF tetap tidak mengkompensasi semua kanal sama rata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh perbedaan nilai $D(\lambda)$ antar-kanal pita C-band dan L-band.</li><li>Alur verifikasi teknis: Hitung $D$ di tepi bawah dan atas pita; kemudian Verifikasi residual dispersi kanal terburuk tetap di bawah batas.</li><li>Langkah penentuan akhir: Verifikasi residual dispersi kanal terburuk tetap di bawah batas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slope dispersi ($S$) menyebabkan kanal terpendek ($1.530\text{ nm}$) dan terpanjang ($1.565\text{ nm}$) memiliki nilai $D$ berbeda sehingga terjadi residual dispersi di ujung kanal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $D$ di tepi bawah dan atas pita; 2. Gunakan DCF dengan kompensasi slope (RDS matching); 3. Verifikasi residual dispersi kanal terburuk tetap di bawah batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada C-band ($\Delta\lambda = 35\text{ nm}$) dengan $S = 0{,}06\text{ ps/(nm}^2\cdot\text{km)}$, hitung selisih $D$ antara ujung pita. <em>Kunci singkat:</em> $0{,}06 \times 35 = 2{,}1\text{ ps/(nm}\cdot\text{km)}$. <em>Latihan:</em> Pada jarak $100\text{ km}$, berapa selisih dispersi kumulatifnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak slope dispersi WDM tanpa menguraikan penguat L-band (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penutup Buku 20 dan jembatan menuju Komponen Fotonik (Buku 21)</em>, uraian ini membuka jalan menuju <em>Perbandingan CWDM (spasi $20\text{ nm}$) vs DWDM (spasi $0{,}8/0{,}4\text{ nm}$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu modul DCF sederhana membatalkan dispersi $100\%$ di seluruh $80$ kanal DWDM.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan CWDM (spasi $20\text{ nm}$) vs DWDM (spasi $0{,}8/0{,}4\text{ nm}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai dampak atenuasi pita lebar CWDM terhadap kebutuhan serat G.652D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dampak atenuasi pita lebar CWDM terhadap kebutuhan serat G.652D.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan CWDM (spasi $20\text{ nm}$) vs DWDM (spasi $0{,}8/0{,}4\text{ nm}$).</li><li>Alur verifikasi teknis: Periksa jumlah kanal target dan jarak tautan; kemudian Untuk DWDM jarak jauh, manfaatkan C-band untuk EDFA.</li><li>Titik kendali utama: DWDM memadatkan puluhan kanal di C-band ($0{,}2\text{ dB/km}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CWDM murah memakai laser tak didinginkan melintasi $1.270\text{–}1.610\text{ nm}$ (melewati water peak $1.383\text{ nm}$ sehingga wajib G.652D); DWDM memadatkan puluhan kanal di C-band ($0{,}2\text{ dB/km}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jumlah kanal target dan jarak tautan; 2. Untuk CWDM, pastikan kabel bebas puncak air G.652D; 3. Untuk DWDM jarak jauh, manfaatkan C-band untuk EDFA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa jumlah kanal CWDM dengan spasi $20\text{ nm}$ di rentang $1.270\text{ nm}$ hingga $1.610\text{ nm}$? <em>Kunci singkat:</em> $(1610 - 1270)/20 + 1 = 18$ kanal. <em>Latihan:</em> Kanal mana yang terpengaruh paling parah jika memakai kabel tua G.652B?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemetaan kanal WDM terhadap redaman serat tanpa membahas multiplexer AWG.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengaruh perbedaan nilai $D(\lambda)$ antar-kanal pita C-band dan L-band</em> dengan penerapan di <em>Pencampuran empat gelombang (FWM) dan peran dispersi lokal kecil</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan sistem CWDM 18 kanal di kabel G.652B tua yang memiliki puncak air tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Pencampuran empat gelombang (FWM) dan peran dispersi lokal kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mengapa dispersi nol memicu crosstalk parah antar-kanal DWDM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa dispersi nol memicu crosstalk parah antar-kanal DWDM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencampuran empat gelombang (FWM) dan peran dispersi lokal kecil.</li><li>Alur verifikasi teknis: Hindari jarak spasi kanal seragam sempurna bila $D \approx 0$; kemudian Batasi daya luncur per kanal.</li><li>Titik kendali utama: sedikit dispersi lokal memutus kecocokan fase tersebut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dispersi nol, kecepatan fase semua kanal sama sehingga tiga kanal bereaksi nonlinear menghasilkan frekuensi baru tepat di atas kanal tetangga; sedikit dispersi lokal memutus kecocokan fase tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari jarak spasi kanal seragam sempurna bila $D \approx 0$; 2. Gunakan serat G.652 atau NZ-DSF yang memiliki dispersi lokal tidak nol; 3. Batasi daya luncur per kanal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiga kanal berada pada $193{,}0$, $193{,}1$, dan $193{,}2\text{ THz}$, di frekuensi mana salah satu produk FWM ($f_1 + f_2 - f_3$) muncul? <em>Kunci singkat:</em> $193{,}0 + 193{,}2 - 193{,}1 = 193{,}1\text{ THz}$ (tepat menimpa kanal tengah!). <em>Latihan:</em> Mengapa FWM jauh lebih lemah pada serat G.652 dibanding G.653?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas intuisi FWM WDM tanpa menurunkan efisiensi pencampuran fase eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perbandingan CWDM (spasi $20\text{ nm}$) vs DWDM (spasi $0{,}8/0{,}4\text{ nm}$)</em> agar siap dipakai pada analisis <em>Cross-Phase Modulation (XPM) antar-kanal berdekatan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih serat dispersi nol G.653 untuk jaringan DWDM spasi rapat $50\text{ GHz}$.</p>

  </details>

  <details>
  <summary><h3>D. Cross-Phase Modulation (XPM) antar-kanal berdekatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana fluktuasi daya kanal tetangga memodulasi fase kanal lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana fluktuasi daya kanal tetangga memodulasi fase kanal lain.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Cross-Phase Modulation (XPM) antar-kanal berdekatan.</li><li>Alur verifikasi teknis: Naikkan spasi kanal bila daya sangat tinggi; kemudian Turunkan daya luncur ke titik optimal OSNR-nonlinearitas.</li><li>Langkah penentuan akhir: Turunkan daya luncur ke titik optimal OSNR-nonlinearitas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akibat efek Kerr, perubahan intensitas satu kanal mengubah indeks bias yang ikut dirasakan kanal lain di inti sama, menimbulkan noise fase terutama pada sistem modulasi intensitas dan koheren.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Naikkan spasi kanal bila daya sangat tinggi; 2. Gunakan dispersi kromatik cukup besar agar pulsa antar-kanal cepat berpapasan (walk-off); 3. Turunkan daya luncur ke titik optimal OSNR-nonlinearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa walk-off cepat akibat dispersi tinggi justru membantu menekan gangguan XPM? <em>Kunci singkat:</em> Karena pulsa kanal berbeda hanya saling berpapasan sesaat sehingga modulasi fase rata-rata saling meniadakan. <em>Latihan:</em> Apakah menaikkan daya laser selalu meningkatkan kualitas sinyal pada jaringan DWDM?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep walk-off XPM tanpa membahas pemodelan Gaussian Noise (GN) lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pencampuran empat gelombang (FWM) dan peran dispersi lokal kecil</em> utuh, parameter di sini diteruskan ke <em>Efek rugi bergantung polarisasi (PDL) pada tautan pasif WDM</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya setiap kanal DWDM ke batas maksimum penguat tanpa memperhatikan lonjakan XPM.</p>

  </details>

  <details>
  <summary><h3>E. Efek rugi bergantung polarisasi (PDL) pada tautan pasif WDM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi fluktuasi daya sinyal akibat komponen pasif yang peka polarisasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi fluktuasi daya sinyal akibat komponen pasif yang peka polarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Efek rugi bergantung polarisasi (PDL) pada tautan pasif WDM.</li><li>Alur verifikasi teknis: Baca spesifikasi PDL tiap komponen pasif (umumnya $<0{,}1\text{–}0{,}2\text{ dB}$); kemudian Sisakan margin PDL pada anggaran daya.</li><li>Titik kendali utama: akumulasi PDL dari puluhan komponen dapat menyebabkan ayunan daya terima acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolator, kopler, dan filter WDM memiliki sedikit perbedaan rugi antara dua polarisasi ortogonal (PDL); akumulasi PDL dari puluhan komponen dapat menyebabkan ayunan daya terima acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca spesifikasi PDL tiap komponen pasif (umumnya $<0{,}1\text{–}0{,}2\text{ dB}$); 2. Evaluasi akumulasi RSS untuk banyak komponen seri; 3. Sisakan margin PDL pada anggaran daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua puluh komponen pasif masing-masing memiliki $PDL = 0{,}1\text{ dB}$. Hitung estimasi PDL tipikal (RSS = $0{,}1\sqrt{20}$). <em>Kunci singkat:</em> $0{,}1 \times 4{,}47 \approx 0{,}45\text{ dB}$. <em>Latihan:</em> Berapa kasus terburuk aljabar (worst-case) jika seluruh PDL searah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas akumulasi PDL sederhana tanpa membahas algoritma mitigasi MIMO.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Cross-Phase Modulation (XPM) antar-kanal berdekatan</em> dan mendasari keputusan pada <em>Rugi sisip (insertion loss) splitter pasif 1:N</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan margin PDL pada jaringan panjang yang melewati banyak ROADM dan mux/demux.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Atenuasi pada Komponen Pasif dan Sambungan Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Atenuasi pada Komponen Pasif dan Sambungan Jaringan melalui rangkaian materi: Rugi sisip (insertion loss) splitter pasif 1:N, Rugi filter mux/demux WDM, circulator, dan isolator, Pengaruh kontaminasi debu, minyak, dan goresan pada konektor, Atenuasi akibat jumlah sambungan perbaikan selama umur kabel, Penyeimbangan daya antar-kanal (tilt & equalization) pada WDM.</p>

  <details>
  <summary><h3>A. Rugi sisip (insertion loss) splitter pasif 1:N</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan rugi pembagian teoritis dari rugi lebih (excess loss) komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan rugi pembagian teoritis dari rugi lebih (excess loss) komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Rugi sisip (insertion loss) splitter pasif 1:N.</li><li>Alur verifikasi teknis: Hitung rugi ideal $10\log_{10}(N)$; kemudian Cek keseragaman (uniformity) antar-port keluaran.</li><li>Titik kendali utama: di dunia nyata ditambahkan rugi lebih akibat pantulan, serapan, dan ketidaksempurnaan pandu gelombang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Splitter ideal $1:N$ membagi daya merata dengan rugi teoritis $10\log_{10}(N)$; di dunia nyata ditambahkan rugi lebih akibat pantulan, serapan, dan ketidaksempurnaan pandu gelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi ideal $10\log_{10}(N)$; 2. Tambahkan excess loss spesifikasi ($0{,}5\text{–}2{,}5\text{ dB}$); 3. Cek keseragaman (uniformity) antar-port keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Splitter $1:16$ ideal memiliki rugi $12{,}04\text{ dB}$. Jika datasheet mencantumkan total rugi maksimum $13{,}8\text{ dB}$, berapa excess loss dan rugi tak seragamnya? <em>Kunci singkat:</em> $13{,}8 - 12{,}04 = 1{,}76\text{ dB}$. <em>Latihan:</em> Bandingkan dengan rugi maksimum dua tingkat splitter $1:4$ seri.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rugi splitter pasif tanpa membahas perancangan topologi jaringan FTTH.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Efek rugi bergantung polarisasi (PDL) pada tautan pasif WDM</em>, uraian ini membuka jalan menuju <em>Rugi filter mux/demux WDM, circulator, dan isolator</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan $15\text{ dB}$ untuk splitter $1:32$ tanpa menambahkan excess loss pabrikan.</p>

  </details>

  <details>
  <summary><h3>B. Rugi filter mux/demux WDM, circulator, dan isolator</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung tambahan redaman ketika sinyal melewati elemen pemilih panjang gelombang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan redaman ketika sinyal melewati elemen pemilih panjang gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Rugi filter mux/demux WDM, circulator, dan isolator.</li><li>Alur verifikasi teknis: Daftar seluruh elemen pasif antara Tx dan Rx; kemudian Jumlahkan seluruhnya dalam dB.</li><li>Langkah penentuan akhir: Jumlahkan seluruhnya dalam dB.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter thin-film (TFF), Arrayed Waveguide Grating (AWG), dan circulator memiliki insertion loss tipikal $0{,}5\text{–}5\text{ dB}$ yang wajib masuk ke dalam budget daya di kedua ujung tautan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh elemen pasif antara Tx dan Rx; 2. Gunakan nilai rugi kasus terburuk (worst-case IL) setiap elemen; 3. Jumlahkan seluruhnya dalam dB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal melewati mux AWG ($4{,}0\text{ dB}$), isolator ($0{,}6\text{ dB}$), serat ($12{,}0\text{ dB}$), dan demux AWG ($4{,}0\text{ dB}$). Hitung total rugi. <em>Kunci singkat:</em> $4 + 0{,}6 + 12 + 4 = 20{,}6\text{ dB}$. <em>Latihan:</em> Berapa total rugi jika memakai mux/demux TFF ($1{,}5\text{ dB}$ per unit)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi rugi pasif tanpa membahas fisika interferensi AWG.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Rugi sisip (insertion loss) splitter pasif 1:N</em> dengan penerapan di <em>Pengaruh kontaminasi debu, minyak, dan goresan pada konektor</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung anggaran daya DWDM hanya dari $\alpha L$ serat sambil melupakan $8\text{ dB}$ rugi mux/demux.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh kontaminasi debu, minyak, dan goresan pada konektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa partikel berukuran $1\,\mu\text{m}$ dapat merusak tautan single-mode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa partikel berukuran $1\,\mu\text{m}$ dapat merusak tautan single-mode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh kontaminasi debu, minyak, dan goresan pada konektor.</li><li>Alur verifikasi teknis: Inspeksi ujung ferrule dengan mikroskop fiber scope; kemudian Tutup selalu port dan konektor tak terpakai dengan dust cap.</li><li>Langkah penentuan akhir: Tutup selalu port dan konektor tak terpakai dengan dust cap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena inti single-mode hanya berdiameter $9\,\mu\text{m}$, satu butir debu atau jejak sidik jari di tengah ferrule langsung menghalangi sebagian besar daya dan menghasilkan pantulan balik ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi ujung ferrule dengan mikroskop fiber scope; 2. Bersihkan menggunakan tisu lint-free atau pembersih klik kering; 3. Tutup selalu port dan konektor tak terpakai dengan dust cap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu butir debu menutup area lingkaran berdiameter $3\,\mu\text{m}$ tepat di tengah inti $9\,\mu\text{m}$, berapa fraksi luas penampang inti yang terhalang? <em>Kunci singkat:</em> $(3/9)^2 = 1/9 \approx 11{,}1\%$ (belum termasuk efek difraksi dan pantulan!). <em>Latihan:</em> Mengapa dust cap plastik baru saja masih tetap wajib dibersihkan sebelum dicolok?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kebersihan praktis konektor tanpa membahas standar inspeksi IEC 61300-3-35 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Rugi filter mux/demux WDM, circulator, dan isolator</em> agar siap dipakai pada analisis <em>Atenuasi akibat jumlah sambungan perbaikan selama umur kabel</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencolokkan patch cord baru langsung dari kantong plastik tanpa membersihkannya dulu.</p>

  </details>

  <details>
  <summary><h3>D. Atenuasi akibat jumlah sambungan perbaikan selama umur kabel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merencanakan margin rugi khusus untuk perbaikan kabel putus di masa depan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan margin rugi khusus untuk perbaikan kabel putus di masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Atenuasi akibat jumlah sambungan perbaikan selama umur kabel.</li><li>Alur verifikasi teknis: Perkirakan frekuensi gangguan tahunan pada koridor rute; kemudian Evaluasi ulang sisa margin pasca-setiap perbaikan.</li><li>Titik kendali utama: tiap kejadian perbaikan memerlukan tambahan minimal $2$ titik fusion splice dan segmen kabel baru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel luar ruang yang tertanam atau terpasang di tiang berpotensi putus akibat galian atau cuaca; tiap kejadian perbaikan memerlukan tambahan minimal $2$ titik fusion splice dan segmen kabel baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perkirakan frekuensi gangguan tahunan pada koridor rute; 2. Tambahkan margin $0{,}5\text{–}2{,}0\text{ dB}$ untuk splice perbaikan di masa depan; 3. Evaluasi ulang sisa margin pasca-setiap perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu perbaikan membutuhkan $2$ splice @ $0{,}1\text{ dB}$ ditambah $1$ splice tambahan cadangan ($0{,}3\text{ dB}$/insiden), berapa insiden yang mampu diserap margin $1{,}5\text{ dB}$? <em>Kunci singkat:</em> $1{,}5 / 0{,}3 = 5$ kali perbaikan besar sebelum margin habis. <em>Latihan:</em> Mengapa perbaikan kabel tidak boleh memakai konektor mekanik permanen?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas margin pemeliharaan kabel tanpa membahas manajemen biaya kontrak perbaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengaruh kontaminasi debu, minyak, dan goresan pada konektor</em> utuh, parameter di sini diteruskan ke <em>Penyeimbangan daya antar-kanal (tilt & equalization) pada WDM</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan margin daya tautan tepat $0{,}1\text{ dB}$ sehingga kabel putus pertama langsung mematikan layanan permanen.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan daya antar-kanal (tilt & equalization) pada WDM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa redaman tidak rata di pita lebar harus diseimbangkan ulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa redaman tidak rata di pita lebar harus diseimbangkan ulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyeimbangan daya antar-kanal (tilt & equalization) pada WDM.</li><li>Alur verifikasi teknis: Pantau spektrum daya per kanal memakai OSA (Optical Spectrum Analyzer); kemudian Ratakan daya menggunakan Variable Optical Attenuator (VOA).</li><li>Titik kendali utama: VOAs atau WSS meratakan daya seluruh kanal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan atenuasi serat serta kemiringan penguatan penguat (gain tilt) membuat sebagian kanal terlalu kuat (memicu nonlinear) dan sebagian terlalu lemah (OSNR buruk); VOAs atau WSS meratakan daya seluruh kanal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau spektrum daya per kanal memakai OSA (Optical Spectrum Analyzer); 2. Identifikasi selisih daya puncak-ke-lembah; 3. Ratakan daya menggunakan Variable Optical Attenuator (VOA).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kanal terkuat berada di $+1{,}5\text{ dBm}$ dan terlemah di $-2{,}5\text{ dBm}$, berapa rentang ketimpangan (power tilt) saat ini? <em>Kunci singkat:</em> $1{,}5 - (-2{,}5) = 4{,}0\text{ dB}$ (perlu diratakan hingga $<1\text{ dB}$). <em>Latihan:</em> Apa risiko jika kanal terkuat tidak diredam?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep perataan daya kanal tanpa menguraikan kendali MEMS WSS.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Atenuasi akibat jumlah sambungan perbaikan selama umur kabel</em> dan mendasari keputusan pada <em>Pelebaran pulsa Gaussian tanpa chirp di bawah GVD murni</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau daya optik total gabungan tanpa memeriksa spektrum masing-masing kanal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Manajemen Dispersi pada Pulsa Sangat Pendek (Pikodetik–Femtodetik)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Manajemen Dispersi pada Pulsa Sangat Pendek (Pikodetik–Femtodetik) melalui rangkaian materi: Pelebaran pulsa Gaussian tanpa chirp di bawah GVD murni, Pulsa ber-chirp awal ($C$ parameter) dan fenomena kompresi pulsa, Keseimbangan GVD dan SPM: pengenalan soliton optik, Peran dispersi orde ketiga ($\beta_3$) di dekat titik dispersi nol, Penyeimbangan dispersi pada laser serat mode-locked.</p>

  <details>
  <summary><h3>A. Pelebaran pulsa Gaussian tanpa chirp di bawah GVD murni</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lebar pulsa baru sesudah merambat sejauh $z$ relatif terhadap $L_D$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lebar pulsa baru sesudah merambat sejauh $z$ relatif terhadap $L_D$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pelebaran pulsa Gaussian tanpa chirp di bawah GVD murni.</li><li>Alur verifikasi teknis: Hitung panjang dispersi $L_D = T_0^2 / |\beta_2|$; kemudian Hitung $T(z) = T_0 \sqrt{1 + (z/L_D)^2}$.</li><li>Langkah penentuan akhir: Hitung $T(z) = T_0 \sqrt{1 + (z/L_D)^2}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa Gaussian unchirped melebar sesuai rumus eksak $T(z) = T_0 \sqrt{1 + (z / L_D)^2}$, sehingga saat $z = L_D$ pulsa melebar $\sqrt{2}$ kali lipat dan saat $z \gg L_D$ melebar linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang dispersi $L_D = T_0^2 / |\beta_2|$; 2. Evaluasi rasio $z / L_D$; 3. Hitung $T(z) = T_0 \sqrt{1 + (z/L_D)^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa $T_0 = 10\text{ ps}$ merambat sejauh $z = 4{,}6\text{ km}$ pada G.652 ($|\beta_2| = 21{,}7\text{ ps}^2/\text{km}$). Hitung $L_D$ dan $T(z)$. <em>Kunci singkat:</em> $L_D = 100 / 21{,}7 \approx 4{,}61\text{ km}$; karena $z \approx L_D$, $T(z) \approx 10 \times \sqrt{2} \approx 14{,}1\text{ ps}$. <em>Latihan:</em> Hitung $T(z)$ bila $z = 23\text{ km}$ ($5 L_D$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evolusi pulsa Gaussian linier tanpa membahas chirp awal nonlinear.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyeimbangan daya antar-kanal (tilt & equalization) pada WDM</em>, uraian ini membuka jalan menuju <em>Pulsa ber-chirp awal ($C$ parameter) dan fenomena kompresi pulsa</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus aproksimasi jauh untuk jarak $z$ yang masih sangat kecil dibanding $L_D$.</p>

  </details>

  <details>
  <summary><h3>B. Pulsa ber-chirp awal ($C$ parameter) dan fenomena kompresi pulsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana chirp dengan tanda berlawanan terhadap $\beta_2$ justru mempersempit pulsa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana chirp dengan tanda berlawanan terhadap $\beta_2$ justru mempersempit pulsa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pulsa ber-chirp awal ($C$ parameter) dan fenomena kompresi pulsa.</li><li>Alur verifikasi teknis: Periksa tanda parameter chirp $C$ dan tanda GVD $\beta_2$; kemudian Evaluasi pemanfaatan untuk pemampatan pulsa laser.</li><li>Langkah penentuan akhir: Evaluasi pemanfaatan untuk pemampatan pulsa laser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika produk $\beta_2 C < 0$, komponen spektrum lambat di depan dikejar komponen cepat di belakang sehingga pulsa mengalami kompresi sesaat hingga lebar minimum sebelum akhirnya kembali melebar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda parameter chirp $C$ dan tanda GVD $\beta_2$; 2. Bila $\beta_2 C < 0$, hitung jarak kompresi maksimum; 3. Evaluasi pemanfaatan untuk pemampatan pulsa laser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laser ber-chirp positif ($C > 0$) masuk ke serat G.652 di $1.550\text{ nm}$ ($\beta_2 < 0$). Apakah pulsa akan mengompres atau langsung melebar? <em>Kunci singkat:</em> Mengompres lebih dulu karena $\beta_2 C < 0$! <em>Latihan:</em> Apa yang terjadi jika laser yang sama masuk ke serat berdispersi normal ($\beta_2 > 0$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kompresi pulsa linier Gaussian tanpa membahas kompresor kisi difraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pelebaran pulsa Gaussian tanpa chirp di bawah GVD murni</em> dengan penerapan di <em>Keseimbangan GVD dan SPM: pengenalan soliton optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dispersi selalu memperlebar setiap pulsa terlepas dari tanda chirp awalnya.</p>

  </details>

  <details>
  <summary><h3>C. Keseimbangan GVD dan SPM: pengenalan soliton optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana dispersi anomal ($\beta_2 < 0$) dan efek Kerr membentuk pulsa stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana dispersi anomal ($\beta_2 < 0$) dan efek Kerr membentuk pulsa stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keseimbangan GVD dan SPM: pengenalan soliton optik.</li><li>Alur verifikasi teknis: Pastikan rezim dispersi anomal ($\beta_2 < 0$); kemudian Atur daya puncak agar $N^2 = L_D/L_{NL} = 1$.</li><li>Langkah penentuan akhir: Atur daya puncak agar $N^2 = L_D/L_{NL} = 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika panjang dispersi sama dengan panjang nonlinear ($L_D = L_{NL}$), pelebaran fase oleh GVD tepat dibatalkan oleh pemampatan fase SPM sehingga soliton fundamental mempertahankan bentuknya sepanjang serat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan rezim dispersi anomal ($\beta_2 < 0$); 2. Hitung $L_D = T_0^2/|\beta_2|$ dan $L_{NL} = 1/(\gamma P_0)$; 3. Atur daya puncak agar $N^2 = L_D/L_{NL} = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $L_D = 5\text{ km}$ dan koefisien nonlinear $\gamma = 1{,}3\text{ W}^{-1}\text{km}^{-1}$, berapa daya puncak $P_0$ agar terbentuk soliton fundamental ($L_{NL} = L_D$)? <em>Kunci singkat:</em> $P_0 = 1 / (1{,}3 \times 5) \approx 0{,}154\text{ W}$ ($154\text{ mW}$). <em>Latihan:</em> Berapa $P_0$ jika $L_D$ diperpanjang menjadi $20\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan konsep soliton ideal tanpa membahas interaksi antar-soliton.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pulsa ber-chirp awal ($C$ parameter) dan fenomena kompresi pulsa</em> agar siap dipakai pada analisis <em>Peran dispersi orde ketiga ($\beta_3$) di dekat titik dispersi nol</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membangkitkan soliton terang pada rezim dispersi normal ($\beta_2 > 0$).</p>

  </details>

  <details>
  <summary><h3>D. Peran dispersi orde ketiga ($\beta_3$) di dekat titik dispersi nol</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami asimetri ekor pulsa ketika $\beta_2 \approx 0$ pada pulsa ultra-pendek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami asimetri ekor pulsa ketika $\beta_2 \approx 0$ pada pulsa ultra-pendek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peran dispersi orde ketiga ($\beta_3$) di dekat titik dispersi nol.</li><li>Alur verifikasi teknis: Hitung panjang dispersi orde ketiga $L_D' = T_0^3 / |\beta_3|$; kemudian Evaluasi kebutuhan serat dispersion-flattened untuk pita super lebar.</li><li>Langkah penentuan akhir: Evaluasi kebutuhan serat dispersion-flattened untuk pita super lebar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat bekerja tepat di $\lambda_0$, suku $\beta_2$ lenyap sehingga pelebaran pulsa diatur oleh dispersi orde ketiga $\beta_3$ yang menciptakan osilasi ekor asimetris (Airy tail).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang dispersi orde ketiga $L_D' = T_0^3 / |\beta_3|$; 2. Bandingkan $L_D'$ terhadap $L_D$; 3. Evaluasi kebutuhan serat dispersion-flattened untuk pita super lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $|\beta_3| = 0{,}1\text{ ps}^3/\text{km}$, hitung $L_D'$ untuk pulsa $T_0 = 1\text{ ps}$ vs $T_0 = 0{,}1\text{ ps}$. <em>Kunci singkat:</em> $1\text{ ps} \Rightarrow 10\text{ km}$; $0{,}1\text{ ps} \Rightarrow 0{,}01\text{ km}$ ($10\text{ m}$!). <em>Latihan:</em> Mengapa pulsa femtodetik sangat peka terhadap $\beta_3$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek orde ketiga ringkas tanpa menurunkan integrasi fungsi Airy.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Keseimbangan GVD dan SPM: pengenalan soliton optik</em> utuh, parameter di sini diteruskan ke <em>Penyeimbangan dispersi pada laser serat mode-locked</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $\beta_3$ pada pemodelan transmisi pulsa sub-pikodetik di dekat $1.310\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan dispersi pada laser serat mode-locked</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyebutkan aplikasi praktis manajemen dispersi di dalam rongga laser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan aplikasi praktis manajemen dispersi di dalam rongga laser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyeimbangan dispersi pada laser serat mode-locked.</li><li>Alur verifikasi teknis: Hitung dispersi bersih total rongga ($\sum \beta_{2,i} L_i$); kemudian Evaluasi kestabilan penguncian mode.</li><li>Langkah penentuan akhir: Evaluasi kestabilan penguncian mode.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rongga laser mode-locked memadukan segmen serat dispersi normal dan anomal untuk mengendalikan lebar spektrum dan menghasilkan pulsa femtodetik berenergi tinggi stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dispersi bersih total rongga ($\sum \beta_{2,i} L_i$); 2. Atur panjang segmen serat penyeimbang; 3. Evaluasi kestabilan penguncian mode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika serat penguat sepanjang $2\text{ m}$ memiliki $\beta_2 = +0{,}025\text{ ps}^2/\text{m}$, berapa meter serat SMF ($\beta_2 = -0{,}022\text{ ps}^2/\text{m}$) dibutuhkan agar dispersi bersih rongga nol? <em>Kunci singkat:</em> $0{,}050 / 0{,}022 \approx 2{,}27\text{ m}$. <em>Latihan:</em> Apa keuntungan menjaga dispersi bersih sedikit positif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manajemen dispersi rongga secara konseptual tanpa membahas fisika saturable absorber.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran dispersi orde ketiga ($\beta_3$) di dekat titik dispersi nol</em> dan mendasari keputusan pada <em>Pengaruh kelembapan dan korosi retak lambat (static fatigue) kaca</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan serat penguat tanpa memeriksa tanda $\beta_2$ terhadap target pulsa laser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Efek Lingkungan, Radiasi, dan Keandalan Atenuasi Jangka Panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Efek Lingkungan, Radiasi, dan Keandalan Atenuasi Jangka Panjang melalui rangkaian materi: Pengaruh kelembapan dan korosi retak lambat (static fatigue) kaca, Peningkatan atenuasi akibat radiasi pengion (radiation-induced attenuation), Dampak pencemaran gas hidrogen di instalasi energi dan industri, Pergeseran suhu dan variasi waktu tunda propagasi (skew/latency drift), Pemantauan proaktif kesehatan serat dengan Remote Fiber Test System (RFTS).</p>

  <details>
  <summary><h3>A. Pengaruh kelembapan dan korosi retak lambat (static fatigue) kaca</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana uap air mempercepat pertumbuhan retak mikro di serat tertegang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana uap air mempercepat pertumbuhan retak mikro di serat tertegang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh kelembapan dan korosi retak lambat (static fatigue) kaca.</li><li>Alur verifikasi teknis: Jaga radius tekuk penyimpanan selalu aman; kemudian Pertimbangkan lapisan karbon hermetik di lingkungan sangat lembap.</li><li>Langkah penentuan akhir: Pertimbangkan lapisan karbon hermetik di lingkungan sangat lembap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Molekul air memutus ikatan Si-O pada ujung retak mikro kaca yang sedang menerima tegangan tarik, memicu putus mendadak bertahun-tahun kemudian bila radius tekuk terlalu sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jaga radius tekuk penyimpanan selalu aman; 2. Gunakan kabel berisi gel anti-air atau pita water-blocking; 3. Pertimbangkan lapisan karbon hermetik di lingkungan sangat lembap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kabel serat laut atau sumur minyak wajib memiliki perlindungan hermetik terhadap air dan hidrogen? <em>Kunci singkat:</em> Untuk mencegah pertumbuhan retak statis sekaligus mencegah difusi hidrogen yang menaikkan atenuasi OH. <em>Latihan:</em> Apa arti parameter proof-test $100\text{ kpsi}$ terhadap umur pakai serat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek lingkungan pada kaca tanpa membahas uji umur Weibull statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyeimbangan dispersi pada laser serat mode-locked</em>, uraian ini membuka jalan menuju <em>Peningkatan atenuasi akibat radiasi pengion (radiation-induced attenuation)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan serat telanjang tanpa jaket tertekuk tegang di dalam ruangan lembap.</p>

  </details>

  <details>
  <summary><h3>B. Peningkatan atenuasi akibat radiasi pengion (radiation-induced attenuation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal kerentanan serat dopan standar di lingkungan nuklir dan antariksa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal kerentanan serat dopan standar di lingkungan nuklir dan antariksa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peningkatan atenuasi akibat radiasi pengion (radiation-induced attenuation).</li><li>Alur verifikasi teknis: Identifikasi paparan radiasi lingkungan (satelit, reaktor, akselerator); kemudian Tambahkan margin atenuasi khusus radiasi.</li><li>Titik kendali utama: serat pure-silica core jauh lebih tahan radiasi dibanding serat dopan $\text{GeO}_2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radiasi gamma atau neutron menciptakan pusat warna (color centers) di dalam kaca silika yang menyerap cahaya kuat; serat pure-silica core jauh lebih tahan radiasi dibanding serat dopan $\text{GeO}_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi paparan radiasi lingkungan (satelit, reaktor, akselerator); 2. Pilih serat rad-hard pure-silica core; 3. Tambahkan margin atenuasi khusus radiasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah satelit memakai serat $10\text{ m}$ yang mengalami RIA sebesar $0{,}1\text{ dB/m}$ di akhir misi. Berapa total tambahan rugi radiasi? <em>Kunci singkat:</em> $10 \times 0{,}1 = 1{,}0\text{ dB}$. <em>Latihan:</em> Mengapa dopan germanium umumnya dihindari untuk serat antariksa?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek radiasi ringkas tanpa menguraikan kinetika pemulihan photobleaching.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengaruh kelembapan dan korosi retak lambat (static fatigue) kaca</em> dengan penerapan di <em>Dampak pencemaran gas hidrogen di instalasi energi dan industri</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang serat telekomunikasi dopan standar di dekat inti reaktor nuklir.</p>

  </details>

  <details>
  <summary><h3>C. Dampak pencemaran gas hidrogen di instalasi energi dan industri</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi puncak serapan baru di $1.240\text{ nm}$ dan kenaikan rugi merata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi puncak serapan baru di $1.240\text{ nm}$ dan kenaikan rugi merata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dampak pencemaran gas hidrogen di instalasi energi dan industri.</li><li>Alur verifikasi teknis: Hindari menumpuk kabel standar di ruang berpotensi kebocoran hidrogen; kemudian Pantau tren redaman tahunan.</li><li>Langkah penentuan akhir: Pantau tren redaman tahunan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gas hidrogen bebas ($\text{H}_2$) dapat berdifusi ke inti silika pada suhu tinggi lalu bereaksi membentuk gugus $\text{OH}^-$ permanen, merusak seluruh pita E-band dan C-band.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari menumpuk kabel standar di ruang berpotensi kebocoran hidrogen; 2. Gunakan pelapis karbon hermetik untuk sensor panas sumur minyak; 3. Pantau tren redaman tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila difusi hidrogen menaikkan rugi sebesar $0{,}05\text{ dB/km}$ di jalur $10\text{ km}$, berapa persen penurunan daya terima? <em>Kunci singkat:</em> Rugi $+0{,}5\text{ dB}$ menurunkan daya sekitar $11\%$. <em>Latihan:</em> Di panjang gelombang mana puncak $\text{H}_2$ molekuler pertama teramati?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fenomena penuaan hidrogen tanpa membahas kimia manufaktur lapisan karbon.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Peningkatan atenuasi akibat radiasi pengion (radiation-induced attenuation)</em> agar siap dipakai pada analisis <em>Pergeseran suhu dan variasi waktu tunda propagasi (skew/latency drift)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selubung plastik PVC standar cukup untuk menghalangi molekul gas hidrogen kecil.</p>

  </details>

  <details>
  <summary><h3>D. Pergeseran suhu dan variasi waktu tunda propagasi (skew/latency drift)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan latensi tautan akibat perubahan indeks bias terhadap suhu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan latensi tautan akibat perubahan indeks bias terhadap suhu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pergeseran suhu dan variasi waktu tunda propagasi (skew/latency drift).</li><li>Alur verifikasi teknis: Hitung pergeseran waktu $\Delta t = (L/c)(dn/dT)\Delta T$; kemudian Terapkan kompensasi waktu dua arah (PTP/White Rabbit).</li><li>Titik kendali utama: pada jaringan sinkronisasi waktu ultra-presisi atau radar, perubahan musim menggeser waktu tempuh nanodetik hingga mikrodan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks bias silika berubah terhadap suhu ($dn/dT \approx +1{,}0 \times 10^{-5}/^\circ\text{C}$); pada jaringan sinkronisasi waktu ultra-presisi atau radar, perubahan musim menggeser waktu tempuh nanodetik hingga mikrodan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pergeseran waktu $\Delta t = (L/c)(dn/dT)\Delta T$; 2. Gunakan kabel terkubur dalam untuk stabilitas suhu; 3. Terapkan kompensasi waktu dua arah (PTP/White Rabbit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel $100\text{ km}$ mengalami perubahan suhu $\Delta T = 20^\circ\text{C}$ ($dn/dT = 10^{-5}/^\circ\text{C}$). Hitung perubahan waktu tempuhnya. <em>Kunci singkat:</em> $(10^5 / 3\times 10^8) \times 10^{-5} \times 20 \approx 66{,}7\text{ ns}$. <em>Latihan:</em> Berapa perubahan untuk jarak $1.000\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas stabilitas fasa termal tanpa membahas protokol sinkronisasi PTP.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Dampak pencemaran gas hidrogen di instalasi energi dan industri</em> utuh, parameter di sini diteruskan ke <em>Pemantauan proaktif kesehatan serat dengan Remote Fiber Test System (RFTS)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perubahan suhu harian saat merancang sistem distribusi waktu picodetik antar-stasiun.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan proaktif kesehatan serat dengan Remote Fiber Test System (RFTS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendeteksi kenaikan atenuasi halus sebelum kabel benar-benar putus layanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kenaikan atenuasi halus sebelum kabel benar-benar putus layanan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemantauan proaktif kesehatan serat dengan Remote Fiber Test System (RFTS).</li><li>Alur verifikasi teknis: Pasang filter WDM pemantau di luar pita data aktif; kemudian Atur ambang peringatan bertingkat ($+0{,}5\text{ dB}$ waspada, $+2\text{ dB}$ kritis).</li><li>Langkah penentuan akhir: Atur ambang peringatan bertingkat ($+0{,}5\text{ dB}$ waspada, $+2\text{ dB}$ kritis).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RFTS menguji serat cadangan atau panjang gelombang pemantau ($1.625/1.650\text{ nm}$) secara otomatis melalui OTDR terpusat dan mengirim alarm dini saat rugi melampaui ambang batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang filter WDM pemantau di luar pita data aktif; 2. Simpan kurva baseline sehat di server RFTS; 3. Atur ambang peringatan bertingkat ($+0{,}5\text{ dB}$ waspada, $+2\text{ dB}$ kritis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa panjang gelombang uji aktif RFTS selalu ditaruh di $1.625$ atau $1.650\text{ nm}$ (U-band)? <em>Kunci singkat:</em> Karena berada di luar pita trafik data C-band sekaligus paling sensitif mendeteksi tekukan makro lebih dini. <em>Latihan:</em> Apa risiko jika sinyal OTDR langsung ditembakkan ke serat aktif tanpa filter?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manajemen pemantauan serat otomatis tanpa membahas perangkat lunak NMS.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pergeseran suhu dan variasi waktu tunda propagasi (skew/latency drift)</em> dan mendasari keputusan pada <em>Perbandingan ringkas G.652D, G.655, dan G.657</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu keluhan pelanggan masuk sebelum menguji lokasi penurunan daya kabel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan Lintas Standar Serat Optik ITU-T</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Perbandingan Lintas Standar Serat Optik ITU-T melalui rangkaian materi: Perbandingan ringkas G.652D, G.655, dan G.657, Standar serat ultra-low-loss G.654 untuk kabel bawah laut, Evaluasi performa OM1–OM5 pada aplikasi pusat data, Pengaruh toleransi diameter $MFD$ dan atenuasi terhadap pemilihan vendor, Kesiapan infrastruktur kabel untuk migrasi kecepatan dekade berikutnya.</p>

  <details>
  <summary><h3>A. Perbandingan ringkas G.652D, G.655, dan G.657</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih standar serat single-mode yang paling tepat berdasarkan jarak dan rute.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih standar serat single-mode yang paling tepat berdasarkan jarak dan rute.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan ringkas G.652D, G.655, dan G.657.</li><li>Alur verifikasi teknis: Cek persyaratan radius tekuk minimum lapangan; kemudian Pastikan kompatibilitas penyambungan lintas standar.</li><li>Titik kendali utama: G.655 (NZ-DSF) dipakai pada jaringan jarak jauh legacy tahan FWM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G.652D adalah standar serba guna tulang punggung dan metro; G.655 (NZ-DSF) dipakai pada jaringan jarak jauh legacy tahan FWM; G.657 dioptimalkan tahan tekuk rapat untuk akses FTTH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek persyaratan radius tekuk minimum lapangan; 2. Cek nilai dispersi kromatik di $1.550\text{ nm}$ dan ketersediaan DCF; 3. Pastikan kompatibilitas penyambungan lintas standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jaringan FTTH perkotaan berliku sepanjang $5\text{ km}$, standar ITU-T mana yang paling direkomendasikan? <em>Kunci singkat:</em> G.657 (A1/A2/B3) karena tahan tekuk tajam di dinding dan tetap kompatibel dengan G.652D. <em>Latihan:</em> Standar mana paling umum untuk tulang punggung koheren modern?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan parameter utama ITU-T tanpa membahas isi dokumen resmi secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemantauan proaktif kesehatan serat dengan Remote Fiber Test System (RFTS)</em>, uraian ini membuka jalan menuju <em>Standar serat ultra-low-loss G.654 untuk kabel bawah laut</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih G.655 secara acak untuk jaringan akses FTTH jarak pendek.</p>

  </details>

  <details>
  <summary><h3>B. Standar serat ultra-low-loss G.654 untuk kabel bawah laut</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana inti pure-silica menurunkan atenuasi hingga $\sim 0{,}15\text{ dB/km}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana inti pure-silica menurunkan atenuasi hingga $\sim 0{,}15\text{ dB/km}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Standar serat ultra-low-loss G.654 untuk kabel bawah laut.</li><li>Alur verifikasi teknis: Evaluasi penghematan jumlah repeater penguat bawah laut; kemudian Bandingkan total biaya kabel terhadap pengurangan penguat.</li><li>Langkah penentuan akhir: Bandingkan total biaya kabel terhadap pengurangan penguat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat G.654 menghilangkan dopan germanium dari inti dan memperbesar $A_{eff}$ ($>110\,\mu\text{m}^2$) sehingga memangkas rugi Rayleigh sekaligus menekan efek nonlinear untuk bentang lintas samudra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi penghematan jumlah repeater penguat bawah laut; 2. Periksa kompatibilitas panjang gelombang cutoff ($\sim 1.530\text{ nm}$); 3. Bandingkan total biaya kabel terhadap pengurangan penguat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan atenuasi dari $0{,}20$ menjadi $0{,}15\text{ dB/km}$ pada bentang $6.000\text{ km}$ menghemat berapa dB total? <em>Kunci singkat:</em> $6.000 \times 0{,}05 = 300\text{ dB}$ (memangkas puluhan repeater mahal!). <em>Latihan:</em> Mengapa G.654 tidak cocok digunakan di jendela $1.310\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keuntungan G.654 tanpa membahas rekayasa pelindung kabel laut.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perbandingan ringkas G.652D, G.655, dan G.657</em> dengan penerapan di <em>Evaluasi performa OM1–OM5 pada aplikasi pusat data</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua serat G.654 dapat langsung bekerja single-mode di $1.310\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi performa OM1–OM5 pada aplikasi pusat data</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan batas jarak dan bandwidth modal tiap generasi serat multimode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan batas jarak dan bandwidth modal tiap generasi serat multimode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Evaluasi performa OM1–OM5 pada aplikasi pusat data.</li><li>Alur verifikasi teknis: Tentukan kecepatan dan jarak antar-rak; kemudian Hindari mencampur inti $62{,}5\,\mu\text{m}$ dengan $50\,\mu\text{m}$.</li><li>Titik kendali utama: OM3 ($2.000\text{ MHz}\cdot\text{km}$), OM4 ($4.700\text{ MHz}\cdot\text{km}$), dan OM5 (wideband SWDM) mendukung 10G hingga 400G jarak pendek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OM1 ($62{,}5\,\mu\text{m}$) dan OM2 ($50\,\mu\text{m}$) hanya cocok untuk kecepatan lama; OM3 ($2.000\text{ MHz}\cdot\text{km}$), OM4 ($4.700\text{ MHz}\cdot\text{km}$), dan OM5 (wideband SWDM) mendukung 10G hingga 400G jarak pendek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kecepatan dan jarak antar-rak; 2. Pilih OM4 atau OM5 untuk tautan $100\text{G/400G}$ pendek; 3. Hindari mencampur inti $62{,}5\,\mu\text{m}$ dengan $50\,\mu\text{m}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio bandwidth modal efektif OM4 ($4.700$) terhadap OM3 ($2.000$). <em>Kunci singkat:</em> $4.700 / 2.000 = 2{,}35$ kali lebih lebar. <em>Latihan:</em> Apa keunggulan utama OM5 dibanding OM4?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tabel perbandingan OM tanpa membahas spesifikasi konektor MPO/MTP.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Standar serat ultra-low-loss G.654 untuk kabel bawah laut</em> agar siap dipakai pada analisis <em>Pengaruh toleransi diameter $MFD$ dan atenuasi terhadap pemilihan vendor</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan patch cord OM1 oranye ke jaringan rak OM4 aqua sehingga rugi dan dispersi melonjak.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh toleransi diameter $MFD$ dan atenuasi terhadap pemilihan vendor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan datasheet antar-produsen secara objektif berbasis batas kasus terburuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan datasheet antar-produsen secara objektif berbasis batas kasus terburuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh toleransi diameter $MFD$ dan atenuasi terhadap pemilihan vendor.</li><li>Alur verifikasi teknis: Tarik seluruh angka maksimum (worst-case) dari minimal dua vendor; kemudian Verifikasi kesesuaian sertifikat uji pabrik.</li><li>Titik kendali utama: bandingkan nilai maksimum terjamin untuk atenuasi ($\text{dB/km}$), PMD ($\text{ps}/\sqrt{\text{km}}$), dan rentang toleransi $MFD$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangan hanya membaca nilai tipikal brosur; bandingkan nilai maksimum terjamin untuk atenuasi ($\text{dB/km}$), PMD ($\text{ps}/\sqrt{\text{km}}$), dan rentang toleransi $MFD$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik seluruh angka maksimum (worst-case) dari minimal dua vendor; 2. Hitung anggaran daya dan dispersi ulang memakai angka terburuk; 3. Verifikasi kesesuaian sertifikat uji pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Vendor A menjanjikan atenuasi maks $0{,}21\text{ dB/km}$, Vendor B maks $0{,}25\text{ dB/km}$. Pada jarak $100\text{ km}$, berapa selisih margin daya terjamin? <em>Kunci singkat:</em> $4{,}0\text{ dB}$ lebih besar pada Vendor A. <em>Latihan:</em> Berapa tambahan jarak kira-kira yang bisa diperoleh dari selisih $4{,}0\text{ dB}$ tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi datasheet teknis tanpa membahas negosiasi harga kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi performa OM1–OM5 pada aplikasi pusat data</em> utuh, parameter di sini diteruskan ke <em>Kesiapan infrastruktur kabel untuk migrasi kecepatan dekade berikutnya</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jaringan batas kritis menggunakan angka tipikal pemasaran alih-alih spesifikasi maksimum terjamin.</p>

  </details>

  <details>
  <summary><h3>E. Kesiapan infrastruktur kabel untuk migrasi kecepatan dekade berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih serat dengan cadangan kinerja agar investasi sipil bertahan puluhan tahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih serat dengan cadangan kinerja agar investasi sipil bertahan puluhan tahun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kesiapan infrastruktur kabel untuk migrasi kecepatan dekade berikutnya.</li><li>Alur verifikasi teknis: Hitung rasio biaya kaca serat terhadap biaya galian sipil; kemudian Sediakan serat cadangan (dark fiber) di dalam satu kabel.</li><li>Titik kendali utama: memilih serat modern rendah PMD dan low-water-peak melindungi investasi untuk upgrade 10G ke 400G/800G.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya terbesar jaringan serat adalah pekerjaan sipil galian/tiang ($70\text{–}80\%$ total); memilih serat modern rendah PMD dan low-water-peak melindungi investasi untuk upgrade 10G ke 400G/800G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio biaya kaca serat terhadap biaya galian sipil; 2. Pilih spesifikasi terbaik yang masuk akal (G.652D/G.657); 3. Sediakan serat cadangan (dark fiber) di dalam satu kabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya galian Rp 80 juta/km dan beda harga kabel $24$-core ke $48$-core hanya Rp 4 juta/km, berapa persen tambahan biaya total untuk menggandakan kapasitas? <em>Kunci singkat:</em> $4 / 80 = 5\%$ saja! <em>Latihan:</em> Mengapa memasang kabel berkapasitas lebih banyak sejak awal jauh lebih murah daripada menggali ulang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perencanaan kapasitas masa depan tanpa membahas proyeksi ekonomi telekomunikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengaruh toleransi diameter $MFD$ dan atenuasi terhadap pemilihan vendor</em> dan mendasari keputusan pada <em>Protokol lengkap merancang tautan serat optik tahan masa depan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghemat beberapa persen harga kaca serat sehingga terpaksa menggali ulang jalan beberapa tahun kemudian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Akhir dan Evaluasi Komprehensif Atenuasi-Dispersi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Akhir dan Evaluasi Komprehensif Atenuasi-Dispersi melalui rangkaian materi: Protokol lengkap merancang tautan serat optik tahan masa depan, Soal evaluasi terpadu 1: Anggaran daya + batas dispersi tautan 10G, Soal evaluasi terpadu 2: Diagnosa gabungan hasil OTDR dan power meter, Persiapan data batas tautan sebagai masukan desain komponen aktif (Buku 21), Penutup Buku 20: Memahami batas propagasi pasif serat optik, Lampiran konversi cepat dB, dBm, $\text{ps/nm}$, dan $\beta_2$.</p>

  <details>
  <summary><h3>A. Protokol lengkap merancang tautan serat optik tahan masa depan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan seluruh tahapan perencanaan mulai dari pemilihan serat hingga uji terima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh tahapan perencanaan mulai dari pemilihan serat hingga uji terima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Protokol lengkap merancang tautan serat optik tahan masa depan.</li><li>Alur verifikasi teknis: Jalankan kalkulasi anggaran daya dan dispersi berdampingan; kemudian Dokumentasikan seluruh parameter untuk tim operasional.</li><li>Langkah penentuan akhir: Dokumentasikan seluruh parameter untuk tim operasional.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan baku: definisikan laju bit & jarak, pilih standar serat ITU-T, susun link power budget (dengan margin), susun rise-time/dispersion budget, cek nonlinearitas/overload, lalu verifikasi OLTS & OTDR dua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan kalkulasi anggaran daya dan dispersi berdampingan; 2. Verifikasi margin keamanan $\ge 3\text{ dB}$ dan penalti dispersi terkendali; 3. Dokumentasikan seluruh parameter untuk tim operasional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebutkan tiga pengecekan wajib sebelum menyalakan laser pada tautan baru jarak panjang. <em>Kunci singkat:</em> Kebersihan seluruh konektor, kecocokan daya terima terhadap sensitivitas & overload, serta hasil OTDR bebas tekukan tajam. <em>Latihan:</em> Langkah mana yang paling sering terlewat pada proyek terburu-buru?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum seluruh urutan desain Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kesiapan infrastruktur kabel untuk migrasi kecepatan dekade berikutnya</em>, uraian ini membuka jalan menuju <em>Soal evaluasi terpadu 1: Anggaran daya + batas dispersi tautan 10G</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati perhitungan dispersi atau uji OTDR dua arah sebelum layanan pelanggan aktif.</p>

  </details>

  <details>
  <summary><h3>B. Soal evaluasi terpadu 1: Anggaran daya + batas dispersi tautan 10G</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan seluruh rumus inti Buku 20 dalam satu skenario numerik nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan seluruh rumus inti Buku 20 dalam satu skenario numerik nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Soal evaluasi terpadu 1: Anggaran daya + batas dispersi tautan 10G.</li><li>Alur verifikasi teknis: Hitung total rugi jalur termasuk konektor, splice, dan margin $3\text{ dB}$; kemudian Putuskan lulus atau perlu kompensasi/penguat.</li><li>Langkah penentuan akhir: Putuskan lulus atau perlu kompensasi/penguat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi terpadu memeriksa apakah modul transceiver tertentu memenuhi jarak target baik dari sisi redaman daya maupun pelebaran pulsa dispersi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total rugi jalur termasuk konektor, splice, dan margin $3\text{ dB}$; 2. Hitung $|D| \cdot L$ dan $DGD$; 3. Putuskan lulus atau perlu kompensasi/penguat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan $60\text{ km}$ G.652D ($0{,}22\text{ dB/km}$, $D = 17$, $PMD = 0{,}1$), $4$ konektor ($0{,}5$), $12$ splice ($0{,}1$), margin $3\text{ dB}$. Hitung total rugi dan total dispersi. <em>Kunci singkat:</em> Rugi $= 13{,}2 + 2{,}0 + 1{,}2 + 3{,}0 = 19{,}4\text{ dB}$; dispersi $= 1.020\text{ ps/nm}$; $DGD \approx 0{,}77\text{ ps}$. <em>Latihan:</em> Apakah modul dengan anggaran $22\text{ dB}$ dan toleransi $800\text{ ps/nm}$ lulus?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji sintesis seluruh hitungan utama Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Protokol lengkap merancang tautan serat optik tahan masa depan</em> dengan penerapan di <em>Soal evaluasi terpadu 2: Diagnosa gabungan hasil OTDR dan power meter</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab lulus hanya karena rugi $19{,}4\text{ dB} \le 22\text{ dB}$ sambil melupakan dispersi $1.020 > 800\text{ ps/nm}$.</p>

  </details>

  <details>
  <summary><h3>C. Soal evaluasi terpadu 2: Diagnosa gabungan hasil OTDR dan power meter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan logika troubleshooting dual-wavelength untuk mengisolasi gangguan nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan logika troubleshooting dual-wavelength untuk mengisolasi gangguan nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Soal evaluasi terpadu 2: Diagnosa gabungan hasil OTDR dan power meter.</li><li>Alur verifikasi teknis: Bandingkan total rugi OLTS dengan angka baseline; kemudian Bandingkan selisih rugi $1.310$ vs $1.550\text{ nm}$ di titik tersebut.</li><li>Langkah penentuan akhir: Bandingkan selisih rugi $1.310$ vs $1.550\text{ nm}$ di titik tersebut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan pembacaan daya total OLTS dengan grafik OTDR dua arah di $1.310$ dan $1.550\text{ nm}$ memungkinkan teknisi membedakan konektor kotor, splice jelek, dan macrobend secara tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan total rugi OLTS dengan angka baseline; 2. Gunakan OTDR untuk menemukan jarak titik rugi berlebih; 3. Bandingkan selisih rugi $1.310$ vs $1.550\text{ nm}$ di titik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>OLTS mencatat kenaikan rugi $+3{,}0\text{ dB}$ di $1.550\text{ nm}$ namun hanya $+0{,}3\text{ dB}$ di $1.310\text{ nm}$. Apa langkah perbaikan pertama yang harus dicari di lapangan? <em>Kunci singkat:</em> Cari tekukan makro (macrobend) pada kabel atau di dalam kotak sambungan, bukan membersihkan ujung konektor. <em>Latihan:</em> Bagaimana ciri bila masalahnya adalah ujung konektor tergores?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji kemampuan diagnosa lapangan terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Soal evaluasi terpadu 1: Anggaran daya + batas dispersi tautan 10G</em> agar siap dipakai pada analisis <em>Persiapan data batas tautan sebagai masukan desain komponen aktif (Buku 21)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan acak tanpa melihat perbandingan dua panjang gelombang.</p>

  </details>

  <details>
  <summary><h3>D. Persiapan data batas tautan sebagai masukan desain komponen aktif (Buku 21)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan hasil Buku 20 menjadi spesifikasi target bagi pemancar, penguat, dan detektor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan hasil Buku 20 menjadi spesifikasi target bagi pemancar, penguat, dan detektor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persiapan data batas tautan sebagai masukan desain komponen aktif (Buku 21).</li><li>Alur verifikasi teknis: Catat panjang gelombang pita operasi (O/C/L-band); kemudian Tentukan target kecepatan dan jenis modulasi yang dibutuhkan.</li><li>Titik kendali utama: dispersi menentukan pilihan modulator eksternal (EML/MZM).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi jalur menentukan daya laser dan penguatan (gain) EDFA; dispersi menentukan pilihan modulator eksternal (EML/MZM); sedangkan sensitivitas penerima menentukan pemilihan PIN vs APD di Buku 21.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat panjang gelombang pita operasi (O/C/L-band); 2. Tentukan rugi per span yang harus dipulihkan penguat; 3. Tentukan target kecepatan dan jenis modulasi yang dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu span $100\text{ km}$ memiliki rugi total $22\text{ dB}$, berapa penguatan (gain) minimum penguat optik EDFA untuk memulihkan daya kembali ke tingkat awal? <em>Kunci singkat:</em> $22\text{ dB}$. <em>Latihan:</em> Mengapa noise figure (NF) penguat menjadi sangat krusial saat beberapa EDFA dipasang berantai?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghubungkan Buku 20 langsung ke perancangan perangkat aktif Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Soal evaluasi terpadu 2: Diagnosa gabungan hasil OTDR dan power meter</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 20: Memahami batas propagasi pasif serat optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih penguat berdaya besar tanpa mempertimbangkan akumulasi derau ASE.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 20: Memahami batas propagasi pasif serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum pencapaian kompetensi Buku 20 sebelum memasuki seri komponen fotonik aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum pencapaian kompetensi Buku 20 sebelum memasuki seri komponen fotonik aktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup Buku 20: Memahami batas propagasi pasif serat optik.</li><li>Alur verifikasi teknis: Tinjau ulang lembar rumus utama Bab 12B; kemudian Lanjutkan langsung ke Buku 21 (*Komponen Fotonik*).</li><li>Langkah penentuan akhir: Lanjutkan langsung ke Buku 21 (*Komponen Fotonik*).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembaca kini mampu menghitung, mengukur, mengkompensasi, dan mendiagnosis seluruh mekanisme atenuasi dan dispersi pada serat optik secara akurat dan profesional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang lembar rumus utama Bab 12B; 2. Simpan studi kasus G.652D/G.657/OM4 sebagai referensi kerja; 3. Lanjutkan langsung ke Buku 21 (*Komponen Fotonik*).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kata kunci utama apa yang merangkum seluruh isi Buku 20 sebagai pengantar Buku 21? <em>Kunci singkat:</em> Rugi daya (atenuasi) dan pelebaran pulsa (dispersi). <em>Latihan:</em> Sebutkan $1$ jenis komponen aktif di Buku 21 yang mengatasi masing-masing masalah tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 20 dan mengantarkan langsung ke Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Persiapan data batas tautan sebagai masukan desain komponen aktif (Buku 21)</em> dan mendasari keputusan pada <em>Lampiran konversi cepat dB, dBm, $\text{ps/nm}$, dan $\beta_2$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan margin sistem dalam aplikasi lapangan nyata.</p>

  </details>

  <details>
  <summary><h3>F. Lampiran konversi cepat dB, dBm, $\text{ps/nm}$, dan $\beta_2$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyediakan panduan konversi praktis agar bebas kesalahan satuan dalam perancangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan panduan konversi praktis agar bebas kesalahan satuan dalam perancangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lampiran konversi cepat dB, dBm, $\text{ps/nm}$, dan $\beta_2$.</li><li>Alur verifikasi teknis: Gunakan patokan cepat $+3\text{ dB} = 2\times$ dan $+10\text{ dB} = 10\times$ untuk cek mental; kemudian Pastikan semua satuan konsisten sebelum menghitung.</li><li>Langkah penentuan akhir: Pastikan semua satuan konsisten sebelum menghitung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi inti: $P_{dBm} = 10\log_{10}(P_{mW})$, $+3\text{ dB} \approx 2\times$, $+10\text{ dB} = 10\times$, $\alpha_{dB} = 4{,}343\alpha_{lin}$, dan di $1.550\text{ nm}$ berlaku $\beta_2\text{ (ps}^2/\text{km)} \approx -1{,}276 \cdot D\text{ (ps/(nm}\cdot\text{km))}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan patokan cepat $+3\text{ dB} = 2\times$ dan $+10\text{ dB} = 10\times$ untuk cek mental; 2. Verifikasi faktor $-1{,}276$ hanya berlaku di sekitar $\lambda = 1.550\text{ nm}$; 3. Pastikan semua satuan konsisten sebelum menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\beta_2$ untuk serat $D = +17\text{ ps/(nm}\cdot\text{km)}$ di $1.550\text{ nm}$ menggunakan faktor $-1{,}276$. <em>Kunci singkat:</em> $-1{,}276 \times 17 \approx -21{,}7\text{ ps}^2/\text{km}$. <em>Latihan:</em> Berapa mW daya yang setara dengan $+13\text{ dBm}$ ($+10 + 3\text{ dBm}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab lampiran ini mengakhiri seluruh Buku 20 dengan panduan konversi satuan praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 20: Memahami batas propagasi pasif serat optik</em> ke tahap perancangan akhir. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur faktor $-1{,}276$ untuk panjang gelombang lain selain $1.550\text{ nm}$.</p>

  </details>

</details>
