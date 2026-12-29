<h1>Dasar Fotonika: Foton, Mode Optik, dan Komponen Fotonik</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 03. Fisika Atom, Molekul, dan Optik — Rumpun Fotonika dan Serat Optik — Buku 18.</p>
<p><strong>Batas Cakupan:</strong> Foton sebagai kuantum cahaya; kecepatan grup vs fasa dan dispersi; pandu gelombang dielektrik slab dan silinder serta mode optik; pengantar komponen fotonik pasif dan aktif (kopler, filter, modulator, fotodetektor, LED). TIDAK membahas komunikasi jarak jauh antar kota (dibahas di Buku 23 rumpun Fotonika dan Serat Optik) dan tidak membahas fisika laser (dibahas di rumpun Laser dan Optika Kuantum).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Saleh, B. E. A., &amp; Teich, M. C. (2019). <em>Fundamentals of Photonics</em> (3rd ed., 2-Vol. Set). Wiley, ISBN <code>978-1-119-50687-4</code>.</li>
  <li><strong>[S2]</strong> Agrawal, G. P. (2021). <em>Fiber-Optic Communication Systems</em> (5th ed.). John Wiley &amp; Sons, ISBN <code>978-1-119-73736-0</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Fotonika dan Cahaya sebagai Foton</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memperkenalkan fotonika sebagai padanan optik dari elektronika serta dasar kuantisasi energi, momentum, dan fluks foton.</p>
  <details>
  <summary><h3>A. Kedudukan Fotonika di antara Optika dan Elektronika</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran pembangkitan, pemanduan, pemrosesan, dan pendeteksian cahaya dalam teknologi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan frekuensi kerja sinyal fotonik ($\sim 200$ THz) dengan elektronik ($\sim$ GHz) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pita komunikasi utama: O-band (1310 nm) dan C-band (1550 nm); jendela tampak (400–700 nm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f=\frac{c}{\lambda}$; untuk $\lambda=1550$ nm, $f\approx 193{,}4$ THz [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung frekuensi optik dalam THz dari panjang gelombang vakum nanometer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita C (1530–1565 nm) memiliki lebar spektrum $\Delta f\approx 4{,}4$ THz [S1]. Latihan: hitung frekuensi pusat pita O ($\lambda=1310$ nm) (jawaban: $\approx 228{,}8$ THz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem jaringan komunikasi antar kota (milik Buku 23).</p>
  <h4>Keterkaitan</h4>
  <p>Landasan peta seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fotonika hanya membahas transmisi serat optik tanpa mencakup fotonik terpadu dan detektor.</p>
  </details>
  <details>
  <summary><h3>B. Foton sebagai Kuantum Energi dan Momentum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat gelombang klasik $(\lambda, f)$ dengan sifat partikel $(E, p)$ foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi foton dalam Joule dan eV serta momentum linearnya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta Planck $h=6{,}626\times 10^{-34}$ J·s; rumus cepat $E(\text{eV})\approx 1240/\lambda(\text{nm})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E=hf=\frac{hc}{\lambda}$; $p=\frac{h}{\lambda}=\frac{E}{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus cepat eV untuk membandingkan energi foton terhadap celah pita semikonduktor ($E_g$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: foton telekomunikasi $\lambda=1550$ nm memiliki energi $E=1240/1550=0{,}80$ eV dan momentum $p=4{,}28\times 10^{-28}$ kg·m/s [S1]. Latihan: hitung energi foton cahaya hijau 532 nm (jawaban: $\approx 2{,}33$ eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi fotonika klasik–kuantum dasar, bukan elektrodinamika kuantum penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada responsivitas fotodetektor Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan Joule saat membandingkan dengan $E_g$ semikonduktor dalam eV tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Fluks Foton dan Daya Optik</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi daya berkas optik $P$ (Watt) menjadi jumlah foton per detik $\Phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fluks foton untuk berkas laser/LED monokromatik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fluks foton $\Phi=P/(hf)$; intensitas $I=P/A$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Phi=\frac{P\lambda}{hc}$ (foton/s) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi daya $P$ (W) dengan energi satu foton $E$ (Joule).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya $P=1{,}0$ mW pada $\lambda=1550$ nm ($E=1{,}28\times 10^{-19}$ J) setara fluks $\Phi\approx 7{,}80\times 10^{15}$ foton/s [S1]. Latihan: berapa daya optik yang setara $10^{12}$ foton/s pada $\lambda=620$ nm ($E=2{,}0$ eV)? (jawaban: $\approx 0{,}32\ \mu\text{W}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sumber pita lebar, gunakan integrasi spektral.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar batas derau tembakan (*shot noise*) Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua sumber 1 mW (biru vs inframerah) memancarkan jumlah foton per detik yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Statistik Foton dan Batas Derau Tembakan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan distribusi Poisson untuk kedatangan foton koheren dalam jendela waktu $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung simpangan baku fluktuasi foton $\sigma_N=\sqrt{\bar{N}}$ dan SNR ideal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rata-rata foton $\bar{N}=\Phi T$; rasio sinyal-ke-derau $\text{SNR}=\sqrt{\bar{N}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(n)=\frac{\bar{N}^n e^{-\bar{N}}}{n!}$; $\sigma_N=\sqrt{\bar{N}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{N}$ dalam satu periode bit $T=1/B$, lalu ambil akar kuadrat untuk SNR maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika rata-rata $100$ foton tiba per bit, maka $\sigma_N=10$ dan batas $\text{SNR}=10$ (20 dB) [S1]. Latihan: berapa rata-rata foton minimum agar $\text{SNR}=100$? (jawaban: $10^4$ foton).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *squeezed light* (milik cabang Optika Kuantum).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas sensitivitas penerima optik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SNR membaik linear terhadap jumlah foton (seharusnya akar kuadrat).</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Spektrum dan Jendela Transmisi Silika</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa serat silika beroperasi optimal pada 850 nm, 1310 nm, dan 1550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber redaman utama (hamburan Rayleigh $\propto\lambda^{-4}$ dan serapan OH$^-$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Redaman tipikal: $\sim 0{,}2$ dB/km di 1550 nm, $\sim 0{,}35$ dB/km di 1310 nm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_{\text{Rayleigh}}\propto\frac{1}{\lambda^4}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kehilangan hamburan Rayleigh saat berpindah dari 850 nm ke 1550 nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $(1550/850)^4\approx 11{,}1$, hamburan Rayleigh di 1550 nm sebelas kali lebih kecil daripada di 850 nm [S2]. Latihan: jika redaman di 1550 nm sebesar $0{,}20$ dB/km, berapa rugi total pada serat 20 km? (jawaban: $4{,}0$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur tautan antar kota (milik Buku 23).</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi pemilihan panjang gelombang kerja Bab 5–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira redaman serat selalu lebih rendah pada panjang gelombang lebih pendek.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 18 terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dasar fotonika dan mode pandu gelombang (Buku 18) dari laser (rumpun Laser) dan jaringan jarak jauh (Buku 23).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan topik mana yang dibahas di Buku 18 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan: foton, dispersi, pandu gelombang slab/serat, komponen pasif/aktif dasar; di luar cakupan: fisika rongga laser, WDM jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta estafet: Buku 17 (Zeeman/ESR) $\to$ Buku 18 (Dasar Fotonika) $\to$ Buku 19–23 [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh contoh berfokus pada fisika mode dan perangkat tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung frekuensi ternormalisasi $V$ serat optik masuk Buku 18; merancang penguat EDFA berantai 1000 km masuk Buku 23 [S1]. Latihan: apakah fisika pompa populasi inversi laser masuk Buku 18? (jawaban: tidak, milik rumpun Laser dan Optika Kuantum).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fabrikasi bersih (*cleanroom*) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas rumpun Fotonika dan Serat Optik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan bab penuh perancangan laser semikonduktor atau DWDM antar benua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kecepatan Fasa, Kecepatan Grup, dan Dispersi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perbedaan fundamental antara laju rambat fase gelombang tunggal dan laju paket energi pulsa dalam medium optik.</p>
  <details>
  <summary><h3>A. Kecepatan Fasa dan Indeks Bias Efektif</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $v_p=\omega/k=c/n$ untuk gelombang monokromatik di medium dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang medium dan konstanta propagasi $\beta=n k_0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan gelombang vakum $k_0=2\pi/\lambda_0$; indeks bias $n(\omega)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p=\frac{\omega}{\beta}=\frac{c}{n(\omega)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi kecepatan cahaya vakum $c$ dengan indeks bias medium $n$ pada frekuensi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silika murni ($n=1{,}444$ di 1550 nm), $v_p\approx 2{,}076\times 10^8$ m/s dan $\beta=2\pi(1{,}444)/(1{,}55\times 10^{-6})\approx 5{,}85\times 10^6$ rad/m [S1]. Latihan: berapa $\lambda_{\text{med}}$ di dalam silikon ($n=3{,}48$) untuk $\lambda_0=1550$ nm? (jawaban: $\approx 445$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Medium homogen isotropik tanpa rugi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan dengan $v_g$ di Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan fase sama dengan kecepatan pengiriman informasi pulsa.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Grup dan Indeks Grup</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju rambat selubung paket gelombang $v_g=d\omega/d\beta$ dan indeks bias grup $N_g=c/v_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $v_g$ dan $N_g=n-\lambda\,(dn/d\lambda)$ dari kurva dispersi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi dua frekuensi $\omega\pm\Delta\omega$; kecepatan energi pulsa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_g=\frac{d\omega}{d\beta}=\frac{c}{N_g};\quad N_g=n-\lambda\frac{dn}{d\lambda}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan $dn/d\lambda$ (umumnya negatif pada dispersi normal) lalu masukkan ke $N_g$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di silika 1550 nm ($n=1{,}444$, $\lambda\\,dn/d\\lambda=-0{,}018$), didapat $N_g=1{,}462$ dan $v_g=2{,}05\times 10^8$ m/s [S1]. Latihan: hitung waktu tempuh pulsa dalam 10 km serat tersebut (jawaban: $\approx 48{,}8\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gagal di dekat pita serapan resonansi ekstrem (dispersi anomal tajam).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada pengukuran waktu tempuh pulsa dan resonator cincin.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada $-\lambda\,dn/d\lambda$ sehingga $N_g<n$ di medium dispersi normal.</p>
  </details>
  <details>
  <summary><h3>C. Dispersi Kecepatan Grup (GVD) dan Parameter D</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter GVD $\beta_2=d^2\beta/d\omega^2$ dan parameter dispersi teknik $D$ (ps/(nm·km)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi antara $\beta_2$ ($\text{ps}^2/\text{km}$) dan $D$ ($\text{ps}/(\text{nm}\cdot\text{km})$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dispersi normal ($\beta_2>0, D<0$) vs anomal ($\beta_2<0, D>0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$D=-\frac{2\pi c}{\lambda^2}\beta_2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda negatif agar $\beta_2<0$ di 1550 nm menghasilkan $D>0$ ($\approx +17$ ps/(nm·km)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat standar di 1550 nm memiliki $\beta_2\approx -21{,}7\ \text{ps}^2/\text{km}$, setara $D=-(2\pi\times 3\times 10^8)(-21{,}7\times 10^{-27})/(1{,}55\times 10^{-6})^2\approx +17{,}0$ ps/(nm·km) [S2]. Latihan: di panjang gelombang mana silika standar memiliki $D\approx 0$? (jawaban: sekitar $1310$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Dispersi orde tiga ($\beta_3$) hanya relevan tepat di sekitar $D=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Penentu pelebaran pulsa di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $D=0$ di 1550 nm untuk serat SMF-28 standar.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran Pulsa Akibat Dispersi Kromatik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan lebar pulsa $\Delta\tau=D\,L\,\Delta\lambda$ sepanjang pandu gelombang panjang $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir batas lebar pita dasar pada serat sepanjang beberapa kilometer [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lebar spektral sumber $\Delta\lambda$; jarak panjang $L$; panjang dispersi $L_D=T_0^2/|\beta_2|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\tau=|D|\,L\,\Delta\lambda$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan $|D|$ (ps/(nm·km)), panjang $L$ (km), dan lebar spektrum $\Delta\lambda$ (nm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumber LED berlebar $\Delta\lambda=30$ nm pada serat $L=2$ km dengan $D=17$ ps/(nm·km) melebar sebesar $\Delta\tau=1020$ ps $\approx 1{,}02$ ns [S2]. Latihan: bila diganti laser berlebar $\Delta\lambda=0{,}1$ nm, berapa $\Delta\tau$? (jawaban: $3{,}4$ ps).</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk pulsa Gaussian terchirp diuraikan ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa sumber pita sempit penting di fotonika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lebar spektrum sumber $\Delta\lambda$ ketika menghitung pelebaran pulsa.</p>
  </details>
  <details>
  <summary><h3>E. Dispersi Material vs Dispersi Pandu Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi sifat bahan kaca ($D_m$) dari kontribusi geometri kurungan mode ($D_w$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana insinyur menggeser titik dispersi nol dari 1310 nm ke 1550 nm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dispersi total $D=D_m+D_w$; serat *dispersion-shifted*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$D_{\text{total}}=D_{\text{material}}+D_{\text{pandu}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kurva $D_m$ (bernilai $+22$ di 1550 nm) dengan $D_w$ (umumnya negatif $\approx -5$ ps/(nm·km)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika di 1550 nm $D_m=+22$ ps/(nm·km) dan geometri inti diperkecil agar $D_w=-22$ ps/(nm·km), maka dispersi total bergeser menjadi nol [S2]. Latihan: apakah perubahan ukuran inti mengubah $D_m$? (jawaban: tidak, hanya mengubah $D_w$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi dispersi jaringan panjang (milik Buku 23).</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung Bab 2 ke geometri pandu gelombang Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik dispersi nol serat hanya ditentukan oleh komposisi kimia kaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemantulan Internal Total dan Optika Sinar</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau hukum Snell, sudut kritis, dan bukaan numerik sebagai gambaran intuitif pertama mekanisme pemanduan cahaya.</p>
  <details>
  <summary><h3>A. Hukum Snell dan Sudut Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut batas pemantulan internal total (TIR) antara inti berindeks $n_1$ dan selubung $n_2<n_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut kritis $\theta_c=\arcsin(n_2/n_1)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Syarat TIR: $n_1>n_2$ dan $\theta_i>\theta_c$ (diukur dari normal batas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sin\theta_c=\frac{n_2}{n_1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $n_1>n_2$ sebelum menghitung $\arcsin(n_2/n_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat silika dengan $n_1=1{,}460$ dan $n_2=1{,}446$ memiliki $\sin\theta_c=0{,}9904$ sehingga $\theta_c\approx 82{,}1^\circ$ [S1]. Latihan: hitung $\theta_c$ untuk antarmuka silikon ($3{,}48$) ke silika ($1{,}44$) (jawaban: $\approx 24{,}4^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gambar sinar gagal ketika ketebalan inti mendekati orde panjang gelombang $\lambda$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bukaan numerik Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $n_1$ dan $n_2$ di dalam $\arcsin$ sehingga muncul galat domain $>1$.</p>
  </details>
  <details>
  <summary><h3>B. Bukaan Numerik (NA) dan Kerucut Penerimaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sudut maksimum cahaya dari udara yang masih terpandu di dalam inti serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{NA}=\sqrt{n_1^2-n_2^2}$ dan sudut penerimaan setengah $\theta_a$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan indeks relatif $\Delta=(n_1^2-n_2^2)/(2n_1^2)\approx (n_1-n_2)/n_1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NA}=n_0\sin\theta_a=\sqrt{n_1^2-n_2^2}\approx n_1\sqrt{2\Delta}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{NA}$ lalu ambil $\arcsin(\text{NA})$ untuk sudut penerimaan di udara ($n_0=1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n_1=1{,}460$ dan $n_2=1{,}446$, didapat $\text{NA}=0{,}202$ dan $\theta_a=\arcsin(0{,}202)\approx 11{,}6^\circ$ [S1]. Latihan: hitung $\\text{NA}$ bila $n_1=1{,}480$ dan $\Delta=0{,}01$ (jawaban: $\approx 0{,}209$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat pada serat langkah-indeks besar (multimode).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada kopling sumber cahaya ke serat Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cahaya ber-sudut lebih besar dari $\theta_a$ akan langsung hilang tanpa merugi secara bertahap di selubung.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Fase Fresnel dan Gelombang Evanesen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa saat TIR berlangsung, medan tidak berhenti tajam di batas tetapi meluruh eksponensial ke dalam selubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kedalaman penetrasi gelombang evanesen $d_p$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ekor eksponensial $e^{-x/d_p}$; pergeseran fasa Goos–Hänchen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d_p=\frac{\lambda}{2\pi\sqrt{n_1^2\sin^2\theta-n_2^2}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $d_p$ tepat di atas sudut kritis dan pada sudut rambat miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada antarmuka kaca–udara ($n_1=1{,}5, n_2=1{,}0$), cahaya $\lambda=600$ nm di $\theta=45^\circ$ memiliki $d_p\approx 0{,}27\ \mu\text{m}$ [S1]. Latihan: apa yang terjadi pada $d_p$ saat $\theta$ mendekati $\theta_c$? (jawaban: $d_p\to\infty$, medan menyebar jauh ke selubung).</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan gelombang penuh dilengkapi di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mekanisme kerja kopler arah Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada energi elektromagnetik sama sekali di luar batas inti saat TIR.</p>
  </details>
  <details>
  <summary><h3>D. Dispersi Antar-Mode pada Gambaran Sinar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perbedaan waktu tiba antara sinar lurus (meridional $\theta=90^\circ$) dan sinar paling miring ($\theta_c$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir pelebaran pulsa antar-mode $\Delta\tau_{\text{mode}}$ pada serat multimode [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jarak lintasan $L$ vs $L/\sin\theta_c=L n_1/n_2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\tau_{\text{mode}}=\frac{L n_1}{c}\left(\frac{n_1}{n_2}-1\right)\approx\frac{L\,n_1\Delta}{c}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $L, n_1, \Delta$ untuk membandingkan terhadap dispersi kromatik Bab 2.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat multimode langkah-indeks sepanjang $L=1$ km dengan $n_1=1{,}46$ dan $\Delta=0{,}01$ mengalami pelebaran $\Delta\tau_{\text{mode}}\approx 48{,}7$ ns (sangat membatasi laju data!) [S2]. Latihan: bagaimana serat mode tunggal menghilangkan dispersi ini? (jawaban: hanya memandu satu mode dasar).</p>
  <h4>Batas Cakupan</h4>
  <p>Dispersi antar-mode jauh lebih besar daripada dispersi kromatik.</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi utama serat mode tunggal Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap serat berdiameter besar selalu memiliki lebar pita lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Syarat Interferensi Konstruktif Menuju Mode Pandu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gambaran sinar memantul dengan syarat total pergeseran fase pulang-pergi sama dengan $2\pi m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan karakteristik mode diskrit pandu gelombang slab [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Indeks mode $m=0,1,2,\dots$; fasa pantul Fresnel $\phi_r(\theta)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$2 k_0 n_1 d\cos\theta - 2\phi_r(\theta)=2\pi m$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa tidak semua sudut $\theta>\theta_c$ diizinkan; hanya sudut diskrit yang memenuhi interferensi konstruktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ketebalan pelat $d$ diperkecil di bawah setengah panjang gelombang efektif, hanya mode $m=0$ yang bertahan [S1]. Latihan: apakah mungkin pandu gelombang simetris memiliki nol mode terpandu? (jawaban: tidak, mode $m=0$ selalu ada di slab simetris).</p>
  <h4>Batas Cakupan</h4>
  <p>Diperdalam secara formal dengan persamaan Helmholtz di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan halus dari optika sinar ke optika gelombang Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap sudut di atas sudut kritis selalu menjadi mode pandu yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pandu Gelombang Dielektrik Slab (Planar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan persamaan gelombang elektromagnetik pada pandu gelombang datar tiga lapis (selubung–inti–substrat) untuk memperoleh mode TE dan TM.</p>
  <details>
  <summary><h3>A. Struktur Slab dan Persamaan Helmholtz Tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan persamaan diferensial untuk komponen medan transversal pada geometri slab tebal $d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan solusi osilasi di inti ($|x|<d/2$) dan peluruhan eksponensial di selubung ($|x|>d/2$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta propagasi $\beta$; parameter inti $\kappa=\sqrt{n_1^2 k_0^2-\beta^2}$; parameter peluruhan $\gamma=\sqrt{\beta^2-n_2^2 k_0^2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inti: $\frac{d^2 E_y}{dx^2}+\kappa^2 E_y=0$; selubung: $\frac{d^2 E_y}{dx^2}-\gamma^2 E_y=0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas indeks efektif mode terpandu: $n_2<n_{\text{eff}}=\beta/k_0<n_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $n_1=1{,}50, n_2=1{,}45$, dan $\lambda_0=1{,}55\ \mu\text{m}$, mode dengan $n_{\text{eff}}=1{,}48$ memiliki $\kappa\approx 0{,}99\ \mu\text{m}^{-1}$ dan $\gamma\approx 1{,}21\ \mu\text{m}^{-1}$ [S1]. Latihan: apa yang terjadi bila $n_{\text{eff}}<n_2$? (jawaban: mode tidak terpandu dan bocor sebagai radiasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan slab tak hingga di arah $y$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar syarat batas TE Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari mode terpandu di luar rentang $n_2<n_{\text{eff}}<n_1$.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Mode TE Genap dan Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kontinuitas $E_y$ dan $dE_y/dx$ pada batas $x=\pm d/2$ untuk memperoleh persamaan dispersi TE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan persamaan eigen $\kappa\tan(\kappa d/2)=\gamma$ (genap) dan $-\kappa\cot(\kappa d/2)=\gamma$ (ganjil) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Profil simetris $\cos(\kappa x)$ (genap) dan $\sin(\kappa x)$ (ganjil); mode dasar $TE_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TE genap: $\tan\left(\frac{\kappa d}{2}\right)=\frac{\gamma}{\kappa}$; ganjil: $-\cot\left(\frac{\kappa d}{2}\right)=\frac{\gamma}{\kappa}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode grafis titik potong kurva $\tan$ dengan kurva lingkaran $\sqrt{V^2-u^2}/u$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan parameter ternormalisasi $V=k_0(d/2)\sqrt{n_1^2-n_2^2}=2{,}0$, mode genap $TE_0$ memiliki 1 solusi dan mode ganjil $TE_1$ berada tepat di atas batas cut-off $V=\pi/2\approx 1{,}57$ [S1]. Latihan: pada nilai $V$ berapa mode $TE_2$ mulai muncul? (jawaban: $V=\pi\approx 3{,}14$).</p>
  <h4>Batas Cakupan</h4>
  <p>Slab simetris ($n_2=n_3$); kasus asimetris memiliki cut-off berbeda untuk $TE_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan dengan mode TM Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mode $TE_1$ selalu ada pada ketebalan inti sekecil apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Mode TM dan Perbedaannya dengan Mode TE</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kontinuitas $H_y$ dan $(1/n^2)dH_y/dx$ pada batas dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kurva dispersi TM sedikit di bawah TE pada kontras indeks tinggi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor lompatan $(n_1/n_2)^2$ pada persamaan eigen TM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TM genap: $\tan\left(\frac{\kappa d}{2}\right)=\frac{n_1^2}{n_2^2}\frac{\gamma}{\kappa}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $n_{\text{eff}}$ mode $TE_0$ dan $TM_0$ pada pandu gelombang silikon ($n_1=3{,}48, n_2=1{,}44$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $(n_1/n_2)^2\approx 5{,}84$ pada silikon–silika, pembelahan polarisasi $n_{\text{eff}}(TE_0)-n_{\text{eff}}(TM_0)$ menjadi sangat besar [S1]. Latihan: kapan kurva TE dan TM hampir saling berimpit? (jawaban: pada pendekatan kontras lemah $n_1\approx n_2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kontras lemah menyederhanakan analisis ke mode LP di serat.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk polarisasi di pandu gelombang fotonik terpadu Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat kontinuitas $dH_y/dx$ tanpa faktor $1/n^2$ pada mode TM.</p>
  </details>
  <details>
  <summary><h3>D. Parameter V dan Jumlah Mode Pandu Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah mode $M$ yang didukung slab simetris dari nilai parameter $V$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus $M=\lceil 2V/\pi\rceil$ untuk slab simetris [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi ternormalisasi $V$; batas mode tunggal slab simetris $V<\pi/2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V=\frac{\pi d}{\lambda_0}\sqrt{n_1^2-n_2^2}$; $M_{\text{TE}}=\lfloor 2V/\pi\rfloor+1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V$ dari dimensi $d$, $\lambda_0$, dan bukaan numerik NA, lalu tentukan $M$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: slab $d=2\ \mu\text{m}$, $\lambda_0=1{,}55\ \mu\text{m}$, $\text{NA}=0{,}30$ memiliki $V=\pi(2/1{,}55)(0{,}30)\approx 1{,}22<\pi/2$, sehingga hanya mendukung mode tunggal $TE_0$ (dan $TM_0$) [S1]. Latihan: jika tebal diperbesar menjadi $d=6\ \mu\text{m}$, berapa jumlah mode TE? (jawaban: $V=3{,}65\implies M=3$ mode).</p>
  <h4>Batas Cakupan</h4>
  <p>Slab asimetris memiliki cut-off mode dasar tidak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Siap diperluas ke serat silinder ($V<2{,}405$) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas cut-off mode tunggal slab ($1{,}57$) dengan serat silinder ($2{,}405$).</p>
  </details>
  <details>
  <summary><h3>E. Faktor Kurungan Daya di dalam Inti</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi daya optik $\Gamma$ yang benar-benar merambat di dalam lapisan inti dibanding selubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir sensitivitas mode terhadap rugi serapan selubung atau bahan aktif [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi vektor Poynting $S_z$ atas wilayah inti dibagi total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Gamma=\frac{\int_{-d/2}^{d/2}S_z\,dx}{\int_{-\infty}^{\infty}S_z\,dx}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bagaimana $\Gamma\to 1$ saat $V\gg 1$ dan $\Gamma\to 0$ mendekati titik cut-off.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pandu gelombang silikon tipis dekat cut-off dengan $\Gamma=0{,}4$, sebanyak 60% daya merambat di dalam selubung silika sebagai gelombang evanesen [S1]. Latihan: mengapa mode ber-$\Gamma$ rendah cocok untuk sensor biologis evanesen? (jawaban: karena medan kuat berinteraksi langsung dengan analit di selubung).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada mode terpandu tunggal tanpa rugi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung desain kopler dan sensor Bab 9 dan 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh 100% daya mode terpandu berada tepat di dalam batas geometri inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pandu Gelombang Saluran dan Fotonika Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep slab 1D ke pandu gelombang saluran 2D (ridge/strip) pada chip fotonik silikon.</p>
  <details>
  <summary><h3>A. Jenis Geometri: Strip, Ridge/Rib, dan Slot</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga arsitektur pandu gelombang terintegrasi pada platform SOI (*Silicon-on-Insulator*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih geometri yang cocok untuk jari-jari belokan tajam vs rugi hambur rendah [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Strip waveguide (kurungan tinggi); rib waveguide (rugi rendah, cocok modulator); slot waveguide (medan di celah udara).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kontras SOI: $n_{\text{Si}}=3{,}48$, $n_{\text{SiO}_2}=1{,}44$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan strip untuk sirkuit rapat; gunakan rib ketika perlu kontak doping elektronik di sayap silikon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: strip silikon standar untuk pita C berukuran hanya $450\text{ nm}\times 220\text{ nm}$, jauh lebih kecil dari serat optik 9 $\mu$m [S1]. Latihan: berapa kali lebih kecil lebar strip Si dibanding inti serat mode tunggal? (jawaban: sekitar $20\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fabrikasi fotolitografi berada di ranah teknik mikroelektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Platform bagi kopler dan modulator Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dimensi pandu gelombang silikon harus sebesar inti serat optik.</p>
  </details>
  <details>
  <summary><h3>B. Metode Indeks Efektif (EIM) untuk Penaksiran Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pandu gelombang 2D secara pendekatan dengan memecahnya menjadi dua slab 1D berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung taksiran $n_{\text{eff}}$ pandu gelombang persegi panjang secara analitik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Langkah vertikal (ketebalan $h$) $\to n_{\text{eff,v}}$; langkah horizontal (lebar $w$) memakai $n_{\text{eff,v}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\text{eff,2D}}\approx n_{\text{eff,h}}(w, n_{\text{eff,v}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan slab tebal $h$ terlebih dahulu, lalu pakai hasilnya sebagai indeks inti slab lebar $w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika langkah vertikal memberi $n_{\text{eff,v}}=2{,}85$ dan langkah horizontal mengurangi menjadi $n_{\\text{eff,2D}}=2{,}35$, maka mode terkurung di antara $1{,}44$ dan $2{,}85$ [S1]. Latihan: di mana akurasi EIM paling tinggi? (jawaban: jauh dari cut-off dengan rasio aspek $w\gg h$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang akurat dekat cut-off; desain akhir memakai simulasi FDTD/FEM.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $n_1=3{,}48$ langsung pada langkah horizontal tanpa menurunkan ke $n_{\text{eff,v}}$ dulu.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Rambatan dan Rugi Belokan (Bending Loss)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber kehilangan daya pada chip: kekasaran dinding samping dan radiasi belokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan eksponensial rugi belokan terhadap jari-jari $R$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi hambur dinding $\alpha_{\text{scat}}$ (dB/cm); jari-jari belokan kritis $R_{\min}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_{\text{bend}}\propto \exp(-c_b R)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi rugi dB/cm menjadi persen daya tersisa pada panjang $L$ cm: $T=10^{-\alpha L/10}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pandu gelombang silikon dengan rugi $2{,}0$ dB/cm sepanjang $L=5$ mm memiliki rugi $1{,}0$ dB (daya tersisa $10^{-0{,}1}\approx 79{,}4\%$) [S1]. Latihan: jika jari-jari belokan diperkecil drastis di bawah $R_{\min}=5\ \mu\text{m}$, apa yang terjadi? (jawaban: rugi radiasi melonjak eksponensial).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai numerik rugi sangat bergantung kualitas proses etsa.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan ukuran jejak (*footprint*) sirkuit fotonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan dB/km (serat) dengan dB/cm (chip silikon).</p>
  </details>
  <details>
  <summary><h3>D. Tantangan Kopling Serat ke Chip</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan masalah ketidakcocokan ukuran mode (9 $\mu$m serat vs 0,45 $\mu$m strip Si) dan dua solusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan *edge coupler* (taper terbalik) vs *grating coupler* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi kopling (dB/faset); lebar pita optik; sensitivitas polarisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi tumpang tindih: $\eta\propto\frac{\left|\int E_1^* E_2\,dA\right|^2}{\int |E_1|^2\,dA\int |E_2|^2\,dA}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perkiraan rugi ketidakcocokan ukuran mode Gaussian $w_1$ dan $w_2$: $\eta=4/(w_1/w_2+w_2/w_1)^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kopling langsung antara $w_1=4{,}5\ \mu\text{m}$ dan $w_2=0{,}25\ \mu\text{m}$ memberi $\eta=4/(18+0{,}056)^2\approx 0{,}012$ (rugi $\approx -19$ dB!) [S1]. Latihan: berapa rugi (dB) bila $w_1=w_2$? (jawaban: $0$ dB ideal).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain kisi difraksi detail berada di optika fisis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan serat (Bab 6) dengan komponen chip (Bab 9–11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira serat mode tunggal bisa ditempel langsung ke ujung strip silikon tanpa taper.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Platform Material Fotonik (SOI, SiN, InP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan indeks bias, jendela transparansi, dan kemampuan sumber cahaya aktif antar-platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih platform yang sesuai untuk aplikasi tampak, pasif ultra-rendah rugi, atau terintegrasi aktif [S1].</p>
  <h4>Poin bahasan</h4>
  <p>SOI ($n=3{,}48$, $\lambda>1{,}1\ \mu\text{m}$); SiN ($n=2{,}0$, tampak–IR); InP (sumber cahaya aktif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang celah pita Si: $E_g=1{,}12$ eV ($\lambda_c\approx 1107$ nm) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan energi foton kerja $hf<E_g$ agar tidak diserap habis oleh bahan pandu gelombang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silikon transparan pada 1550 nm ($0{,}80$ eV $<1{,}12$ eV), tetapi menyerap kuat cahaya merah 633 nm ($1{,}96$ eV) [S1]. Latihan: platform mana yang tepat untuk pandu gelombang cahaya tampak 532 nm? (jawaban: silikon nitrida, SiN).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proses fabrikasi CMOS penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum masuk serat optik silinder Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pandu gelombang silikon murni untuk cahaya tampak hijau 532 nm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Serat Optik Silinder dan Mode Terpandu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur serat optik langkah-indeks silinder, mode LP, dan batas operasi mode tunggal.</p>
  <details>
  <summary><h3>A. Struktur Serat Langkah-Indeks dan Serat Indeks Berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil indeks bias $n(r)$ pada *step-index* vs *graded-index* (GRIN).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana profil parabolik GRIN menyamakan waktu tempuh antar-mode [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jari-jari inti $a$; diameter selubung standar $125\ \mu\text{m}$; profil $\alpha=2$ (parabolik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah-indeks: $n(r)=n_1$ ($r<a$), $n_2$ ($r>a$); GRIN: $n^2(r)=n_1^2[1-2\Delta(r/a)^\alpha]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan diameter inti umum: SMF ($\sim 8$–$9\ \mu\text{m}$) vs MMF ($50$ atau $62{,}5\ \mu\text{m}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: profil parabolik ideal menekan dispersi antar-mode dari orde $\Delta$ menjadi $\Delta^2/8$ (untuk $\Delta=0{,}01$, turun hingga $\approx 800\times$!) [S2]. Latihan: berapakah diameter luar kaca selubung standar telekomunikasi? (jawaban: $125\ \mu\text{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada profil tanpa cacat fabrikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar analisis mode tunggal Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap diameter 125 $\mu$m adalah diameter inti pembawa cahaya.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Ternormalisasi V dan Batas Mode Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan $V$ serat silinder dan syarat mode tunggal $V<2{,}405$ (akar pertama fungsi Bessel $J_0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang cut-off $\lambda_c$ dan jumlah mode serat multimode [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $V=\frac{2\pi a}{\lambda}\text{NA}$; mode tunggal $V<2{,}405$; multimode $M\approx V^2/2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V=\frac{2\pi a}{\lambda}\sqrt{n_1^2-n_2^2}$; $\lambda_c=\frac{2\pi a\,\text{NA}}{2{,}405}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V$ lalu bandingkan dengan $2{,}405$; untuk $V\gg 2{,}405$, taksir $M\approx V^2/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat $a=4{,}1\ \mu\text{m}$ dengan $\text{NA}=0{,}12$ pada $\lambda=1550$ nm memiliki $V=1{,}99<2{,}405$ (mode tunggal) dan $\lambda_c=1285$ nm [S2]. Latihan: berapa perkiraan jumlah mode jika $a=25\ \mu\text{m}$ dan $\text{NA}=0{,}20$ pada $\lambda=1310$ nm? (jawaban: $V=24{,}0\implies M\approx 288$ mode).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus $M\approx V^2/2$ berlaku pada langkah-indeks ($V\gg 1$); GRIN parabolik $\approx V^2/4$.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep paling penting di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira serat mode tunggal tetap mode tunggal pada panjang gelombang pendek (mis. 633 nm < $\lambda_c$).</p>
  </details>
  <details>
  <summary><h3>C. Mode LP (Linearly Polarized) pada Pendekatan Kontras Lemah</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan mode vektor hibrida ($HE, EH, TE, TM$) menjadi mode skalar $LP_{lm}$ ketika $n_1\approx n_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola intensitas radial dan azimutal untuk $LP_{01}$, $LP_{11}$, dan $LP_{21}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Indeks azimutal $l$ ($2l$ simpul sudut); indeks radial $m$; degenerasi polarisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode dasar: $LP_{01}$ (profil mirip Gaussian); $LP_{11}$ (dua lobus) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan mode berdasarkan nilai cut-off $V_c$: $LP_{01}$ (0), $LP_{11}$ (2,405), $LP_{21}/LP_{02}$ (3,832).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat dengan $V=3{,}0$ berada di antara $2{,}405$ dan $3{,}832$, sehingga hanya memandu $LP_{01}$ dan $LP_{11}$ [S1]. Latihan: berapa total mode polarisasi degenerat yang dimiliki $LP_{01}$? (jawaban: 2 polarisasi ortogonal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memisahkan split kecil indeks antar-submode vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar konsep MFD di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mode tunggal $LP_{01}$ hanya memiliki 1 keadaan polarisasi.</p>
  </details>
  <details>
  <summary><h3>D. Diameter Medan Mode (MFD) dan Pendekatan Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan ukuran efektif berkas mode dasar $LP_{01}$ memakai rumus Marcuse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{MFD}=2w$ dari jari-jari inti $a$ dan nilai $V$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lebar $1/e^2$ intensitas; bagian daya yang meluas ke selubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{w}{a}\approx 0{,}65+\frac{1{,}619}{V^{3/2}}+\frac{2{,}879}{V^6}$ ($1{,}2<V<2{,}4$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $w/a$ dari $V$, kalikan $2a$ untuk memperoleh MFD dalam $\mu$m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat dengan $a=4{,}1\ \mu\text{m}$ dan $V=2{,}0$ memberi $w/a\approx 0{,}65+0{,}572+0{,}045=1{,}267$, sehingga $\text{MFD}=2(1{,}267)(4{,}1)\approx 10{,}4\ \mu\text{m}$ (lebih besar dari diameter inti $8{,}2\ \mu\text{m}$!) [S2]. Latihan: apa yang terjadi pada $w/a$ saat $V$ turun mendekati $1{,}2$? (jawaban: membengkak besar karena medan bocor jauh ke selubung).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Marcuse akurat dalam kisaran $\sim 1\%$ untuk $1{,}2<V<2{,}4$.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan rugi penyambungan (*splice*) serat di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan MFD tepat dengan diameter fisik inti $2a$.</p>
  </details>
  <details>
  <summary><h3>E. Birefringens dan Serat Pemelihara Polarisasi (PM Fiber)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ketidakbulatan mikroskopis inti menyebabkan dua polarisasi $LP_{01}$ merambat dengan laju berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang denyut (*beat length*) $L_B=\lambda/B$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Birefringens modal $B=|n_x-n_y|$; sumbu cepat dan lambat; serat tipe PANDA/Bow-tie.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_B=\frac{\lambda}{|n_x-n_y|}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin pendek $L_B$ (mis. $\sim 1$–$5$ mm), semakin kuat serat mempertahankan polarisasi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat PM dengan $|n_x-n_y|=5\times 10^{-4}$ pada $\lambda=1550$ nm memiliki $L_B=3{,}1$ mm [S1]. Latihan: berapa $L_B$ untuk serat komunikasi biasa dengan $B=10^{-6}$? (jawaban: $1{,}55$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Dispersi mode polarisasi (PMD) jaringan panjang dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke komponen optik peka polarisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap serat mode tunggal biasa mampu mempertahankan orientasi polarisasi linear tanpa berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Resonator Optik dan Kavitas Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkap cahaya melingkar (mikrocincin) dan Fabry–Pérot untuk pemfilteran spektral dan penguatan medan.</p>
  <details>
  <summary><h3>A. Rongga Fabry–Pérot dan Rentang Spektral Bebas (FSR)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi resonansi gelombang berdiri antara dua cermin sejajar berjarak $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{FSR}=c/(2 N_g L)$ dan lebar garis resonansi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Reflektivitas cermin $R$; finesse $\mathcal{F}=\pi\sqrt{R}/(1-R)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSR}_\nu=\frac{c}{2N_g L};\quad \Delta\nu_{\text{FWHM}}=\frac{\text{FSR}_\nu}{\mathcal{F}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung FSR dalam frekuensi (Hz) atau panjang gelombang $\Delta\lambda=\lambda^2/(2 N_g L)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: etalon silika ($N_g=1{,}46$) sepanjang $L=100\ \mu\text{m}$ memiliki $\text{FSR}_\nu=1{,}03$ THz ($\Delta\lambda\approx 8{,}2$ nm di 1550 nm); dengan $R=0{,}90$, $\mathcal{F}\approx 29{,}8$ dan $\Delta\nu\approx 34{,}5$ GHz [S1]. Latihan: berapa $\text{FSR}_\nu$ bila $L$ diperpanjang $2\times$? (jawaban: setengahnya, $514$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fisika resonator pasif; mekanisme penguatan laser berada di rumpun Laser.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar filter optik Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $N_g$ (menggunakan $n$ fase biasa) pada etalon dispersif.</p>
  </details>
  <details>
  <summary><h3>B. Resonator Mikrocincin (*Microring Resonator*)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat resonansi keliling $m\lambda=n_{\text{eff}}(2\pi R)$ dan fungsi transmisi *all-pass*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{FSR}$ mikrocincin silikon dari jari-jari $R$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien transmisi mandiri $r$; faktor redaman satu putaran $a$; kondisi *critical coupling* ($r=a$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSR}_\lambda=\frac{\lambda^2}{N_g(2\pi R)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi jari-jari $R$, $N_g$, dan $\lambda$ ke rumus FSR cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin silikon $R=10\ \mu\text{m}$ ($2\pi R=62{,}8\ \mu\text{m}$) dengan $N_g=4{,}2$ di 1550 nm memiliki $\text{FSR}_\lambda\approx 9{,}1$ nm [S1]. Latihan: apa yang terjadi pada transmisi di titik resonansi saat *critical coupling* ($r=a$)? (jawaban: daya keluaran jatuh ke nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidaksempurnaan kekasaran cincin memicu pembelahan mode ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Blok bangunan filter dan modulator chip Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $2L$ seperti Fabry–Pérot alih-alih keliling $2\pi R$ pada mikrocincin.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kualitas (Q) dan Waktu Hidup Foton</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ketajaman resonansi $Q=\lambda/\Delta\lambda$ dengan lama foton terperangkap $\tau_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\tau_p=Q/\omega_0$ dari lebar garis resonansi terukur [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Q intrinsik ($Q_i$) vs Q beban ($Q_L$): $1/Q_L=1/Q_i+1/Q_c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q=\frac{\nu_0}{\Delta\nu_{\text{FWHM}}}=\omega_0\tau_p$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah frekuensi resonansi $\nu_0$ ke rad/s lalu bagi $Q$ dengan $\omega_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resonator di 1550 nm ($\nu_0=193{,}4$ THz) dengan $Q=10^5$ memiliki lebar garis $\Delta\nu=1{,}93$ GHz ($\Delta\lambda=15{,}5$ pm) dan $\tau_p\approx 82$ ps [S1]. Latihan: berapa $\tau_p$ bila $Q$ dinaikkan $10\times$ menjadi $10^6$? (jawaban: $820$ ps).</p>
  <h4>Batas Cakupan</h4>
  <p>Q terlalu tinggi membatasi laju modulasi data karena waktu respons lambat.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada evaluasi modulator cincin Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $Q$ maksimum selalu terbaik untuk semua kecepatan modulasi.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Resonansi Secara Termal dan Elektro-Optik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran panjang gelombang resonansi akibat perubahan suhu $\Delta T$ melalui efek termo-optik $dn/dT$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai sensitivitas suhu mikrocincin silikon [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien termo-optik Si: $dn/dT\approx 1{,}86\times 10^{-4}$ K$^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{d\lambda}{dT}=\frac{\lambda}{N_g}\frac{dn_{\text{eff}}}{dT}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\lambda, N_g$, dan $dn/dT$ untuk memperoleh pergeseran pm/K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mikrocincin Si di 1550 nm ($N_g=4{,}2$) bergeser sekitar $d\lambda/dT\approx 69$ pm/K; kenaikan 10 K menggeser puncak $0{,}69$ nm [S1]. Latihan: mengapa resonator Si memerlukan pemanas mikro atau stabilisasi TEC? (jawaban: agar puncak tetap terkunci pada panjang gelombang sumber).</p>
  <h4>Batas Cakupan</h4>
  <p>SiN memiliki $dn/dT$ sekitar $5\times$ lebih kecil daripada Si.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan kestabilan perangkat fotonik Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pergeseran suhu ruang saat menguji cincin ber-$Q$ tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Efek Penundaan Grup dan Lambat Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara ringkas bahwa cahaya yang beresonansi di dalam cincin mengalami penundaan waktu efektif besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu tunda satu putaran dan jumlah putaran rata-rata [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan kerapatan energi internal sebanding dengan finesse $\mathcal{F}/\pi$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{putaran}}\approx\frac{\mathcal{F}}{\pi}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan finesse untuk memperkirakan faktor penguatan medan listrik dalam resonator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\mathcal{F}=300$, foton rata-rata berputar $\sim 95$ kali di dalam cincin sebelum keluar atau terserap [S1]. Latihan: berapa kali lipat energi tersimpan jika finesse digandakan? (jawaban: $2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Topik lanjut kristal fotonik hanya disebut sekilas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum komponen pasif Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira waktu tunda grup tinggi berarti energi melampaui kecepatan cahaya vakum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Komponen Fotonik Pasif: Pemisah, Kopler, dan Isolator</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas komponen pasif tanpa sumber daya listrik yang membagi, menggabung, dan melindungi jalur cahaya.</p>
  <details>
  <summary><h3>A. Pemisah Y (Y-Splitter) dan Rugi Cabang 3 dB</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembagian daya simetris 50:50 beserta rugi sisipan (*insertion loss*) tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung daya keluaran dalam dBm pada masing-masing lengan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi teoretis pembagian 1:2 = $10\log_{10}(2)\approx 3{,}01$ dB; rugi berlebih (*excess loss*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{keluar}}(\text{dBm})=P_{\text{masuk}}-3{,}01-\text{EL}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan rugi pembagian dengan rugi berlebih komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila daya masuk $+6{,}0$ dBm melalui pemisah 1:2 ber-EL $0{,}4$ dB, tiap lengan menerima $+2{,}59$ dBm [S1]. Latihan: berapa rugi pembagian teoretis untuk pemisah 1:8? (jawaban: $10\log_{10}(8)=9{,}03$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Panjang gelombang operasi terbatas pada rentang desain cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada interferometer Mach–Zehnder Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemisah 1:2 dapat menggabungkan dua mode identik tanpa rugi 3 dB bila tidak sefase.</p>
  </details>
  <details>
  <summary><h3>B. Kopler Arah (*Directional Coupler*) Berbasis Gelombang Evanesen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pertukaran daya periodik antara dua pandu gelombang identik yang ditempatkan berjarak sub-mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang kopling penuh $L_c=\pi/(2\kappa)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien kopling $\kappa$; panjang interaksi $L$; rasio *bar* vs *cross*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{bar}}=\cos^2(\kappa L);\quad P_{\text{cross}}=\sin^2(\kappa L)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur $L=L_c/2=\pi/(4\kappa)$ untuk memperoleh kopler 3 dB (50:50).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\kappa=0{,}05\ \mu\text{m}^{-1}$, transfer daya penuh terjadi pada $L_c=\pi/0{,}10\approx 31{,}4\ \mu\text{m}$, dan pembagian 50:50 pada $15{,}7\ \mu\text{m}$ [S1]. Latihan: apa yang terjadi jika $L=2L_c$? (jawaban: seluruh daya kembali ke lengan *bar*).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat peka terhadap variasi celah etsa dan panjang gelombang.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar interferensi kopler di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daya berpindah 100% tanpa bergantung pada jarak celah antar pandu gelombang.</p>
  </details>
  <details>
  <summary><h3>C. Kopler Interferensi Multi-Mode (MMI)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kopler kompak berbasis *self-imaging* yang jauh lebih toleran terhadap fabrikasi dan perubahan $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan lebar pita dan toleransi dimensi MMI vs *directional coupler* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang fokus bayangan ganda $L_{\text{MMI}}\approx 3L_\pi/8$ (untuk 2×2 3 dB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_\pi\approx\frac{4 n_{\text{eff}} W_e^2}{3\lambda_0}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang beat $L_\pi$ dari lebar efektif bagian MMI $W_e$ dan indeks $n_{\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MMI silikon ($n_{\text{eff}}=2{,}8$, $W_e=4\ \mu\text{m}$, $\lambda_0=1{,}55\ \mu\text{m}$) memiliki $L_\pi\approx 38{,}5\ \mu\text{m}$ dan kopler 3 dB sepanjang $\approx 14{,}4\ \mu\text{m}$ [S1]. Latihan: bila $W_e$ digandakan, berapa kali lipat $L_\\pi$? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada rugi sisipan kecil ($\sim 0{,}2$–$0{,}5$ dB).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif praktis Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang MMI berbanding lurus dengan lebar $W_e$ (seharusnya $W_e^2$).</p>
  </details>
  <details>
  <summary><h3>D. Isolator Optik dan Rotator Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana efek magneto-optik non-resiprokal memblokir pantulan balik cahaya agar tidak merusak sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut putar Faraday $\theta_F=V B L=45^\circ$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta Verdet $V$; dua polarisator bersudut $45^\circ$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta_F=V\,B\,L$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak polarisasi cahaya maju ($0^\circ\to 45^\circ$, lolos) vs cahaya balik ($45^\circ\to 90^\circ$, terblokir polarisator depan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahan ber-$V=100$ rad/(T·m) dalam medan $B=0{,}5$ T membutuhkan panjang $L=(\pi/4)/50\approx 1{,}57$ cm untuk rotasi $45^\circ$ [S1]. Latihan: mengapa efek Faraday bersifat non-resiprokal? (jawaban: arah putar hanya bergantung pada $\mathbf{B}$, bukan arah rambat cahaya).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi isolator bebas-magnet di chip masih menantang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kestabilan sumber fotonik Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pelat setengah-gelombang biasa dapat berfungsi sebagai isolator optik.</p>
  </details>
  <details>
  <summary><h3>E. Pengendali Polarisasi dan Pelat Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi pelat seperempat-gelombang (QWP) dan setengah-gelombang (HWP) berbasis bahan birefringens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ketebalan pelat $d=\lambda/(4\Delta n)$ untuk QWP [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Retardansi fasa $\Gamma=2\pi\Delta n\,d/\lambda$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d_{\text{QWP}}=\frac{\lambda}{4|n_e-n_o|};\quad d_{\text{HWP}}=\frac{\lambda}{2|n_e-n_o|}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan beda indeks $|n_e-n_o|$ untuk menghitung tebal minimum pelat orde nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kristal kuarsa ($|n_e-n_o|=0{,}009$) pada $\lambda=1550$ nm butuh ketebalan orde nol $d_{\text{QWP}}\approx 43{,}1\ \mu\text{m}$ [S1]. Latihan: berapa putaran sudut polarisasi linear bila melewati HWP bersumbu cepat $30^\circ$? (jawaban: berputar menjadi $60^\circ$, yaitu $2\theta$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sensitif terhadap perubahan panjang gelombang pada pelat orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke polarisasi serat PM Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelat setengah-gelombang memutar polarisasi sebesar $\theta$ alih-alih $2\theta$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Filter Spektral, Kisi Bragg Serat, dan Interferometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komponen pemilih panjang gelombang yang memisahkan atau menggabungkan kanal spektral dalam sistem fotonik.</p>
  <details>
  <summary><h3>A. Kisi Bragg Serat (FBG) dan Syarat Refleksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modulasi indeks bias periodik $\Lambda$ sepanjang inti serat yang memantulkan satu panjang gelombang tajam $\lambda_B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang Bragg $\lambda_B=2 n_{\text{eff}}\Lambda$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Periode kisi $\Lambda$; kekuatan modulasi $\delta n$; panjang kisi $L$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_B=2\,n_{\text{eff}}\,\Lambda$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung periode $\Lambda$ yang dibutuhkan untuk memantulkan panjang gelombang target $\lambda_B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\lambda_B=1550$ nm dan $n_{\text{eff}}=1{,}468$, periode kisi FBG adalah $\Lambda=1550/(2\times 1{,}468)\approx 527{,}9$ nm [S2]. Latihan: jika serat diregangkan sehingga $\Lambda$ naik 0,1%, berapa pergeseran $\lambda_B$? (jawaban: sekitar $+1{,}55$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi utama FBG sebagai sensor regangan dan suhu di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar cermin filter terintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 dalam syarat pantul Bragg $\lambda_B=2n_{\text{eff}}\Lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Interferometer Mach–Zehnder (MZI)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fungsi transfer daya MZI dari perbedaan panjang lintasan $\Delta L$ kedua lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan $\text{FSR}_\lambda=\lambda^2/(N_g\Delta L)$ dan posisi maksimum/minimum [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Beda fasa $\Delta\phi=2\pi n_{\text{eff}}\Delta L/\lambda$; rasio padam (*extinction ratio*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T(\lambda)=\cos^2\left(\frac{\pi n_{\text{eff}}\Delta L}{\lambda}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\Delta L$ untuk mencari jarak antar-puncak spektrum transmisi MZI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MZI silikon ($N_g=4{,}2$) dengan $\Delta L=100\ \mu\text{m}$ memiliki $\text{FSR}_\lambda=(1{,}55)^2/(4{,}2\times 100)\approx 5{,}72$ nm [S1]. Latihan: bila kedua lengan sama panjang ($\Delta L=0$), berapa pergeseran fasa yang diperlukan untuk memadamkan keluaran? (jawaban: $\pi$ rad).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan pembagi daya tepat 50:50 untuk rasio padam tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Arsitektur utama modulator elektro-optik Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan panjang lintasan sebesar $\lambda/2$ hanya menggeser daya sebagian kecil.</p>
  </details>
  <details>
  <summary><h3>C. Filter Film Tipis dan Kisi Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme pemisahan warna berbasis interferensi lapis banyak vs kisi difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut difraksi orde pertama dari persamaan kisi $d(\sin\theta_i+\sin\theta_m)=m\lambda$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jarak garis $d$; jumlah garis per mm; resolusi kromatik $R=mN$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d(\sin\theta_i+\sin\theta_m)=m\lambda$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi jarak celah $d$ dan sudut datang untuk mengetahui pemisahan sudut dua panjang gelombang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kisi 600 garis/mm ($d=1{,}667\ \mu\text{m}$) dengan datang normal ($\theta_i=0$) mendifraksikan $\lambda=1550$ nm orde $m=1$ di sudut $\theta_1=\arcsin(0{,}930)\approx 68{,}4^\circ$ [S1]. Latihan: apakah orde $m=2$ dapat keluar? (jawaban: tidak, karena $2\lambda/d=1{,}86>1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi daya difraksi diatur oleh bentuk *blazing* gigi kisi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode pemfilteran spektral.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kisi dengan jarak garis lebih besar selalu memisahkan warna lebih lebar.</p>
  </details>
  <details>
  <summary><h3>D. Multiplexer Pandu Gelombang Array (AWG)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan komponen planar yang membagi puluhan kanal panjang gelombang secara paralel di chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung urutan difraksi $m$ dari perbedaan panjang lengan $\Delta L$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Selisih panjang jalur $m\lambda_0=n_c\Delta L$; spasi kanal standar (50/100 GHz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta L=\frac{m\lambda_0}{n_{\text{eff}}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih orde kisi $m$ sesuai jarak antar-kanal yang diinginkan dan ukuran chip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\lambda_0=1{,}55\ \mu\text{m}$, $n_{\text{eff}}=2{,}4$, dan $m=30$, perbedaan panjang antar lengan tetangga adalah $\Delta L\approx 19{,}4\ \mu\text{m}$ [S2]. Latihan: mengapa AWG jauh lebih ringkas dibanding rantai MZI untuk 32 kanal? (jawaban: karena semua kanal dipisahkan serentak dalam satu zona fokus).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fisika dasar; desain jaringan WDM jarak jauh ada di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jajaran filter fotonik pasif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan AWG dengan sakelar optik aktif.</p>
  </details>
  <details>
  <summary><h3>E. Spesifikasi Utama Filter: Insertion Loss, Bandwidth, Crosstalk</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tiga metrik kunci pembacaan datasheet filter optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelayakan filter untuk memisahkan dua kanal yang berjarak $\Delta\lambda$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi sisipan (IL, dB), lebar pita 3 dB, dan isolasi kanal silang (*crosstalk*, dB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Crosstalk(dB)}=10\log_{10}\left(\frac{P_{\text{bocor}}}{P_{\text{utama}}}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa isolasi minimum (umumnya $<-20$ hingga $-30$ dB) pada jarak spasi kanal tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: isolasi $-30$ dB berarti daya bocor dari kanal tetangga hanya $0{,}1\%$ dari daya sinyal utama [S2]. Latihan: berapa persen daya tersisa jika *insertion loss* filter sebesar $1{,}5$ dB? (jawaban: $10^{-0{,}15}\approx 70{,}8\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar evaluasi komponen pasif.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam anggaran rugi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada nilai dB rugi atau isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kopling, Konektor, dan Rugi Sambungan Serat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana cahaya masuk ke serat optik dan sumber rugi mekanis saat dua ujung serat disambung.</p>
  <details>
  <summary><h3>A. Rugi Sambungan Akibat Pergeseran Lateral, Celah, dan Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sensitivitas keselarasan dua serat mode tunggal berprofil Gaussian $w$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rugi (dB) akibat pergeseran sumbu lateral $d$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran lateral $d$; celah longitudinal $s$; kemiringan sudut $\theta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Loss}_{\text{lat}}(\text{dB})\approx 4{,}34\left(\frac{d}{w}\right)^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi pergeseran $d$ dan jari-jari medan mode $w=\text{MFD}/2$ dalam satuan $\mu$m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $w=5{,}0\ \mu\text{m}$, pergeseran lateral $d=1{,}0\ \mu\text{m}$ menimbulkan rugi $4{,}34(0{,}2)^2\approx 0{,}17$ dB; jika $d=2{,}5\ \mu\text{m}$, rugi melonjak ke $1{,}09$ dB [S2]. Latihan: berapa pergeseran lateral yang menimbulkan rugi $0{,}5$ dB? (jawaban: $d\approx 1{,}7\ \mu\text{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk serat multimode, rugi bergantung pada perbandingan luas tumpang tindih lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung MFD Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran $1\ \mu\text{m}$ tidak berpengaruh pada sambungan serat mode tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Pantulan Fresnel di Ujung Serat dan Return Loss</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya yang memantul kembali dari ujung serat datar (kaca–udara).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan konektor APC (miring $8^\circ$) atas PC datar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pantulan Fresnel $R=[(n-1)/(n+1)]^2$; *return loss* $\text{RL}=-10\log_{10}R$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=1{,}46$: $R=\left(\frac{0{,}46}{2{,}46}\right)^2\approx 0{,}035\implies\text{RL}\approx 14{,}6$ dB [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai *return loss* konektor datar ($\sim 14{,}6$ dB) vs PC fisik ($\sim 40$ dB) vs APC ($\sim 60$ dB).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut miring $8^\circ$ pada ujung konektor APC membuat cahaya pantul memantul di luar sudut penerimaan mode sehingga tidak kembali ke inti [S2]. Latihan: mengapa pantulan balik $>-20$ dB berbahaya bagi sumber koheren? (jawaban: mengganggu kestabilan frekuensi dan memicu derau).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme pemolesan mekanis ferrule.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi fungsi isolator Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang konektor APC langsung ke soket PC datar sehingga ujung serat tergores dan merugi besar.</p>
  </details>
  <details>
  <summary><h3>C. Sambungan Fusi (*Fusion Splice*) vs Sambungan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi tipikal, ketahanan mekanis, dan kemudahan pemasangan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total rugi rantai serat akibat beberapa sambungan fusi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Fusi tipikal $0{,}02$–$0{,}05$ dB; konektor $0{,}2$–$0{,}5$ dB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Loss}_{\text{total}}=\alpha L+N_{\text{splice}}L_s+N_{\text{conn}}L_c$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan semua rugi dalam dB sepanjang jalur optik lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat 5 km ($\alpha=0{,}2$ dB/km) dengan 4 sambungan fusi (0,04 dB) dan 2 konektor (0,3 dB) memiliki rugi total $1{,}0+0{,}16+0{,}6=1{,}76$ dB [S2]. Latihan: berapa persen daya yang tiba di ujung? (jawaban: $10^{-0{,}176}\approx 66{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rugi ketidakcocokan dua jenis serat berbeda (mis. SMF ke EDF) lebih besar.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar anggaran daya laboratorium Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan nilai dB alih-alih menjumlahkannya.</p>
  </details>
  <details>
  <summary><h3>D. Kopling dari Sumber Cahaya (LED) ke Serat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi daya dari sumber difus Lambertian yang masuk ke kerucut penerimaan serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan efisiensi kopling $\eta\approx\text{NA}^2$ untuk LED permukaan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan étendue / kecerahan; perbedaan LED vs sumber terarah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{LED}}\approx\text{NA}^2$ (bila diameter LED $\le$ diameter inti) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan bukaan numerik serat untuk estimasi cepat daya LED yang masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LED yang ditempelkan pada serat multimode ber-$\text{NA}=0{,}20$ hanya memasukkan sekitar $\eta=0{,}20^2=0{,}04$ (4% atau $-14$ dB!) [S1]. Latihan: berapa persen daya yang masuk jika NA serat dinaikkan menjadi $0{,}50$? (jawaban: $25\%$, atau $-6$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan lensa mikro hanya membantu jika ukuran pemancar lebih kecil dari inti.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke sumber LED Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lensa tunggal bisa memasukkan 100% cahaya LED lebar ke dalam serat mode tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Rugi dengan OTDR Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep pantulan balik Rayleigh untuk melokalisasi patahan atau sambungan buruk sepanjang serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak lokasi patahan dari waktu tunda pantulan $d=v_g\Delta t/2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Indeks grup $N_g$; zona mati (*dead zone*); lompatan dB sambungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d=\frac{c\,\Delta t}{2N_g}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi waktu tunda pulang-pergi dengan 2, lalu kalikan kecepatan grup $c/N_g$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pantulan balik konektor muncul pada $\Delta t=10{,}0\ \mu\text{s}$ dalam serat $N_g=1{,}468$, jarak konektor adalah $d=3\times 10^8(10^{-5})/(2\times 1{,}468)\approx 1022$ m [S2]. Latihan: mengapa kemiringan garis lurus OTDR menunjukkan koefisien redaman $\alpha$? (jawaban: karena besar hamburan Rayleigh sebanding dengan daya lokal di titik tersebut).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya prinsip fisika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik karakterisasi serat.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi faktor 2 pada waktu pulang-pergi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Modulator Elektro-Optik dan Sakelar Fotonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana sinyal listrik berkecepatan tinggi mencetak informasi ke atas amplitudo atau fase gelombang cahaya.</p>
  <details>
  <summary><h3>A. Efek Pockels dan Modulator Fase</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan indeks bias linear terhadap medan listrik pada kristal non-sentrosimetris (seperti LiNbO$_3$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan setengah-gelombang $V_\pi$ untuk pergeseran fasa $\pi$ rad [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien elektro-optik $r$; jarak elektroda $d$; panjang interaksi $L$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\phi=\pi\frac{V}{V_\pi};\quad V_\pi=\frac{\lambda d}{n^3 r L}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin panjang $L$ dan sempit $d$, semakin kecil tegangan $V_\pi$ yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulator fase dengan $V_\pi=4{,}0$ V yang diberi tegangan $V=2{,}0$ V menghasilkan pergeseran fasa $\Delta\phi=\pi/2$ rad [S1]. Latihan: bila panjang elektroda $L$ digandakan, berapa $V_\pi$ baru? (jawaban: $2{,}0$ V).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek Kerr kuadratik ($\propto E^2$) hanya disentuh singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar modulator MZI Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan indeks bias di LiNbO$_3$ sebanding dengan $V^2$.</p>
  </details>
  <details>
  <summary><h3>B. Modulator Amplitudo Mach–Zehnder (MZM)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah modulasi fase menjadi modulasi intensitas melalui interferensi dua lengan MZI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kurva transfer $T(V)=\cos^2(\pi V/(2V_\pi))$ dan titik bias kuadratur [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Titik bias $V_B=V_\pi/2$ (linearitas maksimum); rasio padam (ER).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T(V)=\cos^2\left(\frac{\pi(V+V_B)}{2V_\pi}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik bias $V_B=V_\pi/2$ agar sinyal kecil berubah paling linear terhadap tegangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $V_\pi=5$ V, tegangan bias kuadratur adalah $2{,}5$ V;ayunan $\pm 2{,}5$ V mengubah transmisi dari 100% ke 0% [S1]. Latihan: berapa $T$ pada $V=V_\pi$ bila $V_B=0$? (jawaban: tepat nol / padam).</p>
  <h4>Batas Cakupan</h4>
  <p>Skema *push-pull* menekan pergeseran frekuensi (*chirp*).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 9.B dan Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan MZM di puncak $V_B=0$ untuk modulasi sinyal analog linear.</p>
  </details>
  <details>
  <summary><h3>C. Modulator Elektro-Absorpsi dan Pembawa Silikon</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan modulasi berbasis pergeseran serapan semikonduktor (EAM) dan injeksi/deplesi pembawa muatan pada chip silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan konsentrasi elektron bebas $\Delta N$ terhadap perubahan indeks silikon [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Efek plasma-dispersi Soref–Bennett; kecepatan GHz (deplesi) vs MHz (injeksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta n_{\text{Si}}(\text{di 1550 nm})\approx -8{,}8\times 10^{-22}\Delta N - 8{,}5\times 10^{-18}(\Delta P)^{0{,}8}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bahwa silikon tidak memiliki efek Pockels alami karena simetri kristal sentrosimetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perubahan pembawa $\Delta N=10^{17}\ \text{cm}^{-3}$ menghasilkan $\Delta n\approx -8{,}8\times 10^{-5}$ (cukup menggeser cincin ber-$Q$ tinggi!) [S1]. Latihan: mengapa modulator silikon sering memanfaatkan cincin resonator? (jawaban: karena $\Delta n$ kecil diperkuat oleh $Q$ tinggi sehingga perangkat ringkas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rangkaian pendorong RF (*driver*).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari koefisien Pockels linear di dalam kristal silikon murni.</p>
  </details>
  <details>
  <summary><h3>D. Lebar Pita Modulasi dan Batas Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas RC listrik dan ketidakcocokan kecepatan gelombang listrik–optik (*walk-off*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi cut-off listrik $f_{3\text{dB}}=1/(2\pi RC)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Elektroda gelombang berjalan (*traveling-wave*); pencocokan kecepatan $n_{\text{opt}}\approx n_{\text{RF}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{3\text{dB}}=\frac{1}{2\pi R C}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $f_{3\text{dB}}$ terhadap laju simbol sinyal yang akan dimodulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan beban $R=50\ \Omega$ dan kapasitansi parasit $C=100$ fF, batas RC adalah $f_{3\text{dB}}\approx 31{,}8$ GHz [S2]. Latihan: jika kapasitansi turun menjadi $50$ fF, berapa $f_{3\text{dB}}$ baru? (jawaban: $63{,}7$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya batas dasar; perancangan RF mendalam berada di bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan dengan kecepatan fotodetektor Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan modulator hanya dibatasi oleh waktu respons optik.</p>
  </details>
  <details>
  <summary><h3>E. Sakelar Optik 2×2 dan Perutean Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan fungsi sakelar termo-optik dan elektro-optik menggunakan struktur MZI atau mikrocincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan waktu sakelar termo-optik ($\sim\mu$s) vs elektro-optik ($\sim$ ns–ps) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan *bar* vs *cross*; konsumsi daya switching ($P_\pi$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya termo-optik tipikal silikon: $P_\pi\sim 10\text{–}30$ mW [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sakelar termo-optik untuk konfigurasi ulang lambat; pilih elektro-optik untuk paket cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jaringan *switch* MZI 2×2 memindahkan jalur antara port atas dan bawah dengan menggeser fasa 0 ke $\pi$ rad [S1]. Latihan: berapa daya total jika 8 sakelar termo-optik 20 mW aktif bersamaan? (jawaban: $160$ mW).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur *switch fabric* data center skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jajaran komponen aktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemanas termo-optik mampu bekerja pada laju GHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sumber LED dan Fotodetektor Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar pengubahan listrik ke cahaya (LED, tanpa fisika laser) dan cahaya ke arus listrik (fotodioda PIN/APD).</p>
  <details>
  <summary><h3>A. LED: Emisi Spontan dan Lebar Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rekombinasi elektron–hole spontan di sambungan $p$–$n$ semikonduktor ber-celah pita langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang puncak $\lambda_p\approx 1240/E_g$ dan lebar spektrum termal $\Delta\lambda$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Energi celah pita $E_g$ (eV); lebar spektrum $\Delta E\approx 1{,}8\,k_B T$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\lambda\approx\frac{1{,}8\,k_B T}{hc}\lambda^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus $\Delta\lambda$ untuk menilai dampak dispersi kromatik LED di Bab 2.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LED pada $\lambda=1300$ nm suhu ruang ($k_B T=0{,}0259$ eV) memiliki $\Delta\lambda\approx 0{,}0466(1{,}30)^2/1{,}24\approx 63{,}5$ nm [S1]. Latihan: hitung lebar spektrum LED biru $\lambda=450$ nm pada 300 K (jawaban: $\approx 7{,}6$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas fisika laser semikonduktor / LD (milik rumpun Laser dan Optika Kuantum).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kopling serat Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap LED memancarkan cahaya koheren berlebar garis sub-nanometer.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Kuantum dan Responsivitas Fotodioda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus foto $I_p$ yang dihasilkan oleh daya optik $P$ pada panjang gelombang $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung responsivitas $\mathcal{R}=\eta q/(hf)=\eta\lambda/(1{,}24)$ (A/W) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi kuantum eksternal $\eta$; arus foto $I_p=\mathcal{R}P$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathcal{R}=\frac{\eta q\lambda}{hc}\approx\eta\frac{\lambda(\mu\text{m})}{1{,}24}\ \text{A/W}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan daya optik (W) dengan $\mathcal{R}$ (A/W) untuk mendapatkan arus keluaran (A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fotodioda InGaAs di $\lambda=1{,}55\ \mu\text{m}$ dengan $\eta=0{,}80$ memiliki $\mathcal{R}=0{,}80(1{,}55/1{,}24)=1{,}00$ A/W; daya masuk $100\ \mu\text{W}$ menghasilkan $I_p=100\ \mu\text{A}$ [S1]. Latihan: berapa batas atas teoretis $\mathcal{R}$ di $\lambda=0{,}62\ \mu\text{m}$ ($\eta=1$)? (jawaban: $0{,}50$ A/W).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku selama energi foton $hf>E_g$ bahan penyerap.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar sensitivitas detektor Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira responsivitas selalu sama besar untuk semua panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>C. Fotodioda PIN vs Avalanche Photodiode (APD)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur lapisan intrinsik $i$ pada PIN dengan penguatan internal ionisasi tumbukan pada APD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus keluar APD $I=M\,\mathcal{R}\,P$ beserta faktor derau berlebih $F(M)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor penguatan $M$ (tipikal 10–100); tegangan bias mundur tinggi pada APD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_{\text{APD}}=M\,\mathcal{R}\,P$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan APD untuk sinyal amat lemah di mana derau penguat elektronik (*thermal noise*) mendominasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila PIN ($\mathcal{R}=0{,}9$ A/W) diganti APD ($M=20$) untuk daya $1\ \mu\text{W}$, arus naik dari $0{,}9\ \mu\text{A}$ menjadi $18\ \mu\text{A}$ [S2]. Latihan: mengapa menaikkan $M$ setinggi mungkin tidak selalu memperbaiki SNR? (jawaban: karena derau berlebih $F(M)$ ikut membesar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode Geiger / SPAD secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jajaran detektor fotonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penguatan APD bebas dari tambahan derau statistik.</p>
  </details>
  <details>
  <summary><h3>D. Derau Tembakan, Derau Termal, dan SNR Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menulis persamaan lengkap varians arus derau pada penerima fotodioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio sinyal-terhadap-derau $\text{SNR}=I_p^2/(\sigma_{\text{shot}}^2+\sigma_{\text{th}}^2)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Derau tembakan $2q(I_p+I_d)B$; derau termal $4k_B T B/R_L$; lebar pita $B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SNR}=\frac{I_p^2}{2q(I_p+I_d)B+\frac{4k_B T B}{R_L}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kedua suku penyebut untuk mengetahui apakah detektor dibatasi oleh derau termal atau derau tembakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $R_L=50\ \Omega, T=300$ K, $B=1$ GHz, $\sigma_{\text{th}}^2=3{,}31\times 10^{-10}\ \text{A}^2$; untuk $I_p=10\ \mu\text{A}$, $\sigma_{\text{shot}}^2=3{,}20\times 10^{-15}\ \text{A}^2$ (didominasi derau termal!) [S2]. Latihan: bila $B$ diperkecil $4\times$, berapa dB peningkatan SNR? (jawaban: $+6$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi penguat impedansi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.D dengan detektor nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan derau gelap ($I_d$) pada pengukuran sinyal amat lemah.</p>
  </details>
  <details>
  <summary><h3>E. Waktu Respons dan Lebar Pita Fotodetektor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu transit pembawa muatan dan batas konstanta RC sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kecepatan maksimum fotodioda $f_{3\text{dB}}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Waktu transit $\tau_{\text{tr}}=d_i/v_{\text{sat}}$; kapasitansi deplesi $C_j$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\text{total}}^{-2}\approx f_{\text{tr}}^{-2}+f_{\text{RC}}^{-2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat lapisan intrinsik $i$ cukup tebal untuk menekan $C_j$, namun cukup tipis agar $\tau_{\text{tr}}$ tidak membatasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $v_{\\text{sat}}=10^5$ m/s dan tebal $d_i=2\ \mu\text{m}$, waktu transit adalah $\tau_{\text{tr}}=20$ ps ($f_{\text{tr}}\approx 22$ GHz) [S1]. Latihan: apa yang terjadi pada efisiensi kuantum $\eta$ jika $d_i$ dibuat terlalu tipis? (jawaban: menurun karena banyak foton lolos tanpa terserap).</p>
  <h4>Batas Cakupan</h4>
  <p>Trade-off klasik efisiensi vs kecepatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menipiskan lapisan intrinsik selalu mempercepat detektor (padahal menaikkan $C_j$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sensor Fotonik dan Aplikasi Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bagaimana sifat kepekaan mode, interferensi, dan kisi Bragg dimanfaatkan sebagai sensor suhu, regangan, dan indeks bias.</p>
  <details>
  <summary><h3>A. Sensor Regangan dan Suhu Berbasis FBG</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran $\Delta\lambda_B$ terhadap regangan mekanik $\varepsilon$ dan perubahan suhu $\Delta T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan sensitivitas FBG di pita 1550 nm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas regangan $\sim 1{,}2$ pm/$\mu\varepsilon$; sensitivitas suhu $\sim 10$ pm/K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\Delta\lambda_B}{\lambda_B}=(1-p_e)\varepsilon+(\alpha_\Lambda+\xi)\Delta T$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan regangan ($\mu\varepsilon$) atau suhu (K) dengan koefisien sensitivitas praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: regangan $500\ \mu\\varepsilon$ pada FBG 1550 nm menggeser puncak sebesar $\Delta\lambda_B\approx 0{,}60$ nm [S2]. Latihan: berapa kenaikan suhu yang memberikan pergeseran sama besar? (jawaban: $\approx 60$ K).</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu FBG referensi tak terregang untuk memisahkan efek suhu dan regangan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan interferensi silang suhu saat mengukur regangan lambat.</p>
  </details>
  <details>
  <summary><h3>B. Biosensor Gelombang Evanesen pada Mikrocincin</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pergeseran resonansi cincin akibat perubahan indeks bias cairan di atas permukaan pandu gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sensitivitas $S=d\lambda/dn_{\text{clad}}$ dan batas deteksi (LOD) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Resonansi bergeser ke panjang gelombang lebih besar saat $n_{\text{clad}}$ naik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{LOD}=\frac{\Delta\lambda_{\min}}{S}\quad (\text{RIU})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi resolusi spektral terukur terkecil dengan sensitivitas sensor $S$ (nm/RIU).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mikrocincin dengan $S=200$ nm/RIU dan resolusi pembacaan $\Delta\lambda_{\min}=1$ pm mampu mendeteksi perubahan $\text{LOD}=5\times 10^{-6}$ RIU [S1]. Latihan: bila $S$ dinaikkan $2\times$, berapa LOD baru? (jawaban: $2{,}5\times 10^{-6}$ RIU).</p>
  <h4>Batas Cakupan</h4>
  <p>Stabilitas suhu cairan sangat memengaruhi akurasi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4.E dan Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pergeseran termo-optik air ($dn/dT\approx -10^{-4}$ K$^{-1}$).</p>
  </details>
  <details>
  <summary><h3>C. Giroskop Serat Optik dan Efek Sagnac</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan beda fasa $\Delta\phi_S$ antara dua gelombang berlawanan arah dalam kumparan serat berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sensitivitas rotasi dari luas $A$ dan jumlah lilitan $N$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fasa Sagnac sebanding dengan laju sudut $\Omega$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\phi_S=\frac{8\pi N A}{\lambda c}\Omega$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi total luas $NA$, panjang gelombang $\lambda$, dan laju putar $\Omega$ (rad/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kumparan $N=1000$ lilitan, $A=0{,}01\ \text{m}^2$, dan $\lambda=1550$ nm menghasilkan $\Delta\phi_S\approx 0{,}54$ rad per rad/s [S1]. Latihan: jika jari-jari kumparan digandakan (jumlah lilitan tetap), berapa kali lipat sensitivitasnya? (jawaban: $4\times$, karena $A\propto R^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Derau suhu dan getaran mekanik dikompensasi memakai lilitan simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan interferensi koheren serat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efek Sagnac bergantung pada indeks bias inti serat (sebenarnya tidak pada orde satu).</p>
  </details>
  <details>
  <summary><h3>D. Sensor Arus Optik Berbasis Efek Faraday</h3></summary>
  <p><strong>Catatan:</strong> Mengukur arus besar pada jaringan tegangan tinggi tanpa isolasi listrik berisiko menggunakan serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum Ampère tertutup $\theta_F=V\mu_0 N I$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta Verdet silika ($V\approx 0{,}7$ rad/(T·m) di 1550 nm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta_F=V\mu_0 N I$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lilitan banyak ($N$) untuk memperbesar sudut putar yang mudah diukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus $I=1000$ A melalui $N=10$ lilitan serat silika menghasilkan $\theta_F=0{,}7(4\pi\times 10^{-7})(10^4)\approx 8{,}8$ mrad ($0{,}50^\circ$) [S1]. Latihan: berapa lilitan agar sudut menjadi $1{,}0^\circ$? (jawaban: $20$ lilitan).</p>
  <h4>Batas Cakupan</h4>
  <p>Sensitif terhadap birefringens tekanan mekanis pada serat biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka konstanta Verdet silika sebesar kristal isolator komersial.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sensor Fotonik vs Sensor Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan kekebalan interferensi elektromagnetik (EMI), keamanan area mudah terbakar, dan bobot ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknologi sensor yang tepat untuk lingkungan industri ekstrem [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan: bebas percikan listrik, tahan korosi, dapat dimultipleks sepanjang satu serat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: kekebalan EMI, jarak baca, dan biaya interogator [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kebutuhan jarak dan biaya unit pembaca sebelum memilih FBG dibanding termokopel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di dalam trafo tegangan tinggi atau tangki bahan bakar, sensor FBG aman karena tidak mengalirkan arus listrik. Latihan: kekurangan utama sistem FBG dibanding sensor termokopel tunggal? (jawaban: biaya interogator spektral awal yang lebih tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan perbandingan aplikatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor fotonik tanpa memperhitungkan titik lenturan kabel serat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Anggaran Daya dan Desain Tautan Fotonik Pendek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun contoh perhitungan anggaran daya (*power budget*) menyeluruh untuk tautan optik lokal di dalam laboratorium atau gedung (bukan antar kota).</p>
  <details>
  <summary><h3>A. Struktur Anggaran Daya Sumber-ke-Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh rugi (serat, konektor, filter, pemisah) dari daya keluaran sumber hingga sensitivitas penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung margin daya sisa $M=P_{\text{tx}}-\text{Loss}_{\text{total}}-S_{\text{rx}}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Daya pancar $P_{\text{tx}}$ (dBm); sensitivitas penerima $S_{\text{rx}}$ (dBm); margin aman ($\ge 3$ dB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$M(\text{dB})=P_{\text{tx}}-S_{\text{rx}}-\sum\text{Loss}_i$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi seluruh daya ke dBm agar penjumlahan dan pengurangan mudah diperiksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $P_{\text{tx}}=0$ dBm, $S_{\text{rx}}=-20$ dBm, dan rugi total jalur $=12$ dB, maka margin daya aman adalah $M=8$ dB [S2]. Latihan: apakah tautan tetap layak jika ada tambahan pemisah 1:4 ($6$ dB) dan rugi ekstra $3$ dB? (jawaban: tidak, margin menjadi $-1$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tautan pendek lokal tanpa penguat optik jarak jauh (Buku 23).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 8–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur daya linear (mW) dan dBm dalam satu persamaan penjumlahan.</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Waktu Naik (*Rise-Time Budget*)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kecepatan keseluruhan tautan tidak dibatasi oleh sumber, dispersi serat, atau detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total waktu naik $t_{\text{sys}}=\sqrt{\sum t_i^2}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis: $t_{\text{sys}}\le 0{,}70/B$ untuk sinyal digital NRZ pada laju bit $B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{sys}}=\sqrt{t_{\text{tx}}^2+t_{\text{fib}}^2+t_{\text{rx}}^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $t_{\text{sys}}$ dengan $0{,}70/B$ untuk memeriksa apakah laju data $B$ tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk laju $B=1$ Gbps (batas $700$ ps), bila $t_{\text{tx}}=300$ ps, $t_{\text{fib}}=200$ ps, dan $t_{\text{rx}}=400$ ps, maka $t_{\text{sys}}=\sqrt{9+4+16}\times 100\approx 539$ ps $<700$ ps (lulus!) [S2]. Latihan: jika $t_{\\text{fib}}$ naik menjadi $600$ ps, apakah masih lulus? (jawaban: $t_{\\text{sys}}\approx 781$ ps $>700$ ps, gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hampiran tingkat sistem dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap anggaran daya Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan waktu naik secara linear alih-alih akar jumlah kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Tautan Chip-ke-Chip Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran rugi sistem fotonik silikon: sumber $\to$ *grating coupler* $\to$ modulator $\to$ *grating coupler* $\to$ fotodioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total daya tiba pada fotodioda [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi *grating coupler* $\sim 3$ dB/faset; modulator $\sim 3$ dB; pandu gelombang $2$ dB/cm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Loss}=2L_{\text{GC}}+L_{\text{mod}}+\alpha L_{\text{wg}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rugi setiap blok secara berurutan dari kiri ke kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $P_{\text{tx}}=+5$ dBm, 2 GC ($6$ dB), MZM ($3{,}5$ dB), dan pandu 0,5 cm ($1$ dB), daya tiba adalah $5-10{,}5=-5{,}5$ dBm ($\approx 282\ \mu\text{W}$) [S1]. Latihan: berapa arus foto jika $\mathcal{R}=0{,}9$ A/W? (jawaban: $\approx 254\ \mu\text{A}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa penekanan derau amplifikasi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi penuh Bab 5, 11, dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan rugi kedua antarmuka kopling masuk dan keluar chip.</p>
  </details>
  <details>
  <summary><h3>D. Efek Sinyal Bocor dan Crosstalk Lintas Jalur</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh kebocoran daya dari jalur tetangga pada SNR keseluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan kualitas sinyal akibat *crosstalk* $-20$ dB vs $-30$ dB [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Daya interferensi $P_x=10^{XT/10}P_s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Penalti kasar(dB)}\approx -10\log_{10}(1-2\sqrt{\epsilon})$ ($\epsilon=P_x/P_s$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan penalti daya pada isolasi $-20$ dB ($\epsilon=0{,}01$) vs $-30$ dB ($\epsilon=0{,}001$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada isolasi $-20$ dB ($\sqrt{\epsilon}=0{,}1$), penalti interferensi koheren terburuk bisa mencapai $\approx 0{,}97$ dB; pada $-30$ dB turun menjadi $\approx 0{,}28$ dB [S2]. Latihan: berapa persen rasio daya $\epsilon$ untuk isolasi $-15$ dB? (jawaban: $\approx 3{,}16\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bergantung apakah dua sinyal koheren atau tak koheren.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua jalur berbeda di satu chip tidak pernah saling memengaruhi.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Serat Optik dan Penanganan Serpihan Kaca</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar K3 pemotongan serat optik dan bahaya berkas IR tak terlihat pada ujung konektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur aman inspeksi konektor serat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan pernah menatap ujung serat aktif; buang potongan serat di wadah khusus; gunakan mikroskop digital.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas mata: daya $\sim 1$–$10$ mW di 1550 nm dari serat ber-NA kecil tetap berisiko tinggi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu matikan sumber atau pastikan status jalur dengan *power meter* sebelum memeriksa ujung konektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan kaca silika 125 $\mu$m sangat tajam dan hampir tak terlihat sehingga wajib dibuang di wadah limbah tajam khusus. Latihan: mengapa kamera digital/mikroskop video lebih aman daripada lup optik biasa untuk memeriksa ujung serat? (jawaban: tidak meneruskan radiasi laser langsung ke retina mata).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan edukatif dasar; patuhi standar keselamatan laser resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cahaya 1550 nm tidak berbahaya karena tidak terlihat oleh mata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Konseptual dan Studi Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan hitungan dan miskonsepsi paling umum dalam dasar fotonika dan serat optik.</p>
  <details>
  <summary><h3>A. Mencampur Kecepatan Fasa dengan Kecepatan Grup</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan menghitung waktu tempuh pulsa dari indeks bias fase $n$ alih-alih indeks grup $N_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih waktu tempuh 10 km akibat beda $n$ dan $N_g$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Beda $\Delta t=L(N_g-n)/c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta t=\frac{L(N_g-n)}{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $N_g$ untuk pulsa, waktu tunda, OTDR, dan FSR resonator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada serat 10 km ($n=1{,}444, N_g=1{,}462$), selisih waktu mencapai $\Delta t=10^4(0{,}018)/(3\times 10^8)=0{,}60\ \mu\text{s}$ (600 ns!) [S1]. Latihan: berapa selisih kesalahan bila dipakai pada silikon ($n=3{,}48, N_g=4{,}2$) sepanjang 1 cm? (jawaban: $\approx 24$ ps).</p>
  <h4>Batas Cakupan</h4>
  <p>Signifikan pada sistem sinkronisasi presisi tinggi dan desain mikrocincin.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 2.B dan Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $n_{\text{eff}}$ alih-alih $N_g$ dalam rumus FSR.</p>
  </details>
  <details>
  <summary><h3>B. Memakai Batas Cut-off Slab pada Serat Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan geometri 1D ($V<1{,}57$) vs 2D silinder ($V<2{,}405$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah serat benar-benar mode tunggal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Slab simetris: $\pi/2=1{,}571$; serat silinder: $2{,}405$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Serat mode tunggal $\iff V<2{,}405$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah struktur berupa lapisan planar (1D) atau inti bundar (2D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: serat dengan $V=2{,}0$ masih berstatus mode tunggal di silinder, namun jika dianggap slab ia sudah multimode [S2]. Latihan: jika jari-jari serat digandakan, bagaimana $V$ berubah? (jawaban: ikut menjadi $2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi geometris dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 4.D dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jari-jari $a$ dan diameter $2a$ di rumus $V=\frac{2\pi a}{\lambda}\text{NA}$.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Konversi dB, dBm, dan Persen Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi salah hitung penjumlahan dBm + dBm (yang seharusnya melalui mW) dan rasio daya linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penjumlahan dua sinyal sama besar $0$ dBm + $0$ dBm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>$0$ dBm = $1$ mW; penjumlahan $1+1=2$ mW $=+3$ dBm (bukan $0$ dBm!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{tot}}=10\log_{10}(10^{P_1/10}+10^{P_2/10})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: dBm hanya boleh ditambah/dikurangi dengan dB (penguatan/rugi), tidak dengan dBm lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua sinyal masing-masing $+10$ dBm (10 mW) yang digabung menghasilkan $20$ mW $=+13{,}0$ dBm, bukan $+20$ dBm [S2]. Latihan: berapa dB rugi bila daya turun dari $5$ mW menjadi $0{,}5$ mW? (jawaban: $-10$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk sinyal koheren yang berinterferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua nilai dBm secara langsung.</p>
  </details>
  <details>
  <summary><h3>D. Salah Menganggap MFD = Diameter Inti Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak menggunakan $2a$ alih-alih MFD saat menghitung rugi sambungan atau intensitas puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rugi sambungan lateral menggunakan $a$ vs $w=\text{MFD}/2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Marcuse memberi $w>a$ untuk $V<2{,}4$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio salah estimasi rugi: $(w/a)^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa MFD di datasheet serat sebelum mengestimasi intensitas atau rugi sambung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $a=4{,}1\ \mu\text{m}$ dan $w=5{,}2\ \mu\text{m}$, penggunaan $a$ melebih-lebihkan rugi lateral sebesar $(5{,}2/4{,}1)^2\approx 1{,}61\times$ [S2]. Latihan: apakah daya puncak laser dalam serat lebih tinggi atau lebih rendah saat dihitung dengan MFD aktual? (jawaban: lebih rendah karena luas efektif lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk serat kontras tinggi, MFD mendekati ukuran inti.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 6.D dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung intensitas puncak hanya dari luas geometris $\pi a^2$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kegagalan Sistem Fotonik Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memberikan 5 langkah diagnostik cepat saat daya keluaran di ujung tautan optik hilang atau anjlok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan cek: (1) sumber & polarisasi, (2) kebersihan konektor, (3) jari-jari tekukan serat, (4) panjang gelombang vs cut-off, (5) anggaran daya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Checklist diagnostik 5 langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dengan *power meter* secara bertahap dari sumber menuju detektor [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan segmen per segmen tanpa menebak seluruh jalur sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konektor yang hanya berdebu dapat memicu rugi $>5$ dB dan pantulan balik besar. Latihan: mengapa tekukan tajam serat 1550 nm sering tidak memengaruhi sinyal 1310 nm seberat itu? (jawaban: karena pada 1310 nm mode lebih terkurung rapat di inti, nilai $V$ lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist umum laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju latihan terpadu Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalahkan kerusakan detektor sebelum memeriksa kebersihan ujung konektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima paket latihan perhitungan terstruktur beserta kunci jawaban eksplisit yang merangkum seluruh topik utama Buku 18.</p>
  <details>
  <summary><h3>A. Latihan 1: Foton, Fluks, dan Batas Derau Tembakan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi foton, fluks, dan SNR Poisson untuk berkas 1550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pulsa $P=10\ \mu\text{W}$ selama $T=1$ ns pada $\lambda=1550$ nm [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Energi foton $E=1{,}282\times 10^{-19}$ J.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N=\frac{PT}{E}$; $\text{SNR}=\sqrt{N}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi pulsa $PT$, bagi dengan $E$, lalu tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $PT=10^{-14}$ J, jumlah foton $N\approx 7{,}80\times 10^4$, dan $\text{SNR}\approx 279$ [S1]. Latihan: berapa daya rata-rata untuk mendapat 100 foton per pulsa 1 ns pada 1550 nm? (jawaban: $\approx 12{,}8$ nW).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi efisiensi deteksi 100%.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konversi nanometer ke meter saat menghitung $hc/\lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Serat Mode Tunggal, V, dan MFD</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\text{NA}$, parameter $V$, panjang gelombang cut-off, dan MFD serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis serat dengan $n_1=1{,}462$, $n_2=1{,}456$, dan $a=4{,}2\ \mu\text{m}$ pada $\lambda=1550$ nm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan rumus NA, $V$, dan Marcuse.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NA}=\sqrt{n_1^2-n_2^2}$; $V=\frac{2\pi a}{\lambda}\text{NA}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{NA}$, $V$, $\lambda_c$, lalu $w/a$ dan MFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\text{NA}=0{,}132$, $V=2{,}25<2{,}405$ (mode tunggal), $\lambda_c=1450$ nm, $w/a\approx 1{,}15$, sehingga $\text{MFD}\approx 9{,}68\ \mu\text{m}$ [S2]. Latihan: berapa rugi sambung lateral jika meleset $1{,}0\ \mu\text{m}$? (jawaban: $4{,}34(1/4{,}84)^2\approx 0{,}19$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Serat langkah-indeks ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3, 6, dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $2$ saat mengubah $w$ menjadi MFD.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Mikrocincin Resonator dan Pergeseran Termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung FSR, lebar garis, waktu hidup foton, dan pergeseran suhu cincin silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi cincin $R=15\ \mu\text{m}$, $N_g=4{,}2$, $Q=5\times 10^4$ di $\lambda=1550$ nm [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $dn/dT=1{,}86\times 10^{-4}$ K$^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSR}_\lambda=\frac{\lambda^2}{N_g(2\pi R)}$; $\Delta\lambda=\frac{\lambda}{Q}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berturut-turut FSR, $\Delta\lambda$, $\tau_p$, dan $d\lambda/dT$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\text{FSR}_\lambda\approx 6{,}07$ nm; $\Delta\lambda=31$ pm; $\tau_p\approx 41$ ps; $d\lambda/dT\approx 69$ pm/K [S1]. Latihan: berapa kenaikan suhu untuk menggeser resonansi selebar 1 FWHM ($31$ pm)? (jawaban: hanya $\approx 0{,}45$ K!).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan dispersi kelengkungan kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resonansi ber-$Q$ tinggi stabil terhadap perubahan suhu beberapa derajat.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Dispersi Kromatik dan Anggaran Waktu Naik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelebaran pulsa LED vs laser serta mengecek batas laju bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi serat $L=3$ km dengan $D=17$ ps/(nm·km) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sumber A: $\Delta\lambda=20$ nm; Sumber B: $\Delta\lambda=0{,}5$ nm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\tau=|D|\,L\,\Delta\lambda$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta\tau$ kedua sumber dan bandingkan laju NRZ maksimum ($0{,}70/\Delta\tau$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: Sumber A melebar $\Delta\tau=1020$ ps (laju $\le 0{,}69$ Gbps); Sumber B hanya $25{,}5$ ps (laju $\le 27{,}5$ Gbps) [S2]. Latihan: berapa rasio peningkatan kecepatan dari Sumber A ke B? (jawaban: $40\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mempertimbangkan batas dispersi serat.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2 dan Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengalikan panjang $L$ dalam satuan km.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Anggaran Daya dan Arus Fotodetektor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya terima, margin, dan arus keluaran fotodioda pada tautan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Tautan $P_{\text{tx}}=+3$ dBm, 4 konektor (0,3 dB), 1 pemisah 1:2 (3,2 dB), serat 2 km (0,2 dB/km), sensitivitas $-18$ dBm [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Responsivitas fotodioda $\mathcal{R}=0{,}95$ A/W.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{rx}}=P_{\text{tx}}-\text{Loss}_{\text{total}}$; $I_p=\mathcal{R}P_{\text{rx}}(\text{W})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh rugi, hitung $P_{\text{rx}}$ dalam dBm, ubah ke mW, lalu kalikan $\mathcal{R}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: rugi total $=1{,}2+3{,}2+0{,}4=4{,}8$ dB; $P_{\text{rx}}=-1{,}8$ dBm ($\approx 0{,}661$ mW); margin $=16{,}2$ dB; $I_p=0{,}628$ mA [S2]. Latihan: berapa tambahan rugi maksimum yang masih menyisakan margin 3 dB? (jawaban: $13{,}2$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Jalur lokal bebas efek non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8, 10, 12, dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi $-1{,}8$ dBm ke mW dengan keliru memakai faktor $20$ alih-alih $10$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Rangkuman Rumus Kunci dan Glosarium Istilah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun seluruh persamaan inti dasar fotonika serta glosarium resmi Bahasa Indonesia–Inggris.</p>
  <details>
  <summary><h3>A. Lembar Rumus Ringkas Dasar Fotonika</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sepuluh persamaan paling sering dipakai dari Bab 1 hingga Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan rumus foton, dispersi, pandu gelombang, resonator, dan detektor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>$E=hf$, $N_g$, $D$, $\text{NA}$, $V$, MFD, FSR, $Q$, $\mathcal{R}$, SNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V=\frac{2\pi a}{\lambda}\text{NA}$; $\text{FSR}=\frac{\lambda^2}{N_g L_{\text{rt}}}$; $\mathcal{R}=\frac{\eta\lambda(\mu\text{m})}{1{,}24}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar ini sebagai referensi cepat saat mengerjakan tugas atau perancangan awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek cepat MFD untuk $V=2{,}0$ selalu berada di sekitar $1{,}27\\times 2a$ [S1]. Latihan: berapa nilai batas mode tunggal untuk serat silinder? (jawaban: $V<2{,}405$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti penurunan rinci di bab isi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai indeks fase $n$ di tempat indeks grup $N_g$.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah baku untuk konsistensi naskah buku penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan *group velocity*, *mode field diameter*, *evanescent wave*, *responsivity*, dan *extinction ratio* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan grup, diameter medan mode, gelombang evanesen, responsivitas, rasio padam, bukaan numerik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: istilah baku — <em>istilah Inggris</em> — simbol/satuan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan glosarium sebagai acuan tunggal penulisan istilah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>insertion loss</em> dipadankan dengan rugi sisipan (dB). Latihan: apa padanan Inggris untuk kecepatan grup? (jawaban: <em>group velocity</em>, $v_g$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seluruh bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan *extinction ratio* tanpa konteks rasio daya maksimum terhadap minimum.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 tolok ukur penguasaan sebelum melangkah ke buku fotonika lanjutan (`Buku 19–23`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek kemampuan menghitung $V$, MFD, FSR, $\Delta\tau$, dan anggaran daya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 soal latihan Bab 16 tepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor = jumlah latihan Bab 16 benar (0–5) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi bab terkait bila masih muncul kesalahan konversi dBm/mW atau $n$/$N_g$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila keliru di perhitungan $V$ slab vs serat, baca kembali Bab 4.D dan 6.B. Latihan: konsep mana yang wajib dikuasai sebelum masuk komunikasi jarak jauh Buku 23? (jawaban: dispersi kromatik $D$ dan anggaran daya dBm).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri non-formal.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke sistem DWDM tanpa mantap pada perhitungan dB/dBm.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi Cepat Panjang Gelombang dan Indeks Bias</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai khas indeks bias dan parameter rugi di 850 nm, 1310 nm, dan 1550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik silika, silikon, dan SiN di pita utama fotonika [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Silika ($n\approx 1{,}444$ di 1550 nm, $\alpha\approx 0{,}2$ dB/km); Si ($n\approx 3{,}48$); SiN ($n\approx 2{,}0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela utama: 850 nm (MMF pendek), 1310 nm ($D\approx 0$), 1550 nm ($\alpha_{\min}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk menaksir angka awal cepat pada soal rekayasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di 1310 nm, silika standar memiliki dispersi mendekati nol meski redamannya sedikit lebih tinggi ($0{,}35$ dB/km) dibanding 1550 nm [S2]. Latihan: pita mana yang dipilih untuk rugi minimum? (jawaban: 1550 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai representatif untuk bahan murni standar.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 1, 2, dan 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai indeks bias tetap sama dari 400 nm hingga 2000 nm.</p>
  </details>
  <details>
  <summary><h3>E. Tiga Mini-Proyek Perhitungan Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyarankan tiga latihan proyek terapan menggunakan persamaan Bab 1–14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang profil serat mode tunggal, filter mikrocincin, atau anggaran tautan kampus [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Proyek 1: kurva $V(\lambda)$ dan MFD; Proyek 2: desain FSR cincin Si; Proyek 3: anggaran daya & waktu naik 1 Gbps.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target luaran: ringkasan desain 2 halaman dengan verifikasi margin [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu mini-proyek sesuai bidang minat (serat, chip terpadu, atau instrumentasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Proyek 2, tentukan jari-jari cincin $R$ untuk memperoleh $\\text{FSR}=100$ GHz di pita C (hasil sekitar $R\approx 114\ \mu\text{m}$ untuk $N_g=4{,}2$). Latihan: metrik apa yang harus selalu diverifikasi pada Proyek 3? (jawaban: margin daya $\ge 3$ dB dan $t_{\\text{sys}}\le 0{,}7/B$).</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek edukatif berbasis perhitungan analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan praktis pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang cincin tanpa memeriksa pergeseran suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Estafet ke Buku 19–23, dan Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum alur Buku 18 sebagai pintu masuk rumpun Fotonika dan Serat Optik serta menegaskan batas dengan buku lanjutan.</p>
  <details>
  <summary><h3>A. Peta Sintesis Dasar Fotonika</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lima pilar Buku 18: foton, dispersi, pandu gelombang, komponen pasif/aktif, dan anggaran tautan pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan alur logika dari sifat mikroskopik foton hingga sistem fotonik sederhana [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Foton $\to$ dispersi $\to$ mode pandu $\to$ resonator &amp; kopler $\to$ modulator &amp; detektor $\to$ sistem pendek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta alur keseluruhan Buku 18 [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta ini untuk meninjau keterhubungan antar-bab sebelum membaca buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemahaman gelombang evanesen Bab 3.C dipakai langsung pada kopler arah Bab 8.B dan biosensor Bab 13.B. Latihan: bab mana yang menjadi fondasi perhitungan pelebaran pulsa Bab 14.B? (jawaban: Bab 2.D tentang dispersi kromatik).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan tingkat buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup isi utama Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari komponen aktif tanpa memahami mode dan indeks grup.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku Lanjutan Rumpun Fotonika dan Serat Optik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan Buku 18 menuju buku lanjutan di rumpun yang sama (termasuk komunikasi jarak jauh `Buku 23`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fokus dasar komponen (Buku 18) vs sistem telekomunikasi jarak jauh (`Buku 23`) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 23: WDM, penguat optik EDFA, kompensasi dispersi, dan tautan antar kota.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet rumpun: Buku 18 (Dasar Fotonika) $\to$ Buku 19–22 $\to$ Buku 23 (Komunikasi Jarak Jauh) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk Buku 23 untuk rekayasa link $>50$ km dan anggaran derau OSNR berantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran daya 2 km di Bab 14.A cukup tanpa penguat optik, sedangkan tautan 500 km di Buku 23 memerlukan rantai penguat EDFA. Latihan: apakah desain *dispersion-compensating fiber* antar kota dibahas di Buku 18? (jawaban: tidak, milik Buku 23).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan antarbuku dalam rumpun.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah duplikasi dengan Buku 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang pembahasan panjang dasar $V$ dan NA di setiap buku komunikasi lanjut.</p>
  </details>
  <details>
  <summary><h3>C. Batas dengan Rumpun Laser dan Optika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan tegas mengapa Buku 18 membahas LED tetapi menyerahkan laser ke rumpun Laser dan Optika Kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi topik yang sengaja dialihkan ke rumpun Laser [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumpun Laser: inversi populasi, emisi terstimulasi, stabilisasi frekuensi, *mode-locking*, dan optika kuantum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas rumpun: pasif/LED/detektor di Buku 18; sumber koheren/laser di rumpun Laser [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk rumpun Laser ketika membutuhkan teori ambang arus dan lebar garis laser semikonduktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan responsivitas fotodioda InGaAs masuk Buku 18, sedangkan perhitungan daya ambang laser DFB masuk rumpun Laser [S1]. Latihan: apakah efek *squeezed light* dibahas di Buku 18? (jawaban: tidak, milik Optika Kuantum).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghormati pembagian cabang 03. FISIKA.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas cakupan awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan bab penuh tentang fisika rongga laser aktif.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Jalur Pembelajaran Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan dua jalur: jalur fotonika terpadu (chip) dan jalur serat optik telekomunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih urutan topik lanjutan sesuai fokus karier atau riset pembaca [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jalur A (Chip): SOI, metamaterial, dan silikon fotonik; Jalur B (Serat): sistem DWDM, non-linearitas serat, dan Buku 23.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta jalur: A (terpadu) vs B (serat panjang) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bab 4, 5, 7, 11 sebagai modal Jalur A; gunakan bab 2, 6, 10, 12, 14 sebagai modal Jalur B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mahasiswa yang fokus pada sensor chip biosensing sebaiknya melanjutkan dari Bab 13.B ke literatur plasmonik/metasurface. Latihan: bab mana yang menjadi fondasi bersama untuk kedua jalur tersebut? (jawaban: Bab 1, 2, 8, dan 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Saran navigasi kurikulum.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup edukatif seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung belajar soliton non-linear tanpa memahami dispersi $\beta_2$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mencantumkan dua rujukan akademik primer yang mendasari seluruh Buku 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjuk bagian yang tepat di `[S1]` dan `[S2]` untuk studi lanjut [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>[S1] Saleh &amp; Teich (2019) untuk dasar foton, pandu gelombang, resonator, dan komponen; [S2] Agrawal (2021) untuk serat, dispersi, dan anggaran tautan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka terverifikasi: [S1] ISBN <code>978-1-119-50687-4</code>; [S2] ISBN <code>978-1-119-73736-0</code> [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk [S1] untuk pemahaman optika gelombang dan fotonik terpadu; rujuk [S2] untuk parameter praktis serat dan detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memperdalam penurunan mode pandu gelombang slab dan serat, baca bab <em>Guided-Wave Optics</em> di [S1]. Latihan: rujukan mana yang paling lengkap membahas anggaran waktu naik tautan serat? (jawaban: [S2] Agrawal edisi ke-5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan pustaka yang benar-benar dikutip dalam blueprint ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan tahun atau ISBN edisi lama yang tidak sesuai.</p>
  </details>
</details>
