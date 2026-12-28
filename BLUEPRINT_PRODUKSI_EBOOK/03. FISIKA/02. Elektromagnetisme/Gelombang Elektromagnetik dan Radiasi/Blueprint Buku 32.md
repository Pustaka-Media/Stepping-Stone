<h1>Persamaan Gelombang EM: Dua Solusi yang Menggetarkan</h1>

<h2>Dari Persamaan Maxwell, Kecepatan Cahaya, Gelombang Datar, Vektor Poynting, hingga Aplikasi Komunikasi</h2>

<p><strong>Identitas Buku:</strong> Bidang: 03. FISIKA | Cabang: 02. Elektromagnetisme | Rumpun: Gelombang Elektromagnetik dan Radiasi | Nomor Buku: 32 | Level: Menengah (S1 Fisika / Teknik) | Standar Satuan: SI | Edisi Blueprint: v1</p>
<p><strong>Batas Cakupan:</strong> Dari persamaan Maxwell di ruang hampa (dan perluasan singkat medium dielektrik linear) ke persamaan gelombang; kecepatan cahaya dari ε₀ dan μ₀; solusi gelombang datar (plane wave) maju dan mundur; vektor Poynting dan intensitas; energi, momentum, dan tekanan radiasi; perbandingan gelombang EM dengan gelombang mekanika; serta aplikasi komunikasi. TIDAK membahas elektrostatika dan magnetostatika statis (milik rumpun Elektrostatika dan Magnetostatika di cabang ini), tidak membahas derivasi analisis vektor/PDE penuh (milik bidang 01 MATEMATIKA), dan tidak membahas desain antena/RF industri (milik bidang 04 KELISTRIKAN).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li>('[S1]', 'Griffiths, D. J. (2023). <i>Introduction to Electrodynamics</i> (5th ed.). Cambridge University Press. ISBN 978-1-009-39775-9.')</li>
  <li>('[S2]', 'Jackson, J. D. (1998). <i>Classical Electrodynamics</i> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-471-30932-1.')</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Gelombang EM dari Maxwell ke Dua Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan perjalanan dari kopling medan listrik dan magnet yang berubah terhadap waktu menuju dua solusi gelombang datar yang merambat saling berlawanan dengan laju cahaya.</p>
  <details>
  <summary><h3>A. Mengapa Dua Medan yang Berubah Melahirkan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif dan fisis bagaimana perubahan medan magnet membangkitkan medan listrik dan sebaliknya tanpa muatan sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan peran hukum Faraday dan hukum Maxwell–Ampère dalam menciptakan rambatan mandiri di ruang hampa [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Umpan balik Faraday–Ampère; perbedaan medan statis vs medan radiasi; makna istilah 'dua solusi' (+z dan -z).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nabla\times\mathbf{E}=-\partial\mathbf{B}/\partial t$; $\nabla\times\mathbf{B}=\mu_0\varepsilon_0\partial\mathbf{E}/\partial t$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rantai sebab-akibat: $\partial_t\mathbf{B}\neq 0 \Rightarrow \nabla\times\mathbf{E}\neq 0 \Rightarrow \partial_t\mathbf{E}\neq 0 \Rightarrow \nabla\times\mathbf{B}\neq 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa arus singkat pada kawat antena 1 MHz memicu $\mathbf{B}$ berubah yang bertahan sebagai gelombang merambat $c\approx 3{,}00\times 10^8$ m/s; dalam $1\,\mu\text{s}$ muka gelombang menempuh $300$ m [S1]. Latihan: berapa jarak tempuh gelombang EM dalam $50$ ns? (jawaban: $15{,}0$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan solusi potensial retardasi penuh [S2] dan tidak membahas elektrostatika statis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi konseptual Bab 2 (derivasi persamaan gelombang) dan Bab 4 (solusi maju–mundur).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gelombang EM membutuhkan eter mekanis sebagai medium rambat.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Empat Persamaan Maxwell di Ruang Hampa</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan keempat persamaan Maxwell diferensial untuk daerah bebas muatan dan bebas arus sebagai titik tolak buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi keempat persamaan Maxwell vakum beserta konstanta $\varepsilon_0$ dan $\mu_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Gauss listrik, hukum Gauss magnetik, hukum Faraday, dan hukum Maxwell–Ampère; kondisi $\rho=0$, $\mathbf{J}=0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nabla\cdot\mathbf{E}=0$, $\nabla\cdot\mathbf{B}=0$, $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$, $\nabla\times\mathbf{B}=\mu_0\varepsilon_0\partial_t\mathbf{E}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa masing-masing suku terhadap satuan SI: V/m² (Gauss), T/m (Gauss B), V/m² (Faraday), T/m (Ampère).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai $\mu_0\varepsilon_0=(1{,}2566\times 10^{-6})(8{,}8542\times 10^{-12})\approx 1{,}1127\times 10^{-17}\ \text{s}^2/\text{m}^2$ [S1]. Latihan: hitung $1/\sqrt{\mu_0\varepsilon_0}$ (jawaban: $2{,}9979\times 10^8$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dengan rapat muatan bebas $\rho\neq 0$ atau arus konduksi $\mathbf{J}\neq 0$ selain catatan medium linear di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke operasi curl di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku arus pergeseran $\mu_0\varepsilon_0\partial_t\mathbf{E}$ sehingga gelombang tidak pernah muncul.</p>
  </details>
  <details>
  <summary><h3>C. Prasyarat Vektor, Turunan Parsial, dan Bilangan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyegarkan alat hitung minimum yang dipakai untuk membaca solusi gelombang datar tanpa mengulang kalkulus vektor penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoperasikan notasi turunan parsial, perkalian silang, dan bentuk eksponensial kompleks $e^{i(kz-\omega t)}$.</p>
  <h4>Poin bahasan</h4>
  <p>Operator nabla $\nabla$; aturan tangan kanan untuk $\mathbf{E}\times\mathbf{B}$; konvensi bagian real $\operatorname{Re}[\cdot]$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tilde{f}(z,t)=f_0 e^{i(kz-\omega t)}$; $\mathbf{E}(z,t)=\operatorname{Re}[\tilde{\mathbf{E}}(z,t)]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah fungsi kosinus menjadi fasor kompleks, lakukan diferensiasi dengan faktor $ik$ dan $-i\omega$, lalu ambil bagian real.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan $\partial_t\operatorname{Re}[E_0 e^{i(kz-\omega t)}]=\operatorname{Re}[-i\omega E_0 e^{i(kz-\omega t)}]=E_0\omega\sin(kz-\omega t)$ [S1]. Latihan: hitung $\partial_z$ untuk $E_0=10$ V/m, $k=2\pi$ rad/m pada $kz-\omega t=\pi/2$ (jawaban: $-20\pi\approx -62{,}8$ V/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema Stokes atau divergensi secara formal (bidang 01 MATEMATIKA).</p>
  <h4>Keterkaitan</h4>
  <p>Alat notasi baku untuk Bab 4–8 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua bilangan kompleks langsung sebelum mengambil bagian real saat menghitung daya atau energi.</p>
  </details>
  <details>
  <summary><h3>D. Arti Fisik 'Dua Solusi' dalam Persamaan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua solusi bebas $f_+(z-vt)$ dan $f_-(z+vt)$ yang memenuhi persamaan gelombang satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan arah rambat dari tanda relatif antara $kz$ dan $\omega t$.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang maju (+z), gelombang mundur (-z), prinsip superposisi linear, dan gelombang berdiri sebagai jumlah keduanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\partial^2 f}{\partial z^2}=\frac{1}{v^2}\frac{\partial^2 f}{\partial t^2}\implies f(z,t)=f_+(z-vt)+f_-(z+vt)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan fase konstan $\phi=kz\mp\omega t=\text{konst}$ lalu diferensialkan terhadap $t$ untuk memperoleh $dz/dt=\pm\omega/k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $f(z,t)=5\cos(2z+6\times 10^8 t)$ dengan $z$ dalam m dan $t$ dalam s, laju $v=\omega/k=3{,}00\times 10^8$ m/s ke arah $-z$ [S1]. Latihan: tentukan arah dan laju dari $\sin(4z-12\times 10^8 t)$ (jawaban: $+z$, $3{,}00\times 10^8$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas pemantulan dari batas konduktor atau dielektrik yang memicu kedua solusi secara nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam secara formal di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda minus di dalam $\cos(kz-\omega t)$ berarti gelombang bergerak ke kiri.</p>
  </details>
  <details>
  <summary><h3>E. Peta Besar Buku dan Sistem Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur Bab 2–18 serta konsistensi satuan medan, energi, dan intensitas sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan antar-kelompok bab serta satuan SI besaran pokok gelombang EM.</p>
  <h4>Poin bahasan</h4>
  <p>Peta modul: derivasi (Bab 2–3), kinematika/polarisasi (Bab 4–6), dinamika energi/momentum (Bab 7–9), perbandingan &amp; medium (Bab 10–12), aplikasi &amp; uji (Bab 13–18).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[\mathbf{E}]=\text{V/m}$; $[\mathbf{B}]=\text{T}$; $[\mathbf{S}]=\text{W/m}^2$; $[u]=\text{J/m}^3$; $[g]=\text{kg}/(\text{m}^2\cdot\text{s})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan besaran yang muncul di setiap bab dengan tabel satuan SI sebelum memulai substitusi angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa satuan $S=EB/\mu_0$: $(\text{V/m})(\text{T})/(\text{H/m})=(\text{V}\cdot\text{T})/(\text{V}\cdot\text{s/A})=\text{W/m}^2$ [S1]. Latihan: periksa satuan $u=\varepsilon_0 E^2$ (jawaban: $(\text{F/m})(\text{V}^2/\text{m}^2)=\text{J/m}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem satuan Gaussian (CGS) kecuali catatan ringkas konversi bila dirujuk di literatur [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi seluruh buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan cm dan meter atau mW/cm² dan W/m² pada rumus $I=E_0^2/(2Z_0)$.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Cakupan dan Hubungan dengan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 32 dibandingkan rumpun Elektrostatika, Magnetostatika, Fisika Plasma, dan buku radiasi/antena lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mana topik yang menjadi fokus Buku 32 dan mana yang dirujuk ke buku lain.</p>
  <h4>Poin bahasan</h4>
  <p>Batas domain: ruang hampa, dielektrik linear sederhana, komunikasi dasar; pengecualian: elektrostatika, magnetostatika, PDE formal, desain RF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pemetaan topik $\to$ buku rujukan: muatan statis (rumpun Elektrostatika), arus statis (Magnetostatika), plasma (Buku 30–31), PDE umum (Bidang 01).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel cek batas cakupan setiap kali merencanakan contoh soal atau latihan tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: studi kasus plasma matahari di Buku 31 memakai $f_{pe}$ dan gelombang plasma, sedangkan Buku 32 membatasi pada vakum ($n_e=0$) dan dielektrik linear dengan $\omega$ konstan [S1]. Latihan: kategorikan topik 'kapasitor pelat sejajar statis'—masuk Buku 32 atau tidak? (jawaban: tidak, milik rumpun Elektrostatika).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang uraian detail dari rumpun tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi batas keabsahan di Bab 16 dan estafet Buku 33 di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan penurunan potensial Lienard–Wiechert ke buku pengantar gelombang datar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Dari Empat Persamaan Maxwell ke Persamaan Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan gelombang tiga dimensi untuk medan listrik dan medan magnet di ruang hampa dengan memisahkan kedua medan melalui identitas vektor curl dari curl.</p>
  <details>
  <summary><h3>A. Identitas Vektor Curl dari Curl</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan identitas vektor kunci yang melepaskan kopling $\mathbf{E}$ dan $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan memeriksa identitas $\nabla\times(\nabla\times\mathbf{A})$ dalam koordinat Kartesius.</p>
  <h4>Poin bahasan</h4>
  <p>Operator Laplacian vektor $\nabla^2\mathbf{A}$; penyederhanaan bila $\nabla\cdot\mathbf{A}=0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nabla\times(\nabla\times\mathbf{A})=\nabla(\nabla\cdot\mathbf{A})-\nabla^2\mathbf{A}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komponen-$x$ kedua ruas pada medan uji $\mathbf{A}=(0,A_y(z),0)$ untuk memastikan kesetaraan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\mathbf{A}=(0,\sin(kz),0)$, $\nabla\cdot\mathbf{A}=0$ dan $\nabla\times(\nabla\times\mathbf{A})=(0,k^2\sin(kz),0)=-\nabla^2\mathbf{A}$ [S1]. Latihan: hitung $\nabla\times(\nabla\times\mathbf{A})$ bila $\mathbf{A}=(0,z^2,0)$ (jawaban: $(0,-2,0)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan identitas pada koordinat lengkung umum (silinder/bola).</p>
  <h4>Keterkaitan</h4>
  <p>Langkah prasyarat langsung untuk Bab 2.B dan 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku $\nabla(\nabla\cdot\mathbf{A})$ pada daerah yang memiliki muatan bebas $\rho\neq 0$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Persamaan Gelombang untuk Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Mengambil curl hukum Faraday lalu mensubstitusi hukum Maxwell–Ampère dan hukum Gauss listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan gelombang vektor untuk $\mathbf{E}(\mathbf{r},t)$ di ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Penukaran urutan turunan ruang dan waktu (teorema Clairaut); konstanta $\mu_0\varepsilon_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nabla^2\mathbf{E}=\mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil curl $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$; 2) terapkan identitas Bab 2.A; 3) pakai $\nabla\cdot\mathbf{E}=0$; 4) ganti $\nabla\times\mathbf{B}$ dengan $\mu_0\varepsilon_0\partial_t\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi $E_x(z,t)=E_0\cos(kz-\omega t)$ menghasilkan $-k^2 E_x=-\mu_0\varepsilon_0\omega^2 E_x$, sehingga $\omega/k=1/\sqrt{\mu_0\varepsilon_0}$ [S1]. Latihan: jika $k=10$ rad/m, berapa $\omega$ yang memenuhi persamaan? (jawaban: $3{,}00\times 10^9$ rad/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya pada ruang hampa homogen ($\rho=0,\mathbf{J}=0$).</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan simetris untuk penurunan $\mathbf{B}$ di Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif ketika memindahkan $-\nabla^2\mathbf{E}$ ke ruas kanan.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Persamaan Gelombang untuk Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Mengulangi prosedur simetris pada hukum Maxwell–Ampère untuk memperoleh persamaan gelombang $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan gelombang vektor untuk $\mathbf{B}(\mathbf{r},t)$ di ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan $\nabla\cdot\mathbf{B}=0$; simetri bentuk persamaan terhadap $\mathbf{E}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nabla^2\mathbf{B}=\mu_0\varepsilon_0\frac{\partial^2\mathbf{B}}{\partial t^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil curl $\nabla\times\mathbf{B}=\mu_0\varepsilon_0\partial_t\mathbf{E}$; 2) pakai identitas Bab 2.A dan $\nabla\cdot\mathbf{B}=0$; 3) substitusi $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $B_y(z,t)=B_0\sin(kz+\omega t)$ dengan $B_0=10^{-7}$ T dan $\lambda=600$ nm, maka $k=2\pi/\lambda\approx 1{,}047\times 10^7$ rad/m dan $\omega=ck\approx 3{,}14\times 10^{15}$ rad/s [S1]. Latihan: hitung frekuensi $f=\omega/(2\pi)$ (jawaban: $5{,}00\times 10^{14}$ Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan terpisah tidak otomatis menjamin hubungan fase/amplitudo $\mathbf{E}$ dan $\mathbf{B}$—harus dicek kembali ke Maxwell orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan relasi $E_0=cB_0$ di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\mathbf{E}$ dan $\mathbf{B}$ boleh bebas tidak saling bergantung setelah persamaan dipisahkan.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi ke Persamaan Gelombang Satu Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan 3D ke kasus rambat sepanjang sumbu-$z$ dengan medan bergantung hanya pada $(z,t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk skalar 1D dari komponen Kartesius medan datar.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi invariansi translasi di bidang $xy$: $\partial_x=0$ dan $\partial_y=0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\partial^2 E_x}{\partial z^2}=\mu_0\varepsilon_0\frac{\partial^2 E_x}{\partial t^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $\partial_x=\partial_y=0$ pada Laplacian $\nabla^2=\partial_x^2+\partial_y^2+\partial_z^2$, lalu uji kondisi Gauss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\partial_x=\partial_y=0$, $\nabla\cdot\mathbf{E}=\partial_z E_z=0$ sehingga komponen longitudinal $E_z$ harus konstan (nol untuk gelombang osilasi) [S1]. Latihan: mengapa $B_z$ juga nol untuk gelombang osilasi? (jawaban: dari $\nabla\cdot\mathbf{B}=\partial_z B_z=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi berkas Gaussian sempit yang memiliki variasi transversal besar.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penurunan sifat transversal di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan gelombang merambat sepanjang $z$ masih boleh memiliki komponen $E_z$ yang berosilasi.</p>
  </details>
  <details>
  <summary><h3>E. Peran Suku Arus Pergeseran Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara eksplisit bagaimana tambahan $\mu_0\varepsilon_0\partial_t\mathbf{E}$ oleh Maxwell mengubah sistem difusi menjadi gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan persamaan tanpa vs dengan arus pergeseran.</p>
  <h4>Poin bahasan</h4>
  <p>Arus pergeseran $\mathbf{J}_d=\varepsilon_0\partial_t\mathbf{E}$; efek pada persamaan diferensial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa $\mathbf{J}_d$: $\nabla\times\mathbf{B}=0\implies\nabla^2\mathbf{E}=0$ (tidak ada rambatan vakum) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat matematis persamaan eliptik (Laplace), parabolik (difusi dalam konduktor), dan hiperbolik (gelombang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kapasitor pelat sejajar yang diberi tegangan $V(t)=100\sin(2\pi\times 10^6 t)$ V dengan jarak $d=1$ mm, amplitudo $E_0=10^5$ V/m dan rapat arus pergeseran puncak $J_d=\varepsilon_0\omega E_0\approx 5{,}56$ A/m² [S1]. Latihan: hitung $J_d$ jika frekuensi dinaikkan menjadi 10 MHz (jawaban: $55{,}6$ A/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail konduktivitas tinggi (difusi arus eddy).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dengan kecepatan cahaya Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus pergeseran berarti adanya muatan fisik mengalir melintasi ruang hampa.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Kecepatan Cahaya dari ε₀ dan μ₀</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsekuensi historis dan kuantitatif paling terkenal dari persamaan gelombang Maxwell: laju rambat gelombang EM ditentukan sepenuhnya oleh konstanta listrik dan magnetik ruang hampa.</p>
  <details>
  <summary><h3>A. Identifikasi Kecepatan Rambat $c = 1/\sqrt{\varepsilon_0\mu_0}$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan persamaan gelombang Maxwell dengan persamaan gelombang mekanika standar $\partial_z^2 f=(1/v^2)\partial_t^2 f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $c$ dari konstanta $\varepsilon_0$ dan $\mu_0$ beserta ketidakpastian/definisi SI 2019.</p>
  <h4>Poin bahasan</h4>
  <p>Permitivitas vakum $\varepsilon_0$, permeabilitas vakum $\mu_0$, kecepatan cahaya vakum $c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c=\frac{1}{\sqrt{\varepsilon_0\mu_0}}=299\,792\,458\ \text{m/s}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan nilai $\varepsilon_0=8{,}8541878128\times 10^{-12}$ F/m dan $\mu_0=1{,}2566370621\times 10^{-6}$ H/m lalu hitung $1/\sqrt{\varepsilon_0\mu_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali $\varepsilon_0\mu_0\approx 1{,}11265\times 10^{-17}\ \text{s}^2/\text{m}^2$, akarnya $3{,}33564\times 10^{-9}$ s/m, dan kebalikannya $2{,}99792\times 10^8$ m/s [S1]. Latihan: berapa waktu tempuh cahaya untuk jarak 1 AU ($1{,}496\times 10^{11}$ m)? (jawaban: $499$ s $\approx 8$ menit $19$ detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi relativistik kerangka acuan inersial secara mendalam (rumpun Relativitas).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai terus dalam Bab 4–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\sqrt{\varepsilon_0\mu_0}$ tanpa membalik (mendapat $3{,}34$ ns/m alih-alih m/s).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Dimensi $\varepsilon_0\mu_0$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa kombinasi konstanta kapasitor dan induktor memiliki dimensi $[T^2/L^2]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi dimensi $1/\sqrt{\varepsilon_0\mu_0}$ sebagai kecepatan $[L/T]$.</p>
  <h4>Poin bahasan</h4>
  <p>Dimensi F/m, H/m, C, V, A, J, dan hubungan $1/\text{LC}$ pada rangkaian osilator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[\varepsilon_0]=\frac{\text{A}^2\text{s}^4}{\text{kg}\cdot\text{m}^3}$; $[\mu_0]=\frac{\text{kg}\cdot\text{m}}{\text{A}^2\text{s}^2}\implies[\varepsilon_0\mu_0]=\frac{\text{s}^2}{\text{m}^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan ekspresi dimensi $\varepsilon_0$ dan $\mu_0$, coret kg, A², dan sederhanakan pangkat m dan s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada saluran koaksial dengan kapasitansi per meter $C'=100$ pF/m dan induktansi per meter $L'=250$ nH/m, laju rambat $v=1/\sqrt{L'C'}=2{,}00\times 10^8$ m/s [S2]. Latihan: hitung $v$ bila $C'=50$ pF/m dan $L'=500$ nH/m (jawaban: $2{,}00\times 10^8$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas impedansi karakteristik kabel secara rinci (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi impedansi vakum $Z_0=\sqrt{\mu_0/\varepsilon_0}$ di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti satuan pF atau nH ke F dan H sebelum menarik akar.</p>
  </details>
  <details>
  <summary><h3>C. Makna Sejarah: Penyatuan Optik dan Elektromagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan perhitungan Maxwell tahun 1861–1865 dalam konteks pengukuran kelajuan cahaya Fizeau dan Foucault.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kesamaan angka $c$ dari laboratorium listrik–magnet dan optik merupakan bukti penyatuan fisika.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio satuan elektrostatik/elektromagnetik Weber–Kohlrausch; eksperimen Hertz (1887).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan: nilai Weber–Kohlrausch (1856) $\approx 3{,}11\times 10^8$ m/s vs Fizeau (1849) $\approx 3{,}13\times 10^8$ m/s [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih persen antara nilai Weber–Kohlrausch dan nilai SI modern $2{,}998\times 10^8$ m/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih persen $|3{,}11-2{,}998|/2{,}998\times 100\%\approx 3{,}7\%$ [S2]. Latihan: berapa selisih persen nilai Fizeau $3{,}13\times 10^8$ m/s terhadap nilai modern? (jawaban: $\approx 4{,}4\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan historis terbatas pada verifikasi kecepatan rambat, bukan biografi lengkap Maxwell.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dengan spektrum EM di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Maxwell menemukan cahaya tampak pertama kali; ia menyatukannya sebagai gelombang EM.</p>
  </details>
  <details>
  <summary><h3>D. Redefinisi SI 2019 dan Konsekuensi bagi $\varepsilon_0$ dan $\mu_0$</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui pemahaman pembaca bahwa sejak 2019 nilai $c$ ditetapkan eksak dan $\mu_0,\varepsilon_0$ diukur eksperimental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan pra-2019 ($\mu_0=4\pi\times 10^{-7}$ eksak) vs pasca-2019 ($c$, $e$, $h$ eksak).</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta struktur halus $\alpha=e^2/(4\pi\varepsilon_0\hbar c)$; ketepatan numerik praktis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mu_0=4\pi\times 10^{-7}(1+\delta)$ H/m dengan $|\delta|\sim 10^{-10}$; $\varepsilon_0=1/(\mu_0 c^2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai 4 angka penting untuk soal rekayasa dan nilai eksak $c=299\,792\,458$ m/s untuk kalibrasi metrologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika panjang gelombang laser di vakum $\lambda=632{,}816$ nm, frekuensi eksaknya $f=c/\lambda\approx 4{,}73612\times 10^{14}$ Hz [S1]. Latihan: hitung panjang gelombang di vakum untuk sinyal GPS L1 $f=1575{,}42$ MHz (jawaban: $19{,}03$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail realisasi standar kuantum di BIPM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi angka pada seluruh contoh Bab 4–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\mu_0$ masih eksak $4\pi\times 10^{-7}$ secara definisi metrologi terkini.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Cepat Waktu Tunda Komunikasi Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kecepatan cahaya vakum untuk menghitung latensi sinyal di bumi, orbit, dan ruang antarplanet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu tunda satu arah dan pulang-pergi (*round-trip time*) untuk berbagai jarak komunikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Latensi propagasi $t=d/c$; $RTT=2d/c$; perbandingan dengan tunda pemrosesan elektronik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{1-arah}}=\frac{d}{c}$; $RTT=\frac{2d}{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah jarak km menjadi m, bagi dengan $c\approx 3{,}00\times 10^8$ m/s, lalu nyatakan dalam ms atau s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satelit geostasioner berada pada ketinggian $d\approx 35\,786$ km sehingga $t_{\text{1-arah}}\approx 0{,}119$ s dan $RTT\approx 0{,}239$ s [S1]. Latihan: hitung $RTT$ minimum untuk komunikasi Bumi–Bulan ($d=3{,}84\times 10^5$ km) (jawaban: $2{,}56$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan perlambatan kecil di troposfer/ionosfer ($n\approx 1{,}0003$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan awal ke aplikasi komunikasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor 2 saat menghitung waktu tunggu tanya-jawab (*round-trip*).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Solusi Gelombang Datar (Plane Wave) Maju dan Mundur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi gelombang datar sinusoidal 1D dan 3D sebagai dua gelombang yang merambat berlawanan arah, lengkap dengan notasi bilangan gelombang, frekuensi sudut, dan kecepatan fase.</p>
  <details>
  <summary><h3>A. Solusi Umum d'Alembert dan Bentuk Gelombang Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sembarang bentuk pulsa $f_+(z-ct)$ atau $f_-(z+ct)$ yang terdiferensial dua kali memenuhi persamaan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi dengan aturan rantai bahwa $f(z\mp ct)$ adalah solusi persamaan gelombang 1D.</p>
  <h4>Poin bahasan</h4>
  <p>Peubah fase $u=z-ct$ dan $w=z+ct$; pulsa non-periodik vs gelombang harmonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\partial_z^2 f_+=f_+''(u)$; $\partial_t^2 f_+=c^2 f_+''(u)\implies \partial_z^2 f_+=\frac{1}{c^2}\partial_t^2 f_+$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial pertama dan kedua terhadap $z$ dan $t$ menggunakan aturan rantai, lalu bandingkan kedua ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa Gaussian $E(z,t)=E_0\exp[-(z-ct)^2/\sigma^2]$ dengan $\sigma=1$ m memiliki puncak di $z=0$ saat $t=0$ dan berpindah ke $z=3$ m saat $t=10$ ns [S1]. Latihan: di posisi mana puncak pulsa $E_0\exp[-(z+ct)^2/\sigma^2]$ saat $t=20$ ns? (jawaban: $z=-6{,}0$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dispersi yang merusak bentuk pulsa di medium nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan ke gelombang harmonik monokromatik di Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya fungsi sinus/kosinus yang memenuhi persamaan gelombang di ruang hampa.</p>
  </details>
  <details>
  <summary><h3>B. Gelombang Monokromatik Sinusoidal dan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menulis solusi harmonik standar untuk gelombang datar maju (+z) dan mundur (-z) beserta amplitudo kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi antara bentuk trigonometri dan bentuk eksponensial kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan gelombang $k=2\pi/\lambda$, frekuensi sudut $\omega=2\pi f$, konstanta fase $\delta$, amplitudo kompleks $\tilde{E}_0=E_0 e^{i\delta}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{E}(z,t)=\operatorname{Re}\left[\tilde{E}_0 e^{i(kz-\omega t)}\right]\hat{\mathbf{x}}=E_0\cos(kz-\omega t+\delta)\hat{\mathbf{x}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan parameter $f$ atau $\lambda$ ke $\omega$ dan $k$, tentukan tanda fase untuk arah rambat, lalu tulis bentuk real.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang berfrekuensi $f=100$ MHz di vakum memiliki $\omega=6{,}28\times 10^8$ rad/s, $\lambda=3{,}00$ m, dan $k=2{,}09$ rad/m [S1]. Latihan: tentukan $\lambda$ dan $k$ untuk sinyal Wi-Fi $2{,}4$ GHz (jawaban: $\lambda=12{,}5$ cm, $k=50{,}3$ rad/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan hanya satu frekuensi (monokromatik); paket gelombang dibahas ringkas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Notasi baku untuk Bab 5–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $k$ dengan $1/\lambda$ tanpa faktor $2\pi$.</p>
  </details>
  <details>
  <summary><h3>C. Gelombang Datar 3D dengan Vektor Gelombang $\mathbf{k}$</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi arah rambat dari sumbu-$z$ ke arah satuan sembarang $\hat{\mathbf{k}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis fase $\mathbf{k}\cdot\mathbf{r}-\omega t$ dan mengidentifikasi bidang muka gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Vektor gelombang $\mathbf{k}=k\hat{\mathbf{k}}$, vektor posisi $\mathbf{r}=(x,y,z)$, persamaan bidang $\mathbf{k}\cdot\mathbf{r}=\text{konst}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tilde{\mathbf{E}}(\mathbf{r},t)=\tilde{\mathbf{E}}_0 e^{i(\mathbf{k}\cdot\mathbf{r}-\omega t)}$ dengan $k=|\mathbf{k}|=\omega/c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi ekspresi eksponensial ke operator $\nabla\to i\mathbf{k}$ dan $\partial_t\to -i\omega$ untuk memeriksa relasi dispersi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\mathbf{k}=k(\frac{3}{5}\hat{\mathbf{x}}+\frac{4}{5}\hat{\mathbf{y}})$ dengan $k=5$ rad/m, maka $k_x=3$ rad/m, $k_y=4$ rad/m, dan $\lambda=2\pi/5\approx 1{,}26$ m [S1]. Latihan: hitung $\omega$ untuk gelombang tersebut di vakum (jawaban: $1{,}50\times 10^9$ rad/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Gelombang datar ideal memiliki jangkauan tak hingga di bidang transversal (tidak fisis penuh di tepi berkas).</p>
  <h4>Keterkaitan</h4>
  <p>Dipergunakan pada pengecekan ortogonalitas 3D di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang gelombang sepanjang sumbu $x$ lebih pendek dari $\lambda$ sebagai pemendekan sejati, padahal $\lambda_x=2\pi/k_x&gt;\lambda$.</p>
  </details>
  <details>
  <summary><h3>D. Superposisi Dua Solusi dan Gelombang Berdiri</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan dua gelombang datar identik berlawanan arah untuk membentuk simpul dan perut medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan posisi simpul ($\mathbf{E}=0$) dan perut ($|\mathbf{E}|=2E_0$) pada gelombang berdiri.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak antar-simpul $\lambda/2$; selisih fase $90^\circ$ antara $\mathbf{E}$ dan $\mathbf{B}$ pada gelombang berdiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_x(z,t)=E_0\cos(kz-\omega t)-E_0\cos(kz+\omega t)=2E_0\sin(kz)\sin(\omega t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas trigonometri jumlah–selisih kosinus, lalu cari $z$ yang membuat $\sin(kz)=0$ (simpul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rongga microwave $f=2{,}45$ GHz ($\\lambda=12{,}24$ cm), jarak dua simpul berdekatan adalah $\\lambda/2\\approx 6{,}12$ cm [S1]. Latihan: berapa jarak simpul ke perut terdekat? (jawaban: $\\lambda/4\\approx 3{,}06$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode eigen rongga 3D persegi panjang penuh [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman fenomena *standing wave* pada Bab 14 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada gelombang berdiri energi merambat terus-menerus seperti gelombang berjalan (rata-rata $\langle\mathbf{S}\rangle=0$).</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Fase dan Cek Solusi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan fase $v_p=\omega/k$ dan memeriksa konsistensi terhadap gelombang maju dan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pergeseran fase terhadap ruang ($k\Delta z$) dan waktu ($\omega\Delta t$).</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan fase $v_p$; periode $T=1/f$; panjang gelombang $\lambda=v_p T$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p=\frac{\omega}{k}=\lambda f=c$ (vakum) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua cuplikan waktu $t_1$ dan $t_2$, cari posisi puncak yang sama, lalu hitung $(z_2-z_1)/(t_2-t_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal radio $f=1$ MHz memiliki $T=1\,\mu\text{s}$ dan $\lambda=300$ m; dalam $0{,}25\,\mu\text{s}$ fase maju $90^\circ$ dan puncak bergeser $75$ m [S1]. Latihan: hitung selisih fase pada dua titik berjarak $100$ m pada saat yang sama (jawaban: $120^\circ$ atau $2\pi/3$ rad).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kecepatan grup dalam medium dispersif berat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dengan Bab 11 (medium dielektrik).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua titik berjarak $\lambda/2$ berbeda fase $90^\circ$ (seharusnya $180^\circ$).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Ortogonalitas E, B, k dan Impedansi Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembalikan solusi gelombang datar ke persamaan Maxwell orde satu untuk membuktikan sifat transversal, saling tegak lurusnya tiga vektor, dan rasio tetap antara amplitudo medan listrik dan magnet.</p>
  <details>
  <summary><h3>A. Bukti Sifat Transversal dari Hukum Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $\nabla\cdot\mathbf{E}=0$ dan $\nabla\cdot\mathbf{B}=0$ pada solusi gelombang datar kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan $\mathbf{k}\cdot\tilde{\mathbf{E}}_0=0$ dan $\mathbf{k}\cdot\tilde{\mathbf{B}}_0=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang transversal murni (TEM); tidak adanya komponen longitudinal pada gelombang datar vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i\mathbf{k}\cdot\tilde{\mathbf{E}}_0=0\implies\mathbf{k}\perp\mathbf{E}$; $i\mathbf{k}\cdot\tilde{\mathbf{B}}_0=0\implies\mathbf{k}\perp\mathbf{B}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\nabla\to i\mathbf{k}$ ke dua hukum Gauss di ruang hampa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\hat{\mathbf{k}}=\hat{\mathbf{z}}$ dan $\tilde{\mathbf{E}}_0=(E_x,E_y,E_z)$, syarat $\mathbf{k}\cdot\tilde{\mathbf{E}}_0=k E_z=0$ memaksa $E_z=0$ [S1]. Latihan: jika $\hat{\mathbf{k}}=(\hat{\mathbf{x}}+\hat{\mathbf{y}})/\sqrt{2}$, apakah $\mathbf{E}_0=(1,1,0)$ sah? (jawaban: tidak, karena $\mathbf{k}\cdot\mathbf{E}_0\neq 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gelombang datar di ruang bebas; pandu gelombang (*waveguide*) dapat memiliki mode TE/TM.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan hubungan silang Faraday di Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet sejajar dengan arah rambat gelombang seperti bunyi.</p>
  </details>
  <details>
  <summary><h3>B. Ortogonalitas $\mathbf{E}$, $\mathbf{B}$, dan $\mathbf{k}$ dari Hukum Faraday</h3></summary>
  <p><strong>Catatan:</strong> Mensubstitusi solusi datar ke $\nabla\times\mathbf{E}=-\partial_t\mathbf{B}$ untuk mengunci arah dan fase $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan vektor $\tilde{\mathbf{B}}_0$ bila $\mathbf{k}$ dan $\tilde{\mathbf{E}}_0$ diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Triad kanan $(\mathbf{E},\mathbf{B},\mathbf{k})$; kesefasean $\mathbf{E}$ dan $\mathbf{B}$ di ruang hampa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tilde{\mathbf{B}}_0=\frac{1}{\omega}(\mathbf{k}\times\tilde{\mathbf{E}}_0)=\frac{1}{c}(\hat{\mathbf{k}}\times\tilde{\mathbf{E}}_0)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan $\hat{\mathbf{k}}$; 2) hitung $\hat{\mathbf{k}}\times\tilde{\mathbf{E}}_0$ dengan aturan tangan kanan; 3) bagi amplitudo dengan $c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\mathbf{E}=100\cos(kz-\omega t)\hat{\mathbf{x}}$ V/m ($\hat{\mathbf{k}}=\hat{\mathbf{z}}$), maka $\mathbf{B}=(100/c)\cos(kz-\omega t)\hat{\mathbf{y}}\approx 3{,}34\times 10^{-7}\cos(kz-\omega t)\hat{\mathbf{y}}$ T [S1]. Latihan: tentukan arah $\mathbf{B}$ bila $\mathbf{E}$ searah $+\hat{\mathbf{x}}$ dan gelombang merambat ke $-\hat{\mathbf{z}}$ (jawaban: $-\hat{\mathbf{y}}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Di medium konduktor muncul selisih fase antara $\mathbf{E}$ dan $\mathbf{B}$; di vakum keduanya sefase.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan vektor Poynting di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathbf{E}$ dan $\mathbf{B}$ berbeda fase $90^\circ$ pada gelombang datar berjalan di vakum.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Amplitudo $E_0 = cB_0$ dan Skala Medan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa angka $B_0$ dalam Tesla terlihat jauh lebih kecil daripada $E_0$ dalam V/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $B_0$ dari $E_0$ atau sebaliknya dan menafsirkan kesetaraan rapat energinya.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor skala $c\approx 3{,}00\times 10^8$ m/s; konversi T ke $\mu$T dan nT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_0=\frac{E_0}{c}$; $E_0=cB_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $E_0$ (V/m) dengan $3{,}00\times 10^8$ m/s untuk memperoleh $B_0$ (T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sinar matahari terik $E_0\approx 1013$ V/m, maka $B_0=1013/(2{,}998\times 10^8)\approx 3{,}38\ \mu\text{T}$ (sekitar 7% medan magnet Bumi $\sim 50\ \mu\text{T}$) [S1]. Latihan: berapa $E_0$ jika $B_0=10$ nT? (jawaban: $3{,}00$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan gaya Lorentz listrik dan magnetik untuk partikel lambat ($v\ll c$).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesamaan kontribusi energi di Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan magnet 'tidak penting' hanya karena angka Tesla-nya kecil secara numerik.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi Gelombang Ruang Hampa $Z_0$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio medan listrik terhadap medan magnet bantu $H=B/\mu_0$ sebagai impedansi ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $Z_0$ dan menggunakannya untuk menghitung intensitas tanpa mencari $B_0$ lebih dulu.</p>
  <h4>Poin bahasan</h4>
  <p>Impedansi vakum $Z_0=\eta_0=\sqrt{\mu_0/\varepsilon_0}=\mu_0 c\approx 376{,}73\,\Omega$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Z_0=\frac{E_0}{H_0}=\mu_0\frac{E_0}{B_0}=\sqrt{\frac{\mu_0}{\varepsilon_0}}\approx 376{,}73\ \Omega$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sqrt{(1{,}2566\times 10^{-6})/(8{,}8542\times 10^{-12})}$, lalu pakai $I=E_0^2/(2Z_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan $E_0=37{,}7$ V/m menghasilkan $H_0=0{,}100$ A/m dan $I=(37{,}7)^2/(2\times 376{,}73)\approx 1{,}88$ W/m² [S1]. Latihan: hitung $E_0$ untuk $I=1$ W/m² (jawaban: $\sqrt{2\times 376{,}73}\approx 27{,}4$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian impedansi antena/saluran transmisi (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 8 dan Bab 13 (tautan komunikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $Z_0=377\,\Omega$ menghasilkan disipasi panas Joule di ruang hampa.</p>
  </details>
  <details>
  <summary><h3>E. Cek Konsistensi terhadap Hukum Maxwell–Ampère</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kembali bahwa $\tilde{\mathbf{B}}_0=(\mathbf{k}\times\tilde{\mathbf{E}}_0)/\omega$ otomatis memenuhi $\nabla\times\mathbf{B}=\mu_0\varepsilon_0\partial_t\mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan silang penuh terhadap keempat persamaan Maxwell.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas triple product $\mathbf{k}\times(\mathbf{k}\times\mathbf{E})=(\mathbf{k}\cdot\mathbf{E})\mathbf{k}-k^2\mathbf{E}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i\mathbf{k}\times\left(\frac{1}{\omega}\mathbf{k}\times\tilde{\mathbf{E}}_0\right)=-\frac{ik^2}{\omega}\tilde{\mathbf{E}}_0=-i\omega\mu_0\varepsilon_0\tilde{\mathbf{E}}_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap solusi yang ditulis pada soal dengan keempat persamaan diferensial Maxwell.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\mathbf{E}=E_0\cos(kz-\omega t)\hat{\mathbf{x}}$ dan $\mathbf{B}=(E_0/c)\cos(kz-\omega t)\hat{\mathbf{y}}$, $\nabla\times\mathbf{B}=-\partial_z B_y\hat{\mathbf{x}}=(kE_0/c)\sin(kz-\omega t)\hat{\mathbf{x}}=\mu_0\varepsilon_0\partial_t\mathbf{E}$ [S1]. Latihan: apakah $\mathbf{E}=E_0\cos(kz-\omega t)\hat{\mathbf{x}}$ dengan $\mathbf{B}=-(E_0/c)\cos(kz-\omega t)\hat{\mathbf{y}}$ memenuhi Maxwell? (jawaban: tidak, itu melanggar tanda hukum Faraday untuk arah $+z$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gelombang datar di vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi solusi sebelum masuk ke polarisasi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti tanda salah satu medan tanpa membalik arah rambat gelombang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Polarisasi Gelombang Datar: Linear, Sirkular, dan Eliptik</h2></summary>
<p><strong>Catatan:</strong> Karena gelombang EM bersifat transversal, vektor medan listrik di bidang tegak lurus arah rambat memiliki dua derajat kebebasan yang melahirkan berbagai keadaan polarisasi.</p>
  <details>
  <summary><h3>A. Polarisasi Linear dan Vektor Polarisasi $\hat{\mathbf{n}}$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan gelombang terpolarisasi linear pada sudut $\theta$ terhadap sumbu-$x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis $\mathbf{E}(z,t)=E_0\cos(kz-\omega t)\hat{\mathbf{n}}$ beserta $\mathbf{B}$ yang bersesuaian.</p>
  <h4>Poin bahasan</h4>
  <p>Vektor polarisasi satuan $\hat{\mathbf{n}}=\cos\theta\,\hat{\mathbf{x}}+\sin\theta\,\hat{\mathbf{y}}$; bidang polarisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{E}=E_0\cos(kz-\omega t)(\cos\theta\,\hat{\mathbf{x}}+\sin\theta\,\hat{\mathbf{y}})$; $\mathbf{B}=\frac{E_0}{c}\cos(kz-\omega t)(-\sin\theta\,\hat{\mathbf{x}}+\cos\theta\,\hat{\mathbf{y}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksikan medan ke sumbu $x$ dan $y$ dengan $\delta_x=\delta_y$ (sefase atau berbeda $180^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\theta=30^\circ$ dan $E_0=10$ V/m, maka $E_{0x}=8{,}66$ V/m dan $E_{0y}=5{,}00$ V/m [S1]. Latihan: hitung sudut polarisasi bila $E_{0x}=E_{0y}=4$ V/m dan sefase (jawaban: $\theta=45^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas polarisasi pada pantulan Brewster di antarmuka dielektrik secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar analisis polarisasi sirkular di Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut gelombang terpolarisasi di $45^\circ$ sebagai gelombang tak terpolarisasi.</p>
  </details>
  <details>
  <summary><h3>B. Polarisasi Sirkular Kanan dan Kiri</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan superposisi dua gelombang linear ortogonal beramplitudo sama dengan beda fase $\pm 90^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan arah putar ujung vektor $\mathbf{E}$ di bidang $xy$ pada posisi $z=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi optik (menghadap sumber) vs konvensi IEEE (searah rambat); amplitudo konstan $|\mathbf{E}|=E_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{E}=E_0[\cos(kz-\omega t)\hat{\mathbf{x}}+\sin(kz-\omega t)\hat{\mathbf{y}}]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi vektor $\mathbf{E}(0,t)$ pada $\omega t=0$ dan $\omega t=\pi/2$ untuk mengamati arah rotasi di bidang $xy$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persamaan di atas di $z=0$, saat $t=0$ $\\mathbf{E}=(E_0,0)$ dan saat $\\omega t=\\pi/2$ $\\mathbf{E}=(0,-E_0)$, jadi berputar searah jarum jam dilihat dari $+z$ (RCP optik) [S1]. Latihan: hitung $|\\mathbf{E}(0,t)|$ untuk $E_0=6$ V/m di $\\omega t=\\pi/4$ (jawaban: $6{,}00$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kiralitas molekul atau aktivitas optik bahan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada komunikasi satelit (Bab 13) untuk mencegah rugi ketidakcocokan polarisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi tangan kanan IEEE dengan konvensi optik tanpa menyebutkan arah pandang.</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi Eliptik sebagai Kasus Umum</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua komponen ortogonal dengan amplitudo berbeda dan beda fase $\delta$ sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan persamaan elips lintasan ujung vektor $\mathbf{E}$ di bidang $xy$.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu semi-mayor $a$, semi-minor $b$, rasio aksial $AR=a/b$, beda fase $\delta=\delta_y-\delta_x$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\left(\frac{E_x}{E_{0x}}\right)^2+\left(\frac{E_y}{E_{0y}}\right)^2-2\frac{E_x E_y}{E_{0x}E_{0y}}\cos\delta=\sin^2\delta$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi fase $\phi=kz-\omega t$ dari pasangan $(E_x,E_y)$ dan periksa kasus khusus $\delta=0$ serta $\delta=\pi/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $E_{0x}=3$ V/m, $E_{0y}=4$ V/m, dan $\\delta=\\pi/2$, persamaannya $(E_x/3)^2+(E_y/4)^2=1$ dengan rasio aksial $AR=4/3\\approx 1{,}33$ [S2]. Latihan: berapa intensitas relatifnya jika dibandingkan dengan polarisasi linear $E_0=5$ V/m? (jawaban: sama, karena $E_{0x}^2+E_{0y}^2=25=E_0^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan parameter Stokes secara penuh [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi katalog polarisasi gelombang datar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira polarisasi eliptik harus selalu memiliki $\delta=\pi/2$.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Malus dan Penyaringan Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung intensitas cahaya terpolarisasi linear setelah melewati polarisator ideal pada sudut $\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum Malus untuk satu dan dua polarisator berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Transmitansi intensitas $T=\cos^2\theta$; gelombang tak terpolarisasi melewati polarisator ideal meloloskan $I_0/2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I=I_0\cos^2\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksikan amplitudo medan $E=E_0\cos\theta$, lalu kuadratkan untuk memperoleh intensitas $I\propto E^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cahaya linear $I_0=100$ W/m² melewati polarisator pertama pada $45^\\circ$ lalu polarisator kedua pada $90^\\circ$ menghasilkan $I_2=100\cos^2(45^\circ)\cos^2(45^\circ)=25$ W/m² [S1]. Latihan: hitung intensitas jika cahaya tak terpolarisasi $I_0=80$ W/m² melewati dua polarisator bersudut relatif $60^\\circ$ (jawaban: $(80/2)\cos^2(60^\circ)=10$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rugi serapan dan pantulan Fresnel pada lembaran polaroid nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada eksperimen verifikasi polarisasi di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $1/2$ saat gelombang awalnya tak terpolarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Cahaya Tak Terpolarisasi dan Polarisasi Parsial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cahaya terpolarisasi yang teratur dari superposisi acak banyak gelombang pendek yang tidak koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa cahaya matahari langsung tidak terpolarisasi namun bisa terpolarisasi setelah memantul.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu koherensi; derajat polarisasi $P=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P=\frac{I_{\max}-I_{\\min}}{I_{\\max}+I_{\\min}}$ ($0\le P\le 1$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar polarisator ideal $360^\circ$ di depan detektor, catat $I_{\max}$ dan $I_{\min}$, lalu hitung $P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor membaca $I_{\\max}=75$ W/m² dan $I_{\\min}=25$ W/m², maka $P=(75-25)/(75+25)=0{,}50$ (50% terpolarisasi) [S2]. Latihan: berapa $P$ untuk cahaya terpolarisasi linear sempurna ($I_{\\min}=0$)? (jawaban: $1{,}00$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koherensi spasial–temporal tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum masuk ke dinamika energi di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cahaya tak terpolarisasi berarti vektor $\mathbf{E}$ bernilai nol di setiap saat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Rapat Energi Listrik, Magnetik, dan Teorema Poynting</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana energi tersimpan di dalam medan listrik dan magnetik gelombang EM, dan bagaimana hukum kekekalan energi terwujud dalam teorema Poynting.</p>
  <details>
  <summary><h3>A. Rapat Energi Listrik dan Magnetik pada Gelombang EM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rapat energi $u_e$ dan $u_B$ pada gelombang datar vakum dan membuktikan kesetaraannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan $u_e(z,t)=u_B(z,t)$ di setiap titik dan setiap saat untuk gelombang datar berjalan.</p>
  <h4>Poin bahasan</h4>
  <p>Rapat energi listrik $u_e=\frac{1}{2}\varepsilon_0 E^2$, rapat energi magnetik $u_B=\frac{1}{2\mu_0}B^2$, rapat energi total $u=u_e+u_B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$u_B=\frac{B^2}{2\mu_0}=\frac{E^2}{2\mu_0 c^2}=\frac{1}{2}\varepsilon_0 E^2=u_e\implies u=\varepsilon_0 E^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $B=E/c$ dan $c^2=1/(\mu_0\varepsilon_0)$ ke dalam $u_B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $E_0=100$ V/m, rapat energi puncak $u_{\max}=\varepsilon_0 E_0^2\approx 8{,}85\times 10^{-8}$ J/m³ dan rata-ratanya $\langle u\rangle=\frac{1}{2}\varepsilon_0 E_0^2\approx 4{,}43\times 10^{-8}$ J/m³ [S1]. Latihan: hitung $\langle u_e\rangle$ dan $\langle u_B\rangle$ secara terpisah (jawaban: masing-masing $2{,}21\times 10^{-8}$ J/m³).</p>
  <h4>Batas Cakupan</h4>
  <p>Kesetaraan sesaat $u_e=u_B$ berlaku untuk gelombang berjalan; pada gelombang berdiri energi bertukar antara $u_e$ dan $u_B$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar hubungan $\langle u\rangle=I/c$ di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $u=\frac{1}{2}\varepsilon_0 E^2$ (melupakan setengah energi dari medan magnetik).</p>
  </details>
  <details>
  <summary><h3>B. Rata-rata Waktu Kuadrat Sinus dan Kosinus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan rata-rata satu periode $\langle\cos^2\rangle=1/2$ dan teorema nilai rata-rata fasor kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai rata-rata waktu hasil kali dua medan harmonik real menggunakan fasor.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai RMS $E_{\text{rms}}=E_0/\sqrt{2}$; rumus $\langle\mathbf{A}\cdot\mathbf{B}\rangle=\frac{1}{2}\operatorname{Re}[\tilde{\mathbf{A}}\cdot\tilde{\mathbf{B}}^*]$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\langle\cos^2(kz-\omega t)\rangle=\frac{1}{T}\int_0^T\cos^2(kz-\omega t)\,dt=\frac{1}{2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konjugat kompleks sebelum mengambil bagian real saat merata-ratakan produk harmonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $E_0=141{,}4$ V/m, $E_{\\text{rms}}=100{,}0$ V/m dan $\langle u\rangle=\varepsilon_0 E_{\\text{rms}}^2\approx 8{,}85\times 10^{-8}$ J/m³ [S1]. Latihan: hitung $E_0$ jika $E_{\\text{rms}}=27{,}4$ V/m (jawaban: $38{,}7$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk gelombang periodik pada selang rata-rata bilangan bulat periode.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di Bab 8.B dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $E_0$ langsung di rumus $I=E_{\text{rms}}^2/Z_0$ sehingga kelebihan faktor 2.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Teorema Poynting Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan laju kerja gaya Lorentz pada muatan dengan perubahan energi medan dan fluks energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan menafsirkan setiap suku dalam teorema Poynting.</p>
  <h4>Poin bahasan</h4>
  <p>Laju kerja $\mathbf{J}\cdot\mathbf{E}$; fluks energi $\mathbf{S}=\frac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\partial u}{\partial t}+\nabla\cdot\mathbf{S}=-\mathbf{J}\cdot\mathbf{E}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $\mathbf{J}\cdot\mathbf{E}=\frac{1}{\mu_0}(\nabla\times\mathbf{B})\cdot\mathbf{E}-\varepsilon_0\mathbf{E}\cdot\partial_t\mathbf{E}$; 2) pakai identitas $\nabla\cdot(\mathbf{E}\times\mathbf{B})=\mathbf{B}\cdot(\nabla\times\mathbf{E})-\mathbf{E}\cdot(\nabla\times\mathbf{B})$; 3) substitusi Faraday.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ruang hampa ($\\mathbf{J}=0$) pada gelombang datar $E_x(z,t)=E_0\cos(kz-\omega t)$, periksa $\partial_t u=\varepsilon_0 E_0^2\omega\sin(2(kz-\omega t))$ dan $\partial_z S_z=-k\frac{E_0^2}{\mu_0 c}\sin(2(kz-\omega t))=-\partial_t u$ [S1]. Latihan: apa arti fisis $\mathbf{J}\cdot\mathbf{E}&gt;0$? (jawaban: medan menyerahkan energi ke partikel bermuatan, mis. pemanasan Joule).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas energi ikat termal atau disipasi non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan formal definisi vektor Poynting di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema Poynting menunjukkan energi berpindah di titik di mana $\mathbf{E}$ atau $\mathbf{B}$ statis saja (bahkan medan statis bersilangan dapat memiliki $\mathbf{S}\neq 0$ namun $\nabla\cdot\mathbf{S}=0$).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Integral Teorema Poynting dan Neraca Volume</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan teorema Poynting atas volume $V$ berpermukaan tertutup $\partial V$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung daya total yang mengalir keluar atau masuk permukaan tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Fluks $\oint_{\partial V}\mathbf{S}\cdot d\mathbf{a}$; daya Joule $P_J=\int_V\mathbf{J}\cdot\mathbf{E}\,d\tau$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$-\frac{d}{dt}\int_V u\,d\tau=\int_V\mathbf{J}\cdot\mathbf{E}\,d\tau+\oint_{\partial V}\mathbf{S}\cdot d\mathbf{a}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih permukaan kontrol (mis. silinder atau bola) yang menyelimuti sumber atau beban, lalu hitung laju energi masuk vs hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola imajiner berjari-jari $R=10$ m mengelilingi pemancar isotropik $P=100$ W; di keadaan tunak $\partial_t u=0$ sehingga $\oint\mathbf{S}\cdot d\mathbf{a}=100$ W dan $I=100/(4\pi\times 10^2)\approx 0{,}0796$ W/m² [S1]. Latihan: berapa intensitas di $R=20$ m? (jawaban: $0{,}0199$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan medium linear vakum di permukaan kontrol.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke hukum kuadrat terbalik Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik tanda vektor normal $d\mathbf{a}$ (mengarah ke luar volume).</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Energi pada Gelombang Berdiri</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan energi sesaat dan rata-rata pada gelombang berdiri versus gelombang berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan energi berpindah bolak-balik antar-simpul dan perut pada gelombang berdiri.</p>
  <h4>Poin bahasan</h4>
  <p>Fluks bersih rata-rata $\langle\mathbf{S}\rangle=0$; $\langle u_e\rangle=\frac{1}{2}\varepsilon_0(2E_0)^2\sin^2(kz)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_x=2E_0\sin(kz)\sin(\omega t)\implies B_y=\frac{2E_0}{c}\cos(kz)\cos(\omega t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $S_z=E_x B_y/\mu_0=\frac{E_0^2}{\mu_0 c}\sin(2kz)\sin(2\omega t)$, lalu rata-ratakan atas satu periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\sin(2\\omega t)$, rata-rata satu periode adalah tepat nol sehingga tidak ada energi neto mengalir [S1]. Latihan: di posisi simpul listrik ($kz=\\pi$), apakah energi magnetik sesaat nol? (jawaban: tidak, $B_y$ justru mencapai amplitudo maksimum $\\cos\\pi=-1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gelombang berdiri 1D ideal tanpa rugi dinding.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke Bahasan Bab 4.D dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira di simpul listrik tidak ada energi sama sekali di setiap waktu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Vektor Poynting dan Intensitas Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhitungan aliran daya elektromagnetik melalui vektor Poynting $\mathbf{S}$, intensitas rata-rata $I$, dan peluruhan daya terhadap jarak.</p>
  <details>
  <summary><h3>A. Vektor Poynting Sesaat untuk Gelombang Datar</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $\mathbf{S}=\frac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$ untuk gelombang datar maju dan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan arah aliran energi selalu searah vektor satuan rambat $\hat{\mathbf{k}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat $\hat{\mathbf{e}}\times(\hat{\mathbf{k}}\times\hat{\mathbf{e}})=\hat{\mathbf{k}}$; osilasi pada frekuensi ganda $2\omega$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{S}=c\varepsilon_0 E_0^2\cos^2(kz-\omega t)\,\hat{\mathbf{k}}=c u\,\hat{\mathbf{k}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\mathbf{B}=\frac{1}{c}\hat{\mathbf{k}}\times\mathbf{E}$ ke $\mathbf{S}=\frac{1}{\mu_0}\mathbf{E}\times\mathbf{B}$ dan gunakan identitas BAC–CAB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $E_0=200$ V/m ke $+\\hat{\\mathbf{z}}$, maka puncak $S_{\\max}=c\\varepsilon_0 E_0^2\\approx 106{,}1$ W/m² [S1]. Latihan: hitung $S_{\\max}$ bila $E_0$ dilipatgandakan menjadi $400$ V/m (jawaban: $424{,}4$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen Poynting non-radiatif di medan dekat (*near field*).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada intensitas rata-rata di Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi osilasi aliran daya sama dengan $\omega$ (sebenarnya $2\omega$).</p>
  </details>
  <details>
  <summary><h3>B. Intensitas $I$ sebagai Rata-rata Vektor Poynting</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan intensitas $I=|\langle\mathbf{S}\rangle|$ dengan $E_0$, $B_0$, $Z_0$, dan rapat energi rata-rata $\langle u\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $I$ dari $E_0$ atau $B_0$ serta kebalikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus setara intensitas: $I=\frac{1}{2}c\varepsilon_0 E_0^2=\frac{c}{2\mu_0}B_0^2=\frac{E_0 B_0}{2\mu_0}=\frac{E_0^2}{2Z_0}=c\langle u\rangle$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I=\langle S\rangle=\frac{1}{2}c\varepsilon_0 E_0^2=\frac{E_0^2}{2Z_0}=c\langle u\rangle$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu bentuk rumus sesuai besaran yang diketahui pada soal, lalu cek satuan akhir W/m².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konstanta surya $I=1361$ W/m² memberi $E_0=\sqrt{2Z_0 I}=\sqrt{2\times 376{,}73\times 1361}\approx 1013$ V/m dan $B_0=E_0/c\approx 3{,}38\ \mu\text{T}$ [S1]. Latihan: hitung rapat energi rata-rata cahaya matahari di puncak atmosfer Bumi (jawaban: $\langle u\rangle=1361/2{,}998\times 10^8\approx 4{,}54\ \mu\text{J/m}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada ruang hampa; di medium dielektrik $c$ diganti $v=c/n$ dan $\varepsilon_0$ diganti $\varepsilon$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung perhitungan tekanan radiasi di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $1/2$ saat input sudah dalam bentuk $E_{\text{rms}}$.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Kuadrat Terbalik untuk Sumber Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan peluruhan intensitas $I=P/(4\pi r^2)$ dari kekekalan daya di ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung intensitas dan amplitudo medan $E_0\propto 1/r$ pada jarak jauh dari sumber.</p>
  <h4>Poin bahasan</h4>
  <p>Luas bola $4\pi r^2$; peluruhan medan radiasi $1/r$ vs medan statis $1/r^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I(r)=\frac{P}{4\pi r^2}\implies E_0(r)=\sqrt{\frac{Z_0 P}{2\pi}}\frac{1}{r}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan $I_2/I_1=(r_1/r_2)^2$ atau hitung langsung $P/(4\pi r^2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lampu isotropik $P=60$ W pada jarak $r=2$ m memberi $I=60/(16\pi)\approx 1{,}19$ W/m² dan $E_0\approx 30{,}0$ V/m [S1]. Latihan: pada jarak $r=6$ m, berapa $I$ dan $E_0$? (jawaban: $0{,}133$ W/m² dan $10{,}0$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada berkas laser terkolimasi dekat atau medan dekat antena ($r\ll\lambda$).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar persamaan tautan Friis di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap intensitas dan amplitudo medan sama-sama meluruh sebagai $1/r^2$.</p>
  </details>
  <details>
  <summary><h3>D. Daya Berkas Terkolimasi (Laser) dan Luas Penampang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung intensitas dan medan puncak di dalam berkas laser berdaya kecil yang difokuskan ke bintik sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa laser 5 mW dapat memiliki medan listrik jauh lebih kuat daripada sinar matahari.</p>
  <h4>Poin bahasan</h4>
  <p>Luas penampang $A=\pi w^2$; intensitas rata-rata $I=P/A$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I=\frac{P}{\pi w^2}$; $E_0=\sqrt{\frac{2Z_0 P}{\pi w^2}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi jari-jari bintik dari mm atau $\mu$m ke meter, hitung luas $\pi w^2$, lalu hitung $I$ dan $E_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pointer laser $P=5$ mW dengan jari-jari bintik $w=1$ mm memiliki $A=3{,}14\times 10^{-6}$ m², $I=1592$ W/m² (melampaui matahari!), dan $E_0\approx 1095$ V/m [S1]. Latihan: jika difokuskan ke $w=10\ \mu\text{m}$, berapa $I$? (jawaban: $1{,}59\times 10^7$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan profil Gaussian $I(r)=I_0 e^{-2r^2/w^2}$ (rata-rata seragam dipakai sebagai pendekatan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke studi kasus laser di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah mW ke W atau menggunakan diameter alih-alih jari-jari pada $\pi w^2$.</p>
  </details>
  <details>
  <summary><h3>E. Notasi Desibel untuk Intensitas dan Daya (dBm, dBW)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skala logaritmik yang umum dipakai dalam komunikasi dan optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi antara W, mW, dBW, dan dBm dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $L_{\text{dBW}}=10\log_{10}(P/1\text{ W})$; $L_{\text{dBm}}=10\log_{10}(P/1\text{ mW})=L_{\text{dBW}}+30$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(\text{dBm})=10\log_{10}\left(\frac{P(\text{W})}{10^{-3}\text{ W}}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan praktis: $+3$ dB $\approx 2\times$ daya, $+10$ dB $=10\times$ daya, $-3$ dB $\approx 0{,}5\times$ daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya $P=20$ W $=20\,000$ mW setara $10\log_{10}(20)\approx 13{,}0$ dBW atau $43{,}0$ dBm. Latihan: berapa daya dalam mW untuk sinyal $-20$ dBm? (jawaban: $0{,}01$ mW $=10\ \mu\text{W}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada konversi daya; penguatan tegangan memakai faktor $20\log_{10}$.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada anggaran tautan komunikasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $0$ dBm berarti daya nol (seharusnya $1$ mW).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Momentum Elektromagnetik dan Tekanan Radiasi</h2></summary>
<p><strong>Catatan:</strong> Gelombang EM tidak hanya membawa energi tetapi juga momentum linear sehingga dapat mendorong permukaan yang menyerap atau memantulkannya.</p>
  <details>
  <summary><h3>A. Rapat Momentum $\mathbf{g} = \mathbf{S}/c^2$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hubungan dasar rapat momentum medan elektromagnetik dan mengaitkannya dengan rapat energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rapat momentum rata-rata $\langle g\rangle=I/c^2$ dari intensitas gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Rapat momentum $\mathbf{g}=\varepsilon_0(\mathbf{E}\times\mathbf{B})=\mathbf{S}/c^2$; satuan $\text{kg}/(\text{m}^2\cdot\text{s})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{g}=\frac{1}{c^2}\mathbf{S}\implies\langle g\rangle=\frac{I}{c^2}=\frac{\langle u\rangle}{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dimensi: $(W/m^2)/(m^2/s^2)=(\text{kg}\cdot\text{m}^2/\text{s}^3)/(\text{m}^4/\text{s}^2)=\text{kg}/(\text{m}^2\cdot\text{s})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cahaya matahari $I=1361$ W/m² membawa rapat momentum $\langle g\rangle=1361/(2{,}998\times 10^8)^2\approx 1{,}51\times 10^{-14}\ \text{kg}/(\text{m}^2\cdot\text{s})$ [S1]. Latihan: hitung momentum dalam volume $1\ \text{m}^3$ berkas cahaya $I=300$ W/m² (jawaban: $3{,}34\times 10^{-15}\ \text{kg}\\cdot\text{m/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tensor tegangan Maxwell lengkap (tersedia di [S1, S2]).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke tekanan radiasi di Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $g=I/c$ (itu tekanan radiasi, bukan rapat momentum).</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Radiasi: Serapan vs Pantulan Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gaya per satuan luas pada permukaan hitam (menyerap) dan cermin ideal (memantulkan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung gaya radiasi $F=IA/c$ (serap) dan $F=2IA/c$ (pantul normal).</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan momentum $\Delta p=p$ (serap) vs $\Delta p=2p$ (pantul); luas $A$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{rad,serap}}=\frac{I}{c}$; $P_{\text{rad,pantul}}=\frac{2I}{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah permukaan menyerap atau memantul, lalu hitung $P_{\text{rad}}$ dan $F=P_{\text{rad}}A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinar matahari $I=1361$ W/m² menekan penyerap hitam dengan $P_{\text{rad}}=4{,}54\ \mu\text{Pa}$ dan cermin ideal dengan $9{,}08\ \mu\text{Pa}$ [S1]. Latihan: hitung gaya pada cermin ideal seluas $100\ \text{m}^2$ yang menghadap tegak lurus ke Matahari (jawaban: $9{,}08\times 10^{-4}$ N $\approx 0{,}91$ mN).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada datang normal ($\theta_i=0$); sudut miring dihitung di Bab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar aplikasi layar surya di Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tekanan radiasi cukup besar terasa oleh telapak tangan dari lampu ruangan biasa.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Radiasi pada Sudut Datang Miring</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan faktor proyeksi $\cos\theta$ dan komponen momentum normal $\cos\theta$ pada bidang miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung gaya normal dan tangensial akibat cahaya datang pada sudut $\theta$ terhadap normal.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor $\cos^2\theta$ pada komponen normal untuk penyerap dan cermin; reflektivitas $R$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{n,serap}}=\frac{I}{c}\cos^2\theta$; $P_{\text{n,pantul}}=\frac{2I}{c}\cos^2\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satu faktor $\cos\theta$ berasal dari penampang berkas efektif $A\cos\theta$, satu lagi dari proyeksi momentum normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sudut datang $\\theta=60^\circ$ ($\cos\theta=0{,}5$), tekanan normal berkurang menjadi $0{,}25\\times$ nilai datang tegak lurus: untuk $I=1361$ W/m² pada cermin, $P_n=9{,}08\times 0{,}25=2{,}27\ \mu\text{Pa}$ [S1]. Latihan: berapa $P_n$ pada penyerap hitam di $\\theta=45^\circ$? (jawaban: $2{,}27\ \mu\text{Pa}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan hamburan difus Lambertian pada permukaan kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada pemodelan orientasi layar surya.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan $\cos\theta$ sekali (melupakan penyempitan proyeksi luas).</p>
  </details>
  <details>
  <summary><h3>D. Layar Surya (*Solar Sail*) dan Percepatan Kecil Terus-menerus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung percepatan wahana layar surya bermassa rendah pada jarak 1 AU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengestimasi perubahan kecepatan $\Delta v$ selama berbulan-bulan akibat gaya kontinu kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Rapat massa layar $\sigma_m$ (g/m²); percepatan $a=2I/(\sigma_m c)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a=\frac{F}{m}=\frac{2IA}{c(\sigma_m A)}=\frac{2I}{\sigma_m c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $\sigma_m$ ke kg/m², hitung $a$, lalu kalikan lama waktu (dalam detik) untuk estimasi awal $\Delta v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: layar surya ideal dengan $\sigma_m=5\ \text{g/m}^2=5\times 10^{-3}\ \text{kg/m}^2$ di 1 AU mendapat $a=9{,}08\times 10^{-6}/(5\times 10^{-3})\approx 1{,}82\times 10^{-3}\ \text{m/s}^2$; dalam 10 hari ($8{,}64\times 10^5$ s) $\Delta v\approx 1570$ m/s [S1]. Latihan: hitung luas layar yang dibutuhkan untuk gaya $0{,}01$ N pada 1 AU (jawaban: $\approx 1101\ \text{m}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan variasi jarak $r$ dari Matahari ($I\propto 1/r^2$) dan efisiensi refleksi $&lt;100\%$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke studi kasus matahari di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira layar surya digerakkan oleh angin matahari (partikel plasma) sebagai gaya utama; sebenarnya tekanan foton jauh lebih dominan.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Klasik $p = E/c$ dan Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa hubungan energi–momentum $p=E/c$ sudah muncul dalam elektrodinamika klasik sebelum kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung momentum pulsa laser energi $U$ dan menghubungkannya dengan konsep foton.</p>
  <h4>Poin bahasan</h4>
  <p>Energi pulsa $U$, momentum total $p=U/c$, momentum foton tunggal $h/\lambda$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p=\frac{U}{c}$; untuk satu foton $U=hf\implies p=\frac{hf}{c}=\frac{h}{\lambda}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi energi total pulsa (Joule) dengan $c$ untuk memperoleh momentum (kg·m/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa laser berenergi $U=3{,}0$ J membawa momentum $p=3{,}0/(3{,}00\times 10^8)=1{,}0\times 10^{-8}\ \text{kg}\\cdot\text{m/s}$ [S1]. Latihan: hitung gaya dorong rata-rata bila pulsa 3,0 J ditembakkan 10 kali per detik ke penyerap hitam (jawaban: $1{,}0\times 10^{-7}$ N).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optika kuantum penuh atau efek Compton.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum perbandingan gelombang mekanika Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap momentum gelombang EM hanya ada dalam fisika kuantum.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Perbandingan Gelombang EM dengan Gelombang Mekanika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan gelombang EM di antara gelombang tali, bunyi, dan permukaan air untuk memperjelas apa yang sama secara matematis dan apa yang berbeda secara fisis.</p>
  <details>
  <summary><h3>A. Kesamaan Bentuk Persamaan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan persamaan gelombang dawai, bunyi fluida, dan medan EM vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan variabel simpangan, konstanta pemulih, inersia, dan kecepatan rambat.</p>
  <h4>Poin bahasan</h4>
  <p>Dawai: $v=\sqrt{T/\mu}$; bunyi: $v=\sqrt{B/\rho}$; EM vakum: $c=1/\sqrt{\varepsilon_0\mu_0}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\partial^2\psi}{\partial z^2}=\frac{1}{v^2}\frac{\partial^2\psi}{\partial t^2}$ (pola universal) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi besaran yang berosilasi $\psi$ dan dua parameter sifat sistem yang menentukan $v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dawai $T=100$ N dan $\mu=0{,}01$ kg/m, $v=100$ m/s; untuk meniru $c=3\times 10^8$ m/s diperlukan tegangan tak masuk akal $T=\mu c^2=9\times 10^{14}$ N [S1]. Latihan: hitung laju bunyi di udara ($B=1{,}42\times 10^5$ Pa, $\\rho=1{,}21$ kg/m³) (jawaban: $\approx 343$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gelombang permukaan air non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka perbandingan sifat medium di Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena persamaan diferensialnya sama maka sifat mediumnya juga identik.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Medium dan Ketiadaan Eter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bunyi berhenti di ruang hampa sedangkan cahaya melintasi antargalaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme rambatan osilasi atom/molekul vs kopling medan listrik–magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Tumbukan elastis medium vs hukum Faraday–Maxwell–Ampère; eksperimen Michelson–Morley (1887).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji lonceng dalam tabung vakum: intensitas bunyi $\to 0$, cahaya tetap melewati kaca dan vakum [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan apakah besaran yang berosilasi bergantung pada perpindahan massa lokal atau perubahan nilai medan di ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cahaya dari galaksi Andromeda berjarak $2{,}54\times 10^6$ tahun cahaya merambat melalui ruang hampa ekstrem ($\sim 1$ atom/cm³) tanpa melambat drastis [S1]. Latihan: mengapa astronot di luar pesawat memakai radio (EM) alih-alih suara langsung? (jawaban: bunyi memerlukan medium gas untuk membawa gelombang tekanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan transformasi Lorentz.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsistensi dengan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang EM 'menumpang' udara dan melambat drastis ketika udara dipompa keluar.</p>
  </details>
  <details>
  <summary><h3>C. Transversal vs Longitudinal dan Derajat Kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemampuan polarisasi antara gelombang dawai (2 transversal), bunyi gas (1 longitudinal), dan EM vakum (2 transversal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gelombang bunyi di udara tidak dapat dipolarisasi dengan kisi celah.</p>
  <h4>Poin bahasan</h4>
  <p>Polarisasi hanya berlaku pada gelombang transversal; sifat $\mathbf{k}\perp\mathbf{E},\mathbf{B}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah mode polarisasi bebas: bunyi udara $=1$; tali $=2$; EM vakum $=2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah simpangan gelombang tegak lurus atau sejajar terhadap vektor rambat $\mathbf{k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kacamata polaroid dapat memblokir silau pantulan aspal (EM transversal), tetapi tidak dapat memblokir bunyi klakson (longitudinal). Latihan: apakah gelombang geser (*S-wave*) gempa bumi dapat dipolarisasi? (jawaban: ya, karena bersifat transversal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode longitudinal gelombang plasma (Buku 30–31).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali ke Bab 6 (polarisasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua gelombang yang memiliki frekuensi dan panjang gelombang bisa dipolarisasi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Intensitas dan Energi: $I \propto A^2$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesamaan kuadrat amplitudo pada energi dawai, bunyi, dan EM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan koefisien proporsionalitas intensitas bunyi vs EM.</p>
  <h4>Poin bahasan</h4>
  <p>Bunyi: $I=\frac{1}{2}\rho v \omega^2 s_0^2=\frac{(\Delta P_0)^2}{2\rho v}$; EM: $I=\frac{E_0^2}{2Z_0}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_{\text{bunyi}}=\frac{(\Delta P_0)^2}{2Z_{\text{akustik}}}$; $I_{\text{EM}}=\frac{E_0^2}{2Z_0}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan analogi impedansi akustik $Z_{\text{akustik}}=\rho v$ dengan impedansi vakum $Z_0=\sqrt{\mu_0/\varepsilon_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bunyi ambang sakit $I=1$ W/m² di udara ($Z_{\\text{akustik}}=415\ \text{Pa}\\cdot\\text{s/m}$) memberi $\\Delta P_0=\\sqrt{2\times 415\times 1}=28{,}8$ Pa, sedangkan EM $I=1$ W/m² memberi $E_0=27{,}4$ V/m [S1]. Latihan: bila amplitudo $E_0$ atau $\\Delta P_0$ dinaikkan $3\\times$, berapa kali lipat $I$? (jawaban: $9\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada medium linear tanpa efek gelombang kejut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep impedansi di Bab 5.D dan 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $I_{\text{EM}}$ bergantung pada $\omega^2$ seperti bunyi ketika amplitudo $E_0$ dijaga konstan.</p>
  </details>
  <details>
  <summary><h3>E. Efek Doppler Gelombang EM vs Bunyi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pergeseran frekuensi akibat gerak relatif sumber dan pengamat (berbeda karena EM tak memiliki medium acuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran Doppler klasik non-relativistik $\Delta f/f\approx v_r/c$ untuk radar dan astronomi.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan $v\ll c$: $f'\approx f(1\pm v/c)$; simetri gerak sumber vs pengamat pada EM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\Delta f}{f}\approx\frac{v_r}{c}$ ($v_r\ll c$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk radar pantul pada target bergerak, gunakan faktor 2 karena pergeseran terjadi dua kali (datang dan pantul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radar lalu lintas $f=10$ GHz memantul dari mobil mendekat $v=30$ m/s menghasilkan pergeseran $\\Delta f=2f(v/c)=2(10^{10})(30/3\times 10^8)=2000$ Hz [S1]. Latihan: hitung $\\Delta f$ bila mobil melaju $15$ m/s (jawaban: $1000$ Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi penuh Doppler relativistik dibahas di rumpun Relativitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh praktis perbandingan sebelum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 pada pengukuran Doppler radar pantul.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Gelombang EM dalam Medium Dielektrik Linear dan Indeks Bias</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan gelombang dari vakum ke medium dielektrik linear, homogen, dan isotropik agar pembaca memahami perubahan laju rambat, panjang gelombang, dan impedansi.</p>
  <details>
  <summary><h3>A. Maxwell dalam Dielektrik Linear Tanpa Muatan Bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengganti $\varepsilon_0\to\varepsilon=\varepsilon_r\varepsilon_0$ dan $\mu_0\to\mu=\mu_r\mu_0$ pada persamaan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan laju rambat $v=1/\sqrt{\varepsilon\mu}$ dan indeks bias $n=c/v$.</p>
  <h4>Poin bahasan</h4>
  <p>Permitivitas relatif $\varepsilon_r$, permeabilitas relatif $\mu_r$, indeks bias $n=\sqrt{\varepsilon_r\mu_r}\approx\sqrt{\varepsilon_r}$ (bahan non-magnetik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v=\frac{1}{\sqrt{\varepsilon\mu}}=\frac{c}{n}$; $n=\sqrt{\varepsilon_r\mu_r}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bahan optik non-magnetik ($\mu_r\approx 1$), hitung $n\approx\sqrt{\varepsilon_r}$ pada frekuensi yang relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kaca kuarsa memiliki $n\\approx 1{,}46$ sehingga laju cahaya di dalamnya $v=c/1{,}46\\approx 2{,}05\\times 10^8$ m/s [S1]. Latihan: hitung indeks bias jika $v=2{,}25\\times 10^8$ m/s (air) (jawaban: $n\\approx 1{,}33$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai $\varepsilon_r$ statis (mis. air $\varepsilon_r=80$) untuk cahaya tampak karena efek dispersi frekuensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung indeks bias air untuk cahaya tampak sebagai $\sqrt{80}\approx 8{,}9$ alih-alih $1{,}33$.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Tetap vs Panjang Gelombang Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa warna cahaya (frekuensi $f$) tidak berubah saat memasuki air atau kaca, sedangkan $\lambda$ memendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang gelombang dalam medium $\lambda_n=\lambda_0/n$ dan bilangan gelombang $k_n=nk_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Kontinuitas batas fase antar-medium memaksa $f$ tetap; $\lambda_n=v/f=\lambda_0/n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\text{med}}=f_0$; $\lambda_{\text{med}}=\frac{\lambda_0}{n}$; $k_{\text{med}}=n k_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi panjang gelombang vakum $\lambda_0$ dengan indeks bias $n$ untuk mendapat panjang gelombang di medium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laser He-Ne ($\\lambda_0=632{,}8$ nm) di dalam kaca $n=1{,}50$ memiliki $\\lambda_{\\text{med}}=421{,}9$ nm, namun frekuensinya tetap $4{,}74\\times 10^{14}$ Hz [S1]. Latihan: hitung $\\lambda_{\\text{med}}$ di dalam intan ($n=2{,}42$) (jawaban: $261{,}5$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas absorpsi atau pergeseran frekuensi non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat optika fisis dan interferensi tipis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cahaya merah di udara berubah menjadi ungu di kaca karena $\lambda$ menjadi 422 nm.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi dan Intensitas di Dalam Medium</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus $B_0=E_0/v$, impedansi $Z=\sqrt{\mu/\varepsilon}$, dan intensitas $I=\frac{1}{2}v\varepsilon E_0^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung impedansi dan intensitas gelombang datar di medium non-magnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Impedansi medium $Z\approx Z_0/n$; intensitas $I=\frac{1}{2}nc\varepsilon_0 E_0^2=\frac{E_0^2}{2Z}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Z=\sqrt{\frac{\mu}{\varepsilon}}\approx\frac{Z_0}{n}$; $I=\frac{1}{2}\varepsilon v E_0^2=\frac{n E_0^2}{2Z_0}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $Z=376{,}73/n$, lalu substitusikan ke $I=E_0^2/(2Z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam kaca ($n=1{,}50$, non-magnetik), $Z=376{,}73/1{,}50\\approx 251{,}2\\,\\Omega$; gelombang $E_0=100$ V/m membawa $I=19{,}9$ W/m² (vs $13{,}3$ W/m² di vakum) [S1]. Latihan: hitung $Z$ di dalam air untuk cahaya tampak ($n=1{,}33$) (jawaban: $283{,}3\\,\\Omega$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rugi dielektrik $\tan\delta$ dan konduktivitas $\sigma$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan koefisien pantul normal di Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $I=E_0^2/(2Z_0)$ tanpa memasukkan faktor $n$ ketika berada di dalam kaca atau air.</p>
  </details>
  <details>
  <summary><h3>D. Pantulan dan Transmisi Normal (Pratinjau Fresnel)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi daya yang dipantulkan pada antarmuka dua medium dengan datang tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rumus reflektansi $R=[(n_1-n_2)/(n_1+n_2)]^2$ dan transmitansi $T=1-R$.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kekekalan energi $R+T=1$; pembalikan fase $180^\circ$ bila $n_2&gt;n_1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R=\left(\frac{n_1-n_2}{n_1+n_2}\right)^2$; $T=\frac{4n_1 n_2}{(n_1+n_2)^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $n_1$ dan $n_2$, kuadratkan selisih dibagi jumlah, dan periksa $R+T=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada antarmuka udara–kaca ($n_1=1{,}00$, $n_2=1{,}50$), $R=(0{,}5/2{,}5)^2=0{,}04$ (4% dipantulkan) dan $T=0{,}96$ (96% diteruskan) [S1]. Latihan: hitung $R$ pada antarmuka udara–intan ($n_2=2{,}42$) (jawaban: $\approx 0{,}172$ atau 17,2%).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk datang normal; pantulan miring dan sudut Brewster dibahas pada buku Optika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara singkat mengapa kaca jendela memantulkan bayangan samar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $T=E_T^2/E_I^2$ tanpa mengikutsertakan faktor $n_2/n_1$.</p>
  </details>
  <details>
  <summary><h3>E. Dispersi, Kecepatan Fase, dan Kecepatan Grup</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas ketergantungan $n(\omega)$ yang membuat pulsa melebar dan memisahkan warna prisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kecepatan fase $v_p=\omega/k$ dan kecepatan grup $v_g=d\omega/dk$.</p>
  <h4>Poin bahasan</h4>
  <p>Dispersi normal ($dn/d\omega&gt;0$); kecepatan paket energi $v_g$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_g=\frac{d\omega}{dk}=\frac{c}{n+\omega(dn/d\omega)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $v_p$ dan $v_g$: bila $dn/d\omega=0$ (vakum), maka $v_g=v_p=c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di kaca dengan $n=1{,}50$ dan $\omega(dn/d\\omega)=0{,}03$, $v_p=2{,}00\times 10^8$ m/s dan $v_g=c/1{,}53\\approx 1{,}96\times 10^8$ m/s [S1]. Latihan: kapan $v_g=v_p$? (jawaban: pada medium non-dispersif di mana $dn/d\\omega=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dispersi anomal ekstrem atau serapan resonansi Lorentz penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke spektrum EM di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan fase selalu harus lebih kecil daripada $c$ (di plasma $v_p&gt;c$, namun $v_g&lt;c$).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Spektrum Elektromagnetik dan Kaitan Panjang Gelombang–Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Persamaan gelombang Maxwell tidak membatasi frekuensi; seluruh spektrum dari gelombang radio kilometer hingga sinar gamma sub-atomik adalah solusi yang sama.</p>
  <details>
  <summary><h3>A. Skala Spektrum Radio hingga Sinar Gamma</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pembagian tujuh pita utama spektrum EM menurut frekuensi dan panjang gelombang di vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi sembarang $f$ ke $\lambda$ dan mengklasifikasikan pitanya.</p>
  <h4>Poin bahasan</h4>
  <p>Radio, gelombang mikro, inframerah, tampak ($\approx 400$–$700$ nm), ultraviolet, sinar-X, sinar gamma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda f=c\approx 3{,}00\times 10^8\ \text{m/s}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek orde besar pangkat 10 dari $f$ (Hz) untuk menempatkan pada pita yang benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal FM $f=100$ MHz memiliki $\\lambda=3{,}00$ m (pita radio VHF), sedangkan sinar-X $f=3\\times 10^{18}$ Hz memiliki $\\lambda=0{,}10$ nm [S1]. Latihan: tentukan pita dan panjang gelombang untuk $f=30$ GHz (jawaban: $\\lambda=1{,}00$ cm, gelombang mikro / mm-wave).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas antar-pita bersifat konvensi teknologi, bukan pemisah fisis tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta pita komunikasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinar gamma dan gelombang radio adalah dua jenis gaya alam yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Cahaya Tampak sebagai Jendela Sempit</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti betapa sempitnya rentang optik mata manusia ($\sim 380$–$750$ nm) dibanding bentang spektrum EM total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rentang frekuensi cahaya tampak dalam THz.</p>
  <h4>Poin bahasan</h4>
  <p>Merah ($\sim 700$ nm, $430$ THz) hingga ungu ($\sim 400$ nm, $750$ THz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta f=c\left(\frac{1}{\lambda_{\text{ungu}}}-\frac{1}{\lambda_{\text{merah}}}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $f$ pada kedua ujung panjang gelombang lalu ambil selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antara 700 nm ($428$ THz) dan 400 nm ($750$ THz), lebar pita cahaya tampak adalah $\\Delta f\\approx 322$ THz [S1]. Latihan: berapa panjang gelombang untuk cahaya hijau $f=550$ THz? (jawaban: $545$ nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisiologi sel kerucut retina secara medis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konteks warna di Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lebar pita tampak mencakup sebagian besar spektrum EM.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi Energi Foton dan Batas Model Klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan frekuensi dengan energi foton $E=hf$ untuk menandai kapan efek kuantum mulai mendominasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi foton dalam eV di pita radio, tampak, dan sinar-X.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta Planck $h=6{,}626\times 10^{-34}\ \text{J}\cdot\text{s}$; rumus praktis $E(\text{eV})\approx 1240/\lambda(\text{nm})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E=hf=\frac{hc}{\lambda}\approx\frac{1240\ \text{eV}\cdot\text{nm}}{\lambda(\text{nm})}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus praktis eV untuk cepat membandingkan energi foton terhadap energi ionisasi ($\sim 10$ eV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cahaya merah 620 nm memiliki $E\\approx 2{,}00$ eV (non-ionisasi), sedangkan UV-C 100 nm memiliki $E\\approx 12{,}4$ eV (mampu mengionisasi) [S1]. Latihan: hitung energi foton sinyal Wi-Fi 2,4 GHz ($\\lambda=12{,}5$ cm) (jawaban: $\\approx 9{,}9\\times 10^{-6}$ eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Model gelombang klasik tetap akurat ketika jumlah foton per volume $\lambda^3$ sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan radiasi non-ionisasi vs ionisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan intensitas tinggi (banyak foton) dengan energi tinggi per foton.</p>
  </details>
  <details>
  <summary><h3>D. Jendela Atmosfer Bumi untuk Transmisi EM</h3></summary>
  <p><strong>Catatan:</strong> Mengulas secara ringkas pita mana yang lolos atmosfer (optik dan radio) dan mana yang diserap (UV, sinar-X, gamma, sebagian IR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi alasan astronomi berbasis darat terbatas pada jendela radio dan optik.</p>
  <h4>Poin bahasan</h4>
  <p>Serapan ozon ($\text{O}_3$), uap air ($\text{H}_2\text{O}$), dan karbon dioksida ($\text{CO}_2$); pantulan ionosfer pada HF (&lt;30 MHz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela optik utama: $\sim 300$–$1100$ nm; jendela radio utama: $\sim 1$ cm–$10$ m [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan frekuensi misi observasi atau komunikasi satelit dengan jendela atmosfer yang transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teleskop sinar-X harus ditempatkan di luar angkasa karena foton 1–10 keV diserap habis oleh atmosfer atas Bumi. Latihan: mengapa satelit telekomunikasi memakai pita C/Ku/Ka (4–30 GHz) dan bukan pita sinar-X? (jawaban: atmosfer transparan terhadap pita GHz dan energi fotonnya non-ionisasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan transfer radiasi atmosferik lapis demi lapis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tautan komunikasi di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh frekuensi spektrum EM menembus atmosfer Bumi dengan mudah.</p>
  </details>
  <details>
  <summary><h3>E. Peran Skala Panjang Gelombang terhadap Ukuran Benda</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perbandingan $\lambda/d$ dengan fenomena difraksi vs optika geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah gelombang membelok melewati rintangan atau membentuk bayangan tajam.</p>
  <h4>Poin bahasan</h4>
  <p>Batas difraksi ($\lambda\gtrsim d$) vs batas sinar/geometri ($\lambda\ll d$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter perbandingan dimensi: $\lambda/d$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan panjang gelombang dengan ukuran bukaan, gedung, atau kisi layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal AM 1 MHz ($\\lambda=300$ m) mudah melentur di balik bukit ($d\\sim 100$ m), sedangkan cahaya tampak ($\\lambda\\sim 0{,}5\ \mu\text{m}$) terhalang rapat oleh dinding. Latihan: mengapa pintu microwave berkisi lubang $\\sim 1$ mm aman menahan kebocoran 2,45 GHz ($\\lambda=12{,}2$ cm)? (jawaban: karena diameter lubang jauh lebih kecil dari $\\lambda$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral difraksi Fraunhofer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke panjang antena komunikasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang radio selalu merambat lurus seperti sinar laser tanpa melentur.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Komunikasi: Tautan Radio, Modulasi, dan Daya Pancar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan persamaan gelombang, kecepatan cahaya, impedansi, polarisasi, dan hukum kuadrat terbalik langsung ke dasar sistem komunikasi nirkabel.</p>
  <details>
  <summary><h3>A. Mengapa Sinyal Informasi Perlu Gelombang Pembawa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua alasan fisis mengapa suara manusia (20 Hz–20 kHz) tidak dipancarkan langsung sebagai gelombang radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran antena seperempat gelombang untuk sinyal audio vs sinyal pembawa MHz/GHz.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran antena resonansi $L\approx\lambda/4$; multiplexing frekuensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_{\text{antena}}\approx\frac{\lambda}{4}=\frac{c}{4f}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi frekuensi $f$ ke $c/(4f)$ untuk membandingkan ukuran antena praktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suara 1 kHz memerlukan antena $L=3\times 10^8/(4\times 10^3)=75$ km, sedangkan pembawa FM 100 MHz cukup $L=0{,}75$ m [S1]. Latihan: hitung panjang antena $\\lambda/4$ untuk sinyal seluler 2,5 GHz (jawaban: $3{,}0$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jaringan pencocokan impedansi antena (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke modulasi di Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suara yang keluar dari mikrofon langsung berubah menjadi gelombang EM pada frekuensi suara.</p>
  </details>
  <details>
  <summary><h3>B. Modulasi Amplitudo (AM) dan Frekuensi (FM) Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menulis ekspresi matematika sederhana sinyal termodulasi sebagai variasi $E_0(t)$ atau $\omega(t)$ pada gelombang pembawa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali sinyal AM dan FM dari persamaan gelombang datar.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks modulasi AM $m$; deviasi frekuensi maksimum FM $\Delta f$; lebar pita.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{AM}}(t)=E_c[1+m\cos(\omega_m t)]\cos(\omega_c t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah informasi $m(t)$ tersimpan pada selubung amplitudo atau di dalam argumen fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stasiun AM $f_c=1000$ kHz dengan nada $f_m=5$ kHz menghasilkan dua pita samping di $995$ kHz dan $1005$ kHz (lebar pita total $10$ kHz). Latihan: hitung persentase selisih amplitudo maksimum dan minimum jika $m=0{,}5$ (jawaban: rasio $1{,}5/0{,}5=3{,}0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema modulasi digital kompleks (QAM/OFDM).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh langsung pemanfaatan solusi gelombang datar Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira modulasi AM tidak menghasilkan frekuensi pita samping di luar $f_c$.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Tautan Ruang Bebas (Persamaan Friis)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya terima $P_r$ pada jarak $R$ menggunakan hukum kuadrat terbalik dan luas efektif antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi *free-space path loss* (FSPL) dalam bentuk linear dan dB.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi jalur ruang bebas $\text{FSPL}=(4\pi R/\lambda)^2$; penguatan antena $G_t,G_r$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_r=P_t G_t G_r\left(\frac{\lambda}{4\pi R}\right)^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $P_t$ ke dBW/dBm, kurangi $\text{FSPL (dB)}=20\log_{10}(4\pi R/\lambda)$, lalu tambahkan $G_t$ dan $G_r$ dalam dBi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $f=2{,}4$ GHz ($\\lambda=0{,}125$ m) pada jarak $R=100$ m dengan $G_t=G_r=1$, $P_r/P_t=(0{,}125/(400\\pi))^2\\approx 9{,}89\\times 10^{-9}$ atau $-80{,}0$ dB [S2]. Latihan: berapa tambahan rugi (dB) jika jarak digandakan menjadi 200 m? (jawaban: $6{,}0$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan redaman hujan, pepohonan, atau *multipath fading*.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 8.C dan 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rugi jarak sebagai $1/R$ alih-alih $1/R^2$ pada daya.</p>
  </details>
  <details>
  <summary><h3>D. Pencocokan Polarisasi pada Tautan Nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi daya akibat sudut miring $\theta$ antara antena pemancar dan penerima linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan polarisasi sirkular pada komunikasi satelit bergerak.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor rugi polarisasi $PLF=\cos^2\theta$ (hukum Malus antena).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_r=P_{r,\max}\cos^2\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan orientasi vektor $\mathbf{E}$ yang tiba dengan sumbu polarisasi antena penerima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika antena penerima miring $\\theta=30^\circ$ terhadap sinyal linear, $PLF=\\cos^2(30^\circ)=0{,}75$ (rugi $-1{,}25$ dB). Latihan: berapa rugi pada $\\theta=90^\circ$ (polarisasi silang ideal)? (jawaban: secara ideal sinyal nol / rugi tak hingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Antena nyata memiliki isolasi polarisasi silang terbatas ($\sim 20$–$30$ dB).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 6.D ke komunikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua antena yang jaraknya dekat tidak perlu memperhatikan orientasi polarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Daya Terima Minimum dan Jarak Jangkau Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi jangkauan maksimum tautan sederhana bila sensitivitas penerima $P_{r,\min}$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan Friis terhadap jarak $R_{\max}$.</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas penerima (mis. $-90$ dBm); batas derau termal $k_B T B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\max}=\frac{\lambda}{4\pi}\sqrt{\frac{P_t G_t G_r}{P_{r,\min}}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi seluruh daya dBm ke Watt (atau gunakan bentuk dB untuk mencari $\text{FSPL}_{\max}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: router Wi-Fi $P_t=100$ mW ($20$ dBm), $G_t=G_r=1$, $f=2{,}4$ GHz ($\\lambda=0{,}125$ m), sensitivitas $P_{r,\\min}=-80$ dBm ($10^{-11}$ W) memberi $R_{\\max}=(0{,}125/4\pi)\sqrt{10^{10}}\\approx 995$ m (ruang hampa ideal) [S2]. Latihan: berapa $R_{\\max}$ jika $P_t$ ditingkatkan $4\\times$ menjadi 400 mW? (jawaban: $1990$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangkauan dalam ruangan nyata jauh lebih kecil akibat dinding dan interferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum metode pengukuran Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menggandakan daya pancar akan menggandakan jarak jangkau (sebenarnya hanya $\sqrt{2}\times$).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Pengukuran Intensitas, Polarisasi, dan Verifikasi Eksperimental</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana besaran abstrak gelombang EM diukur di laboratorium serta sumber ketidakpastian yang sering muncul.</p>
  <details>
  <summary><h3>A. Pengukuran Kecepatan Cahaya di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merangkum metode cermin berputar, interferometri, dan pengukuran pulsa waktu tempuh (*time-of-flight*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $c$ dari selisih waktu tempuh pulsa laser di sepanjang serat atau udara.</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi waktu $\Delta t$, ketidakpastian relatif $\delta c/c=\sqrt{(\delta d/d)^2+(\delta t/t)^2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c=\frac{2d}{\Delta t}$ (lintasan pulang-pergi) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat jarak cermin $d$, ukur $\Delta t$ pada osiloskop cepat, lalu rambatkan ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa laser menempuh pulang-pergi ke cermin pada $d=15{,}00\\pm 0{,}01$ m dalam $\\Delta t=100{,}0\\pm 0{,}5$ ns memberi $c=3{,}00\\times 10^8$ m/s dengan ketidakpastian $\\approx 0{,}5\\%$ [S1]. Latihan: berapa persen ketidakpastian dominan pada contoh tersebut? (jawaban: dari $\\delta t/t=0{,}5\\%$ dibanding $\\delta d/d=0{,}067\\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan indeks bias udara $n\approx 1{,}00029$.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi tunda internal kabel koaksial detektor saat membaca $\Delta t$.</p>
  </details>
  <details>
  <summary><h3>B. Radiometer, Termopil, dan Kalibrasi Daya</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensor daya termal (termopil/kalorimeter) yang menyerap energi total dari fotodioda yang peka panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung intensitas dari kenaikan suhu penyerap air dalam percobaan sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Laju kalor $P=mc\,\Delta T/\Delta t$; responsivitas fotodioda (A/W).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I=\frac{P}{A}=\frac{m c_{\text{kalor}}\,\Delta T}{A\,\Delta t}$ (serapan ideal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur massa air, perubahan suhu, dan luas permukaan penerima sebelum membandingkan dengan alat ukur daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas lampu yang memanaskan $10$ g air ($c_{\\text{kalor}}=4186$ J/(kg·K)) pada pelat $A=20\ \text{cm}^2$ naik $2{,}0$ K dalam $100$ s menunjukkan $P=0{,}837$ W dan $I=418{,}6$ W/m². Latihan: jika hanya 80% cahaya terserap, berapa intensitas berkas sebenarnya? (jawaban: $523{,}3$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kehilangan panas konveksi dan radiasi ke lingkungan selama pemanasan.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva kalibrasi fotodioda 633 nm untuk mengukur laser 1064 nm tanpa koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Eksperimental Hukum Malus</h3></summary>
  <p><strong>Catatan:</strong> Merancang susunan sumber terpolarisasi, polarisator putar, dan detektor intensitas beserta analisis regresi linear $I$ vs $\cos^2\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji linearitas $I=I_{\text{latar}}+I_0\cos^2(\theta-\theta_0)$.</p>
  <h4>Poin bahasan</h4>
  <p>Derau latar ($I_{\text{latar}}$); pergeseran nol sudut ($\theta_0$); koefisien determinasi $R^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I(\theta)=I_{\text{latar}}+I_0\cos^2(\theta-\theta_0)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur pada sudut $0^\circ$ hingga $180^\circ$ tiap $10^\circ$, plot $I$ terhadap $\cos^2(\theta-\theta_0)$, lalu tarik garis lurus terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $I_{\\text{latar}}=2$ mW/m² dan $I(0^\circ)=102$ mW/m², maka $I_0=100$ mW/m² dan nilai prediksi di $\\theta=60^\circ$ adalah $2+100(0{,}25)=27$ mW/m² [S1]. Latihan: berapa intensitas di $\\theta=90^\circ$ bila ada cahaya latar 2 mW/m²? (jawaban: $2{,}0$ mW/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Polaroid nyata memiliki kebocoran polarisasi silang kecil ($\sim 10^{-3}$–$10^{-4}$).</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memadamkan lampu ruangan sehingga $I(90^\circ)$ tidak turun mendekati nol.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Gelombang Berdiri dengan *Slotted Line*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana detektor medan yang digeser sepanjang arah rambat mengukur panjang gelombang $\lambda$ dari jarak simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $f$ atau $\lambda$ dari posisi berturut-turut minimum tegangan detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak dua minimum berdekatan $d=\lambda/2$; rasio gelombang berdiri VSWR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda=2|z_{\min,2}-z_{\min,1}|$; $f=\frac{c}{\lambda}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat posisi 3–4 minimum berurutan untuk merata-ratakan jarak dan menekan kesalahan baca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemancar gelombang mikro menghasilkan minimum berturut-turut di $z=10{,}2$ cm, $11{,}7$ cm, $13{,}2$ cm, sehingga rata-rata $\\lambda/2=1{,}50$ cm, $\\lambda=3{,}00$ cm, dan $f=10{,}0$ GHz [S2]. Latihan: berapa jarak antara minimum ke-1 dan minimum ke-4? (jawaban: $3(\\lambda/2)=4{,}50$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada saluran/ruang udara bebas dispersi.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak dua minimum berturut-turut sama dengan satu panjang gelombang penuh $\lambda$.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Laboratorium Optik dan RF Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan keselamatan dasar saat bekerja dengan laser dan sumber gelombang mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali klasifikasi bahaya laser (Kelas 1–4) dan batas paparan daya rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Batas paparan mata untuk laser Kelas 2 ($\le 1$ mW tampak); kacamata pelindung spesifik $\lambda$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas optik kacamata: $\text{OD}=-\log_{10}(T)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu nilai OD dan rentang panjang gelombang pada bingkai kacamata pelindung sebelum menyalakan laser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kacamata OD 4 pada 532 nm memiliki transmitansi $T=10^{-4}$; berkas 1 W yang melewatinya teredam menjadi $0{,}1$ mW. Latihan: berapa redaman daya untuk kacamata OD 3? (jawaban: faktor $1000\\times$ atau $T=0{,}001$).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan edukatif dasar; kepatuhan resmi mengikuti standar ANSI Z136 / IEC 60825.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur praktikum Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kacamata pelindung laser merah (633 nm) saat mengoperasikan laser hijau (532 nm).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Numerik: Matahari, Laser, dan Antena Pemancar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan rumus seluruh buku ke dalam lima kasus numerik penuh dari astrofisika hingga rekayasa telekomunikasi.</p>
  <details>
  <summary><h3>A. Kasus 1: Sinar Matahari di Puncak Atmosfer Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya total Matahari, $I$, $E_0$, $B_0$, $\langle u\rangle$, dan $P_{\text{rad}}$ di 1 AU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekonsiliasi luminositas Matahari $L_\odot=3{,}828\times 10^{26}$ W dengan konstanta surya.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak 1 AU $=1{,}496\times 10^{11}$ m; luas bola $4\pi(\text{1 AU})^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I=\frac{L_\odot}{4\pi r^2}\approx 1361\ \text{W/m}^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berturut-turut $I$, $E_0=\sqrt{2Z_0 I}$, $B_0=E_0/c$, $\langle u\rangle=I/c$, dan $P_{\text{rad}}=2I/c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 1 AU, $I=1361$ W/m², $E_0=1013$ V/m, $B_0=3{,}38\ \mu\text{T}$, $\langle u\rangle=4{,}54\ \mu\text{J/m}^3$, dan tekanan pantul $9{,}08\ \mu\text{Pa}$ [S1]. Latihan: hitung $I$ dan $E_0$ di orbit Mars ($1{,}524$ AU) (jawaban: $I\\approx 586$ W/m², $E_0\\approx 664$ V/m).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan variasi eksentrisitas orbit Bumi ($\sim\pm 3{,}3\%$).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5, 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah jarak AU ke meter sebelum mengkuadratkan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Berkas Laser Terfokus dan Kekuatan Dielektrik Udara</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya minimum pulsa laser yang cukup untuk memicu percikan breakdown udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan medan listrik fokus laser terhadap medan breakdown udara ($\sim 3\times 10^6$ V/m).</p>
  <h4>Poin bahasan</h4>
  <p>Batas dielektrik udara $E_{\text{bd}}\approx 3{,}0\times 10^6$ V/m; luas bintik fokus $A=\pi w^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{bd}}=I_{\text{bd}}A=\frac{E_{\text{bd}}^2}{2Z_0}\pi w^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung intensitas breakdown $I_{\text{bd}}$ terlebih dahulu, lalu kalikan luas bintik fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $I_{\\text{bd}}=(3\times 10^6)^2/(2\times 376{,}73)\approx 1{,}19\times 10^{10}$ W/m²; untuk $w=5\ \mu\text{m}$ ($A=7{,}85\times 10^{-11}$ m²), daya yang diperlukan hanya $P_{\\text{bd}}\approx 0{,}94$ W [S1]. Latihan: hitung $P_{\\text{bd}}$ jika jari-jari fokus $w=50\ \mu\text{m}$ (jawaban: $\\approx 93{,}8$ W).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas breakdown optik udara berpulsa nanodetik aktual bisa lebih tinggi karena waktu ionisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai $E_{\text{bd}}$ udara bervariasi linear dengan daya, bukan kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Pemancar Radio FM dan Batas Paparan Medan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $I$, $E_0$, dan $B_0$ pada jarak aman di sekitar menara pemancar isotropik setara 10 kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai penurunan medan terhadap jarak dan membandingkannya dengan ambang umum referensi.</p>
  <h4>Poin bahasan</h4>
  <p>Daya ERP 10 kW; rumus $I=P/(4\pi r^2)$; $E_{\text{rms}}=\sqrt{Z_0 I}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{rms}}(r)=\sqrt{\frac{Z_0 P}{4\pi r^2}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $P=10^4$ W dan $r$, lalu hitung $I$, $E_{\text{rms}}$, dan $E_0=\sqrt{2}E_{\text{rms}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jarak $r=100$ m, $I=10^4/(4\pi\times 10^4)=0{,}0796$ W/m², $E_{\\text{rms}}=5{,}48$ V/m, dan $E_0=7{,}74$ V/m [S1]. Latihan: pada jarak berapa $E_{\\text{rms}}$ turun menjadi $1{,}0$ V/m? (jawaban: $r\\approx 548$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Model isotropik mengabaikan pola arah antena vertikal aktual dan pantulan tanah.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8.C dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur $E_0$ dan $E_{\text{rms}}$ saat membandingkan dengan baku mutu paparan.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Komunikasi Satelit Geostasioner</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran tautan lengkap dari orbit geostasioner ($R=35\,786$ km) pada frekuensi 12 GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung latensi, panjang gelombang, rugi jalur ruang bebas (FSPL), dan daya terima.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi Ku-band 12 GHz ($\lambda=2{,}50$ cm); daya pancar satelit 50 W ($17$ dBW).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSPL(dB)}=20\log_{10}\left(\frac{4\pi R}{\lambda}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $4\pi R/\lambda$, ambil $20\log_{10}$, lalu kurangkan dari $P_t+G_t+G_r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $4\pi(3{,}5786\times 10^7)/0{,}0250\approx 1{,}80\times 10^{10}$, sehingga $\\text{FSPL}\\approx 205{,}1$ dB; dengan $P_t=17$ dBW, $G_t=30$ dBi, $G_r=38$ dBi, daya terima $P_r=17+30+38-205{,}1=-120{,}1$ dBW ($-90{,}1$ dBm) [S2]. Latihan: hitung latensi satu arah (jawaban: $119{,}4$ ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan redaman hujan tropis ($2$–$10$ dB pada 12 GHz).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 3.E dan Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah jarak km menjadi meter atau cm menjadi meter dalam rasio $R/\lambda$.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Levitasi Optik Bola Mikro dengan Tekanan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya laser vertikal minimum untuk menyeimbangkan berat bola kaca mikroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyamakan gaya berat $mg$ dengan gaya dorong radiasi ideal $2P/c$.</p>
  <h4>Poin bahasan</h4>
  <p>Massa jenis kaca $\rho=2500$ kg/m³; jari-jari bola $a=5\ \mu\text{m}$; $g=9{,}81$ m/s².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$mg=\frac{2P}{c}\implies P=\frac{mgc}{2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung volume bola $\frac{4}{3}\pi a^3$, massa $m=\rho V$, lalu substitusi ke $P=mgc/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $V=5{,}24\times 10^{-16}\ \text{m}^3$, $m=1{,}31\times 10^{-12}$ kg, $mg=1{,}28\times 10^{-11}$ N, sehingga daya pantul ideal $P=1{,}28\times 10^{-11}(3\times 10^8)/2\approx 1{,}93$ mW [S1]. Latihan: berapa daya yang dibutuhkan bila bola menyerap sempurna (faktor 1 alih-alih 2)? (jawaban: $3{,}85$ mW).</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri pantulan bola nyata memiliki faktor efisiensi $&lt;1$ dibanding cermin datar.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 9.B dan Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya laser watt-an tidak mampu menggerakkan objek mikroskopik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Kesalahan Konseptual dan Batas Keabsahan Model Gelombang Datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan fisika yang paling sering muncul serta menjelaskan kapan model gelombang datar sederhana harus diganti dengan model lanjut.</p>
  <details>
  <summary><h3>A. Kesalahan Fase: Mengira E dan B Berbeda 90°</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham umum akibat gambar skema 3D yang membingungkan atau analogi induksi kuasi-statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bukti matematis bahwa $\mathbf{E}$ dan $\mathbf{B}$ mencapai puncak bersama di ruang hampa.</p>
  <h4>Poin bahasan</h4>
  <p>Kesefasean di vakum vs beda fase $90^\circ$ di gelombang berdiri / medan dekat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_x=E_0\cos(kz-\omega t)$ dan $B_y=\frac{E_0}{c}\cos(kz-\omega t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik $(z,t)$ tempat $E_x=0$; nilai $B_y$ juga nol di titik yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $kz-\omega t=\pi/2$, keduanya bernilai nol serentak; jika berbeda $90^\\circ$, maka rata-rata vektor Poynting $\langle\cos\phi\sin\phi\rangle=0$ sehingga gelombang tidak membawa energi! Latihan: pada kasus apa $\\mathbf{E}$ dan $\\mathbf{B}$ benar-benar berbeda fase $90^\\circ$? (jawaban: gelombang berdiri Bab 4.D atau di medan dekat reaktif).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas gelombang datar vakum dan konduktor non-ideal singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengoreksi miskonsepsi Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sumbu tegak lurus ruang ($\hat{\mathbf{x}}\perp\hat{\mathbf{y}}$) sebagai beda fase waktu $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Energi Medan Datar Tak Hingga di Bidang Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa gelombang datar sejati tidak dapat diproduksi secara fisik dan selalu merupakan hampiran lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung daya total gelombang datar pada luas penampang tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Daya $P=I\cdot A\to\infty$ saat $A\to\infty$; hampiran berkas Gaussian dan medan jauh ($r\gg\lambda$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P=\int_{\mathbb{R}^2} I\,dx\,dy\to\infty$ untuk $I=\text{konst}&gt;0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan wilayah di mana muka gelombang bola dari sumber jauh ($r\gg w^2/\lambda$) tampak datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang dari menara 10 km jauhnya yang masuk ke antena selebar 1 m hanya memiliki kelengkungan sagita $\Delta z\\approx w^2/(8r)=1/(8\times 10^4)=12{,}5\ \mu\text{m}\\ll\\lambda$ radio [S1]. Latihan: apakah gelombang di dalam ruangan $r=10$ cm dari antena 1 MHz ($\\lambda=300$ m) dapat dimodelkan sebagai gelombang datar? (jawaban: tidak, itu masih medan dekat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan solusi berkas Gaussian paraksial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas validitas Bab 4–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $E_0=cB_0$ di dekat kumparan atau kapasitor frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Menghitung Vektor Poynting dengan Bilangan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan bahaya mengalikan $\tilde{\mathbf{E}}\times\tilde{\mathbf{B}}$ langsung tanpa mengambil bagian real atau konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan hasil salah $\operatorname{Re}[\tilde{\mathbf{E}}\times\tilde{\mathbf{B}}]$ vs benar $\frac{1}{2}\operatorname{Re}[\tilde{\mathbf{E}}\times\tilde{\mathbf{B}}^*]$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas rata-rata produk kompleks harmonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\langle\mathbf{S}\rangle=\frac{1}{2\mu_0}\operatorname{Re}\left[\tilde{\mathbf{E}}\times\tilde{\mathbf{B}}^*\right]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan konjugasi kompleks pada $\tilde{\mathbf{B}}$ agar faktor $e^{-i\omega t}$ dan $e^{+i\omega t}$ saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\tilde{E}_x=E_0 e^{i(kz-\omega t)}$ dan $\tilde{B}_y=(E_0/c)e^{i(kz-\omega t)}$, maka $\tilde{E}_x\tilde{B}_y^*=E_0^2/c$ (tanpa $e^{2i(kz-\omega t)}$), sehingga $\langle S_z\rangle=E_0^2/(2\mu_0 c)$ [S1]. Latihan: apa yang terjadi jika lupa tanda bintang konjugat? (jawaban: muncul osilasi $e^{2i(kz-\omega t)}$ yang salah secara fisis untuk nilai rata-rata).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sinyal monokromatik dengan frekuensi sama.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan perhitungan Bab 7.B dan 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil $\operatorname{Re}[\tilde{\mathbf{E}}\times\tilde{\mathbf{B}}]$ untuk mencari daya rata-rata.</p>
  </details>
  <details>
  <summary><h3>D. Batas Klasik Saat Kerapatan Foton Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah foton per meter kubik untuk membedakan rezim gelombang klasik dari rezim kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan apakah detektor akan membaca arus kontinu atau klik foton tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Kerapatan foton $n_\gamma=\langle u\rangle/(hf)=I/(hfc)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_\gamma=\frac{I\lambda}{hc^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $I$ dan $\lambda$ ke dalam rumus untuk memperoleh jumlah foton dalam $1\ \text{m}^3$ atau $1\ \lambda^3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinar matahari 1361 W/m² pada $\\lambda=550$ nm memiliki $n_\\gamma\\approx 1{,}26\times 10^{13}$ foton/m³ (sangat klasik) [S1]. Latihan: hitung $n_\\gamma$ untuk sinyal Wi-Fi lemah $I=10^{-10}$ W/m² pada $\\lambda=12{,}5$ cm (jawaban: $\\approx 2{,}1\times 10^5$ foton/m³, masih ratusan foton per $\\lambda^3$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat antibunching foton tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena sinyal Wi-Fi lemah ($-100$ dBm) maka sifat gelombangnya hilang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Kewarasan Dimensi dan Batas Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 pemeriksaan cepat untuk mendeteksi kesalahan perhitungan gelombang EM sebelum menyerahkan jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan cek arah, cek skala $c$, cek faktor 2 rata-rata, cek dimensi, dan cek batas $n\to 1$.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 5 langkah: (1) $\mathbf{E}\times\mathbf{B}\parallel\hat{\mathbf{k}}$, (2) $E_0/B_0=c$, (3) $I=E_0^2/(2Z_0)$ vs $E_{\text{rms}}^2/Z_0$, (4) satuan SI, (5) saat $n=1$ kembali ke vakum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio wajib di vakum: $E_0/B_0\approx 3{,}00\times 10^8$ m/s dan $I/\langle u\rangle=c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan kelima pemeriksaan tersebut setelah setiap perhitungan selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang siswa menulis $E_0=30$ V/m, $B_0=10^{-5}$ T, maka cek rasio $E_0/B_0=3\times 10^6\neq c$ (tertangkap salah faktor 100!). Latihan: cek kewarasan klaim $I=100$ W/m² dengan $\\langle u\\rangle=10^{-6}$ J/m³ (jawaban: $I/\\langle u\\rangle=10^8\neq 3\times 10^8$, salah faktor 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist untuk gelombang datar vakum dan dielektrik non-dispersif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan mandiri Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil numerik tanpa memeriksa urutan pangkat sepuluh.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun lima paket latihan perhitungan terstruktur beserta kunci jawaban eksplisit yang merangkum seluruh topik utama Buku 32.</p>
  <details>
  <summary><h3>A. Latihan 1: Konversi Gelombang Datar Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menentukan seluruh parameter gelombang dari satu persamaan $\mathbf{E}(z,t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arah rambat, $\lambda$, $f$, $\mathbf{B}(z,t)$, $\langle\mathbf{S}\rangle$, dan $\langle u\rangle$.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan diberikan: $\mathbf{E}(y,t)=60\cos(4\pi y+1{,}2\pi\times 10^9 t)\hat{\mathbf{z}}$ V/m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$k=4\pi\text{ rad/m}$; $\omega=1{,}2\pi\times 10^9\text{ rad/s}$; arah $-\hat{\mathbf{y}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca $k,\omega$, dan arah; 2) hitung $\lambda=2\pi/k$ dan $f=\omega/(2\pi)$; 3) hitung $\mathbf{B}=\frac{1}{c}(\hat{\mathbf{k}}\times\mathbf{E})$; 4) hitung $I$ dan $\langle u\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: arah $-\hat{\mathbf{y}}$, $\lambda=0{,}50$ m, $f=600$ MHz, $\hat{\mathbf{k}}\times\hat{\mathbf{z}}=-\hat{\mathbf{y}}\times\hat{\mathbf{z}}=-\hat{\mathbf{x}}$, jadi $\mathbf{B}=-2{,}00\times 10^{-7}\cos(4\pi y+1{,}2\pi\times 10^9 t)\hat{\mathbf{x}}$ T, $I=60^2/(2\times 376{,}73)=4{,}78$ W/m². Latihan tambahan: hitung $\langle u\rangle$ (jawaban: $1{,}59\times 10^{-8}$ J/m³).</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang hampa ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 4, 5, 7, dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menghitung $(-\hat{\mathbf{y}})\times\hat{\mathbf{z}}$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Polarisasi dan Hukum Malus Bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman identifikasi polarisasi dan perhitungan transmitansi seri polarisator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jenis polarisasi dan intensitas keluar dari susunan tiga polarisator.</p>
  <h4>Poin bahasan</h4>
  <p>Dua gelombang ortogonal $E_{0x}=E_{0y}=8$ V/m dengan $\delta=+90^\circ$ lalu melewati polarisator berturut-turut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_{\text{masuk}}=\frac{E_{0x}^2+E_{0y}^2}{2Z_0}$; $I_n=I_{n-1}\cos^2(\Delta\theta_n)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung intensitas awal gelombang sirkular, lalu kalikan faktor transmitansi setiap polarisator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $I_{\text{masuk}}=(64+64)/(2\times 376{,}73)=0{,}170$ W/m². Polarisator pertama (mis. sumbu $x$) meloloskan $1/2$ daya: $I_1=0{,}085$ W/m². Polarisator kedua pada $45^\circ$ memberi $I_2=0{,}0425$ W/m². Latihan: jika ditambah polarisator ketiga pada $90^\circ$, berapa $I_3$? (jawaban: $0{,}0212$ W/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rugi refleksi antarmuka kaca.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira polarisator pertama memblokir gelombang sirkular seluruhnya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Tekanan Radiasi dan Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menguji perhitungan gaya radiasi datang normal dan miring pada cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan gaya pada permukaan hitam vs cermin sempurna pada sudut miring.</p>
  <h4>Poin bahasan</h4>
  <p>Laser $I=10^4$ W/m² mengenai pelat $A=2\times 10^{-4}\ \text{m}^2$ pada sudut $\theta=30^\circ$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$F_n=\frac{2IA}{c}\cos^2\theta$ (pantul); $F_n=\frac{IA}{c}\cos^2\theta$ (serap) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\cos^2(30^\circ)=0{,}75$, lalu substitusi $I,A,c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: untuk cermin, $F_n=2(10^4)(2\times 10^{-4})(0{,}75)/(3\times 10^8)=1{,}00\times 10^{-8}$ N. Latihan: berapa $F_n$ bila pelat berupa penyerap hitam sempurna? (jawaban: $5{,}00\times 10^{-9}$ N).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa efek radiometer termal (Crookes).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan $\cos 30^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Gelombang dalam Medium Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menguji penyesuaian $v$, $\lambda$, $Z$, dan $R$ saat gelombang berpindah dari udara ke kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan seluruh parameter gelombang cahaya $\lambda_0=500$ nm masuk kaca $n=1{,}52$.</p>
  <h4>Poin bahasan</h4>
  <p>Udara ($n_1=1{,}00$) $\to$ kaca mahkota ($n_2=1{,}52$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v=c/n_2$; $\lambda_2=\lambda_0/n_2$; $R=[(n_1-n_2)/(n_1+n_2)]^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $v,\lambda_2,Z_2,R$ dan periksa $f=v/\lambda_2$ harus sama dengan $c/\lambda_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $v=1{,}97\times 10^8$ m/s, $\lambda_2=329$ nm, $Z_2=248\ \Omega$, $R=(0{,}52/2{,}52)^2=0{,}0426$ (4,26%). Latihan: berapa persen daya yang diteruskan? (jawaban: $95{,}74\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Datang normal tanpa dispersi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah frekuensi cahaya ketika memasuki kaca.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Evaluasi Tautan Radio Ruang Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menguji penerapan persamaan Friis, ukuran antena, dan latensi dalam satu soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang antena $\lambda/4$, latensi, dan daya terima dalam dBm.</p>
  <h4>Poin bahasan</h4>
  <p>Tautan $f=5$ GHz, jarak $R=1{,}0$ km, $P_t=20$ dBm, $G_t=G_r=10$ dBi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{FSPL(dB)}=20\log_{10}(4\pi R/\lambda)$; $P_r=P_t+G_t+G_r-\text{FSPL}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\lambda=c/f$, lalu evaluasi FSPL dan anggaran tautan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\lambda=6{,}00$ cm, $L_{\\lambda/4}=1{,}50$ cm, latensi $3{,}33\ \mu\text{s}$, $\text{FSPL}=20\log_{10}(4\pi\times 1000/0{,}06)=106{,}4$ dB, sehingga $P_r=20+10+10-106{,}4=-66{,}4$ dBm. Latihan: jika jarak naik menjadi 2,0 km, berapa $P_r$? (jawaban: $-72{,}4$ dBm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa hambatan garis pandang (*line-of-sight*).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.E dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi penguatan antena alih-alih menambahkannya ke daya terima.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Glosarium, dan Estafet ke Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum rumus inti, glosarium istilah standar, dan peta transisi menuju buku gelombang EM terikat, pantulan, dan radiasi berikutnya.</p>
  <details>
  <summary><h3>A. Lembar Rumus Ringkas Gelombang EM Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun delapan persamaan paling sering dipakai dari Bab 2 hingga Bab 13 dalam satu daftar terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rumus vakum dari rumus yang berubah di medium dielektrik.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan gelombang, $c$, $Z_0$, $\mathbf{B}_0$, $\mathbf{S}$, $I$, $\langle u\rangle$, $P_{\text{rad}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c=1/\sqrt{\varepsilon_0\mu_0}$; $Z_0=\sqrt{\mu_0/\varepsilon_0}$; $I=E_0^2/(2Z_0)=c\langle u\rangle$; $P_{\text{rad,pantul}}=2I/c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar rumus sebagai referensi cepat saat menyelesaikan proyek atau ujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa konsistensi tiga besaran untuk $E_0=300$ V/m: $B_0=1{,}00\ \mu\text{T}$, $I=119{,}4$ W/m², $\langle u\rangle=3{,}98\times 10^{-7}$ J/m³ [S1]. Latihan: cocokkan apakah $I/c=\langle u\rangle$ (jawaban: $119{,}4/3\times 10^8=3{,}98\times 10^{-7}$, cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan penurunan matematis penuh di Bab 2–9.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus vakum tanpa penyesuaian indeks bias pada medium dielektrik.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan padanan istilah resmi agar pembaca mudah merujuk literatur primer berbahasa Inggris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tepat istilah *plane wave*, *Poynting vector*, *wave impedance*, dan *radiation pressure*.</p>
  <h4>Poin bahasan</h4>
  <p>Gelombang datar (*plane wave*), vektor Poynting (*Poynting vector*), impedansi vakum (*free-space impedance*), tekanan radiasi (*radiation pressure*), rapat energi (*energy density*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format padanan: istilah baku Indonesia — *istilah Inggris* — simbol/satuan SI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan glosarium sebagai acuan konsistensi terminologi penulisan naskah buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'arus pergeseran' (*displacement current*, $\mathbf{J}_d=\varepsilon_0\partial_t\mathbf{E}$, A/m²). Latihan: sebutkan padanan dan satuan SI untuk *radiation pressure* (jawaban: tekanan radiasi, Pa = N/m²).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keterbacaan seluruh bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan *plane wave* menjadi 'gelombang pesawat' alih-alih gelombang datar.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca Sebelum Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kriteria penguasaan lima keterampilan inti yang harus dimiliki sebelum membuka Buku 33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kemandirian membaca solusi kompleks, menghitung $\mathbf{B}$ dari $\mathbf{E}$, menentukan polarisasi, menghitung $I$, dan menguji Friis dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 latihan Bab 17 selesai tanpa kesalahan faktor 2 atau pangkat 10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor mandiri = jumlah soal Bab 17 yang terjawab benar (skala 0–5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai soal yang masih salah, lalu ulangi subbab terkait sebelum berpindah ke buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila salah menghitung $I$ karena memakai $E_0$ di $E_{\text{rms}}^2/Z_0$, ulangi Bab 7.B dan 8.B. Latihan: sebutkan 2 keterampilan kunci untuk Buku 33 (jawaban: membaca solusi kompleks dan cek batas kontinuitas di antarmuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat refleksi mandiri, bukan ujian bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke teori refleksi Fresnel 2D sebelum mantap pada triad ortogonal $(\mathbf{E},\mathbf{B},\mathbf{k})$.</p>
  </details>
  <details>
  <summary><h3>D. Estafet ke Buku Berikutnya di Rumpun Gelombang EM</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan Buku 32 dengan topik kelanjutan di rumpun Gelombang Elektromagnetik dan Radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep baru apa yang akan dipelajari pada buku berikutnya (pemantulan/transmisi miring, pandu gelombang, atau radiasi dipol).</p>
  <h4>Poin bahasan</h4>
  <p>Dari gelombang datar bebas (Buku 32) menuju batas antarmuka, konduktor, dan sumber radiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur estafet: Buku 32 (gelombang datar vakum &amp; dasar medium) $\to$ Buku 33 (topik lanjutan rumpun Gelombang EM dan Radiasi) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta estafet untuk memastikan tidak ada pengulangan materi di buku tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat batas tangensial $\mathbf{E}_1^\parallel=\mathbf{E}_2^\parallel$ yang baru disinggung sekilas pada Bab 11.D akan diperluas ke sudut miring dan sudut Brewster pada buku optika/EM lanjutan. Latihan: topik mana dari Buku 32 yang menjadi prasyarat utama radiasi dipol? (jawaban: vektor Poynting Bab 8 dan hukum kuadrat terbalik $I\propto 1/r^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyebut keterkaitan konseptual tanpa mengambil alih materi Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas cakupan rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira buku lanjutan mengulang derivasi vakum dari awal.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Bacaan Lanjutan dan Sumber Primer</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rujukan terarah bagi pembaca yang ingin memperdalam bukti formal, kasus pandu gelombang, atau radiasi relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih bab yang tepat pada `[S1]` Griffiths (2023) dan `[S2]` Jackson (1998) sesuai kebutuhan.</p>
  <h4>Poin bahasan</h4>
  <p>Bacaan menengah: `[S1]` Bab 9 (*Electromagnetic Waves*); bacaan lanjut: `[S2]` Bab 6–7 (*Maxwell Equations &amp; Plane EM Waves*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pustaka terverifikasi: `[S1]` ISBN `978-1-009-39775-9`; `[S2]` ISBN `978-0-471-30932-1`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari `[S1]` Bab 9 untuk latihan terstruktur; naik ke `[S2]` Bab 7 untuk dispersi, grup kecepatan lanjut, dan transformasi formal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memperdalam bukti formal teorema Poynting dan tensor tegangan Maxwell, rujuk `[S1]` Bab 8 sebelum masuk Bab 9 [S1]. Latihan: rujukan mana yang paling cocok untuk mahasiswa S2 yang butuh notasi CGS/SI lengkap gelombang bidang? (jawaban: `[S2]` Jackson edisi ke-3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan buku teks primer yang benar-benar dikutip dalam blueprint ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama atau nomor ISBN yang tidak sesuai edisi yang dipakai.</p>
  </details>
</details>
