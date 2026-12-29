<h1>Serat Optik: Pandu Gelombang dan Mode Transmisi</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan bahasan pada fisika pemanduan cahaya di dalam serat optik: optika sinar dan TIR, apertur numerik, pandu gelombang planar dan silinder, fungsi Bessel dan mode LP, profil graded-index, penyambungan dan rugi kopel, fabrikasi preform, birefringence dan PMF, fotonika terintegrasi/PCF, pengukuran parameter mode, kopler pasif FBT/AWG, mode hibrida vektor, pengantar nonlinearitas, SDM (MCF/FMF), sensor FBG, serat khusus, serta studi kasus. Pembahasan rinci atenuasi dan dispersi berada di Buku 20, sedangkan detektor/modulator/penguat berada di Buku 21.</p>

<p><strong>Rujukan Utama:</strong> Saleh, B. E. A. &amp; Teich, M. C. (2019) <em>Fundamentals of Photonics</em> (3rd ed., John Wiley &amp; Sons); Agrawal, G. P. (2021) <em>Fiber-Optic Communication Systems</em> (5th ed., John Wiley &amp; Sons); Hecht, E. (2017) <em>Optics</em> (5th ed., Pearson).</p>

<details>
<summary><h2>Bab 1: Ruang Lingkup Fotonika dan Pandu Gelombang Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ruang Lingkup Fotonika dan Pandu Gelombang Optik melalui rangkaian materi: Prinsip dasar pemanduan cahaya di dalam serat optik, Sejarah dan jendela panjang gelombang komunikasi optik, Klasifikasi serat: step-index, graded-index, multimode, dan single-mode, Perbedaan pendekatan optika sinar, gelombang skalar, dan elektromagnetik, Aplikasi industri: telekomunikasi, sensor serat, dan pencahayaan medis.</p>

  <details>
  <summary><h3>A. Prinsip dasar pemanduan cahaya di dalam serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana perbedaan indeks bias inti dan selubung mengurung cahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana perbedaan indeks bias inti dan selubung mengurung cahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip dasar pemanduan cahaya di dalam serat optik.</li><li>Alur verifikasi teknis: Bandingkan nilai indeks bias $n_1$ dan $n_2$; dilanjutkan Pastikan syarat $n_1 > n_2$ terpenuhi.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira cahaya terpandu akibat cermin logam di dinding luar serat, bukan pemantulan internal total.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat optik terdiri atas inti (core) berindeks bias $n_1$ yang dikelilingi selubung (cladding) berindeks bias sedikit lebih rendah $n_2 < n_1$ serta jaket pelindung polimer di luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai indeks bias $n_1$ dan $n_2$; 2. Pastikan syarat $n_1 > n_2$ terpenuhi; 3. Evaluasi peran lapisan jaket penyangga untuk ketahanan mekanis tanpa mengganggu pemanduan optik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat silika memiliki $n_1 = 1{,}48$ dan $n_2 = 1{,}46$. Hitung beda indeks bias relatif $\Delta = (n_1 - n_2)/n_1$. <em>Kunci singkat:</em> $\Delta = 0{,}02 / 1{,}48 \approx 0{,}0135$ ($1{,}35\%$). <em>Latihan:</em> Hitung $\Delta$ bila $n_2 = 1{,}475$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi pada struktur dasar serat optik tanpa membahas redaman absorpsi kimia (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Sejarah dan jendela panjang gelombang komunikasi optik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cahaya terpandu akibat cermin logam di dinding luar serat, bukan pemantulan internal total.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah dan jendela panjang gelombang komunikasi optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan tiga jendela panjang gelombang utama ($850$, $1.310$, dan $1.550\text{ nm}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga jendela panjang gelombang utama ($850$, $1.310$, dan $1.550\text{ nm}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sejarah dan jendela panjang gelombang komunikasi optik.</li><li>Alur verifikasi teknis: Identifikasi panjang gelombang operasi $\lambda$ pada sistem target; dilanjutkan Hubungkan $\lambda$ dengan frekuensi optik $\nu = c/\lambda$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan sumber $850\text{ nm}$ pada serat single-mode jarak jauh sehingga mode ganda dan rugi tinggi muncul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengembangan serat silika berrugi ultra-rendah mendorong penggunaan jendela $850\text{ nm}$ (jarak pendek multimode), $1.310\text{ nm}$ (dispersi kromatik nol), dan $1.550\text{ nm}$ (atenuasi terendah sekitar $0{,}2\text{ dB/km}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi panjang gelombang operasi $\lambda$ pada sistem target; 2. Hubungkan $\lambda$ dengan frekuensi optik $\nu = c/\lambda$; 3. Tentukan jenis serat yang cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi optik pembawa pada jendela $\lambda = 1.550\text{ nm}$ ($c = 3 \times 10^8\text{ m/s}$). <em>Kunci singkat:</em> $\nu = (3 \times 10^8) / (1{,}55 \times 10^{-6}) \approx 193{,}5\text{ THz}$. <em>Latihan:</em> Hitung frekuensi pada jendela $\lambda = 1.310\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas jendela spektrum dasar tanpa menguraikan fisika penguat EDFA (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip dasar pemanduan cahaya di dalam serat optik</em> dengan penerapan di <em>Klasifikasi serat: step-index, graded-index, multimode, dan single-mode</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sumber $850\text{ nm}$ pada serat single-mode jarak jauh sehingga mode ganda dan rugi tinggi muncul.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi serat: step-index, graded-index, multimode, dan single-mode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan profil indeks bias dan ukuran diameter inti masing-masing kelas serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan profil indeks bias dan ukuran diameter inti masing-masing kelas serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi serat: step-index, graded-index, multimode, dan single-mode.</li><li>Alur verifikasi teknis: Bandingkan profil $n(r)$ konstan (step) terhadap parabolik (graded); dilanjutkan Cocokkan diameter inti dengan kebutuhan jarak dan laju bit.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyambung langsung serat multimode $62{,}5\,\mu\text{m}$ ke single-mode $9\,\mu\text{m}$ tanpa mempertimbangkan rugi kopel besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat multimode memiliki inti lebar ($50$ atau $62{,}5\,\mu\text{m}$) yang mendukung banyak mode; serat single-mode berinti sempit ($8\text{–}9\,\mu\text{m}$) hanya merambatkan satu mode fundamental sehingga bebas dispersi intermodal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan profil $n(r)$ konstan (step) terhadap parabolik (graded); 2. Cocokkan diameter inti dengan kebutuhan jarak dan laju bit; 3. Pilih standar ITU-T relevan (misal G.652).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa rasio luas penampang inti serat multimode $50\,\mu\text{m}$ terhadap serat single-mode $9\,\mu\text{m}$? <em>Kunci singkat:</em> $(50/9)^2 \approx 30{,}9$ kali lebih luas. <em>Latihan:</em> Hitung rasio luas untuk inti $62{,}5\,\mu\text{m}$ terhadap $9\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas klasifikasi geometri serat tanpa membahas perhitungan dispersi modal rinci (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sejarah dan jendela panjang gelombang komunikasi optik</em> agar siap dipakai pada analisis <em>Perbedaan pendekatan optika sinar, gelombang skalar, dan elektromagnetik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung langsung serat multimode $62{,}5\,\mu\text{m}$ ke single-mode $9\,\mu\text{m}$ tanpa mempertimbangkan rugi kopel besar.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan pendekatan optika sinar, gelombang skalar, dan elektromagnetik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih model analisis tepat sesuai rasio diameter inti terhadap panjang gelombang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model analisis tepat sesuai rasio diameter inti terhadap panjang gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan pendekatan optika sinar, gelombang skalar, dan elektromagnetik.</li><li>Alur verifikasi teknis: Hitung rasio $a/\lambda$ dari geometri inti dan panjang gelombang; dilanjutkan Gunakan ray optics untuk intuisi cepat pada multimode.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menerapkan persamaan pantulan sinar geometri polos untuk menghitung diameter spot mode Gaussian single-mode.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $a \gg \lambda$, optika sinar (Snellius dan TIR) cukup akurat; ketika $a \sim \lambda$ seperti pada single-mode, persamaan Maxwell dan fungsi Bessel wajib dipakai untuk mendeskripsikan mode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio $a/\lambda$ dari geometri inti dan panjang gelombang; 2. Gunakan ray optics untuk intuisi cepat pada multimode; 3. Gunakan teori gelombang/Maxwell untuk pola medan dan cutoff.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat single-mode $a = 4{,}5\,\mu\text{m}$ dan $\lambda = 1{,}55\,\mu\text{m}$, hitung rasio $a/\lambda$. <em>Kunci singkat:</em> $a/\lambda \approx 2{,}9$ (terlalu kecil bagi optika sinar murni, wajib memakai analisis gelombang). <em>Latihan:</em> Bandingkan dengan serat multimode $a = 25\,\mu\text{m}$ pada $\lambda = 0{,}85\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan pemilihan model teoritis tanpa menurunkan solusi vektor Maxwell penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Klasifikasi serat: step-index, graded-index, multimode, dan single-mode</em> utuh, parameter di sini diteruskan ke <em>Aplikasi industri: telekomunikasi, sensor serat, dan pencahayaan medis</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan pantulan sinar geometri polos untuk menghitung diameter spot mode Gaussian single-mode.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi industri: telekomunikasi, sensor serat, dan pencahayaan medis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan karakteristik pandu gelombang dengan kebutuhan aplikasi nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan karakteristik pandu gelombang dengan kebutuhan aplikasi nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Aplikasi industri: telekomunikasi, sensor serat, dan pencahayaan medis.</li><li>Alur verifikasi teknis: Tentukan apakah serat berfungsi membawa informasi, penginderaan, atau daya tinggi; dilanjutkan Cocokkan persyaratan ukuran inti dan ketahanan tekuk.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan serat telekomunikasi standar berinti kecil untuk mengirim daya laser pulsa megawatt tanpa memperhatikan ambang rusak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain tulang punggung internet lintas samudra, serat optik digunakan untuk sensor regangan/suhu Bragg grating, endoskop medis, giroskop optik, serta pengiriman daya laser industri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah serat berfungsi membawa informasi, penginderaan, atau daya tinggi; 2. Cocokkan persyaratan ukuran inti dan ketahanan tekuk; 3. Pilih spesifikasi selubung luar sesuai lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal cahaya merambat dalam silika ($n \approx 1{,}46$) sejauh $100\text{ km}$. Hitung waktu tempuhnya. <em>Kunci singkat:</em> $v = c/n \approx 2{,}05 \times 10^8\text{ m/s}$; $t = 10^5 / (2{,}05 \times 10^8) \approx 0{,}487\text{ ms}$. <em>Latihan:</em> Berapa waktu tempuh sinyal sejauh $1.000\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan aplikasi luas serat optik tanpa membahas desain protokol jaringan TCP/IP.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbedaan pendekatan optika sinar, gelombang skalar, dan elektromagnetik</em> dan mendasari keputusan pada <em>Hukum Snellius dan indeks bias efektif medium dielektrik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan serat telekomunikasi standar berinti kecil untuk mengirim daya laser pulsa megawatt tanpa memperhatikan ambang rusak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Optika Sinar, Hukum Snellius, dan Pemantulan Internal Total</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Optika Sinar, Hukum Snellius, dan Pemantulan Internal Total melalui rangkaian materi: Hukum Snellius dan indeks bias efektif medium dielektrik, Sudut kritis ($\theta_c$) dan syarat pemantulan internal total (TIR), Apertur numerik (NA) dan sudut penerimaan maksimum ($\theta_a$), Sinar meridional versus sinar miring (skew rays), Pantulan Fresnel pada ujung serat dan rugi sambungan udara.</p>

  <details>
  <summary><h3>A. Hukum Snellius dan indeks bias efektif medium dielektrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung sudut bias saat cahaya melintasi batas dua medium berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut bias saat cahaya melintasi batas dua medium berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hukum Snellius dan indeks bias efektif medium dielektrik.</li><li>Alur verifikasi teknis: Gambar garis normal tepat di titik datang; dilanjutkan Masukkan nilai $n_1, n_2$, dan $\theta_1$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengukur sudut datang terhadap permukaan antarmuka, bukan terhadap garis normal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Snellius $n_1 \sin\theta_1 = n_2 \sin\theta_2$ menyatakan hubungan sinus sudut datang dan bias terhadap garis normal bidang antarmuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar garis normal tepat di titik datang; 2. Masukkan nilai $n_1, n_2$, dan $\theta_1$; 3. Selesaikan $\theta_2 = \arcsin((n_1/n_2)\sin\theta_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya datang dari udara ($n_1 = 1{,}00$) ke ujung silika ($n_2 = 1{,}48$) dengan sudut $\theta_1 = 15^\circ$. Hitung $\theta_2$. <em>Kunci singkat:</em> $\sin\theta_2 = \sin(15^\circ)/1{,}48 \approx 0{,}1749 \Rightarrow \theta_2 \approx 10{,}1^\circ$. <em>Latihan:</em> Hitung $\theta_2$ jika $\theta_1 = 30^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembiasan isotrop tanpa membahas birefringence kristal anisotrop.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Aplikasi industri: telekomunikasi, sensor serat, dan pencahayaan medis</em>, uraian ini membuka jalan menuju <em>Sudut kritis ($\theta_c$) dan syarat pemantulan internal total (TIR)</em>. <em>Sumber:</em> Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut datang terhadap permukaan antarmuka, bukan terhadap garis normal.</p>

  </details>

  <details>
  <summary><h3>B. Sudut kritis ($\theta_c$) dan syarat pemantulan internal total (TIR)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan batas sudut minimum agar seluruh energi cahaya dipantulkan ke dalam inti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas sudut minimum agar seluruh energi cahaya dipantulkan ke dalam inti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sudut kritis ($\theta_c$) dan syarat pemantulan internal total (TIR).</li><li>Alur verifikasi teknis: Verifikasi kondisi $n_1 > n_2$; dilanjutkan Hitung rasio $n_2/n_1$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menganggap TIR dapat terjadi saat cahaya datang dari selubung ($n_2$) menuju inti ($n_1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TIR terjadi hanya saat cahaya bergerak dari medium lebih rapat ($n_1$) ke kurang rapat ($n_2$) dengan sudut datang $\theta_1 \ge \theta_c = \arcsin(n_2/n_1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kondisi $n_1 > n_2$; 2. Hitung rasio $n_2/n_1$; 3. Ambil nilai $\arcsin$ untuk mendapatkan $\theta_c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inti silika $n_1 = 1{,}48$ dan selubung $n_2 = 1{,}46$. Hitung sudut kritis $\theta_c$. <em>Kunci singkat:</em> $\theta_c = \arcsin(1{,}46/1{,}48) = \arcsin(0{,}9865) \approx 80{,}6^\circ$. <em>Latihan:</em> Hitung $\theta_c$ untuk antarmuka silika-udara ($n_2 = 1{,}00$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sudut kritis batas datar ideal tanpa membahas efek Goos-Hanchen.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Hukum Snellius dan indeks bias efektif medium dielektrik</em> dengan penerapan di <em>Apertur numerik (NA) dan sudut penerimaan maksimum ($\theta_a$)</em>. <em>Sumber:</em> Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap TIR dapat terjadi saat cahaya datang dari selubung ($n_2$) menuju inti ($n_1$).</p>

  </details>

  <details>
  <summary><h3>C. Apertur numerik (NA) dan sudut penerimaan maksimum ($\theta_a$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kapasitas penangkapan cahaya serat optik dari udara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas penangkapan cahaya serat optik dari udara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Apertur numerik (NA) dan sudut penerimaan maksimum ($\theta_a$).</li><li>Alur verifikasi teknis: Hitung $NA = \sqrt{n_1^2 - n_2^2}$; dilanjutkan Bagi dengan $n_0$ medium luar ($1{,}0$ untuk udara).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan sudut penuh kerucut ($2\theta_a$) pada rumus $\sin\theta_a = NA$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apertur numerik $NA = n_0 \sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1 \sqrt{2\Delta}$ mendefinisikan kerucut sudut penerimaan maksimum agar sinar tetap terpandu TIR di inti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $NA = \sqrt{n_1^2 - n_2^2}$; 2. Bagi dengan $n_0$ medium luar ($1{,}0$ untuk udara); 3. Hitung setengah sudut kerucut $\theta_a = \arcsin(NA/n_0)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat memiliki $n_1 = 1{,}48$ dan $n_2 = 1{,}46$. Hitung $NA$ dan sudut penerimaan $\theta_a$ di udara. <em>Kunci singkat:</em> $NA = \sqrt{1{,}48^2 - 1{,}46^2} = \sqrt{0{,}0588} \approx 0{,}242$; $\theta_a = \arcsin(0{,}242) \approx 14{,}0^\circ$. <em>Latihan:</em> Berapa $\theta_a$ jika ujung serat tercelup air ($n_0 = 1{,}33$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas NA geometri sinar meridional tanpa membahas sinar miring (skew rays).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sudut kritis ($\theta_c$) dan syarat pemantulan internal total (TIR)</em> agar siap dipakai pada analisis <em>Sinar meridional versus sinar miring (skew rays)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut penuh kerucut ($2\theta_a$) pada rumus $\sin\theta_a = NA$.</p>

  </details>

  <details>
  <summary><h3>D. Sinar meridional versus sinar miring (skew rays)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan lintasan sinar melewati sumbu pusat serat dari lintasan heliks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lintasan sinar melewati sumbu pusat serat dari lintasan heliks.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sinar meridional versus sinar miring (skew rays).</li><li>Alur verifikasi teknis: Identifikasi apakah vektor sinar terletak pada bidang yang memuat sumbu serat; dilanjutkan Gunakan NA standar untuk sinar meridional.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira semua sinar di luar kerucut meridional langsung lenyap seketika di centimeter pertama serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinar meridional selalu memotong sumbu pusat serat dan membentuk pola zig-zag bidang; sinar miring tidak memotong sumbu sehingga membentuk lintasan heliks spiral dengan sudut penerimaan lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah vektor sinar terletak pada bidang yang memuat sumbu serat; 2. Gunakan NA standar untuk sinar meridional; 3. Evaluasi kontribusi kebocoran sinar miring pada serat pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah serat memiliki $NA = 0{,}20$, untuk sinar miring dengan sudut proyeksi azimut $\gamma = 60^\circ$, batas penerimaan menjadi $NA / \cos\gamma$. Hitung nilainya. <em>Kunci singkat:</em> $0{,}20 / 0{,}50 = 0{,}40$. <em>Latihan:</em> Mengapa sinar miring berpotensi menjadi mode bocor (leaky mode)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada klasifikasi sinar 3D tanpa membahas analisis ray-tracing numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Apertur numerik (NA) dan sudut penerimaan maksimum ($\theta_a$)</em> utuh, parameter di sini diteruskan ke <em>Pantulan Fresnel pada ujung serat dan rugi sambungan udara</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua sinar di luar kerucut meridional langsung lenyap seketika di centimeter pertama serat.</p>

  </details>

  <details>
  <summary><h3>E. Pantulan Fresnel pada ujung serat dan rugi sambungan udara</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung porsi daya yang terpantul kembali akibat ketakcocokan indeks bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi daya yang terpantul kembali akibat ketakcocokan indeks bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pantulan Fresnel pada ujung serat dan rugi sambungan udara.</li><li>Alur verifikasi teknis: Substitusi $n_1$ dan $n_0$ ke rumus reflektansi Fresnel normal; dilanjutkan Ubah ke satuan desibel rugi transmisi $-10\log_{10}(1-R)$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan celah udara mikro pada konektor sehingga muncul pantulan balik (back reflection) tinggi ke laser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada antarmuka normal udara-silika, pantulan Fresnel memberi reflektansi $R = ((n_1 - n_0)/(n_1 + n_0))^2$; sekitar $3{,}5\%$ daya terpantul di tiap permukaan ujung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi $n_1$ dan $n_0$ ke rumus reflektansi Fresnel normal; 2. Ubah ke satuan desibel rugi transmisi $-10\log_{10}(1-R)$; 3. Gunakan index-matching gel atau konektor APC miring $8^\circ$ untuk menekannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung reflektansi Fresnel $R$ dan rugi transmisi (dB) pada antarmuka udara ($n_0 = 1{,}00$) ke silika ($n_1 = 1{,}46$). <em>Kunci singkat:</em> $R = (0{,}46/2{,}46)^2 \approx 0{,}035$ ($3{,}5\%$); rugi $\approx 0{,}155\text{ dB}$ per permukaan. <em>Latihan:</em> Berapa total rugi pantulan bila melewati $2$ ujung serat dengan celah udara?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pantulan normal Fresnel tanpa membahas pelapisan anti-refleksi film tipis.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sinar meridional versus sinar miring (skew rays)</em> dan mendasari keputusan pada <em>Kondisi resonansi fase transversal dan mode TE/TM</em>. <em>Sumber:</em> Hecht, E. (2017). <em>Optics</em> (5th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan celah udara mikro pada konektor sehingga muncul pantulan balik (back reflection) tinggi ke laser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pandu Gelombang Planar (Slab Waveguide) dan Syarat Fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pandu Gelombang Planar (Slab Waveguide) dan Syarat Fase melalui rangkaian materi: Kondisi resonansi fase transversal dan mode TE/TM, Gelombang evanescent dan kedalaman penetrasi ke selubung, Indeks bias efektif mode ($n_{eff}$) dan konstanta propagasi ($\beta$), Parameter frekuensi ternormalisasi ($V$) dan jumlah mode planar, Pengenalan polarisasi TE dan TM pada pandu gelombang asimetris.</p>

  <details>
  <summary><h3>A. Kondisi resonansi fase transversal dan mode TE/TM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan persamaan eigen sudut mode dalam pandu gelombang pelat dielektrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan eigen sudut mode dalam pandu gelombang pelat dielektrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kondisi resonansi fase transversal dan mode TE/TM.</li><li>Alur verifikasi teknis: Tulis pergeseran fase lintasan $2 k_0 n_1 d \cos\theta$; dilanjutkan Kurangi dengan dua pergeseran fase TIR $\phi_{TE}$ atau $\phi_{TM}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana lupa memasukkan pergeseran fase TIR di batas dielektrik sehingga memprediksi jumlah mode keliru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar pola medan stabil merambat tanpa saling meniadakan, total pergeseran fase dalam satu perjalanan bolak-balik melintasi tebal inti $d$ ditambah pergeseran fase TIR di kedua dinding harus kelipatan $2\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis pergeseran fase lintasan $2 k_0 n_1 d \cos\theta$; 2. Kurangi dengan dua pergeseran fase TIR $\phi_{TE}$ atau $\phi_{TM}$; 3. Samakan dengan $2m\pi$ untuk indeks mode $m = 0, 1, 2, \dots$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pandu gelombang planar simetris dengan $d = 2\,\mu\text{m}$, $n_1 = 1{,}50$, dan $\lambda = 1{,}0\,\mu\text{m}$, hitung konstanta rambat maksimum ($k_0 n_1$). <em>Kunci singkat:</em> $k_0 n_1 = (2\pi / 10^{-6}) \times 1{,}50 \approx 9{,}42 \times 10^6\text{ rad/m}$. <em>Latihan:</em> Hitung konstanta rambat batas selubung ($k_0 n_2$) bila $n_2 = 1{,}48$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model planar 1D sebagai fondasi menuju geometri silinder serat optik (Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pantulan Fresnel pada ujung serat dan rugi sambungan udara</em>, uraian ini membuka jalan menuju <em>Gelombang evanescent dan kedalaman penetrasi ke selubung</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan pergeseran fase TIR di batas dielektrik sehingga memprediksi jumlah mode keliru.</p>

  </details>

  <details>
  <summary><h3>B. Gelombang evanescent dan kedalaman penetrasi ke selubung</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung seberapa jauh medan listrik merembes eksponensial keluar inti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa jauh medan listrik merembes eksponensial keluar inti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Gelombang evanescent dan kedalaman penetrasi ke selubung.</li><li>Alur verifikasi teknis: Hitung konstanta peluruhan $\gamma = k_0 \sqrt{n_1^2 \sin^2\theta - n_2^2}$; dilanjutkan Ambil kebalikannya $d_p = 1/\gamma$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana membuat ketebalan selubung terlalu tipis sehingga gelombang evanescent terserap oleh jaket luar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun daya neto dipantulkan TIR, medan listrik tidak langsung nol di dinding inti melainkan meluruh eksponensial $e^{-\gamma x}$ dengan kedalaman penetrasi $d_p = 1/\gamma$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung konstanta peluruhan $\gamma = k_0 \sqrt{n_1^2 \sin^2\theta - n_2^2}$; 2. Ambil kebalikannya $d_p = 1/\gamma$; 3. Evaluasi mengapa selubung serat harus jauh lebih tebal dari $d_p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\gamma = 1{,}0 \times 10^6\text{ m}^{-1}$, hitung kedalaman penetrasi $d_p$ dan fraksi amplitudo medan pada jarak $x = 3\,\mu\text{m}$ di dalam selubung. <em>Kunci singkat:</em> $d_p = 1{,}0\,\mu\text{m}$; amplitudo meluruh ke $e^{-3} \approx 0{,}05$ ($5\%$). <em>Latihan:</em> Berapa persen sisa intensitas ($\propto E^2$) pada jarak $x = 3\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas peluruhan medan di luar inti tanpa membahas aplikasi kopler arah serat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kondisi resonansi fase transversal dan mode TE/TM</em> dengan penerapan di <em>Indeks bias efektif mode ($n_{eff}$) dan konstanta propagasi ($\beta$)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat ketebalan selubung terlalu tipis sehingga gelombang evanescent terserap oleh jaket luar.</p>

  </details>

  <details>
  <summary><h3>C. Indeks bias efektif mode ($n_{eff}$) dan konstanta propagasi ($\beta$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menempatkan nilai $\beta$ setiap mode terpandu di antara batas inti dan selubung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan nilai $\beta$ setiap mode terpandu di antara batas inti dan selubung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Indeks bias efektif mode ($n_{eff}$) dan konstanta propagasi ($\beta$).</li><li>Alur verifikasi teknis: Hitung $n_{eff} = \beta / k_0$; dilanjutkan Pastikan $n_{eff}$ mendekati $n_1$ pada frekuensi tinggi (terkurung kuat) dan mendekati $n_2$ saat mendekati cutoff.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira semua mode di satu serat merambat dengan kecepatan fase yang persis sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap mode memiliki konstanta propagasi $\beta = n_1 k_0 \sin\theta_m$ yang selalu memenuhi syarat $n_2 k_0 < \beta < n_1 k_0$, atau setara dengan $n_2 < n_{eff} < n_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $n_{eff} = \beta / k_0$; 2. Pastikan $n_{eff}$ mendekati $n_1$ pada frekuensi tinggi (terkurung kuat) dan mendekati $n_2$ saat mendekati cutoff; 3. Urutkan mode dari $\beta$ terbesar ($m=0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat $n_1 = 1{,}46$ dan $n_2 = 1{,}45$, mungkinkah terdapat mode terpandu dengan $n_{eff} = 1{,}44$? <em>Kunci singkat:</em> Tidak; karena $n_{eff} < n_2$, gelombang akan meradiasi bebas ke selubung. <em>Latihan:</em> Berapa nilai $n_{eff}$ untuk mode terikat dengan $\theta = 85^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameter $\beta$ dan $n_{eff}$ tanpa menurunkan dispersi kecepatan grup (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gelombang evanescent dan kedalaman penetrasi ke selubung</em> agar siap dipakai pada analisis <em>Parameter frekuensi ternormalisasi ($V$) dan jumlah mode planar</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua mode di satu serat merambat dengan kecepatan fase yang persis sama.</p>

  </details>

  <details>
  <summary><h3>D. Parameter frekuensi ternormalisasi ($V$) dan jumlah mode planar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menaksir berapa banyak mode terpandu yang didukung oleh tebal slab tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir berapa banyak mode terpandu yang didukung oleh tebal slab tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Parameter frekuensi ternormalisasi ($V$) dan jumlah mode planar.</li><li>Alur verifikasi teknis: Hitung nilai $V$ tanpa satuan; dilanjutkan Tentukan apakah $V < \pi/2$ (single-mode TE pada slab simetris).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mencampur definisi $V$ slab (memakai lebar penuh $d$) dengan serat silinder (memakai jari-jari $a$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi ternormalisasi $V = (\pi d / \lambda) \sqrt{n_1^2 - n_2^2}$ merangkum dimensi, panjang gelombang, dan kontras indeks; jumlah mode TE planar didekati oleh $M = \lceil 2V/\pi \rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai $V$ tanpa satuan; 2. Tentukan apakah $V < \pi/2$ (single-mode TE pada slab simetris); 3. Hitung perkiraan jumlah mode terpandu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Slab simetris memiliki $d = 4\,\mu\text{m}$, $\lambda = 1{,}0\,\mu\text{m}$, $NA = 0{,}20$. Hitung $V$ dan perkiraan jumlah mode TE. <em>Kunci singkat:</em> $V = 4\pi \times 0{,}20 \approx 2{,}51$; $2V/\pi \approx 1{,}60 \Rightarrow 2$ mode TE ($m=0, 1$). <em>Latihan:</em> Berapa tebal maksimum $d$ agar hanya mendukung $1$ mode TE?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas frekuensi $V$ pada slab 1D sebelum diperluas ke serat silinder (Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Indeks bias efektif mode ($n_{eff}$) dan konstanta propagasi ($\beta$)</em> utuh, parameter di sini diteruskan ke <em>Pengenalan polarisasi TE dan TM pada pandu gelombang asimetris</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur definisi $V$ slab (memakai lebar penuh $d$) dengan serat silinder (memakai jari-jari $a$).</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan polarisasi TE dan TM pada pandu gelombang asimetris</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami perbedaan syarat batas dan cutoff untuk polarisasi ortogonal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perbedaan syarat batas dan cutoff untuk polarisasi ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengenalan polarisasi TE dan TM pada pandu gelombang asimetris.</li><li>Alur verifikasi teknis: Identifikasi simetri struktur indeks bias ($n_{atas}$ vs $n_{bawah}$); dilanjutkan Evaluasi kondisi polarisasi medan listrik sejajar bidang (TE) atau tegak lurus (TM).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengasumsikan konstanta propagasi mode TE dan TM selalu identik pada struktur waveguide asimetris.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pandu gelombang asimetris (seperti wafer silikon di atas silika dengan udara di atas), pergeseran fase TIR berbeda untuk TE dan TM sehingga mode TM memiliki ambang cutoff sedikit lebih tinggi daripada TE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi simetri struktur indeks bias ($n_{atas}$ vs $n_{bawah}$); 2. Evaluasi kondisi polarisasi medan listrik sejajar bidang (TE) atau tegak lurus (TM); 3. Rancang ketebalan inti untuk mendukung polarisasi yang diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pandu gelombang slab simetris ($n_2 = n_3$) tidak pernah memiliki cutoff untuk mode fundamental ($m = 0$)? <em>Kunci singkat:</em> Karena pergeseran fase kedua batas identik sehingga kondisi fase $m=0$ selalu memiliki solusi berapapun kecilnya $V$. <em>Latihan:</em> Apa yang terjadi pada mode fundamental bila slab sangat asimetris dan terlalu tipis?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas polarisasi mode planar tanpa membahas perangkat polarizer fotonik terintegrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Parameter frekuensi ternormalisasi ($V$) dan jumlah mode planar</em> dan mendasari keputusan pada <em>Persamaan Helmholtz dalam koordinat silinder dan fungsi Bessel</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan konstanta propagasi mode TE dan TM selalu identik pada struktur waveguide asimetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Gelombang Silinder dan Mode Serat Step-Index</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Persamaan Gelombang Silinder dan Mode Serat Step-Index melalui rangkaian materi: Persamaan Helmholtz dalam koordinat silinder dan fungsi Bessel, Aproksimasi weakly guiding ($\Delta \ll 1$) dan mode Linearly Polarized ($LP_{lm}$), Bilangan $V$ serat silinder dan syarat single-mode ($V < 2{,}405$), Estimasi jumlah mode terpandu ($M \approx V^2/2$) pada serat multimode, Distribusi daya inti vs selubung dan Mode Field Diameter (MFD).</p>

  <details>
  <summary><h3>A. Persamaan Helmholtz dalam koordinat silinder dan fungsi Bessel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa profil medan radial serat berbentuk fungsi Bessel ($J_l$) dan Hankel modifikasi ($K_l$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa profil medan radial serat berbentuk fungsi Bessel ($J_l$) dan Hankel modifikasi ($K_l$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persamaan Helmholtz dalam koordinat silinder dan fungsi Bessel.</li><li>Alur verifikasi teknis: Definisikan parameter transversal $u = a\sqrt{n_1^2 k_0^2 - \beta^2}$ dan $w = a\sqrt{\beta^2 - n_2^2 k_0^2}$; dilanjutkan Pastikan hubungan $u^2 + w^2 = V^2$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan fungsi sinus/kosinus kartesian untuk memodelkan distribusi radial serat optik silinder.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi terpisah persamaan gelombang pada inti silinder menghasilkan osilasi halus $J_l(ur/a)$ di dalam inti dan peluruhan eksponensial $K_l(wr/a)$ di dalam selubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan parameter transversal $u = a\sqrt{n_1^2 k_0^2 - \beta^2}$ dan $w = a\sqrt{\beta^2 - n_2^2 k_0^2}$; 2. Pastikan hubungan $u^2 + w^2 = V^2$; 3. Terapkan syarat kontinuitas medan di batas $r = a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah mode serat memiliki $V = 2{,}0$ dan $u = 1{,}5$, hitung parameter peluruhan selubung $w$. <em>Kunci singkat:</em> $w = \sqrt{V^2 - u^2} = \sqrt{4{,}0 - 2{,}25} = \sqrt{1{,}75} \approx 1{,}32$. <em>Latihan:</em> Apa arti fisik bila $w$ mendekati nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur matematis solusi silinder tanpa menurunkan seluruh deret identitas Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengenalan polarisasi TE dan TM pada pandu gelombang asimetris</em>, uraian ini membuka jalan menuju <em>Aproksimasi weakly guiding ($\Delta \ll 1$) dan mode Linearly Polarized ($LP_{lm}$)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi sinus/kosinus kartesian untuk memodelkan distribusi radial serat optik silinder.</p>

  </details>

  <details>
  <summary><h3>B. Aproksimasi weakly guiding ($\Delta \ll 1$) dan mode Linearly Polarized ($LP_{lm}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyederhanakan notasi mode hibrida ($HE/EH$) menjadi kelompok mode $LP_{lm}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan notasi mode hibrida ($HE/EH$) menjadi kelompok mode $LP_{lm}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Aproksimasi weakly guiding ($\Delta \ll 1$) dan mode Linearly Polarized ($LP_{lm}$).</li><li>Alur verifikasi teknis: Verifikasi syarat panduan lemah $\Delta = (n_1 - n_2)/n_1 \ll 1$; dilanjutkan Gunakan simbol $l$ untuk jumlah pasangan titik simpul azimut dan $m$ untuk radial.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyebut mode $LP_{01}$ sebagai mode non-polar tanpa memperhatikan degenerasi dua polarisasi ortogonal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena serat telekomunikasi memiliki $\Delta < 1\%$, komponen medan longitudinal sangat kecil sehingga mode hibrida terdegenerasi rapi menjadi mode terpolarisasi linier $LP_{lm}$ (fundamentalnya $LP_{01}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi syarat panduan lemah $\Delta = (n_1 - n_2)/n_1 \ll 1$; 2. Gunakan simbol $l$ untuk jumlah pasangan titik simpul azimut dan $m$ untuk radial; 3. Identifikasi mode fundamental $LP_{01}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa banyak pola intensitas (lobe) dalam satu lingkaran penuh untuk mode $LP_{21}$ ($l = 2, m = 1$)? <em>Kunci singkat:</em> $2l = 4$ lobus azimut dalam satu cincin radial ($m = 1$). <em>Latihan:</em> Bagaimana bentuk pola intensitas mode fundamental $LP_{01}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas notasi mode $LP_{lm}$ tanpa membahas perhitungan konstanta propagasi vektor eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Persamaan Helmholtz dalam koordinat silinder dan fungsi Bessel</em> dengan penerapan di <em>Bilangan $V$ serat silinder dan syarat single-mode ($V < 2{,}405$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut mode $LP_{01}$ sebagai mode non-polar tanpa memperhatikan degenerasi dua polarisasi ortogonal.</p>

  </details>

  <details>
  <summary><h3>C. Bilangan $V$ serat silinder dan syarat single-mode ($V < 2{,}405$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung ambang panjang gelombang cutoff untuk operasi serat single-mode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang panjang gelombang cutoff untuk operasi serat single-mode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Bilangan $V$ serat silinder dan syarat single-mode ($V < 2{,}405$).</li><li>Alur verifikasi teknis: Hitung $V = (2\pi a / \lambda) \sqrt{n_1^2 - n_2^2}$; dilanjutkan Pastikan $V < 2{,}405$ untuk operasi single-mode murni.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memakai diameter penuh ($2a$) langsung menggantikan jari-jari ($a$) ke dalam rumus bilangan $V$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk serat silinder step-index, $V = (2\pi a / \lambda) NA$; mode kedua ($LP_{11}$) muncul tepat pada akar pertama fungsi Bessel $J_0(u) = 0$ yaitu $V_c = 2{,}405$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $V = (2\pi a / \lambda) \sqrt{n_1^2 - n_2^2}$; 2. Pastikan $V < 2{,}405$ untuk operasi single-mode murni; 3. Hitung panjang gelombang cutoff $\lambda_c = (2\pi a \cdot NA) / 2{,}405$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat single-mode memiliki jari-jari inti $a = 4{,}1\,\mu\text{m}$ dan $NA = 0{,}14$. Hitung $\lambda_c$ dan periksa apakah single-mode pada $\lambda = 1.550\text{ nm}$. <em>Kunci singkat:</em> $\lambda_c = (2\pi \times 4{,}1 \times 0{,}14) / 2{,}405 \approx 1{,}50\,\mu\text{m}$ ($1.500\text{ nm}$); karena $1.550 > 1.500$, serat beroperasi single-mode. <em>Latihan:</em> Apakah serat ini single-mode pada $\lambda = 1.310\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung cutoff teoritis step-index tanpa membahas cutoff kabel praktis ITU-T.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Aproksimasi weakly guiding ($\Delta \ll 1$) dan mode Linearly Polarized ($LP_{lm}$)</em> agar siap dipakai pada analisis <em>Estimasi jumlah mode terpandu ($M \approx V^2/2$) pada serat multimode</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai diameter penuh ($2a$) langsung menggantikan jari-jari ($a$) ke dalam rumus bilangan $V$.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi jumlah mode terpandu ($M \approx V^2/2$) pada serat multimode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menaksir kapasitas mode total pada serat step-index berbilangan $V$ besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir kapasitas mode total pada serat step-index berbilangan $V$ besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Estimasi jumlah mode terpandu ($M \approx V^2/2$) pada serat multimode.</li><li>Alur verifikasi teknis: Hitung bilangan $V$ pada panjang gelombang sumber; dilanjutkan Gunakan $V^2/2$ untuk step-index atau $V^2/4$ untuk graded-index.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memakai rumus $V^2/2$ saat bilangan $V = 3$ di mana hanya segelintir mode diskrit yang benar-benar ada.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $V \gg 2{,}405$, jumlah total mode terpandu (termasuk dua keadaan polarisasi ortogonal) didekati baik oleh $M \approx V^2 / 2$ untuk step-index dan $M \approx V^2 / 4$ untuk graded-index parabolik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bilangan $V$ pada panjang gelombang sumber; 2. Gunakan $V^2/2$ untuk step-index atau $V^2/4$ untuk graded-index; 3. Evaluasi bagaimana jumlah mode berkurang saat $\lambda$ naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat multimode step-index memiliki $a = 25\,\mu\text{m}$, $NA = 0{,}20$, dan $\lambda = 850\text{ nm}$. Hitung $V$ dan taksiran jumlah mode $M$. <em>Kunci singkat:</em> $V = (2\pi \times 25 \times 0{,}20) / 0{,}85 \approx 36{,}96$; $M \approx 36{,}96^2 / 2 \approx 683$ mode. <em>Latihan:</em> Berapa jumlah mode jika profil diubah menjadi graded-index parabolik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai rumus asimtotik $V$ besar tanpa menghitung akar Bessel satu per satu.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Bilangan $V$ serat silinder dan syarat single-mode ($V < 2{,}405$)</em> utuh, parameter di sini diteruskan ke <em>Distribusi daya inti vs selubung dan Mode Field Diameter (MFD)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $V^2/2$ saat bilangan $V = 3$ di mana hanya segelintir mode diskrit yang benar-benar ada.</p>

  </details>

  <details>
  <summary><h3>E. Distribusi daya inti vs selubung dan Mode Field Diameter (MFD)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lebar efektif berkas Gaussian mode fundamental di serat single-mode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lebar efektif berkas Gaussian mode fundamental di serat single-mode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Distribusi daya inti vs selubung dan Mode Field Diameter (MFD).</li><li>Alur verifikasi teknis: Hitung bilangan $V$ di rentang aman ($1{,}5 < V < 2{,}4$); dilanjutkan Terapkan rumus Marcuse $w_0/a \approx 0{,}65 + 1{,}619 V^{-1{,}5} + 2{,}879 V^{-6}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyamakan $MFD$ persis sama dengan diameter fisik inti $2a$ sehingga salah menghitung rugi offset.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan mode fundamental $LP_{01}$ meluas melampaui radius inti $a$; Mode Field Diameter ($MFD = 2w_0$) diestimasi oleh rumus empiris Marcuse dan menentukan efisiensi penyambungan serat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bilangan $V$ di rentang aman ($1{,}5 < V < 2{,}4$); 2. Terapkan rumus Marcuse $w_0/a \approx 0{,}65 + 1{,}619 V^{-1{,}5} + 2{,}879 V^{-6}$; 3. Kalikan dua untuk memperoleh $MFD$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $a = 4{,}1\,\mu\text{m}$ dan $V = 2{,}0$, hitung taksiran $w_0/a$ dan $MFD$. <em>Kunci singkat:</em> $w_0/a \approx 0{,}65 + 1{,}619(0{,}354) + 2{,}879(0{,}0156) \approx 1{,}268$; $MFD = 2 \times 1{,}268 \times 4{,}1 \approx 10{,}4\,\mu\text{m}$. <em>Latihan:</em> Apa dampak jika $V$ diperkecil mendekati $1{,}0$ terhadap ukuran $MFD$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas estimasi $MFD$ Marcuse tanpa membahas perhitungan rugi sambungan detail (Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Estimasi jumlah mode terpandu ($M \approx V^2/2$) pada serat multimode</em> dan mendasari keputusan pada <em>Profil indeks bias hukum pangkat ($\alpha$-profile)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $MFD$ persis sama dengan diameter fisik inti $2a$ sehingga salah menghitung rugi offset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Serat Graded-Index (GRIN) dan Profil Indeks Bias</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Serat Graded-Index (GRIN) dan Profil Indeks Bias melalui rangkaian materi: Profil indeks bias hukum pangkat ($\alpha$-profile), Apertur numerik lokal $NA(r)$ pada serat graded-index, Lintasan sinusoidal sinar dan fenomena pemerataan waktu tempuh, Serat multimode OM3, OM4, dan OM5 untuk pusat data modern, Profil serat khusus: dispersion-shifted dan trench-assisted bend-insensitive.</p>

  <details>
  <summary><h3>A. Profil indeks bias hukum pangkat ($\alpha$-profile)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami parameter profil parabolik ($\alpha = 2$) yang memfokuskan ulang sinar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami parameter profil parabolik ($\alpha = 2$) yang memfokuskan ulang sinar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Profil indeks bias hukum pangkat ($\alpha$-profile).</li><li>Alur verifikasi teknis: Identifikasi eksponen profil $\alpha$ ($\alpha = 2$ parabolik, $\alpha \to \infty$ step-index); dilanjutkan Plot variasi $n(r)$ dari $r = 0$ ke $r = a$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menganggap profil parabolik memiliki apertur numerik konstan di seluruh penampang inti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada serat graded-index, indeks bias turun bertahap dari puncak $n_1$ di sumbu pusat menuju $n_2$ di tepi sesuai $n^2(r) = n_1^2 [1 - 2\Delta(r/a)^\alpha]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi eksponen profil $\alpha$ ($\alpha = 2$ parabolik, $\alpha \to \infty$ step-index); 2. Plot variasi $n(r)$ dari $r = 0$ ke $r = a$; 3. Evaluasi pengaruh $\alpha$ terhadap kesamaan waktu tempuh sinar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat GRIN parabolik ($\alpha = 2$) memiliki $n_1 = 1{,}48$ dan $\Delta = 0{,}01$. Hitung indeks bias pada tengah radius $r/a = 0{,}5$. <em>Kunci singkat:</em> $n^2 = 1{,}48^2 [1 - 2(0{,}01)(0{,}25)] = 2{,}1904 \times 0{,}995 \approx 2{,}1794 \Rightarrow n \approx 1{,}476$. <em>Latihan:</em> Hitung $n$ di tepi inti ($r/a = 1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi profil GRIN tanpa menguraikan rumus lebar pulsa dispersi (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Distribusi daya inti vs selubung dan Mode Field Diameter (MFD)</em>, uraian ini membuka jalan menuju <em>Apertur numerik lokal $NA(r)$ pada serat graded-index</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap profil parabolik memiliki apertur numerik konstan di seluruh penampang inti.</p>

  </details>

  <details>
  <summary><h3>B. Apertur numerik lokal $NA(r)$ pada serat graded-index</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung variasi sudut penerimaan lokal dari pusat inti menuju batas selubung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung variasi sudut penerimaan lokal dari pusat inti menuju batas selubung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Apertur numerik lokal $NA(r)$ pada serat graded-index.</li><li>Alur verifikasi teknis: Hitung $NA(0) = n_1\sqrt{2\Delta}$ di sumbu tengah; dilanjutkan Kalikan dengan faktor $\sqrt{1 - (r/a)^2}$ untuk profil parabolik.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan nilai $NA(0)$ seragam pada seluruh permukaan inti saat menghitung rugi kopel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena indeks bias menurun ke arah tepi, $NA(r) = \sqrt{n^2(r) - n_2^2} = NA(0) \sqrt{1 - (r/a)^\alpha}$ bernilai maksimum di pusat dan nol di batas selubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $NA(0) = n_1\sqrt{2\Delta}$ di sumbu tengah; 2. Kalikan dengan faktor $\sqrt{1 - (r/a)^2}$ untuk profil parabolik; 3. Evaluasi penurunan daya terima ketika berkas sinar meleset dari senter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat GRIN memiliki $NA(0) = 0{,}20$. Hitung $NA$ lokal pada jarak $r = 0{,}6a$ dari pusat. <em>Kunci singkat:</em> $NA(0{,}6a) = 0{,}20 \sqrt{1 - 0{,}36} = 0{,}20 \times 0{,}80 = 0{,}16$. <em>Latihan:</em> Di mana nilai $NA(r)$ turun menjadi nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas $NA$ lokal tanpa membahas profil iluminasi sumber LED/VCSEL.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Profil indeks bias hukum pangkat ($\alpha$-profile)</em> dengan penerapan di <em>Lintasan sinusoidal sinar dan fenomena pemerataan waktu tempuh</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $NA(0)$ seragam pada seluruh permukaan inti saat menghitung rugi kopel.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan sinusoidal sinar dan fenomena pemerataan waktu tempuh</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mengapa sinar luar yang menempuh jarak lebih jauh tetap tiba hampir bersamaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa sinar luar yang menempuh jarak lebih jauh tetap tiba hampir bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lintasan sinusoidal sinar dan fenomena pemerataan waktu tempuh.</li><li>Alur verifikasi teknis: Tulis lintasan sinusoidal $r(z) = r_0 \cos(\sqrt{2\Delta} z / a)$; dilanjutkan Hitung periode fokus ulang (pitch) $Z_p = 2\pi a / \sqrt{2\Delta}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira sinar pada serat GRIN memantul patah-patah tajam di batas inti-selubung seperti step-index.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinar luar melengkung sinusoidal menempuh lintasan lebih panjang namun berada di daerah berindeks bias lebih rendah (kecepatan cahaya lebih tinggi $v = c/n$), sehingga selisih waktu tiba antar-mode menyusut drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis lintasan sinusoidal $r(z) = r_0 \cos(\sqrt{2\Delta} z / a)$; 2. Hitung periode fokus ulang (pitch) $Z_p = 2\pi a / \sqrt{2\Delta}$; 3. Bandingkan variasi kecepatan lokal dengan panjang jalur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang periode osilasi sinar ($Z_p$) untuk serat GRIN $a = 25\,\mu\text{m}$ dan $\Delta = 0{,}01$. <em>Kunci singkat:</em> $\sqrt{2\Delta} \approx 0{,}1414$; $Z_p = 2\pi(25) / 0{,}1414 \approx 1.111\,\mu\text{m} \approx 1{,}11\text{ mm}$. <em>Latihan:</em> Berapa $Z_p$ jika $\Delta$ diperbesar menjadi $0{,}02$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas lintasan GRIN ideal tanpa membahas lensa GRIN mikro untuk kolimator.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Apertur numerik lokal $NA(r)$ pada serat graded-index</em> agar siap dipakai pada analisis <em>Serat multimode OM3, OM4, dan OM5 untuk pusat data modern</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinar pada serat GRIN memantul patah-patah tajam di batas inti-selubung seperti step-index.</p>

  </details>

  <details>
  <summary><h3>D. Serat multimode OM3, OM4, dan OM5 untuk pusat data modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencocokkan generasi serat multimode graded-index terhadap target kecepatan 10G–100G.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan generasi serat multimode graded-index terhadap target kecepatan 10G–100G.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat multimode OM3, OM4, dan OM5 untuk pusat data modern.</li><li>Alur verifikasi teknis: Periksa spesifikasi efektif modal bandwidth (EMB) standar TIA-492; dilanjutkan Bandingkan jarak tempuh maksimum per kecepatan data (10/40/100 Gbps).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memasang serat OM1 lama ($62{,}5\,\mu\text{m}$) untuk tautan $10\text{ Gbps}$ sejauh $300\text{ m}$ sehingga bandwidth jebol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat OM3/OM4/OM5 merupakan serat graded-index $50/125\,\mu\text{m}$ yang dioptimalkan untuk laser VCSEL $850\text{ nm}$ (dan rentang SWDM $850\text{–}950\text{ nm}$ pada OM5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa spesifikasi efektif modal bandwidth (EMB) standar TIA-492; 2. Bandingkan jarak tempuh maksimum per kecepatan data (10/40/100 Gbps); 3. Pilih kabel aqua/lime green sesuai kelas standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pusat data menghubungkan rak sejauh $300\text{ m}$ pada $10\text{ Gbps}$ ($850\text{ nm}$). Mana kelas standar minimum yang mendukung: OM2 atau OM3? <em>Kunci singkat:</em> OM3 (mendukung hingga $300\text{ m}$ pada 10G, OM4 hingga $400\text{ m}$). <em>Latihan:</em> Mengapa VCSEL lebih hemat energi dibanding laser jarak jauh DFB untuk jarak rak pendek?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan standar serat multimode tanpa membahas modul transceiver QSFP28.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Lintasan sinusoidal sinar dan fenomena pemerataan waktu tempuh</em> utuh, parameter di sini diteruskan ke <em>Profil serat khusus: dispersion-shifted dan trench-assisted bend-insensitive</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang serat OM1 lama ($62{,}5\,\mu\text{m}$) untuk tautan $10\text{ Gbps}$ sejauh $300\text{ m}$ sehingga bandwidth jebol.</p>

  </details>

  <details>
  <summary><h3>E. Profil serat khusus: dispersion-shifted dan trench-assisted bend-insensitive</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal rekayasa profil indeks bias bertingkat untuk menahan rugi tekuk tajam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal rekayasa profil indeks bias bertingkat untuk menahan rugi tekuk tajam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Profil serat khusus: dispersion-shifted dan trench-assisted bend-insensitive.</li><li>Alur verifikasi teknis: Amati skema profil $n(r)$ dengan parit rendah di selubung dalam; dilanjutkan Bandingkan radius tekuk minimum G.652 ($30\text{ mm}$) terhadap G.657.B3 ($5\text{ mm}$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menekuk kabel G.652D standar pada sudut siku tajam $5\text{ mm}$ di dalam kotak sambungan dinding.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan parit (trench) berindeks bias rendah mengelilingi inti pada serat single-mode (ITU-T G.657) mengunci medan evanescent lebih kuat sehingga serat dapat ditekuk rapat di dalam rumah/gedung tanpa rugi besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati skema profil $n(r)$ dengan parit rendah di selubung dalam; 2. Bandingkan radius tekuk minimum G.652 ($30\text{ mm}$) terhadap G.657.B3 ($5\text{ mm}$); 3. Terapkan pada instalasi FTTH sempit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa kali lebih kecil radius tekuk minimum serat G.657.B3 ($5\text{ mm}$) dibanding G.652D ($30\text{ mm}$)? <em>Kunci singkat:</em> $6$ kali lebih rapat sehingga sangat ideal untuk sudut dinding dalam rumah. <em>Latihan:</em> Apa risiko menyambung paksa dua profil indeks sangat berbeda tanpa optimasi splicer?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur profil indeks khusus tanpa membahas kurva dispersi panjang gelombang (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serat multimode OM3, OM4, dan OM5 untuk pusat data modern</em> dan mendasari keputusan pada <em>Rugi sambungan akibat pergeseran lateral, celah aksial, dan sudut</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekuk kabel G.652D standar pada sudut siku tajam $5\text{ mm}$ di dalam kotak sambungan dinding.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Penyambungan (Splicing), Konektor, dan Rugi Kopel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penyambungan (Splicing), Konektor, dan Rugi Kopel melalui rangkaian materi: Rugi sambungan akibat pergeseran lateral, celah aksial, dan sudut, Fusion splicing versus mechanical splicing, Jenis konektor serat optik dan poles ujung (PC, UPC, dan APC), Rugi ketakcocokan ukuran inti dan apertur numerik (NA mismatch), Kopling sumber cahaya (LED dan laser) ke dalam serat optik.</p>

  <details>
  <summary><h3>A. Rugi sambungan akibat pergeseran lateral, celah aksial, dan sudut</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kehilangan daya ketika dua inti serat single-mode tidak sejajar sempurna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan daya ketika dua inti serat single-mode tidak sejajar sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Rugi sambungan akibat pergeseran lateral, celah aksial, dan sudut.</li><li>Alur verifikasi teknis: Tentukan radius mode $w_0 = MFD / 2$; dilanjutkan Masukkan offset lateral $d$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira pergeseran $2\,\mu\text{m}$ tak berpengaruh signifikan pada serat single-mode berdiameter inti $9\,\mu\text{m}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada serat single-mode ($w_0 \approx 5\,\mu\text{m}$), pergeseran sumbu lateral $d$ memberi rugi dalam dB sebesar $\alpha_{lat} \approx 4{,}34 (d / w_0)^2$; bahkan offset $1\,\mu\text{m}$ langsung memangkas daya cukup berarti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan radius mode $w_0 = MFD / 2$; 2. Masukkan offset lateral $d$; 3. Hitung $\alpha_{lat} = 4{,}34 (d / w_0)^2$ dalam $\text{dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua serat identik ($w_0 = 5{,}0\,\mu\text{m}$) tersambung dengan pergeseran lateral $d = 1{,}0\,\mu\text{m}$. Hitung rugi sambungan lateralnya. <em>Kunci singkat:</em> $\alpha_{lat} = 4{,}34 (1{,}0/5{,}0)^2 = 4{,}34 \times 0{,}04 \approx 0{,}17\text{ dB}$. <em>Latihan:</em> Hitung rugi jika offset membesar menjadi $2{,}0\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model rugi kopel Gaussian tanpa membahas proses mekanis fusion arc splicer.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Profil serat khusus: dispersion-shifted dan trench-assisted bend-insensitive</em>, uraian ini membuka jalan menuju <em>Fusion splicing versus mechanical splicing</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran $2\,\mu\text{m}$ tak berpengaruh signifikan pada serat single-mode berdiameter inti $9\,\mu\text{m}$.</p>

  </details>

  <details>
  <summary><h3>B. Fusion splicing versus mechanical splicing</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan keandalan, rugi sambungan, dan biaya antara dua metode penyambungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keandalan, rugi sambungan, dan biaya antara dua metode penyambungan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Fusion splicing versus mechanical splicing.</li><li>Alur verifikasi teknis: Kupas jaket dan bersihkan silika dengan alkohol isopropil; dilanjutkan Potong tegak lurus memakai cleaver presisi (sudut $<1^\circ$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyambung serat dengan ujung patah miring $3^\circ$ sehingga muncul rongga udara dan rugi besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fusion splicing melebur kedua ujung kaca dengan busur listrik menghasilkan rugi tipikal $0{,}02\text{–}0{,}05\text{ dB}$ dan pantulan sangat rendah; mechanical splicing menyelaraskan ujung dengan gel pencocok indeks (rugi $0{,}2\text{–}0{,}5\text{ dB}$) untuk perbaikan darurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kupas jaket dan bersihkan silika dengan alkohol isopropil; 2. Potong tegak lurus memakai cleaver presisi (sudut $<1^\circ$); 3. Pilih fusion untuk jaringan permanen dan mechanical untuk pemulihan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tautan panjang memiliki $20$ titik sambungan. Hitung selisih total rugi antara fusion ($0{,}05\text{ dB}$) dan mechanical ($0{,}30\text{ dB}$). <em>Kunci singkat:</em> Fusion $= 1{,}0\text{ dB}$; mechanical $= 6{,}0\text{ dB}$ (selisih $5{,}0\text{ dB}$!). <em>Latihan:</em> Berapa kali lebih besar daya sisa yang selamat dari selisih $5\text{ dB}$ tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan teknis sambungan tanpa membahas sertifikasi pelatihan teknisi FO.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Rugi sambungan akibat pergeseran lateral, celah aksial, dan sudut</em> dengan penerapan di <em>Jenis konektor serat optik dan poles ujung (PC, UPC, dan APC)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung serat dengan ujung patah miring $3^\circ$ sehingga muncul rongga udara dan rugi besar.</p>

  </details>

  <details>
  <summary><h3>C. Jenis konektor serat optik dan poles ujung (PC, UPC, dan APC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jenis ferrule dan kemiringan ujung untuk meminimalkan return loss.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis ferrule dan kemiringan ujung untuk meminimalkan return loss.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Jenis konektor serat optik dan poles ujung (PC, UPC, dan APC).</li><li>Alur verifikasi teknis: Cocokkan kode warna soket dan konektor (biru ke biru, hijau ke hijau); dilanjutkan Jangan pernah mencolokkan APC ke UPC karena akan merusak permukaan dan memicu rugi $>4\text{ dB}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyambungkan paksa konektor hijau APC ke adapter biru UPC hingga ujung kaca retak tergores.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konektor UPC (biru) dipoles datar cembung dengan return loss sekitar $-50\text{ dB}$; konektor APC (hijau) dipoles miring $8^\circ$ sehingga pantulan keluar ke selubung dengan return loss di bawah $-60\text{ dB}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan kode warna soket dan konektor (biru ke biru, hijau ke hijau); 2. Jangan pernah mencolokkan APC ke UPC karena akan merusak permukaan dan memicu rugi $>4\text{ dB}$; 3. Bersihkan ferrule sebelum tiap pasang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah konektor menghasilkan pantulan $-60\text{ dB}$ (APC) dibanding $-40\text{ dB}$ (PC), berapa kali lebih kecil daya pantul APC? <em>Kunci singkat:</em> Selisih $20\text{ dB} = 100$ kali lebih kecil daya pantulannya. <em>Latihan:</em> Mengapa jaringan CATV analog dan FTTH PON selalu memakai konektor hijau APC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas geometri ujung konektor tanpa membahas rakitan mekanis panel ODF.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Fusion splicing versus mechanical splicing</em> agar siap dipakai pada analisis <em>Rugi ketakcocokan ukuran inti dan apertur numerik (NA mismatch)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan paksa konektor hijau APC ke adapter biru UPC hingga ujung kaca retak tergores.</p>

  </details>

  <details>
  <summary><h3>D. Rugi ketakcocokan ukuran inti dan apertur numerik (NA mismatch)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kehilangan daya searah ketika berpindah dari serat besar ke serat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan daya searah ketika berpindah dari serat besar ke serat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Rugi ketakcocokan ukuran inti dan apertur numerik (NA mismatch).</li><li>Alur verifikasi teknis: Bandingkan nilai $a_1$ vs $a_2$ dan $NA_1$ vs $NA_2$; dilanjutkan Rugi ini bersifat satu arah (nol bila dari kecil ke besar).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memasang patch cord $50\,\mu\text{m}$ dan $62{,}5\,\mu\text{m}$ bergantian secara acak di satu rak jaringan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat cahaya bergerak dari serat berinti lebih besar ($a_1 > a_2$) atau NA lebih besar ($NA_1 > NA_2$), kelebihan daya hilang sebagai rugi $\alpha_{NA} = -20\log_{10}(NA_2/NA_1)$ dan $\alpha_a = -20\log_{10}(a_2/a_1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai $a_1$ vs $a_2$ dan $NA_1$ vs $NA_2$; 2. Rugi ini bersifat satu arah (nol bila dari kecil ke besar); 3. Jumlahkan rugi dB bila keduanya tidak cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya masuk dari serat multimode $62{,}5\,\mu\text{m}$ ke $50\,\mu\text{m}$ (NA sama). Hitung rugi ketakcocokan inti. <em>Kunci singkat:</em> $-20\log_{10}(50/62{,}5) \approx 1{,}94\text{ dB}$. <em>Latihan:</em> Berapa rugi jika cahaya merambat ke arah sebaliknya ($50\,\mu\text{m} \to 62{,}5\,\mu\text{m}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rumus ketakcocokan geometris ideal tanpa membahas redistribusi mode.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Jenis konektor serat optik dan poles ujung (PC, UPC, dan APC)</em> utuh, parameter di sini diteruskan ke <em>Kopling sumber cahaya (LED dan laser) ke dalam serat optik</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang patch cord $50\,\mu\text{m}$ dan $62{,}5\,\mu\text{m}$ bergantian secara acak di satu rak jaringan.</p>

  </details>

  <details>
  <summary><h3>E. Kopling sumber cahaya (LED dan laser) ke dalam serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami efisiensi penyuntikan daya sumber optik ke ujung serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami efisiensi penyuntikan daya sumber optik ke ujung serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kopling sumber cahaya (LED dan laser) ke dalam serat optik.</li><li>Alur verifikasi teknis: Bandingkan pola radiasi sumber (sempit vs Lambertian); dilanjutkan Untuk LED ke step-index, gunakan taksiran efisiensi $\eta \approx NA^2$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira LED biasa dapat digunakan pada tautan serat single-mode jarak puluhan kilometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser semikonduktor memiliki divergensi sempit dan cocok dikopel ke single-mode dengan efisiensi tinggi ($>50\%$); LED bersifat Lambertian melebar sehingga efisiensi kopling ke multimode sebanding dengan $NA^2$ dan sangat rendah ke single-mode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan pola radiasi sumber (sempit vs Lambertian); 2. Untuk LED ke step-index, gunakan taksiran efisiensi $\eta \approx NA^2$; 3. Gunakan lensa bola/asferis atau pigtail pabrik untuk memaksimalkan daya masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>LED Lambertian memancarkan daya $1\text{ mW}$ ke serat multimode $NA = 0{,}20$ ($\eta \approx NA^2$). Berapa daya yang berhasil masuk inti? <em>Kunci singkat:</em> $0{,}20^2 \times 1\text{ mW} = 0{,}04\text{ mW}$ ($40\,\mu\text{W}$, atau rugi $-14\text{ dB}$!). <em>Latihan:</em> Berapa daya masuk bila $NA$ dinaikkan menjadi $0{,}30$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efisiensi kopel dasar tanpa membahas desain rangkaian driver laser (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Rugi ketakcocokan ukuran inti dan apertur numerik (NA mismatch)</em> dan mendasari keputusan pada <em>Prinsip metode MCVD, OVD, dan VAD untuk membuat preform silika</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LED biasa dapat digunakan pada tautan serat single-mode jarak puluhan kilometer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fabrikasi Serat Optik dan Penarikan Preform</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fabrikasi Serat Optik dan Penarikan Preform melalui rangkaian materi: Prinsip metode MCVD, OVD, dan VAD untuk membuat preform silika, Menara penarikan serat (draw tower) dan kekekalan laju volume, Pelapisan primer akrilat dan uji kekuatan tarik (proof test), Konsentrisitas inti-selubung dan toleransi geometri standar, Penandaan kabel, struktur loose-tube vs tight-buffer, dan kode warna.</p>

  <details>
  <summary><h3>A. Prinsip metode MCVD, OVD, dan VAD untuk membuat preform silika</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami deposisi uap kimia untuk menghasilkan kaca silika ultra-murni.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami deposisi uap kimia untuk menghasilkan kaca silika ultra-murni.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip metode MCVD, OVD, dan VAD untuk membuat preform silika.</li><li>Alur verifikasi teknis: Pilih metode deposisi dalam (MCVD) atau luar (OVD/VAD); dilanjutkan Kendalikan aliran dopan untuk membentuk profil indeks target.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menganggap kaca jendela biasa cukup murni untuk ditarik menjadi serat komunikasi kilometeran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuatan preform menggunakan reaksi oksidasi $\text{SiCl}_4$ dan dopan $\text{GeCl}_4$ (penaik indeks bias inti) atau $\text{B}/\text{F}$ (penurun indeks selubung) guna menekan pengotor logam dan ion $\text{OH}^-$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih metode deposisi dalam (MCVD) atau luar (OVD/VAD); 2. Kendalikan aliran dopan untuk membentuk profil indeks target; 3. Konsolidasikan jelaga silika menjadi batang kaca padat transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa ion $\text{OH}^-$ harus ditekan hingga tingkat ppb (part per billion) pada pembuatan preform silika? <em>Kunci singkat:</em> Karena getaran ikatan O-H menimbulkan puncak serapan kuat sekitar $1.383\text{ nm}$ yang merusak jendela transmisi. <em>Latihan:</em> Dopan mana yang umum dipakai untuk menaikkan indeks bias inti?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep dasar deposisi preform tanpa menguraikan kinetika kimia reaktor.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kopling sumber cahaya (LED dan laser) ke dalam serat optik</em>, uraian ini membuka jalan menuju <em>Menara penarikan serat (draw tower) dan kekekalan laju volume</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kaca jendela biasa cukup murni untuk ditarik menjadi serat komunikasi kilometeran.</p>

  </details>

  <details>
  <summary><h3>B. Menara penarikan serat (draw tower) dan kekekalan laju volume</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kecepatan tarik serat dari laju umpan preform berdasarkan kekekalan massa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan tarik serat dari laju umpan preform berdasarkan kekekalan massa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Menara penarikan serat (draw tower) dan kekekalan laju volume.</li><li>Alur verifikasi teknis: Ukur diameter preform ($D_p$) dan target diameter serat ($D_f$); dilanjutkan Masukkan laju umpan preform ($v_p$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana membiarkan debu mikro menempel pada permukaan silika cair sebelum diberi jaket akrilat sehingga memicu retak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ujung preform dipanaskan hingga $\sim 2.000^\circ\text{C}$ lalu ditarik menjadi helai $125\,\mu\text{m}$; kekekalan volume menuntut $v_f D_f^2 = v_p D_p^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur diameter preform ($D_p$) dan target diameter serat ($D_f$); 2. Masukkan laju umpan preform ($v_p$); 3. Hitung kecepatan tarik gulung $v_f = v_p (D_p / D_f)^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Preform $D_p = 50\text{ mm}$ diumpankan pada $v_p = 1{,}0\text{ mm/menit}$ menjadi serat $D_f = 0{,}125\text{ mm}$. Hitung kecepatan tarik $v_f$ dalam $\text{m/menit}$. <em>Kunci singkat:</em> $v_f = 1{,}0 \times (50/0{,}125)^2 = 160.000\text{ mm/menit} = 160\text{ m/menit}$. <em>Latihan:</em> Hitung $v_f$ jika $D_p = 60\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keseimbangan massa penarikan tanpa membahas kontrol termal tungku grafit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip metode MCVD, OVD, dan VAD untuk membuat preform silika</em> dengan penerapan di <em>Pelapisan primer akrilat dan uji kekuatan tarik (proof test)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan debu mikro menempel pada permukaan silika cair sebelum diberi jaket akrilat sehingga memicu retak.</p>

  </details>

  <details>
  <summary><h3>C. Pelapisan primer akrilat dan uji kekuatan tarik (proof test)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melindungi permukaan kaca dari kelembapan dan menguji keandalan mekanis serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi permukaan kaca dari kelembapan dan menguji keandalan mekanis serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pelapisan primer akrilat dan uji kekuatan tarik (proof test).</li><li>Alur verifikasi teknis: Terapkan lapisan dalam lunak (peredam microbend) dan lapisan luar keras; dilanjutkan Lakukan curing UV instan sebelum serat menyentuh puli.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengupas jaket akrilat memakai tang kasar logam yang menggores kaca silika.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Segera setelah ditarik, serat dilapisi akrilat UV dua lapis untuk mencegah goresan mikro dan diuji tarik kontinu (proof test tipikal $100\text{ kpsi}$ atau $\sim 0{,}69\text{ GPa}$) guna menyaring cacat lemah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan lapisan dalam lunak (peredam microbend) dan lapisan luar keras; 2. Lakukan curing UV instan sebelum serat menyentuh puli; 3. Pastikan seluruh panjang kabel lolos uji proof test.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gaya proof test sebesar $8{,}5\text{ N}$ diterapkan pada serat silika diameter $125\,\mu\text{m}$ ($A \approx 1{,}23 \times 10^{-8}\text{ m}^2$), hitung tegangan tariknya. <em>Kunci singkat:</em> $\sigma = 8{,}5 / 1{,}23 \times 10^{-8} \approx 691\text{ MPa}$ ($\approx 100\text{ kpsi}$). <em>Latihan:</em> Mengapa pengujian tarik wajib dilakukan setelah pelapisan UV?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pelapisan pelindung produksi tanpa membahas mekanika fraktur kaca lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Menara penarikan serat (draw tower) dan kekekalan laju volume</em> agar siap dipakai pada analisis <em>Konsentrisitas inti-selubung dan toleransi geometri standar</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengupas jaket akrilat memakai tang kasar logam yang menggores kaca silika.</p>

  </details>

  <details>
  <summary><h3>D. Konsentrisitas inti-selubung dan toleransi geometri standar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami dampak eksentrisitas inti terhadap kemudahan penyambungan massal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami dampak eksentrisitas inti terhadap kemudahan penyambungan massal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Konsentrisitas inti-selubung dan toleransi geometri standar.</li><li>Alur verifikasi teknis: Ukur selisih pusat inti terhadap pusat selubung luar; dilanjutkan Pastikan non-circularity selubung $\le 1\%$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan toleransi geometri saat membeli serat murah tanpa sertifikat standar ITU-T.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar ITU-T G.652 membatasi kesalahan konsentrisitas inti-selubung $\le 0{,}6\,\mu\text{m}$ agar fusion splicer berbasis pelurusan selubung tetap menghasilkan rugi rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur selisih pusat inti terhadap pusat selubung luar; 2. Pastikan non-circularity selubung $\le 1\%$; 3. Gunakan splicer core-alignment untuk tautan kritis jarak jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua serat memiliki kesalahan konsentrisitas maksimum $0{,}6\,\mu\text{m}$ yang kebetulan berlawanan arah sehingga total offset $d = 1{,}2\,\mu\text{m}$ ($w_0 = 5\,\mu\text{m}$). Hitung rugi sambungan estimasi. <em>Kunci singkat:</em> $4{,}34 (1{,}2/5)^2 \approx 0{,}25\text{ dB}$. <em>Latihan:</em> Mengapa splicer core-alignment meniadakan masalah ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas spesifikasi geometri pabrik tanpa membahas sistem pengukuran interferometri preform.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pelapisan primer akrilat dan uji kekuatan tarik (proof test)</em> utuh, parameter di sini diteruskan ke <em>Penandaan kabel, struktur loose-tube vs tight-buffer, dan kode warna</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan toleransi geometri saat membeli serat murah tanpa sertifikat standar ITU-T.</p>

  </details>

  <details>
  <summary><h3>E. Penandaan kabel, struktur loose-tube vs tight-buffer, dan kode warna</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih konstruksi kabel luar/dalam gedung sesuai lingkungan mekanis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih konstruksi kabel luar/dalam gedung sesuai lingkungan mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penandaan kabel, struktur loose-tube vs tight-buffer, dan kode warna.</li><li>Alur verifikasi teknis: Identifikasi lokasi instalasi (tanam, udara, atau dalam rak); dilanjutkan Pilih selubung LSZH untuk ruangan berpenghuni.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memasang kabel luar ruang berisi gel mudah terbakar di dalam plafon kantor tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel loose-tube berisi gel penolak air melindungi serat dari regangan suhu luar ruang; tight-buffer lebih lentur dan tahan api untuk instalasi dalam gedung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi lokasi instalasi (tanam, udara, atau dalam rak); 2. Pilih selubung LSZH untuk ruangan berpenghuni; 3. Gunakan kode warna standar TIA-598 untuk identifikasi 12 serat per tube.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kabel berisi $4$ loose-tube dengan $12$ serat per tube. Berapa total kapasitas serat kabel tersebut? <em>Kunci singkat:</em> $4 \times 12 = 48$ serat. <em>Latihan:</em> Berapa total serat jika terdapat $8$ tube masing-masing $12$ serat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anatomi kabel praktis tanpa membahas teknik penggalian parit utilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Konsentrisitas inti-selubung dan toleransi geometri standar</em> dan mendasari keputusan pada <em>Asal mula birefringence linier akibat asimetri inti dan tegangan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kabel luar ruang berisi gel mudah terbakar di dalam plafon kantor tertutup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Birefringence dan Serat Pemelihara Polarisasi (PMF)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Birefringence dan Serat Pemelihara Polarisasi (PMF) melalui rangkaian materi: Asal mula birefringence linier akibat asimetri inti dan tegangan, Desain serat pemelihara polarisasi (Panda, Bow-Tie, dan inti elips), Kalkulus Jones dasar untuk melacak evolusi polarisasi di serat, Aplikasi PMF pada giroskop serat optik dan interferometer, Perbandingan biaya dan kerugian PMF terhadap serat standar.</p>

  <details>
  <summary><h3>A. Asal mula birefringence linier akibat asimetri inti dan tegangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa polarisasi cahaya acak berubah sepanjang serat standar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa polarisasi cahaya acak berubah sepanjang serat standar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Asal mula birefringence linier akibat asimetri inti dan tegangan.</li><li>Alur verifikasi teknis: Bedakan sumbu cepat ($n$ kecil) dan sumbu lambat ($n$ besar); dilanjutkan Hitung panjang ketukan (beat length) $L_B = \lambda / \Delta n$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira cahaya terpolarisasi linier tetap mempertahankan arah getarnya di ujung serat biasa sepanjang $10\text{ km}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat single-mode standar sebenarnya mendukung dua mode polarisasi ortogonal ($x$ dan $y$) yang hampir terdegenerasi; sedikit tekukan atau asimetri memicu selisih indeks $\Delta n = |n_x - n_y|$ sehingga keadaan polarisasi berputar acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan sumbu cepat ($n$ kecil) dan sumbu lambat ($n$ besar); 2. Hitung panjang ketukan (beat length) $L_B = \lambda / \Delta n$; 3. Evaluasi dampaknya pada sistem interferometer dan koheren.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat standar memiliki $\Delta n = 10^{-6}$ pada $\lambda = 1.550\text{ nm}$. Hitung beat length $L_B$. <em>Kunci singkat:</em> $L_B = (1{,}55 \times 10^{-6}) / 10^{-6} = 1{,}55\text{ m}$. <em>Latihan:</em> Hitung $L_B$ jika $\Delta n = 5 \times 10^{-4}$ (serat PM).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fenomena birefringence dasar tanpa membahas kompensasi DSP koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penandaan kabel, struktur loose-tube vs tight-buffer, dan kode warna</em>, uraian ini membuka jalan menuju <em>Desain serat pemelihara polarisasi (Panda, Bow-Tie, dan inti elips)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cahaya terpolarisasi linier tetap mempertahankan arah getarnya di ujung serat biasa sepanjang $10\text{ km}$.</p>

  </details>

  <details>
  <summary><h3>B. Desain serat pemelihara polarisasi (Panda, Bow-Tie, dan inti elips)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal mekanisme penyisipan tegangan mekanis terarah untuk mengunci polarisasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal mekanisme penyisipan tegangan mekanis terarah untuk mengunci polarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Desain serat pemelihara polarisasi (Panda, Bow-Tie, dan inti elips).</li><li>Alur verifikasi teknis: Suntikkan cahaya terpolarisasi sejajar tepat dengan sumbu cepat atau lambat; dilanjutkan Gunakan konektor kunci (keyed PM connector) untuk penyambungan.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyambung dua serat PM dengan selisih rotasi sudut sumbu $10^\circ$ sehingga PER langsung jatuh parah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat Panda dan Bow-Tie menempatkan batang kaca berkoefisien muai berbeda di kiri-kanan inti sehingga menciptakan tegangan permanen besar yang memisahkan kedua sumbu polarisasi secara tegas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Suntikkan cahaya terpolarisasi sejajar tepat dengan sumbu cepat atau lambat; 2. Gunakan konektor kunci (keyed PM connector) untuk penyambungan; 3. Ukur Polarization Extinction Ratio (PER).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika daya pada sumbu utama $1{,}0\text{ mW}$ dan bocor ke sumbu ortogonal $0{,}001\text{ mW}$, hitung PER dalam dB. <em>Kunci singkat:</em> $PER = 10\log_{10}(1/0{,}001) = 30\text{ dB}$. <em>Latihan:</em> Berapa persen daya yang bocor bila $PER = 20\text{ dB}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur PMF tanpa membahas analisis elastisitas termal batang penekan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Asal mula birefringence linier akibat asimetri inti dan tegangan</em> dengan penerapan di <em>Kalkulus Jones dasar untuk melacak evolusi polarisasi di serat</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung dua serat PM dengan selisih rotasi sudut sumbu $10^\circ$ sehingga PER langsung jatuh parah.</p>

  </details>

  <details>
  <summary><h3>C. Kalkulus Jones dasar untuk melacak evolusi polarisasi di serat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan rotasi polarisasi dan retardasi fase melalui perkalian matriks $2\times 2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan rotasi polarisasi dan retardasi fase melalui perkalian matriks $2\times 2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kalkulus Jones dasar untuk melacak evolusi polarisasi di serat.</li><li>Alur verifikasi teknis: Tulis vektor Jones masukan ternormalisasi; dilanjutkan Kalikan dengan matriks elemen (misal half-wave plate atau retarder).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana melupakan urutan perkalian matriks non-komutatif saat menggabungkan beberapa komponen optik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan polarisasi ditulis sebagai vektor Jones; elemen serat birefringent atau pelat gelombang dimodelkan oleh matriks $2\times 2$ yang mengubah fase relatif antar-komponen $E_x$ dan $E_y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis vektor Jones masukan ternormalisasi; 2. Kalikan dengan matriks elemen (misal half-wave plate atau retarder); 3. Cek apakah keluaran tetap linier, melingkar, atau elips.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gelombang masuk linier $45^\circ$ melewati serat sepanjang $L_B / 4$ (retardasi fase $\pi/2$). Bentuk polarisasi apa yang keluar? <em>Kunci singkat:</em> Polarisasi melingkar (circular polarization). <em>Latihan:</em> Apa bentuk polarisasi keluar jika panjang serat $L_B / 2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan vektor Jones tanpa membahas representasi bola Poincare lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Desain serat pemelihara polarisasi (Panda, Bow-Tie, dan inti elips)</em> agar siap dipakai pada analisis <em>Aplikasi PMF pada giroskop serat optik dan interferometer</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan urutan perkalian matriks non-komutatif saat menggabungkan beberapa komponen optik.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi PMF pada giroskop serat optik dan interferometer</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan kestabilan polarisasi dengan akurasi pengukuran fase presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kestabilan polarisasi dengan akurasi pengukuran fase presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Aplikasi PMF pada giroskop serat optik dan interferometer.</li><li>Alur verifikasi teknis: Verifikasi ketergantungan polarisasi perangkat hilir; dilanjutkan Minimalkan jumlah sambungan PM di sepanjang jalur.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memakai patch cord single-mode biasa pada input modulator $\text{LiNbO}_3$ sehingga daya keluaran berayun liar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat interferometrik (seperti sensor Sagnac dan modulator elektro-optik $\text{LiNbO}_3$) menuntut sinyal masukan berpolarisasi sejajar sumbu agar kontras interferensi tetap maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ketergantungan polarisasi perangkat hilir; 2. Minimalkan jumlah sambungan PM di sepanjang jalur; 3. Jaga kestabilan suhu koil sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila sudut polarisasi masukan ke modulator melenceng $\theta = 30^\circ$ dari sumbu optimal, berapa fraksi daya berguna yang tersisa ($\cos^2\theta$)? <em>Kunci singkat:</em> $\cos^2(30^\circ) = 0{,}75$ ($75\%$, rugi $1{,}25\text{ dB}$). <em>Latihan:</em> Berapa fraksi sisa jika melenceng $45^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alasan penggunaan PMF pada instrumen tanpa membahas kalibrasi giroskop.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kalkulus Jones dasar untuk melacak evolusi polarisasi di serat</em> utuh, parameter di sini diteruskan ke <em>Perbandingan biaya dan kerugian PMF terhadap serat standar</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai patch cord single-mode biasa pada input modulator $\text{LiNbO}_3$ sehingga daya keluaran berayun liar.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan biaya dan kerugian PMF terhadap serat standar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memutuskan kapan PMF wajib dipakai dan kapan serat biasa sudah memadai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan PMF wajib dipakai dan kapan serat biasa sudah memadai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan biaya dan kerugian PMF terhadap serat standar.</li><li>Alur verifikasi teknis: Tentukan apakah panjang jalur pendek (laboratorium/rak) atau panjang ($>10\text{ km}$); dilanjutkan Evaluasi anggaran biaya dan toleransi penyambungan.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan PMF di seluruh jaringan tulang punggung metro jarak jauh yang tidak memerlukannya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PMF memiliki harga jauh lebih tinggi dan atenuasi sedikit lebih besar dari SMF standar; oleh karena itu sistem telekomunikasi jarak jauh lebih memilih SMF plus pemrosesan sinyal digital penerima koheren.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah panjang jalur pendek (laboratorium/rak) atau panjang ($>10\text{ km}$); 2. Evaluasi anggaran biaya dan toleransi penyambungan; 3. Pilih PMF untuk panjang pendek sensitif polarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika PMF memiliki atenuasi $0{,}30\text{ dB/km}$ dibanding SMF $0{,}20\text{ dB/km}$, berapa selisih rugi pada jalur $20\text{ km}$? <em>Kunci singkat:</em> $20 \times (0{,}30 - 0{,}20) = 2{,}0\text{ dB}$. <em>Latihan:</em> Berapa persen daya lebih tinggi yang tiba pada SMF?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas trade-off praktis pemilihan PMF tanpa membahas analisis harga pasar.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Aplikasi PMF pada giroskop serat optik dan interferometer</em> dan mendasari keputusan pada <em>Struktur ridge, rib, dan strip waveguide pada platform fotonika terintegrasi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan PMF di seluruh jaringan tulang punggung metro jarak jauh yang tidak memerlukannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pandu Gelombang Terintegrasi (Fotonika Silikon & PLC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pandu Gelombang Terintegrasi (Fotonika Silikon & PLC) melalui rangkaian materi: Struktur ridge, rib, dan strip waveguide pada platform fotonika terintegrasi, Kopler arah (directional coupler) dan pembagi daya optik, Multi-Mode Interference (MMI) dan Y-splitter sebagai alternatif, Teknik kopel cahaya serat-ke-cip: edge coupler dan grating coupler, Pengantar serat kristal fotonik (PCF / hollow-core fiber).</p>

  <details>
  <summary><h3>A. Struktur ridge, rib, dan strip waveguide pada platform fotonika terintegrasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan pengurungan cahaya pada cip fotonik terhadap serat optik silinder.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pengurungan cahaya pada cip fotonik terhadap serat optik silinder.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Struktur ridge, rib, dan strip waveguide pada platform fotonika terintegrasi.</li><li>Alur verifikasi teknis: Hitung kontras indeks bias $\Delta n$ platform cip; dilanjutkan Pilih geometri strip (tekuk sangat tajam) atau rib (rugi rambat rendah).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira ukuran pandu gelombang silikon dapat sebesar inti serat $9\,\mu\text{m}$ tanpa menjadi sangat multimode.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fotonika silikon (SOI) memanfaatkan kontras indeks sangat besar antara silikon ($n \approx 3{,}48$) dan silika ($n \approx 1{,}44$) sehingga ukuran pandu gelombang menyusut menjadi ratusan nanometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kontras indeks bias $\Delta n$ platform cip; 2. Pilih geometri strip (tekuk sangat tajam) atau rib (rugi rambat rendah); 3. Pastikan kompatibilitas dengan proses fabrikasi CMOS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada platform SOI ($n_1 = 3{,}48, n_2 = 1{,}44$), hitung beda indeks relatif $\Delta = (n_1 - n_2)/n_1$. <em>Kunci singkat:</em> $\Delta = 2{,}04 / 3{,}48 \approx 58{,}6\%$ (jauh melampaui serat silika $\sim 0{,}3\text{–}1\%$!). <em>Latihan:</em> Apa keuntungan utama kontras indeks raksasa ini bagi ukuran cip?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengenalan geometri waveguide cip tanpa membahas litografi EBL.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perbandingan biaya dan kerugian PMF terhadap serat standar</em>, uraian ini membuka jalan menuju <em>Kopler arah (directional coupler) dan pembagi daya optik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran pandu gelombang silikon dapat sebesar inti serat $9\,\mu\text{m}$ tanpa menjadi sangat multimode.</p>

  </details>

  <details>
  <summary><h3>B. Kopler arah (directional coupler) dan pembagi daya optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan tumpang tindih medan evanescent untuk membagi cahaya antar dua pandu gelombang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan tumpang tindih medan evanescent untuk membagi cahaya antar dua pandu gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kopler arah (directional coupler) dan pembagi daya optik.</li><li>Alur verifikasi teknis: Tentukan rasio pembagian daya target (misal $50:50$ atau $90:10$); dilanjutkan Atur celah antar-inti untuk menentukan koefisien kopling $\kappa$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana membuat celah kopler terlalu lebar sehingga medan evanescent tidak saling tumpang tindih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua waveguide sejajar berjarak ratusan nanometer, energi berpindah bolak-balik secara periodik dengan panjang kopling $L_c = \pi / (2\kappa)$; mengatur panjang $L = L_c / 2$ menghasilkan splitter $50:50$ ($3\text{ dB}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio pembagian daya target (misal $50:50$ atau $90:10$); 2. Atur celah antar-inti untuk menentukan koefisien kopling $\kappa$; 3. Potong panjang interaksi $L = (\arcsin\sqrt{\eta}) / \kappa$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang kopling penuh $L_c = 100\,\mu\text{m}$, berapa panjang interaksi untuk membagi daya tepat $50:50$? <em>Kunci singkat:</em> $L = L_c / 2 = 50\,\mu\text{m}$. <em>Latihan:</em> Berapa persen daya yang berpindah jika $L = L_c$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar kopler arah tanpa membahas optimasi broadband toleran fabrikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Struktur ridge, rib, dan strip waveguide pada platform fotonika terintegrasi</em> dengan penerapan di <em>Multi-Mode Interference (MMI) dan Y-splitter sebagai alternatif</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat celah kopler terlalu lebar sehingga medan evanescent tidak saling tumpang tindih.</p>

  </details>

  <details>
  <summary><h3>C. Multi-Mode Interference (MMI) dan Y-splitter sebagai alternatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih struktur pembagi daya yang lebih tahan terhadap variasi proses fabrikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih struktur pembagi daya yang lebih tahan terhadap variasi proses fabrikasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Multi-Mode Interference (MMI) dan Y-splitter sebagai alternatif.</li><li>Alur verifikasi teknis: Evaluasi kebutuhan jumlah kanal keluaran ($1\times 2$, $1\times 4$, $1\times 8$); dilanjutkan Periksa lebar pita panjang gelombang.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana lupa menambahkan kelebihan rugi sisip (excess loss) saat menghitung anggaran daya splitter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Y-splitter simetris membagi daya merata di pita spektrum lebar; MMI memanfaatkan interferensi mandiri di dalam ruang multimode lebar untuk menghasilkan keluaran $1\times N$ yang sangat kompak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kebutuhan jumlah kanal keluaran ($1\times 2$, $1\times 4$, $1\times 8$); 2. Periksa lebar pita panjang gelombang; 3. Pilih MMI untuk rugi sisip rendah dan toleransi lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah splitter ideal $1\times 8$ membagi daya masukan ke delapan cabang sama besar. Berapa rugi pembagian teoritis per cabang dalam dB? <em>Kunci singkat:</em> $10\log_{10}(8) \approx 9{,}03\text{ dB}$. <em>Latihan:</em> Berapa rugi ideal untuk splitter $1\times 16$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip pembagi pasif cip tanpa membahas kalkulasi desain optik FTTH lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kopler arah (directional coupler) dan pembagi daya optik</em> agar siap dipakai pada analisis <em>Teknik kopel cahaya serat-ke-cip: edge coupler dan grating coupler</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kelebihan rugi sisip (excess loss) saat menghitung anggaran daya splitter.</p>

  </details>

  <details>
  <summary><h3>D. Teknik kopel cahaya serat-ke-cip: edge coupler dan grating coupler</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatasi perbedaan ukuran ekstrem antara serat ($MFD \approx 10\,\mu\text{m}$) dan silikon ($0{,}5\,\mu\text{m}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatasi perbedaan ukuran ekstrem antara serat ($MFD \approx 10\,\mu\text{m}$) dan silikon ($0{,}5\,\mu\text{m}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Teknik kopel cahaya serat-ke-cip: edge coupler dan grating coupler.</li><li>Alur verifikasi teknis: Bandingkan kebutuhan pengujian wafer (grating) vs rugi rendah pita lebar (edge); dilanjutkan Hitung periode kisi $\Lambda$ untuk grating coupler pada $\lambda$ target.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menempelkan serat single-mode langsung ke ujung waveguide silikon polos $500\text{ nm}$ tanpa struktur konverter mode.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Edge coupler menggunakan tirus terbalik (inverted taper) agar mode membesar menyamai serat dengan lebar pita sangat luas; grating coupler membelokkan cahaya vertikal ke atas sehingga mudah diuji di atas wafer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kebutuhan pengujian wafer (grating) vs rugi rendah pita lebar (edge); 2. Hitung periode kisi $\Lambda$ untuk grating coupler pada $\lambda$ target; 3. Pertimbangkan ketergantungan polarisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu transisi serat-ke-cip memiliki rugi $2{,}5\text{ dB}$, berapa total rugi kopel saat masuk dan keluar cip? <em>Kunci singkat:</em> $2 \times 2{,}5 = 5{,}0\text{ dB}$ (hampir $68\%$ daya hilang di antarmuka!). <em>Latihan:</em> Berapa rugi total bila edge coupler ditingkatkan menjadi $0{,}8\text{ dB}$ per sisi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas strategi kopel cip tanpa membahas pengemasan optomekanik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Multi-Mode Interference (MMI) dan Y-splitter sebagai alternatif</em> utuh, parameter di sini diteruskan ke <em>Pengantar serat kristal fotonik (PCF / hollow-core fiber)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan serat single-mode langsung ke ujung waveguide silikon polos $500\text{ nm}$ tanpa struktur konverter mode.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar serat kristal fotonik (PCF / hollow-core fiber)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal serat berpola lubang udara mikroskopis yang memandu cahaya melalui efek PBG atau anti-resonan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal serat berpola lubang udara mikroskopis yang memandu cahaya melalui efek PBG atau anti-resonan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengantar serat kristal fotonik (PCF / hollow-core fiber).</li><li>Alur verifikasi teknis: Identifikasi mekanisme pemanduan (modified TIR vs photonic bandgap); dilanjutkan Bandingkan ambang nonlinearitas hollow-core terhadap silika padat.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana melakukan fusion splicing berdaya busur tinggi biasa pada PCF sehingga lubang udaranya meleleh menutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat kristal fotonik mengatur susunan lubang udara sepanjang selubung sehingga mampu mencapai sifat single-mode tak berujung (endlessly single-mode), dispersi unik, atau memandu cahaya di udara kosong (hollow-core).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi mekanisme pemanduan (modified TIR vs photonic bandgap); 2. Bandingkan ambang nonlinearitas hollow-core terhadap silika padat; 3. Evaluasi tantangan penyambungan ke SMF standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cahaya merambat dalam hollow-core fiber berisi udara ($n \approx 1{,}00$) dibanding silika ($n \approx 1{,}46$). Berapa persen penurunan latensi propagasi? <em>Kunci singkat:</em> $(1{,}46 - 1{,}00)/1{,}46 \approx 31{,}5\%$ lebih cepat! <em>Latihan:</em> Hitung penghematan waktu tempuh pada jarak $1.000\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan PCF secara konseptual tanpa membahas simulasi mode bandgap numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Teknik kopel cahaya serat-ke-cip: edge coupler dan grating coupler</em> dan mendasari keputusan pada <em>Pengukuran profil indeks bias dekat-medan dan refracted near-field</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan fusion splicing berdaya busur tinggi biasa pada PCF sehingga lubang udaranya meleleh menutup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengukuran Parameter Pandu Gelombang dan Karakterisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran Parameter Pandu Gelombang dan Karakterisasi melalui rangkaian materi: Pengukuran profil indeks bias dekat-medan dan refracted near-field, Pengukuran apertur numerik (far-field scan) di laboratorium, Pengukuran panjang gelombang cutoff ($\lambda_c$) dengan metode tekuk, Pengukuran Mode Field Diameter (MFD) pada serat single-mode, Pengantar pengujian refleksi OTDR untuk pemetaan sambungan.</p>

  <details>
  <summary><h3>A. Pengukuran profil indeks bias dekat-medan dan refracted near-field</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi distribusi $n(r)$ pada preform dan serat jadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi distribusi $n(r)$ pada preform dan serat jadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran profil indeks bias dekat-medan dan refracted near-field.</li><li>Alur verifikasi teknis: Potong ujung serat rata sempurna dan celupkan ke cairan indeks cocok; dilanjutkan Pindai posisi radial melintasi inti dan selubung.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengukur ujung serat yang tergores kotor sehingga profil indeks terlihat berlubang palsu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode refracted near-field (RNF) memindai berkas laser terfokus melintasi diameter ujung serat sambil merekam cahaya yang lolos membias guna memetakan profil $n(r)$ dengan resolusi sub-mikrometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong ujung serat rata sempurna dan celupkan ke cairan indeks cocok; 2. Pindai posisi radial melintasi inti dan selubung; 3. Cocokkan profil ukur terhadap spesifikasi step atau graded.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengukuran RNF mendapati $n_1 = 1{,}465$ dan $n_2 = 1{,}455$, hitung nilai $NA$ aktual serat tersebut. <em>Kunci singkat:</em> $\sqrt{1{,}465^2 - 1{,}455^2} \approx 0{,}171$. <em>Latihan:</em> Hitung $\Delta$ relatifnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip karakterisasi profil indeks tanpa membahas perangkat optik kalibrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengantar serat kristal fotonik (PCF / hollow-core fiber)</em>, uraian ini membuka jalan menuju <em>Pengukuran apertur numerik (far-field scan) di laboratorium</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur ujung serat yang tergores kotor sehingga profil indeks terlihat berlubang palsu.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran apertur numerik (far-field scan) di laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan NA aktual serat multimode melalui pemetaan sudut pola cahaya keluar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan NA aktual serat multimode melalui pemetaan sudut pola cahaya keluar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran apertur numerik (far-field scan) di laboratorium.</li><li>Alur verifikasi teknis: Pastikan seluruh mode serat terisi seimbang (overfilled launch); dilanjutkan Pindai sudut $\theta$ dari $-30^\circ$ ke $+30^\circ$ di jarak jauh.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengukur pola radiasi terlalu dekat ke ujung serat (zona Fresnel) sehingga distribusi sudut belum terbentuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola pancaran jauh (far-field) diukur dengan memutar detektor foto melingkari ujung serat keluaran; nilai $NA$ umumnya didefinisikan pada sudut setengah daya turun ke $5\%$ dari puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh mode serat terisi seimbang (overfilled launch); 2. Pindai sudut $\theta$ dari $-30^\circ$ ke $+30^\circ$ di jarak jauh; 3. Ambil nilai $NA = \sin(\theta_{5\%})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil scan menunjukkan intensitas turun ke $5\%$ pada sudut $\theta = 11{,}5^\circ$ di udara. Hitung $NA$. <em>Kunci singkat:</em> $\sin(11{,}5^\circ) \approx 0{,}20$. <em>Latihan:</em> Berapa $NA$ jika titik $5\%$ berada pada $\theta = 17{,}5^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas uji far-field standar tanpa membahas metode near-field CCD kamera.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran profil indeks bias dekat-medan dan refracted near-field</em> dengan penerapan di <em>Pengukuran panjang gelombang cutoff ($\lambda_c$) dengan metode tekuk</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur pola radiasi terlalu dekat ke ujung serat (zona Fresnel) sehingga distribusi sudut belum terbentuk.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran panjang gelombang cutoff ($\lambda_c$) dengan metode tekuk</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan batas bawah operasi single-mode serat sesuai standar IEC/ITU-T.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan batas bawah operasi single-mode serat sesuai standar IEC/ITU-T.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran panjang gelombang cutoff ($\lambda_c$) dengan metode tekuk.</li><li>Alur verifikasi teknis: Rekam daya keluar $P_1(\lambda)$ saat serat berloop besar dan $P_2(\lambda)$ saat ditekuk kecil; dilanjutkan Plot rasio $10\log_{10}(P_1/P_2)$ terhadap $\lambda$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memotong sampel terlalu panjang atau terlalu pendek tanpa mengikuti aturan standar $2\text{ m}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang cutoff diukur dengan membandingkan spektrum daya transmisi serat lurus ($L = 2\text{ m}$) terhadap serat yang ditekuk satu lilitan ($R = 140\text{ mm}$) guna memadamkan mode $LP_{11}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam daya keluar $P_1(\lambda)$ saat serat berloop besar dan $P_2(\lambda)$ saat ditekuk kecil; 2. Plot rasio $10\log_{10}(P_1/P_2)$ terhadap $\lambda$; 3. Baca $\lambda_c$ tepat saat selisih turun ke $0{,}1\text{ dB}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva selisih daya berada di $1{,}2\text{ dB}$ pada $1.200\text{ nm}$, turun ke $0{,}1\text{ dB}$ pada $1.260\text{ nm}$, dan $0{,}0\text{ dB}$ pada $1.310\text{ nm}$. Berapa nilai $\lambda_c$ terukur? <em>Kunci singkat:</em> $1.260\text{ nm}$. <em>Latihan:</em> Apakah serat aman single-mode di $\lambda = 1.310\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas protokol ukur cutoff serat tanpa membahas pengaruh kabel luar terhadap $\lambda_{cc}$.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengukuran apertur numerik (far-field scan) di laboratorium</em> agar siap dipakai pada analisis <em>Pengukuran Mode Field Diameter (MFD) pada serat single-mode</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong sampel terlalu panjang atau terlalu pendek tanpa mengikuti aturan standar $2\text{ m}$.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran Mode Field Diameter (MFD) pada serat single-mode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lebar Gaussian efektif untuk prediksi akurat rugi sambungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lebar Gaussian efektif untuk prediksi akurat rugi sambungan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran Mode Field Diameter (MFD) pada serat single-mode.</li><li>Alur verifikasi teknis: Pasang sumber laser stabil pada $\lambda$ operasi ($1.310$ atau $1.550\text{ nm}$); dilanjutkan Ukur daya terhadap pergeseran lateral $d$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengukur $MFD$ pada $1.310\text{ nm}$ lalu langsung memakainya untuk perhitungan sambungan di $1.550\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MFD diperoleh dari lebar distribusi daya far-field memakai definisi Petermann II atau dari pergeseran offset melintang dua ujung serat yang digerakkan mikrometer presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang sumber laser stabil pada $\lambda$ operasi ($1.310$ atau $1.550\text{ nm}$); 2. Ukur daya terhadap pergeseran lateral $d$; 3. Cocokkan kurva Gaussian $e^{-d^2 / w_0^2}$ untuk mendapatkan $MFD = 2w_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat dua ujung serat digeser lateral sebesar $d = 5{,}0\,\mu\text{m}$, daya transmisi turun ke faktor $e^{-1}$ ($\approx 36{,}8\%$). Berapa besar $w_0$ dan $MFD$? <em>Kunci singkat:</em> $w_0 = 5{,}0\,\mu\text{m}$; $MFD = 10{,}0\,\mu\text{m}$. <em>Latihan:</em> Berapa nilai $MFD$ di $\lambda = 1.310\text{ nm}$ dibanding $1.550\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ekstraksi $MFD$ tanpa menguraikan integrasi numerik Petermann II.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran panjang gelombang cutoff ($\lambda_c$) dengan metode tekuk</em> utuh, parameter di sini diteruskan ke <em>Pengantar pengujian refleksi OTDR untuk pemetaan sambungan</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $MFD$ pada $1.310\text{ nm}$ lalu langsung memakainya untuk perhitungan sambungan di $1.550\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar pengujian refleksi OTDR untuk pemetaan sambungan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal cara kerja Optical Time-Domain Reflectometer melacak cacat di sepanjang serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal cara kerja Optical Time-Domain Reflectometer melacak cacat di sepanjang serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengantar pengujian refleksi OTDR untuk pemetaan sambungan.</li><li>Alur verifikasi teknis: Hitung jarak $z = c t / (2 n_g)$ dari waktu tunda pantulan; dilanjutkan Bedakan penurunan anak tangga tanpa lonjakan (splice) dari lonjakan tajam (konektor/patah).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memasukkan nilai indeks grup $n_g$ salah sehingga posisi galian perbaikan kabel meleset ratusan meter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OTDR mengirimkan pulsa cahaya pendek dan mengukur hamburan balik Rayleigh serta pantulan Fresnel terhadap waktu untuk memetakan lokasi sambungan, tekukan, dan ujung putus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak $z = c t / (2 n_g)$ dari waktu tunda pantulan; 2. Bedakan penurunan anak tangga tanpa lonjakan (splice) dari lonjakan tajam (konektor/patah); 3. Pilih lebar pulsa sesuai jarak ukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa balik dari sambungan tiba setelah $t = 20\,\mu\text{s}$ pada serat dengan indeks grup $n_g = 1{,}468$. Hitung jarak lokasi sambungan. <em>Kunci singkat:</em> $z = (3 \times 10^8 \times 20 \times 10^{-6}) / (2 \times 1{,}468) \approx 2{,}04\text{ km}$. <em>Latihan:</em> Mengapa terdapat faktor pembagi $2$ pada rumus jarak OTDR?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan prinsip jarak OTDR tanpa membahas analisis redaman total (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengukuran Mode Field Diameter (MFD) pada serat single-mode</em> dan mendasari keputusan pada <em>Studi kasus 1: Verifikasi single-mode pada serat standar ITU-T G.652</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai indeks grup $n_g$ salah sehingga posisi galian perbaikan kabel meleset ratusan meter.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi Kasus Pandu Gelombang dan Perancangan Tautan Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Pandu Gelombang dan Perancangan Tautan Dasar melalui rangkaian materi: Studi kasus 1: Verifikasi single-mode pada serat standar ITU-T G.652, Studi kasus 2: Memilih serat OM4 vs OS2 untuk kampus $500\text{ m}$, Studi kasus 3: Rugi kopel antara laser VCSEL, lensa, dan serat multimode, Studi kasus 4: Efek tekukan instalasi kotak sambungan pada serat G.652 vs G.657, Studi kasus 5: Evaluasi sambungan serat berbeda merek/batch.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Verifikasi single-mode pada serat standar ITU-T G.652</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa operasi single-mode serat G.652D di jendela $1.310$ dan $1.550\text{ nm}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa operasi single-mode serat G.652D di jendela $1.310$ dan $1.550\text{ nm}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 1: Verifikasi single-mode pada serat standar ITU-T G.652.</li><li>Alur verifikasi teknis: Hitung nilai $V$ pada kedua jendela panjang gelombang; dilanjutkan Bandingkan dengan batas $2{,}405$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana panik melihat $V$ step-index teoritis $>2{,}4$ di $1.310\text{ nm}$ tanpa mengecek perbedaan profil aktual kabel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat G.652D memiliki diameter inti efektif $\sim 8{,}2\,\mu\text{m}$, $MFD \approx 9{,}2\,\mu\text{m}$ di $1.310\text{ nm}$ dan $10{,}4\,\mu\text{m}$ di $1.550\text{ nm}$, serta $NA \approx 0{,}14$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai $V$ pada kedua jendela panjang gelombang; 2. Bandingkan dengan batas $2{,}405$; 3. Evaluasi ukuran $MFD$ menggunakan rumus Marcuse.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $a = 4{,}1\,\mu\text{m}$ dan $NA = 0{,}14$, hitung $V$ di $\lambda = 1.310\text{ nm}$ dan $\lambda = 1.550\text{ nm}$. <em>Kunci singkat:</em> Di $1.310\text{ nm}$, $V \approx 2{,}75$ (teoritis sedikit di atas $2{,}405$, tetapi praktis cutoff kabel $<1.260\text{ nm}$); di $1.550\text{ nm}$, $V \approx 2{,}33$ (single-mode murni). <em>Latihan:</em> Mengapa ukuran $MFD$ lebih besar pada $1.550\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada analisis parameter panduan G.652 tanpa membahas dispersi kromatiknya (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengantar pengujian refleksi OTDR untuk pemetaan sambungan</em>, uraian ini membuka jalan menuju <em>Studi kasus 2: Memilih serat OM4 vs OS2 untuk kampus $500\text{ m}$</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Panik melihat $V$ step-index teoritis $>2{,}4$ di $1.310\text{ nm}$ tanpa mengecek perbedaan profil aktual kabel.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Memilih serat OM4 vs OS2 untuk kampus $500\text{ m}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan trade-off jumlah mode, jarak, dan biaya transceiver.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan trade-off jumlah mode, jarak, dan biaya transceiver.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 2: Memilih serat OM4 vs OS2 untuk kampus $500\text{ m}$.</li><li>Alur verifikasi teknis: Periksa jarak fisik maksimum termasuk jalur cadangan; dilanjutkan Bandingkan batas kecepatan dan biaya total (kabel + modul optik).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memilih kabel hanya dari harga per meter termurah tanpa memperhitungkan kebutuhan upgrade bandwidth.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tautan gedung kampus $500\text{ m}$, serat multimode OM4 sudah mencapai batas jarak $10\text{ Gbps}$, sedangkan single-mode OS2 siap ditingkatkan hingga $100\text{ Gbps}$ atau lebih tanpa mengganti kabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jarak fisik maksimum termasuk jalur cadangan; 2. Bandingkan batas kecepatan dan biaya total (kabel + modul optik); 3. Rencanakan kapasitas cadangan untuk $10$ tahun ke depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jalur fisik $450\text{ m}$ plus $50\text{ m}$ cadangan gulung ($500\text{ m}$), sementara OM4 mendukung $10\text{G}$ hingga $400\text{ m}$ saja, pilihan mana yang wajib diambil? <em>Kunci singkat:</em> Single-mode OS2 ($G.652D$), karena OM4 tidak memenuhi jarak $500\text{ m}$. <em>Latihan:</em> Apa risiko jika memaksa memakai OM4 di atas spesifikasi jaraknya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan pemilihan jenis kabel kampus tanpa membahas desain routing IP.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Studi kasus 1: Verifikasi single-mode pada serat standar ITU-T G.652</em> dengan penerapan di <em>Studi kasus 3: Rugi kopel antara laser VCSEL, lensa, dan serat multimode</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kabel hanya dari harga per meter termurah tanpa memperhitungkan kebutuhan upgrade bandwidth.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Rugi kopel antara laser VCSEL, lensa, dan serat multimode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung total rugi penyuntikan dan konektor pada tautan pendek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total rugi penyuntikan dan konektor pada tautan pendek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 3: Rugi kopel antara laser VCSEL, lensa, dan serat multimode.</li><li>Alur verifikasi teknis: Pastikan sudut divergensi berkas pasca-lensa lebih kecil dari $\theta_a$ serat; dilanjutkan Pastikan ukuran spot lebih kecil dari diameter inti.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengurangkan angka dB langsung dari satuan mW tanpa mengkonversi keduanya ke domain yang sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan lensa pemfokus kecil mencocokkan sudut pancar laser dengan kerucut $NA$ serat sehingga meminimalkan rugi pantul dan ketakcocokan sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sudut divergensi berkas pasca-lensa lebih kecil dari $\theta_a$ serat; 2. Pastikan ukuran spot lebih kecil dari diameter inti; 3. Jumlahkan seluruh rugi antarmuka dalam dB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya keluaran laser $2{,}0\text{ mW}$ ($+3\text{ dBm}$) melewati rugi kopel $1{,}5\text{ dB}$ dan $2$ konektor masing-masing $0{,}5\text{ dB}$. Hitung daya optik yang masuk serat. <em>Kunci singkat:</em> $+3 - 1{,}5 - 1{,}0 = +0{,}5\text{ dBm}$ ($\approx 1{,}12\text{ mW}$). <em>Latihan:</em> Berapa daya keluar bila konektor diganti jenis kotor berugi $2{,}0\text{ dB}$ per buah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas budget daya kopel sederhana tanpa menghitung atenuasi panjang serat (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Studi kasus 2: Memilih serat OM4 vs OS2 untuk kampus $500\text{ m}$</em> agar siap dipakai pada analisis <em>Studi kasus 4: Efek tekukan instalasi kotak sambungan pada serat G.652 vs G.657</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan angka dB langsung dari satuan mW tanpa mengkonversi keduanya ke domain yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Efek tekukan instalasi kotak sambungan pada serat G.652 vs G.657</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi pengurangan radius tekuk aman terhadap kerugian daya tautan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pengurangan radius tekuk aman terhadap kerugian daya tautan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 4: Efek tekukan instalasi kotak sambungan pada serat G.652 vs G.657.</li><li>Alur verifikasi teknis: Ukur radius tekuk paling sempit pada jalur kotak distribusi; dilanjutkan Bandingkan terhadap spesifikasi pabrikan pada $1.550\text{ nm}$ (paling sensitif tekuk).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menguji kelulusan instalasi tekuk hanya di $1.310\text{ nm}$ lalu langsung menyalakan sinyal $1.550\text{ nm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada instalasi padat di dinding apartemen, serat tahan tekuk G.657 mampu mempertahankan rugi $<0{,}1\text{ dB}$ per lilitan rapat dibandingkan lonjakan beberapa dB pada G.652.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur radius tekuk paling sempit pada jalur kotak distribusi; 2. Bandingkan terhadap spesifikasi pabrikan pada $1.550\text{ nm}$ (paling sensitif tekuk); 3. Pilih G.657 bila radius $<30\text{ mm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa jendela $1.550\text{ nm}$ jauh lebih sensitif terhadap rugi tekuk makro dibanding $1.310\text{ nm}$? <em>Kunci singkat:</em> Karena pada panjang gelombang lebih besar nilai $V$ turun sehingga mode lebih longgar terkurung di inti dan lebih mudah bocor. <em>Latihan:</em> Apa risiko membiarkan serat tertekuk tajam dalam waktu bertahun-tahun?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan kepekaan tekuk praktis tanpa membahas rumus rugi tekuk Marcuse rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Studi kasus 3: Rugi kopel antara laser VCSEL, lensa, dan serat multimode</em> utuh, parameter di sini diteruskan ke <em>Studi kasus 5: Evaluasi sambungan serat berbeda merek/batch</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji kelulusan instalasi tekuk hanya di $1.310\text{ nm}$ lalu langsung menyalakan sinyal $1.550\text{ nm}$.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi sambungan serat berbeda merek/batch</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi rugi akibat sedikit selisih $MFD$ pada splicer otomatis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi rugi akibat sedikit selisih $MFD$ pada splicer otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 5: Evaluasi sambungan serat berbeda merek/batch.</li><li>Alur verifikasi teknis: Baca nilai $MFD$ aktual pada sertifikat masing-masing gulungan serat; dilanjutkan Hitung rugi ketakcocokan mode inheren.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyalahkan teknisi splicer karena rugi tidak bisa nol padahal penyebabnya adalah beda $MFD$ antar-pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kecil $MFD$ antara dua pabrik ($w_1$ vs $w_2$) menimbulkan rugi inheren $\alpha_{MFD} = -20\log_{10}(2 w_1 w_2 / (w_1^2 + w_2^2))$ bahkan ketika pusat inti sejajar sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai $MFD$ aktual pada sertifikat masing-masing gulungan serat; 2. Hitung rugi ketakcocokan mode inheren; 3. Pastikan nilai masih berada dalam anggaran rugi sambungan kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat A memiliki $MFD = 9{,}2\,\mu\text{m}$ dan Serat B $MFD = 10{,}4\,\mu\text{m}$ pada sambungan sempurna. Hitung rugi ketakcocokan $MFD$. <em>Kunci singkat:</em> $2(9{,}2)(10{,}4) / (9{,}2^2 + 10{,}4^2) = 191{,}36 / 192{,}8 \approx 0{,}9925 \Rightarrow \alpha_{MFD} \approx 0{,}065\text{ dB}$. <em>Latihan:</em> Hitung rugi bila $MFD$ berbeda jauh ($8{,}0$ vs $11{,}0\,\mu\text{m}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rugi mismatch mode spesifik tanpa membahas kalibrasi daya busur splicer.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Studi kasus 4: Efek tekukan instalasi kotak sambungan pada serat G.652 vs G.657</em> dan mendasari keputusan pada <em>Prinsip kopler Fused Biconical Taper (FBT) untuk pembagi serat</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan teknisi splicer karena rugi tidak bisa nol padahal penyebabnya adalah beda $MFD$ antar-pabrik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kopling Antar-Serat, Fused Biconical Taper, dan Komponen Pasif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kopling Antar-Serat, Fused Biconical Taper, dan Komponen Pasif melalui rangkaian materi: Prinsip kopler Fused Biconical Taper (FBT) untuk pembagi serat, Matriks transfer kopler $2\times 2$ dan sifat konservasi energi, Combiner pompa dan WDM kopler pasif untuk dua panjang gelombang, Serat attenuator pasif (VOA) dan terminator bebas pantulan, Arrayed Waveguide Grating (AWG) untuk multiplexing banyak kanal, Ringkasan antarmuka komponen pasif sebelum analisis mode vektor lanjut.</p>

  <details>
  <summary><h3>A. Prinsip kopler Fused Biconical Taper (FBT) untuk pembagi serat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana peleburan dan penarikan dua serat berdekatan membagi daya optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana peleburan dan penarikan dua serat berdekatan membagi daya optik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip kopler Fused Biconical Taper (FBT) untuk pembagi serat.</li><li>Alur verifikasi teknis: Kelupas jaket kedua serat di area interaksi; dilanjutkan Panaskan dan tarik perlahan sambil memantau daya keluaran port.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira kopler FBT memiliki rugi seragam di seluruh pita $1.260\text{–}1.625\text{ nm}$ tanpa memperhatikan ketergantungan panjang gelombang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kopler FBT menyatukan dua serat paralel pada zona tirus panas sehingga medan evanescent kedua inti saling tumpang tindih; panjang zona lebur mengatur rasio pembagian ($50:50$, $90:10$, atau $99:1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelupas jaket kedua serat di area interaksi; 2. Panaskan dan tarik perlahan sambil memantau daya keluaran port; 3. Hentikan penarikan tepat saat rasio pembagian target tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kopler tap $95:5$ memiliki daya masuk $10\text{ mW}$. Berapa daya pada port utama (through) dan port sadapan (tap)? <em>Kunci singkat:</em> Port utama $9{,}5\text{ mW}$ (rugi $0{,}22\text{ dB}$); port tap $0{,}5\text{ mW}$ (rugi $13{,}0\text{ dB}$). <em>Latihan:</em> Hitung rugi pembagian teoritis pada kopler $90:10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komponen pasif FBT berbasis serat tanpa membahas kopler planar chip SOI (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Studi kasus 5: Evaluasi sambungan serat berbeda merek/batch</em>, uraian ini membuka jalan menuju <em>Matriks transfer kopler $2\times 2$ dan sifat konservasi energi</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kopler FBT memiliki rugi seragam di seluruh pita $1.260\text{–}1.625\text{ nm}$ tanpa memperhatikan ketergantungan panjang gelombang.</p>

  </details>

  <details>
  <summary><h3>B. Matriks transfer kopler $2\times 2$ dan sifat konservasi energi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan hubungan amplitudo medan masukan dan keluaran kopler ideal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan hubungan amplitudo medan masukan dan keluaran kopler ideal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Matriks transfer kopler $2\times 2$ dan sifat konservasi energi.</li><li>Alur verifikasi teknis: Tulis matriks transfer $2\times 2$ kopler ideal; dilanjutkan Pastikan jumlah daya kedua port keluar sama dengan daya masuk.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana melupakan pergeseran fase $\pi/2$ antar-port silang ketika merancang interferometer Mach-Zehnder serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kopler $2\times 2$ tanpa rugi dengan rasio daya $\kappa^2$, port silang (cross) menerima pergeseran fase $\pi/2$ relatif terhadap port lurus (through) sesuai sifat uniter matriks transfer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis matriks transfer $2\times 2$ kopler ideal; 2. Pastikan jumlah daya kedua port keluar sama dengan daya masuk; 3. Gunakan beda fase $\pi/2$ saat merangkai interferometer serat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua gelombang berdaya sama masuk ke kedua port masukan kopler $50:50$ dengan beda fase $\pi/2$. Bagaimana distribusi daya kedua port keluaran? <em>Kunci singkat:</em> Seluruh daya bergabung ke satu port keluaran ($100\%$) dan nol di port lainnya (interferensi konstruktif-destruktif). <em>Latihan:</em> Apa yang terjadi jika beda fasenya tepat $0\text{ rad}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada analisis matriks ideal tanpa membahas ketergantungan polarisasi kopler.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip kopler Fused Biconical Taper (FBT) untuk pembagi serat</em> dengan penerapan di <em>Combiner pompa dan WDM kopler pasif untuk dua panjang gelombang</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pergeseran fase $\pi/2$ antar-port silang ketika merancang interferometer Mach-Zehnder serat.</p>

  </details>

  <details>
  <summary><h3>C. Combiner pompa dan WDM kopler pasif untuk dua panjang gelombang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan dua warna berbeda (misal $980\text{ nm}$ dan $1.550\text{ nm}$) ke dalam satu serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dua warna berbeda (misal $980\text{ nm}$ dan $1.550\text{ nm}$) ke dalam satu serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Combiner pompa dan WDM kopler pasif untuk dua panjang gelombang.</li><li>Alur verifikasi teknis: Tentukan kedua pita panjang gelombang yang ingin digabung; dilanjutkan Atur panjang zona tirus agar $\lambda_1$ pindah $100\%$ dan $\lambda_2$ tetap $100\%$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memakai kopler broadband $50:50$ biasa sebagai penggabung pompa-sinyal sehingga separuh daya terbuang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kopler WDM FBT memanfaatkan fakta bahwa panjang kopling bergantung pada $\lambda$: satu panjang gelombang berpasangan penuh ke serat target sementara panjang gelombang lain tetap lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kedua pita panjang gelombang yang ingin digabung; 2. Atur panjang zona tirus agar $\lambda_1$ pindah $100\%$ dan $\lambda_2$ tetap $100\%$; 3. Evaluasi isolasi kanal antar-port.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>WDM kopler $980/1.550\text{ nm}$ memiliki isolasi $20\text{ dB}$ pada port sinyal. Jika daya pompa $980\text{ nm}$ masuk $100\text{ mW}$, berapa daya pompa bocor ke port sinyal? <em>Kunci singkat:</em> $10^{-2} \times 100 = 1{,}0\text{ mW}$. <em>Latihan:</em> Mengapa isolasi tinggi penting sebelum masuk ke fotodetektor sinyal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas WDM kopler serat sederhana tanpa membahas filter thin-film DWDM rapat.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Matriks transfer kopler $2\times 2$ dan sifat konservasi energi</em> agar siap dipakai pada analisis <em>Serat attenuator pasif (VOA) dan terminator bebas pantulan</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kopler broadband $50:50$ biasa sebagai penggabung pompa-sinyal sehingga separuh daya terbuang.</p>

  </details>

  <details>
  <summary><h3>D. Serat attenuator pasif (VOA) dan terminator bebas pantulan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menekan daya berlebih atau menutup ujung serat tak terpakai tanpa memicu pantulan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menekan daya berlebih atau menutup ujung serat tak terpakai tanpa memicu pantulan balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat attenuator pasif (VOA) dan terminator bebas pantulan.</li><li>Alur verifikasi teknis: Pasang terminator APC/no-reflect pada seluruh port splitter yang belum berpelanggan; dilanjutkan Pilih nilai attenuator tetap ($3, 5, 10\text{ dB}$) untuk mencegah saturasi penerima.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana membiarkan ujung serat aktif terbuka tanpa tutup terminator sehingga pantulan balik merusak kestabilan laser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminator serat menggunakan potongan miring atau gel penyerap indeks cocok untuk meniadakan pantulan Fresnel $4\%$ di ujung terbuka; attenuator pasif meredam daya terukur memakai doping ion penyerap atau offset celah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang terminator APC/no-reflect pada seluruh port splitter yang belum berpelanggan; 2. Pilih nilai attenuator tetap ($3, 5, 10\text{ dB}$) untuk mencegah saturasi penerima; 3. Verifikasi ORL jalur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ujung serat datar terbuka memantulkan $3{,}5\%$ daya ($ORL \approx 14{,}6\text{ dB}$). Jika ditutup terminator berkualitas ($ORL = 55\text{ dB}$), berapa dB perbaikan pantulan baliknya? <em>Kunci singkat:</em> $55 - 14{,}6 = 40{,}4\text{ dB}$ lebih bersih! <em>Latihan:</em> Mengapa port PON kosong wajib diberi penutup terminasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas proteksi ujung pasif tanpa membahas VOA elektronik MEMS.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Combiner pompa dan WDM kopler pasif untuk dua panjang gelombang</em> utuh, parameter di sini diteruskan ke <em>Arrayed Waveguide Grating (AWG) untuk multiplexing banyak kanal</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ujung serat aktif terbuka tanpa tutup terminator sehingga pantulan balik merusak kestabilan laser.</p>

  </details>

  <details>
  <summary><h3>E. Arrayed Waveguide Grating (AWG) untuk multiplexing banyak kanal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana perbedaan panjang jalur optik memisahkan puluhan panjang gelombang sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana perbedaan panjang jalur optik memisahkan puluhan panjang gelombang sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Arrayed Waveguide Grating (AWG) untuk multiplexing banyak kanal.</li><li>Alur verifikasi teknis: Hitung orde difraksi $m = n_c \Delta L / \lambda_0$; dilanjutkan Evaluasi spasi kanal ($100\text{ GHz}$ atau $50\text{ GHz}$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memilih AWG tipe Gaussian sempit untuk jaringan DWDM berantai banyak sehingga toleransi drift laser sangat sempit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AWG bertindak sebagai prisma optik di atas cip silika/silikon: cahaya dipancarkan melalui ruang difraksi bebas menuju susunan pandu gelombang dengan beda panjang konstan $\Delta L$, sehingga tiap panjang gelombang terfokus ke port keluaran berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung orde difraksi $m = n_c \Delta L / \lambda_0$; 2. Evaluasi spasi kanal ($100\text{ GHz}$ atau $50\text{ GHz}$); 3. Pastikan rugi sisip seragam lintas kanal (flat-top vs Gaussian).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah AWG $40$ kanal dengan spasi $100\text{ GHz}$ ($0{,}8\text{ nm}$) menutupi rentang panjang gelombang berapa nanometer? <em>Kunci singkat:</em> $40 \times 0{,}8 = 32\text{ nm}$ (hampir penuh menutupi pita C-band!). <em>Latihan:</em> Hitung jumlah kanal bila spasi diperapat menjadi $50\text{ GHz}$ ($0{,}4\text{ nm}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan prinsip dasar AWG pasif tanpa menguraikan rancangan ruang Rowland.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serat attenuator pasif (VOA) dan terminator bebas pantulan</em> dan mendasari keputusan pada <em>Ringkasan antarmuka komponen pasif sebelum analisis mode vektor lanjut</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih AWG tipe Gaussian sempit untuk jaringan DWDM berantai banyak sehingga toleransi drift laser sangat sempit.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan antarmuka komponen pasif sebelum analisis mode vektor lanjut</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa akumulasi rugi pasif dan isolasi pada subsistem pandu gelombang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa akumulasi rugi pasif dan isolasi pada subsistem pandu gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Ringkasan antarmuka komponen pasif sebelum analisis mode vektor lanjut.</li><li>Alur verifikasi teknis: Petakan seluruh kopler, WDM, dan terminator di skema jaringan; dilanjutkan Jumlahkan rugi sisip kasus terburuk dalam dB.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan akumulasi rugi komponen pasif kecil yang bila digabung dapat memangkas beberapa dB anggaran daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mendalami solusi vektor Maxwell (Bab 13) dan topik khusus (Bab 14–17), perancang wajib mampu menghitung total rugi sisip, rasio pembagian, dan pantulan dari seluruh elemen pasif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan seluruh kopler, WDM, dan terminator di skema jaringan; 2. Jumlahkan rugi sisip kasus terburuk dalam dB; 3. Verifikasi kecukupan isolasi dan ORL sebelum penyambungan ke serat utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal melewati satu kopler $90:10$ (port $90\%$, rugi $0{,}5\text{ dB}$), satu WDM kopler ($0{,}6\text{ dB}$), dan satu pasang konektor APC ($0{,}4\text{ dB}$). Hitung total rugi pasifnya. <em>Kunci singkat:</em> $0{,}5 + 0{,}6 + 0{,}4 = 1{,}5\text{ dB}$. <em>Latihan:</em> Berapa total rugi jika sinyal diambil melalui port $10\%$ ($10{,}5\text{ dB}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup cakupan komponen pasif Bab 12 sebagai jembatan menuju analisis mode hibrida vektor di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Arrayed Waveguide Grating (AWG) untuk multiplexing banyak kanal</em>, uraian ini membuka jalan menuju <em>Persamaan Maxwell dalam serat silinder dielektrik tak bermagnet</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan akumulasi rugi komponen pasif kecil yang bila digabung dapat memangkas beberapa dB anggaran daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mode Hibrida HE/EH dan Analisis Maxwell Vektor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mode Hibrida HE/EH dan Analisis Maxwell Vektor melalui rangkaian materi: Persamaan Maxwell dalam serat silinder dielektrik tak bermagnet, Perbedaan mode TE, TM, HE, dan EH berdasarkan dominansi aksial, Degenerasi mode hibrida menjadi grup mode $LP_{lm}$, Kecepatan fase ($v_p$) versus kecepatan grup ($v_g$) pada mode serat, Penentuan konstanta propagasi ternormalisasi $b(V)$.</p>

  <details>
  <summary><h3>A. Persamaan Maxwell dalam serat silinder dielektrik tak bermagnet</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami asal persamaan gelombang untuk komponen longitudinal $E_z$ dan $H_z$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami asal persamaan gelombang untuk komponen longitudinal $E_z$ dan $H_z$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persamaan Maxwell dalam serat silinder dielektrik tak bermagnet.</li><li>Alur verifikasi teknis: Tulis persamaan Maxwell untuk medium homogen isotrop ($\epsilon = n^2\epsilon_0$); dilanjutkan Ubah ke koordinat silinder $(r,\phi,z)$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengasumsikan seluruh mode serat berindeks kontras tinggi selalu murni TE atau TM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada serat optik tanpa muatan bebas, solusi umum Maxwell diekspresikan lewat komponen aksial $E_z$ dan $H_z$ yang menghasilkan seluruh komponen transversal ($E_r, E_\phi, H_r, H_\phi$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan Maxwell untuk medium homogen isotrop ($\epsilon = n^2\epsilon_0$); 2. Ubah ke koordinat silinder $(r,\phi,z)$; 3. Pisahkan ketergantungan $e^{j(\beta z + l\phi - \omega t)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika konstanta rambat $\beta = 6{,}0 \times 10^6\text{ rad/m}$, hitung panjang gelombang terpandu $\lambda_g = 2\pi / \beta$. <em>Kunci singkat:</em> $\lambda_g = 2\pi / (6 \times 10^6) \approx 1{,}05\,\mu\text{m}$. <em>Latihan:</em> Berapa nilai $n_{eff}$ jika $\lambda_0 = 1{,}55\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perumusan dasar Maxwell vektor tanpa menurunkan determinan $4\times 4$ penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Ringkasan antarmuka komponen pasif sebelum analisis mode vektor lanjut</em> dengan penerapan di <em>Perbedaan mode TE, TM, HE, dan EH berdasarkan dominansi aksial</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh mode serat berindeks kontras tinggi selalu murni TE atau TM.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan mode TE, TM, HE, dan EH berdasarkan dominansi aksial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengklasifikasikan jenis mode vektor pada serat silinder step-index.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan jenis mode vektor pada serat silinder step-index.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan mode TE, TM, HE, dan EH berdasarkan dominansi aksial.</li><li>Alur verifikasi teknis: Periksa indeks azimut $l$; dilanjutkan Bila $l = 0$, pisahkan TE dan TM.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyebut mode fundamental serat silinder sebagai $TE_{01}$ padahal $TE_{01}$ memiliki batas cutoff.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode dengan $l = 0$ murni bersifat $TE_{0m}$ ($E_z = 0$) atau $TM_{0m}$ ($H_z = 0$); untuk $l \ge 1$, kedua komponen aksial hadir bersamaan sehingga membentuk mode hibrida $HE_{lm}$ (dominan $H_z$) dan $EH_{lm}$ (dominan $E_z$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa indeks azimut $l$; 2. Bila $l = 0$, pisahkan TE dan TM; 3. Bila $l \ge 1$, identifikasi mode fundamental $HE_{11}$ yang tak memiliki cutoff.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mode fundamental vektor sejati dari serat single-mode disebut apa dalam notasi hibrida? <em>Kunci singkat:</em> $HE_{11}$ (yang dalam aproksimasi weakly guiding berkorespondensi dengan $LP_{01}$). <em>Latihan:</em> Apa beda fisik mode $TE_{01}$ dan $TM_{01}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas klasifikasi mode vektor tanpa menurunkan persamaan karakteristik Bessel transendental.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Persamaan Maxwell dalam serat silinder dielektrik tak bermagnet</em> agar siap dipakai pada analisis <em>Degenerasi mode hibrida menjadi grup mode $LP_{lm}$</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut mode fundamental serat silinder sebagai $TE_{01}$ padahal $TE_{01}$ memiliki batas cutoff.</p>

  </details>

  <details>
  <summary><h3>C. Degenerasi mode hibrida menjadi grup mode $LP_{lm}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana $HE_{l+1,m}$ dan $EH_{l-1,m}$ bergabung ketika $\Delta \ll 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana $HE_{l+1,m}$ dan $EH_{l-1,m}$ bergabung ketika $\Delta \ll 1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Degenerasi mode hibrida menjadi grup mode $LP_{lm}$.</li><li>Alur verifikasi teknis: Kelompokkan mode vektor berdasarkan kemiripan nilai $\beta$; dilanjutkan Hitung derajat degenerasi tiap grup ($2$ untuk $LP_{0m}$, $4$ untuk $LP_{lm}, l \ge 1$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana lupa mengalikan faktor degenerasi saat menjumlahkan total kapasitas kanal SDM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika selisih indeks kecil, kecepatan fase $HE_{21}$, $TE_{01}$, dan $TM_{01}$ nyaris sama sehingga secara eksperimen teramati sebagai satu kelompok mode $LP_{11}$ ($4$ degenerasi polarisasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan mode vektor berdasarkan kemiripan nilai $\beta$; 2. Hitung derajat degenerasi tiap grup ($2$ untuk $LP_{0m}$, $4$ untuk $LP_{lm}, l \ge 1$); 3. Cek pemisahan saat $\Delta$ membesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa total mode vektor (termasuk polarisasi) yang menyusun grup mode $LP_{11}$? <em>Kunci singkat:</em> $4$ mode vektor ($TE_{01}, TM_{01}$, dan dua polarisasi $HE_{21}$). <em>Latihan:</em> Berapa total mode dalam grup $LP_{01}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengelompokan degenerasi mode tanpa menurunkan teori perturbasi vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Perbedaan mode TE, TM, HE, dan EH berdasarkan dominansi aksial</em> utuh, parameter di sini diteruskan ke <em>Kecepatan fase ($v_p$) versus kecepatan grup ($v_g$) pada mode serat</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor degenerasi saat menjumlahkan total kapasitas kanal SDM.</p>

  </details>

  <details>
  <summary><h3>D. Kecepatan fase ($v_p$) versus kecepatan grup ($v_g$) pada mode serat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan rambatan muka gelombang dari rambatan pulsa informasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rambatan muka gelombang dari rambatan pulsa informasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kecepatan fase ($v_p$) versus kecepatan grup ($v_g$) pada mode serat.</li><li>Alur verifikasi teknis: Hitung $v_p = c / n_{eff}$; dilanjutkan Gunakan kurva $\beta(\omega)$ untuk menentukan turunan $d\beta/d\omega$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan $v_p$ untuk menghitung waktu tiba pulsa komunikasi digital jarak jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan fase $v_p = \omega / \beta$ menentukan rambatan fasa konstan, sedangkan kecepatan grup $v_g = d\omega / d\beta = c / n_g$ menentukan kecepatan selubung pulsa energi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $v_p = c / n_{eff}$; 2. Gunakan kurva $\beta(\omega)$ untuk menentukan turunan $d\beta/d\omega$; 3. Gunakan $n_g = n_{eff} - \lambda (dn_{eff}/d\lambda)$ untuk waktu tunda grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat silika memiliki $n_{eff} = 1{,}460$ dan indeks grup $n_g = 1{,}468$. Hitung selisih waktu tempuh pulsa pada $100\text{ km}$ jika salah memakai $n_{eff}$ alih-alih $n_g$. <em>Kunci singkat:</em> Selisih indeks $0{,}008$; selisih waktu $= (10^5 \times 0{,}008)/(3 \times 10^8) \approx 2{,}67\,\mu\text{s}$. <em>Latihan:</em> Mana yang dipakai untuk menghitung jarak OTDR: $n_{eff}$ atau $n_g$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membedakan kecepatan fase dan grup tanpa menguraikan GVD (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Degenerasi mode hibrida menjadi grup mode $LP_{lm}$</em> dan mendasari keputusan pada <em>Penentuan konstanta propagasi ternormalisasi $b(V)$</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $v_p$ untuk menghitung waktu tiba pulsa komunikasi digital jarak jauh.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan konstanta propagasi ternormalisasi $b(V)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca kurva universal $b(V)$ untuk memprediksi pengurungan setiap mode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva universal $b(V)$ untuk memprediksi pengurungan setiap mode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan konstanta propagasi ternormalisasi $b(V)$.</li><li>Alur verifikasi teknis: Hitung nilai bilangan $V$; dilanjutkan Baca nilai $b$ dari kurva mode $LP_{lm}$ target.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mencoba mencari solusi mode di mana nilai $b$ negatif atau lebih besar dari satu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta propagasi ternormalisasi $b = (n_{eff}^2 - n_2^2)/(n_1^2 - n_2^2)$ selalu berada di antara $0$ (saat cutoff) dan $1$ (sangat terkurung jauh di atas cutoff), sehingga satu grafik berlaku bagi semua serat step-index.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai bilangan $V$; 2. Baca nilai $b$ dari kurva mode $LP_{lm}$ target; 3. Hitung ulang $n_{eff} \approx n_2 + b(n_1 - n_2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada serat $n_1 = 1{,}460$, $n_2 = 1{,}450$, jika sebuah mode memiliki $b = 0{,}50$, berapa perkiraan $n_{eff}$? <em>Kunci singkat:</em> $n_{eff} \approx 1{,}450 + 0{,}50(0{,}010) = 1{,}455$. <em>Latihan:</em> Berapa nilai $n_{eff}$ saat mode baru saja melewati cutoff ($b \to 0$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas interpretasi grafik $b(V)$ universal tanpa menghitung dispersi gelombang (turunan kedua).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kecepatan fase ($v_p$) versus kecepatan grup ($v_g$) pada mode serat</em>, uraian ini membuka jalan menuju <em>Intensitas optik tinggi di dalam inti kecil serat single-mode</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari solusi mode di mana nilai $b$ negatif atau lebih besar dari satu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Fenomena Nonlinear Awal dan Batas Daya dalam Pandu Gelombang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fenomena Nonlinear Awal dan Batas Daya dalam Pandu Gelombang melalui rangkaian materi: Intensitas optik tinggi di dalam inti kecil serat single-mode, Efek Kerr dan indeks bias bergantung intensitas ($n = n_0 + n_2 I$), Panjang efektif interaksi ($L_{eff}$) dan koefisien nonlinear ($\gamma$), Sekilas hamburan Brillouin (SBS) dan Raman (SRS) terstimulasi, Strategi mitigasi nonlinearitas melalui luas efektif besar (LEAF).</p>

  <details>
  <summary><h3>A. Intensitas optik tinggi di dalam inti kecil serat single-mode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kerapatan daya optik ($\text{W/cm}^2$) akibat luas efektif inti sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerapatan daya optik ($\text{W/cm}^2$) akibat luas efektif inti sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Intensitas optik tinggi di dalam inti kecil serat single-mode.</li><li>Alur verifikasi teknis: Konversikan daya optik $P$ ke Watt dan luas efektif $A_{eff}$ ke $\text{m}^2$; dilanjutkan Hitung intensitas $I = P / A_{eff}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira daya beberapa puluh miliwatt terlalu kecil untuk menimbulkan efek nonlinear di kaca silika.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas efektif mode ($A_{eff} \approx 80\,\mu\text{m}^2$) memusatkan daya laser beberapa miliwatt menjadi intensitas tinggi di sepanjang puluhan kilometer sehingga memicu efek nonlinear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan daya optik $P$ ke Watt dan luas efektif $A_{eff}$ ke $\text{m}^2$; 2. Hitung intensitas $I = P / A_{eff}$; 3. Evaluasi ambang munculnya efek nonlinear Kerr.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya $P = 10\text{ mW}$ masuk ke serat single-mode dengan $A_{eff} = 80\,\mu\text{m}^2$ ($8 \times 10^{-11}\text{ m}^2$). Hitung intensitasnya. <em>Kunci singkat:</em> $I = 0{,}01 / (8 \times 10^{-11}) = 1{,}25 \times 10^8\text{ W/m}^2$ ($12{,}5\text{ kW/cm}^2$!). <em>Latihan:</em> Hitung $I$ jika daya naik menjadi $100\text{ mW}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan densitas daya tinggi tanpa membahas fisika soliton rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penentuan konstanta propagasi ternormalisasi $b(V)$</em> dengan penerapan di <em>Efek Kerr dan indeks bias bergantung intensitas ($n = n_0 + n_2 I$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya beberapa puluh miliwatt terlalu kecil untuk menimbulkan efek nonlinear di kaca silika.</p>

  </details>

  <details>
  <summary><h3>B. Efek Kerr dan indeks bias bergantung intensitas ($n = n_0 + n_2 I$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana cahaya kuat memodulasi fase gelombangnya sendiri (SPM).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana cahaya kuat memodulasi fase gelombangnya sendiri (SPM).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Efek Kerr dan indeks bias bergantung intensitas ($n = n_0 + n_2 I$).</li><li>Alur verifikasi teknis: Hitung intensitas $I = P / A_{eff}$; dilanjutkan Hitung pergeseran indeks $\Delta n = n_2 I$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan panjang efektif ($L_{eff}$) saat menghitung akumulasi fase nonlinear pada serat berrugi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada intensitas tinggi, indeks bias silika bertambah sebesar $n_2 I$ ($n_2 \approx 2{,}6 \times 10^{-20}\text{ m}^2/\text{W}$), memicu Self-Phase Modulation (SPM) yang melebarkan spektrum pulsa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung intensitas $I = P / A_{eff}$; 2. Hitung pergeseran indeks $\Delta n = n_2 I$; 3. Hitung pergeseran fase nonlinear $\phi_{NL} = \gamma P L_{eff}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $I = 1{,}0 \times 10^{10}\text{ W/m}^2$ dengan $n_2 = 2{,}6 \times 10^{-20}\text{ m}^2/\text{W}$, hitung $\Delta n$. <em>Kunci singkat:</em> $\Delta n = 2{,}6 \times 10^{-10}$. <em>Latihan:</em> Mengapa pergeseran sekecil ini tetap signifikan setelah merambat $100\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan indeks nonlinear tanpa menurunkan persamaan nonlinear Schrodinger (NLSE).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Intensitas optik tinggi di dalam inti kecil serat single-mode</em> agar siap dipakai pada analisis <em>Panjang efektif interaksi ($L_{eff}$) dan koefisien nonlinear ($\gamma$)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panjang efektif ($L_{eff}$) saat menghitung akumulasi fase nonlinear pada serat berrugi.</p>

  </details>

  <details>
  <summary><h3>C. Panjang efektif interaksi ($L_{eff}$) dan koefisien nonlinear ($\gamma$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung panjang efektif serat yang ikut berkontribusi terhadap efek nonlinear.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang efektif serat yang ikut berkontribusi terhadap efek nonlinear.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Panjang efektif interaksi ($L_{eff}$) dan koefisien nonlinear ($\gamma$).</li><li>Alur verifikasi teknis: Ubah atenuasi dari $\text{dB/km}$ ke $\text{km}^{-1}$ ($\alpha_{lin} = \alpha_{dB} / 4{,}343$); dilanjutkan Hitung $L_{eff}$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memasukkan panjang fisik $L = 1.000\text{ km}$ langsung tanpa memperhitungkan peluruhan daya eksponensial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena atenuasi melemahkan daya secara eksponensial, panjang efektif interaksi didefinisikan sebagai $L_{eff} = (1 - e^{-\alpha L}) / \alpha$ yang jenuh di sekitar $1/\alpha$ ($\sim 20\text{ km}$ pada $1.550\text{ nm}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah atenuasi dari $\text{dB/km}$ ke $\text{km}^{-1}$ ($\alpha_{lin} = \alpha_{dB} / 4{,}343$); 2. Hitung $L_{eff}$; 3. Periksa batas jenuh saat $L \gg 1/\alpha$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat memiliki $\alpha = 0{,}20\text{ dB/km}$ ($0{,}046\text{ km}^{-1}$) dan panjang $L = 100\text{ km}$. Hitung $L_{eff}$. <em>Kunci singkat:</em> $L_{eff} = (1 - e^{-4{,}6}) / 0{,}046 \approx 21{,}5\text{ km}$. <em>Latihan:</em> Berapa batas maksimum $L_{eff}$ ketika $L \to \infty$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameter $L_{eff}$ dasar tanpa membahas simulasi split-step Fourier.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Efek Kerr dan indeks bias bergantung intensitas ($n = n_0 + n_2 I$)</em> utuh, parameter di sini diteruskan ke <em>Sekilas hamburan Brillouin (SBS) dan Raman (SRS) terstimulasi</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang fisik $L = 1.000\text{ km}$ langsung tanpa memperhitungkan peluruhan daya eksponensial.</p>

  </details>

  <details>
  <summary><h3>D. Sekilas hamburan Brillouin (SBS) dan Raman (SRS) terstimulasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali dua mekanisme hamburan inelastik yang membatasi daya kirim tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua mekanisme hamburan inelastik yang membatasi daya kirim tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sekilas hamburan Brillouin (SBS) dan Raman (SRS) terstimulasi.</li><li>Alur verifikasi teknis: Periksa lebar garis spektral (linewidth) laser pemancar; dilanjutkan Waspadai ambang SBS untuk sistem satu kanal jarak jauh.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana terus menaikkan daya laser pita sempit melebihi ambang SBS tanpa menyadari daya terima tidak bertambah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SBS memantulkan kembali daya ke arah sumber akibat interaksi gelombang akustik pada ambang daya rendah (beberapa mW untuk linewidth sempit); SRS memindahkan daya dari kanal pendek ke panjang pada sistem WDM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa lebar garis spektral (linewidth) laser pemancar; 2. Waspadai ambang SBS untuk sistem satu kanal jarak jauh; 3. Atur daya per kanal agar tetap di bawah ambang gangguan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu kanal laser berdaya $20\text{ mW}$ melebihi ambang SBS sebesar $10\text{ mW}$, fenomena apa yang langsung terlihat di dekat sumber? <em>Kunci singkat:</em> Pantulan balik daya optik membesar tajam sehingga daya maju jenuh. <em>Latihan:</em> Cara sederhana apa yang biasa dipakai untuk menaikkan ambang SBS?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan SBS/SRS konseptual tanpa membahas desain penguat Raman (Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Panjang efektif interaksi ($L_{eff}$) dan koefisien nonlinear ($\gamma$)</em> dan mendasari keputusan pada <em>Strategi mitigasi nonlinearitas melalui luas efektif besar (LEAF)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan daya laser pita sempit melebihi ambang SBS tanpa menyadari daya terima tidak bertambah.</p>

  </details>

  <details>
  <summary><h3>E. Strategi mitigasi nonlinearitas melalui luas efektif besar (LEAF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai manfaat serat berinti efektif lebar untuk sistem jarak jauh berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai manfaat serat berinti efektif lebar untuk sistem jarak jauh berdaya tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Strategi mitigasi nonlinearitas melalui luas efektif besar (LEAF).</li><li>Alur verifikasi teknis: Bandingkan $A_{eff}$ serat SMF standar ($80\,\mu\text{m}^2$) terhadap LEAF ($125\,\mu\text{m}^2$); dilanjutkan Hitung rasio penurunan intensitas puncak.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memilih serat berluas efektif sangat kecil untuk tautan lintas benua berdaya tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat Large Effective Area Fiber ($A_{eff} > 100\text{–}130\,\mu\text{m}^2$) menurunkan intensitas puncak optik tanpa mengurangi total daya sinyal sehingga menekan efek Kerr dan SBS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $A_{eff}$ serat SMF standar ($80\,\mu\text{m}^2$) terhadap LEAF ($125\,\mu\text{m}^2$); 2. Hitung rasio penurunan intensitas puncak; 3. Pertimbangkan keseimbangan terhadap sensitivitas tekuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $A_{eff}$ diperbesar dari $80\,\mu\text{m}^2$ menjadi $120\,\mu\text{m}^2$, berapa persen penurunan intensitas optik pada daya yang sama? <em>Kunci singkat:</em> $(120 - 80)/120 \approx 33{,}3\%$ penurunan intensitas. <em>Latihan:</em> Bagaimana dampak perbesaran $A_{eff}$ terhadap sensitivitas rugi tekuk makro?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas desain area efektif serat tanpa membahas sistem modulasi koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Sekilas hamburan Brillouin (SBS) dan Raman (SRS) terstimulasi</em>, uraian ini membuka jalan menuju <em>Batas kapasitas Shannon dan motivasi Space-Division Multiplexing</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih serat berluas efektif sangat kecil untuk tautan lintas benua berdaya tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pandu Gelombang Multi-Inti dan Multiplexing Ruang (SDM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pandu Gelombang Multi-Inti dan Multiplexing Ruang (SDM) melalui rangkaian materi: Batas kapasitas Shannon dan motivasi Space-Division Multiplexing, Serat Multi-Core (MCF) dan pencegahan crosstalk antar-inti, Serat Few-Mode (FMF) untuk transmisi mode terpilih, Photonic lantern dan teknologi multiplexer spasial, Tantangan penyambungan dan penguatan sinyal pada sistem SDM.</p>

  <details>
  <summary><h3>A. Batas kapasitas Shannon dan motivasi Space-Division Multiplexing</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa satu inti single-mode mendekati batas kapasitas nonlinear.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa satu inti single-mode mendekati batas kapasitas nonlinear.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Batas kapasitas Shannon dan motivasi Space-Division Multiplexing.</li><li>Alur verifikasi teknis: Identifikasi batas daya per kanal pada SMF tunggal; dilanjutkan Bandingkan solusi paralel bundel serat vs multi-core fiber.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menempatkan inti terlalu rapat tanpa menghitung kopling silang (crosstalk) antar-inti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memaksimalkan WDM, polarisasi, dan modulasi tingkat tinggi, satu inti SMF mencapai batas kapasitas praktis (~100 Tbps) akibat nonlinearitas; SDM memanfaatkan dimensi ruang paralel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi batas daya per kanal pada SMF tunggal; 2. Bandingkan solusi paralel bundel serat vs multi-core fiber; 3. Evaluasi kepadatan informasi per penampang selubung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu inti membawa $20\text{ Tbps}$ dan serat multi-core memuat $7$ inti terpisah, berapa total kapasitas teoritisnya? <em>Kunci singkat:</em> $7 \times 20 = 140\text{ Tbps}$. <em>Latihan:</em> Tantangan fisik baru apa yang muncul ketika $7$ inti berdekatan di dalam satu selubung?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep kapasitas SDM tanpa membahas teori informasi Shannon mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Strategi mitigasi nonlinearitas melalui luas efektif besar (LEAF)</em> dengan penerapan di <em>Serat Multi-Core (MCF) dan pencegahan crosstalk antar-inti</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan inti terlalu rapat tanpa menghitung kopling silang (crosstalk) antar-inti.</p>

  </details>

  <details>
  <summary><h3>B. Serat Multi-Core (MCF) dan pencegahan crosstalk antar-inti</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatur jarak antar-inti ($\Lambda$) agar medan evanescent tidak saling bocor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur jarak antar-inti ($\Lambda$) agar medan evanescent tidak saling bocor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat Multi-Core (MCF) dan pencegahan crosstalk antar-inti.</li><li>Alur verifikasi teknis: Tentukan jarak minimum antar-inti agar crosstalk di bawah $-30\text{ dB}$; dilanjutkan Gunakan struktur trench-assisted di tiap inti.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan kelengkungan gulungan kabel saat menguji crosstalk MCF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serat MCF menempatkan $4\text{ hingga }19$ inti dalam satu kaca selubung; jarak antar-inti (core pitch) dan parit indeks bias rendah menekan perpindahan daya silang antar-inti sepanjang puluhan kilometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jarak minimum antar-inti agar crosstalk di bawah $-30\text{ dB}$; 2. Gunakan struktur trench-assisted di tiap inti; 3. Gunakan perangkat fan-in/fan-out di kedua ujung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika crosstalk dari inti tetangga harus ditekan hingga $-30\text{ dB}$, berapa rasio maksimum daya bocor terhadap daya sinyal? <em>Kunci singkat:</em> $10^{-3} = 0{,}1\%$. <em>Latihan:</em> Berapa total rasio daya bocor jika sebuah inti dikelilingi $6$ inti tetangga sama besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip layout MCF tanpa membahas pembuatan fan-in/fan-out presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Batas kapasitas Shannon dan motivasi Space-Division Multiplexing</em> agar siap dipakai pada analisis <em>Serat Few-Mode (FMF) untuk transmisi mode terpilih</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kelengkungan gulungan kabel saat menguji crosstalk MCF.</p>

  </details>

  <details>
  <summary><h3>C. Serat Few-Mode (FMF) untuk transmisi mode terpilih</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan sejumlah kecil mode orthogonal ($LP_{01}, LP_{11}$) sebagai kanal independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan sejumlah kecil mode orthogonal ($LP_{01}, LP_{11}$) sebagai kanal independen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat Few-Mode (FMF) untuk transmisi mode terpilih.</li><li>Alur verifikasi teknis: Pilih bilangan $V$ untuk mendukung tepat jumlah mode target; dilanjutkan Kendalikan selisih waktu tunda grup diferensial (DGD) antar-mode.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menganggap mode $LP_{01}$ dan $LP_{11}$ tidak pernah saling bercampur saat kabel bergetar atau tertekuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FMF sengaja memiliki $V$ di atas $2{,}405$ (misal $3\text{–}6$) agar mendukung beberapa mode terbatas yang masing-masing membawa aliran data terpisah menggunakan pemrosesan MIMO di penerima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih bilangan $V$ untuk mendukung tepat jumlah mode target; 2. Kendalikan selisih waktu tunda grup diferensial (DGD) antar-mode; 3. Pasang multiplexer mode (photonic lantern).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serat FMF mendukung mode $LP_{01}$ dan grup $LP_{11}$ (total $3$ mode spasial $\times 2$ polarisasi). Berapa jumlah kanal MIMO yang harus dipisahkan penerima? <em>Kunci singkat:</em> $6\times 6$ MIMO. <em>Latihan:</em> Mengapa DGD yang terlalu besar menyulitkan pemrosesan DSP penerima?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep FMF dasar tanpa membahas algoritma equalizer MIMO.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Serat Multi-Core (MCF) dan pencegahan crosstalk antar-inti</em> utuh, parameter di sini diteruskan ke <em>Photonic lantern dan teknologi multiplexer spasial</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mode $LP_{01}$ dan $LP_{11}$ tidak pernah saling bercampur saat kabel bergetar atau tertekuk.</p>

  </details>

  <details>
  <summary><h3>D. Photonic lantern dan teknologi multiplexer spasial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal komponen penyesuai bertahap antara beberapa serat SMF dan satu FMF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal komponen penyesuai bertahap antara beberapa serat SMF dan satu FMF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Photonic lantern dan teknologi multiplexer spasial.</li><li>Alur verifikasi teknis: Sesuaikan jumlah serat input SMF dengan jumlah mode target FMF; dilanjutkan Pastikan transisi tirus bersifat adiabatik untuk menekan rugi sisip.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menyambung langsung beberapa inti tanpa elemen penyesuai mode adiabatik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Photonic lantern melebur secara tirus beberapa serat single-mode menjadi satu ujung multimode sehingga tiap input membangkitkan kombinasi mode ortogonal yang dapat dipisahkan kembali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sesuaikan jumlah serat input SMF dengan jumlah mode target FMF; 2. Pastikan transisi tirus bersifat adiabatik untuk menekan rugi sisip; 3. Ukur matriks transfer dan rugi ketakcocokan mode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa serat single-mode masukan diperlukan untuk photonic lantern yang memberi umpan ke FMF $3$ mode spasial? <em>Kunci singkat:</em> Minimal $3$ serat input SMF. <em>Latihan:</em> Apa dampak transisi tirus yang terlalu pendek dan curam pada lantern?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan komponen fan-in/mode-mux secara ringkas tanpa desain fabrikasi tirus.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serat Few-Mode (FMF) untuk transmisi mode terpilih</em> dan mendasari keputusan pada <em>Tantangan penyambungan dan penguatan sinyal pada sistem SDM</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung langsung beberapa inti tanpa elemen penyesuai mode adiabatik.</p>

  </details>

  <details>
  <summary><h3>E. Tantangan penyambungan dan penguatan sinyal pada sistem SDM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi kendala praktis implementasi MCF/FMF di lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kendala praktis implementasi MCF/FMF di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Tantangan penyambungan dan penguatan sinyal pada sistem SDM.</li><li>Alur verifikasi teknis: Gunakan tanda orientasi mekanis atau pencitraan ujung untuk menyelaraskan MCF; dilanjutkan Verifikasi rugi seragam di seluruh inti.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan fusion splicer SMF biasa yang tidak memiliki kontrol rotasi sumbu untuk menyambung MCF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyambungan MCF menuntut penyelarasan rotasi sudut sumbu akurat sekaligus pusat; penguatan sinyal membutuhkan penguat multi-core terintegrasi agar hemat daya dan biaya dibanding penguat terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tanda orientasi mekanis atau pencitraan ujung untuk menyelaraskan MCF; 2. Verifikasi rugi seragam di seluruh inti; 3. Evaluasi kesiapan standar ITU-T sebelum adopsi komersial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kesalahan rotasi sudut sambungan MCF $4$ inti berjarak $r_c = 25\,\mu\text{m}$ dari pusat adalah $\theta = 2^\circ$ ($0{,}0349\text{ rad}$), hitung offset lateral tiap inti luar. <em>Kunci singkat:</em> $d \approx r_c \theta = 25 \times 0{,}0349 \approx 0{,}87\,\mu\text{m}$. <em>Latihan:</em> Hitung offset bila $\theta = 5^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tantangan praktis deployment SDM tanpa menguraikan penguat EDFA multi-core.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Photonic lantern dan teknologi multiplexer spasial</em>, uraian ini membuka jalan menuju <em>Prinsip Fiber Bragg Grating (FBG) sebagai cermin spektral selektif</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fusion splicer SMF biasa yang tidak memiliki kontrol rotasi sumbu untuk menyambung MCF.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Serat Optik untuk Sensor dan Penginderaan Fisika</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Serat Optik untuk Sensor dan Penginderaan Fisika melalui rangkaian materi: Prinsip Fiber Bragg Grating (FBG) sebagai cermin spektral selektif, Sensitivitas FBG terhadap regangan mekanis dan perubahan suhu, Sensor serat optik berbasis modulasi intensitas dan interferometri, Penginderaan terdistribusi berbasis hamburan Rayleigh, Raman, dan Brillouin, Keunggulan serat optik dalam lingkungan ekstrem dan kebal EMI.</p>

  <details>
  <summary><h3>A. Prinsip Fiber Bragg Grating (FBG) sebagai cermin spektral selektif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung panjang gelombang pantulan Bragg dari periode kisi indeks bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang gelombang pantulan Bragg dari periode kisi indeks bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip Fiber Bragg Grating (FBG) sebagai cermin spektral selektif.</li><li>Alur verifikasi teknis: Tentukan indeks efektif $n_{eff}$ dan periode kisi $\Lambda$; dilanjutkan Hitung $\lambda_B = 2 n_{eff} \Lambda$.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira FBG memantulkan seluruh pita cahaya seperti cermin logam lebar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FBG adalah modulasi periodik indeks bias di dalam inti serat yang memantulkan tepat satu panjang gelombang sempit $\lambda_B = 2 n_{eff} \Lambda$ sementara seluruh spektrum lain diteruskan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan indeks efektif $n_{eff}$ dan periode kisi $\Lambda$; 2. Hitung $\lambda_B = 2 n_{eff} \Lambda$; 3. Amati pergeseran $\Delta \lambda_B$ saat serat teregang atau dipanaskan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah FBG pada serat ($n_{eff} = 1{,}46$) memantulkan $\lambda_B = 1.550\text{ nm}$. Hitung periode kisi $\Lambda$. <em>Kunci singkat:</em> $\Lambda = 1550 / (2 \times 1{,}46) \approx 530{,}8\text{ nm}$. <em>Latihan:</em> Berapa $\lambda_B$ jika periode kisi diubah menjadi $540\text{ nm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rumus dasar Bragg tanpa menurunkan teori mode terkopel penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Tantangan penyambungan dan penguatan sinyal pada sistem SDM</em> dengan penerapan di <em>Sensitivitas FBG terhadap regangan mekanis dan perubahan suhu</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira FBG memantulkan seluruh pita cahaya seperti cermin logam lebar.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas FBG terhadap regangan mekanis dan perubahan suhu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan pergeseran panjang gelombang menjadi nilai regangan atau suhu terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pergeseran panjang gelombang menjadi nilai regangan atau suhu terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sensitivitas FBG terhadap regangan mekanis dan perubahan suhu.</li><li>Alur verifikasi teknis: Rekam nilai $\lambda_B$ awal tanpa beban pada suhu ruang; dilanjutkan Ukur pergeseran $\Delta \lambda_B$ memakai interrogator optik.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan satu sensor FBG tunggal tanpa kompensasi suhu sehingga memicu salah baca regangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\lambda_B = 1.550\text{ nm}$, regangan memberi sensitivitas tipikal $\sim 1{,}2\text{ pm/}\mu\varepsilon$, sedangkan suhu memberi sensitivitas $\sim 10\text{–}13\text{ pm/}^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam nilai $\lambda_B$ awal tanpa beban pada suhu ruang; 2. Ukur pergeseran $\Delta \lambda_B$ memakai interrogator optik; 3. Kompensasi efek suhu memakai satu FBG acuan bebas regangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>FBG ($1.550\text{ nm}$, sensitivitas $1{,}2\text{ pm/}\mu\varepsilon$) mengalami pergeseran $+0{,}60\text{ nm}$ ($600\text{ pm}$) pada suhu tetap. Hitung regangan yang terjadi. <em>Kunci singkat:</em> $600 / 1{,}2 = 500\,\mu\varepsilon$ ($0{,}05\%$). <em>Latihan:</em> Berapa pergeseran yang disebabkan kenaikan suhu $20^\circ\text{C}$ pada sensitivitas $10\text{ pm/}^\circ\text{C}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip penginderaan FBG praktis tanpa membahas sistem pemantauan jembatan sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Prinsip Fiber Bragg Grating (FBG) sebagai cermin spektral selektif</em> agar siap dipakai pada analisis <em>Sensor serat optik berbasis modulasi intensitas dan interferometri</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu sensor FBG tunggal tanpa kompensasi suhu sehingga memicu salah baca regangan.</p>

  </details>

  <details>
  <summary><h3>C. Sensor serat optik berbasis modulasi intensitas dan interferometri</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kesederhanaan sensor intensitas terhadap presisi interferometer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kesederhanaan sensor intensitas terhadap presisi interferometer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sensor serat optik berbasis modulasi intensitas dan interferometri.</li><li>Alur verifikasi teknis: Tentukan tingkat ketelitian yang diperlukan; dilanjutkan Pilih sensor intensitas untuk batas keberadaan sederhana.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengabaikan fluktuasi daya laser sumber pada sensor berbasis intensitas tanpa jalur acuan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor intensitas memanfaatkan rugi tekuk mikro atau pantulan jarak untuk biaya rendah; interferometer (Mach-Zehnder/Fabry-Perot) mendeteksi perubahan fase kecil hingga fraksi nanometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat ketelitian yang diperlukan; 2. Pilih sensor intensitas untuk batas keberadaan sederhana; 3. Pilih interferometrik untuk pengukuran akustik atau tekanan presisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah interferometer Fabry-Perot ujung serat memantau rongga udara $L$. Jika $L$ berubah $\Delta L = \lambda / 4$, berapa pergeseran fase total perjalanan bolak-balik ($4\pi\Delta L/\lambda$)? <em>Kunci singkat:</em> $\pi\text{ rad}$ (berubah dari puncak terang ke lembah gelap penuh!). <em>Latihan:</em> Pada $\lambda = 1.550\text{ nm}$, berapa nanometer perubahan $\Delta L$ tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep dasar penginderaan interferometrik tanpa membahas rangkaian demodulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sensitivitas FBG terhadap regangan mekanis dan perubahan suhu</em> utuh, parameter di sini diteruskan ke <em>Penginderaan terdistribusi berbasis hamburan Rayleigh, Raman, dan Brillouin</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fluktuasi daya laser sumber pada sensor berbasis intensitas tanpa jalur acuan.</p>

  </details>

  <details>
  <summary><h3>D. Penginderaan terdistribusi berbasis hamburan Rayleigh, Raman, dan Brillouin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana seluruh panjang kabel serat dapat berperan sebagai ribuan sensor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana seluruh panjang kabel serat dapat berperan sebagai ribuan sensor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penginderaan terdistribusi berbasis hamburan Rayleigh, Raman, dan Brillouin.</li><li>Alur verifikasi teknis: Pilih jenis hamburan sesuai besaran fisik (Raman untuk suhu mutlak, Brillouin untuk regangan/suhu, Rayleigh untuk getaran); dilanjutkan Tentukan resolusi spasial yang dibutuhkan.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memilih kabel berlapis terlalu longgar untuk pengukuran regangan DTSS sehingga deformasi tanah tak tersalur ke serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem DAS (akustik/Rayleigh), DTS (suhu/Raman), dan DTSS (suhu-regangan/Brillouin) menganalisis cahaya hamburan balik untuk memantau suhu atau getaran di setiap meter pipa minyak atau kabel daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih jenis hamburan sesuai besaran fisik (Raman untuk suhu mutlak, Brillouin untuk regangan/suhu, Rayleigh untuk getaran); 2. Tentukan resolusi spasial yang dibutuhkan; 3. Evaluasi jangkauan jarak maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sistem DTS memiliki resolusi spasial $1\text{ m}$ sepanjang pipa $10\text{ km}$, berapa titik sensor suhu ekuivalen yang diperoleh dari satu helai serat? <em>Kunci singkat:</em> $10.000$ titik pengukuran kontinu. <em>Latihan:</em> Sebutkan $1$ keunggulan DTS serat dibanding memasang $10.000$ termokopel listrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan sensor terdistribusi tanpa membahas pemrosesan sinyal korelasi optik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sensor serat optik berbasis modulasi intensitas dan interferometri</em> dan mendasari keputusan pada <em>Keunggulan serat optik dalam lingkungan ekstrem dan kebal EMI</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kabel berlapis terlalu longgar untuk pengukuran regangan DTSS sehingga deformasi tanah tak tersalur ke serat.</p>

  </details>

  <details>
  <summary><h3>E. Keunggulan serat optik dalam lingkungan ekstrem dan kebal EMI</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kelayakan sensor serat dibanding sensor elektronik pada tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan sensor serat dibanding sensor elektronik pada tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keunggulan serat optik dalam lingkungan ekstrem dan kebal EMI.</li><li>Alur verifikasi teknis: Identifikasi risiko EMI, ledakan, atau korosi di lingkungan target; dilanjutkan Pilih lapisan serat khusus (polimida untuk suhu tinggi, karbon hermetik untuk kelembapan).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memakai serat berlapis akrilat biasa pada lingkungan bersuhu $250^\circ\text{C}$ sehingga jaket langsung meleleh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena terbuat dari kaca dielektrik murni tanpa arus listrik, sensor serat kebal terhadap interferensi elektromagnetik (EMI), tahan suhu tinggi, dan aman dari percikan api di area bahan bakar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi risiko EMI, ledakan, atau korosi di lingkungan target; 2. Pilih lapisan serat khusus (polimida untuk suhu tinggi, karbon hermetik untuk kelembapan); 3. Bandingkan total keandalan jangka panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa sensor FBG sangat unggul dipasang di dalam lilitan transformator tegangan tinggi dibanding termokopel logam? <em>Kunci singkat:</em> Sifat isolator kaca menghilangkan risiko korsleting serta kebal terhadap medan magnet raksasa trafo. <em>Latihan:</em> Lapisan pelindung apa yang diperlukan bila suhu kerja mencapai $300^\circ\text{C}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelebihan operasional sensor serat tanpa membahas standar zona ledak ATEX.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penginderaan terdistribusi berbasis hamburan Rayleigh, Raman, dan Brillouin</em>, uraian ini membuka jalan menuju <em>Karakteristik serat optik plastik (PMMA) berinti besar</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai serat berlapis akrilat biasa pada lingkungan bersuhu $250^\circ\text{C}$ sehingga jaket langsung meleleh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Serat Optik Plastik (POF) dan Pandu Gelombang Khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Serat Optik Plastik (POF) dan Pandu Gelombang Khusus melalui rangkaian materi: Karakteristik serat optik plastik (PMMA) berinti besar, Serat silika berinti lebar untuk pengiriman daya laser industri, Serat optik untuk spektrum inframerah tengah (chalcogenide & ZBLAN), Serat tapered (tirus) dan nanokawat optik (optical nanofibers), Ringkasan panduan memilih jenis serat khusus.</p>

  <details>
  <summary><h3>A. Karakteristik serat optik plastik (PMMA) berinti besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kemudahan penanganan POF terhadap atenuasi yang lebih tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kemudahan penanganan POF terhadap atenuasi yang lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Karakteristik serat optik plastik (PMMA) berinti besar.</li><li>Alur verifikasi teknis: Hitung $NA$ tinggi khas POF; dilanjutkan Gunakan sumber LED merah ($650\text{ nm}$) murah.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira POF berinti $1\text{ mm}$ dapat dipakai untuk jaringan jarak kilometer antar-gedung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>POF berbahan PMMA ($n_1 \approx 1{,}49, n_2 \approx 1{,}41$) berdiameter sangat besar ($1\text{ mm}$), lentur, mudah dipotong tanpa splicer mahal, namun memiliki atenuasi sangat tinggi ($\sim 100\text{–}200\text{ dB/km}$ di cahaya tampak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $NA$ tinggi khas POF; 2. Gunakan sumber LED merah ($650\text{ nm}$) murah; 3. Batasi jarak tautan pada puluhan meter (misal audio rumah, mobil, atau pabrik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>POF PMMA memiliki $n_1 = 1{,}49$ dan $n_2 = 1{,}41$. Hitung $NA$ dan sudut penerimaannya di udara. <em>Kunci singkat:</em> $NA = \sqrt{1{,}49^2 - 1{,}41^2} \approx 0{,}482$; $\theta_a \approx 28{,}8^\circ$. <em>Latihan:</em> Bandingkan sudut penerimaan tersebut dengan SMF ($\sim 8^\circ$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas karakter praktis POF tanpa membahas polimer fluorinasi CYTOP.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Keunggulan serat optik dalam lingkungan ekstrem dan kebal EMI</em> dengan penerapan di <em>Serat silika berinti lebar untuk pengiriman daya laser industri</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira POF berinti $1\text{ mm}$ dapat dipakai untuk jaringan jarak kilometer antar-gedung.</p>

  </details>

  <details>
  <summary><h3>B. Serat silika berinti lebar untuk pengiriman daya laser industri</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kapasitas daya tinggi dan pencegahan kerusakan termal pada ujung serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapasitas daya tinggi dan pencegahan kerusakan termal pada ujung serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat silika berinti lebar untuk pengiriman daya laser industri.</li><li>Alur verifikasi teknis: Periksa batas kerapatan daya ambang rusak permukaan silika; dilanjutkan Gunakan konektor berpendingin air (QBH) pada laser kilowatt.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menghubungkan laser daya tinggi pada konektor yang berdebu sehingga partikel membakar ujung kaca seketika.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laser pemotong dan pengelasan menggunakan serat step-index silika berdiameter inti $100\text{–}600\,\mu\text{m}$ dengan ujung endcap kuarsa tanpa jaket guna menekan intensitas permukaan agar tak meledak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas kerapatan daya ambang rusak permukaan silika; 2. Gunakan konektor berpendingin air (QBH) pada laser kilowatt; 3. Hindari debu sedikit pun di ujung serat berdaya tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya laser $1\text{ kW}$ melewati serat berdiameter inti $200\,\mu\text{m}$ ($A \approx 3{,}14 \times 10^{-4}\text{ cm}^2$). Hitung kerapatan daya rata-ratanya. <em>Kunci singkat:</em> $1000 / (3{,}14 \times 10^{-4}) \approx 3{,}18\text{ MW/cm}^2$. <em>Latihan:</em> Berapa faktor penurunan kerapatan daya jika inti diperbesar ke $400\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas serat pengirim daya tanpa membahas keselamatan laser kelas 4.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Karakteristik serat optik plastik (PMMA) berinti besar</em> agar siap dipakai pada analisis <em>Serat optik untuk spektrum inframerah tengah (chalcogenide & ZBLAN)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan laser daya tinggi pada konektor yang berdebu sehingga partikel membakar ujung kaca seketika.</p>

  </details>

  <details>
  <summary><h3>C. Serat optik untuk spektrum inframerah tengah (chalcogenide & ZBLAN)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal material non-silika untuk panjang gelombang di atas $2\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal material non-silika untuk panjang gelombang di atas $2\,\mu\text{m}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat optik untuk spektrum inframerah tengah (chalcogenide & ZBLAN).</li><li>Alur verifikasi teknis: Periksa batas jendela transparansi material kaca; dilanjutkan Antisipasi sifat mekanis yang lebih rapuh dan sensitif kelembapan.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memesan patch cord silika standar untuk eksperimen spektroskopi laser $\text{CO}_2$ ($10{,}6\,\mu\text{m}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Silika menjadi buram di atas $\sim 2{,}2\,\mu\text{m}$ akibat serapan getaran ikatan Si-O; serat ZBLAN (fluorida) dan kalkogenida memperluas transmisi hingga $5\text{–}12\,\mu\text{m}$ untuk spektroskopi dan bedah laser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas jendela transparansi material kaca; 2. Antisipasi sifat mekanis yang lebih rapuh dan sensitif kelembapan; 3. Gunakan perlindungan tabung baja atau hermetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika molekul gas CO$_2$ menyerap kuat pada $\lambda = 4{,}26\,\mu\text{m}$, apakah serat silika standar dapat dipakai untuk menyalurkan berkas deteksi? <em>Kunci singkat:</em> Tidak; silika sangat buram di atas $2{,}2\,\mu\text{m}$ sehingga wajib memakai serat fluorida atau kalkogenida. <em>Latihan:</em> Sebutkan $1$ kekurangan mekanis serat inframerah tengah dibanding silika.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan serat non-silika secara konseptual tanpa membahas kimia sintesis kaca.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Serat silika berinti lebar untuk pengiriman daya laser industri</em> utuh, parameter di sini diteruskan ke <em>Serat tapered (tirus) dan nanokawat optik (optical nanofibers)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan patch cord silika standar untuk eksperimen spektroskopi laser $\text{CO}_2$ ($10{,}6\,\mu\text{m}$).</p>

  </details>

  <details>
  <summary><h3>D. Serat tapered (tirus) dan nanokawat optik (optical nanofibers)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana mengecilkan serat hingga sub-panjang gelombang memaksimalkan medan evanescent.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana mengecilkan serat hingga sub-panjang gelombang memaksimalkan medan evanescent.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Serat tapered (tirus) dan nanokawat optik (optical nanofibers).</li><li>Alur verifikasi teknis: Pastikan rasio panjang tirus cukup landai (adiabatik); dilanjutkan Lindungi daerah tirus ultra-rapuh di dalam wadah bebas debu.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menarik serat tirus terlalu cepat dan curam sehingga mode fundamental langsung terpancar hilang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika serat ditarik memanjang hingga berdiameter ratusan nanometer, sebagian besar daya cahaya merambat di luar dinding kaca sebagai gelombang evanescent sehingga sangat peka untuk sensor kimia dan optik kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan rasio panjang tirus cukup landai (adiabatik); 2. Lindungi daerah tirus ultra-rapuh di dalam wadah bebas debu; 3. Evaluasi interaksi kuat dengan medium sekitar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah serat $125\,\mu\text{m}$ ditiruskan menjadi $0{,}5\,\mu\text{m}$ di bagian pinggang. Berapa kali lipat diameter luar mengecil? <em>Kunci singkat:</em> $125 / 0{,}5 = 250$ kali lebih tipis. <em>Latihan:</em> Mengapa nanofiber optik harus dioperasikan dalam ruang bersih bebas debu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan serat tirus tanpa membahas pembuatan pemanas api hidrogen-oksigen.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Serat optik untuk spektrum inframerah tengah (chalcogenide & ZBLAN)</em> dan mendasari keputusan pada <em>Ringkasan panduan memilih jenis serat khusus</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik serat tirus terlalu cepat dan curam sehingga mode fundamental langsung terpancar hilang.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan panduan memilih jenis serat khusus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan kebutuhan spektrum, jarak, daya, dan lingkungan terhadap kelas serat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan spektrum, jarak, daya, dan lingkungan terhadap kelas serat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Ringkasan panduan memilih jenis serat khusus.</li><li>Alur verifikasi teknis: Tentukan panjang gelombang dan jarak operasi; dilanjutkan Cek sensitivitas polarisasi, daya, serta lingkungan suhu/tekuk.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana memilih serat eksotis mahal ketika serat standar telekomunikasi sudah memenuhi seluruh persyaratan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan G.652/G.657 untuk telekomunikasi, OM3–OM5 untuk pusat data pendek, PMF untuk interferometri, POF untuk tautan sangat pendek murah, dan kalkogenida/ZBLAN untuk inframerah tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan panjang gelombang dan jarak operasi; 2. Cek sensitivitas polarisasi, daya, serta lingkungan suhu/tekuk; 3. Validasi ketersediaan konektor dan peralatan sambung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tautan rumah $25\text{ m}$ audio digital berbiaya minimal tanpa mesin fusion splicer, kelas serat mana paling cocok? <em>Kunci singkat:</em> POF (Plastik PMMA) karena murah, inti besar, dan mudah dipotong. <em>Latihan:</em> Kelas serat mana dipilih untuk tautan antar-kota $80\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis pilihan serat khusus tanpa membahas estimasi anggaran tender.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Serat tapered (tirus) dan nanokawat optik (optical nanofibers)</em>, uraian ini membuka jalan menuju <em>Peta besar seluruh arsitektur pandu gelombang serat optik</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih serat eksotis mahal ketika serat standar telekomunikasi sudah memenuhi seluruh persyaratan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Akhir Pandu Gelombang dan Persiapan Buku 20</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Akhir Pandu Gelombang dan Persiapan Buku 20 melalui rangkaian materi: Peta besar seluruh arsitektur pandu gelombang serat optik, Evaluasi mandiri rumus utama pandu gelombang (checklist), Jembatan dari mode transmisi menuju mekanisme atenuasi (Buku 20), Jembatan dari kecepatan grup mode menuju dispersi (Buku 20), Penutup Buku 19 dan kesiapan masuk Buku 20 (Atenuasi dan Dispersi).</p>

  <details>
  <summary><h3>A. Peta besar seluruh arsitektur pandu gelombang serat optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan teori sinar, gelombang, polarisasi, dan fabrikasi dalam satu kerangka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan teori sinar, gelombang, polarisasi, dan fabrikasi dalam satu kerangka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta besar seluruh arsitektur pandu gelombang serat optik.</li><li>Alur verifikasi teknis: Tinjau kembali keterkaitan antara $n_1, n_2, a, \lambda$, dan bilangan $V$; dilanjutkan Hubungkan setiap teori dengan tolok ukur laboratorium ($\lambda_c, MFD, NA$).</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mempelajari persamaan mode terpisah tanpa menghubungkannya ke keputusan perancangan kabel nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari sudut kritis Snellius hingga mode vektor $HE/EH$, profil $GRIN$, dan teknologi $MCF/FMF$, seluruh topik Buku 19 membangun model fisik lengkap tentang bagaimana cahaya terkurung di dalam serat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kembali keterkaitan antara $n_1, n_2, a, \lambda$, dan bilangan $V$; 2. Hubungkan setiap teori dengan tolok ukur laboratorium ($\lambda_c, MFD, NA$); 3. Siapkan parameter dasar ini untuk studi atenuasi dan dispersi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah serat harus bekerja di jendela $1.550\text{ nm}$ dengan rugi tekuk sangat rendah, dua pilihan desain apa dari Buku 19 yang saling mendukung? <em>Kunci singkat:</em> Operasi single-mode ($V$ mendekati $2{,}2\text{–}2{,}3$) dan struktur parit indeks bias rendah (trench-assisted G.657). <em>Latihan:</em> Bagaimana perubahan ini memengaruhi ukuran $MFD$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum seluruh bahasan teknis Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Ringkasan panduan memilih jenis serat khusus</em> dengan penerapan di <em>Evaluasi mandiri rumus utama pandu gelombang (checklist)</em>. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari persamaan mode terpisah tanpa menghubungkannya ke keputusan perancangan kabel nyata.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi mandiri rumus utama pandu gelombang (checklist)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan penguasaan satuan dan makna fisik seluruh persamaan inti Buku 19.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan penguasaan satuan dan makna fisik seluruh persamaan inti Buku 19.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Evaluasi mandiri rumus utama pandu gelombang (checklist).</li><li>Alur verifikasi teknis: Uji setiap rumus memakai kasus standar serat G.652D; dilanjutkan Pastikan seluruh besaran tak bersatuan seperti $V$ dan $\Delta$ dihitung benar.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana menggunakan nilai $\log$ basis natural ($\ln$) alih-alih basis 10 ($\log_{10}$) pada rumus dB.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan mahir menghitung $\Delta$, $\theta_c$, $NA$, $V$, $\lambda_c$, $M$, $MFD$, rugi lateral $\alpha_{lat}$, serta frekuensi optik $\nu = c/\lambda$ tanpa tertukar radius dan diameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji setiap rumus memakai kasus standar serat G.652D; 2. Pastikan seluruh besaran tak bersatuan seperti $V$ dan $\Delta$ dihitung benar; 3. Verifikasi konversi daya linier ke dB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji konversi cepat: daya $1{,}0\text{ mW}$ setara $0\text{ dBm}$, sedangkan $0{,}1\text{ mW}$ setara berapa dBm? <em>Kunci singkat:</em> $10\log_{10}(0{,}1) = -10\text{ dBm}$. <em>Latihan:</em> Berapa mW daya yang setara dengan $+6\text{ dBm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji ketelitian satuan dasar sebelum masuk ke hitungan anggaran daya Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Peta besar seluruh arsitektur pandu gelombang serat optik</em> agar siap dipakai pada analisis <em>Jembatan dari mode transmisi menuju mekanisme atenuasi (Buku 20)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\log$ basis natural ($\ln$) alih-alih basis 10 ($\log_{10}$) pada rumus dB.</p>

  </details>

  <details>
  <summary><h3>C. Jembatan dari mode transmisi menuju mekanisme atenuasi (Buku 20)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan keterkurungan mode dengan kehilangan daya hamburan dan tekukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keterkurungan mode dengan kehilangan daya hamburan dan tekukan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Jembatan dari mode transmisi menuju mekanisme atenuasi (Buku 20).</li><li>Alur verifikasi teknis: Tandai parameter serat yang paling sensitif terhadap redaman; dilanjutkan Catat bagaimana $\lambda$ panjang menurunkan hamburan Rayleigh namun menaikkan sensitivitas tekuk.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira atenuasi serat sama konstan di semua panjang gelombang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur kaca silika dan sebaran medan evanescent yang dibahas di sini menentukan langsung besaran hamburan Rayleigh ($\propto \lambda^{-4}$), serapan $\text{OH}^-$, serta rugi tekuk makro dan mikro di Buku 20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai parameter serat yang paling sensitif terhadap redaman; 2. Catat bagaimana $\lambda$ panjang menurunkan hamburan Rayleigh namun menaikkan sensitivitas tekuk; 3. Gunakan nilai dB/km sebagai masukan anggaran daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hamburan Rayleigh berbanding terbalik dengan $\lambda^4$. Berapa kali lebih kecil hamburan pada $1.550\text{ nm}$ dibanding $850\text{ nm}$? <em>Kunci singkat:</em> $(1550 / 850)^4 \approx (1{,}82)^4 \approx 11{,}1$ kali lebih kecil! <em>Latihan:</em> Bandingkan nilai hamburan di $1.550\text{ nm}$ terhadap $1.310\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjembatani teori pandu gelombang ke topik utama atenuasi Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi mandiri rumus utama pandu gelombang (checklist)</em> utuh, parameter di sini diteruskan ke <em>Jembatan dari kecepatan grup mode menuju dispersi (Buku 20)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira atenuasi serat sama konstan di semua panjang gelombang.</p>

  </details>

  <details>
  <summary><h3>D. Jembatan dari kecepatan grup mode menuju dispersi (Buku 20)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan perbedaan kecepatan antar-mode dengan pelebaran pulsa digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan perbedaan kecepatan antar-mode dengan pelebaran pulsa digital.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Jembatan dari kecepatan grup mode menuju dispersi (Buku 20).</li><li>Alur verifikasi teknis: Tinjau kembali selisih waktu tiba antar-mode tertinggi dan terendah; dilanjutkan Hubungkan dengan profil indeks step vs graded.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana mengira menghilangkan mode ganda (memakai SMF) otomatis menghapus seluruh pelebaran pulsa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap mode ($LP_{lm}$) memiliki konstanta propagasi $\beta$ dan kecepatan grup $v_g$ berbeda, pulsa cahaya yang masuk bersamaan di multimode menyebar melebar di ujung penerima (dispersi intermodal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kembali selisih waktu tiba antar-mode tertinggi dan terendah; 2. Hubungkan dengan profil indeks step vs graded; 3. Catat bahwa single-mode tetap mengalami dispersi kromatik dan PMD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu mode tiba pada $5{,}00\,\mu\text{s}$ dan mode lain pada $5{,}05\,\mu\text{s}$ setelah $1\text{ km}$, berapa pelebaran pulsa yang terjadi? <em>Kunci singkat:</em> $50\text{ ns/km}$ (membatasi laju bit maksimum secara drastis!). <em>Latihan:</em> Berapa periode bit untuk laju $1\text{ Gbps}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyiapkan intuisi fisik menuju analisis dispersi penuh di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Jembatan dari mode transmisi menuju mekanisme atenuasi (Buku 20)</em> dan mendasari keputusan pada <em>Penutup Buku 19 dan kesiapan masuk Buku 20 (Atenuasi dan Dispersi)</em>. <em>Sumber:</em> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menghilangkan mode ganda (memakai SMF) otomatis menghapus seluruh pelebaran pulsa.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 19 dan kesiapan masuk Buku 20 (Atenuasi dan Dispersi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum pencapaian belajar Buku 19 dan menentukan target lanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum pencapaian belajar Buku 19 dan menentukan target lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup Buku 19 dan kesiapan masuk Buku 20 (Atenuasi dan Dispersi).</li><li>Alur verifikasi teknis: Lakukan evaluasi mandiri pada soal komprehensif Bab 12F; dilanjutkan Pastikan seluruh istilah inti ($\theta_c, NA, V, MFD, LP_{lm}$) dipahami intuitif.</li><li>Kesiapan desain dan pencegahan kekeliruan: menghindari kondisi di mana melanjutkan ke topik komponen aktif (Buku 21) sebelum menguasai sifat propagasi pasif serat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembaca kini menguasai mekanisme pandu gelombang, syarat mode, polarisasi, kopel, dan struktur serat khusus sebagai landasan kokoh untuk mendalami batasan jarak dan laju bit di Buku 20.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan evaluasi mandiri pada soal komprehensif Bab 12F; 2. Pastikan seluruh istilah inti ($\theta_c, NA, V, MFD, LP_{lm}$) dipahami intuitif; 3. Lanjutkan langsung ke Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga parameter paling penting yang harus Anda bawa dari Buku 19 saat membuka datasheet serat baru adalah? <em>Kunci singkat:</em> Panjang gelombang cutoff ($\lambda_c$), Mode Field Diameter ($MFD$), dan profil/atenuasi serta $NA$. <em>Latihan:</em> Periksa apakah serat G.652D ideal untuk laju 10G jarak $40\text{ km}$ pada $\lambda = 1.550\text{ nm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini mengakhiri cakupan Buku 19 dan mengantarkan langsung ke Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Jembatan dari kecepatan grup mode menuju dispersi (Buku 20)</em> ke tahap perancangan akhir. <em>Sumber:</em> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke topik komponen aktif (Buku 21) sebelum menguasai sifat propagasi pasif serat.</p>

  </details>

</details>
