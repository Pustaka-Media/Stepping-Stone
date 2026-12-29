<h1>Molekul Ultradingin: Pembentukan dan Manipulasi Molekul Dingin</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 03. Fisika Atom, Molekul, dan Optik — Rumpun Fisika Molekul — Buku 16.</p>
<p><strong>Batas Cakupan:</strong> Fotoassosiasi; magneto-assosiasi Feshbach; transfer koheren STIRAP ke keadaan dasar rovibrasional; pendinginan evaporatif untuk molekul diatomik dan perisai tumbukan; aplikasi simulasi kuantum dan pengukuran presisi. TIDAK membahas pendinginan laser atom (dibahas di Buku 09 rumpun Fisika Atom) dan tidak membahas spektroskopi ESR radikal bebas (Buku 17).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Haken, H., &amp; Wolf, H. C. (1995). <em>Molecular Physics and Elements of Quantum Chemistry</em>. Springer Berlin Heidelberg, ISBN <code>978-3-662-03077-6</code>.</li>
  <li><strong>[S2]</strong> Banwell, C. N., &amp; McCash, E. M. (1994). <em>Fundamentals of Molecular Spectroscopy</em> (4th ed.). McGraw-Hill Education, ISBN <code>978-0-07-707976-5</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Rezim Ultradingin dan Tantangan Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan skala energi suhu mikrokelvin–nanokelvin serta alasan molekul jauh lebih sulit didinginkan daripada atom tunggal.</p>
  <details>
  <summary><h3>A. Skala Suhu Ultradingin dan Panjang Gelombang de Broglie</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suhu $T$ dalam rezim $\mu$K–nK dengan panjang gelombang termal de Broglie molekul diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\lambda_{\text{dB}}$ molekul KRb dan NaK pada suhu $T=100$ nK–1 $\mu$K [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang gelombang termal $\lambda_{\text{dB}}=h/\sqrt{2\pi m k_B T}$; degenerasi kuantum $n\lambda_{\text{dB}}^3\ge 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_{\text{dB}}=\frac{h}{\sqrt{2\pi m k_B T}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah massa molekul dari satuan u ke kg ($1\text{ u}=1{,}6605\times 10^{-27}$ kg), lalu hitung $\lambda_{\text{dB}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul KRb ($m=127$ u $=2{,}11\times 10^{-25}$ kg) pada $T=100$ nK memiliki $\lambda_{\text{dB}}\approx 487$ nm [S1]. Latihan: hitung $\lambda_{\text{dB}}$ jika suhu turun menjadi 25 nK (jawaban: $974$ nm, naik faktor 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendinginan laser atom alkali (milik Buku 09 Fisika Atom).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar skala energi seluruh Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rezim ultradingin dimulai pada suhu nitrogen cair 77 K.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Pendinginan Laser Langsung Sulit bagi Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketiadaan siklus transisi tertutup akibat banyaknya tingkat vibrasi dan rotasi molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan percabangan peluruhan elektronik molekul vs atom dua tingkat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor Franck–Condon $q_{v'v''}$; percabangan vibrasi; jumlah laser pemompa ulang (<em>repumper</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{v'\to v''}\propto|\langle v'|v''\rangle|^2=q_{v'v''}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jumlah rata-rata foton hamburan sebelum molekul hilang ke tingkat gelap: $N\approx 1/(1-q_{00})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila faktor Franck–Condon $q_{00}=0{,}90$, rata-rata molekul hanya menghamburkan $1/(1-0{,}90)=10$ foton sebelum jatuh ke $v''\ge 1$ (jauh dari ribuan foton yang diperlukan) [S2]. Latihan: berapa $q_{00}$ minimum agar rata-rata hamburan mencapai 1000 foton? (jawaban: $0{,}999$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan langsung molekul tipe SrF/YO hanya disinggung singkat; fokus utama buku adalah perakitan dari atom dingin.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi fotoassosiasi (Bab 3) dan magneto-assosiasi Feshbach (Bab 5–6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua atom terikat otomatis mempertahankan siklus transisi tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Perakitan Atom ke Molekul (Bottom-Up)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur dua langkah: mengaitkan pasangan atom ultradingin menjadi molekul lemah lalu menurunkannya ke keadaan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan perbedaan energi ikat molekul Feshbach vs molekul rovibrasional dasar ($v=0,J=0$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan atom ke molekul terikat lemah ($E_b\sim$ kHz–MHz) lalu ke keadaan dasar ($E_b\sim$ THz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E_{\text{ikat}}=D_0\sim 0{,}5\text{–}1\ \text{eV}\approx 120\text{–}240\ \text{THz}\cdot h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi energi ikat antara $\text{cm}^{-1}$, eV, THz, dan Kelvin ($1\text{ cm}^{-1}\approx 1{,}44\text{ K}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi disosiasi $D_0=4200\ \text{cm}^{-1}$ setara $\approx 0{,}521$ eV atau $126$ THz ($6040$ K) [S1]. Latihan: berapa energi dalam $\text{cm}^{-1}$ untuk celah 100 GHz? (jawaban: $\approx 3{,}34\ \text{cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada molekul diatomik heteronuklir (KRb, NaK, RbCs) dan homonuklir ringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dengan Bab 3–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira molekul yang baru dibentuk lewat resonansi Feshbach sudah berada pada $v=0,J=0$.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Energi Rovibrasional Molekul Diatomik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau ringkas rumus energi vibrasi dan rotasi sebagai notasi kerja pembentukan molekul dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak tingkat rotasi $2B_0$ dan vibrasi $\hbar\omega_e$ dalam satuan frekuensi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta rotasi $B_e=\hbar/(4\pi c I)$; frekuensi vibrasi $\omega_e=\sqrt{k/\mu}$; angka kuantum $(v,J,m_J)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E(v,J)\approx hc\left[\omega_e\left(v+\frac{1}{2}\right)+B_v J(J+1)\right]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung momen inersia $I=\mu R_e^2$ dari massa tereduksi $\mu$ dan panjang ikatan setimbang $R_e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul dengan $B_0=0{,}038\ \text{cm}^{-1}$ memiliki transisi $J=0\to 1$ sebesar $2B_0=0{,}076\ \text{cm}^{-1}\approx 2{,}28$ GHz [S2]. Latihan: hitung frekuensi transisi $J=1\to 2$ (jawaban: $4B_0=4{,}56$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi potensial Morse penuh tersedia di buku spektroskopi molekul dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada desain transfer STIRAP di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 pada jarak garis rotasi $\Delta E_{J\to J+1}=2B(J+1)$.</p>
  </details>
  <details>
  <summary><h3>E. Momen Dipol Listrik Permanen dan Skala Energi Dipolar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keunggulan utama molekul polar heteronuklir: interaksi dipol–dipol jarak jauh yang dapat diatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang dipolar $a_{dd}$ dan energi interaksi dipol–dipol pada jarak kisi optik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Momen dipol $d$ (Debye, $1\text{ D}=3{,}336\times 10^{-30}\ \text{C}\cdot\text{m}$); anisotropi $1-3\cos^2\theta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{dd}(r,\theta)=\frac{d^2}{4\pi\varepsilon_0 r^3}(1-3\cos^2\theta)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah momen dipol ke C·m, masukkan jarak $r$, lalu bagi energi Joule dengan $h$ untuk satuan Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: KRb ($d=0{,}57$ D) pada jarak kisi $r=532$ nm memiliki $V_{dd}/h\approx 196$ Hz (pada $\theta=90^\circ$) [S1]. Latihan: bila $r$ diperpendek menjadi $266$ nm, berapa kali lipat $V_{dd}$? (jawaban: $8\times$, karena $1/r^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya van der Waals orde tinggi di sini (dibahas di Bab 2).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama aplikasi simulasi kuantum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap interaksi dipol–dipol bersifat isotropik seperti tumbukan gelombang-$s$.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 16 terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pembeda Buku 16 dari pendinginan atom (Buku 09) dan Zeeman/ESR molekul (Buku 17).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan topik mana yang masuk Buku 16 dan mana yang dirujuk ke buku tetangga [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan: PA, Feshbach, STIRAP, evaporasi molekul, perisai tumbukan, simulasi kuantum; di luar cakupan: MOT atom, instrumen ESR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pemetaan buku: pendinginan Doppler/Sisyphus atom $\to$ Buku 09; molekul ultradingin $\to$ Buku 16; Zeeman/ESR $\to$ Buku 17 [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kesesuaian setiap contoh dan latihan terhadap batas cakupan awal berkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan menghitung batas suhu Doppler atom Rb termasuk Buku 09, bukan Buku 16 [S1]. Latihan: apakah transisi STIRAP dari dimer Feshbach ke $v=0,J=0$ masuk Buku 16? (jawaban: ya, inti Bab 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang uraian MOT atau spektroskopi EPR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas rumpun Fisika Molekul.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelipkan bab penuh tentang pendinginan Doppler atom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Potensial Jarak Jauh dan Tumbukan Molekul Dingin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bentuk potensial interaksi antar-atom dan antar-molekul pada jarak jauh serta parameter tumbukan gelombang parsial rendah.</p>
  <details>
  <summary><h3>A. Potensial van der Waals dan Jari-jari van der Waals</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ekor tarik jarak jauh $-C_6/r^6$ yang mendominasi tumbukan netral suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang van der Waals $R_{\text{vdW}}=\frac{1}{2}(2\mu C_6/\hbar^2)^{1/4}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien dispersi $C_6$; massa tereduksi $\mu$; skala energi $E_{\text{vdW}}=\hbar^2/(2\mu R_{\text{vdW}}^2)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V(r)=-\frac{C_6}{r^6}$; $R_{\text{vdW}}=\frac{1}{2}\left(\frac{2\mu C_6}{\hbar^2}\right)^{1/4}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\text{vdW}}$ dalam jari-jari Bohr $a_0$ atau nm untuk memetakan skala jarak ikatan lemah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $R_{\text{vdW}}=4{,}5$ nm dan $\mu=63{,}5$ u, maka $E_{\text{vdW}}/k_B=\hbar^2/(2\mu R_{\text{vdW}}^2 k_B)\approx 19{,}0\ \mu\text{K}$ [S1]. Latihan: jika $C_6$ naik 16 kali lipat, berapa kali lipat $R_{\text{vdW}}$? (jawaban: $2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada jarak $r$ jauh lebih besar dari ukuran awan elektron inti.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar analisis penghalang sentrifugal Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan potensial Lennard-Jones mentah untuk prediksi kuantitatif posisi resonansi Feshbach.</p>
  </details>
  <details>
  <summary><h3>B. Penghalang Sentrifugal dan Rezim Gelombang-s vs p</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tinggi penghalang rotasi untuk tumbukan $l=1$ (gelombang-$p$) pada boson dan fermion identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi puncak penghalang $l=1$ dari $C_6$ dan $\mu$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Suku sentrifugal $\hbar^2 l(l+1)/(2\mu r^2)$; simetri gelombang-$s$ (boson) vs $p$ (fermion identik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\text{eff}}(r)=\frac{\hbar^2 l(l+1)}{2\mu r^2}-\frac{C_6}{r^6}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $dV_{\text{eff}}/dr=0$ untuk memperoleh posisi puncak $r_p$ dan tinggi puncak $V_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $l=1$, jika $V_p/k_B=240\ \mu\text{K}$, pada suhu $T=2\ \mu\text{K}$ tumbukan fermion identik hampir sepenuhnya tertekan oleh penghalang [S1]. Latihan: apakah dua fermion identik terpolarisasi spin dapat bertumbukan pada gelombang-$s$ ($l=0$)? (jawaban: tidak, dilarang prinsip Pauli).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tumbukan parsial tinggi $l\ge 4$.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama stabilitas gas fermionik ultradingin Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua fermion identik selalu bertumbukan lebih lambat tanpa mengecek keberadaan momen dipol.</p>
  </details>
  <details>
  <summary><h3>C. Panjang Hamburan dan Penampang Lintang Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panjang hamburan gelombang-$s$ dengan laju tumbukan elastis dan inelastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\sigma=8\pi a_s^2$ (boson identik) dan $\sigma=4\pi a_s^2$ (spesies berbeda) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang hamburan $a_s$; laju tumbukan $\Gamma=n\sigma\bar{v}$; efek divergensi saat $a_s\to\pm\infty$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_{\text{beda}}=4\pi a_s^2$; $\sigma_{\text{boson}}=8\pi a_s^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kerapatan jumlah $n$, penampang lintang $\sigma$, dan kecepatan relatif termal $\bar{v}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $a_s=5$ nm dan $n=10^{18}\ \text{m}^{-3}$, maka $\sigma_{\text{beda}}=3{,}14\times 10^{-16}\ \text{m}^2$; bila $\bar{v}=1$ cm/s, $\Gamma\approx 3{,}14\ \text{s}^{-1}$ [S1]. Latihan: berapa $\sigma$ untuk boson identik dengan $a_s=5$ nm? (jawaban: $6{,}28\times 10^{-16}\ \text{m}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus rendah-energi berlaku selama $k|a_s|\ll 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada laju pendinginan evaporatif Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $4\pi a_s^2$ untuk boson identik (kurang faktor 2).</p>
  </details>
  <details>
  <summary><h3>D. Tumbukan Reaktif vs Kompleks Lengket (Sticky Collisions)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan molekul yang dapat bereaksi eksotermik ($2\text{KRb}\to\text{K}_2+\text{Rb}_2$) dari molekul non-reaktif yang tetap hilang lewat kompleks berumur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju hilang dua-benda dari persamaan $dn/dt=-\beta n^2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta laju hilang $\beta$ ($\text{cm}^3/\text{s}$); waktu paruh $t_{1/2}=1/(\beta n_0)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{dn}{dt}=-\beta n^2\implies n(t)=\frac{n_0}{1+\beta n_0 t}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan kerapatan awal $n_0$ dan $\beta$ terukur untuk mencari waktu hidup sampel $1/(\beta n_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n_0=10^{12}\ \text{cm}^{-3}$ dan $\beta=10^{-10}\ \text{cm}^3/\text{s}$, waktu paruh hanya $t_{1/2}=10$ ms [S1]. Latihan: bila $n_0$ diturunkan menjadi $10^{11}\ \text{cm}^{-3}$, berapa $t_{1/2}$? (jawaban: $100$ ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme mikroskopik fotonisasi kompleks bergantung pada intensitas laser perangkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong teknik perisai tumbukan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira molekul non-reaktif secara otomatis bebas dari kehilangan dua-benda.</p>
  </details>
  <details>
  <summary><h3>E. Perangkap Dipol Optik (ODT) untuk Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman perangkap optik dari polarisabilitas molekul $\alpha(\omega)$ dan intensitas laser inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kedalaman sumur $U_0$ dalam satuan $\mu$K [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Potensial AC Stark $U=-\frac{1}{2\varepsilon_0 c}\operatorname{Re}[\alpha(\omega)]I$; frekuensi jebakan $\omega_r$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$U_0=\frac{\operatorname{Re}[\alpha] I_0}{2\varepsilon_0 c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan frekuensi laser <em>red-detuned</em> terhadap resonansi elektronik sehingga $\alpha>0$ (menarik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul dengan $U_0/k_B=20\ \mu\text{K}$ menjebak sampel $T=2\ \mu\text{K}$ dengan parameter potong $\eta=U_0/(k_B T)=10$ [S1]. Latihan: jika daya laser ODT diturunkan 50%, berapa $\eta$ baru? (jawaban: $\eta=5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Polarisabilitas anisotropik bergantung pada orientasi sudut polarisasi laser terhadap sumbu molekul.</p>
  <h4>Keterkaitan</h4>
  <p>Platform utama fotoassosiasi dan evaporasi Bab 3–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan polarisabilitas antara keadaan dasar $v=0$ dan keadaan tereksitasi saat memilih panjang gelombang jebakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fotoassosiasi (PA) Molekul dari Pasangan Atom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan proses pengikatan dua atom bebas menjadi molekul tereksitasi elektronik melalui penyerapan satu foton resonan.</p>
  <details>
  <summary><h3>A. Mekanisme Penyerapan Foton Pasangan Atom Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transisi vertikal Franck–Condon dari keadaan kontinum dua atom ke tingkat vibrasi terikat $v'$ [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung detuning merah $\Delta$ relatif terhadap ambang disosiasi atom [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Energi foton $h\nu=E_{\text{atom}}-E_b(v')$; laju fotoassosiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta=f_{\text{PA}}-f_0=-\frac{E_b(v')}{h}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan energi ikat $E_b(v')$ dari hukum LeRoy–Bernstein untuk menala frekuensi laser PA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tingkat vibrasi terikat lemah dengan $E_b/h=15$ GHz membutuhkan laser yang di-detune $-15$ GHz di sebelah merah resonansi atom [S2]. Latihan: berapa pergeseran panjang gelombang bila $f_0=384$ THz ($\lambda=780$ nm)? (jawaban: $+0{,}030$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fotoassosiasi dua-foton koheren penuh di sini (dibahas di Bab 3.D dan Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pembentukan molekul elektronik tereksitasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fotoassosiasi dapat memakai laser yang di-detune biru untuk membentuk molekul terikat stabil.</p>
  </details>
  <details>
  <summary><h3>B. Titik Balik Kondisional dan Aturan LeRoy–Bernstein</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak antar-inti $R_C$ dengan energi ikat tingkat vibrasi dekat ambang disosiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak $R_C=(C_3/\Delta)^{1/3}$ untuk potensial resonansi dipol $-C_3/r^3$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Potensial homonuklir $-C_3/r^3$ vs heteronuklir $-C_6/r^6$; fungsi gelombang kontinum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_C=\left(\frac{C_3}{h|\Delta|}\right)^{1/3}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah detuning $|\Delta|$ ke Joule lalu hitung akar pangkat tiga $C_3/(h|\Delta|)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $|\Delta|=1$ GHz dan $C_3/h=1000\ \text{GHz}\cdot\text{nm}^3$, maka titik Condon berada di $R_C=10$ nm [S1]. Latihan: berapa $R_C$ bila $|\Delta|=8$ GHz? (jawaban: $5{,}0$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat pada jarak jauh sebelum tumpang tindih awan elektron.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan profil intensitas spektrum PA di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $1/r^6$ pada pasangan atom homonuklir tereksitasi yang sebenarnya $1/r^3$.</p>
  </details>
  <details>
  <summary><h3>C. Peluruhan Spontan dan Pembentukan Molekul Keadaan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi jatuh spontan dari tingkat tereksitasi PA ke tingkat rovibrasional dasar $v''=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kanal peluruhan terikat–terikat vs terikat–bebas (kembali menjadi atom panas) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Probabilitas terikat–terikat; energi rekoil foton emisi spontan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{rekoil}}=\frac{h^2}{2m\lambda^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor Franck–Condon untuk membagi laju peluruhan menuju $v''=0$ dibanding total $\Gamma$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika hanya $10^{-3}$ peluruhan mendarat pada $v''=0$, maka dari $10^6$ peristiwa PA hanya $\sim 10^3$ molekul $v''=0$ yang terbentuk [S2]. Latihan: hitung $E_{\text{rekoil}}/k_B$ untuk KRb dengan $\lambda=780$ nm (jawaban: $\approx 0{,}12\ \mu\text{K}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Peluruhan spontan menghasilkan populasi tersebar ke banyak tingkat $(v'',J'')$.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi STIRAP koheren Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh molekul yang terbentuk lewat PA satu-foton akan berakhir di $v''=0$.</p>
  </details>
  <details>
  <summary><h3>D. Fotoassosiasi Dua-Foton (Raman) Berkas Kembar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skema dua laser yang menghindari populasi berkepanjangan di tingkat elektronik tereksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung syarat resonansi selisih frekuensi $\Delta\nu=f_1-f_2$ terhadap energi ikat $E_b(v'')$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Transisi Raman terstimulasi; pergeseran Stark AC; pengurangan pemanasan spontan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$h(f_1-f_2)=E_b(v'')$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selaraskan beda frekuensi dua laser terkunci fase agar tepat sama dengan energi ikat keadaan dasar target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memproduksi molekul $v''=0$ dengan $E_b/h=120$ THz, selisih frekuensi dua laser harus $120$ THz (mis. $\lambda_1=780$ nm dan $\lambda_2=1134$ nm) [S2]. Latihan: hitung $\Delta f$ jika target berupa tingkat lemah $E_b/h=5$ GHz (jawaban: $5$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi kopling atom-bebas ke molekul terbatas oleh tumpang tindih spasial kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju STIRAP penuh Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua laser bebas berjalan tanpa penguncian fase relatif.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Fotoassosiasi vs Magneto-Assosiasi Feshbach</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju produksi, kepadatan fase-ruang, dan fleksibilitas pasangan spesies atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai metode terbaik untuk membentuk molekul polar padat di dekat degenerasi kuantum [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan PA: tidak butuh resonansi Feshbach magnetik; kelebihan Feshbach: efisiensi konversi tinggi ($>20\%$) tanpa pemanasan foton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: kepadatan fase-ruang $\text{PSD}=n\lambda_{\text{dB}}^3$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih PA untuk molekul alkali-tanah ($^1S_0$) tanpa spin magnetik; pilih Feshbach untuk alkali ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen $^1S_0$ seperti Sr$_2$ tidak memiliki resonansi Feshbach magnetik standar sehingga mengandalkan fotoassosiasi optik [S1]. Latihan: metode mana yang umum untuk merakit KRb berkerapatan tinggi? (jawaban: magneto-assosiasi Feshbach diikuti STIRAP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas molekul poliatomik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Bab 3–4 ke Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fotoassosiasi dan Feshbach dapat dipakai bergantian pada semua spesies atom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Spektroskopi Fotoassosiasi dan Penentuan Potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara membaca spektrum kehilangan atom akibat fotoassosiasi untuk mengekstrak parameter $C_3$, $C_6$, dan energi ikat.</p>
  <details>
  <summary><h3>A. Spektrum Hilangnya Atom (Trap-Loss Spectroscopy)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip deteksi resonansi PA lewat penurunan jumlah atom terperangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lebar garis resonansi yang dipengaruhi pelebaran termal $k_B T$ dan daya laser [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal $N(\Delta)$; pelebaran daya $\Gamma_{\text{eff}}=\Gamma\sqrt{1+I/I_{\text{sat}}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{dN}{dt}=-\Gamma_{\text{loss}}N-K_{\text{PA}}\frac{N^2}{V}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai frekuensi laser PA dan catat cekungan penurunan $N$ sebagai peta tingkat vibrasi $v'$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu sampel $T=100\ \mu\text{K}$ menghasilkan pelebaran termal $k_B T/h\approx 2{,}1$ MHz [S2]. Latihan: berapa pelebaran termal pada $T=1\ \mu\text{K}$? (jawaban: $21$ kHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Asimetri bentuk garis Wigner memengaruhi penentuan pusat garis presisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Data masukan penentuan $C_3$ di Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pelebaran daya sehingga salah membaca energi ikat murni.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Koefisien C3 dan C6 dengan LeRoy–Bernstein</h3></summary>
  <p><strong>Catatan:</strong> Memfit deret energi ikat $E_b(v')^{1/6}$ terhadap indeks vibrasi $v_D-v'$ untuk pasangan homonuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan regresi linear pada data resonansi PA dekat ambang disosiasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum daya $E_b(v')\propto (v_D-v')^{2n/(n-2)}$ ($n=3$ untuk homonuklir, $n=6$ untuk heteronuklir).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=3$: $E_b(v')^{1/6}=A_3(v_D-v')$; untuk $n=6$: $E_b(v')^{1/3}=A_6(v_D-v')$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah sumbu data energi menjadi pangkat $1/6$ atau $1/3$, lalu tarik garis lurus untuk menentukan kemiringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tiga tingkat berturut-turut memberi $E_b^{1/6}=1{,}0;\ 2{,}0;\ 3{,}0\ \text{GHz}^{1/6}$, maka ekstrapolasi nol memberikan lokasi $v_D$ [S1]. Latihan: untuk molekul heteronuklir ($n=6$), pangkat berapa yang melinierkan $E_b(v')$? (jawaban: $1/3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyimpang di tingkat yang sangat dalam di mana suku $C_8/r^8$ mulai signifikan.</p>
  <h4>Keterkaitan</h4>
  <p>Input penting pemodelan STIRAP Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat $1/6$ untuk molekul heteronuklir seperti KRb.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Hiperhalus dan Rotasi dalam Spektrum PA</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pembelahan halus rotasi $J'$ dan hiperhalus yang muncul pada resolusi MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak rotasi $B_{v'}\propto 1/R_C^2$ untuk tingkat terikat sangat lemah [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Momen inersia raksasa; aturan seleksi $\Delta J=0,\pm 1$; pelebaran Zeeman kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{v'}\approx\frac{\hbar^2}{2\mu\langle r^2\rangle}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $B_{v'}$ dari posisi titik balik $R_C$ untuk memperkirakan pemisahan $J'=0,1,2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dimer dengan $\mu=50$ u dan $\sqrt{\langle r^2\rangle}=10$ nm memiliki $B_{v'}/h\approx 1{,}67$ MHz [S2]. Latihan: jika jari-jari membesar 2 kali lipat, berapa $B_{v'}$? (jawaban: $0{,}42$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Pencampuran spin-orbit bisa menggeser aturan seleksi murni.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memilih tingkat perantara STIRAP terbaik di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta rotasi keadaan dasar $B_0$ untuk tingkat dekat ambang disosiasi.</p>
  </details>
  <details>
  <summary><h3>D. Modululasi Intensitas dan Pengukuran Panjang Hamburan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana simpul fungsi gelombang kontinum muncul sebagai cekungan pada spektrum PA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak panjang hamburan $a_s$ dari posisi minimum laju PA [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip Franck–Condon jarak jauh; simpul fungsi gelombang berada di $r\approx a_s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lokasi simpul terluar $\psi_{l=0}(r)\propto(r-a_s)\implies R_C\approx a_s$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan posisi detuning $\Delta$ dengan laju PA terlemah terhadap kurva $R_C(\Delta)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila cekungan laju PA teramati pada $R_C=5{,}2$ nm, maka estimasi panjang hamburan latar adalah $a_s\approx 5{,}2$ nm [S1]. Latihan: bila $a_s<0$, apakah simpul terluar terlihat di $r>0$? (jawaban: tidak pada ambang rendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Akurasi bergantung pada model potensial yang diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 ke karakterisasi resonansi Feshbach Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua cekungan pada spektrum PA adalah derau detektor.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Frekuensi Laser dengan Wavemeter dan Fabry–Pérot</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan praktik standar pengukuran frekuensi absolut dan kestabilan relatif laser PA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rentang spektral bebas (FSR) rongga Fabry–Pérot acuan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>FSR $=c/(2nL)$; drift suhu rongga; resolusi wavemeter ($\sim 1$–$10$ MHz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSR}=\frac{c}{2L}$ (rongga udara/vakum) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang rongga $L$ yang diperlukan agar jarak antar-puncak kalibrasi cocok dengan lebar spektrum PA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga ULE sepanjang $L=10$ cm memiliki $\text{FSR}=3\times 10^8/(0{,}20)=1{,}50$ GHz [S2]. Latihan: berapa FSR bila panjang rongga $L=15$ cm? (jawaban: $1{,}00$ GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas presisi rongga bergantung pada <em>finesse</em> cermin dan kestabilan suhu.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat teknis Bab 7 (STIRAP) yang membutuhkan laser berkoherensi kHz.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pembacaan wavemeter harian tanpa kalibrasi ulang terhadap garis atom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fisika Resonansi Feshbach Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kopling antara kanal terbuka (dua atom bebas) dan kanal tertutup (keadaan terikat molekul) melalui perbedaan momen magnetik.</p>
  <details>
  <summary><h3>A. Konsep Kanal Terbuka dan Kanal Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan dua kurva potensial spin dengan ambang energi berbeda yang bergeser relatif saat medan magnet $B$ berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi relatif $\Delta E=\delta\mu\,(B-B_0)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan momen magnetik $\delta\mu=\mu_{\text{atom}}-\mu_{\text{mol}}$; titik persilangan $B_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E(B)=\delta\mu\,(B-B_0)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi $\delta\mu$ dalam magneton Bohr ($\mu_B/h\approx 1{,}40$ MHz/G) untuk cepat menghitung pergeseran MHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\delta\mu=2\mu_B$ dan $B-B_0=1$ G, maka pergeseran energi $\Delta E/h\approx 2{,}80$ MHz [S1]. Latihan: berapa pergeseran suhu $\Delta E/k_B$ untuk 2,80 MHz? (jawaban: $\approx 134\ \mu\text{K}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim linear di sekitar $B_0$ dengan momen magnetik konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar rumus resonansi panjang hamburan Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resonansi Feshbach terjadi pada spesies tanpa perbedaan momen magnetik antara kedua kanal.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Dispersi Panjang Hamburan Feshbach</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan profil divergensi $a(B)$ di sekitar pusat resonansi $B_0$ beserta lebar resonansi $\Delta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $a(B)$ untuk medan di atas maupun di bawah $B_0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang hamburan latar $a_{\text{bg}}$; lebar resonansi $\Delta$; titik <em>zero-crossing</em> $B_0+\Delta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a(B)=a_{\text{bg}}\left(1-\frac{\Delta}{B-B_0}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai $B$, $B_0$, $\Delta$, dan $a_{\text{bg}}$; perhatikan tanda positif (mendukung keadaan terikat lemah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resonansi KRb memiliki $B_0=546{,}6$ G, $\Delta=-3{,}0$ G, $a_{\text{bg}}=-187\ a_0$; pada $B=547{,}6$ G didapat $a(B)=-187(1+3)=-748\ a_0$ [S1]. Latihan: pada medan $B$ berapa panjang hamburan menjadi tepat nol? (jawaban: $B_0+\Delta=543{,}6$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Model satu-kanal sederhana tidak memuat resonansi tumpang tindih.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk merancang sapuan medan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda $B-B_0$ sehingga salah memilih sisi resonansi tempat molekul terikat stabil.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Terikat Universal dan Energi Ikat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi ikat molekul halo Feshbach ketika $a\gg R_{\text{vdW}}$ positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $E_b$ dalam kHz atau $\mu$K dari nilai $a(B)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kuadrat terbalik $E_b\propto 1/a^2$; rezim universal vs kuadratik dekat $B_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_b=\frac{\hbar^2}{2\mu a^2}$ ($a\gg R_{\text{vdW}}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $a$ dari $a_0$ ($5{,}292\times 10^{-11}$ m) ke meter lalu evaluasi $\hbar^2/(2\mu a^2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: KRb ($\mu=63{,}5$ u) dengan $a=1000\ a_0=52{,}9$ nm memiliki $E_b/h\approx 28{,}5$ kHz [S1]. Latihan: bila $a$ digandakan menjadi $2000\ a_0$, berapa $E_b/h$? (jawaban: $\approx 7{,}1$ kHz, turun $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sisi $a>0$ jauh dari daerah latar pendek.</p>
  <h4>Keterkaitan</h4>
  <p>Input penting pengukuran RF di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus universal saat $|a|\sim R_{\text{vdW}}$.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Lebar vs Sempit dan Kestabilan Medan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat karakter spin dan kestabilan medan menggunakan parameter kekuatan resonansi $s_{\text{res}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu resonansi mudah dikontrol dengan kumparan standar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kekuatan resonansi $s_{\text{res}}$; kebutuhan kestabilan arus magnetik $\delta B/\Delta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kontrol praktis: $\delta B \ll |\Delta|$ (mis. $\delta B\sim 1\text{–}10$ mG) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan riak arus catu daya laboratorium dengan lebar resonansi $\Delta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resonansi sempit $\Delta=0{,}05$ G menuntut kestabilan medan $\lesssim 1$ mG (2 ppm pada 500 G), sedangkan resonansi lebar $\Delta=10$ G jauh lebih toleran [S1]. Latihan: berapa ppm kestabilan jika $\delta B=5$ mG pada $B_0=500$ G? (jawaban: $10$ ppm).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi detail memerlukan nilai kopling $R^*$ dari perhitungan kanal-kopel.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kebutuhan perangkat keras Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua resonansi Feshbach memiliki sensitivitas derau arus yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Resonansi melalui Kehilangan Tiga-Benda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode standar pemindaian medan magnet untuk menemukan posisi eksak $B_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan puncak laju hilang tiga-benda $K_3\propto a^4$ dengan lokasi resonansi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan laju $dN/dt=-K_3\langle n^2\rangle N$; skala $a^4$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{dn}{dt}=-K_3 n^3\implies K_3\propto\frac{\hbar a^4}{m}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai medan $B$ secara bertahap dan catat titik maksimum kehilangan jumlah atom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $|a|$ meningkat $3\times$ saat mendekati $B_0$, laju hilang tiga-benda melonjak $3^4=81\times$ [S1]. Latihan: mengapa resonansi diuji pada kerapatan sedang agar tidak habis seketika? (jawaban: karena laju hilang sebanding dengan $n^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek Efimov menambah struktur resonansi terpisah pada sisi $a<0$.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah awal eksperimental sebelum asosiasi Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak kehilangan atom selalu disebabkan oleh kesalahan frekuensi laser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Magneto-Assosiasi Feshbach dan Asosiasi RF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik mengubah pasangan atom ultradingin menjadi dimer Feshbach terikat lemah dengan efisiensi tinggi.</p>
  <details>
  <summary><h3>A. Sapuan Medan Magnet Adiabatik (Landau–Zener)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan model Landau–Zener dua tingkat untuk menghitung probabilitas konversi pasangan atom menjadi molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kecepatan sapuan medan $dB/dt$ agar transisi tetap adiabatik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Celah energi terhindar $\Omega$; laju sapuan $\dot{B}$; probabilitas Landau–Zener $P_{\text{LZ}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{mol}}=1-\exp\left(-\frac{2\pi\Omega^2}{\hbar\,|\delta\mu\,\dot{B}|}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur $\dot{B}$ cukup lambat agar rasio eksponen besar, namun cukup cepat agar menghindari rugi tiga-benda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika eksponen bernilai $2{,}0$, probabilitas konversi per pasangan adalah $1-e^{-2}\approx 0{,}865$ (86,5%) [S1]. Latihan: bila kecepatan sapuan $\dot{B}$ dilipatgandakan, berapa probabilitas baru? (jawaban: $1-e^{-1}\approx 0{,}632$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi total sampel terbatas oleh jumlah pasangan yang menempati satu sel fase-ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur utama produksi dimer untuk Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyapu medan terlalu cepat sehingga atom melompat diabatik dan tidak membentuk molekul.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Molekul dengan Gradien Stern–Gerlach</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dimer Feshbach dari atom tak berpasangan dengan memanfaatkan perbedaan rasio momen magnetik terhadap massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung percepatan diferensial dalam medan gradien $B'$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gaya Stern–Gerlach $F=\mu_{\text{eff}}\nabla B$; pemisahan spasial $\Delta z=\frac{1}{2}\Delta a\,t^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta a=\frac{\mu_{\text{mol}}}{m_{\text{mol}}}B'-\frac{\mu_{\text{atom}}}{m_{\text{atom}}}B'$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matikan jebakan optik sejenak, nyalakan gradien magnetik singkat, lalu ukur posisi dua awan dengan pencitraan absorpsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\Delta a=10\ \text{m/s}^2$ selama $t=5$ ms, pemisahan awan mencapai $\Delta z=0{,}5(10)(25\times 10^{-6})=125\ \mu\text{m}$ [S1]. Latihan: berapa lama pulsa untuk memisahkan awan sejauh $500\ \mu\text{m}$? (jawaban: $10$ ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu pulsa dibatasi oleh pelebaran termal awan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan sampel dimer murni untuk STIRAP.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan atom sisa menabrak molekul selama waktu simpan panjang.</p>
  </details>
  <details>
  <summary><h3>C. Peran Kisi Optik 3D dalam Efisiensi Asosiasi</h3></summary>
  <p><strong>Catatan:</strong> Mengurung tepat satu atom A dan satu atom B per situs kisi untuk memaksimalkan efisiensi konversi dan menekan rugi tiga-benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efisiensi konversi dari fraksi situs pengisian ganda [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Isolator Mott; pengisian ganda $|1_A,1_B\rangle$; penekanan tumbukan antar-situs.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{situs}}=\frac{N_{\text{doublon}}}{\min(N_A,N_B)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan kedalaman kisi $V_0$ dalam satuan energi rekoil $E_R$ agar mencegah <em>tunneling</em> saat asosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kisi optik 3D dengan 30% situs terisi pasangan $(1_A,1_B)$ dan konversi lokal 80%, efisiensi total sampel mencapai 24% [S1]. Latihan: berapa persen efisiensi total jika konversi lokal dinaikkan ke 95%? (jawaban: 28,5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Entropi awal gas membatasi fraksi pengisian ganda maksimum.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan simulasi kuantum kisi di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua situs kisi terisi seimbang tanpa memperhitungkan kerapatan awal.</p>
  </details>
  <details>
  <summary><h3>D. Asosiasi Radiofrekuensi (RF) dan Pengukuran Energi Ikat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pulsa RF untuk mengikat pasangan atom sekaligus mengukur energi ikat dimer dengan akurasi kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih frekuensi RF terhadap transisi atom bebas [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran frekuensi $\Delta f_{\text{RF}}=E_b/h$; ambang <em>bound-free</em> asimetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\text{RF}}=f_{\text{atom}}+\frac{E_b}{h}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai frekuensi RF dan cocokkan tepi curam spektrum dengan model Franck–Condon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila resonansi atom bebas berada di $f_{\text{atom}}=120{,}00$ MHz dan tepi asosiasi muncul di $120{,}15$ MHz, maka $E_b/h=150$ kHz [S2]. Latihan: berapa panjang hamburan universal yang sesuai untuk KRb? (jawaban: $\approx 436\ a_0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat terganggu oleh interaksi efek <em>final-state</em> pada atom.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi presisi sebelum transfer STIRAP Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil puncak maksimum alih-alih tepi ambang pada spektrum asimetris.</p>
  </details>
  <details>
  <summary><h3>E. Pemurnian dan Pengukuran Suhu Dimer Feshbach</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan ekspansi awan molekul (<em>time-of-flight</em>) untuk memperoleh suhu translasi pasca-asosiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu $T$ dari ukuran awan $\sigma(t)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi balistik $\sigma^2(t)=\sigma_0^2+(k_B T/m)t^2$; pemanasan akibat rugi tiga-benda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T=\frac{m}{k_B}\frac{\sigma^2(t)-\sigma_0^2}{t^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fit plot $\sigma^2$ terhadap $t^2$ dari beberapa waktu jatuh bebas untuk mengekstrak kemiringan $k_B T/m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: awan KRb mengembang dari $\sigma_0=10\ \mu\text{m}$ ke $\sigma=50\ \mu\text{m}$ dalam $t=10$ ms memberi $T\approx 368$ nK [S1]. Latihan: jika massa molekul 2 kali lebih besar dengan ekspansi sama, berapa suhunya? (jawaban: $736$ nK).</p>
  <h4>Batas Cakupan</h4>
  <p>Suhu tinggi atau kepadatan rendah dapat menghasilkan sinyal absorpsi lemah.</p>
  <h4>Keterkaitan</h4>
  <p>Titik awal transfer koheren STIRAP Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai massa satu atom alih-alih massa total dimer $m_A+m_B$ saat menghitung $T$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transfer Koheren STIRAP ke Keadaan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metode Stimulated Raman Adiabatic Passage (STIRAP) yang memindahkan dimer Feshbach ke $v=0,J=0$ tanpa mengisi tingkat perantara yang mudah meluruh.</p>
  <details>
  <summary><h3>A. Sistem Kuantum Tiga Tingkat Lambda dan Dark State</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keadaan gelap eigen $|D\rangle$ yang memiliki amplitudo tepat nol pada tingkat tereksitasi $|e\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis vektor eigen $|D\rangle$ dari frekuensi Rabi pompa $\Omega_p$ dan Stokes $\Omega_s$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan awal $|i\rangle$ (Feshbach), perantara $|e\rangle$, target $|g\rangle$ ($v=0,J=0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|D\rangle=\frac{\Omega_s|i\rangle-\Omega_p|g\rangle}{\sqrt{\Omega_p^2+\Omega_s^2}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil kali $\langle e|H|D\rangle=0$ pada resonansi dua-foton ($\delta=0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $\Omega_s\gg\Omega_p$ (awal pulsa), $|D\rangle\approx |i\rangle$; saat $\Omega_p\gg\Omega_s$ (akhir pulsa), $|D\rangle\approx -|g\rangle$ [S2]. Latihan: saat $\Omega_p=\Omega_s$, berapa probabilitas populasi di $|i\rangle$ dan $|g\rangle$? (jawaban: masing-masing 50%, $|e\rangle=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi resonansi dua-foton tepat $\delta=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip inti seluruh Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira urutan pulsa STIRAP menyalakan laser pompa terlebih dulu (seharusnya Stokes duluan).</p>
  </details>
  <details>
  <summary><h3>B. Urutan Pulsa Kontra-Intuitif dan Syarat Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pulsa Stokes mendahului pulsa pompa dan syarat luas pulsa $\Omega_{\text{rms}}\tau\gg 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kriteria adiabatik lokal untuk transfer $>90\%$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tumpang tindih pulsa; celah energi $\Omega_{\text{eff}}=\sqrt{\Omega_p^2+\Omega_s^2}$; durasi pulsa $\tau$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Omega_{\text{eff}}\tau\gg 1$ (praktis: $\Omega_{\text{peak}}\tau\gtrsim 10\text{–}30$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang lebar pulsa $\tau$ dan jeda tumpang tindih $\sim\tau/2$ sambil menjaga laju peluruhan $\Gamma$ tidak mendominasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\Omega_{\text{peak}}=2\pi\times 2$ MHz dan $\tau=5\ \mu\text{s}$, produk $\Omega_{\text{peak}}\tau\approx 62{,}8\gg 1$ [S2]. Latihan: berapa $\tau$ minimum untuk $\Omega_{\text{peak}}=2\pi\times 1$ MHz agar $\Omega\tau=20$? (jawaban: $\approx 3{,}2\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terlalu lambat meningkatkan rugi akibat derau fase laser.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada kalibrasi daya laser Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan pompa sebelum Stokes sehingga populasi jatuh lewat peluruhan spontan $|e\rangle$.</p>
  </details>
  <details>
  <summary><h3>C. Spektroskopi Autler–Townes untuk Kalibrasi Rabi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur frekuensi Rabi secara eksperimental melalui pembelahan doublet Autler–Townes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak $\Omega_s$ dari jarak puncak spektrum kehilangan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pembelahan puncak $\Delta\nu_{\text{AT}}=\Omega_s/(2\pi)$; daya laser dan fokus berkas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\nu_{\\text{AT}}=\frac{\Omega_s}{2\pi}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyalakan laser Stokes kuat secara konstan, pindai laser pompa lemah melewati resonansi $|i\rangle\to|e\rangle$, ukur jarak dua cekungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua cekungan terpisah $6{,}4$ MHz menunjukkan frekuensi Rabi Stokes $\Omega_s=2\pi\times 6{,}4$ MHz [S2]. Latihan: jika daya laser Stokes dinaikkan 4 kali lipat, berapa pembelahan baru? (jawaban: $12{,}8$ MHz, karena $\Omega\propto\sqrt{I}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek pelebaran Doppler kecil pada suhu ultradingin.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah wajib sebelum optimasi efisiensi STIRAP.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembelahan Autler–Townes sebanding linear dengan daya laser (seharusnya akar daya).</p>
  </details>
  <details>
  <summary><h3>D. Koherensi Relatif Laser dan Frequency Comb</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat lebar garis laser ($\lesssim$ beberapa kHz) agar keadaan gelap tidak bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengaruh derau fase $\Delta\phi$ terhadap efisiensi transfer satu arah [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Beda frekuensi besar ($\sim 100$ THz); sisir frekuensi optik (<em>optical frequency comb</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{STIRAP}}\approx\exp\left(-\frac{\pi^2\Gamma_e}{2\Omega^2\tau}-\text{rugi derau fase}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci kedua laser (pompa dan Stokes) ke gigi sisir frekuensi yang sama atau ke rongga ULE ber-finesse tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\Gamma_e=2\pi\times 6$ MHz, $\Omega=2\pi\times 6$ MHz, dan $\tau=10\ \mu\text{s}$, faktor eksponen mendekati $0{,}013$ sehingga efisiensi teoretis mencapai $\approx 98{,}7\%$ [S2]. Latihan: berapa efisiensi jika hanya diukur bolak-balik 81%? (jawaban: efisiensi satu arah $\sqrt{0{,}81}=90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran satu arah hanya bisa disimpulkan lewat STIRAP bolak-balik karena pencitraan langsung sulit pada $v=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke pencitraan dan deteksi Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan efisiensi STIRAP bolak-balik sebagai efisiensi satu arah (atau lupa akar kuadrat).</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Keadaan Hiperhalus di v=0, J=0</h3></summary>
  <p><strong>Catatan:</strong> Memilih satu subtingkat hiperhalus inti tunggal (biasanya energi terendah) agar molekul benar-benar identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan aturan seleksi polarisasi laser STIRAP $(\sigma^+,\sigma^-,\pi)$ untuk menargetkan $|m_I^A,m_I^B\rangle$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pencampuran spin-orbit pada tingkat $|e\rangle$; transisi gelombang mikro untuk manipulasi hiperhalus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta M_F=\Delta m_p+\Delta m_s$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur polarisasi kedua laser terhadap sumbu kuantisasi medan magnet $B$ agar hanya satu tingkat hiperhalus terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mengendalikan rotasi $|J=0,m_J=0\rangle\to|J=1,m_J=0\rangle$, dipakai pulsa gelombang mikro berpolarisasi $\pi$ pada $\sim 2{,}2$ GHz [S1]. Latihan: apakah perubahan $J=0\to 1$ dapat dilakukan dengan satu foton gelombang mikro? (jawaban: ya, diizinkan aturan seleksi dipol listrik).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail struktur hiperhalus bergantung pada pasangan inti atom spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Kondisi awal wajib untuk pendinginan evaporatif Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur beberapa keadaan hiperhalus sehingga menekan perlindungan Pauli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pendinginan Evaporatif Molekul Diatomik</h2></summary>
<p><strong>Catatan:</strong> Setelah berada di keadaan dasar rovibrasional, suhu sampel molekul perlu diturunkan lebih lanjut ke ambang degenerasi kuantum melalui evaporasi selektif.</p>
  <details>
  <summary><h3>A. Prinsip Evaporasi dan Rasio Tumbukan Baik-ke-Buruk</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter kunci $\gamma=\Gamma_{\text{el}}/\Gamma_{\text{in}}$ yang menentukan keberhasilan pendinginan evaporatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu spesies molekul dapat didinginkan evaporatif secara efisien [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tumbukan elastis ($\Gamma_{\text{el}}$) untuk retermalisasi vs kehilangan inelastis ($\Gamma_{\text{in}}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gamma=\frac{\Gamma_{\text{el}}}{\Gamma_{\text{in}}}=\frac{\sigma_{\text{el}}}{\sigma_{\text{in}}}$ (syarat praktis $\gamma\gtrsim 50\text{–}100$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $\gamma$ sebelum merancang penurunan kedalaman jebakan ODT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\beta_{\text{el}}=10^{-9}\ \text{cm}^3/\text{s}$ dan $\beta_{\text{in}}=10^{-11}\ \text{cm}^3/\text{s}$, maka $\gamma=100$ (layak evaporasi) [S1]. Latihan: bila $\gamma=2$, apa yang terjadi saat jebakan diturunkan? (jawaban: sampel habis tanpa peningkatan kerapatan fase-ruang).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $\gamma$ alami molekul polar sering $<10$, sehingga memerlukan perisai tumbukan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kuantitatif Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua molekul ultradingin dapat dievaporasi seperti atom rubidium tanpa perisai.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Pemotongan dan Laju Pelolosan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tinggi bibir jebakan $U_0$ dengan energi rata-rata molekul yang lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi yang dibawa keluar per partikel yang meloloskan diri $\approx (\eta+1)k_B T$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Laju evaporasi $\Gamma_{\text{ev}}\approx\Gamma_{\text{el}}\eta e^{-\eta}$; pemilihan optimal $\eta\approx 6$–$10$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{keluar}}\approx (\eta+1)k_B T$ ($\eta\gg 1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $U_0$ secara eksponensial lambat agar $\eta$ tetap berada di sekitar 6–8 saat $T$ turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\eta=7$, setiap molekul yang keluar membawa energi $\approx 8k_B T$ dibanding rata-rata gas $3k_B T$ (net pendinginan $5k_B T$ per molekul hilang) [S1]. Latihan: berapa suhu relatif $T/T_0$ jika $\alpha_{\text{ev}}=\Delta\ln T/\Delta\ln N=2$ dan $N$ berkurang menjadi setengah? (jawaban: $T/T_0=0{,}5^2=0{,}25$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi distribusi Maxwell–Boltzmann tertermalisasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Diintegrasikan dengan lintasan PSD di Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan jebakan terlalu cepat sehingga $\eta$ jatuh di bawah 4 dan molekul terbuang tanpa mendingin.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Evaporasi dan Kepadatan Fase-Ruang (PSD)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keberhasilan pendinginan melalui kenaikan $\text{PSD}=n\lambda_{\text{dB}}^3$ terhadap penurunan jumlah molekul $N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efisiensi evaporasi $\xi=-\frac{\ln(\text{PSD}_f/\text{PSD}_i)}{\ln(N_f/N_i)}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Target degenerasi Fermi $T/T_F<1$ atau kondensasi Bose–Einstein (BEC) molekul $n\lambda_{\text{dB}}^3\ge 2{,}612$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\xi=-\frac{\ln(\text{PSD}_f/\text{PSD}_i)}{\ln(N_f/N_i)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot $\log(\text{PSD})$ terhadap $\log(N)$; kemiringan curam ($\xi>3$) menandakan evaporasi sangat efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $N$ turun $10\times$ namun PSD naik $1000\times$, maka $\xi=-\ln(1000)/\ln(0{,}1)=3{,}0$ [S1]. Latihan: berapa kenaikan PSD bila $\xi=2{,}0$ dan $N$ turun dari $10^4$ ke $10^3$? (jawaban: naik $100\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hilang latar satu-benda dari gas sisa vakum membatasi waktu evaporasi maksimum.</p>
  <h4>Keterkaitan</h4>
  <p>Indikator keberhasilan menuju Bab 10 (degenerasi kuantum).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan penurunan suhu $T$ tanpa memeriksa apakah PSD ikut meningkat.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Evaporasi 3D vs 2D untuk Molekul Polar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemampatan ke lapisan 2D menekan tumbukan <em>head-to-tail</em> yang merusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan efek sudut polarisasi dipol terhadap tanda interaksi $V_{dd}\propto 1-3\cos^2\theta$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tumbukan <em>side-by-side</em> ($\theta=90^\circ$, tolak-menolak) vs <em>head-to-tail</em> ($\theta=0^\circ$, tarik-menarik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\theta=90^\circ$: $1-3\cos^2(90^\circ)=+1$ (tolak-menolak) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyalakan medan listrik statis tegak lurus bidang lapisan 2D untuk memaksa semua dipol sejajar sumbu normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kisi 1D (<em>pancake</em> 2D) dengan rasio aspek kuat dan dipol tegak lurus, laju tumbukan inelastis dapat ditekan lebih dari satu orde besar [S1]. Latihan: pada sudut ajaib berapa $V_{dd}=0$? (jawaban: $\cos^2\theta=1/3\implies\theta\approx 54{,}7^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tumbukan <em>tunneling</em> antar-lapisan muncul bila kisi optik terlalu dangkal.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka konsep perisai tumbukan penuh di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan medan listrik sejajar bidang 2D sehingga mempercepat kehilangan molekul.</p>
  </details>
  <details>
  <summary><h3>E. Efek Pemanasan Anti-Evaporasi dan Batas Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana kehilangan partikel terdingin di pusat jebakan (tempat $n$ tertinggi) justru memanaskan sisa awan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang laju vakum latar $\Gamma_{\text{bg}}$ untuk kelangsungan evaporasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan kerapatan $n(r)$ pada potensial harmonik; waktu hidup vakum $\tau_{\text{vac}}\gtrsim 10$ s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pemanasan anti-evaporasi: $\dot{T}/T\propto +\frac{1}{4}\beta_{\text{in}}\langle n\rangle$ (jebakan harmonik 3D) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur waktu hidup eksponensial satu-benda pada kerapatan sangat rendah untuk memastikan tekanan UHV memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\tau_{\text{vac}}=20$ s dan seluruh lintasan evaporasi berlangsung selama $2$ s, maka kehilangan latar hanya $1-e^{-0{,}1}\approx 9{,}5\%$ [S1]. Latihan: berapa $\tau_{\text{vac}}$ minimum agar rugi latar $<20\%$ dalam evaporasi 1 s? (jawaban: $\approx 4{,}5$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Jebakan datar (<em>box trap</em>) mengurangi pemusatan kerapatan dibanding harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8 sebelum perisai Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua kehilangan dua-benda otomatis mendinginkan sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perisai Tumbukan: Listrik Statis dan Gelombang Mikro</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik mutakhir untuk menciptakan penghalang tolak-menolak buatan di antara molekul polar guna menghentikan kehilangan dua-benda.</p>
  <details>
  <summary><h3>A. Perisai Medan Listrik Statis (DC Shielding)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pergeseran tingkat rotasi Stark (Förster resonance) antara $|0,0\rangle+|1,0\rangle$ dan $|0,0\rangle+|0,0\rangle$ untuk membangkitkan tolakan $1/r^3$ [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kekuatan medan kritis $E_c$ agar pasangan $|1,0\rangle+|1,0\rangle$ berpotensial tolak-menolak [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Parameter tak berdimensi $dE/B_0$; pergeseran Stark kuadratik; pasangan kanal $|J=1,m_J=0\rangle$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{kritis}}\sim \frac{B_0}{d}$ (praktis $dE/B_0\approx 3{,}2\text{–}3{,}8$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $B_0$ ke Joule dan $d$ ke C·m, lalu bagi untuk estimasi medan kV/cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul KRb ($d=0{,}57$ D, $B_0/h=1{,}11$ GHz) memiliki skala $B_0/d\approx 3{,}8$ kV/cm; perisai optimal muncul di sekitar $E\approx 12{,}5$ kV/cm [S1]. Latihan: berapa faktor penurunan $\beta_{\text{in}}$ yang umum dicapai pada perisai DC? (jawaban: hingga 10–100 kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku optimal pada molekul dengan energi rotasi $B_0$ cukup kecil agar $E$ tak memicu percikan vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif bebas-elektroda dibahas di Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang elektroda tegangan tinggi tanpa membatasi jarak aman celah vakum.</p>
  </details>
  <details>
  <summary><h3>B. Perisai Gelombang Mikro (Microwave Shielding)</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan keadaan terbalut (<em>dressed state</em>) dengan medan gelombang mikro berpolarisasi sirkular $\sigma^+$ yang di-detune biru di atas transisi $J=0\to 1$ [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan perisai gelombang mikro bagi molekul ringan dan berat tanpa elektroda DC tegangan tinggi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Detuning biru $\Delta>0$; frekuensi Rabi $\Omega$; rasio $\Omega/\Delta$; penghalang tolak-menolak efektif $1/r^3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta=f_{\text{mw}}-f_{0\to 1}>0$; $R_{\text{eff}}\propto\left(\frac{d^2}{\hbar\Delta}\right)^{1/3}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih polarisasi sirkular murni ($\sigma^+$) dan pastikan kebocoran komponen $\sigma^-$ dan $\pi$ minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada NaCs ($f_{0\to 1}\approx 3{,}5$ GHz), perisai $\sigma^+$ dengan $\Delta=10$ MHz dan $\Omega=2\pi\times 8$ MHz mendorong rasio $\gamma=\Gamma_{\text{el}}/\Gamma_{\text{in}}>1000$ [S2]. Latihan: mengapa detuning merah ($\Delta<0$) justru merugikan? (jawaban: memicu tarik-menarik <em>anti-shielding</em> dan mempercepat kehilangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Kebocoran polarisasi eliptik kecil menurunkan tinggi penghalang.</p>
  <h4>Keterkaitan</h4>
  <p>Memungkinkan pendinginan ke BEC molekul di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan antena gelombang mikro linear untuk perisai isotropik.</p>
  </details>
  <details>
  <summary><h3>C. Tumbukan Tiga-Benda di Rezim Perisai</h3></summary>
  <p><strong>Catatan:</strong> Membahas munculnya kehilangan tiga-benda baru ketika tolakan dua-benda membuat molekul memiliki keadaan terikat lemah <em>field-linked</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantau orde kehilangan dari plot $n(t)$ (dua-benda vs tiga-benda) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan <em>field-linked tetramer</em> (pasangan dua dimer); laju hilang tiga-benda $K_3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{dn}{dt}=-\beta_2 n^2-K_3 n^3$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan regresi pada kurva peluruhan kerapatan untuk memisahkan koefisien $\beta_2$ dan $K_3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\beta_2$ berhasil ditekan $100\times$ menjadi $10^{-12}\ \text{cm}^3/\text{s}$, maka kehilangan $K_3 n^3$ mulai mendominasi saat $n>10^{13}\ \text{cm}^{-3}$ [S1]. Latihan: bagaimana cara mengurangi $K_3$ saat merancang perisai ganda? (jawaban: gunakan detuning/medan yang menghindari resonansi tetramer).</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena perisai ganda berada di garis depan riset.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas kerapatan tertinggi pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi $K_3 n^3$ saat menaikkan kerapatan sampel.</p>
  </details>
  <details>
  <summary><h3>D. Perisai Optik dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perisai gelombang mikro/DC dengan ide perisai laser optik yang sering terganggu peluruhan spontan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai rasio laju hamburan foton spontan terhadap waktu hidup sampel [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Detuning besar $\Delta_{\text{opt}}$; peluruhan spontan $\Gamma_e$; energi ikat perisai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Gamma_{\text{sc}}=\Gamma_e\frac{\Omega^2}{4\Delta_{\text{opt}}^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\Gamma_{\text{sc}}^{-1}$ dengan waktu evaporasi beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\Gamma_{\text{sc}}=5\ \text{s}^{-1}$, sampel akan terpanaskan dalam 0,2 s sebelum evaporasi selesai [S2]. Latihan: mengapa perisai gelombang mikro tidak mengalami hamburan spontan berarti? (jawaban: karena $\Gamma_e\propto\omega^3$ amat kecil di pita GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan perbandingan agar pembaca memahami pilihan teknologi terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan teknik perisai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perisai optik mudah diterapkan pada semua molekul polar.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan Evaporasi Berperisai hingga Rezim Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rumus $\gamma$ tinggi ($>500$) ke dalam lintasan penurunan jebakan untuk mencapai $T/T_F<0{,}2$ atau BEC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suhu Fermi $T_F$ untuk gas molekul fermionik 3D [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Energi Fermi $E_F=\hbar\bar{\omega}(6N)^{1/3}$; suhu kritis BEC $k_B T_c=0{,}94\hbar\bar{\omega}N^{1/3}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_F=\frac{\hbar\bar{\omega}}{k_B}(6N)^{1/3}$; $T_c=\frac{0{,}94\hbar\bar{\omega}}{k_B}N^{1/3}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan frekuensi jebakan rata-rata geometrik $\bar{\omega}=(\omega_x\omega_y\omega_z)^{1/3}$ dan jumlah molekul $N$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $N=10^4$ molekul fermionik dalam jebakan $\bar{\omega}=2\pi\times 100$ Hz memiliki $T_F\approx 188$ nK; suhu $T=50$ nK sudah berada di $T/T_F\approx 0{,}27$ [S1]. Latihan: berapa $T_c$ jika $N=10^3$ boson pada jebakan yang sama? (jawaban: $\approx 45$ nK).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek interaksi dipolar kuat sedikit menggeser $T_c$ dari rumus gas ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $(6N)^{1/3}$ untuk gas boson (seharusnya $0{,}94 N^{1/3}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gas Molekul Degenerat: Fermi dan Bose</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tanda-tanda eksperimental tercapainya degenerasi kuantum pada gas molekul polar serta fenomena kolektifnya.</p>
  <details>
  <summary><h3>A. Gas Fermi Degenerat (DFG) Molekul Polar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tekanan degenerasi Pauli dan pelebaran distribusi momentum dibanding hukum Maxwell–Boltzmann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan profil densitas Thomas–Fermi dari Gaussian klasik pada $T/T_F<0{,}3$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio fugacity $z=e^{\mu/(k_B T)}$; energi rata-rata per partikel $\frac{3}{5}E_F$ pada $T\to 0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $T\to 0$: $E/N=\frac{3}{5}k_B T_F$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fit profil ekspansi <em>time-of-flight</em> dengan fungsi polilogaritma Fermi–Dirac dibanding Gaussian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk KRb pada $T/T_F=0{,}3$, ukuran awan di pusat sedikit lebih besar dan lebih datar ketimbang fit Gaussian ekor luar [S1]. Latihan: berapa energi rata-rata pada $T=0$ bila $T_F=200$ nK? (jawaban: setara $120$ nK).</p>
  <h4>Batas Cakupan</h4>
  <p>Gas fermion polar yang kuat juga menunjukkan deformasi permukaan Fermi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10.B (BEC).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu gas fermionik jauh di bawah $T_F$ dengan fit Gaussian murni sehingga suhu terbaca terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Kondensat Bose–Einstein (BEC) Molekul Polar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan distribusi bimodal (puncak kondensat tajam + latar termal) saat $T<T_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi kondensat $N_0/N=1-(T/T_c)^3$ pada pendekatan gas ideal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang koherensi; distribusi bimodal; stabilisasi oleh tolakan dipolar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{N_0}{N}=1-\left(\frac{T}{T_c}\right)^3$ ($T<T_c$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fraksi kondensat dari suhu terukur $T$ dan suhu kritis $T_c$ hasil perhitungan Bab 9.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T/T_c=0{,}5$, fraksi kondensat ideal adalah $1-0{,}125=87{,}5\%$ [S1]. Latihan: pada rasio $T/T_c$ berapa tepat 50% molekul berada di kondensat? (jawaban: $0{,}5^{1/3}\approx 0{,}794$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek interaksi dipolar mengubah rasio aspek ekspansi awan kondensat.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar fase eksotis di Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak tajam tanpa pengecekan rasio aspek sudah membuktikan BEC.</p>
  </details>
  <details>
  <summary><h3>C. Tetesan Kuantum dan Supersolid Dipolar</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung sekilas kompetisi antara tarik-menarik dipolar dan koreksi fluktuasi kuantum Lee–Huang–Yang (LHY).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan skala panjang dipolar $a_{dd}$ terhadap panjang hamburan $a_s$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Parameter $\varepsilon_{dd}=a_{dd}/a_s$; stabilitas saat $\varepsilon_{dd}<1$ vs rezim tetesan $\varepsilon_{dd}>1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_{dd}=\frac{m d^2}{12\pi\varepsilon_0\hbar^2}$; $\varepsilon_{dd}=\frac{a_{dd}}{a_s}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $a_{dd}$ dari massa dan momen dipol molekul lalu bandingkan dengan $a_s$ yang terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul polar berdipol kuat memiliki $a_{dd}$ hingga ribuan $a_0$ (jauh melampaui atom lantanida seperti Dy/Er $\sim 130\ a_0$) [S1]. Latihan: jika $d$ digandakan, berapa kali lipat $a_{dd}$? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Topik lanjut; hanya diperkenalkan sebagai jembatan riset mutakhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 ke simulasi kuantum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka gas dipolar selalu kolaps saat $a_{dd}>a_s$ (mengabaikan stabilisasi LHY).</p>
  </details>
  <details>
  <summary><h3>D. Deformasi Permukaan Fermi dan Gelombang Suara</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana interaksi dipol–dipol anisotropik memanjangkan distribusi momentum fermion searah sumbu dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besarnya perubahan rasio aspek momentum secara kualitatif–kuantitatif [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio aspek $AR=\sigma_z/\sigma_x$; ketergantungan pada orientasi medan listrik $\mathbf{E}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta AR\propto n^{1/3}\frac{m d^2}{4\pi\varepsilon_0\hbar^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar arah medan listrik $90^\circ$ lalu bandingkan perubahan bentuk awan <em>time-of-flight</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat dipol diarahkan sepanjang sumbu $z$, awan momentum memanjang di sepanjang $z$ sekitar 2–5% dibanding nilai isotropik [S1]. Latihan: apa yang terjadi bila polarisasi dipol diputar ke sumbu $x$? (jawaban: arah pemanjangan ikut berpindah ke sumbu $x$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada pengamatan non-interferometrik standar.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti fisis langsung interaksi dipolar jarak jauh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan deformasi awan hanya dengan ketidaksimetrian lensa pencitraan.</p>
  </details>
  <details>
  <summary><h3>E. Efek Tumbukan Reaktif di Bawah Suhu Fermi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penekanan laju reaksi dua-benda akibat tekanan degenerasi Pauli di $T\ll T_F$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan laju hilang $\beta(T)$ pada $T/T_F=0{,}2$ vs $T/T_F=1{,}0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skala Wigner gelombang-$p$: $\beta\propto T$ (klasik) melambat menuju nilai jenuh Fermi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasik ($T\gg T_F$): $\beta_p\propto T$; Fermi ($T\ll T_F$): energi tumbukan dikunci $\sim E_F$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur laju hilang awal saat suhu diturunkan melintasi $T_F$ pada kerapatan tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di rezim klasik gelombang-$p$, menurunkan suhu $5\times$ menurunkan $\beta$ sebesar $5\times$, tetapi di bawah $T_F$ laju jenuh karena momentum minimum $\sim p_F$ [S1]. Latihan: mengapa reaksi kimia masih terjadi di $T=0$ bagi fermion polar tanpa perisai? (jawaban: momentum Fermi $p_F>0$ tetap cukup menembus sedikit penghalang gelombang-$p$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada molekul reaktif tanpa perisai DC/mikro.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju kimia ultradingin Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mendekati $T=0$ otomatis menghentikan semua reaksi kimia fermion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Molekul dalam Kisi Optik dan Pinset Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengurungan array molekul polar tunggal secara tertib dalam kisi optik maupun optical tweezers.</p>
  <details>
  <summary><h3>A. Kisi Optik 3D dan Model Hubbard Diperluas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan suku interaksi tetangga terdekat $V\,n_i n_j$ di luar interaksi di-situs $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter loncatan $J$ dan energi dipolar tetangga terdekat $V$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian Extended Hubbard; rasio $V/J$; jarak kisi $d_{\text{kisi}}=\lambda/2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H=-J\sum_{\langle i,j\rangle}c_i^\dagger c_j+V\sum_{\langle i,j\rangle}n_i n_j$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V$ dari rumus $V_{dd}(d_{\text{kisi}})$ pada Bab 1.E dan bandingkan dengan $J$ pada kedalaman kisi $V_0/E_R$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\lambda=1064$ nm, $d_{\text{kisi}}=532$ nm; bila $V/h=200$ Hz dan $J/h=20$ Hz, maka $V/J=10$ (rezim interaksi kuat) [S1]. Latihan: jika kedalaman kisi dinaikkan agar $J/h=2$ Hz, berapa $V/J$? (jawaban: $100$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan suku tetangga kedua ($V/8$).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi simulasi kuantum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jarak kisi sama dengan $\lambda$ (seharusnya $\lambda/2$ untuk gelombang berdiri).</p>
  </details>
  <details>
  <summary><h3>B. Pinset Optik (Optical Tweezers) untuk Molekul Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua atom tunggal dari pinset berbeda menjadi tepat satu molekul polar di satu pinset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran pinggang fokus $w_0$ dan kedalaman jebakan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bukaan numerik (NA); batas difraksi $w_0\approx\lambda/(\pi\cdot\text{NA})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_0\approx\frac{\lambda}{\pi\cdot\text{NA}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih objektif mikroskop NA tinggi (mis. $0{,}6$–$0{,}8$) untuk membentuk bintik fokus sub-mikrometer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lensa NA $=0{,}65$ pada $\lambda=810$ nm menghasilkan $w_0\approx 0{,}40\ \mu\text{m}$ [S2]. Latihan: berapa rasio $w_0$ jika $\lambda$ dipendekkan menjadi 532 nm pada NA sama? (jawaban: $0{,}26\ \mu\text{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek aberasi sferis kaca vakum harus dikompensasi pada desain objektif.</p>
  <h4>Keterkaitan</h4>
  <p>Platform utama gerbang kuantum dua-qubit Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pinset optik standar bisa menjebak dua molekul di $100$ nm tanpa batas difraksi.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Magic Wavelength untuk Koherensi Rotasi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyetel panjang gelombang atau sudut polarisasi laser jebakan sehingga polarisabilitas $|J=0\rangle$ dan $|J=1\rangle$ tepat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih pergeseran Stark diferensial $\Delta\alpha\,I/(2\varepsilon_0 c)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sudut ajaib $\theta_m=54{,}7^\circ$ antara polarisasi laser dan medan magnet $B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\alpha(\theta)=\Delta\alpha_0\frac{3\cos^2\theta-1}{2}=0\implies\theta_m\approx 54{,}7^\circ$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar pelat setengah-gelombang laser jebakan hingga lebar garis Ramsey rotasi mencapai nilai maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di luar sudut ajaib, beda polarisabilitas 10% pada jebakan $100\ \mu\text{K}$ memicu pergeseran $200$ kHz; pada sudut ajaib pergeseran jatuh di bawah puluhan Hz [S1]. Latihan: berapa nilai $3\cos^2(54{,}7^\circ)-1$? (jawaban: $\approx 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fluktuasi daya laser tetap memengaruhi dekoherensi melalui efek hiperpolarisabilitas orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat qubit rotasi tahan lama di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelaraskan polarisasi laser sejajar medan magnet saat membutuhkan koherensi rotasi panjang.</p>
  </details>
  <details>
  <summary><h3>D. Pencitraan Fluoresensi vs Pencitraan Destruktif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pembacaan STIRAP-terbalik ke atom vs pencitraan langsung pada molekul dengan <em>repumper</em> terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efisiensi deteksi total $\eta_{\text{det}}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pengumpulan foton NA tinggi; efisiensi kuantum kamera EMCCD/sCMOS; rasio sinyal-ke-derau (SNR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{koleksi}}=\frac{1-\cos\theta_{\text{NA}}}{2}\approx\frac{\text{NA}^2}{4}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk molekul yang tidak punya siklus tertutup, gunakan STIRAP terbalik + pencitraan atom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lensa NA $=0{,}6$ mengumpulkan sekitar $\approx 9\%$ foton total (sudut ruang $4\pi$) [S2]. Latihan: berapa efisiensi deteksi molekul bila STIRAP balik 90% dan deteksi atom 98%? (jawaban: $88{,}2\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pencitraan langsung berkembang pesat pada molekul tipe CaF/SrF.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pembacaan simulasi kuantum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua molekul bialkali dapat dicitrakan fluoresensi langsung tanpa STIRAP balik.</p>
  </details>
  <details>
  <summary><h3>E. Perpindahan Koheren dan Pengaturan Ulang Array</h3></summary>
  <p><strong>Catatan:</strong> Menggeser pinset optik berisi molekul menggunakan <em>acousto-optic deflector</em> (AOD) untuk mengisi celah kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas percepatan geser agar molekul tidak memanas ke tingkat vibrasi jebakan lebih tinggi [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Parameter pemanasan adiabatik; waktu gerak $\tau_{\text{gerak}}$; pengisian cacat nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_{\max}\ll \omega_{\text{trap}} \sqrt{\frac{\hbar\omega_{\text{trap}}}{m}}$ (estimasi orde) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan profil gerak <em>minimum-jerk</em> dibanding kecepatan konstan yang memicu lonjakan awal/akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggeser molekul sejauh $10\ \mu\text{m}$ dalam $1$ ms membutuhkan kecepatan rata-rata $1$ cm/s, jauh di bawah laju gerak osilator jebakan [S2]. Latihan: berapa peluang seluruh array 10 situs penuh jika tiap situs terisi independen $0{,}90$? (jawaban: $0{,}90^{10}\approx 34{,}9\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tumbukan molekul jika dua pinset berpotongan saat digeser.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 ke Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser pinset terlalu mendadak dengan profil kotak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengendalian Keadaan Rotasi, Vibrasi, dan Hiperhalus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara memanipulasi derajat kebebasan internal molekul secara koheren menggunakan gelombang mikro dan laser.</p>
  <details>
  <summary><h3>A. Qubit Rotasi J=0 dan J=1</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pasangan qubit berbasis keadaan rotasi molekul polar untuk penyimpanan informasi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi Rabi transisi gelombang mikro dari momen dipol $d$ dan amplitudo medan $E_{\text{mw}}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Elemen matriks dipol $\langle 1,0|\hat{d}_z|0,0\rangle=d/\sqrt{3}$; durasi pulsa $\pi$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Omega=\frac{d E_{\text{mw}}}{\sqrt{3}\,\hbar}$; $t_\pi=\frac{\pi}{\Omega}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $d$ (C·m) dan $E_{\text{mw}}$ (V/m) untuk menentukan lama pulsa $\pi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $d=1$ D dan $\Omega=2\pi\times 50$ kHz, durasi pulsa $\pi$ adalah $t_\pi=10\ \mu\text{s}$ [S2]. Latihan: berapa lama pulsa $\pi/2$ (superposisi 50:50)? (jawaban: $5{,}0\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kebocoran ke subtingkat $m_J=\pm 1$ ditekan oleh medan magnet/listrik pemisah.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar interaksi <em>spin-exchange</em> Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1/\sqrt{3}$ dari koefisien Clebsch–Gordan.</p>
  </details>
  <details>
  <summary><h3>B. Interferometri Ramsey dan Waktu Koherensi T2*</h3></summary>
  <p><strong>Catatan:</strong> Mengukur laju dekoherensi qubit rotasi menggunakan urutan pulsa $\pi/2$–tunda–$\pi/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan $T_2^*$ dari peluruhan kontras frinji Ramsey [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Peluruhan inhomogen $T_2^*$; <em>spin echo</em> ($T_2$); sumber derau (Stark AC, medan $B/E$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{|1\rangle}(t)=\frac{1}{2}\left[1-C_0 e^{-(t/T_2^*)^2}\cos(2\pi\delta t)\right]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kontras terhadap waktu tunda $t$ dan terapkan pulsa pembalik $\pi$ di tengah ($t/2$) untuk mengeliminasi pergeseran statis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila frinji Ramsey kehilangan setengah kontras pada $t=100$ ms dengan pulsa <em>echo</em>, maka koherensi memori sangat layak untuk ratusan gerbang $\sim 100\ \mu\text{s}$ [S1]. Latihan: jika waktu gerbang $0{,}5$ ms dan $T_2=50$ ms, berapa rasio $T_2/t_{\text{gerbang}}$? (jawaban: $100$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pergeseran frekuensi akibat interaksi dipol antar-molekul itu sendiri menghasilkan peluruhan terukur.</p>
  <h4>Keterkaitan</h4>
  <p>Alat diagnosis kunci sebelum simulasi kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $T_2^*$ (tanpa echo) dengan $T_2$ intrinsik.</p>
  </details>
  <details>
  <summary><h3>C. Manipulasi Keadaan Hiperhalus sebagai Memori Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tingkat hiperhalus inti di $J=0$ yang hampir kebal terhadap derau medan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sensitivitas pergeseran Zeeman diferensial [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Transisi dua-foton gelombang mikro; waktu hidup detik–menit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E_Z=\Delta\mu_I B$ ($\mu_I\sim\mu_N\approx\mu_B/1836$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan informasi dari qubit rotasi ($J=0,1$) ke pasangan hiperhalus saat tidak sedang berinteraksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena magneton inti $\sim 1836\times$ lebih kecil dari magneton Bohr, sensitivitas derau medan magnet jatuh tiga orde besar [S1]. Latihan: berapa orde besar penurunan sensitivitas derau magnetik pada spin inti? (jawaban: $\sim 10^3\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kecepatan gerbang langsung antar-spin inti lebih lambat sehingga memakai rotasi sebagai perantara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur memori Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transisi hiperhalus di $J=0$ tetap memiliki interaksi dipol listrik kuat.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Orientasi Dipol dalam Medan Listrik Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai ekspektasi momen dipol laboratorium $\langle d_z\rangle/d$ sebagai fungsi $dE/B_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai seberapa besar fraksi dipol maksimum yang sudah terpolarisasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pencampuran rotasi $|0,0\rangle$ dengan $|1,0\rangle,|2,0\rangle$; polarisasi parsial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan lemah ($dE\ll B_0$): $\frac{\langle d_z\rangle}{d}\approx\frac{dE}{3B_0}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $dE/B_0$ untuk medan lemah; pada medan kuat ($dE\gg B_0$), polarisasi mendekati $1-1/\sqrt{2dE/B_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $dE/B_0=0{,}3$, maka polarisasi laboratorium baru $\langle d_z\rangle/d\approx 0{,}10$ (10% dipol penuh) [S1]. Latihan: berapa $dE/B_0$ yang diperlukan dalam pendekatan linear agar tercapai ~20% polarisasi? (jawaban: $\approx 0{,}6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan linear gagal di atas $dE/B_0\gtrsim 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Input perhitungan kuat interaksi Ising $V$ pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $d$ permanen penuh pada perhitungan interaksi saat medan listrik masih lemah.</p>
  </details>
  <details>
  <summary><h3>E. Urutan Pulsa Komposit dan Penekanan Kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan urutan pulsa komposit untuk menoleransi ketidakseragaman daya gelombang mikro di sepanjang array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sensitivitas kesalahan pulsa tunggal $\pi$ terhadap pulsa komposit sederhana [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ralat amplitudo $\epsilon$; urutan CORPSE/XY8 untuk <em>dynamical decoupling</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat populasi pulsa $\pi$ biasa: $P_{\text{galat}}\approx\frac{\pi^2}{4}\epsilon^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas kesalahan pulsa untuk riak amplitudo $\epsilon=5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\epsilon=0{,}05$, galat pulsa $\pi$ biasa adalah $0{,}25\pi^2(0{,}0025)\approx 0{,}0062$ (0,62%) [S2]. Latihan: jika $\epsilon$ ditekan menjadi 1%, berapa galatnya? (jawaban: $\approx 0{,}025\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pulsa komposit memakan durasi lebih panjang sehingga menuntut $T_2$ memadai.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum aplikasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan daya terus-menerus menghilangkan kebutuhan kalibrasi $\epsilon$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Simulasi Kuantum dan Komputasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana interaksi dipol–dipol molekul ultradingin mewujudkan model magnet kuantum dan gerbang entanglement.</p>
  <details>
  <summary><h3>A. Model Spin Dipolar XY tanpa Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dua tingkat rotasi $|\downarrow\rangle=|0,0\rangle$ dan $|\uparrow\rangle=|1,0\rangle$ menjadi spin-1/2 yang saling bertukar eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju pertukaran spin $J_\perp$ antara dua molekul pada jarak $r$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian XY; pertukaran eksitasi dipol–dipol resonan; jarak $r$ dan sudut $\theta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H_{XY}=\sum_{i<j}\frac{J_\perp(1-3\cos^2\theta_{ij})}{2r_{ij}^3}(S_i^+ S_j^- + S_i^- S_j^+)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $J_\perp/(2h)=d^2/(12\pi\varepsilon_0 h r^3)$ untuk menentukan kecepatan dinamika <em>many-body</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk KRb ($d=0{,}57$ D) di kisi $r=532$ nm, kekuatan tukar spin adalah $\sim 50$–$100$ Hz (skala waktu $10$–$20$ ms) [S1]. Latihan: jika jarak dipotong setengah menjadi $266$ nm, berapa skala waktunya? (jawaban: $\sim 1{,}25$–$2{,}5$ ms, lebih cepat $8\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidaksempurnaan pengisian kisi menghasilkan gangguan acak (<em>disorder</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira interaksi pertukaran spin memerlukan medan listrik statis besar.</p>
  </details>
  <details>
  <summary><h3>B. Model Ising dan XXZ dengan Medan Listrik Statis</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan suku $J_z S_i^z S_j^z$ dengan mempolarisasi kedua keadaan rotasi di dalam medan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio anisotropi $J_z/J_\perp$ sebagai fungsi medan listrik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian XXZ; pergeseran Ising $V_{dd}\propto (\mu_\uparrow-\mu_\downarrow)^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H_{XXZ}=\sum_{i<j}\frac{1-3\cos^2\theta_{ij}}{r_{ij}^3}\left[J_z S_i^z S_j^z+\frac{J_\perp}{2}(S_i^+ S_j^- + \text{h.c.})\right]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur $E$ untuk memilih titik isotropik Heisenberg ($J_z=J_\perp$) atau titik Ising murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengubah $E$, simulasi dapat memetakan diagram fase dari magnet XY ke antiferomagnet Ising pada satu perangkat yang sama [S1]. Latihan: apa yang terjadi bila $\theta_{ij}=54{,}7^\circ$? (jawaban: interaksi antar dua situs tertentu mati).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas oleh kestabilan medan listrik agar tidak menggeser resonansi terlalu cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan model XY di Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio $J_z/J_\perp$ bernilai tetap untuk semua besar medan listrik.</p>
  </details>
  <details>
  <summary><h3>C. Pembentukan Entanglement dan Gerbang iSWAP</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu evolusi untuk menghasilkan keadaan Bell maksimal terbelit di antara dua molekul dalam pinset optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu gerbang $t_{\text{iSWAP}}$ dari laju kopling $J_{\text{int}}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan Bell $(|\uparrow\downarrow\rangle+i|\downarrow\uparrow\rangle)/\sqrt{2}$; fidelitas gerbang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\\text{iSWAP}}=\frac{h}{4 J_{\\text{int}}}$ (atau $\pi/(2\Omega_{\text{int}})$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $t_{\text{iSWAP}}$ dengan waktu koherensi $T_2$ untuk memperkirakan batas galat dekoherensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk interaksi dipolar $J_{\text{int}}/h=250$ Hz, waktu gerbang iSWAP adalah $t=1/(4\times 250)=1{,}0$ ms [S1]. Latihan: berapa fidelitas kasar jika $T_2=50$ ms? (jawaban: $\approx 1-t/T_2=98\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gerak termal residu di pinset memicu variasi jarak $r$ dan mengurangi fidelitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan potensi komputasi kuantum molekul polar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1/4$ pada konversi $J_{\text{int}}$ ke $t_{\text{iSWAP}}$.</p>
  </details>
  <details>
  <summary><h3>D. Pengamatan Dinamika Non-Keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Mencirikan penyebaran korelasi spin pasca-<em>quench</em> global di dalam kisi 2D atau 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur laju pertumbuhan korelasi sebagai uji komputasi klasik sulit [S1].</p>
  <h4>Poin bahasan</h4>
  <p><em>Quench</em> dari keadaan terpolarisasi penuh; kontras Ramsey kolektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{ij}(t)=\langle S_i^z(t)S_j^z(t)\rangle-\langle S_i^z(t)\rangle\langle S_j^z(t)\rangle$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan <em>quench</em> cepat menggunakan pulsa $\pi/2$ lalu ukur evolusi kontras di berbagai waktu $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluruhan kontras Ramsey kolektif lebih cepat pada kerapatan kisi lebih tinggi akibat penguatan interaksi dipolar $1/r^3$ [S1]. Latihan: bagaimana membedakan dekoherensi dari dinamika <em>many-body</em>? (jawaban: gunakan variasi kerapatan $n$ atau pulsa <em>dynamical decoupling</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek cacat situs kosong membatasi ukuran domain koheren.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh eksperimen simulasi kuantum nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua peluruhan kontras adalah derau eksternal.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan Skala dan Perbandingan Platform Qubit</h3></summary>
  <p><strong>Catatan:</strong> Menilai keunggulan komparatif molekul polar (memori lama, interaksi kontinu) dibanding qubit atom Rydberg dan ion terjebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan waktu koherensi, jarak, dan laju gerbang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tipe interaksi ($1/r^3$ dipolar vs $1/r^6$ Rydberg); waktu hidup keadaan dasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio figur kualitas: $Q=T_2/t_{\text{gerbang}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameter $Q$ untuk membandingkan platform secara objektif tanpa bias hype.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski interaksi molekul (kHz) lebih lambat daripada Rydberg (MHz), waktu koherensi keadaan dasar molekul (detik) dapat menghasilkan $Q$ yang kompetitif [S1]. Latihan: platform mana yang paling alami untuk simulasi kontinu Hamiltonian XXZ tanpa gerbang digital? (jawaban: molekul polar di kisi optik).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka benchmark terus berkembang pesat tiap tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke aplikasi presisi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan laju gerbang mentah tanpa menormalkan terhadap $T_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kimia Ultradingin dan Pengukuran Presisi</h2></summary>
<p><strong>Catatan:</strong> Selain simulasi kuantum, molekul ultradingin membuka rezim reaksi kimia yang dikontrol sepenuhnya oleh keadaan kuantum dan uji fisika fundamental.</p>
  <details>
  <summary><h3>A. Kimia Kuantum Terkendali pada Energi Sub-Mikrokelvin</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pengaruh medan listrik, polarisasi, dan keadaan hiperhalus terhadap laju reaksi kimia $AB+AB\to A_2+B_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang eksotermis $\Delta E=D(A_2)+D(B_2)-2D(AB)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Reaksi eksotermik ($\Delta E>0$) vs endotermik ($\Delta E<0$); aturan seleksi paritas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E=D_0(A_2)+D_0(B_2)-2D_0(AB)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi ikat produk dan reaktan untuk menilai apakah reaksi terbuka secara termodinamika pada $T\to 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk KRb ($2\text{KRb}\to\text{K}_2+\text{Rb}_2$), selisih energi $\Delta E\approx +10\ \text{cm}^{-1}\approx +14$ K sehingga reaksi tetap eksotermik di suhu nK [S1]. Latihan: apakah $2\text{NaK}\to\text{Na}_2+\text{K}_2$ eksotermik? (jawaban: tidak, endotermik sehingga stabil secara kimia).</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi kompleks berumur panjang tetap dapat menyerap foton perangkap walau endotermik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali ke Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap molekul stabil secara kimia tidak bisa hilang akibat tumbukan dua-benda.</p>
  </details>
  <details>
  <summary><h3>B. Pencarian Momen Dipol Listrik Elektron (eEDM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa molekul polar berat (ThO, YbF, HfF$^+$) memiliki medan listrik internal raksasa ($\sim 10$–$80$ GV/cm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran energi $\Delta E=2 d_e E_{\text{eff}}$ sebagai batas uji simetri waktu (T) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas $|d_e|$; medan internal efektif $E_{\text{eff}}$; sensitivitas tembakan foton.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_{d_e}=\frac{\hbar}{2 E_{\text{eff}}\tau\sqrt{N}}$ (batas proyeksi kuantum) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan peran waktu koherensi $\tau$ yang panjang pada molekul dingin untuk menekan batas galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $E_{\text{eff}}=23$ GV/cm, $\tau=3$ s, dan $N=10^6$ pengukuran, sensitivitas teoretis mencapai orde $10^{-31}\ e\cdot\text{cm}$ [S1]. Latihan: jika waktu koherensi $\tau$ dinaikkan $4\times$, berapa kali lebih sensitif batas $|d_e|$? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fisis; detail eksperimen ion molekul berada di literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran molekul dingin pada fisika energi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan listrik laboratorium (kV/cm) langsung menggantikan $E_{\text{eff}}$ (GV/cm).</p>
  </details>
  <details>
  <summary><h3>C. Jam Molekuler dan Uji Variasi Konstanta mp/me</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan transisi vibrasi dasar ($v=0\to v'$) dalam kisi optik ajaib sebagai jam ultra-presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor kualitas $Q=f/\Delta f$ untuk jam vibrasi molekul [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas $\Delta f/f=K\,\Delta\mu/\mu$ ($\mu=m_p/m_e$); bebas pergeseran Doppler (<em>Lamb–Dicke</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta f_{\text{vibrasi}}\propto \mu^{-1/2}\implies \frac{\delta f}{f}=-\frac{1}{2}\frac{\delta\mu}{\mu}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sensitivitas transisi vibrasi molekul terhadap jam atom optik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisi vibrasi $f=50$ THz dengan lebar garis $\Delta f=1$ Hz memiliki $Q=5\times 10^{13}$ [S2]. Latihan: jika rasio $m_p/m_e$ berubah $10^{-16}$, berapa pergeseran frekuensi relatif transisi vibrasi? (jawaban: $-0{,}5\times 10^{-16}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Panjang waktu hidup vibrasi menuntut tekanan UHV tinggi dan perisai radiasi benda hitam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi utama molekul ultradingin.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jam atom optik memiliki sensitivitas tinggi langsung terhadap $m_p/m_e$.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Produk Reaksi dengan Ionisasi REMPI</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi spesies produk reaksi ultradingin ($A_2$, $B_2$, dan kompleks $A_2B_2$) menggunakan spektrometer massa waktu tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu terbang ion $t=L\sqrt{m/(2qV)}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi massa $m/\Delta m$; ionisasi selektif panjang gelombang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t=L\sqrt{\frac{m}{2qV}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa perbandingan waktu tiba produk ($A_2, B_2, A_2B_2$) terhadap reaktan ($AB$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $L=1$ m dan $V=1000$ V, ion $^{40}$K$_2^+$ tiba dalam $t\approx 20{,}4\ \mu\text{s}$ [S2]. Latihan: kapan ion kompleks K$_2$Rb$_2^+$ ($m=254$ u) tiba dibanding K$_2^+$ ($m=80$ u)? (jawaban: $\sqrt{254/80}\approx 1{,}78\times$ lebih lambat, $\approx 36{,}3\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ionisasi dapat memecah kompleks menjadi fragmen lebih kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Alat bukti langsung jalur reaksi Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal ion fragmen adalah spesies produk utama tanpa cek daya laser ionisasi.</p>
  </details>
  <details>
  <summary><h3>E. Efek Radiasi Benda Hitam (BBR) pada Waktu Hidup Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju eksitasi rotasi akibat foton termal 300 K yang membatasi waktu koherensi di ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai rasio laju absorpsi BBR terhadap waktu eksperimen [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rapat energi Planck pada $T=300$ K; panjang gelombang puncak $\sim 10\ \mu\text{m}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Gamma_{\text{BBR}}\propto\frac{d^2\omega^3}{\exp(\hbar\omega/k_B T)-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi rotasi/vibrasi terhadap $k_B T\approx 208\ \text{cm}^{-1}$ pada suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada molekul polar dengan transisi vibrasi rendah, waktu hidup BBR bisa terbatas $\sim 1$–$10$ s pada 300 K, namun memanjang drastis di lingkungan kriogenik 77 K [S2]. Latihan: berapa $k_B T/hc$ pada suhu 77 K? (jawaban: $\approx 53{,}5\ \text{cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan kriogenik menuntut desain jendela vakum khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju arsitektur laboratorium Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan radiasi inframerah dinding ruang vakum saat merancang eksperimen koherensi $>10$ s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Rancangan Sistem Laboratorium dan Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum subsistem utama mesin molekul ultradingin: ruang vakum UHV, kumparan magnet, elektroda DC, dan sistem laser.</p>
  <details>
  <summary><h3>A. Ruang Vakum Ultra-Tinggi (UHV) dan Jendela Optik</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem pompa ion/TSP dan bahan sel kaca kuarsa non-magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu hidup vakum dari tekanan $P$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan UHV ($\sim 10^{-11}$ Torr); bahan non-feromagnetik; pelapisan anti-pantul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_{\text{vac}}\approx\frac{1}{n_{\text{bg}}\sigma_{\text{bg}}v_{\text{bg}}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh flensa dan dudukan dekat sel kaca bebas dari baja feromagnetik agar tidak merusak medan Feshbach.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $P=10^{-11}$ Torr ($n_{\text{bg}}\approx 3{,}2\times 10^5\ \text{cm}^{-3}$), waktu hidup tumbukan latar umumnya mencapai $20$–$100$ s [S1]. Latihan: jika tekanan memburuk menjadi $10^{-10}$ Torr, berapa kira-kira waktu hidup baru? (jawaban: turun $10\times$, menjadi $2$–$10$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Panas dari <em>baking</em> sel kaca harus dibatasi agar pelapisan AR tidak rusak.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai baja tahan karat biasa yang sedikit magnetik tepat di sebelah sel kaca.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Kumparan Helmholtz dan Kestabilan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus dan lilitan yang diperlukan untuk mencapai medan 500–1000 G dengan riak $<10$ ppm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus medan pusat kumparan Helmholtz [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pendinginan air bertekanan; sensor arus <em>fluxgate</em>; umpan balik PID cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B=\left(\frac{4}{5}\right)^{3/2}\frac{\mu_0 N I}{R}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung disipasi panas $I^2 R_{\text{kawat}}$ dan siapkan laju alir air pendingin yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kumparan $N=100$ lilitan, $R=5$ cm, dan $I=35$ A menghasilkan $B\approx 630$ G [S1]. Latihan: bila $I$ dinaikkan $2\times$, berapa kali lipat panas Joule? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri aktual memerlukan koreksi ketebalan lilitan dan bias medan Bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kontrol resonansi Feshbach Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan catu daya laboratorium standar tanpa umpan balik eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Elektroda DC Internal dan Antena Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan susunan elektroda dalam vakum atau antena horn untuk perisai tumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kuat medan listrik di pusat sel $E\approx V/d$ dengan faktor geometri [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pengkondisian tegangan tinggi; kontrol homogenitas medan $\nabla E/E$; polarisasi $\sigma^+$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{pusat}}=\kappa\frac{V}{d}$ ($\kappa\approx 0{,}6\text{–}0{,}9$ faktor geometri) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pelat ITO transparan atau batang tipis tidak memblokir jalur laser MOT maupun pencitraan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak pelat $d=1$ cm dengan faktor $\kappa=0{,}8$ membutuhkan beda potensial $V=15{,}6$ kV untuk menghasilkan $E=12{,}5$ kV/cm [S1]. Latihan: berapa $V$ yang diperlukan bila jarak dipersempit ke $d=5$ mm? (jawaban: $7{,}8$ kV).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanasan RF/MW kecil di sel kaca dapat menyebabkan pergeseran posisi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perisai tumbukan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor geometri $\kappa$ sehingga medan aktual lebih rendah dari target.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Laser STIRAP dan Penguncian Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta distribusi laser pompa, Stokes, ODT, dan laser pendingin pada meja optik berperedam getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga kesamaan waktu dan penyelarasan spasial berkas di pusat awan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rongga referensi ULE; serat optik pemelihara polarisasi (PM fiber); modulator akusto-optik (AOM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tumpang tindih posisi: $\Delta x\ll w_0$ (mis. $\Delta x<5\ \mu\text{m}$ untuk $w_0=30\ \mu\text{m}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang AOM pada jalur kedua laser untuk membentuk bentuk pulsa STIRAP halus (Blackman/Gaussian).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa $5\ \mu\text{s}$ mudah dibentuk oleh AOM dengan waktu naik $\sim 100$ ns [S2]. Latihan: mengapa kedua berkas STIRAP sering dikirim lewat satu <em>dichroic mirror</em> dan PM fiber? (jawaban: agar stabil terhadap getaran arah dan selalu tumpang tindih).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan laser frekuensi berbeda jauh memerlukan kalibrasi daya berkala.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan berkas pompa dan Stokes berjalan di udara panjang tanpa penutup peredam arus udara.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Laser, Tegangan Tinggi, dan Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol K3 dasar untuk operasi laser Kelas 3B/4, catu daya kV, dan pemancar GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai jarak keselamatan dan prosedur <em>interlock</em> laboratorium [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kacamata pelindung OD sesuai $\lambda$; penahan tegangan tinggi; monitor kebocoran RF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar pengaman: $P_{\text{bocor,RF}}<1\ \text{mW/cm}^2$ di area kerja operator [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan <em>interlock</em> pintu, pembumian elektroda HV, dan label bahaya sebelum setiap pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum menyentuh feedthrough 15 kV, catu daya dimatikan, kabel dilepas, dan dihubung-tanahkan dengan tongkat pelepasan muatan. Latihan: mengapa kacamata laser 780 nm tidak melindungi dari laser ODT 1064 nm? (jawaban: lapisan filter penyerap berbeda pita panjang gelombang).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan edukatif umum; wajib merujuk SOP K3 institusi resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bab rekayasa laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap laser inframerah 1064 nm aman karena tidak terlihat oleh mata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Konseptual dan Studi Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kegagalan eksperimental dan kesalahan konsep yang paling umum dalam pembentukan molekul ultradingin.</p>
  <details>
  <summary><h3>A. Salah Urutan Pulsa atau Detuning pada STIRAP</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa efisiensi STIRAP jatuh ke nol atau merusak awan molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan gejala kehilangan karena detuning satu-foton vs dua-foton [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran Stark AC selama pulsa; urutan kontra-intuitif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat dua-foton: $\delta=(f_p-f_s)-E_b/h=0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai $\delta$ pada daya kecil dahulu untuk menghindari pelebaran pergeseran Stark AC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila puncak transfer bergeser $150$ kHz saat daya pompa dinaikkan, itu menandakan pergeseran Stark AC dari tingkat jauh [S2]. Latihan: apa yang terjadi bila pulsa pompa dinyalakan 2 $\mu$s sebelum pulsa Stokes? (jawaban: populasi dieksitasi ke $|e\rangle$ dan hilang via peluruhan spontan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada rezim koheren $\Omega\tau\gg 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnostik langsung Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimasi frekuensi di daya penuh tanpa menguji efek pergeseran Stark.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakcocokan Pusat Awan dan Pergeseran Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi masalah hilangnya pasangan atom A–B sebelum asosiasi akibat perbedaan rasio polarisabilitas/massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran gravitasi berbeda $\Delta z=g(\omega_A^{-2}-\omega_B^{-2})$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi jebakan $\omega\propto\sqrt{\alpha/m}$; kompensasi gradien magnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$z_{\text{sag}}=-\frac{g}{\omega_z^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta z$ dua spesies atom dan bandingkan dengan jari-jari awan $\sigma_z$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega_A=2\pi\times 80$ Hz dan $\omega_B=2\pi\times 100$ Hz, selisih sag adalah $\Delta z=9{,}81(1/(503)^2-1/(628)^2)\approx 13{,}9\ \mu\text{m}$ [S1]. Latihan: bila ukuran awan $\sigma_z=8\ \mu\text{m}$, apakah dua awan masih tumpang tindih baik? (jawaban: tidak, sudah terpisah $\approx 1{,}7\sigma_z$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak signifikan di dalam kisi optik vertikal rapat.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnostik langsung Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua spesies atom otomatis memiliki pusat massa sama di dalam satu ODT.</p>
  </details>
  <details>
  <summary><h3>C. Kebocoran Polarisasi pada Perisai Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa perisai gelombang mikro gagal menekan $\beta_{\text{in}}$ seperti prediksi teori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kemurnian komponen $\sigma^+$ vs $\sigma^-$ di posisi molekul melalui spektroskopi Autler–Townes [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pantulan dinding logam/kaca yang mengubah $\sigma^+$ menjadi eliptik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi kemurnian polarisasi: $p_{\sigma^+}=\frac{\Omega_{\sigma^+}^2}{\Omega_{\sigma^+}^2+\Omega_{\sigma^-}^2+\Omega_\pi^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi langsung frekuensi Rabi tiga komponen polarisasi dengan menala ke subtingkat $m_J=+1,0,-1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila terukur $\Omega_{\sigma^+}=10$ MHz dan $\Omega_{\sigma^-}=1$ MHz, maka kemurnian daya adalah $100/101\approx 99\%$ [S2]. Latihan: jika pantulan kaca menimbulkan $\Omega_{\sigma^-}=3$ MHz, berapa kemurnian baru? (jawaban: $100/109\approx 91{,}7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemantulan di dalam ruang vakum sangat sensitif terhadap perubahan posisi antena beberapa mm.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnostik langsung Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji polarisasi antena di udara terbuka tanpa memperhitungkan pantulan sel kaca.</p>
  </details>
  <details>
  <summary><h3>D. Salah Baca Suhu Akibat Efek Interaksi dan Degenerasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pelaporan suhu terlalu tinggi pada gas fermion atau terlalu rendah pada gas bose yang meledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih bagian ekor distribusi termal yang sah untuk fit Gaussian [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fit bagian ekor luar ($r>1{,}5\sigma$) vs fit polilogaritma penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{efektif}}>T_{\text{aktual}}$ jika memakai Gaussian pada fermion $T/T_F<0{,}4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan hasil fit Gaussian ekor dengan fungsi Fermi–Dirac atau Bose–Einstein.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gas Fermi di $T/T_F=0{,}25$ yang difit Gaussian penuh bisa tampak seperti $T/T_F\approx 0{,}45$ [S1]. Latihan: mengapa analisis ekor luar tidak ideal pada rasio sinyal-derau rendah? (jawaban: karena data ekor luar tertutup oleh derau latar kamera).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek distorsi pencitraan lensa juga dapat memperlebar awan semu.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnostik langsung Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil fit Gaussian tunggal sah di semua rezim suhu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kegagalan Umum Eksperimen Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 pemeriksaan cepat saat sampel molekul tiba-tiba menghilang dari sinyal pencitraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan cek: (1) medan $B$ Feshbach, (2) kunci STIRAP, (3) daya ODT, (4) tumpang tindih atom, (5) waktu vakum [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pohon keputusan diagnostik berurutan dari penyebab paling cepat diperiksa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan diagnostik: atom awal $\to$ Feshbach $\to$ STIRAP $\to$ perisai $\to$ deteksi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemisahan uji per tahap agar tidak mengubah banyak parameter sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jumlah atom awal normal tetapi sinyal molekul $v=0$ nol, uji STIRAP satu arah terbalik atau kembalikan ke Feshbach untuk memastikan masalahnya bukan di tahap pendinginan atom [S1]. Latihan: tahap mana yang harus diuji lebih dulu jika sinyal atom sendiri turun 80%? (jawaban: tahap pendinginan atom/MOT dan vakum).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan sistematis umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan terpadu Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tiga parameter berbeda secara serentak saat melacak hilangnya sinyal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima soal terhitung yang merangkum seluruh tahap perakitan, transfer, pendinginan, dan aplikasi molekul ultradingin.</p>
  <details>
  <summary><h3>A. Latihan 1: Skala Energi, Panjang Gelombang de Broglie, dan Energi Dipolar</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi besaran dasar untuk molekul NaK ($m=62$ u, $d=2{,}72$ D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\lambda_{\text{dB}}$ pada 500 nK dan $V_{dd}/h$ pada jarak kisi $532$ nm [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Massa $m=62\times 1{,}6605\times 10^{-27}=1{,}03\times 10^{-25}$ kg; $d=2{,}72\times 3{,}336\times 10^{-30}$ C·m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_{\text{dB}}=\frac{h}{\sqrt{2\pi m k_B T}}$; $V_{dd}=\frac{d^2}{4\pi\varepsilon_0 r^3}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kedua rumus secara berurutan dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\lambda_{\text{dB}}\approx 312$ nm; pada $r=532$ nm, $V_{dd}/h\approx 4{,}46$ kHz (lebih dari $20\times$ lebih besar dari KRb!) [S1]. Latihan: hitung $V_{dd}/h$ pada jarak $1{,}064\ \mu\text{m}$ (jawaban: $\approx 558$ Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Interaksi pada sudut $\theta=90^\circ$ (tolak-menolak).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi Debye ke C·m.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Resonansi Feshbach dan Energi Ikat Universal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $a(B)$ dan $E_b/h$ di dekat resonansi Feshbach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi <em>zero-crossing</em> dan energi ikat pada $a=1500\ a_0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Diberikan $B_0=546{,}6$ G, $\Delta=-3{,}0$ G, $a_{\text{bg}}=-187\ a_0$, $\mu=63{,}5$ u.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a(B)=a_{\text{bg}}(1-\Delta/(B-B_0))$; $E_b=\hbar^2/(2\mu a^2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung posisi nol $B_0+\Delta$, lalu substitusikan $a=1500\ a_0=79{,}4$ nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: <em>zero-crossing</em> di $543{,}6$ G; pada $a=1500\ a_0$, $E_b/h\approx 12{,}7$ kHz [S1]. Latihan: hitung $a(B)$ pada $B=547{,}2$ G (jawaban: $-187(1+5)=-1122\ a_0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model universal akurat selama $a\gg R_{\text{vdW}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada $\Delta/(B-B_0)$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Parameter STIRAP dan Efisiensi Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Menilai kecukupan durasi pulsa dan menghitung efisiensi transfer dari uji bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung produk adiabatik $\Omega_{\text{peak}}\tau$ dan efisiensi satu arah [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Diberikan $\Omega_{\text{peak}}=2\pi\times 3{,}0$ MHz, $\tau=4{,}0\ \mu\text{s}$, efisiensi bolak-balik 77,4%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{1-arah}}=\sqrt{\eta_{\text{bolak-balik}}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Omega_{\text{peak}}\tau$ lalu ambil akar kuadrat efisiensi bolak-balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\Omega_{\text{peak}}\tau=2\pi(3)(4)=75{,}4\gg 1$; $\eta_{\text{1-arah}}=\sqrt{0{,}774}=88{,}0\%$ [S2]. Latihan: jika $\eta_{\text{1-arah}}=95\%$, berapa efisiensi bolak-balik yang teramati? (jawaban: $90{,}25\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi efisiensi maju dan balik simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengakarkan angka efisiensi bolak-balik.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Efisiensi Evaporasi dan Suhu Fermi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan PSD, efisiensi $\xi$, dan rasio $T/T_F$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi lintasan evaporasi dari $N_i=5\times 10^4$, $T_i=1\ \mu\text{K}$ ke $N_f=1\times 10^4$, $T_f=50$ nK [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jebakan akhir memiliki $\bar{\omega}=2\pi\times 120$ Hz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_F=\frac{\hbar\bar{\\omega}}{k_B}(6N_f)^{1/3}$; $\text{PSD}\propto N/T^3$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_F$ akhir, rasio $T_f/T_F$, dan efisiensi $\xi$ (dengan asumsi $\bar{\omega}$ tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $T_F=225$ nK, sehingga $T_f/T_F=0{,}222$; rasio $\text{PSD}_f/\text{PSD}_i=0{,}2\times(20)^3=1600$ dan $\xi=-\ln(1600)/\ln(0{,}2)\approx 4{,}58$ [S1]. Latihan: bila $N_f$ turun menjadi $2\times 10^3$ pada suhu sama, berapa $T_F$? (jawaban: $132$ nK).</p>
  <h4>Batas Cakupan</h4>
  <p>Frekuensi jebakan biasanya sedikit turun saat ODT diredupkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8 dan Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\text{PSD}$ proporsional dengan $1/T^{3/2}$ alih-alih $1/T^3$ di dalam jebakan harmonik 3D.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Waktu Gerbang Dipolar iSWAP dan Sensitivitas eEDM</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan parameter aplikasi simulasi kuantum dan pengukuran presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $t_{\text{iSWAP}}$ dan batas perbandingan sensitivitas $|d_e|$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kopling dipolar $J_{\text{int}}/h=400$ Hz; waktu koherensi $T_2=40$ ms.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{iSWAP}}=\frac{h}{4 J_{\text{int}}}$; $\sigma_{d_e}\propto(\tau\sqrt{N})^{-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_{\text{iSWAP}}$ dan rasio $T_2/t_{\text{iSWAP}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $t_{\text{iSWAP}}=0{,}625$ ms dan rasio $T_2/t_{\text{iSWAP}}=64$ [S1]. Latihan: jika jumlah pengukuran $N$ dinaikkan $16\times$ pada percobaan eEDM, berapa kali lebih baik sensitivitasnya? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan batas proyeksi kuantum ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sensitivitas pengukuran membaik linear terhadap $N$ (seharusnya $\sqrt{N}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Glosarium, dan Estafet ke Buku 17</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum alur penuh pembentukan molekul ultradingin, glosarium istilah resmi, serta transisi ke buku berikutnya.</p>
  <details>
  <summary><h3>A. Ringkasan Alur Lima Tahap Produksi Molekul Polar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum urutan: (1) atom dingin, (2) Feshbach, (3) STIRAP, (4) perisai &amp; evaporasi, (5) kisi/pinset &amp; pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan besaran kunci setiap tahap (suhu, energi ikat, dan waktu hidup) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Transisi energi: $100\ \mu\text{K}$ (atom) ke kHz (Feshbach) ke THz (ikatan dasar) ke nK (degenerat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta alur: $\text{MOT}\to\text{Feshbach}\to\text{STIRAP}\to\text{Perisai}\to\text{Simulasi}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ringkasan ini sebagai kerangka ulasan cepat proyek atau presentasi riset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhatikan rentang skala energi 9 orde besar antara suhu sampel ($\sim 100$ nK $\approx 2$ kHz) dan energi ikat molekul ($\sim 120$ THz) [S1]. Latihan: tahap mana yang membutuhkan koherensi laser dua-foton tertinggi? (jawaban: STIRAP).</p>
  <h4>Batas Cakupan</h4>
  <p>Alur khusus molekul bialkali polar.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap perisai tumbukan saat merencanakan evaporasi molekul polar.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar padanan baku agar konsisten saat membaca literatur jurnal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan padanan tepat untuk <em>photoassociation</em>, <em>Feshbach resonance</em>, STIRAP, dan <em>microwave shielding</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fotoassosiasi, resonansi Feshbach, transfer adiabatik Raman terstimulasi (STIRAP), perisai gelombang mikro, tetesan kuantum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: istilah baku — <em>istilah Inggris</em> — satuan/simbol [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk glosarium untuk menjaga konsistensi penulisan naskah buku penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keadaan gelap (<em>dark state</em>, $|D\rangle$) adalah superposisi tanpa komponen $|e\rangle$. Latihan: apa padanan Inggris untuk panjang gelombang ajaib? (jawaban: <em>magic wavelength</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seluruh bab buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan <em>dressed state</em> secara harfiah tanpa konteks fisis.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menilai penguasaan lima konsep kunci sebelum beralih ke Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek kemampuan menghitung $\lambda_{\text{dB}}$, $a(B)$, produk STIRAP, $\xi$ evaporasi, dan $V_{dd}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 latihan Bab 17 terjawab tepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor = jumlah soal Bab 17 benar (0–5) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi bab terkait jika masih ada kesalahan faktor 2 atau konversi satuan eV/cm⁻¹/K/Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika keliru pada perhitungan $T_F$ boson vs fermion, tinjau kembali Bab 9.E. Latihan: sebutkan dua konsep Bab 16 yang menjadi modal utama studi Zeeman molekul (jawaban: struktur energi rovibrasional dan kontrol keadaan hiperhalus).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri non-formal.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke spektroskopi ESR tanpa memahami konversi GHz–cm⁻¹–K.</p>
  </details>
  <details>
  <summary><h3>D. Estafet ke Buku 17 (Zeeman Molekul &amp; Spektroskopi ESR)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan fokus antara manipulasi molekul ultradingin (Buku 16) dan interaksi magnetik/ESR radikal bebas (Buku 17).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pertanyaan baru yang akan dijawab di Buku 17 [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 16: pembentukan &amp; interaksi antar-molekul di nK; Buku 17: efek Zeeman molekul paramagnetik &amp; dasar ESR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi rumpun Fisika Molekul: Buku 16 $\to$ Buku 17 [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemetaan ini untuk menghindari tumpang tindih dengan buku berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Buku 16 memakai magneton Bohr untuk menggeser resonansi Feshbach, Buku 17 memakainya untuk menghitung pemisahan garis serapan ESR pada radikal bebas [S2]. Latihan: apakah detail instrumen ESR dibahas di Buku 17? (jawaban: tidak, milik cabang Spektroskopi).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan rumpun Fisika Molekul.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup alur seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang pembahasan pendinginan laser atom atau evaporasi di Buku 17.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Bacaan Lanjutan dan Pustaka Primer</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke bab yang sesuai pada [S1] dan [S2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rujukan yang tepat untuk teori potensial, spektroskopi rovibrasional, dan kimia kuantum [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>[S1] Haken &amp; Wolf (1995) untuk fisika molekul kuantum; [S2] Banwell &amp; McCash (1994) untuk spektroskopi dasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka terverifikasi: [S1] ISBN <code>978-3-662-03077-6</code>; [S2] ISBN <code>978-0-07-707976-5</code> [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari [S2] untuk notasi rotasi/vibrasi dan Franck–Condon, lalu lanjutkan ke [S1] untuk teori kuantum molekul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memahami kembali aturan seleksi vibrasi dan faktor Franck–Condon Bab 1.B dan 3.C, baca bab spektroskopi elektronik [S2]. Latihan: buku mana yang paling cocok untuk memperdalam simetri molekul dan orbital? (jawaban: [S1] Haken &amp; Wolf).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat sumber yang benar-benar disitasi di dalam berkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tahun atau ISBN yang tidak sesuai edisi rujukan.</p>
  </details>
</details>
