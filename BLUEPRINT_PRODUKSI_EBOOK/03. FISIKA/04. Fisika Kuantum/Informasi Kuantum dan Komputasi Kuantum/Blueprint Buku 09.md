<h1>Gerbang Kuantum dan Sirkuit Kuantum</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Gerbang satu-qubit (Pauli, Hadamard, fase, rotasi kontinu), dekomposisi Euler ZYZ dan SX-RZ, gerbang dua-qubit (CNOT, CZ, SWAP, iSWAP), Toffoli dan Fredkin, universalitas dan Solovay-Kitaev, penyederhanaan sirkuit, transpilasi dan routing SWAP, sirkuit dinamis, MBQC, mitigasi galat, toleransi kesalahan (FTQC), standar OpenQASM/QIR, dan sirkuit algoritma dasar.</p>

<p><strong>Rujukan Utama:</strong> Nielsen &amp; Chuang (2010), Wilde (2017), dan Sakurai &amp; Napolitano (2020).</p>

<details>
<summary><h2>Bab 1: Evolusi Uniter dan Dasar Gerbang Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Evolusi Uniter dan Dasar Gerbang Kuantum melalui rangkaian materi: Persyaratan unitaritas ($U^\dagger U = I$) dan pelestarian norma, Hubungan Hamiltonian dan gerbang melalui eksponensial matriks $U = e^{-iHt/\hbar}$, Konvensi diagram sirkuit kuantum: kabel, urutan baca, dan matriks, Komposisi paralel (tensor product) versus seri (perkalian matriks), Kedalaman sirkuit (depth), lebar (width), dan jumlah gerbang (size).</p>

  <details>
  <summary><h3>A. Persyaratan unitaritas ($U^\dagger U = I$) dan pelestarian norma</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memverifikasi bahwa setiap gerbang kuantum ideal adalah operator uniter yang reversibel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa setiap gerbang kuantum ideal adalah operator uniter yang reversibel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Persyaratan unitaritas ($U^\dagger U = I$) dan pelestarian norma</em>.</li><li>Pendalaman materi mengenai sifat aljabar dasar gerbang uniter.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba mengimplementasikan gerbang klasik tak-reversibel seperti AND $2$-ke-$1$ secara langsung tanpa qubit ancilla.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang kuantum diwujudkan oleh matriks uniter $U$ ($U^\dagger U = U U^\dagger = I$) sehingga menjaga norma keadaan ($\|U|\psi\rangle\| = \||\psi\rangle\| = 1$) dan selalu memiliki invers $U^{-1} = U^\dagger$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk konjugat transpose $U^\dagger$; 2. Kalikan $U^\dagger U$; 3. Pastikan hasilnya sama persis dengan matriks identitas $I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah matriks $H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ bersifat uniter dan tentukan inversnya! <em>Kunci singkat:</em> $H^\dagger H = \frac{1}{2}\begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} = I$, sehingga uniter sekaligus Hermitean ($H^{-1} = H$). <em>Latihan:</em> Cek apakah matriks $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ bersifat uniter.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sifat aljabar dasar gerbang uniter tanpa membahas evolusi sistem terbuka (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan langsung menuju <em>Hubungan Hamiltonian dan gerbang melalui eksponensial matriks $U = e^{-iHt/\hbar}$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.1–4.2 (Quantum circuits &amp; unitarity)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan gerbang klasik tak-reversibel seperti AND $2$-ke-$1$ secara langsung tanpa qubit ancilla.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Hamiltonian dan gerbang melalui eksponensial matriks $U = e^{-iHt/\hbar}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menurunkan matriks gerbang kuantum dari Hamiltonian fisik konstan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan matriks gerbang kuantum dari Hamiltonian fisik konstan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Hubungan Hamiltonian dan gerbang melalui eksponensial matriks $U = e^{-iHt/\hbar}$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada Hamiltonian bebas waktu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan faktor $1/2$ dalam sudut rotasi Pauli sehingga menukar gerbang $\pi$ dengan gerbang $2\pi$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah Hamiltonian konstan $H$, evolusi waktu $t$ menghasilkan operator uniter $U(t) = e^{-iHt/\hbar}$; untuk operator involutori ($P^2 = I$), berlaku identitas $e^{-i\theta P} = \cos\theta\,I - i\sin\theta\,P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi operator Hamiltonian $H$; 2. Hitung sudut efektif $\theta$; 3. Ekspansi $e^{-i\theta P} = \cos\theta\,I - i\sin\theta\,P$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan $H = \frac{\hbar\omega}{2} Z$ dengan waktu evolusi $t = \pi/\omega$. Hitung matriks $U(t) = e^{-i(\pi/2)Z}$! <em>Kunci singkat:</em> $\cos(\pi/2)I - i\sin(\pi/2)Z = -iZ = \mathrm{diag}(-i, +i)$. <em>Latihan:</em> Hitung $U(t)$ bila waktu evolusi hanya setengahnya ($t = \pi/(2\omega)$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada Hamiltonian bebas waktu tanpa membahas deret Magnus bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Persyaratan unitaritas ($U^\dagger U = I$) dan pelestarian norma</em> dengan penerapan di <em>Konvensi diagram sirkuit kuantum: kabel, urutan baca, dan matriks</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 2.1</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1/2$ dalam sudut rotasi Pauli sehingga menukar gerbang $\pi$ dengan gerbang $2\pi$.</p>

  </details>

  <details>
  <summary><h3>C. Konvensi diagram sirkuit kuantum: kabel, urutan baca, dan matriks</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membaca urutan perkalian matriks dari kiri ke kanan pada diagram sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca urutan perkalian matriks dari kiri ke kanan pada diagram sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konvensi diagram sirkuit kuantum: kabel, urutan baca, dan matriks</em>.</li><li>Pendalaman materi mengenai sintaks diagram standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengalikan matriks berurutan dari kiri ke kanan seperti urutan gambar kabel sehingga hasil terbalik bila gerbang tak komut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada diagram sirkuit, waktu mengalir dari kiri ke kanan (gerbang $A$ lalu $B$), tetapi perkalian matriks pada vektor keadaan tertulis terbalik: $|\psi_{out}\rangle = B A |\psi_{in}\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri setiap kabel dari kiri ke kanan; 2. Terapkan matriks paling kiri terlebih dahulu ke $|\psi_{in}\rangle$; 3. Verifikasi ukuran matriks $2^n \times 2^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit menerapkan gerbang $X$ terlebih dahulu, kemudian gerbang $H$, pada $|0\rangle$. Hitung keadaan akhir $H X |0\rangle$ dan bandingkan dengan $X H |0\rangle$! <em>Kunci singkat:</em> $HX|0\rangle = H|1\rangle = |-\rangle$; sedangkan $XH|0\rangle = X|+\rangle = |+\rangle$ (berbeda!). <em>Latihan:</em> Tentukan keluaran sirkuit $Z H |0\rangle$ vs $H Z |0\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sintaks diagram standar tanpa membahas konvensi little-endian perangkat lunak (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Hubungan Hamiltonian dan gerbang melalui eksponensial matriks $U = e^{-iHt/\hbar}$</em> agar siap dipakai pada analisis <em>Komposisi paralel (tensor product) versus seri (perkalian matriks)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.1–4.2 (Quantum circuits &amp; unitarity)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan matriks berurutan dari kiri ke kanan seperti urutan gambar kabel sehingga hasil terbalik bila gerbang tak komut.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi paralel (tensor product) versus seri (perkalian matriks)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan penyusunan gerbang bersebelahan di beda qubit vs berurutan di satu qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyusunan gerbang bersebelahan di beda qubit vs berurutan di satu qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Komposisi paralel (tensor product) versus seri (perkalian matriks)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada penyusunan operator sirkuit ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengalikan $(A \otimes B)(C \otimes D)$ sebagai $(A \otimes C)(B \otimes D)$ alih-alih sifat campuran $(AC) \otimes (BD)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $A$ pada qubit $1$ dan $B$ pada qubit $2$ secara paralel diwakili $A \otimes B$, sedangkan $C$ setelah $A$ pada qubit yang sama diwakili $CA$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan sirkuit per lapisan waktu (layer/time-slice); 2. Bentuk tensor product di dalam tiap lapisan; 3. Kalikan hasil tiap lapisan secara seri dari kanan ke kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun matriks $4 \times 4$ untuk lapisan paralel $X \otimes I$ dan hitung aksinya terhadap $|01\rangle$! <em>Kunci singkat:</em> $(X \otimes I)|01\rangle = |11\rangle$. <em>Latihan:</em> Hitung $(H \otimes H)|00\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada penyusunan operator sirkuit ideal tanpa memperhitungkan crosstalk fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Konvensi diagram sirkuit kuantum: kabel, urutan baca, dan matriks</em> utuh, parameter di sini diteruskan ke <em>Kedalaman sirkuit (depth), lebar (width), dan jumlah gerbang (size)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.1–4.2 (Quantum circuits &amp; unitarity)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $(A \otimes B)(C \otimes D)$ sebagai $(A \otimes C)(B \otimes D)$ alih-alih sifat campuran $(AC) \otimes (BD)$.</p>

  </details>

  <details>
  <summary><h3>E. Kedalaman sirkuit (depth), lebar (width), dan jumlah gerbang (size)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung tiga metrik kompleksitas struktural utama sebuah sirkuit kuantum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tiga metrik kompleksitas struktural utama sebuah sirkuit kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kedalaman sirkuit (depth), lebar (width), dan jumlah gerbang (size)</em>.</li><li>Pendalaman materi mengenai metrik graf sirkuit logis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan kedalaman sirkuit (depth) dengan jumlah total gerbang (size) sehingga mengabaikan paralelisme.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar (width) adalah jumlah qubit aktif; ukuran (size) adalah total jumlah gerbang; kedalaman (depth) adalah panjang jalur kritis lapisan gerbang paralel yang tidak dapat ditumpuk bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah kabel qubit ($width$); 2. Hitung seluruh gerbang ($size$); 3. Jadwalkan gerbang independen di slot waktu sama untuk menentukan $depth$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit $4$-qubit terdiri atas $4$ gerbang $H$ paralel di lapisan 1, dilanjutkan $2$ gerbang $\mathrm{CNOT}$ independen ($(q_0,q_1)$ dan $(q_2,q_3)$) di lapisan 2, lalu $1$ gerbang $T$ pada $q_1$. Hitung width, size, dan depth! <em>Kunci singkat:</em> Width $= 4$, size $= 7$, depth $= 3$. <em>Latihan:</em> Berapa depth jika semua $4$ gerbang $H$ dijalankan berurutan satu per satu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan metrik graf sirkuit logis tanpa menghitung overhead routing SWAP perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Komposisi paralel (tensor product) versus seri (perkalian matriks)</em> dan mendasari keputusan pada <em>Gerbang Pauli $X, Y, Z$ sebagai rotasi $\pi$ pada bola Bloch</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.1–4.2 (Quantum circuits &amp; unitarity)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kedalaman sirkuit (depth) dengan jumlah total gerbang (size) sehingga mengabaikan paralelisme.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Gerbang Satu-Qubit: Pauli, Hadamard, dan Fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gerbang Satu-Qubit: Pauli, Hadamard, dan Fase melalui rangkaian materi: Gerbang Pauli $X, Y, Z$ sebagai rotasi $\pi$ pada bola Bloch, Gerbang Hadamard ($H$) dan pertukaran basis $X \leftrightarrow Z$, Gerbang fase $S$ ($\pi/2$) dan gerbang $T$ ($\pi/4$), Identitas konjugasi Clifford pada sumbu $X, Y, Z$, Hubungan gerbang $H, S, T$ terhadap stabilitas fase.</p>

  <details>
  <summary><h3>A. Gerbang Pauli $X, Y, Z$ sebagai rotasi $\pi$ pada bola Bloch</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung aksi matriks dan geometri rotasi $\pi$ di sumbu $x, y,$ dan $z$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung aksi matriks dan geometri rotasi $\pi$ di sumbu $x, y,$ dan $z$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang Pauli $X, Y, Z$ sebagai rotasi $\pi$ pada bola Bloch</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada gerbang Pauli diskret.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap $Y = XZ$ tanpa faktor fase $i$, padahal $XZ = -iY$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $X$ (bit-flip) memutar bola Bloch $180^\circ$ di sumbu $x$; $Z$ (phase-flip) $180^\circ$ di sumbu $z$; $Y = iXZ$ memutar $180^\circ$ di sumbu $y$ (bit dan phase-flip).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan matriks Pauli $2\times 2$ pada vektor input; 2. Identifikasi titik pantul pada bola Bloch; 3. Cek sifat involusi ($X^2 = Y^2 = Z^2 = I$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil $Y|0\rangle$ dan $Z|+\rangle$! <em>Kunci singkat:</em> $Y|0\rangle = i|1\rangle$ (setara $|1\rangle$ hingga fase global); $Z|+\rangle = |-\rangle$. <em>Latihan:</em> Hitung hasil $X Y Z |0\rangle$ dan cek apakah setara dengan $i|0\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada gerbang Pauli diskret tanpa membahas rotasi sudut kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kedalaman sirkuit (depth), lebar (width), dan jumlah gerbang (size)</em>, uraian ini membuka jalan menuju <em>Gerbang Hadamard ($H$) dan pertukaran basis $X \leftrightarrow Z$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Single qubit operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $Y = XZ$ tanpa faktor fase $i$, padahal $XZ = -iY$.</p>

  </details>

  <details>
  <summary><h3>B. Gerbang Hadamard ($H$) dan pertukaran basis $X \leftrightarrow Z$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan identitas konjugasi $HXH = Z$, $HZH = X$, dan $HYH = -Y$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan identitas konjugasi $HXH = Z$, $HZH = X$, dan $HYH = -Y$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang Hadamard ($H$) dan pertukaran basis $X \leftrightarrow Z$</em>.</li><li>Pendalaman materi mengenai aljabar Hadamard satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa tanda minus pada identitas $HYH = -Y$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang Hadamard adalah rotasi $\pi$ mengelilingi sumbu diagonal $(x+z)/\sqrt{2}$, yang mengubah $|0\rangle \leftrightarrow |+\rangle$ dan $|1\rangle \leftrightarrow |-\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan $H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$; 2. Gunakan $HXH = Z$ untuk menyederhanakan sirkuit; 3. Verifikasi $H^2 = I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan rangkaian $H Z H X H$ memakai identitas konjugasi Hadamard! <em>Kunci singkat:</em> $(HZH) = X$, lalu $X X = I$, sehingga seluruh rangkaian menyusut menjadi tepat satu gerbang $H$. <em>Latihan:</em> Sederhanakan rangkaian $H X H Z H$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan aljabar Hadamard satu qubit tanpa membahas transformasi Hadamard $H^{\otimes n}$.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Gerbang Pauli $X, Y, Z$ sebagai rotasi $\pi$ pada bola Bloch</em> dengan penerapan di <em>Gerbang fase $S$ ($\pi/2$) dan gerbang $T$ ($\pi/4$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Single qubit operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada identitas $HYH = -Y$.</p>

  </details>

  <details>
  <summary><h3>C. Gerbang fase $S$ ($\pi/2$) dan gerbang $T$ ($\pi/4$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pergeseran fase azimutal di sekitar sumbu $z$ bola Bloch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran fase azimutal di sekitar sumbu $z$ bola Bloch.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang fase $S$ ($\pi/2$) dan gerbang $T$ ($\pi/4$)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada definisi matriks $S$ dan $T$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira gerbang $T$ dapat menggantikan $S$ dengan $T^4 = S$ (seharusnya $T^2 = S$, $T^4 = Z$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $S = \mathrm{diag}(1, i)$ memutar bola Bloch $90^\circ$ di sumbu $z$ ($S^2 = Z$), sedangkan $T = \mathrm{diag}(1, e^{i\pi/4})$ memutar $45^\circ$ di sumbu $z$ ($T^2 = S$, $T^4 = Z$, $T^8 = I$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan elemen $|1\rangle$ dengan $e^{i\phi}$; 2. Cek pangkat gerbang ($S^2=Z, T^2=S$); 3. Bedakan peran $S$ (Clifford) dan $T$ (non-Clifford).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung keadaan akhir setelah menerapkan $H T^2 H$ pada $|0\rangle$! <em>Kunci singkat:</em> $T^2 = S$, maka $HS|0\rangle = H|0\rangle = |+\rangle$; sedangkan pada $|+\rangle$: $HSH|+\rangle = \frac{1}{\sqrt{2}}((1+i)|0\rangle + (1-i)|1\rangle) = e^{i\pi/4}|-i\rangle$. <em>Latihan:</em> Hitung $T^\dagger T$ dan matriks $T^\dagger$ dalam bentuk diagonal.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada definisi matriks $S$ dan $T$ tanpa membahas distilasi magic state.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gerbang Hadamard ($H$) dan pertukaran basis $X \leftrightarrow Z$</em> agar siap dipakai pada analisis <em>Identitas konjugasi Clifford pada sumbu $X, Y, Z$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Single qubit operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gerbang $T$ dapat menggantikan $S$ dengan $T^4 = S$ (seharusnya $T^2 = S$, $T^4 = Z$).</p>

  </details>

  <details>
  <summary><h3>D. Identitas konjugasi Clifford pada sumbu $X, Y, Z$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melacak pemetaan operator Pauli ketika dikonjugasi oleh gerbang $S$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak pemetaan operator Pauli ketika dikonjugasi oleh gerbang $S$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Identitas konjugasi Clifford pada sumbu $X, Y, Z$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang $S$ lalu $H$ (alih-alih $S^\dagger$ lalu $H$) sehingga membalik hasil $+1$ dan $-1$ pengukuran basis $Y$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konjugasi oleh $S$ memutar sumbu $x$ ke $y$ dan $y$ ke $-x$ sambil membiarkan $z$ tetap: $SXS^\dagger = Y$, $SYS^\dagger = -X$, $SZS^\dagger = Z$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $S P S^\dagger$; 2. Visualisasikan rotasi kanan $90^\circ$ sumbu $z$ di bola Bloch; 3. Gunakan untuk memindahkan gerbang pengukuran ke basis $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ingin mengukur observabel $Y$ pada sebuah perangkat keras yang hanya mendukung pengukuran basis $Z$, gerbang apa yang dipasang sebelum pengukuran? <em>Kunci singkat:</em> $S^\dagger$ diikuti $H$ (sehingga $|+i\rangle \to |+\rangle \to |0\rangle$). <em>Latihan:</em> Verifikasi bahwa $H S^\dagger |+i\rangle = |0\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada satu qubit tanpa membahas grup Clifford $n$-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Gerbang fase $S$ ($\pi/2$) dan gerbang $T$ ($\pi/4$)</em> utuh, parameter di sini diteruskan ke <em>Hubungan gerbang $H, S, T$ terhadap stabilitas fase</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Single qubit operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang $S$ lalu $H$ (alih-alih $S^\dagger$ lalu $H$) sehingga membalik hasil $+1$ dan $-1$ pengukuran basis $Y$.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan gerbang $H, S, T$ terhadap stabilitas fase</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai sensitivitas galat sudut rotasi kecil pada gerbang fase.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai sensitivitas galat sudut rotasi kecil pada gerbang fase.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Hubungan gerbang $H, S, T$ terhadap stabilitas fase</em>.</li><li>Pendalaman materi mengenai sensitivitas sudut ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira galat sudut koheren selalu tumbuh linier $N\cdot (1-F)$ padahal pada arah sama ia tumbuh kuadratik $N^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat sudut kecil $\delta$ pada gerbang $R_z(\phi + \delta)$ menyebabkan fidelitas turun sebagai $F \approx \cos^2(\delta/2) \approx 1 - \delta^2/4$ pada keadaan di ekuator bola Bloch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan galat rotasi sebagai $\delta$; 2. Evaluasi $F = \cos^2(\delta/2)$; 3. Cek efek akumulasi koheren bila berulang $N$ kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu gerbang $T$ memiliki galat sudut koheren sistematis $\delta = 0{,}02\text{ rad}$, hitung ketidakfidelitasan ($1 - F$) setelah $1$ gerbang dan setelah $10$ gerbang berurutan dengan arah galat sama! <em>Kunci singkat:</em> Satu gerbang: $1 - F \approx (0{,}02)^2/4 = 10^{-4}$; sepuluh gerbang: $(0{,}2)^2/4 = 0{,}01$ ($100\times$ lebih besar karena koheren!). <em>Latihan:</em> Berapa galat $\delta$ maksimum agar $1 - F \le 10^{-6}$ dalam satu gerbang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sensitivitas sudut ideal tanpa menghitung derau stokastik Markovian.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Identitas konjugasi Clifford pada sumbu $X, Y, Z$</em> dan mendasari keputusan pada <em>Definisi matriks rotasi $R_x(\theta)$, $R_y(\theta)$, dan $R_z(\theta)$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Single qubit operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat sudut koheren selalu tumbuh linier $N\cdot (1-F)$ padahal pada arah sama ia tumbuh kuadratik $N^2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Gerbang Rotasi Kontinu dan Dekomposisi Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gerbang Rotasi Kontinu dan Dekomposisi Euler melalui rangkaian materi: Definisi matriks rotasi $R_x(\theta)$, $R_y(\theta)$, dan $R_z(\theta)$, Gerbang virtual-Z (frame change) bebas galat pada perangkat keras, Teorema dekomposisi Euler ZYZ untuk uniter $U(2)$ sembarang, Dekomposisi $R_z$-$R_x$ (SX-RZ) baku pada prosesor modern, Penggabungan (fusion) rangkaian gerbang satu-qubit berurutan.</p>

  <details>
  <summary><h3>A. Definisi matriks rotasi $R_x(\theta)$, $R_y(\theta)$, dan $R_z(\theta)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menuliskan dan mengevaluasi ketiga gerbang rotasi parameter kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan mengevaluasi ketiga gerbang rotasi parameter kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Definisi matriks rotasi $R_x(\theta)$, $R_y(\theta)$, dan $R_z(\theta)$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada rotasi satu sumbu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasukkan argumen $\theta$ tanpa dibagi $2$ ke dalam $\cos(\theta/2)$ dan $\sin(\theta/2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotasi terhadap sumbu Pauli $P \in \{X, Y, Z\}$ sebesar sudut $\theta$ didefinisikan $R_P(\theta) = e^{-i\theta P/2} = \cos(\theta/2)I - i\sin(\theta/2)P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan $\theta/2$ ke fungsi sinus dan kosinus; 2. Periksa $R_P(2\pi) = -I$ (fase global $-1$ spinor); 3. Pastikan $R_P(4\pi) = +I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung matriks $R_y(\pi/2)$ dan terapkan pada $|0\rangle$! <em>Kunci singkat:</em> $R_y(\pi/2) = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$, sehingga $R_y(\pi/2)|0\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle) = |+\rangle$. <em>Latihan:</em> Hitung $R_x(\pi)|0\rangle$ dan bandingkan dengan $X|0\rangle$ hingga fase global.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada rotasi satu sumbu tanpa membahas dekomposisi multi-sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Hubungan gerbang $H, S, T$ terhadap stabilitas fase</em>, uraian ini membuka jalan menuju <em>Gerbang virtual-Z (frame change) bebas galat pada perangkat keras</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Theorem 4.1 ZYZ decomposition)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan argumen $\theta$ tanpa dibagi $2$ ke dalam $\cos(\theta/2)$ dan $\sin(\theta/2)$.</p>

  </details>

  <details>
  <summary><h3>B. Gerbang virtual-Z (frame change) bebas galat pada perangkat keras</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa $R_z(\theta)$ di komputer kuantum superkonduktor dapat dijalankan tanpa pulsa fisik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa $R_z(\theta)$ di komputer kuantum superkonduktor dapat dijalankan tanpa pulsa fisik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang virtual-Z (frame change) bebas galat pada perangkat keras</em>.</li><li>Pendalaman materi mengenai implementasi virtual-Z.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung gerbang $R_z$ sebagai penyebab utama waktu decoherence dalam anggaran durasi perangkat superkonduktor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggeser fase sinyal gelombang mikro seluruh pulsa sesudahnya di perangkat lunak kontrol (virtual-Z), gerbang $R_z(\theta)$ memiliki durasi nol ($0\text{ ns}$) dan fidelitas mendekati sempurna $100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah fase pembawa lokal pulsa berikutnya sebesar $-\theta$; 2. Pertahankan pulsa $X_{\pi/2}$ tetap sama; 3. Hapus seluruh biaya durasi $R_z$ dari perhitungan kedalaman sirkuit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit satu-qubit memiliki dekomposisi $R_z(\alpha) R_x(\pi/2) R_z(\beta) R_x(\pi/2) R_z(\gamma)$. Jika durasi pulsa $R_x(\pi/2)$ adalah $20\text{ ns}$ dan $R_z$ adalah virtual ($0\text{ ns}$), berapa total durasi fisiknya? <em>Kunci singkat:</em> Hanya $2 \times 20 = 40\text{ ns}$ (bukan $100\text{ ns}$!). <em>Latihan:</em> Bagaimana cara mewujudkan $R_y(\theta)$ hanya memakai $R_z$ virtual dan dua pulsa $R_x(\pi/2)$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas implementasi virtual-Z tanpa membahas detail kalibrasi pulsa DRAG.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Definisi matriks rotasi $R_x(\theta)$, $R_y(\theta)$, dan $R_z(\theta)$</em> dengan penerapan di <em>Teorema dekomposisi Euler ZYZ untuk uniter $U(2)$ sembarang</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Theorem 4.1 ZYZ decomposition)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung gerbang $R_z$ sebagai penyebab utama waktu decoherence dalam anggaran durasi perangkat superkonduktor.</p>

  </details>

  <details>
  <summary><h3>C. Teorema dekomposisi Euler ZYZ untuk uniter $U(2)$ sembarang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguraikan setiap gerbang satu-qubit ke dalam tiga rotasi berurutan $e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan setiap gerbang satu-qubit ke dalam tiga rotasi berurutan $e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teorema dekomposisi Euler ZYZ untuk uniter $U(2)$ sembarang</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada dekomposisi ZYZ.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan fase global $e^{i\alpha}$ ketika gerbang tersebut nantinya akan dijadikan gerbang <em>controlled</em>-$U$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap matriks uniter $2\times 2$ $U$ dapat ditulis tepat sebagai $U = e^{i\alpha} R_z(\beta) R_y(\gamma) R_z(\delta)$ untuk empat bilangan riil $\alpha, \beta, \gamma, \delta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan fase global sehingga $\det(U) = 1$ ($SU(2)$); 2. Baca sudut $\gamma$ dari $|U_{00}| = \cos(\gamma/2)$; 3. Ekstrak $\beta$ dan $\delta$ dari argumen elemen matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan sudut $(\beta, \gamma, \delta)$ untuk dekomposisi ZYZ gerbang Hadamard $H$ (hingga fase global $i$)! <em>Kunci singkat:</em> $H = i R_z(0) R_y(\pi/2) R_z(\pi)$ (cek: $R_y(\pi/2)R_z(\pi)|0\rangle = (-i)|+\rangle$, dikali $i$ menjadi $|+\rangle$). <em>Latihan:</em> Tentukan $(\beta, \gamma, \delta)$ untuk gerbang $X$ dalam basis ZYZ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada dekomposisi ZYZ tanpa menguraikan dekomposisi ZXZ atau U3.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gerbang virtual-Z (frame change) bebas galat pada perangkat keras</em> agar siap dipakai pada analisis <em>Dekomposisi $R_z$-$R_x$ (SX-RZ) baku pada prosesor modern</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Theorem 4.1 ZYZ decomposition)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan fase global $e^{i\alpha}$ ketika gerbang tersebut nantinya akan dijadikan gerbang <em>controlled</em>-$U$.</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi $R_z$-$R_x$ (SX-RZ) baku pada prosesor modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi dekomposisi ZYZ menjadi rangkaian universal memakai tepat dua gerbang $\sqrt{X}$ ($SX$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi dekomposisi ZYZ menjadi rangkaian universal memakai tepat dua gerbang $\sqrt{X}$ ($SX$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi $R_z$-$R_x$ (SX-RZ) baku pada prosesor modern</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan basis $\{SX, R_z\}$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung $3$ atau $4$ pulsa fisik untuk gerbang satu qubit sembarang padahal batas atasnya selalu $2$ pulsa $SX$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengingat $R_y(\gamma) = R_z(\pi/2) R_x(\gamma) R_z(-\pi/2)$ dan $R_x(\gamma) = R_z(\pi/2) SX R_z(\gamma+\pi) SX R_z(-\pi/2)$, setiap gerbang satu-qubit dapat disintesis hanya dengan maksimal dua pulsa $SX$ dan tiga $R_z$ virtual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah $U$ ke format $U_3(\theta, \phi, \lambda)$; 2. Terapkan identitas $R_z(\phi+\pi) SX R_z(\theta+\pi) SX R_z(\lambda)$; 3. Pangkas gerbang $R_z$ sudut $0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu prosesor hanya mengizinkan gerbang basis $\{SX, R_z\}$, berapa banyak pulsa fisik $SX$ yang dibutuhkan untuk menjalankan gerbang $H$? <em>Kunci singkat:</em> Tepat $1$ pulsa $SX$ ($H = e^{i\pi/4} R_z(\pi/2) SX R_z(\pi/2)$). <em>Latihan:</em> Hitung jumlah pulsa $SX$ untuk menghasilkan gerbang $X = SX \cdot SX$!</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan basis $\{SX, R_z\}$ tanpa membahas optimalisasi pulsa analog GRAPE.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Teorema dekomposisi Euler ZYZ untuk uniter $U(2)$ sembarang</em> utuh, parameter di sini diteruskan ke <em>Penggabungan (fusion) rangkaian gerbang satu-qubit berurutan</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Theorem 4.1 ZYZ decomposition)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $3$ atau $4$ pulsa fisik untuk gerbang satu qubit sembarang padahal batas atasnya selalu $2$ pulsa $SX$.</p>

  </details>

  <details>
  <summary><h3>E. Penggabungan (fusion) rangkaian gerbang satu-qubit berurutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memangkas jumlah gerbang dalam sirkuit dengan melebur deret satu-qubit ke satu dekomposisi ZYZ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas jumlah gerbang dalam sirkuit dengan melebur deret satu-qubit ke satu dekomposisi ZYZ.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penggabungan (fusion) rangkaian gerbang satu-qubit berurutan</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada fusion lokal satu-qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melakukan fusion melewati gerbang dua-qubit yang tidak saling komut sehingga merusak struktur keterbelitan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $SU(2)$ tertutup di bawah perkalian, serangkaian $k$ gerbang satu-qubit berurutan pada satu kabel selalu bisa dikalikan menjadi satu matriks $2\times 2$ lalu didekomposisi ulang maksimal $2$ pulsa fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan seluruh gerbang satu-qubit di antara dua gerbang $2$-qubit; 2. Kalikan matriksnya; 3. Ganti dengan satu dekomposisi ZYZ atau SX-RZ minimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu qubit di antara dua gerbang CNOT muncul $7$ gerbang berurutan ($H, T, S, H, R_z(0{,}3), X, T^\dagger$). Berapa batas maksimum pulsa fisik $SX$ setelah dilakukan gate fusion? <em>Kunci singkat:</em> Maksimum $2$ pulsa $SX$ (turun dari $7$ gerbang asli!). <em>Latihan:</em> Berapa total penghematan gerbang bila ada $10$ segmen serupa di sirkuit yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada fusion lokal satu-qubit tanpa membahas optimasi <em>template matching</em> multi-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Dekomposisi $R_z$-$R_x$ (SX-RZ) baku pada prosesor modern</em> dan mendasari keputusan pada <em>Gerbang CNOT (Controlled-NOT / CX) dan matriks $4\times 4$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.2 (Theorem 4.1 ZYZ decomposition)</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan fusion melewati gerbang dua-qubit yang tidak saling komut sehingga merusak struktur keterbelitan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Gerbang Dua-Qubit: CNOT, CZ, dan Keluarga Entangling</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gerbang Dua-Qubit: CNOT, CZ, dan Keluarga Entangling melalui rangkaian materi: Gerbang CNOT (Controlled-NOT / CX) dan matriks $4\times 4$, Phase kickback pada CNOT di basis Hadamard ($|+\rangle, |-\rangle$), Gerbang CZ (Controlled-Z) dan simetri kontrol-target, Gerbang SWAP, iSWAP, dan ekspresinya dalam CNOT, Dekomposisi controlled-$U$ ($CU$) sembarang ke dua CNOT.</p>

  <details>
  <summary><h3>A. Gerbang CNOT (Controlled-NOT / CX) dan matriks $4\times 4$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung aksi gerbang CNOT pada basis komputasi dan superposisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung aksi gerbang CNOT pada basis komputasi dan superposisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang CNOT (Controlled-NOT / CX) dan matriks $4\times 4$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada gerbang CNOT ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira qubit kontrol tidak pernah terpengaruh oleh gerbang CNOT (di basis $X$ justru terjadi phase kickback dari target ke kontrol!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $\mathrm{CNOT}$ membalik qubit target jika qubit kontrol bernilai $|1\rangle$: $|c, t\rangle \mapsto |c, t \oplus c\rangle$, bersifat uniter, Hermitean, dan involutori ($\mathrm{CNOT}^2 = I$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kabel kontrol ($\bullet$) dan target ($\oplus$); 2. Terapkan XOR pada bit target; 3. Cek efek pembangkitan keadaan Bell $\mathrm{CNOT}(H \otimes I)|00\rangle = |\Phi^+\rangle$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil $\mathrm{CNOT}|+\rangle|1\rangle$ (kontrol di qubit pertama, target di qubit kedua)! <em>Kunci singkat:</em> $\frac{1}{\sqrt{2}}(|01\rangle + |10\rangle) = |\Psi^+\rangle$. <em>Latihan:</em> Tentukan keadaan akhir dari $\mathrm{CNOT}|-\rangle|0\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada gerbang CNOT ideal tanpa membahas arsitektur <em>cross-resonance</em> perangkat keras.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penggabungan (fusion) rangkaian gerbang satu-qubit berurutan</em>, uraian ini membuka jalan menuju <em>Phase kickback pada CNOT di basis Hadamard ($|+\rangle, |-\rangle$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Controlled operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira qubit kontrol tidak pernah terpengaruh oleh gerbang CNOT (di basis $X$ justru terjadi phase kickback dari target ke kontrol!).</p>

  </details>

  <details>
  <summary><h3>B. Phase kickback pada CNOT di basis Hadamard ($|+\rangle, |-\rangle$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana CNOT membalik peran kontrol dan target ketika diapit gerbang Hadamard.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana CNOT membalik peran kontrol dan target ketika diapit gerbang Hadamard.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Phase kickback pada CNOT di basis Hadamard ($|+\rangle, |-\rangle$)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan efek kickback dua qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa beranggapan qubit target yang tetap di $|-\rangle$ tidak memengaruhi keadaan qubit kontrol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $(H \otimes H)\,\mathrm{CNOT}_{c\to t}\,(H \otimes H) = \mathrm{CNOT}_{t\to c}$, mengukur CNOT pada basis $X$ membalik arah kendali dan memindahkan tanda minus dari target $|-\rangle$ ke kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah input kontrol dan target ke basis $X$; 2. Evaluasi aksi $|c\rangle|-\rangle \mapsto (-1)^c |c\rangle|-\rangle$; 3. Manfaatkan sifat ini dalam algoritma Deutsch-Jozsa dan Grover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung keluaran $\mathrm{CNOT}|+\rangle|-\rangle$! <em>Kunci singkat:</em> $|-\rangle|-\rangle$ (tanda minus dari target berpindah ke kontrol sehingga $|+\rangle$ berubah menjadi $|-\rangle$, sementara target tetap $|-\rangle$!). <em>Latihan:</em> Hitung hasil $\mathrm{CNOT}|-\rangle|-\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan efek kickback dua qubit tanpa membahas <em>phase estimation</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Gerbang CNOT (Controlled-NOT / CX) dan matriks $4\times 4$</em> dengan penerapan di <em>Gerbang CZ (Controlled-Z) dan simetri kontrol-target</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Controlled operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan qubit target yang tetap di $|-\rangle$ tidak memengaruhi keadaan qubit kontrol.</p>

  </details>

  <details>
  <summary><h3>C. Gerbang CZ (Controlled-Z) dan simetri kontrol-target</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi bolak-balik antara gerbang CNOT dan CZ memakai Hadamard.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bolak-balik antara gerbang CNOT dan CZ memakai Hadamard.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang CZ (Controlled-Z) dan simetri kontrol-target</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada CZ ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membedakan arah kontrol dan target pada gerbang CZ (keduanya identik secara matematis).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $\mathrm{CZ} = \mathrm{diag}(1, 1, 1, -1)$ sepenuhnya simetris terhadap kedua qubit dan memenuhi $\mathrm{CNOT}_{1\to 2} = (I \otimes H)\,\mathrm{CZ}\,(I \otimes H)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan tanda minus hanya pada komponen $|11\rangle$; 2. Gunakan identitas $HZH=X$ untuk konversi ke CNOT; 3. Manfaatkan simetri dalam penulisan sirkuit graf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil $\mathrm{CZ}|++\rangle$! <em>Kunci singkat:</em> $\frac{1}{2}(|00\rangle + |01\rangle + |10\rangle - |11\rangle)$ (terbelit maksimal, setara keadaan Bell hingga Hadamard lokal!). <em>Latihan:</em> Verifikasi bahwa $\mathrm{CZ}^2 = I$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada CZ ideal tanpa membahas implementasi fluks magnetik transmon.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Phase kickback pada CNOT di basis Hadamard ($|+\rangle, |-\rangle$)</em> agar siap dipakai pada analisis <em>Gerbang SWAP, iSWAP, dan ekspresinya dalam CNOT</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Controlled operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Membedakan arah kontrol dan target pada gerbang CZ (keduanya identik secara matematis).</p>

  </details>

  <details>
  <summary><h3>D. Gerbang SWAP, iSWAP, dan ekspresinya dalam CNOT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung biaya dekomposisi SWAP dan memahami peran iSWAP pada perangkat keras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya dekomposisi SWAP dan memahami peran iSWAP pada perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang SWAP, iSWAP, dan ekspresinya dalam CNOT</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada dekomposisi SWAP/iSWAP.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira SWAP hanya membutuhkan $2$ CNOT (seharusnya minimal $3$ CNOT jika tanpa ancilla).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang SWAP menukar keadaan dua qubit ($|ab\rangle \mapsto |ba\rangle$) dan membutuhkan tepat $3$ gerbang CNOT berarah selang-seling; gerbang iSWAP adalah entangler asli yang juga dapat membentuk $1$ SWAP atau $1$ CNOT (2 iSWAP = 1 CNOT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan $\mathrm{CNOT}_{12}\mathrm{CNOT}_{21}\mathrm{CNOT}_{12}$ pada $|ab\rangle$; 2. Lacak hasil XOR berturut-turut ($a, a\oplus b \to b, a\oplus b \to b, a$); 3. Evaluasi biaya gerbang untuk routing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah perangkat memiliki fidelitas gerbang CNOT $F_{\mathrm{CNOT}} = 0{,}99$, berapa estimasi fidelitas satu gerbang SWAP yang dibangun dari $3$ CNOT berurutan? <em>Kunci singkat:</em> $F_{\mathrm{SWAP}} \approx (0{,}99)^3 \approx 0{,}9703$ ($97{,}0\%$, galat berlipat hampir $3\times$!). <em>Latihan:</em> Hitung estimasi fidelitas SWAP bila $F_{\mathrm{CNOT}} = 0{,}995$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada dekomposisi SWAP/iSWAP tanpa membahas algoritma routing graf lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Gerbang CZ (Controlled-Z) dan simetri kontrol-target</em> utuh, parameter di sini diteruskan ke <em>Dekomposisi controlled-$U$ ($CU$) sembarang ke dua CNOT</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Controlled operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SWAP hanya membutuhkan $2$ CNOT (seharusnya minimal $3$ CNOT jika tanpa ancilla).</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi controlled-$U$ ($CU$) sembarang ke dua CNOT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memecah gerbang controlled-$U$ satu-qubit menjadi $2$ CNOT dan rotasi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah gerbang controlled-$U$ satu-qubit menjadi $2$ CNOT dan rotasi lokal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi controlled-$U$ ($CU$) sembarang ke dua CNOT</em>.</li><li>Pendalaman materi mengenai controlled-$U$ satu target.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghilangkan faktor fase global $e^{i\alpha}$ dari $U$ sehingga kehilangan fase relatif pada qubit kontrol saat diubah menjadi $CU$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U = e^{i\alpha} A X B X C$ dengan $ABC = I$ (lemma $ABC$), maka gerbang controlled-$U$ dapat diwujudkan tepat menggunakan $2$ gerbang CNOT, $A, B, C$, dan fase $R_z(\alpha)$ pada qubit kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dekomposisi $U$ dalam format ZYZ; 2. Tetapkan $A = R_z(\beta)R_y(\gamma/2)$, $B = R_y(-\gamma/2)R_z(-(\delta+\beta)/2)$, $C = R_z((\delta-\beta)/2)$; 3. Cek bahwa saat kontrol $0$ berlaku $ABC=I$, saat $1$ berlaku $e^{i\alpha}U$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu gerbang controlled-$H$ membutuhkan $2$ CNOT dan controlled-$S$ juga $2$ CNOT, berapa total CNOT maksimum untuk membentuk gerbang $CR_z(\theta)$ memakai $R_z(\theta) = A X B X C$? <em>Kunci singkat:</em> Maksimum $2$ CNOT (dengan $A = R_z(\theta/2), B = R_z(-\theta/2), C = I$). <em>Latihan:</em> Verifikasi bahwa $R_z(\theta/2) X R_z(-\theta/2) X = R_z(\theta)$!</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas controlled-$U$ satu target tanpa membahas multi-controlled-$U$.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Gerbang SWAP, iSWAP, dan ekspresinya dalam CNOT</em> dan mendasari keputusan pada <em>Gerbang Toffoli (CCX) sebagai gerbang universal klasik reversibel</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Controlled operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor fase global $e^{i\alpha}$ dari $U$ sehingga kehilangan fase relatif pada qubit kontrol saat diubah menjadi $CU$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Gerbang Tiga-Qubit dan Multi-Controlled (Toffoli & Fredkin)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gerbang Tiga-Qubit dan Multi-Controlled (Toffoli & Fredkin) melalui rangkaian materi: Gerbang Toffoli (CCX) sebagai gerbang universal klasik reversibel, Dekomposisi eksak Toffoli menjadi 6 CNOT dan 7 gerbang $T/T^\dagger$, Gerbang Fredkin (CSWAP) dan konservasi bobot Hamming, Sirkuit SWAP test untuk mengukur tumpang tindih $|\langle\psi|\phi\rangle|^2$, Dekomposisi multi-controlled $X$ ($C^n X$) dengan vs tanpa ancilla.</p>

  <details>
  <summary><h3>A. Gerbang Toffoli (CCX) sebagai gerbang universal klasik reversibel</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggunakan gerbang Toffoli untuk meniru gerbang klasik AND, NAND, dan FANOUT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan gerbang Toffoli untuk meniru gerbang klasik AND, NAND, dan FANOUT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang Toffoli (CCX) sebagai gerbang universal klasik reversibel</em>.</li><li>Pendalaman materi mengenai logika reversibel Toffoli.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mereset (uncompute) ancilla sampah hasil operasi klasik sehingga merusak interferensi kuantum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $\mathrm{CCX}|a, b, c\rangle = |a, b, c \oplus (a \cdot b)\rangle$ membalik target hanya bila kedua kontrol $|1\rangle$; dengan ancilla $c=0$ ia menghitung AND, dan dengan $c=1$ ia menghitung NAND (universal klasik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan input pada dua kontrol $a, b$; 2. Setel target $c=0$ untuk AND atau $c=1$ untuk NAND; 3. Pastikan semua operasi dapat dibalik (uncompute).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika input Toffoli adalah $|1, 1, 0\rangle$ dilanjutkan $|1, 0, 1\rangle$ (diterapkan ke register sama), berapa keluaran akhirnya? <em>Kunci singkat:</em> Pertama $|1,1,0\rangle \mapsto |1,1,1\rangle$; untuk $|1,0,1\rangle$ tetap $|1,0,1\rangle$. <em>Latihan:</em> Nilai input mana yang wajib diisi agar Toffoli bertindak sebagai gerbang NOT tunggal pada target $c$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas logika reversibel Toffoli tanpa menguraikan sirkuit aritmetika adder penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dekomposisi controlled-$U$ ($CU$) sembarang ke dua CNOT</em>, uraian ini membuka jalan menuju <em>Dekomposisi eksak Toffoli menjadi 6 CNOT dan 7 gerbang $T/T^\dagger$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Toffoli &amp; Fredkin gates)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereset (uncompute) ancilla sampah hasil operasi klasik sehingga merusak interferensi kuantum.</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi eksak Toffoli menjadi 6 CNOT dan 7 gerbang $T/T^\dagger$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung biaya sumber daya standar implementasi Toffoli pada perangkat keras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya sumber daya standar implementasi Toffoli pada perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi eksak Toffoli menjadi 6 CNOT dan 7 gerbang $T/T^\dagger$</em>.</li><li>Pendalaman materi mengenai dekomposisi eksak.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira satu gerbang Toffoli berbiaya sama dengan satu gerbang CNOT pada prosesor NISQ.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi standar Barenco-Nielsen-Chuang memecah satu gerbang Toffoli eksak menjadi $6$ CNOT, $2$ Hadamard, $1$ $S$, dan $7$ gerbang $T/T^\dagger$ (dengan kedalaman $T$ sebesar $3$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah CNOT dan gerbang $T$ per Toffoli; 2. Gunakan <em>relative-phase Toffoli</em> (Margolus) jika fase relatif diizinkan (hanya $3$ CNOT); 3. Bandingkan galat total sirkuit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit oracle memiliki $15$ gerbang Toffoli. Hitung total gerbang CNOT dan $T/T^\dagger$ setelah dekomposisi eksak standar! <em>Kunci singkat:</em> $15 \times 6 = 90$ CNOT dan $15 \times 7 = 105$ gerbang $T/T^\dagger$. <em>Latihan:</em> Berapa jumlah CNOT bila seluruh $15$ Toffoli dapat diganti <em>relative-phase Toffoli</em> ($3$ CNOT)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dekomposisi eksak tanpa membahas <em>ancilla-assisted T-count 4</em> Jones.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Gerbang Toffoli (CCX) sebagai gerbang universal klasik reversibel</em> dengan penerapan di <em>Gerbang Fredkin (CSWAP) dan konservasi bobot Hamming</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Toffoli &amp; Fredkin gates)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu gerbang Toffoli berbiaya sama dengan satu gerbang CNOT pada prosesor NISQ.</p>

  </details>

  <details>
  <summary><h3>C. Gerbang Fredkin (CSWAP) dan konservasi bobot Hamming</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami aksi pertukaran terkontrol Fredkin dan penggunaannya dalam <em>SWAP test</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami aksi pertukaran terkontrol Fredkin dan penggunaannya dalam <em>SWAP test</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang Fredkin (CSWAP) dan konservasi bobot Hamming</em>.</li><li>Pendalaman materi mengenai fredkin dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira CSWAP mengubah jumlah eksitasi foton/bit $1$ pada inputnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $\mathrm{CSWAP}|c, a, b\rangle$ menukar $|a\rangle$ dan $|b\rangle$ jika $c=1$; sifat penting Fredkin adalah menjaga jumlah bit $1$ (<em>Hamming weight</em>) selalu tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek jumlah bit $1$ sebelum dan sesudah gerbang; 2. Bangun CSWAP dari $2$ CNOT + $1$ Toffoli ($\mathrm{CNOT}_{32}\,\mathrm{CCX}_{123}\,\mathrm{CNOT}_{32}$); 3. Gunakan di dalam <em>SWAP test</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi aksi $\mathrm{CSWAP}|1, 0, 1\rangle$ dan hitung bobot Hamming (jumlah bit bernilai $1$) sebelum dan sesudahnya! <em>Kunci singkat:</em> Keluaran $|1, 1, 0\rangle$; bobot Hamming tetap $2$ sebelum dan sesudah. <em>Latihan:</em> Jika Fredkin dibangun dari $1$ Toffoli + $2$ CNOT, berapa total CNOT dekomposisinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan Fredkin dasar tanpa membahas implementasi optik Kerr.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Dekomposisi eksak Toffoli menjadi 6 CNOT dan 7 gerbang $T/T^\dagger$</em> agar siap dipakai pada analisis <em>Sirkuit SWAP test untuk mengukur tumpang tindih $|\langle\psi|\phi\rangle|^2$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Toffoli &amp; Fredkin gates)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CSWAP mengubah jumlah eksitasi foton/bit $1$ pada inputnya.</p>

  </details>

  <details>
  <summary><h3>D. Sirkuit SWAP test untuk mengukur tumpang tindih $|\langle\psi|\phi\rangle|^2$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung probabilitas ancilla $|0\rangle$ pada sirkuit <em>SWAP test</em> untuk mengestimasi kemiripan dua keadaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung probabilitas ancilla $|0\rangle$ pada sirkuit <em>SWAP test</em> untuk mengestimasi kemiripan dua keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit SWAP test untuk mengukur tumpang tindih $|\langle\psi|\phi\rangle|^2$</em>.</li><li>Pendalaman materi mengenai sWAP test standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengharapkan $P(0) = 0$ ketika dua keadaan saling ortogonal (seharusnya $P(0) = 0{,}5$, bukan $0$!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ancilla $|0\rangle$, sirkuit menerapkan $H - \mathrm{CSWAP} - H$ lalu mengukur ancilla; peluang memperoleh $|0\rangle$ adalah $P(0) = \frac{1}{2} + \frac{1}{2}|\langle\psi|\phi\rangle|^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan $|0\rangle|\psi\rangle|\phi\rangle$; 2. Jalankan $H$, CSWAP, dan $H$ pada ancilla; 3. Hitung $|\langle\psi|\phi\rangle|^2 = 2P(0) - 1$ dari data shot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>SWAP test</em> menghasilkan $P(0) = 0{,}82$ ($82\%$). Hitung tumpang tindih $|\langle\psi|\phi\rangle|^2$ antara kedua keadaan masukan! <em>Kunci singkat:</em> $2(0{,}82) - 1 = 0{,}64$. <em>Latihan:</em> Berapa $P(0)$ yang akan diamati bila kedua keadaan saling ortogonal ($|\langle\psi|\phi\rangle| = 0$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas SWAP test standar tanpa membahas <em>destructive SWAP test</em> tanpa ancilla.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Gerbang Fredkin (CSWAP) dan konservasi bobot Hamming</em> utuh, parameter di sini diteruskan ke <em>Dekomposisi multi-controlled $X$ ($C^n X$) dengan vs tanpa ancilla</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Toffoli &amp; Fredkin gates)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan $P(0) = 0$ ketika dua keadaan saling ortogonal (seharusnya $P(0) = 0{,}5$, bukan $0$!).</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi multi-controlled $X$ ($C^n X$) dengan vs tanpa ancilla</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan pertumbuhan jumlah gerbang Toffoli saat membangun $C^n X$ memakai ancilla bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pertumbuhan jumlah gerbang Toffoli saat membangun $C^n X$ memakai ancilla bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi multi-controlled $X$ ($C^n X$) dengan vs tanpa ancilla</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada tangga ancilla bersih.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa melakukan langkah <em>uncompute</em> ancilla sehingga ancilla tetap terbelit dengan data utama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $n - 1$ qubit ancilla bersih ($|0\rangle$), gerbang $C^n X$ dapat didekomposisi ke $2n - 1$ gerbang Toffoli (linier $O(n)$), lalu ancilla dibersihkan (<em>uncompute</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan $n-1$ ancilla bersih; 2. Hitung AND berantai menuju ancilla terakhir; 3. Terapkan balik tangga Toffoli untuk mereset seluruh ancilla ke $|0\rangle$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gerbang $C^5 X$ ($n=5$ kontrol), hitung jumlah qubit ancilla bersih dan jumlah gerbang Toffoli yang dipakai dengan skema tangga linier! <em>Kunci singkat:</em> Ancilla bersih: $5 - 1 = 4$; jumlah Toffoli: $2(5) - 1 = 9$ (lebih baik daripada pertumbuhan eksponensial tanpa ancilla!). <em>Latihan:</em> Hitung kebutuhan ancilla dan Toffoli untuk $C^{10} X$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada tangga ancilla bersih tanpa membahas <em>dirty ancilla</em> Barenco.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sirkuit SWAP test untuk mengukur tumpang tindih $|\langle\psi|\phi\rangle|^2$</em> dan mendasari keputusan pada <em>Definisi himpunan gerbang universal eksak vs aproksimasi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 (Toffoli &amp; Fredkin gates)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan langkah <em>uncompute</em> ancilla sehingga ancilla tetap terbelit dengan data utama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Universalitas Gerbang dan Teorema Solovay-Kitaev</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Universalitas Gerbang dan Teorema Solovay-Kitaev melalui rangkaian materi: Definisi himpunan gerbang universal eksak vs aproksimasi, Teorema Solovay-Kitaev: efisiensi aproksimasi $O(\log^c(1/\epsilon))$, Grup Clifford dan teorema Gottesman-Knill, Sintesis Clifford+T dan metrik T-count / T-depth, Dekomposisi KAK (Cartan) untuk gerbang dua-qubit $SU(4)$ sembarang.</p>

  <details>
  <summary><h3>A. Definisi himpunan gerbang universal eksak vs aproksimasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan universalitas kontinu (eksak) dari himpunan diskret rapat (aproksimasi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan universalitas kontinu (eksak) dari himpunan diskret rapat (aproksimasi).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Definisi himpunan gerbang universal eksak vs aproksimasi</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada definisi universalitas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira setiap himpunan gerbang yang mencakup CNOT sudah otomatis universal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $\{R_x(\theta), R_y(\theta), R_z(\theta), \mathrm{CNOT}\}$ bersifat universal eksak untuk seluruh $U(2^n)$, sedangkan himpunan diskret $\{H, T, \mathrm{CNOT}\}$ bersifat universal aproksimasi (rapat dalam $SU(2^n)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah gerbang $1$-qubit dapat menutup seluruh $SU(2)$; 2. Pastikan ada minimal satu gerbang entangling $2$-qubit (seperti CNOT/CZ); 3. Cek ketertutupan toleransi galat $\epsilon$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah himpunan $\{H, S, \mathrm{CNOT}\}$ (grup Clifford) bersifat universal untuk komputasi kuantum? <em>Kunci singkat:</em> Tidak! Hanya menghasilkan titik diskret berhingga (dapat disimulasikan klasik efisien oleh Gottesman-Knill). <em>Latihan:</em> Satu gerbang apa yang harus ditambahkan ke $\{H, S, \mathrm{CNOT}\}$ agar menjadi universal aproksimasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada definisi universalitas tanpa membuktikan densitas penuh grup Lie $SU(d)$.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dekomposisi multi-controlled $X$ ($C^n X$) dengan vs tanpa ancilla</em>, uraian ini membuka jalan menuju <em>Teorema Solovay-Kitaev: efisiensi aproksimasi $O(\log^c(1/\epsilon))$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 (Universal quantum gates &amp; Solovay-Kitaev)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap himpunan gerbang yang mencakup CNOT sudah otomatis universal.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Solovay-Kitaev: efisiensi aproksimasi $O(\log^c(1/\epsilon))$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung orde panjang rangkaian gerbang diskret untuk mencapai presisi target $\epsilon$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde panjang rangkaian gerbang diskret untuk mencapai presisi target $\epsilon$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teorema Solovay-Kitaev: efisiensi aproksimasi $O(\log^c(1/\epsilon))$</em>.</li><li>Pendalaman materi mengenai pernyataan dan skala teorema Solovay-Kitaev.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira memperketat toleransi $\epsilon$ sepuluh kali lipat akan memaksa jumlah gerbang membengkak sepuluh kali lipat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Solovay-Kitaev menjamin setiap gerbang satu-qubit dapat didekati hingga jarak operator $\epsilon$ memakai hanya $O(\log^c(1/\epsilon))$ gerbang dari himpunan diskret $\{H, T\}$ (dengan $c \approx 3{,}97$, disempurnakan Ross-Selinger menjadi $O(\log(1/\epsilon))$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas kesalahan aproksimasi $\epsilon$; 2. Evaluasi faktor logaritmik $\log(1/\epsilon)$; 3. Bandingkan pertumbuhan polilogaritmik vs eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika akurasi gerbang diperketat dari $\epsilon_1 = 10^{-2}$ menjadi $\epsilon_2 = 10^{-6}$ (membaik $10.000\times$!), berapa kali lipat jumlah gerbang Ross-Selinger ($\propto \log_{10}(1/\epsilon)$) bertambah? <em>Kunci singkat:</em> Dari $\log_{10}(10^2) = 2$ menjadi $\log_{10}(10^6) = 6$, hanya meningkat $3\times$ lipat! <em>Latihan:</em> Hitung rasio peningkatan $\log_{10}(1/\epsilon)$ bila akurasi diperketat dari $10^{-3}$ ke $10^{-12}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pernyataan dan skala teorema Solovay-Kitaev tanpa menulis pembuktian kommutator grup rekursif.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Definisi himpunan gerbang universal eksak vs aproksimasi</em> dengan penerapan di <em>Grup Clifford dan teorema Gottesman-Knill</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 (Universal quantum gates &amp; Solovay-Kitaev)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperketat toleransi $\epsilon$ sepuluh kali lipat akan memaksa jumlah gerbang membengkak sepuluh kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Grup Clifford dan teorema Gottesman-Knill</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami batas komputasi sirkuit Clifford dan mengapa gerbang $T$ dibutuhkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas komputasi sirkuit Clifford dan mengapa gerbang $T$ dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Grup Clifford dan teorema Gottesman-Knill</em>.</li><li>Pendalaman materi mengenai implikasi Gottesman-Knill.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengklaim keunggulan kuantum pada sirkuit Clifford raksasa hanya karena jumlah qubitnya besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup Clifford adalah normalizer grup Pauli yang dibangkitkan $\{H, S, \mathrm{CNOT}\}$; menurut teorema Gottesman-Knill, seluruh sirkuit Clifford berinput $|0\rangle^{\otimes n}$ dan diukur di basis $Z$ dapat disimulasikan klasik dalam waktu polinomial $O(n^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan lapisan Clifford dari gerbang non-Clifford ($T$); 2. Hitung <em>T-count</em> sebagai penentu utama biaya simulasi klasik dan koreksi galat; 3. Evaluasi peluang percepatan kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit $n = 200$ qubit memiliki $5.000$ gerbang CNOT, $3.000$ gerbang $H$, $2.000$ gerbang $S$, dan $0$ gerbang $T$. Dapatkah sirkuit ini disimulasikan secara eksak di laptop klasik? <em>Kunci singkat:</em> Ya! Karena seluruhnya gerbang Clifford (T-count $= 0$), dapat disimulasikan dalam hitungan milidetik. <em>Latihan:</em> Apa yang terjadi bila kita menyisipkan $60$ gerbang $T$ secara tersebar di sirkuit tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas implikasi Gottesman-Knill tanpa menguraikan algoritma <em>stabilizer rank</em> Bravyi-Gosset.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Teorema Solovay-Kitaev: efisiensi aproksimasi $O(\log^c(1/\epsilon))$</em> agar siap dipakai pada analisis <em>Sintesis Clifford+T dan metrik T-count / T-depth</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 (Universal quantum gates &amp; Solovay-Kitaev)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim keunggulan kuantum pada sirkuit Clifford raksasa hanya karena jumlah qubitnya besar.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis Clifford+T dan metrik T-count / T-depth</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengoptimalkan biaya gerbang non-Clifford untuk arsitektur <em>fault-tolerant</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan biaya gerbang non-Clifford untuk arsitektur <em>fault-tolerant</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sintesis Clifford+T dan metrik T-count / T-depth</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan metrik biaya Clifford+T.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa hanya meminimalkan jumlah CNOT saat menargetkan komputer kuantum <em>fault-tolerant</em> masa depan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada komputasi toleran kesalahan (mis. surface code), gerbang Clifford relatif murah sedangkan setiap gerbang $T$ membutuhkan <em>magic state distillation</em> mahal, sehingga <em>T-count</em> dan <em>T-depth</em> adalah metrik optimasi utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total gerbang $T$ dan $T^\dagger$ (<em>T-count</em>); 2. Jadwalkan gerbang $T$ paralel untuk menentukan <em>T-depth</em>; 3. Gabungkan $T \cdot T = S$ untuk memangkas biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sirkuit terdiri atas $40$ gerbang $T$ dan $60$ gerbang CNOT. Jika biaya sumber daya satu <em>magic state</em> $T$ pada kode koreksi galat diperkirakan $100\times$ lebih mahal dari satu CNOT logis, berapa persen total biaya sirkuit yang didominasi oleh gerbang $T$? <em>Kunci singkat:</em> Biaya $T$: $40 \times 100 = 4.000$; biaya CNOT: $60$; porsi gerbang $T = 4.000 / 4.060 \approx 98{,}5\%$. <em>Latihan:</em> Jika optimasi menurunkan T-count menjadi $20$, berapa persen penghematan biaya totalnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan metrik biaya Clifford+T tanpa membahas desain pabrik <em>magic state</em> fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Grup Clifford dan teorema Gottesman-Knill</em> utuh, parameter di sini diteruskan ke <em>Dekomposisi KAK (Cartan) untuk gerbang dua-qubit $SU(4)$ sembarang</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 (Universal quantum gates &amp; Solovay-Kitaev)</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya meminimalkan jumlah CNOT saat menargetkan komputer kuantum <em>fault-tolerant</em> masa depan.</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi KAK (Cartan) untuk gerbang dua-qubit $SU(4)$ sembarang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami batas atas mutlak jumlah gerbang CNOT untuk membangun uniter dua-qubit mana pun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas atas mutlak jumlah gerbang CNOT untuk membangun uniter dua-qubit mana pun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi KAK (Cartan) untuk gerbang dua-qubit $SU(4)$ sembarang</em>.</li><li>Pendalaman materi mengenai batas $3$-CNOT KAK.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan lebih dari $3$ CNOT saat mengimplementasikan blok $2$-qubit padat yang sudah bisa difusi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut dekomposisi Cartan/KAK, setiap gerbang uniter $2$-qubit sembarang $U \in SU(4)$ dapat disintesis tepat dengan maksimal $3$ gerbang CNOT ditambah rotasi satu-qubit sebelum dan sesudahnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspresi $U = (A_1 \otimes A_2) \exp(i(\alpha XX + \beta YY + \gamma ZZ)) (B_1 \otimes B_2)$; 2. Periksa syarat khusus untuk kasus $1$ atau $2$ CNOT; 3. Terapkan batas atas $3$ CNOT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa jumlah maksimum gerbang CNOT untuk mensintesis sebuah matriks uniter $4 \times 4$ acak yang sepenuhnya padat? <em>Kunci singkat:</em> Maksimum tepat $3$ gerbang CNOT (ditambah $4$ gerbang rotasi satu-qubit). <em>Latihan:</em> Berapa gerbang CNOT yang cukup untuk mewujudkan gerbang $\mathrm{CNOT}$ sendiri vs $\mathrm{SWAP}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan batas $3$-CNOT KAK tanpa membuktikan dekomposisi aljabar Lie $SO(4)$.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sintesis Clifford+T dan metrik T-count / T-depth</em> dan mendasari keputusan pada <em>Aturan pembatalan berpasangan (self-inverse cancellation)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 (Universal quantum gates &amp; Solovay-Kitaev)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lebih dari $3$ CNOT saat mengimplementasikan blok $2$-qubit padat yang sudah bisa difusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Identitas dan Penyederhanaan Sirkuit Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Identitas dan Penyederhanaan Sirkuit Kuantum melalui rangkaian materi: Aturan pembatalan berpasangan (self-inverse cancellation), Aturan komutasi gerbang terhadap kontrol dan target CNOT, Sirkuit <em>phase gadget</em> ($e^{-i\theta Z^{\otimes k}/2}$) dan tangga CNOT, Perhitungan <em>uncomputation</em> dan pembersihan qubit ancilla, Pengenalan singkat kalkulus ZX (ZX-Calculus) untuk optimasi.</p>

  <details>
  <summary><h3>A. Aturan pembatalan berpasangan (self-inverse cancellation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghapus pasangan gerbang involutori yang muncul berurutan pada kabel sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus pasangan gerbang involutori yang muncul berurutan pada kabel sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Aturan pembatalan berpasangan (self-inverse cancellation)</em>.</li><li>Pendalaman materi mengenai pembatalan berpasangan dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghapus pasangan $H \cdot H$ padahal terdapat gerbang kontrol CNOT di antara keduanya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang $X, Y, Z, H, \mathrm{CNOT}, \mathrm{CZ}, \mathrm{SWAP}$ semuanya memenuhi $G^2 = I$; jika dua gerbang identik bertetangga tanpa gerbang tak-komut di antaranya, keduanya langsung terhapus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai tiap kabel untuk pola $GG$; 2. Periksa pula pola $S S^\dagger$ atau $T T^\dagger$; 3. Ulangi pemindaian (<em>peephole optimization</em>) hingga tak ada pembatalan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit memiliki deret $H \cdot X \cdot X \cdot H \cdot \mathrm{CNOT} \cdot \mathrm{CNOT}$ pada sepasang qubit. Setelah pembatalan berpasangan, berapa gerbang yang tersisa? <em>Kunci singkat:</em> $0$ gerbang (seluruhnya runtuh menjadi identitas $I$!). <em>Latihan:</em> Sederhanakan rangkaian $T \cdot T \cdot T^\dagger \cdot S^\dagger$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembatalan berpasangan dasar tanpa melibatkan sintesis matriks penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dekomposisi KAK (Cartan) untuk gerbang dua-qubit $SU(4)$ sembarang</em>, uraian ini membuka jalan menuju <em>Aturan komutasi gerbang terhadap kontrol dan target CNOT</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 &amp; Bab 4.5</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus pasangan $H \cdot H$ padahal terdapat gerbang kontrol CNOT di antara keduanya.</p>

  </details>

  <details>
  <summary><h3>B. Aturan komutasi gerbang terhadap kontrol dan target CNOT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memindahkan gerbang satu-qubit melewati CNOT agar bertemu pasangan pembatalannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan gerbang satu-qubit melewati CNOT agar bertemu pasangan pembatalannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Aturan komutasi gerbang terhadap kontrol dan target CNOT</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan aturan komutasi dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggeser gerbang $H$ melewati CNOT tanpa mengubah CNOT menjadi CZ atau membalik arah kontrol-target.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gerbang diagonal ($Z, S, T, R_z$) saling komut dengan sisi <em>kontrol</em> CNOT, dan setiap gerbang sumbu $X$ ($X, R_x$) saling komut dengan sisi <em>target</em> CNOT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Geser $R_z$ melewati titik kontrol CNOT; 2. Geser $R_x$ melewati tanda target $\oplus$ CNOT; 3. Lakukan fusion/cancellation saat dua gerbang bertemu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan sirkuit: $R_z(\theta)$ di kontrol sebelum CNOT, diikuti $R_z(-\theta)$ di kontrol sesudah CNOT! <em>Kunci singkat:</em> Karena $R_z$ komut dengan kontrol CNOT, $R_z(\theta)$ dan $R_z(-\theta)$ bertemu dan saling menghapus, menyisakan hanya $1$ CNOT. <em>Latihan:</em> Apakah $X$ di sisi <em>kontrol</em> juga saling komut dengan CNOT?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan aturan komutasi dasar tanpa membahas representasi graf <em>ZX-calculus</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Aturan pembatalan berpasangan (self-inverse cancellation)</em> dengan penerapan di <em>Sirkuit <em>phase gadget</em> ($e^{-i\theta Z^{\otimes k}/2}$) dan tangga CNOT</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 &amp; Bab 4.5</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser gerbang $H$ melewati CNOT tanpa mengubah CNOT menjadi CZ atau membalik arah kontrol-target.</p>

  </details>

  <details>
  <summary><h3>C. Sirkuit <em>phase gadget</em> ($e^{-i\theta Z^{\otimes k}/2}$) dan tangga CNOT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merakit rotasi eksponensial string Pauli berarah menggunakan tangga CNOT dan satu $R_z(\theta)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit rotasi eksponensial string Pauli berarah menggunakan tangga CNOT dan satu $R_z(\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit <em>phase gadget</em> ($e^{-i\theta Z^{\otimes k}/2}$) dan tangga CNOT</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada tangga CNOT dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan urutan balik tangga CNOT sehingga qubit tidak kembali dari ruang paritas ke ruang aslinya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menerapkan $e^{-i\frac{\theta}{2} Z_1 Z_2 Z_3}$, susun tangga CNOT ($1\to 2, 2\to 3$), terapkan $R_z(\theta)$ pada qubit $3$, lalu batalkan kembali tangga CNOT ($2\to 3, 1\to 2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah basis $X/Y$ ke $Z$ dengan $H$ atau $S^\dagger H$; 2. Bangun tangga CNOT paritas; 3. Sisipkan $R_z(\theta)$, lalu balik tangga CNOT dan kembalikan basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa jumlah gerbang CNOT yang dibutuhkan untuk menerapkan eksponensial Pauli berbobot $k = 5$ ($e^{-i\frac{\theta}{2} Z_1 Z_2 Z_3 Z_4 Z_5}$) memakai metode tangga standar? <em>Kunci singkat:</em> $2(k - 1) = 2(4) = 8$ gerbang CNOT ditambah $1$ gerbang $R_z(\theta)$. <em>Latihan:</em> Hitung jumlah CNOT untuk string Pauli berbobot $k = 10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada tangga CNOT dasar tanpa membahas optimasi pohon berimbang (<em>log-depth CNOT tree</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Aturan komutasi gerbang terhadap kontrol dan target CNOT</em> agar siap dipakai pada analisis <em>Perhitungan <em>uncomputation</em> dan pembersihan qubit ancilla</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 &amp; Bab 4.5</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan urutan balik tangga CNOT sehingga qubit tidak kembali dari ruang paritas ke ruang aslinya.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan <em>uncomputation</em> dan pembersihan qubit ancilla</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghapus keterbelitan sampah pada ancilla agar tidak merusak interferensi hasil akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus keterbelitan sampah pada ancilla agar tidak merusak interferensi hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perhitungan <em>uncomputation</em> dan pembersihan qubit ancilla</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan prinsip uncomputation.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap reset fisik langsung pada ancilla yang masih terbelit dengan register data sudah cukup aman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika fungsi klasik dihitung sebagai $|x\rangle|0\rangle|0\rangle \mapsto |x\rangle|f(x)\rangle|g(x)\rangle$, qubit sampah $|g(x)\rangle$ wajib dibalik dengan menerapkan balik sirkuit pembuatnya (<em>uncompute</em>) agar menjadi $|0\rangle$ kembali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ekspresi pada ancilla sementara; 2. Salin hasil akhir ke register keluaran memakai CNOT; 3. Terapkan invers sirkuit sementara secara terbalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu sirkuit aritmetika membutuhkan $30$ gerbang Toffoli untuk tahap <em>compute</em> dan $10$ CNOT untuk menyalin keluaran, berapa total Toffoli setelah tahap <em>uncompute</em>? <em>Kunci singkat:</em> $2 \times 30 = 60$ Toffoli (ditambah $10$ CNOT penyalin). <em>Latihan:</em> Mengapa mengabaikan <em>uncompute</em> membuat superposisi $|x\rangle$ kehilangan pola interferensi di algoritma Grover?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan prinsip uncomputation tanpa mengulas teknik <em>Bennett pebbling</em> optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sirkuit <em>phase gadget</em> ($e^{-i\theta Z^{\otimes k}/2}$) dan tangga CNOT</em> utuh, parameter di sini diteruskan ke <em>Pengenalan singkat kalkulus ZX (ZX-Calculus) untuk optimasi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.3 &amp; Bab 4.5</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap reset fisik langsung pada ancilla yang masih terbelit dengan register data sudah cukup aman.</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan singkat kalkulus ZX (ZX-Calculus) untuk optimasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali bahasa diagram laba-laba hijau ($Z$) dan merah ($X$) untuk menyederhanakan sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahasa diagram laba-laba hijau ($Z$) dan merah ($X$) untuk menyederhanakan sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengenalan singkat kalkulus ZX (ZX-Calculus) untuk optimasi</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan intuisi fusi ZX-calculus.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjumlahkan fase dua spider yang berbeda warna ($Z$ dan $X$) secara langsung tanpa aturan bialgebra.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ZX-calculus merepresentasikan sirkuit kuantum sebagai graf tak-berarah berisi simpul $Z$-spider dan $X$-spider; aturan fusi dan <em>bialgebra</em> mempermudah penghapusan gerbang T dan CNOT berlebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah gerbang menjadi spider $Z(\alpha)$ dan $X(\beta)$; 2. Gabungkan dua spider sewarna yang terhubung (jumlahkan fasenya); 3. Ekstrak kembali sirkuit akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua $Z$-spider berturut-turut memiliki sudut fase $\alpha_1 = \pi/4$ ($T$) dan $\alpha_2 = 3\pi/4$. Berapa sudut gabungan setelah aturan fusi spider diterapkan? <em>Kunci singkat:</em> $\pi/4 + 3\pi/4 = \pi$ (setara tepat satu gerbang $Z$, menghemat $1$ gerbang $T$!). <em>Latihan:</em> Apa hasil fusi dua $X$-spider masing-masing bersudut $\pi/2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan intuisi fusi ZX-calculus tanpa membuktikan kelengkapan formal seluruh aksioma ZX.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perhitungan <em>uncomputation</em> dan pembersihan qubit ancilla</em> dan mendasari keputusan pada <em>Alur kerja transpiler: dari sirkuit logis ke sirkuit fisik</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan fase dua spider yang berbeda warna ($Z$ dan $X$) secara langsung tanpa aturan bialgebra.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kompilasi, Transpilasi, dan Pemetaan Topologi Perangkat Keras</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompilasi, Transpilasi, dan Pemetaan Topologi Perangkat Keras melalui rangkaian materi: Alur kerja transpiler: dari sirkuit logis ke sirkuit fisik, Graf konektivitas (coupling map): rantai, grid, dan heavy-hex, Strategi pemetaan awal (layout) sadar derau (noise-aware mapping), Algoritma routing SWAP heuristik (SABRE), Pengurangan crosstalk dan <em>dynamical decoupling</em> pada qubit menganggur.</p>

  <details>
  <summary><h3>A. Alur kerja transpiler: dari sirkuit logis ke sirkuit fisik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan lima tahap utama kompilasi sirkuit menuju chip kuantum nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lima tahap utama kompilasi sirkuit menuju chip kuantum nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Alur kerja transpiler: dari sirkuit logis ke sirkuit fisik</em>.</li><li>Pendalaman materi mengenai alur transpiler umum.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengukur kelayakan algoritma dari jumlah CNOT logis sebelum memasukkan biaya transpilasi ke chip nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transpiler melakukan: (1) dekomposisi ke gerbang basis asli (<em>unrolling</em>); (2) pemetaan qubit awal (<em>layout</em>); (3) penyisipan SWAP (<em>routing</em>); (4) optimasi lokal; dan (5) penjadwalan waktu pulsa (<em>scheduling</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan graf konektivitas perangkat (<em>coupling map</em>); 2. Pilih himpunan gerbang basis asli; 3. Evaluasi kenaikan jumlah gerbang dan depth pasca-transpilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sirkuit logis memiliki $10$ gerbang CNOT, namun setelah transpilasi ke topologi grid dengan routing SWAP menghasilkan tambahan $6$ gerbang SWAP ($3$ CNOT/SWAP). Berapa total CNOT fisik akhir? <em>Kunci singkat:</em> $10 + (6 \times 3) = 28$ CNOT (overhead $2{,}8\times$!). <em>Latihan:</em> Berapa total CNOT fisik jika jumlah SWAP berhasil ditekan oleh optimizer dari $6$ menjadi $2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan alur transpiler umum tanpa membahas spesifik API Qiskit/Cirq versi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengenalan singkat kalkulus ZX (ZX-Calculus) untuk optimasi</em>, uraian ini membuka jalan menuju <em>Graf konektivitas (coupling map): rantai, grid, dan heavy-hex</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur kelayakan algoritma dari jumlah CNOT logis sebelum memasukkan biaya transpilasi ke chip nyata.</p>

  </details>

  <details>
  <summary><h3>B. Graf konektivitas (coupling map): rantai, grid, dan heavy-hex</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan derajat tetangga dan diameter beberapa arsitektur chip kuantum populer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan derajat tetangga dan diameter beberapa arsitektur chip kuantum populer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Graf konektivitas (coupling map): rantai, grid, dan heavy-hex</em>.</li><li>Pendalaman materi mengenai subbab ini membandingkan topologi chip padat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh chip kuantum modern memiliki konektivitas semua-ke-semua (<em>all-to-all</em>) seperti perangkat kecil ion terperangkap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi rantai linear memiliki derajat maksimum $2$ (mudah dibuat namun diameter $O(n)$); heavy-hex (IBM) memiliki derajat $2\text{–}3$ untuk menekan crosstalk frekuensi; grid 2D memiliki derajat $4$ dengan diameter $O(\sqrt{n})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak jalur terpendek $d(u,v)$ antar dua qubit; 2. Estimasi biaya SWAP minimum ($d - 1$ SWAP); 3. Bandingkan kepadatan jalur terhadap risiko crosstalk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua qubit berada di ujung berlawanan dari chip rantai linear berisi $n = 9$ qubit ($0$ hingga $8$, jarak $= 8$). Berapa jumlah minimum gerbang SWAP untuk mempertemukan keduanya di sisi yang bersebelahan? <em>Kunci singkat:</em> $8 - 1 = 7$ SWAP ($21$ CNOT ekstra!). <em>Latihan:</em> Pada grid $3 \times 3$ ($9$ qubit), berapa jarak terpendek Manhattan antara pojok $(0,0)$ dan $(2,2)$ serta SWAP minimumnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan topologi chip padat tanpa membahas arsitektur fotonik modular.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Alur kerja transpiler: dari sirkuit logis ke sirkuit fisik</em> dengan penerapan di <em>Strategi pemetaan awal (layout) sadar derau (noise-aware mapping)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh chip kuantum modern memiliki konektivitas semua-ke-semua (<em>all-to-all</em>) seperti perangkat kecil ion terperangkap.</p>

  </details>

  <details>
  <summary><h3>C. Strategi pemetaan awal (layout) sadar derau (noise-aware mapping)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih subgraf qubit fisik dengan fidelitas tertinggi untuk menjalankan sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih subgraf qubit fisik dengan fidelitas tertinggi untuk menjalankan sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Strategi pemetaan awal (layout) sadar derau (noise-aware mapping)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pemetaan statik awal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih nomor qubit $0, 1, 2, \dots$ secara acak tanpa memeriksa peta kalibrasi galat harian chip.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Qubit fisik di satu chip tidak seragam kualitasnya; pemetaan <em>noise-aware</em> menempatkan qubit logis tersibuk pada pasangan fisik yang memiliki galat $2$-qubit dan galat pembacaan paling kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan pasangan qubit fisik berdasarkan fidelitas $F_{2q}$; 2. Petakan pasangan logis paling sering berinteraksi ke pasangan terbaik; 3. Hindari qubit yang sedang memiliki $T_1$ rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Chip memiliki dua pasang qubit: Jalur A ($F_{2q}=0{,}995$) dan Jalur B ($F_{2q}=0{,}970$). Untuk sirkuit yang memerlukan $20$ CNOT pada pasangan tersebut, bandingkan fidelitas kumulatif kedua pilihan ($F_{2q}^{20}$)! <em>Kunci singkat:</em> Jalur A: $0{,}995^{20} \approx 0{,}905$ ($90{,}5\%$); Jalur B: $0{,}970^{20} \approx 0{,}544$ ($54{,}4\%$). <em>Latihan:</em> Hitung rasio perbaikan fidelitas Jalur A dibanding Jalur B.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pemetaan statik awal tanpa membahas rekalibrasi dinamis waktu-nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Graf konektivitas (coupling map): rantai, grid, dan heavy-hex</em> agar siap dipakai pada analisis <em>Algoritma routing SWAP heuristik (SABRE)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nomor qubit $0, 1, 2, \dots$ secara acak tanpa memeriksa peta kalibrasi galat harian chip.</p>

  </details>

  <details>
  <summary><h3>D. Algoritma routing SWAP heuristik (SABRE)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami prinsip kerja algoritma pencarian maju-mundur untuk meminimalkan SWAP tambahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip kerja algoritma pencarian maju-mundur untuk meminimalkan SWAP tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Algoritma routing SWAP heuristik (SABRE)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip heuristik SABRE.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira algoritma heuristik selalu menghasilkan jumlah SWAP minimum global yang sama di setiap seed acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah routing optimal bersifat NP-hard; algoritma heuristik seperti SABRE mengevaluasi <em>front layer</em> gerbang siap jalan menggunakan fungsi biaya jarak plus <em>lookahead</em> ke lapisan berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk himpunan gerbang siap eksekusi (<em>front layer</em>); 2. Hitung biaya jarak seluruh calon SWAP; 3. Pilih SWAP yang paling menurunkan jarak rata-rata dan ulangi hingga selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah <em>front layer</em> memiliki dua CNOT dengan jarak saat ini $d_1 = 3$ dan $d_2 = 2$ (jumlah jarak $= 5$), dan satu calon SWAP menurunkan keduanya menjadi $d_1' = 2, d_2' = 1$ (jumlah $= 3$), berapa penurunan fungsi biaya dasar? <em>Kunci singkat:</em> Turun sebesar $5 - 3 = 2$ satuan jarak. <em>Latihan:</em> Mengapa menambahkan komponen <em>lookahead</em> membantu mencegah SWAP yang menguntungkan satu lapisan tetapi merusak lapisan berikutnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip heuristik SABRE tanpa menuliskan implementasi penuh struktur data grafnya.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Strategi pemetaan awal (layout) sadar derau (noise-aware mapping)</em> utuh, parameter di sini diteruskan ke <em>Pengurangan crosstalk dan <em>dynamical decoupling</em> pada qubit menganggur</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.5 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira algoritma heuristik selalu menghasilkan jumlah SWAP minimum global yang sama di setiap seed acak.</p>

  </details>

  <details>
  <summary><h3>E. Pengurangan crosstalk dan <em>dynamical decoupling</em> pada qubit menganggur</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melindungi qubit yang sedang menunggu giliran di sirkuit dalam dengan menyisipkan urutan pulsa gema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi qubit yang sedang menunggu giliran di sirkuit dalam dengan menyisipkan urutan pulsa gema.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengurangan crosstalk dan <em>dynamical decoupling</em> pada qubit menganggur</em>.</li><li>Pendalaman materi mengenai dynamical decoupling sederhana.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyisipkan jumlah pulsa $X$ ganjil sehingga membalik keadaan logis qubit data secara tak sengaja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit yang tidak seimbang menyisakan jeda panjang (<em>idle time</em>) pada sebagian qubit; menyisipkan urutan pulsa $X - X$ atau $X - Y - X - Y$ (dynamical decoupling) membatalkan drift fase statik tanpa mengubah logika sirkuit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jendela waktu tunggu panjang di jadwal sirkuit; 2. Sisipkan pasangan pulsa involutori ($XX = I$) secara simetris; 3. Pastikan total efek logis tetap identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu qubit harus menganggur selama $t_{idle} = 4\,\mu\text{s}$ sementara qubit lain menjalankan CNOT. Jika disisipkan $2$ pulsa $X$ masing-masing berdurasi $25\text{ ns}$, berapa jeda antar-pulsa yang seimbang ($t_{idle} = t_1 + d_X + t_2 + d_X + t_3$ dengan $t_1 = t_3 = t_2/2$)? <em>Kunci singkat:</em> Sisa jeda $= 4.000 - 50 = 3.950\text{ ns}$, sehingga $t_1 = t_3 = 987{,}5\text{ ns}$ dan $t_2 = 1.975\text{ ns}$. <em>Latihan:</em> Mengapa jumlah pulsa $X$ dalam dynamical decoupling harus genap?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dynamical decoupling sederhana tanpa analisis filter fungsi spektrum derau.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Algoritma routing SWAP heuristik (SABRE)</em> dan mendasari keputusan pada <em>Persiapan superposisi seragam $H^{\otimes n}|0\rangle^{\otimes n}$</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan jumlah pulsa $X$ ganjil sehingga membalik keadaan logis qubit data secara tak sengaja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Membangun Blok Sirkuit Algoritma Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Membangun Blok Sirkuit Algoritma Dasar melalui rangkaian materi: Persiapan superposisi seragam $H^{\otimes n}|0\rangle^{\otimes n}$, Konstruksi sirkuit GHZ $n$-qubit dengan kedalaman linier vs logaritmik, Sirkuit penambah kuantum (Half-Adder & Full-Adder reversibel), Konstruksi <em>phase oracle</em> ($U_f|x\rangle = (-1)^{f(x)}|x\rangle$), Transformasi Fourier Kuantum (QFT) sebagai sirkuit gerbang.</p>

  <details>
  <summary><h3>A. Persiapan superposisi seragam $H^{\otimes n}|0\rangle^{\otimes n}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menciptakan superposisi merata dari $2^n$ keadaan basis dengan kedalaman sirkuit $1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menciptakan superposisi merata dari $2^n$ keadaan basis dengan kedalaman sirkuit $1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Persiapan superposisi seragam $H^{\otimes n}|0\rangle^{\otimes n}$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada superposisi awal seragam.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira membuat superposisi $2^n$ keadaan membutuhkan $2^n$ gerbang (sebenarnya hanya $n$ gerbang $H$ berdepth $1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menerapkan gerbang Hadamard paralel pada seluruh $n$ qubit menghasilkan $H^{\otimes n}|0\rangle^{\otimes n} = \frac{1}{\sqrt{2^n}}\sum_{x=0}^{2^n - 1} |x\rangle$ dengan amplitudo sama $1/2^{n/2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inisialisasi $n$ qubit ke $|0\rangle$; 2. Terapkan $H$ serentak pada tiap qubit; 3. Pastikan probabilitas tiap string $x$ sama sebesar $1/2^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk register $n = 6$ qubit, hitung jumlah total basis dalam superposisi seragam $H^{\otimes 6}|0\rangle^{\otimes 6}$, nilai tiap amplitudo, dan peluang tiap hasil! <em>Kunci singkat:</em> $2^6 = 64$ keadaan basis; amplitudo $= 1/\sqrt{64} = 1/8 = 0{,}125$; probabilitas $= 1/64 \approx 1{,}56\%$. <em>Latihan:</em> Hitung amplitudo dan probabilitas tiap keadaan basis untuk $n = 10$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada superposisi awal seragam tanpa membahas persiapan distribusi probabilitas tak-seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengurangan crosstalk dan <em>dynamical decoupling</em> pada qubit menganggur</em>, uraian ini membuka jalan menuju <em>Konstruksi sirkuit GHZ $n$-qubit dengan kedalaman linier vs logaritmik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 5.1 (Quantum Fourier transform)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuat superposisi $2^n$ keadaan membutuhkan $2^n$ gerbang (sebenarnya hanya $n$ gerbang $H$ berdepth $1$).</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi sirkuit GHZ $n$-qubit dengan kedalaman linier vs logaritmik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merakit keadaan GHZ $\frac{1}{\sqrt{2}}(|0\dots 0\rangle + |1\dots 1\rangle)$ memakai tangga atau pohon CNOT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit keadaan GHZ $\frac{1}{\sqrt{2}}(|0\dots 0\rangle + |1\dots 1\rangle)$ memakai tangga atau pohon CNOT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konstruksi sirkuit GHZ $n$-qubit dengan kedalaman linier vs logaritmik</em>.</li><li>Pendalaman materi mengenai konstruksi GHZ ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira memangkas kedalaman CNOT menjadi $\log_2 n$ juga mengurangi jumlah total gerbang CNOT (jumlah CNOT tetap $n-1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema tangga standar memakai $1$ gerbang $H$ dan $n-1$ CNOT berurutan (depth $n$), sedangkan skema pohon biner memakai jumlah CNOT sama namun memangkas depth menjadi $O(\log n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan $H$ pada qubit $0$; 2. Sebarkan keterbelitan lewat CNOT berurutan atau cabang pohon; 3. Verifikasi hanya $|0\dots 0\rangle$ dan $|1\dots 1\rangle$ yang muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuat keadaan GHZ $n = 16$ qubit, bandingkan kedalaman CNOT tangga linier ($n-1$) vs pohon biner seimbang ($\log_2 n$)! <em>Kunci singkat:</em> Tangga linier: depth CNOT $= 15$; pohon biner: depth CNOT $= \log_2 16 = 4$ (hampir $4\times$ lebih dangkal dan tahan dekoherensi!). <em>Latihan:</em> Hitung depth pohon biner untuk keadaan GHZ $n = 32$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konstruksi GHZ ideal tanpa membahas pengujian saksi keterbelitan eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Persiapan superposisi seragam $H^{\otimes n}|0\rangle^{\otimes n}$</em> dengan penerapan di <em>Sirkuit penambah kuantum (Half-Adder & Full-Adder reversibel)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 5.1 (Quantum Fourier transform)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memangkas kedalaman CNOT menjadi $\log_2 n$ juga mengurangi jumlah total gerbang CNOT (jumlah CNOT tetap $n-1$).</p>

  </details>

  <details>
  <summary><h3>C. Sirkuit penambah kuantum (Half-Adder & Full-Adder reversibel)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merakit aritmetika biner dasar memakai gerbang CNOT dan Toffoli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit aritmetika biner dasar memakai gerbang CNOT dan Toffoli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit penambah kuantum (Half-Adder & Full-Adder reversibel)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada adder dasar satu bit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghapus bit input $a$ tanpa menyimpannya sehingga membuat operasi penjumlahan tidak lagi reversibel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Half-adder reversibel menghitung <em>Sum</em> ($a \oplus b$) memakai CNOT dan <em>Carry</em> ($a \cdot b$) memakai Toffoli tanpa kehilangan informasi masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Carry ke ancilla $|0\rangle$ memakai Toffoli($a, b, c_{out}$); 2. Hitung Sum memakai CNOT($a, b$); 3. Cek tabel kebenaran $4$ kombinasi input.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah <em>half-adder</em> kuantum dengan input $a=1, b=1, c_{in}=0$, berapa keluaran qubit $(a, \text{Sum}, \text{Carry})$? <em>Kunci singkat:</em> $(1, 0, 1)$, sesuai $1 + 1 = (10)_2$ dengan Carry $=1$ dan Sum $=0$. <em>Latihan:</em> Berapa jumlah gerbang Toffoli dan CNOT untuk merangkai $1$ <em>full-adder</em> (menjumlah $a+b+c_{in}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada adder dasar satu bit tanpa membahas adder ripple-carry Cuccaro penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Konstruksi sirkuit GHZ $n$-qubit dengan kedalaman linier vs logaritmik</em> agar siap dipakai pada analisis <em>Konstruksi <em>phase oracle</em> ($U_f|x\rangle = (-1)^{f(x)}|x\rangle$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 5.1 (Quantum Fourier transform)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus bit input $a$ tanpa menyimpannya sehingga membuat operasi penjumlahan tidak lagi reversibel.</p>

  </details>

  <details>
  <summary><h3>D. Konstruksi <em>phase oracle</em> ($U_f|x\rangle = (-1)^{f(x)}|x\rangle$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan fungsi Boolean $f(x)$ ke tanda minus pada amplitudo solusi target.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi Boolean $f(x)$ ke tanda minus pada amplitudo solusi target.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konstruksi <em>phase oracle</em> ($U_f|x\rangle = (-1)^{f(x)}|x\rangle$)</em>.</li><li>Pendalaman materi mengenai teknik dasar penandaan fase.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa memasang kembali gerbang $X$ setelah $CCZ$ sehingga meninggalkan basis komputasi tergeser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menargetkan qubit ancilla dalam keadaan $|-\rangle$, sirkuit bit-flip oracle $|x\rangle|y\rangle \mapsto |x\rangle|y \oplus f(x)\rangle$ berubah menjadi phase oracle $(-1)^{f(x)}|x\rangle|-\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan ancilla di $|-\rangle = H X |0\rangle$; 2. Bangun sirkuit penguji kondisi $f(x)=1$; 3. Manfaatkan phase kickback untuk membalik fase solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rancang <em>phase oracle</em> untuk menandai keadaan $|101\rangle$ pada $3$ qubit memakai gerbang $CCZ$ dan gerbang $X$! <em>Kunci singkat:</em> Pasang $X$ pada qubit tengah ($q_1$) sebelum dan sesudah gerbang $CCZ$ ($X_1\,\mathrm{CCZ}\,X_1$), sehingga hanya $|101\rangle$ yang berubah menjadi $-|101\rangle$. <em>Latihan:</em> Gerbang tambahan apa yang diperlukan bila state targetnya adalah $|000\rangle$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik dasar penandaan fase tanpa mengulas seluruh algoritma Grover.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sirkuit penambah kuantum (Half-Adder & Full-Adder reversibel)</em> utuh, parameter di sini diteruskan ke <em>Transformasi Fourier Kuantum (QFT) sebagai sirkuit gerbang</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 5.1 (Quantum Fourier transform)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang kembali gerbang $X$ setelah $CCZ$ sehingga meninggalkan basis komputasi tergeser.</p>

  </details>

  <details>
  <summary><h3>E. Transformasi Fourier Kuantum (QFT) sebagai sirkuit gerbang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyusun struktur sirkuit QFT $n$-qubit memakai gerbang Hadamard, controlled-phase ($CR_k$), dan SWAP.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun struktur sirkuit QFT $n$-qubit memakai gerbang Hadamard, controlled-phase ($CR_k$), dan SWAP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Transformasi Fourier Kuantum (QFT) sebagai sirkuit gerbang</em>.</li><li>Pendalaman materi mengenai konstruksi sirkuit QFT eksak.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan gerbang SWAP di akhir sirkuit sehingga urutan bit frekuensi keluar terbalik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QFT $n$-qubit membutuhkan $n$ gerbang $H$, $\frac{n(n-1)}{2}$ gerbang rotasi terkontrol $CR_k$ ($\phi = 2\pi/2^k$), dan $\lfloor n/2 \rfloor$ gerbang SWAP di akhir untuk membalik urutan bit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan $H$ pada qubit pertama diikuti $CR_2, \dots, CR_n$; 2. Lanjutkan secara bertahap untuk tiap qubit berikutnya; 3. Tukar urutan bit keluaran memakai SWAP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah gerbang Hadamard, jumlah gerbang $CR_k$, dan jumlah gerbang SWAP untuk sirkuit QFT eksak pada $n = 8$ qubit! <em>Kunci singkat:</em> $H = 8$; $CR_k = 8(7)/2 = 28$; $\mathrm{SWAP} = 4$ (total $40$ gerbang logis, jauh lebih kecil dari FFT klasik $O(n 2^n)$!). <em>Latihan:</em> Hitung jumlah $CR_k$ yang dibutuhkan QFT eksak untuk $n = 16$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konstruksi sirkuit QFT eksak tanpa membahas aproksimasi pemotongan sudut kecil AQFT.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Konstruksi <em>phase oracle</em> ($U_f|x\rangle = (-1)^{f(x)}|x\rangle$)</em> dan mendasari keputusan pada <em>Approximate QFT (AQFT) dan pemotongan sudut rotasi terkecil</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 5.1 (Quantum Fourier transform)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan gerbang SWAP di akhir sirkuit sehingga urutan bit frekuensi keluar terbalik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aproksimasi QFT dan Sirkuit Simulasi Dinamika Hamiltonian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Aproksimasi QFT dan Sirkuit Simulasi Dinamika Hamiltonian melalui rangkaian materi: Approximate QFT (AQFT) dan pemotongan sudut rotasi terkecil, Rumus produk Lie-Trotter orde pertama untuk simulasi $e^{-i(A+B)t}$, Rumus Suzuki-Trotter orde kedua (simetris) untuk akurasi tinggi, Sirkuit <em>ansatz</em> berparameter (PQC) untuk VQE dan QAOA, Sirkuit <em>parameter-shift rule</em> untuk menghitung gradien eksak.</p>

  <details>
  <summary><h3>A. Approximate QFT (AQFT) dan pemotongan sudut rotasi terkecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memangkas jumlah gerbang $CR_k$ pada QFT besar dengan mengabaikan rotasi fase di bawah ambang presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas jumlah gerbang $CR_k$ pada QFT besar dengan mengabaikan rotasi fase di bawah ambang presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Approximate QFT (AQFT) dan pemotongan sudut rotasi terkecil</em>.</li><li>Pendalaman materi mengenai pemangkasan sudut AQFT.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjalankan $CR_{20}$ di perangkat NISQ padahal galat gerbangnya ribuan kali lebih besar dari sudut rotasi itu sendiri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada QFT $n$-qubit, gerbang $CR_k$ berorde besar menerapkan sudut sangat kecil ($2\pi/2^k$); memotong pada $k_{max} = O(\log n)$ memangkas total gerbang dari $O(n^2)$ menjadi $O(n \log n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi sudut fase $\phi_k = 2\pi/2^k$; 2. Buang seluruh $CR_k$ dengan $k > k_{max}$; 3. Pastikan total akumulasi galat fase masih di bawah toleransi $\epsilon$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada QFT $n = 20$ qubit, berapa sudut rotasi terkecil $\phi_{20} = 2\pi / 2^{20}$ dalam radian? Bandingkan jumlah $CR_k$ eksak ($190$) jika dipotong pada $k_{max} = 5$! <em>Kunci singkat:</em> $\phi_{20} \approx 6{,}0 \times 10^{-6}\text{ rad}$ (jauh lebih kecil dari galat gerbang nyata!); pada $k_{max}=5$, hanya tersisa sekitar $70$ gerbang $CR_k$ (hemat $>63\%$). <em>Latihan:</em> Hitung jumlah $CR_k$ pada QFT eksak vs AQFT $k_{max}=4$ untuk $n=10$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemangkasan sudut AQFT tanpa mengulas QFT semi-klasik (Griffiths-Niu).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Transformasi Fourier Kuantum (QFT) sebagai sirkuit gerbang</em>, uraian ini membuka jalan menuju <em>Rumus produk Lie-Trotter orde pertama untuk simulasi $e^{-i(A+B)t}$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.7 &amp; Bab 5.1 (Trotter &amp; AQFT)</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan $CR_{20}$ di perangkat NISQ padahal galat gerbangnya ribuan kali lebih besar dari sudut rotasi itu sendiri.</p>

  </details>

  <details>
  <summary><h3>B. Rumus produk Lie-Trotter orde pertama untuk simulasi $e^{-i(A+B)t}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memecah evolusi Hamiltonian tak-komut menjadi langkah sirkuit pendek berurutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah evolusi Hamiltonian tak-komut menjadi langkah sirkuit pendek berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rumus produk Lie-Trotter orde pertama untuk simulasi $e^{-i(A+B)t}$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada Lie-Trotter orde pertama.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan $e^{-i(A+B)t} = e^{-iAt} e^{-iBt}$ langsung saat $A$ dan $B$ tidak saling komut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $[A, B] \ne 0$, berlaku $e^{-i(A+B)t} \approx (e^{-iAt/r} e^{-iBt/r})^r$ dengan galat total berskala $O(\|[A,B]\| t^2 / r)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah Hamiltonian menjadi suku-suku lokal $H = A + B$; 2. Pilih jumlah langkah Trotter $r$; 3. Implementasikan tiap eksponensial Pauli memakai tangga CNOT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah simulasi Trotter orde pertama memakai $r = 10$ langkah memberikan galat $\epsilon = 0{,}05$, berapa langkah $r$ yang diperlukan untuk menekan galat menjadi $\epsilon = 0{,}005$ ($10\times$ lebih akurat)? <em>Kunci singkat:</em> Karena galat $\propto 1/r$, diperlukan $r = 100$ langkah ($10\times$ lipat kedalaman sirkuit!). <em>Latihan:</em> Bagaimana dampak jumlah langkah terhadap total jumlah CNOT sirkuit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada Lie-Trotter orde pertama tanpa membahas qDRIFT acak.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Approximate QFT (AQFT) dan pemotongan sudut rotasi terkecil</em> dengan penerapan di <em>Rumus Suzuki-Trotter orde kedua (simetris) untuk akurasi tinggi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.7 &amp; Bab 5.1 (Trotter &amp; AQFT)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $e^{-i(A+B)t} = e^{-iAt} e^{-iBt}$ langsung saat $A$ dan $B$ tidak saling komut.</p>

  </details>

  <details>
  <summary><h3>C. Rumus Suzuki-Trotter orde kedua (simetris) untuk akurasi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu meningkatkan laju konvergensi simulasi tanpa menambah besar biaya langkah awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan laju konvergensi simulasi tanpa menambah besar biaya langkah awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rumus Suzuki-Trotter orde kedua (simetris) untuk akurasi tinggi</em>.</li><li>Pendalaman materi mengenai suzuki orde kedua.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan penggabungan dua setengah-langkah $A$ yang berbatasan sehingga membuang kedalaman gerbang ekstra.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus simetris $S_2(\Delta t) = e^{-iA\Delta t/2} e^{-iB\Delta t} e^{-iA\Delta t/2}$ membatalkan suku galat orde dua sehingga galat total turun menjadi $O(t^3 / r^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan setengah langkah $A$; 2. Terapkan satu langkah penuh $B$; 3. Tutup dengan setengah langkah $A$ (lapisan berurutan antar-step dapat dilebur).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika simulasi Suzuki-Trotter orde kedua memiliki galat $\propto 1/r^2$, berapa kali lipat jumlah langkah $r$ harus dinaikkan agar galat turun $100\times$ lebih kecil? <em>Kunci singkat:</em> Hanya $\sqrt{100} = 10\times$ lipat (dibanding $100\times$ pada orde pertama!). <em>Latihan:</em> Mengapa batas dua setengah-langkah $e^{-iA\Delta t/2}$ pada dua langkah berurutan bisa digabung menjadi satu $e^{-iA\Delta t}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas Suzuki orde kedua tanpa menurunkan ekspansi orde-$2k$ rekursif penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Rumus produk Lie-Trotter orde pertama untuk simulasi $e^{-i(A+B)t}$</em> agar siap dipakai pada analisis <em>Sirkuit <em>ansatz</em> berparameter (PQC) untuk VQE dan QAOA</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.7 &amp; Bab 5.1 (Trotter &amp; AQFT)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penggabungan dua setengah-langkah $A$ yang berbatasan sehingga membuang kedalaman gerbang ekstra.</p>

  </details>

  <details>
  <summary><h3>D. Sirkuit <em>ansatz</em> berparameter (PQC) untuk VQE dan QAOA</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyusun arsitektur sirkuit <em>hardware-efficient</em> yang terdiri atas lapisan rotasi dan entangler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun arsitektur sirkuit <em>hardware-efficient</em> yang terdiri atas lapisan rotasi dan entangler.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit <em>ansatz</em> berparameter (PQC) untuk VQE dan QAOA</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada struktur sirkuit ansatz.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuat sirkuit ansatz terlalu dalam pada qubit banyak sehingga gradien meluruh eksponensial (<em>barren plateau</em>).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit kuantum berparameter (PQC) menyusun blok berulang berupa rotasi satu-qubit ($R_y(\theta_i), R_z(\phi_i)$) dan lapisan CNOT/CZ sesuai konektivitas chip untuk dioptimasi klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jumlah lapisan $L$; 2. Hitung jumlah parameter latih; 3. Evaluasi ekspresivitas terhadap risiko <em>barren plateaus</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ansatz <em>hardware-efficient</em> memiliki $n = 8$ qubit dan $L = 4$ lapisan, dengan tiap lapisan berisi $2$ rotasi ($R_y, R_z$) per qubit dan $n-1$ CNOT linier. Hitung total parameter $\theta$ dan total gerbang CNOT! <em>Kunci singkat:</em> Parameter: $4 \times 8 \times 2 = 64$; total CNOT: $4 \times 7 = 28$. <em>Latihan:</em> Hitung jumlah parameter dan CNOT bila ukuran register naik menjadi $n = 12$ qubit dengan $L = 5$ lapisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada struktur sirkuit ansatz tanpa mengulas optimasi gradien <em>parameter-shift</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Rumus Suzuki-Trotter orde kedua (simetris) untuk akurasi tinggi</em> utuh, parameter di sini diteruskan ke <em>Sirkuit <em>parameter-shift rule</em> untuk menghitung gradien eksak</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.7 &amp; Bab 5.1 (Trotter &amp; AQFT)</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sirkuit ansatz terlalu dalam pada qubit banyak sehingga gradien meluruh eksponensial (<em>barren plateau</em>).</p>

  </details>

  <details>
  <summary><h3>E. Sirkuit <em>parameter-shift rule</em> untuk menghitung gradien eksak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung turunan fungsi biaya sirkuit kuantum langsung pada perangkat keras tanpa selisih hingga bising.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan fungsi biaya sirkuit kuantum langsung pada perangkat keras tanpa selisih hingga bising.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit <em>parameter-shift rule</em> untuk menghitung gradien eksak</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada parameter-shift generator Pauli.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan selisih hingga kecil $\delta = 10^{-5}$ yang langsung tenggelam di dalam derau shot pengukuran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gerbang berparameter generator Pauli $R_P(\theta)$, gradien eksak nilai ekspektasi diberikan oleh $\frac{\partial f}{\partial \theta} = \frac{1}{2}\left[f(\theta + \frac{\pi}{2}) - f(\theta - \frac{\pi}{2})\right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Geser parameter target sebesar $+\pi/2$ dan ukur $f_+$; 2. Geser sebesar $-\pi/2$ dan ukur $f_-$; 3. Hitung $(f_+ - f_-)/2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu fungsi ekspektasi $f(\theta) = \langle Z \rangle = \cos\theta$, hitung gradien menggunakan <em>parameter-shift</em> pada $\theta = \pi/3$ dan cocokkan dengan turunan analitik $-\sin(\pi/3)$! <em>Kunci singkat:</em> $\frac{1}{2}[\cos(\pi/3+\pi/2) - \cos(\pi/3-\pi/2)] = \frac{1}{2}[-\sin(\pi/3) - \sin(\pi/3)] = -\sin(\pi/3) \approx -0{,}866$ (eksak!). <em>Latihan:</em> Berapa total evaluasi sirkuit yang dibutuhkan untuk menghitung vektor gradien penuh dari $30$ parameter berbeda?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada parameter-shift generator Pauli tanpa membahas generalisasi nilai eigen majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sirkuit <em>ansatz</em> berparameter (PQC) untuk VQE dan QAOA</em> dan mendasari keputusan pada <em>Pengujian ekivalensi dua sirkuit (hingga fase global)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.7 &amp; Bab 5.1 (Trotter &amp; AQFT)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih hingga kecil $\delta = 10^{-5}$ yang langsung tenggelam di dalam derau shot pengukuran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Verifikasi, Equivalence Checking, dan Benchmarking Sirkuit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Verifikasi, Equivalence Checking, dan Benchmarking Sirkuit melalui rangkaian materi: Pengujian ekivalensi dua sirkuit (hingga fase global), Randomized Benchmarking (RB) untuk mengukur fidelitas gerbang, Pengukuran Quantum Volume (QV) untuk menilai kinerja holistik, Metrik CLOPS (Circuit Layer Operations Per Second), Pengujian <em>unit test</em> dan simulasi deterministik sirkuit kuantum.</p>

  <details>
  <summary><h3>A. Pengujian ekivalensi dua sirkuit (hingga fase global)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan dua sirkuit sebelum dan sesudah optimasi mewakili operator uniter yang sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan dua sirkuit sebelum dan sesudah optimasi mewakili operator uniter yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengujian ekivalensi dua sirkuit (hingga fase global)</em>.</li><li>Pendalaman materi mengenai pengecekan ekivalensi uniter skala kecil.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan perbandingan elemen-per-elemen <code>U1 == U2</code> yang gagal mengenali ekivalensi akibat beda fase global.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua sirkuit $U_1$ dan $U_2$ bersifat ekivalen secara fisis jika $U_2^\dagger U_1 = e^{i\gamma} I$, atau secara komputasi dapat diuji lewat $|\mathrm{Tr}(U_2^\dagger U_1)| / d = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk $W = U_2^\dagger U_1$; 2. Hitung $|\mathrm{Tr}(W)|/2^n$; 3. Jika bernilai $1$ (dalam batas toleransi numerik $10^{-10}$), keduanya ekivalen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua gerbang satu-qubit ($d=2$), $U_1 = X$ dan $U_2 = R_x(\pi) = -iX$. Hitung $|\mathrm{Tr}(U_2^\dagger U_1)| / 2$! <em>Kunci singkat:</em> $U_2^\dagger U_1 = i X^2 = iI$; $|\mathrm{Tr}(iI)|/2 = |2i|/2 = 1{,}00$ (ekivalen!). <em>Latihan:</em> Hitung metrik yang sama untuk $U_1 = X$ dan $U_2 = Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengecekan ekivalensi uniter skala kecil tanpa mengulas diagram keputusan QMDD.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Sirkuit <em>parameter-shift rule</em> untuk menghitung gradien eksak</em>, uraian ini membuka jalan menuju <em>Randomized Benchmarking (RB) untuk mengukur fidelitas gerbang</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan elemen-per-elemen <code>U1 == U2</code> yang gagal mengenali ekivalensi akibat beda fase global.</p>

  </details>

  <details>
  <summary><h3>B. Randomized Benchmarking (RB) untuk mengukur fidelitas gerbang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengisolasi galat rata-rata gerbang Clifford dari galat persiapan dan pembacaan (SPAM).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi galat rata-rata gerbang Clifford dari galat persiapan dan pembacaan (SPAM).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Randomized Benchmarking (RB) untuk mengukur fidelitas gerbang</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada RB standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan nilai intercept $A + B$ sebagai ukuran galat gerbang alih-alih parameter laju peluruhan $p$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada RB, rangkaian acak berisi $m$ gerbang Clifford diikuti inversnya menghasilkan peluang kembali ke $|0\rangle$ sebesar $P(m) = A p^m + B$, dengan parameter peluruhan $p$ menentukan galat rata-rata per gerbang $r = \frac{d-1}{d}(1 - p)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan sirkuit Clifford acak pada berbagai panjang $m$; 2. Fit eksponensial $A p^m + B$; 3. Hitung $r$ dan fidelitas gerbang $F = 1 - r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen RB pada satu qubit ($d=2$) menghasilkan parameter peluruhan $p = 0{,}998$. Hitung galat rata-rata $r$ dan fidelitas rata-rata gerbang Clifford $F$! <em>Kunci singkat:</em> $r = \frac{1}{2}(1 - 0{,}998) = 0{,}001$ ($0{,}1\%$); fidelitas $F = 99{,}9\%$. <em>Latihan:</em> Hitung $r$ dan $F$ untuk RB dua qubit ($d = 4$) apabila $p = 0{,}980$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada RB standar tanpa membahas <em>interleaved RB</em> atau <em>cycle benchmarking</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengujian ekivalensi dua sirkuit (hingga fase global)</em> dengan penerapan di <em>Pengukuran Quantum Volume (QV) untuk menilai kinerja holistik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai intercept $A + B$ sebagai ukuran galat gerbang alih-alih parameter laju peluruhan $p$.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran Quantum Volume (QV) untuk menilai kinerja holistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami metrik tunggal yang menggabungkan jumlah qubit, kedalaman, konektivitas, dan fidelitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami metrik tunggal yang menggabungkan jumlah qubit, kedalaman, konektivitas, dan fidelitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran Quantum Volume (QV) untuk menilai kinerja holistik</em>.</li><li>Pendalaman materi mengenai definisi Quantum Volume.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira cip dengan $100$ qubit otomatis memiliki $QV = 2^{100}$ (biasanya dibatasi oleh galat gerbang $2$-qubit pada $m$ jauh lebih kecil).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quantum Volume $QV = 2^m$ menyatakan bahwa komputer kuantum mampu menjalankan sirkuit acak persegi $m \times m$ (<em>heavy output</em>) dengan peluang sukses melampaui ambang $2/3 \approx 66{,}7\%$ secara signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan sirkuit acak selebar $m$ dan berkedalaman $m$ blok $SU(4)$; 2. Hitung probabilitas <em>heavy outputs</em> teramati; 3. Naikkan $m$ hingga gagal melampaui ambang $2/3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah perangkat berhasil lulus uji <em>heavy output</em> untuk sirkuit persegi maksimum $m = 6$ (tetapi gagal pada $m = 7$), berapa nilai Quantum Volume-nya? <em>Kunci singkat:</em> $QV = 2^6 = 64$. <em>Latihan:</em> Berapa nilai $m$ yang dibutuhkan sebuah prosesor untuk mencapai $QV = 1.024$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan definisi Quantum Volume tanpa mengulas benchmark <em>CLOPS</em> atau <em>algorithmic qubits</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Randomized Benchmarking (RB) untuk mengukur fidelitas gerbang</em> agar siap dipakai pada analisis <em>Metrik CLOPS (Circuit Layer Operations Per Second)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cip dengan $100$ qubit otomatis memiliki $QV = 2^{100}$ (biasanya dibatasi oleh galat gerbang $2$-qubit pada $m$ jauh lebih kecil).</p>

  </details>

  <details>
  <summary><h3>D. Metrik CLOPS (Circuit Layer Operations Per Second)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengukur kecepatan eksekusi sirkuit nyata termasuk overhead perangkat lunak dan komunikasi klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kecepatan eksekusi sirkuit nyata termasuk overhead perangkat lunak dan komunikasi klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Metrik CLOPS (Circuit Layer Operations Per Second)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan metrik kecepatan throughput.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung kecepatan prosesor hanya dari durasi gerbang CNOT tanpa memasukkan waktu reset, pembacaan, dan kompilasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CLOPS mengukur laju lapisan sirkuit yang diselesaikan per detik ketika menjalankan beban kerja berulang (<em>variational loop</em>), mencerminkan latensi kontrol elektronik dan reset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total lapisan sirkuit yang selesai dalam banyak iterasi; 2. Bagi dengan waktu dinding (<em>wall-clock time</em>) total; 3. Evaluasi hambatan pada latensi klasik-kuantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu pekerjaan menjalankan $100$ sirkuit berurutan, masing-masing memiliki $20$ lapisan dan $1.000$ shot, lalu selesai total dalam waktu $10$ detik, berapa nilai CLOPS teramati? <em>Kunci singkat:</em> $(100 \times 20 \times 1.000) / 10 = 200.000$ CLOPS. <em>Latihan:</em> Faktor apa saja yang membuat CLOPS jauh lebih rendah dari kebalikan durasi gerbang ($1/t_g$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan metrik kecepatan throughput tanpa membahas arsitektur kontrol kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran Quantum Volume (QV) untuk menilai kinerja holistik</em> utuh, parameter di sini diteruskan ke <em>Pengujian <em>unit test</em> dan simulasi deterministik sirkuit kuantum</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kecepatan prosesor hanya dari durasi gerbang CNOT tanpa memasukkan waktu reset, pembacaan, dan kompilasi.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian <em>unit test</em> dan simulasi deterministik sirkuit kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merancang prosedur validasi otomatis bagi setiap modul sub-sirkuit sebelum dijalankan di perangkat keras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang prosedur validasi otomatis bagi setiap modul sub-sirkuit sebelum dijalankan di perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengujian <em>unit test</em> dan simulasi deterministik sirkuit kuantum</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada metodologi pengujian sirkuit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa hanya memverifikasi sirkuit pada input klasik $|00\dots 0\rangle$ tanpa menguji input superposisi sensitif fase.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian sirkuit kuantum mencakup uji nilai kebenaran pada basis komputasi, uji superposisi dan fase relatif, uji pelestarian norma, serta uji uncomputation ancilla kembali ke $|0\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kasus ekstrem ($|0\rangle^{\otimes n}$, $|1\rangle^{\otimes n}$, $|+\rangle^{\otimes n}$); 2. Cek bahwa seluruh ancilla kembali bernilai $0$ dengan peluang $1$; 3. Bandingkan distribusi terhadap simulator ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji sirkuit $3$-qubit dengan $1$ ancilla, setelah menjalankan <em>compute + copy + uncompute</em>, probabilitas ancilla diukur $|0\rangle$ pada simulator ideal wajib bernilai $1{,}00$. Jika ditemukan $P_{anc}(0) = 0{,}75$, apa artinya? <em>Kunci singkat:</em> Ada bug serius dalam tahap <em>uncomputation</em> sehingga ancilla masih terbelit dengan register data. <em>Latihan:</em> Mengapa menguji sirkuit hanya di basis $|0\rangle/|1\rangle$ gagal mendeteksi galat fase seperti $Z$ terlewat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada metodologi pengujian sirkuit tanpa menyertakan kode kerangka <code>pytest</code>.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Metrik CLOPS (Circuit Layer Operations Per Second)</em> dan mendasari keputusan pada <em>Pengukuran tengah-sirkuit (MCM) dan feed-forward klasik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi sirkuit pada input klasik $|00\dots 0\rangle$ tanpa menguji input superposisi sensitif fase.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengukuran Tengah-Sirkuit (Mid-Circuit Measurement) & Sirkuit Dinamis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran Tengah-Sirkuit (Mid-Circuit Measurement) & Sirkuit Dinamis melalui rangkaian materi: Pengukuran tengah-sirkuit (MCM) dan feed-forward klasik, Memangkas jumlah qubit dengan <em>qubit reuse</em> dan reset aktif, Sirkuit <em>repeat-until-success</em> (RUS) untuk sintesis gerbang hemat $T$, Ekstraksi sindrom kuantum menggunakan sirkuit ancilla, Batas kecepatan logika klasik dan sinkronisasi waktu.</p>

  <details>
  <summary><h3>A. Pengukuran tengah-sirkuit (MCM) dan feed-forward klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mekanisme mengendalikan gerbang masa depan berdasarkan hasil pengukuran di tengah sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mekanisme mengendalikan gerbang masa depan berdasarkan hasil pengukuran di tengah sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran tengah-sirkuit (MCM) dan feed-forward klasik</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip sirkuit dinamis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh pengukuran kuantum harus berada di akhir sirkuit (<em>principle of deferred measurement</em> memang bisa menunda, namun memakan banyak qubit).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit dinamis menggabungkan eksekusi gerbang kuantum, pengukuran tengah-sirkuit, logika percabangan klasik waktu-nyata (<code>if/else</code>), dan koreksi gerbang lanjutan dalam satu waktu koherensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur subset qubit secara cepat; 2. Kirim bit hasil ke prosesor klasik lokal (FPGA); 3. Terapkan gerbang bersyarat sebelum qubit data mengalami dekoherensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit dinamis memiliki waktu pengukuran + latensi <em>feed-forward</em> klasik sebesar $t_{ff} = 1{,}0\,\mu\text{s}$ pada qubit ber-$T_2 = 100\,\mu\text{s}$. Berapa persen penurunan koherensi eksponensial ($1 - e^{-t_{ff}/T_2}$) pada qubit data yang menunggu? <em>Kunci singkat:</em> $1 - e^{-0{,}01} \approx 0{,}995\%$ ($\approx 1\%$ peluruhan). <em>Latihan:</em> Berapa persen peluruhan bila latensi <em>feed-forward</em> membengkak menjadi $10\,\mu\text{s}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip sirkuit dinamis tanpa membahas implementasi bahasa OpenQASM 3.0.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengujian <em>unit test</em> dan simulasi deterministik sirkuit kuantum</em>, uraian ini membuka jalan menuju <em>Memangkas jumlah qubit dengan <em>qubit reuse</em> dan reset aktif</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 (Principle of deferred measurement)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh pengukuran kuantum harus berada di akhir sirkuit (<em>principle of deferred measurement</em> memang bisa menunda, namun memakan banyak qubit).</p>

  </details>

  <details>
  <summary><h3>B. Memangkas jumlah qubit dengan <em>qubit reuse</em> dan reset aktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggunakan kembali qubit yang sudah selesai diukur agar sirkuit lebar muat pada chip kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan kembali qubit yang sudah selesai diukur agar sirkuit lebar muat pada chip kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Memangkas jumlah qubit dengan <em>qubit reuse</em> dan reset aktif</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan konsep <em>qubit reuse</em>.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan kembali qubit yang belum selesai di-<em>reset</em> atau masih terbelit dengan bagian sirkuit lain.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sirkuit yang memiliki sub-sirkuit sekuensial (mis. QFT semi-klasik atau syndrome extraction), qubit yang telah diukur dapat di-reset aktif ke $|0\rangle$ lalu dipakai kembali sebagai qubit baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi qubit yang tidak lagi dipakai setelah pengukuran; 2. Terapkan <em>active reset</em>; 3. Petakan kembali qubit tersebut untuk tahap berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah algoritma memerlukan $n = 20$ qubit dengan prinsip pengukuran tertunda, namun memakai pengukuran tengah-sirkuit dan <em>qubit reuse</em> (seperti QFT semi-klasik) dapat dijalankan hanya pada $2$ qubit bergantian. Berapa persen penghematan lebar sirkuit (<em>width</em>)? <em>Kunci singkat:</em> $(20 - 2)/20 = 90\%$ penghematan qubit! <em>Latihan:</em> Apa kompromi waktu/koherensi dari penghematan qubit tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep <em>qubit reuse</em> tanpa mengulas penjadwalan kompilasi DAG penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran tengah-sirkuit (MCM) dan feed-forward klasik</em> dengan penerapan di <em>Sirkuit <em>repeat-until-success</em> (RUS) untuk sintesis gerbang hemat $T$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 (Principle of deferred measurement)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali qubit yang belum selesai di-<em>reset</em> atau masih terbelit dengan bagian sirkuit lain.</p>

  </details>

  <details>
  <summary><h3>C. Sirkuit <em>repeat-until-success</em> (RUS) untuk sintesis gerbang hemat $T$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami protokol probabilistik berulang untuk menghemat jumlah gerbang $T$ dalam sintesis rotasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami protokol probabilistik berulang untuk menghemat jumlah gerbang $T$ dalam sintesis rotasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit <em>repeat-until-success</em> (RUS) untuk sintesis gerbang hemat $T$</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan pola sirkuit RUS.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sirkuit RUS selalu memiliki waktu selesai deterministik tetap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit RUS menguji sebuah ancilla; bila terukur $|0\rangle$ maka rotasi target berhasil sempurna, bila $|1\rangle$ keadaan dikembalikan dan putaran diulang hingga sukses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan ancilla dan terapkan blok Clifford+T; 2. Ukur ancilla di tengah sirkuit; 3. Ulangi hingga mendapat hasil sukses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu percobaan sirkuit RUS memiliki peluang sukses $p = 0{,}5$ ($50\%$) per putaran, berapa rata-rata jumlah pengulangan yang diharapkan ($1/p$) dan peluang berhasil dalam maksimal $4$ putaran? <em>Kunci singkat:</em> Rata-rata $2$ putaran; peluang sukses dalam $\le 4$ putaran $= 1 - 0{,}5^4 = 0{,}9375$ ($93{,}75\%$). <em>Latihan:</em> Berapa peluang sukses dalam $\le 5$ putaran jika $p = 0{,}6$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan pola sirkuit RUS tanpa menurunkan sintesis rotasi Paetznick-Svore.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Memangkas jumlah qubit dengan <em>qubit reuse</em> dan reset aktif</em> agar siap dipakai pada analisis <em>Ekstraksi sindrom kuantum menggunakan sirkuit ancilla</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 (Principle of deferred measurement)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sirkuit RUS selalu memiliki waktu selesai deterministik tetap.</p>

  </details>

  <details>
  <summary><h3>D. Ekstraksi sindrom kuantum menggunakan sirkuit ancilla</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merakit sirkuit pengukur paritas stabilizer (mis. $Z_1 Z_2$ atau $X_1 X_2$) tanpa merusak data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit sirkuit pengukur paritas stabilizer (mis. $Z_1 Z_2$ atau $X_1 X_2$) tanpa merusak data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ekstraksi sindrom kuantum menggunakan sirkuit ancilla</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada blok sirkuit ekstraksi sindrom dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira galat pada ancilla sendiri tidak bisa merambat ke dua qubit data (<em>hook error</em>).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran sindrom $Z_1 Z_2$ dicapai dengan dua CNOT dari qubit data $1$ dan $2$ menuju ancilla $|0\rangle$ diikuti pengukuran ancilla; nilai ukur $0$ berarti paritas $+1$ (genap) dan $1$ berarti $-1$ (ganjil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inisialisasi ancilla ke $|0\rangle$; 2. Hubungkan qubit data dengan ancilla melalui CNOT (atau CZ/$H$ untuk $X$); 3. Ukur ancilla dan reset untuk siklus berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu <em>surface code</em> jarak $d = 5$ yang membutuhkan $25$ qubit data dan $24$ qubit ancilla stabilizer, berapa total pengukuran tengah-sirkuit yang dilakukan dalam $10$ siklus koreksi galat? <em>Kunci singkat:</em> $24 \times 10 = 240$ pengukuran tengah-sirkuit. <em>Latihan:</em> Berapa jumlah CNOT total per siklus bila setiap stabilizer berinteraksi rata-rata dengan $3{,}6$ qubit data?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada blok sirkuit ekstraksi sindrom dasar tanpa mengulas dekoder MWPM.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sirkuit <em>repeat-until-success</em> (RUS) untuk sintesis gerbang hemat $T$</em> utuh, parameter di sini diteruskan ke <em>Batas kecepatan logika klasik dan sinkronisasi waktu</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 (Principle of deferred measurement)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat pada ancilla sendiri tidak bisa merambat ke dua qubit data (<em>hook error</em>).</p>

  </details>

  <details>
  <summary><h3>E. Batas kecepatan logika klasik dan sinkronisasi waktu</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai dampak latensi umpan balik terhadap akurasi koreksi galat waktu-nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dampak latensi umpan balik terhadap akurasi koreksi galat waktu-nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Batas kecepatan logika klasik dan sinkronisasi waktu</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan anggaran waktu siklus tingkat sistem.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang dekoder klasik lambat (ms) untuk perangkat superkonduktor berkoherensi $\mu\text{s}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sirkuit koreksi galat, seluruh siklus (pengukuran + decode + reset + koreksi) harus selesai lebih cepat dari waktu koherensi efektif agar galat tidak menumpuk melampaui ambang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan waktu gerbang, waktu pembacaan, dan waktu dekoder; 2. Bandingkan total durasi siklus terhadap $T_2$; 3. Evaluasi kebutuhan akselerasi FPGA/ASIC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu siklus surface code pada prosesor superkonduktor memiliki waktu gerbang $200\text{ ns}$, pembacaan $500\text{ ns}$, reset $200\text{ ns}$, dan latensi dekoder klasik $200\text{ ns}$. Hitung total durasi $1$ siklus dan berapa siklus yang muat dalam $T_2 = 110\,\mu\text{s}$! <em>Kunci singkat:</em> Total $1$ siklus $= 1{,}1\,\mu\text{s}$; dapat memuat $110 / 1{,}1 = 100$ siklus dalam $1 T_2$. <em>Latihan:</em> Bila waktu pembacaan dipangkas menjadi $200\text{ ns}$, berapa siklus yang muat dalam $110\,\mu\text{s}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan anggaran waktu siklus tingkat sistem tanpa membahas desain chip cryocmos.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Ekstraksi sindrom kuantum menggunakan sirkuit ancilla</em> dan mendasari keputusan pada <em>Prinsip dasar One-Way Quantum Computer (Raussendorf-Briegel)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 (Principle of deferred measurement)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang dekoder klasik lambat (ms) untuk perangkat superkonduktor berkoherensi $\mu\text{s}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sirkuit Kuantum Berbasis Pengukuran (MBQC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sirkuit Kuantum Berbasis Pengukuran (MBQC) melalui rangkaian materi: Prinsip dasar One-Way Quantum Computer (Raussendorf-Briegel), Teleportasi satu qubit dan rotasi $R_z(\alpha)$ dalam MBQC, Realisasi gerbang CNOT dalam pola klaster 2D (15-qubit), Perbandingan model sirkuit vs MBQC, Pengenalan singkat <em>blind quantum computing</em> (BQC) berbasis MBQC.</p>

  <details>
  <summary><h3>A. Prinsip dasar One-Way Quantum Computer (Raussendorf-Briegel)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana komputasi kuantum universal dijalankan hanya lewat pengukuran adaptif pada keadaan klaster.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana komputasi kuantum universal dijalankan hanya lewat pengukuran adaptif pada keadaan klaster.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip dasar One-Way Quantum Computer (Raussendorf-Briegel)</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan paradigma MBQC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pengukuran non-adaptif (tanpa koreksi sudut berdasarkan hasil ukur sebelumnya) sudah cukup untuk komputasi deterministik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam MBQC, seluruh keterbelitan disiapkan di awal dalam bentuk <em>cluster state</em> (keadaan graf), lalu komputasi maju secara satu arah melalui urutan pengukuran satu-qubit dengan basis adaptif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan keadaan graf awal $|G\rangle$; 2. Ukur qubit satu per satu di basis ekuator $\cos\alpha\,X + \sin\alpha\,Y$; 3. Sesuaikan sudut basis berikutnya berdasarkan hasil ukur sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu rantai $1$D berisi $5$ qubit keadaan klaster, berapa jumlah gerbang CZ awal yang diperlukan untuk merakit seluruh keterbelitan sebelum pengukuran dimulai? <em>Kunci singkat:</em> $5 - 1 = 4$ gerbang CZ. <em>Latihan:</em> Berapa gerbang CZ yang diperlukan untuk merakit kisi klaster 2D berukuran $3 \times 3$ ($9$ qubit)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan paradigma MBQC tanpa membuktikan universalitas penuh kisi 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Batas kecepatan logika klasik dan sinkronisasi waktu</em>, uraian ini membuka jalan menuju <em>Teleportasi satu qubit dan rotasi $R_z(\alpha)$ dalam MBQC</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengukuran non-adaptif (tanpa koreksi sudut berdasarkan hasil ukur sebelumnya) sudah cukup untuk komputasi deterministik.</p>

  </details>

  <details>
  <summary><h3>B. Teleportasi satu qubit dan rotasi $R_z(\alpha)$ dalam MBQC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melacak bagaimana satu pengukuran sudut $-\alpha$ di rantai klaster melaksanakan gerbang $H R_z(\alpha)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak bagaimana satu pengukuran sudut $-\alpha$ di rantai klaster melaksanakan gerbang $H R_z(\alpha)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teleportasi satu qubit dan rotasi $R_z(\alpha)$ dalam MBQC</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kawat 1D satu-qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan operator <em>byproduct</em> Pauli $X^s$ dan $Z^s$ yang membuat hasil tampak acak $50/50$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur qubit pertama dari pasangan $(|+\rangle \otimes |+\rangle)$ terhubung CZ dalam basis $\{|0\rangle \pm e^{i\alpha}|1\rangle\}$ memindahkan keadaan ke qubit kedua dalam bentuk $X^s H R_z(\alpha)|\psi\rangle$, dengan $s \in \{0,1\}$ adalah hasil ukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan input $|\psi\rangle$ terhubung CZ ke $|+\rangle$; 2. Ukur qubit input di basis sudut $\alpha$; 3. Catat koreksi Pauli <em>byproduct</em> $X^s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah rantai $1$D menjalankan $4$ langkah pengukuran berturut-turut untuk menerapkan rotasi Euler ZYZ, berapa total qubit yang diperlukan pada rantai tersebut (termasuk qubit keluaran terakhir)? <em>Kunci singkat:</em> $4 + 1 = 5$ qubit (satu untuk tiap pengukuran plus satu qubit penyimpan hasil akhir). <em>Latihan:</em> Apa yang harus dilakukan pada hasil akhir bila nilai byproduct $s$ bernilai $1$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kawat 1D satu-qubit tanpa membahas simpul CNOT dua-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip dasar One-Way Quantum Computer (Raussendorf-Briegel)</em> dengan penerapan di <em>Realisasi gerbang CNOT dalam pola klaster 2D (15-qubit)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan operator <em>byproduct</em> Pauli $X^s$ dan $Z^s$ yang membuat hasil tampak acak $50/50$.</p>

  </details>

  <details>
  <summary><h3>C. Realisasi gerbang CNOT dalam pola klaster 2D (15-qubit)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali struktur pola graf standar yang mengimplementasikan satu CNOT dalam MBQC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali struktur pola graf standar yang mengimplementasikan satu CNOT dalam MBQC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Realisasi gerbang CNOT dalam pola klaster 2D (15-qubit)</em>.</li><li>Pendalaman materi mengenai pola CNOT 2D.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira setiap gerbang CNOT hanya mengonsumsi $2$ qubit tambahan di MBQC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang CNOT dua-qubit dalam model Raussendorf-Briegel 2D standar dapat disusun pada blok klaster $15$ qubit dengan pengukuran teratur di basis $X$ dan $Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan kabel kontrol dan target di dua baris terpisah; 2. Hubungkan lewat jembatan vertikal qubit; 3. Jalankan pengukuran simultan untuk seluruh qubit non-keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu gerbang CNOT diwujudkan memakai blok $15$ qubit klaster, berapa qubit klaster minimum (secara kasar tanpa tumpang tindih optimasi) untuk blok $4$ gerbang CNOT berurutan? <em>Kunci singkat:</em> Sekitar $4 \times 15 = 60$ qubit (dapat diperkecil dengan penggabungan batas). <em>Latihan:</em> Mengapa MBQC sangat cocok untuk arsitektur komputer kuantum fotonik terpadu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pola CNOT 2D tanpa membahas arsitektur <em>Fusion-Based Quantum Computing</em> (FBQC).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Teleportasi satu qubit dan rotasi $R_z(\alpha)$ dalam MBQC</em> agar siap dipakai pada analisis <em>Perbandingan model sirkuit vs MBQC</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap gerbang CNOT hanya mengonsumsi $2$ qubit tambahan di MBQC.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan model sirkuit vs MBQC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan kebutuhan perangkat keras, kedalaman paralel, dan ketahanan galat kedua model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kebutuhan perangkat keras, kedalaman paralel, dan ketahanan galat kedua model.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan model sirkuit vs MBQC</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan perbandingan struktural.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap MBQC memiliki kekuatan kompleksitas teoritis lebih tinggi dari model sirkuit (keduanya tepat setara BQP!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model sirkuit mempertahankan qubit hidup sepanjang eksekusi dan memakai gerbang entangling dinamis; MBQC memindahkan seluruh keterbelitan ke persiapan awal sehingga sangat paralel dan ramah foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jumlah qubit fisik vs waktu hidup yang dibutuhkan; 2. Evaluasi kedalaman komputasi adaptif; 3. Pilih model sesuai platform (superkonduktor vs fotonik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah perangkat fotonik hanya bisa menghasilkan keadaan klaster berumur singkat tetapi memiliki detektor cepat, model mana yang lebih unggul? <em>Kunci singkat:</em> MBQC (karena foton hanya perlu diukur sekali tanpa memori panjang!). <em>Latihan:</em> Sebutkan satu keunggulan utama model sirkuit pada chip ion terperangkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan perbandingan struktural tanpa mengulas model komputasi adiabatik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Realisasi gerbang CNOT dalam pola klaster 2D (15-qubit)</em> utuh, parameter di sini diteruskan ke <em>Pengenalan singkat <em>blind quantum computing</em> (BQC) berbasis MBQC</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap MBQC memiliki kekuatan kompleksitas teoritis lebih tinggi dari model sirkuit (keduanya tepat setara BQP!).</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan singkat <em>blind quantum computing</em> (BQC) berbasis MBQC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana server kuantum dapat menjalankan sirkuit klien tanpa mengetahui data maupun algoritmanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana server kuantum dapat menjalankan sirkuit klien tanpa mengetahui data maupun algoritmanya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengenalan singkat <em>blind quantum computing</em> (BQC) berbasis MBQC</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan prinsip privasi BQC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira klien tetap harus memiliki komputer kuantum besar untuk menggunakan BQC (cukup sumber foton tunggal lemah!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam protokol Broadbent-Fitzsimons-Kashefi (BFK), klien mengirim qubit satu per satu dengan rotasi rahasia acak $\theta_i$; server hanya merakit klaster dan mengukur sesuai sudut tersamarkan $\delta_i$ dari klien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klien menyiapkan qubit dengan sudut rahasia acak $\theta_i$; 2. Server menghubungkan seluruh qubit menjadi <em>brickwork state</em>; 3. Klien menghitung sudut ukur terenkripsi $\delta_i = \phi_i' + \theta_i + r_i\pi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu qubit BQC dengan sudut target $\phi' = \pi/4$, sudut rahasia klien $\theta = \pi/2$, dan bit penyamar acak $r = 1$, hitung sudut pengukuran $\delta = \phi' + \theta + r\pi$ (modulo $2\pi$) yang dikirim ke server! <em>Kunci singkat:</em> $\delta = \pi/4 + \pi/2 + \pi = 7\pi/4\text{ rad}$ ($315^\circ$). <em>Latihan:</em> Hitung $\delta$ apabila $r = 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan prinsip privasi BQC tanpa membahas pembuktian kriptografi keamanan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan model sirkuit vs MBQC</em> dan mendasari keputusan pada <em>Zero-Noise Extrapolation (ZNE) melalui penskalaan gerbang</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira klien tetap harus memiliki komputer kuantum besar untuk menggunakan BQC (cukup sumber foton tunggal lemah!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mitigasi Galat di Tingkat Sirkuit (Error Mitigation)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mitigasi Galat di Tingkat Sirkuit (Error Mitigation) melalui rangkaian materi: Zero-Noise Extrapolation (ZNE) melalui penskalaan gerbang, Pauli Twirling untuk mengubah derau koheren menjadi stokastik, Probabilistic Error Cancellation (PEC) dan biaya sampling, Post-selection berbasis simetri (Symmetry Verification), Batas fundamental mitigasi galat versus koreksi galat (QEC).</p>

  <details>
  <summary><h3>A. Zero-Noise Extrapolation (ZNE) melalui penskalaan gerbang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengekstrapolasi nilai ekspektasi ke batas derau nol dengan sengaja memperbesar derau sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrapolasi nilai ekspektasi ke batas derau nol dengan sengaja memperbesar derau sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Zero-Noise Extrapolation (ZNE) melalui penskalaan gerbang</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada ZNE penskalaan digital.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan ekstrapolasi linier pada sirkuit sangat berisik tempat peluruhan sudah eksponensial jauh dari rezim linier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ZNE melipat sirkuit ($U \to U U^\dagger U$) untuk menaikkan faktor skala derau ($c = 1, 3, 5$), mengukur nilai ekspektasi $E(c)$, lalu mengekstrapolasi ke $c = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk versi terlipat global/lokal berfaktor $c = 1, 3, 5$; 2. Ukur ekspektasi di tiap skala; 3. Lakukan regresi linear atau eksponensial menuju $c = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran sirkuit asli ($c=1$) menghasilkan $\langle Z \rangle = 0{,}80$, dan setelah dilipat tiga kali ($c=3$) menghasilkan $\langle Z \rangle = 0{,}60$. Hitung estimasi nilai bebas derau ($c=0$) memakai ekstrapolasi linier! <em>Kunci singkat:</em> Kemiringan $= (0{,}60 - 0{,}80)/2 = -0{,}10$, sehingga $E(0) = 0{,}80 + 0{,}10 = 0{,}90$. <em>Latihan:</em> Berapa estimasi $E(0)$ jika $E(1) = 0{,}75$ dan $E(3) = 0{,}55$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada ZNE penskalaan digital tanpa membahas peregangan durasi pulsa analog.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengenalan singkat <em>blind quantum computing</em> (BQC) berbasis MBQC</em>, uraian ini membuka jalan menuju <em>Pauli Twirling untuk mengubah derau koheren menjadi stokastik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ekstrapolasi linier pada sirkuit sangat berisik tempat peluruhan sudah eksponensial jauh dari rezim linier.</p>

  </details>

  <details>
  <summary><h3>B. Pauli Twirling untuk mengubah derau koheren menjadi stokastik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengacak kesalahan arah tetap menggunakan pasangan gerbang Pauli sebelum dan sesudah CNOT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengacak kesalahan arah tetap menggunakan pasangan gerbang Pauli sebelum dan sesudah CNOT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pauli Twirling untuk mengubah derau koheren menjadi stokastik</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip twirling satu CNOT.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjalankan hanya satu konfigurasi acak tanpa merata-ratakan hasil atas banyak sampel sirkuit twirled.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyisipkan gerbang Pauli acak $(P_1 \otimes P_2)$ sebelum CNOT dan koreksi pasangannya $(Q_1 \otimes Q_2)$ sesudahnya sehingga efek ideal tetap CNOT, galat koheren tak terarah berubah menjadi kanal Pauli diagonal yang lebih mudah dimitigasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu dari $16$ pasangan Pauli acak di depan CNOT; 2. Hitung pasangan pengembali di belakang CNOT agar $Q \cdot \mathrm{CNOT} \cdot P = \mathrm{CNOT}$; 3. Rata-ratakan hasil atas banyak sirkuit teracak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu pasangan Pauli $P = X \otimes I$ dipasang sebelum gerbang $\mathrm{CNOT}_{1\to 2}$, pasangan pengembali apa yang wajib dipasang sesudahnya agar tetap ekuivalen dengan $\mathrm{CNOT}_{1\to 2}$? <em>Kunci singkat:</em> Karena $\mathrm{CNOT}(X \otimes I)\mathrm{CNOT} = X \otimes X$, maka pengembalinya adalah $Q = X \otimes X$! <em>Latihan:</em> Tentukan pasangan pengembali $Q$ jika $P = I \otimes Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip twirling satu CNOT tanpa membahas <em>randomized compiling</em> sirkuit dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Zero-Noise Extrapolation (ZNE) melalui penskalaan gerbang</em> dengan penerapan di <em>Probabilistic Error Cancellation (PEC) dan biaya sampling</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya satu konfigurasi acak tanpa merata-ratakan hasil atas banyak sampel sirkuit twirled.</p>

  </details>

  <details>
  <summary><h3>C. Probabilistic Error Cancellation (PEC) dan biaya sampling</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami metode inversi derau tak-bias dengan biaya peningkatan jumlah shot eksponensial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami metode inversi derau tak-bias dengan biaya peningkatan jumlah shot eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Probabilistic Error Cancellation (PEC) dan biaya sampling</em>.</li><li>Pendalaman materi mengenai biaya dasar PEC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira teknik mitigasi galat (ZNE/PEC) dapat menggantikan koreksi galat kuantum (<em>QEC</em>) pada sirkuit kedalaman ribuan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PEC menguraikan invers kanal derau $\mathcal{E}^{-1} = \sum_i c_i \mathcal{B}_i$ (dengan koefisien boleh negatif) lalu mengambil sampel sirkuit berbobat $\gamma = \sum_i |c_i|$, yang meningkatkan varians sebanyak $\gamma^{2N}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pelajari model derau lokal setiap lapisan; 2. Hitung overhead sampling $\gamma$ per lapisan; 3. Evaluasi total biaya shot $\gamma^{2L}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sirkuit memiliki $L = 10$ lapisan dan setiap lapisan memiliki faktor overhead PEC $\gamma = 1{,}2$, hitung faktor pengali jumlah shot total $\gamma^{2L}$! <em>Kunci singkat:</em> $1{,}2^{20} \approx 38{,}3\times$ lebih banyak shot yang diperlukan! <em>Latihan:</em> Hitung overhead shot bila kedalaman sirkuit berlipat ganda menjadi $L = 20$ lapisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas biaya dasar PEC tanpa membahas tomografi derau <em>sparse Pauli-Lindblad</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pauli Twirling untuk mengubah derau koheren menjadi stokastik</em> agar siap dipakai pada analisis <em>Post-selection berbasis simetri (Symmetry Verification)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teknik mitigasi galat (ZNE/PEC) dapat menggantikan koreksi galat kuantum (<em>QEC</em>) pada sirkuit kedalaman ribuan.</p>

  </details>

  <details>
  <summary><h3>D. Post-selection berbasis simetri (Symmetry Verification)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membuang sampel pengukuran yang melanggar hukum kekekalan fisik sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuang sampel pengukuran yang melanggar hukum kekekalan fisik sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Post-selection berbasis simetri (Symmetry Verification)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada filter klasik pasca-ukur.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira membuang data salah selalu meningkatkan kepastian statistik meski jumlah sampel tersisa anjlok drastis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Hamiltonian dan keadaan awal mematuhi simetri seperti paritas elektron atau bobot Hamming tetap, setiap hasil pengukuran yang keluar dari sektor simetri pasti mengalami galat dan dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi operator simetri (mis. paritas total $Z^{\otimes n}$); 2. Filter hasil shot yang sesuai nilai eigen target; 3. Normalisasi ulang distribusi probabilitas yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10.000$ shot eksperimen pada keadaan Bell $|\Phi^+\rangle$ ideal (yang wajib memiliki paritas genap: <code>00</code> atau <code>11</code>), tercatat $4.200$ <code>00</code>, $4.300$ <code>11</code>, $800$ <code>01</code>, dan $700$ <code>10</code>. Berapa fraksi data yang lolos <em>post-selection</em> paritas dan apa peluang <code>00</code> setelah penyaringan? <em>Kunci singkat:</em> Lolos $= 8.500/10.000 = 85\%$; peluang <code>00</code> tersaring $= 4.200/8.500 \approx 49{,}4\%$. <em>Latihan:</em> Bagaimana dampak <em>post-selection</em> bila peluang galat sangat tinggi sehingga data tersisa tinggal $1\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada filter klasik pasca-ukur tanpa mengulas deteksi simetri tengah-sirkuit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Probabilistic Error Cancellation (PEC) dan biaya sampling</em> utuh, parameter di sini diteruskan ke <em>Batas fundamental mitigasi galat versus koreksi galat (QEC)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.3 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuang data salah selalu meningkatkan kepastian statistik meski jumlah sampel tersisa anjlok drastis.</p>

  </details>

  <details>
  <summary><h3>E. Batas fundamental mitigasi galat versus koreksi galat (QEC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan pertumbuhan biaya eksponensial mitigasi dari penskalaan polilogaritmik QEC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pertumbuhan biaya eksponensial mitigasi dari penskalaan polilogaritmik QEC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Batas fundamental mitigasi galat versus koreksi galat (QEC)</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum batasan strategis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyebut error mitigation sebagai pengganti penuh untuk error correction pada algoritma Shor skala besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh metode mitigasi galat menukar akurasi bebas-bias dengan kenaikan eksponensial jumlah shot terhadap kedalaman sirkuit, sedangkan koreksi galat kuantum sejati (QEC) menekan galat secara eksponensial terhadap ukuran kode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung biaya sampling mitigasi untuk kedalaman target; 2. Bandingkan dengan ambang batas NISQ ($\sim 100\text{–}1.000$ gerbang); 3. Pilih strategi sesuai era perangkat keras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fidelitas per lapisan adalah $0{,}98$ dan overhead shot PEC berskala $(1/0{,}98)^{2L}$, hitung pengali jumlah shot yang dibutuhkan untuk $L = 100$ lapisan! <em>Kunci singkat:</em> $(1/0{,}98)^{200} \approx 57{,}1\times$ lebih banyak shot (dan untuk $L=500$ menjadi $> 5 \times 10^8\times$ - tak terjangkau!). <em>Latihan:</em> Pada kedalaman berapa kira-kira pendekatan mitigasi murni mulai tidak praktis secara waktu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum batasan strategis tanpa menurunkan teorema batas bawah Takagi dkk.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Post-selection berbasis simetri (Symmetry Verification)</em> dan mendasari keputusan pada <em>Prinsip desain sirkuit toleran kesalahan (FTQC)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut error mitigation sebagai pengganti penuh untuk error correction pada algoritma Shor skala besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komputasi Kuantum Toleran Kesalahan (Fault-Tolerant Circuits)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Komputasi Kuantum Toleran Kesalahan (Fault-Tolerant Circuits) melalui rangkaian materi: Prinsip desain sirkuit toleran kesalahan (FTQC), Gerbang transversal dan teorema Eastin-Knill, Ambang batas toleransi kesalahan (Threshold Theorem), Estimasi sumber daya sirkuit logis (qubit fisik & waktu), Perkembangan arsitektur kode qLDPC (quantum Low-Density Parity-Check).</p>

  <details>
  <summary><h3>A. Prinsip desain sirkuit toleran kesalahan (FTQC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami syarat agar satu galat fisik di dalam gerbang tidak berlipat ganda melampaui kapasitas koreksi kode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat agar satu galat fisik di dalam gerbang tidak berlipat ganda melampaui kapasitas koreksi kode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip desain sirkuit toleran kesalahan (FTQC)</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan prinsip dasar FTQC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira memasang kode koreksi galat otomatis membuat sirkuit toleran kesalahan tanpa memeriksa perambatan galat CNOT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit toleran kesalahan melarang interaksi langsung antar dua qubit dari blok kode logis yang sama yang bisa menggandakan satu galat tunggal menjadi dua galat pada blok tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan gerbang logis transversal dari non-transversal; 2. Terapkan pengukuran sindrom secara berulang (<em>flagged ancilla</em>); 3. Pastikan laju galat fisik di bawah ambang batas (<em>threshold</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah kode koreksi galat memiliki jarak $d = 3$ (mampu mengoreksi $1$ galat) tetapi satu galat CNOT memicu $2$ galat pada satu blok data, apakah sirkuit tersebut masih <em>fault-tolerant</em>? <em>Kunci singkat:</em> Tidak! Karena $2 > t = 1$, satu kegagalan komponen tunggal sanggup menyebabkan <em>logical error</em>. <em>Latihan:</em> Apa fungsi utama qubit <em>flag</em> pada sirkuit ekstraksi sindrom?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan prinsip dasar FTQC tanpa membahas konstruksi penuh <em>lattice surgery</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Batas fundamental mitigasi galat versus koreksi galat (QEC)</em>, uraian ini membuka jalan menuju <em>Gerbang transversal dan teorema Eastin-Knill</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.6 (Fault-tolerant quantum computation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memasang kode koreksi galat otomatis membuat sirkuit toleran kesalahan tanpa memeriksa perambatan galat CNOT.</p>

  </details>

  <details>
  <summary><h3>B. Gerbang transversal dan teorema Eastin-Knill</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa tidak ada satu kode kuantum pun yang memiliki seluruh himpunan gerbang universal secara transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa tidak ada satu kode kuantum pun yang memiliki seluruh himpunan gerbang universal secara transversal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gerbang transversal dan teorema Eastin-Knill</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan sifat transversal dan Eastin-Knill.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencari satu kode koreksi galat 2D sederhana tempat seluruh gerbang $H, S, T, \mathrm{CNOT}$ berjalan transversal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang transversal menerapkan gerbang fisik terpisah pada setiap qubit pasangan ($U_L = U^{\otimes n}$), sehingga galat tidak pernah menyebar di dalam blok. Namun teorema Eastin-Knill membuktikan tidak ada kode koreksi galat yang mendukung himpunan gerbang universal penuh secara transversal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi gerbang mana yang transversal di suatu kode (mis. seluruh Clifford pada Steane $[[7,1,3]]$); 2. Identifikasi gerbang non-transversal (mis. $T$); 3. Lengkapi dengan <em>magic state injection</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode Steane $[[7,1,3]]$ menerapkan gerbang $H_L$ secara transversal memakai $H^{\otimes 7}$. Berapa jumlah gerbang fisik $H$ yang dijalankan sekaligus, dan berapa maksimum galat baru yang dihasilkan oleh $1$ gerbang $H$ fisik yang rusak? <em>Kunci singkat:</em> $7$ gerbang fisik paralel; satu gerbang rusak hanya menimbulkan maksimal $1$ galat (tetap terkoreksi penuh!). <em>Latihan:</em> Gerbang apa pada kode Steane yang harus dibantu <em>magic state</em> karena tidak transversal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan sifat transversal dan Eastin-Knill tanpa mengulas <em>code switching</em> 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip desain sirkuit toleran kesalahan (FTQC)</em> dengan penerapan di <em>Ambang batas toleransi kesalahan (Threshold Theorem)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.6 (Fault-tolerant quantum computation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari satu kode koreksi galat 2D sederhana tempat seluruh gerbang $H, S, T, \mathrm{CNOT}$ berjalan transversal.</p>

  </details>

  <details>
  <summary><h3>C. Ambang batas toleransi kesalahan (Threshold Theorem)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung penurunan laju galat logis ketika laju galat fisik berada di bawah ambang $p_{th}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan laju galat logis ketika laju galat fisik berada di bawah ambang $p_{th}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ambang batas toleransi kesalahan (Threshold Theorem)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan rumus skala threshold.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira memperbesar jarak kode $d$ tetap menurunkan galat meski laju galat fisik masih di <em>atas</em> ambang ($p > p_{th}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk surface code dengan jarak $d$, laju galat logis per siklus didekati $p_L \approx C (p / p_{th})^{(d+1)/2}$; jika $p < p_{th}$, menaikkan $d$ menekan galat logis secara eksponensial!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan laju galat fisik $p$ terhadap ambang $p_{th}$ ($\approx 1\%$ untuk surface code); 2. Pilih jarak kode $d$ sesuai target $p_L$; 3. Hitung kebutuhan qubit fisik ($\approx 2d^2$ per qubit logis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah prosesor surface code memiliki $p/p_{th} = 0{,}1$ ($10\times$ di bawah ambang) dan $C = 0{,}1$. Estimasi laju galat logis $p_L$ pada jarak $d = 3$ dan $d = 7$! <em>Kunci singkat:</em> $d=3$: $0{,}1 \times (0{,}1)^2 = 10^{-3}$; $d=7$: $0{,}1 \times (0{,}1)^4 = 10^{-5}$ (membaik $100\times$!). <em>Latihan:</em> Hitung jumlah qubit fisik ($2d^2$) untuk satu qubit logis jarak $d = 7$ vs $d = 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan rumus skala threshold tanpa menurunkan simulasi dekoder <em>Union-Find</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gerbang transversal dan teorema Eastin-Knill</em> agar siap dipakai pada analisis <em>Estimasi sumber daya sirkuit logis (qubit fisik & waktu)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.6 (Fault-tolerant quantum computation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar jarak kode $d$ tetap menurunkan galat meski laju galat fisik masih di <em>atas</em> ambang ($p > p_{th}$).</p>

  </details>

  <details>
  <summary><h3>D. Estimasi sumber daya sirkuit logis (qubit fisik & waktu)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membuat perhitungan kasar (<em>back-of-the-envelope</em>) jumlah qubit fisik total untuk menjalankan algoritma besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat perhitungan kasar (<em>back-of-the-envelope</em>) jumlah qubit fisik total untuk menjalankan algoritma besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Estimasi sumber daya sirkuit logis (qubit fisik & waktu)</em>.</li><li>Pendalaman materi mengenai subbab ini memberikan estimasi orde besaran.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan luas pabrik <em>magic state</em> saat memperkirakan jumlah qubit fisik untuk algoritma kimia kuantum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total qubit fisik sebuah komputer kuantum FTQC mencakup qubit data logis (masing-masing $\approx 2d^2$ qubit fisik), qubit routing antar-blok, serta area pabrik <em>magic state distillation</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah qubit logis $k$ dan <em>T-count</em> algoritma; 2. Tetapkan jarak kode $d$ agar $p_L \cdot N_{ops} \ll 1$; 3. Kalikan $k$ dengan $2d^2$ ditambah overhead pabrik $T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah algoritma memerlukan $100$ qubit logis pada surface code jarak $d = 15$ ($2d^2 = 450$ qubit fisik per qubit logis), ditambah overhead $50\%$ untuk routing dan pabrik <em>magic state</em>. Hitung total estimasi qubit fisik yang diperlukan! <em>Kunci singkat:</em> Data logis: $100 \times 450 = 45.000$; total dengan overhead $50\%$: $67.500$ qubit fisik. <em>Latihan:</em> Hitung estimasi qubit fisik jika jarak kode dinaikkan ke $d = 21$ untuk algoritma sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memberikan estimasi orde besaran tanpa merancang denah 2D <em>lattice surgery</em> spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Ambang batas toleransi kesalahan (Threshold Theorem)</em> utuh, parameter di sini diteruskan ke <em>Perkembangan arsitektur kode qLDPC (quantum Low-Density Parity-Check)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.6 (Fault-tolerant quantum computation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan luas pabrik <em>magic state</em> saat memperkirakan jumlah qubit fisik untuk algoritma kimia kuantum.</p>

  </details>

  <details>
  <summary><h3>E. Perkembangan arsitektur kode qLDPC (quantum Low-Density Parity-Check)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali alternatif kode koreksi galat berkecepatan tinggi dengan rasio qubit fisik jauh lebih hemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali alternatif kode koreksi galat berkecepatan tinggi dengan rasio qubit fisik jauh lebih hemat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perkembangan arsitektur kode qLDPC (quantum Low-Density Parity-Check)</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan potensi kode qLDPC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kode qLDPC dapat langsung dipasang di chip planar tetangga-dekat tanpa koneksi jembatan jarak jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari surface code (laju kode $k/n \to 0$ saat $d$ membesar), kode qLDPC menawarkan laju kode konstan sehingga berpotensi memangkas kebutuhan qubit fisik $10\times$ pada perangkat berkonektivitas jarak jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan rasio $n/k$ surface code ($2d^2$) vs qLDPC ($\sim 10\text{–}30$); 2. Cek kebutuhan konektivitas non-lokal; 3. Evaluasi kecocokan untuk ion terperangkap dan atom netral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah kode qLDPC mengodekan $k = 12$ qubit logis ke dalam $n = 288$ qubit fisik (contoh kode bicycle bivariat) dengan jarak tinggi, berapa rasio qubit fisik per qubit logis dibanding surface code $d = 11$ ($242$ fisik/logis)? <em>Kunci singkat:</em> qLDPC: $288/12 = 24$ fisik/logis (lebih hemat $\sim 10\times$ dari $242$ fisik/logis!). <em>Latihan:</em> Berapa total qubit fisik untuk $120$ qubit logis dengan rasio $24$ fisik/logis tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan potensi kode qLDPC tanpa menurunkan konstruksi <em>hypergraph product</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Estimasi sumber daya sirkuit logis (qubit fisik & waktu)</em> dan mendasari keputusan pada <em>Arsitektur eksekusi hibrida CPU-GPU-QPU</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.6 (Fault-tolerant quantum computation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kode qLDPC dapat langsung dipasang di chip planar tetangga-dekat tanpa koneksi jembatan jarak jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Sirkuit Hibrida Kuantum-Klasik dan Standar Bahasa (OpenQASM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sirkuit Hibrida Kuantum-Klasik dan Standar Bahasa (OpenQASM) melalui rangkaian materi: Arsitektur eksekusi hibrida CPU-GPU-QPU, Bahasa representasi sirkuit OpenQASM 2.0 dan 3.0, Format perantara QIR (Quantum Intermediate Representation), Perencanaan sirkuit pada kendala waktu nyata (Pulse-Level vs Gate-Level), Dokumentasi dan reproduksibilitas eksperimen sirkuit.</p>

  <details>
  <summary><h3>A. Arsitektur eksekusi hibrida CPU-GPU-QPU</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan pembagian tugas komputasi antara prosesor klasik dan chip kuantum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pembagian tugas komputasi antara prosesor klasik dan chip kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Arsitektur eksekusi hibrida CPU-GPU-QPU</em>.</li><li>Pendalaman materi mengenai subbab ini memaparkan alur integrasi sistem.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengirim satu sirkuit kecil per panggilan HTTP terpisah alih-alih mengelompokkannya dalam satu <em>batch job</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam arsitektur modern, CPU/GPU menangani pemrosesan awal data, optimasi parameter klasik, dan post-processing; QPU khusus mengeksekusi sirkuit berparameter dan mengembalikan distribusi hasil pengukuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan antarmuka input parameter $\vec{\theta}$; 2. Eksekusi sirkuit batch di QPU; 3. Hitung nilai fungsi biaya klasik dan perbarui $\vec{\theta}$ hingga konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam loop VQE berdurasi $100$ iterasi, tiap iterasi mengevaluasi $20$ sirkuit dengan waktu eksekusi QPU $5\text{ ms}$/sirkuit dan latensi jaringan/optimasi klasik $50\text{ ms}$/iterasi. Hitung total waktu eksekusi dan persentase waktu yang terhabiskan pada komunikasi klasik! <em>Kunci singkat:</em> Waktu QPU: $100 \times 20 \times 5 = 10\text{ s}$; waktu klasik: $100 \times 50 = 5\text{ s}$; total $= 15\text{ s}$ (klasik $33{,}3\%$). <em>Latihan:</em> Berapa total waktu jika latensi klasik dipercepat menjadi $5\text{ ms}$/iterasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memaparkan alur integrasi sistem tanpa menguraikan detail protokol jaringan cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perkembangan arsitektur kode qLDPC (quantum Low-Density Parity-Check)</em>, uraian ini membuka jalan menuju <em>Bahasa representasi sirkuit OpenQASM 2.0 dan 3.0</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim satu sirkuit kecil per panggilan HTTP terpisah alih-alih mengelompokkannya dalam satu <em>batch job</em>.</p>

  </details>

  <details>
  <summary><h3>B. Bahasa representasi sirkuit OpenQASM 2.0 dan 3.0</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali fitur kunci standar terbuka deskripsi sirkuit kuantum termasuk kontrol klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fitur kunci standar terbuka deskripsi sirkuit kuantum termasuk kontrol klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Bahasa representasi sirkuit OpenQASM 2.0 dan 3.0</em>.</li><li>Pendalaman materi mengenai perbandingan fitur OpenQASM.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba mendeskripsikan protokol <em>repeat-until-success</em> di dalam OpenQASM 2.0 yang tidak mendukung loop klasik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OpenQASM 2.0 hanya mendukung sirkuit statis dasar (gerbang + ukur akhir), sedangkan OpenQASM 3.0 menambahkan variabel klasik, percabangan <code>if/else</code>, perulangan <code>for</code>, definisi pulsa, dan <em>timing</em> eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deklarasikan register kuantum (<code>qubit[n]</code>) dan klasik (<code>bit[m]</code>); 2. Tuliskan urutan gerbang standar; 3. Gunakan blok kontrol klasik untuk sirkuit dinamis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah program OpenQASM 3.0 mendeklarasikan <code>qubit[5] q; bit[5] c;</code> lalu menjalankan $1$ lapis Hadamard paralel, $4$ CNOT berurutan, dan mengukur seluruh qubit ke <code>c</code>, berapa total operasi di dalam daftar instruksi? <em>Kunci singkat:</em> $5$ gerbang $H$ + $4$ CNOT + $5$ pengukuran $= 14$ instruksi. <em>Latihan:</em> Fitur utama apa yang membedakan OpenQASM 3.0 dari 2.0 untuk kebutuhan koreksi galat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan fitur OpenQASM tanpa menulis manual sintaks grammar lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Arsitektur eksekusi hibrida CPU-GPU-QPU</em> dengan penerapan di <em>Format perantara QIR (Quantum Intermediate Representation)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendeskripsikan protokol <em>repeat-until-success</em> di dalam OpenQASM 2.0 yang tidak mendukung loop klasik.</p>

  </details>

  <details>
  <summary><h3>C. Format perantara QIR (Quantum Intermediate Representation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran representasi perantara berbasis LLVM untuk portabilitas antar-platform.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran representasi perantara berbasis LLVM untuk portabilitas antar-platform.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Format perantara QIR (Quantum Intermediate Representation)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan manfaat arsitektur QIR.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengikat seluruh algoritma di satu vendor SDK tertutup tanpa opsi ekspor ke standar terbuka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QIR menggunakan standar LLVM IR untuk menjembatani berbagai bahasa kuantum tingkat tinggi (Q#, Qiskit, Cirq) menuju beragam perangkat keras target (superkonduktor, ion, atom netral).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kompilasi bahasa tingkat tinggi ke LLVM/QIR; 2. Jalankan <em>optimization passes</em> standar; 3. Turunkan ke instruksi pulsa spesifik perangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika terdapat $4$ bahasa pemrograman tingkat tinggi dan $5$ jenis perangkat keras kuantum berbeda, bandingkan jumlah kompiler khusus yang dibutuhkan tanpa IR ($4 \times 5$) vs memakai satu perantara QIR ($4 + 5$)! <em>Kunci singkat:</em> Tanpa IR butuh $20$ kompiler; dengan QIR cukup $9$ modul frontend/backend (hemat $55\%$). <em>Latihan:</em> Hitung penghematan bila ada $8$ bahasa dan $6$ platform perangkat keras.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan manfaat arsitektur QIR tanpa membahas penulisan pass LLVM C++.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Bahasa representasi sirkuit OpenQASM 2.0 dan 3.0</em> agar siap dipakai pada analisis <em>Perencanaan sirkuit pada kendala waktu nyata (Pulse-Level vs Gate-Level)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat seluruh algoritma di satu vendor SDK tertutup tanpa opsi ekspor ke standar terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Perencanaan sirkuit pada kendala waktu nyata (Pulse-Level vs Gate-Level)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai kapan pengguna cukup bekerja di tingkat gerbang vs perlu turun ke tingkat pulsa gelombang mikro.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan pengguna cukup bekerja di tingkat gerbang vs perlu turun ke tingkat pulsa gelombang mikro.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perencanaan sirkuit pada kendala waktu nyata (Pulse-Level vs Gate-Level)</em>.</li><li>Pendalaman materi mengenai kriteria pemilihan tingkat abstraksi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghabiskan waktu merancang pulsa analog rumit untuk menggantikan gerbang $R_z$ virtual yang sudah bebas durasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemrograman tingkat gerbang cukup bagi sebagian besar algoritma dan mudah portabel, sedangkan kendali tingkat pulsa dipakai untuk kalibrasi gerbang khusus, penekanan crosstalk, atau ZNE analog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun prototipe di level gerbang; 2. Profilkan durasi dan sumber galat dominan; 3. Turun ke level pulsa hanya bila optimasi gerbang standar tidak mencukupi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit memiliki dua gerbang berurutan $R_x(\pi/2)$ ($25\text{ ns}$/pulsa) dan $R_z(\pi/4)$ ($0\text{ ns}$ virtual). Jika seorang peneliti membangun pulsa gabungan kustom berdurasi $30\text{ ns}$, berapa penghematan durasi? <em>Kunci singkat:</em> Durasi awal $25\text{ ns}$, pulsa kustom $30\text{ ns}$ (justru $5\text{ ns}$ lebih lambat karena $R_z$ sudah gratis!). <em>Latihan:</em> Pada kasus mana kendali tingkat pulsa justru sangat menghemat waktu dibanding gerbang baku?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kriteria pemilihan tingkat abstraksi tanpa memprogram amplifier AWG.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Format perantara QIR (Quantum Intermediate Representation)</em> utuh, parameter di sini diteruskan ke <em>Dokumentasi dan reproduksibilitas eksperimen sirkuit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu merancang pulsa analog rumit untuk menggantikan gerbang $R_z$ virtual yang sudah bebas durasi.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi dan reproduksibilitas eksperimen sirkuit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan praktik baik pencatatan versi transpiler, seed acak, dan data kalibrasi perangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan praktik baik pencatatan versi transpiler, seed acak, dan data kalibrasi perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dokumentasi dan reproduksibilitas eksperimen sirkuit</em>.</li><li>Pendalaman materi mengenai daftar periksa reproduksibilitas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memublikasikan angka fidelitas eksperimen tanpa menyebutkan tanggal kalibrasi chip dan versi optimizer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil eksekusi perangkat kuantum sangat dipengaruhi versi transpiler, seed pemetaan layout, waktu kalibrasi harian chip, dan jumlah shot; seluruh metadata ini wajib disimpan bersama data hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat ID chip, timestamp kalibrasi, dan median $T_1, T_2, F_{2q}$; 2. Simpan seed transpiler dan level optimasi; 3. Arsipkan file sirkuit OpenQASM akhir pasca-transpilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah eksperimen menggunakan $3$ kali replikasi dengan $4.096$ shot masing-masing pada chip berkapasitas $27$ qubit. Hitung total eksekusi sirkuit (shot) yang tercatat dalam arsip eksperimen! <em>Kunci singkat:</em> $3 \times 4.096 = 12.288$ shot. <em>Latihan:</em> Mengapa mengarsipkan sirkuit <em>pra-transpilasi</em> saja tidak cukup untuk mereproduksi tepat fidelitas eksperimen?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan daftar periksa reproduksibilitas tanpa membahas sistem manajemen repositori data.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perencanaan sirkuit pada kendala waktu nyata (Pulse-Level vs Gate-Level)</em> dan mendasari keputusan pada <em>Sirkuit algoritma Deutsch-Jozsa untuk $n$ qubit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4.4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Memublikasikan angka fidelitas eksperimen tanpa menyebutkan tanggal kalibrasi chip dan versi optimizer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sirkuit Studi Kasus Klasik dalam Komputasi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sirkuit Studi Kasus Klasik dalam Komputasi Kuantum melalui rangkaian materi: Sirkuit algoritma Deutsch-Jozsa untuk $n$ qubit, Sirkuit algoritma Bernstein-Vazirani untuk menemukan string rahasia, Sirkuit amplifikasi amplitudo Grover (1 iterasi), Sirkuit estimasi fase kuantum (Quantum Phase Estimation / QPE), Analisis kompleksitas sirkuit dari empat algoritma studi kasus.</p>

  <details>
  <summary><h3>A. Sirkuit algoritma Deutsch-Jozsa untuk $n$ qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pengurangan kueri eksponensial deterministik pada fungsi konstan vs seimbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan kueri eksponensial deterministik pada fungsi konstan vs seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit algoritma Deutsch-Jozsa untuk $n$ qubit</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada struktur sirkuit Deutsch-Jozsa.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa memasang lapisan Hadamard kedua ($H^{\otimes n}$) sebelum pengukuran sehingga seluruh fungsi tampak menghasilkan distribusi seragam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memasukkan superposisi seragam dan ancilla $|-\rangle$, satu panggilan oracle $U_f$ memisahkan fungsi konstan (selalu mengukur $|0\rangle^{\otimes n}$) dari fungsi seimbang (tidak pernah $|0\rangle^{\otimes n}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan $H^{\otimes n}|0\rangle^{\otimes n} \otimes |-\rangle$; 2. Panggil $U_f$ tepat sekali; 3. Terapkan $H^{\otimes n}$ lalu ukur register input.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi Boolean $n = 16$ bit, bandingkan jumlah kueri klasik deterministik terburuk ($2^{n-1} + 1$) dengan kueri kuantum Deutsch-Jozsa! <em>Kunci singkat:</em> Klasik terburuk: $2^{15} + 1 = 32.769$ kueri; kuantum: tepat $1$ kueri! <em>Latihan:</em> Berapa kueri klasik deterministik terburuk untuk $n = 20$ bit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada struktur sirkuit Deutsch-Jozsa tanpa membahas detail bukti kompleksitas kelas BQP.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dokumentasi dan reproduksibilitas eksperimen sirkuit</em>, uraian ini membuka jalan menuju <em>Sirkuit algoritma Bernstein-Vazirani untuk menemukan string rahasia</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.4, Bab 5.2 (QPE) &amp; Bab 6 (Grover)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang lapisan Hadamard kedua ($H^{\otimes n}$) sebelum pengukuran sehingga seluruh fungsi tampak menghasilkan distribusi seragam.</p>

  </details>

  <details>
  <summary><h3>B. Sirkuit algoritma Bernstein-Vazirani untuk menemukan string rahasia</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengekstraksi string biner $s \in \{0,1\}^n$ dalam satu panggilan oracle dot-product.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstraksi string biner $s \in \{0,1\}^n$ dalam satu panggilan oracle dot-product.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit algoritma Bernstein-Vazirani untuk menemukan string rahasia</em>.</li><li>Pendalaman materi mengenai sirkuit Bernstein-Vazirani.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang CNOT untuk bit $s_i = 0$ sehingga merusak ekstraksi string rahasia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f(x) = s \cdot x \pmod 2$, satu lapisan $H^{\otimes n} U_f H^{\otimes n}|0\rangle^{\otimes n}$ menghasilkan tepat $|s\rangle$ dengan peluang $100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang oracle dengan memasang CNOT dari tiap qubit $i$ ber-$s_i=1$ menuju ancilla $|-\rangle$; 2. Apit dengan $H^{\otimes n}$; 3. Baca langsung string $s$ dari register input.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk string rahasia $s = 101101$ ($n = 6$ bit), berapa banyak gerbang CNOT di dalam oracle dan berapa banyak panggilan oracle yang dibutuhkan Bernstein-Vazirani? <em>Kunci singkat:</em> Bobot Hamming $s$ adalah $4$ (ada empat angka $1$), sehingga oracle berisi $4$ CNOT; jumlah panggilan oracle $= 1$ kali! <em>Latihan:</em> Berapa jumlah CNOT di oracle bila $s = 111111$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sirkuit Bernstein-Vazirani tanpa mengulas aplikasi pembelajaran paritas bising.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Sirkuit algoritma Deutsch-Jozsa untuk $n$ qubit</em> dengan penerapan di <em>Sirkuit amplifikasi amplitudo Grover (1 iterasi)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.4, Bab 5.2 (QPE) &amp; Bab 6 (Grover)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang CNOT untuk bit $s_i = 0$ sehingga merusak ekstraksi string rahasia.</p>

  </details>

  <details>
  <summary><h3>C. Sirkuit amplifikasi amplitudo Grover (1 iterasi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung peningkatan peluang sukses solusi setelah satu pasangan <em>oracle + diffuser</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan peluang sukses solusi setelah satu pasangan <em>oracle + diffuser</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit amplifikasi amplitudo Grover (1 iterasi)</em>.</li><li>Pendalaman materi mengenai sirkuit dasar Grover.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melakukan iterasi Grover terlalu banyak melewati sudut $90^\circ$ sehingga peluang sukses justru kembali turun (<em>overshooting</em>).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap iterasi Grover memutar vektor keadaan sebesar sudut $2\theta$ (dengan $\sin\theta = \sqrt{M/N}$) menuju subruang solusi; jumlah iterasi optimal adalah $\approx \frac{\pi}{4}\sqrt{N/M}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan superposisi seragam; 2. Jalankan <em>phase oracle</em> untuk membalik tanda solusi; 3. Jalankan <em>diffuser</em> ($H^{\otimes n} (2|0\rangle\langle 0| - I) H^{\otimes n}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang pencarian $n = 2$ qubit ($N = 4$) dengan $M = 1$ solusi, hitung sudut $\theta$ dan peluang mendapatkan solusi setelah tepat $1$ iterasi Grover! <em>Kunci singkat:</em> $\sin\theta = 1/\sqrt{4} = 0{,}5 \implies \theta = 30^\circ$; setelah $1$ iterasi sudut menjadi $3\theta = 90^\circ$, sehingga peluang sukses $\sin^2(90^\circ) = 100\%$! <em>Latihan:</em> Berapa estimasi jumlah iterasi optimal Grover untuk $N = 1.024$ dan $M = 1$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sirkuit dasar Grover tanpa membahas varian <em>fixed-point</em> atau <em>amplitude estimation</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sirkuit algoritma Bernstein-Vazirani untuk menemukan string rahasia</em> agar siap dipakai pada analisis <em>Sirkuit estimasi fase kuantum (Quantum Phase Estimation / QPE)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.4, Bab 5.2 (QPE) &amp; Bab 6 (Grover)</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan iterasi Grover terlalu banyak melewati sudut $90^\circ$ sehingga peluang sukses justru kembali turun (<em>overshooting</em>).</p>

  </details>

  <details>
  <summary><h3>D. Sirkuit estimasi fase kuantum (Quantum Phase Estimation / QPE)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengestimasi nilai eigen fase $e^{2\pi i \phi}$ operator uniter $U$ ke $t$ bit presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi nilai eigen fase $e^{2\pi i \phi}$ operator uniter $U$ ke $t$ bit presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sirkuit estimasi fase kuantum (Quantum Phase Estimation / QPE)</em>.</li><li>Pendalaman materi mengenai struktur QPE ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa bahwa QPE membutuhkan masukan $|\psi\rangle$ yang memiliki tumpang tindih signifikan dengan eigenstate target.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>QPE memakai $t$ qubit pencacah dengan gerbang $CU^{2^k}$ diikuti oleh QFT invers ($\mathrm{QFT}^\dagger$) untuk membaca aproksimasi biner $\phi$ dengan presisi $2^{-t}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan $H^{\otimes t}$ pada register pencacah dan siapkan eigenstate $|\psi\rangle$; 2. Terapkan rangkaian $CU^{2^0}, CU^{2^1}, \dots, CU^{2^{t-1}}$; 3. Jalankan $\mathrm{QFT}^\dagger$ lalu ukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah simulasi kimia membutuhkan estimasi fase $\phi$ hingga ketelitian $\pm 0{,}01$ ($< 2^{-7}$), berapa qubit pencacah minimum $t$ yang diperlukan (dan berapa pangkat terbesar $U^{2^{t-1}}$)? <em>Kunci singkat:</em> $t = 7$ qubit ($2^{-7} \approx 0{,}0078 < 0{,}01$); pangkat terbesar adalah $U^{2^6} = U^{64}$. <em>Latihan:</em> Hitung jumlah qubit pencacah bila presisi yang ditargetkan adalah $2^{-10}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan struktur QPE ideal tanpa mengulas <em>iterative QPE</em> hemat qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sirkuit amplifikasi amplitudo Grover (1 iterasi)</em> utuh, parameter di sini diteruskan ke <em>Analisis kompleksitas sirkuit dari empat algoritma studi kasus</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.4, Bab 5.2 (QPE) &amp; Bab 6 (Grover)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa QPE membutuhkan masukan $|\psi\rangle$ yang memiliki tumpang tindih signifikan dengan eigenstate target.</p>

  </details>

  <details>
  <summary><h3>E. Analisis kompleksitas sirkuit dari empat algoritma studi kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan pertumbuhan jumlah gerbang, depth, dan qubit keempat sirkuit klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pertumbuhan jumlah gerbang, depth, dan qubit keempat sirkuit klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Analisis kompleksitas sirkuit dari empat algoritma studi kasus</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum profil sumber daya dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan percepatan kueri oracle dengan percepatan total waktu dinding tanpa menghitung biaya pembangunan sirkuit oracle.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deutsch-Jozsa dan Bernstein-Vazirani berdepth $O(1)$ panggilan oracle; Grover tumbuh $O(\sqrt{N})$; sedangkan QPE tumbuh eksponensial dalam presisi bit $t$ ($O(2^t)$ panggilan $U$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jumlah qubit ($width$); 2. Hitung jumlah panggilan oracle/uniter; 3. Petakan kesesuaiannya terhadap era NISQ vs FTQC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n = 10$ qubit ($N = 1.024$), bandingkan jumlah panggilan oracle: Deutsch-Jozsa, Bernstein-Vazirani, dan Grover ($M=1$)! <em>Kunci singkat:</em> DJ $= 1$; BV $= 1$; Grover $\approx \frac{\pi}{4}\sqrt{1024} \approx 25$ panggilan. <em>Latihan:</em> Algoritma mana di antara ketiga tersebut yang paling menuntut kedalaman sirkuit tinggi di chip NISQ?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum profil sumber daya dasar tanpa membahas algoritma faktorisasi Shor lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sirkuit estimasi fase kuantum (Quantum Phase Estimation / QPE)</em> dan mendasari keputusan pada <em>Peta besar arsitektur gerbang dan sirkuit (Buku 09)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.4, Bab 5.2 (QPE) &amp; Bab 6 (Grover)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan percepatan kueri oracle dengan percepatan total waktu dinding tanpa menghitung biaya pembangunan sirkuit oracle.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Studi Kasus Terpadu, dan Penuntasan Buku 09</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis, Studi Kasus Terpadu, dan Penuntasan Buku 09 melalui rangkaian materi: Peta besar arsitektur gerbang dan sirkuit (Buku 09), Evaluasi terpadu 1: Dekomposisi, fusion, dan estimasi fidelitas satu sirkuit, Evaluasi terpadu 2: Pemetaan topologi grid vs rantai linear, Evaluasi terpadu 3: Anggaran <em>T-count</em> dan jarak kode untuk FTQC, Penutup Buku 09 dan jembatan menuju Algoritma Kuantum (Buku 10), Lampiran panduan cepat matriks gerbang, identitas, dan biaya dekomposisi.</p>

  <details>
  <summary><h3>A. Peta besar arsitektur gerbang dan sirkuit (Buku 09)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengintegrasikan seluruh rantai dari aljabar satu-qubit hingga kompilasi toleran kesalahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan seluruh rantai dari aljabar satu-qubit hingga kompilasi toleran kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peta besar arsitektur gerbang dan sirkuit (Buku 09)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan sintesis seluruh Buku 09.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memandang tahap desain logis dan transpilasi fisik sebagai dua dunia terpisah yang tak saling memengaruhi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 09 menghubungkan gerbang satu/dua/tiga-qubit, dekomposisi Euler/KAK, universalitas Solovay-Kitaev, optimasi sirkuit, transpilasi perangkat keras, hingga sirkuit dinamis dan FTQC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan blok uniter dasar dengan sintesis Clifford+T; 2. Integrasikan transpilasi ke topologi chip; 3. Verifikasi ekivalensi dan biaya galat akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih urutan biaya: sebuah sirkuit $4$-qubit terdiri atas $2$ Toffoli eksak ($6$ CNOT/Toffoli), $1$ SWAP ($3$ CNOT/SWAP), dan $1$ controlled-$H$ ($2$ CNOT). Berapa total gerbang CNOT logisnya sebelum optimasi? <em>Kunci singkat:</em> $2(6) + 3 + 2 = 17$ gerbang CNOT. <em>Latihan:</em> Jika setelah optimasi ditemukan $1$ pasangan CNOT berurutan saling menghapus dan $1$ Toffoli diganti versi <em>relative-phase</em> ($3$ CNOT), berapa total CNOT baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan sintesis seluruh Buku 09 tanpa membahas algoritma lanjut (Buku 10+).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Analisis kompleksitas sirkuit dari empat algoritma studi kasus</em>, uraian ini membuka jalan menuju <em>Evaluasi terpadu 1: Dekomposisi, fusion, dan estimasi fidelitas satu sirkuit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Memandang tahap desain logis dan transpilasi fisik sebagai dua dunia terpisah yang tak saling memengaruhi.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi terpadu 1: Dekomposisi, fusion, dan estimasi fidelitas satu sirkuit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyelesaikan studi kasus lengkap pengurangan kedalaman sirkuit dan kalkulasi fidelitas akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan studi kasus lengkap pengurangan kedalaman sirkuit dan kalkulasi fidelitas akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 1: Dekomposisi, fusion, dan estimasi fidelitas satu sirkuit</em>.</li><li>Pendalaman materi mengenai bab 2, 3, 7, dan 8 dalam satu perhitungan utuh.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung fidelitas akhir hanya dari pengurangan gerbang satu-qubit tanpa memfokuskan pengurangan CNOT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggabungkan gate fusion satu-qubit, virtual-$Z$, dan pembatalan pasangan CNOT, durasi total dan galat sirkuit berkurang signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan fusion pada blok $1$-qubit; 2. Batalkan pasangan CNOT dan $H$; 3. Hitung fidelitas akhir dari jumlah CNOT dan pulsa $SX$ tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sirkuit awal memiliki $20$ pulsa $SX$ ($F_{SX}=0{,}999$) dan $12$ CNOT ($F_{\mathrm{CNOT}}=0{,}990$). Setelah fusion dan pembatalan, tersisa $8$ pulsa $SX$ dan $6$ CNOT. Bandingkan estimasi fidelitas sebelum vs sesudah optimasi! <em>Kunci singkat:</em> Sebelum: $0{,}999^{20} \times 0{,}990^{12} \approx 0{,}869$ ($86{,}9\%$); sesudah: $0{,}999^8 \times 0{,}990^6 \approx 0{,}934$ ($93{,}4\%$, naik $+6{,}5\%$!). <em>Latihan:</em> Berapa total CNOT tersisa agar fidelitas melampaui $95\%$ dengan $8$ pulsa $SX$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 2, 3, 7, dan 8 dalam satu perhitungan utuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta besar arsitektur gerbang dan sirkuit (Buku 09)</em> dengan penerapan di <em>Evaluasi terpadu 2: Pemetaan topologi grid vs rantai linear</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung fidelitas akhir hanya dari pengurangan gerbang satu-qubit tanpa memfokuskan pengurangan CNOT.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 2: Pemetaan topologi grid vs rantai linear</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengevaluasi biaya overhead SWAP dan perubahan kedalaman pada dua arsitektur chip berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi biaya overhead SWAP dan perubahan kedalaman pada dua arsitektur chip berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 2: Pemetaan topologi grid vs rantai linear</em>.</li><li>Pendalaman materi mengenai bab 4 dan Bab 8 pada studi kasus perbandingan topologi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membandingkan dua chip hanya dari jumlah qubit tanpa memeriksa diameter graf konektivitasnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi berkonektivitas lebih tinggi menurunkan jumlah SWAP routing dan meningkatkan fidelitas akhir sirkuit multi-qubit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak maksimum antar-qubit yang berinteraksi; 2. Tentukan jumlah SWAP tambahan; 3. Evaluasi rasio overhead CNOT fisik terhadap CNOT logis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit melibatkan interaksi antara $q_0$ dan $q_7$ pada prosesor $8$-qubit. Bandingkan jumlah SWAP minimum (jarak $- 1$) pada rantai linear $8$ qubit (jarak $= 7$) vs grid $2 \times 4$ (jarak Manhattan $= 1 + 3 = 4$)! <em>Kunci singkat:</em> Rantai linear: $6$ SWAP ($18$ CNOT ekstra); grid $2\times 4$: $3$ SWAP ($9$ CNOT ekstra, hemat separuh!). <em>Latihan:</em> Hitung jumlah SWAP tambahan untuk jarak Manhattan $3$ pada grid.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 4 dan Bab 8 pada studi kasus perbandingan topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi terpadu 1: Dekomposisi, fusion, dan estimasi fidelitas satu sirkuit</em> agar siap dipakai pada analisis <em>Evaluasi terpadu 3: Anggaran <em>T-count</em> dan jarak kode untuk FTQC</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua chip hanya dari jumlah qubit tanpa memeriksa diameter graf konektivitasnya.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi terpadu 3: Anggaran <em>T-count</em> dan jarak kode untuk FTQC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memperkirakan ukuran sumber daya komputer toleran kesalahan bagi satu sirkuit QFT-Grover.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan ukuran sumber daya komputer toleran kesalahan bagi satu sirkuit QFT-Grover.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 3: Anggaran <em>T-count</em> dan jarak kode untuk FTQC</em>.</li><li>Pendalaman materi mengenai bab 5, 6, dan 15 dalam satu estimasi sumber daya terpadu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih jarak kode $d$ tanpa membandingkan $1/N_T$ terhadap laju galat logis per operasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain toleran kesalahan mengonversi seluruh sirkuit menjadi Clifford+T, menghitung <em>T-count</em>, lalu memilih jarak kode $d$ dan jumlah qubit fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dekomposisi seluruh Toffoli ke $7$ gerbang $T$; 2. Tetapkan target galat logis $p_L < 1/N_T$; 3. Hitung kebutuhan qubit fisik $k \times 2d^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sirkuit berisi $50$ gerbang Toffoli ($350$ gerbang $T$). Bila setiap <em>magic state</em> $T$ menuntut fidelitas galat logis $< 1/350 \approx 2{,}86\times 10^{-3}$ dan surface code memenuhi $p_L = 0{,}1 \times (0{,}1)^{(d+1)/2}$, berapa jarak kode ganjil minimum $d$ yang mencukupi? <em>Kunci singkat:</em> Untuk $d=3$: $p_L = 10^{-3} < 2{,}86\times 10^{-3}$ (sudah mencukupi!). <em>Latihan:</em> Berapa jarak kode ganjil minimum $d$ bila jumlah gerbang $T$ naik menjadi $10^5$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 5, 6, dan 15 dalam satu estimasi sumber daya terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 2: Pemetaan topologi grid vs rantai linear</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 09 dan jembatan menuju Algoritma Kuantum (Buku 10)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih jarak kode $d$ tanpa membandingkan $1/N_T$ terhadap laju galat logis per operasi.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 09 dan jembatan menuju Algoritma Kuantum (Buku 10)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyimpulkan kompetensi desain, dekomposisi, optimasi, dan kompilasi sirkuit kuantum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kompetensi desain, dekomposisi, optimasi, dan kompilasi sirkuit kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penutup Buku 09 dan jembatan menuju Algoritma Kuantum (Buku 10)</em>.</li><li>Pendalaman materi mengenai seluruh cakupan Buku 09 (<em>Gerbang Kuantum dan Sirkuit Kuantum</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mempelajari algoritma kompleks (Shor/HHL) tanpa fasih menggunakan konversi basis dan phase kickback.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tuntasnya Buku 09, pembaca telah siap merancang dan menganalisis algoritma kuantum skala penuh pada buku-buku lanjutan di rumpun Informasi dan Komputasi Kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arsipkan lembar identitas gerbang dan dekomposisi dasar; 2. Praktikkan simulasi dan transpilasi sirkuit sederhana; 3. Lanjutkan ke Buku 10 (Algoritma Kuantum).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek kesiapan akhir Buku 09: hitung probabilitas membaca $|11\rangle$ setelah menjalankan $\mathrm{CNOT}(H \otimes I)|00\rangle$ diikuti $Z \otimes I$! <em>Kunci singkat:</em> Menghasilkan $|\Phi^-\rangle = \frac{1}{\sqrt{2}}(|00\rangle - |11\rangle)$, sehingga peluang $|11\rangle$ tetap $0{,}5$ ($50\%$). <em>Latihan:</em> Bagaimana cara membedakan keluaran $|\Phi^-\rangle$ dari $|\Phi^+\rangle$ dengan tambahan gerbang $H$ sebelum pengukuran?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 09 (<em>Gerbang Kuantum dan Sirkuit Kuantum</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Evaluasi terpadu 3: Anggaran <em>T-count</em> dan jarak kode untuk FTQC</em> dan mendasari keputusan pada <em>Lampiran panduan cepat matriks gerbang, identitas, dan biaya dekomposisi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari algoritma kompleks (Shor/HHL) tanpa fasih menggunakan konversi basis dan phase kickback.</p>

  </details>

  <details>
  <summary><h3>F. Lampiran panduan cepat matriks gerbang, identitas, dan biaya dekomposisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan lembar rujukan satu halaman bagi seluruh gerbang standar dan biaya CNOT/T-count.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan lembar rujukan satu halaman bagi seluruh gerbang standar dan biaya CNOT/T-count.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lampiran panduan cepat matriks gerbang, identitas, dan biaya dekomposisi</em>.</li><li>Pendalaman materi mengenai lampiran ini berisi tabel rumus cepat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan biaya <em>relative-phase Toffoli</em> ($3$ CNOT) saat sirkuit membutuhkan Toffoli eksak tanpa fase relatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampiran merangkum matriks $X, Y, Z, H, S, T, \mathrm{CNOT}, \mathrm{CZ}, \mathrm{SWAP}$, identitas konjugasi Clifford, dekomposisi Toffoli ($6$ CNOT, $7$ $T$), dan batas KAK ($3$ CNOT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sebagai contekan sah saat mengoptimasi diagram sirkuit; 2. Cek tanda fase dan urutan perkalian matriks; 3. Rujuk sumber buku teks untuk pembuktian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi cepat tiga angka kunci Buku 09: jumlah CNOT maksimum untuk $U \in SU(4)$ acak, jumlah CNOT eksak untuk $1$ SWAP, dan jumlah $T$ eksak untuk $1$ Toffoli! <em>Kunci singkat:</em> $SU(4)$: $3$ CNOT; SWAP: $3$ CNOT; Toffoli: $7$ gerbang $T/T^\dagger$ ($6$ CNOT). <em>Latihan:</em> Berapa total CNOT untuk membuat satu sirkuit GHZ $n = 25$ qubit?</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran ini berisi tabel rumus cepat tanpa menurunkan teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 09 dan jembatan menuju Algoritma Kuantum (Buku 10)</em> ke sintesis akhir. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4–6 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan biaya <em>relative-phase Toffoli</em> ($3$ CNOT) saat sirkuit membutuhkan Toffoli eksak tanpa fase relatif.</p>

  </details>

</details>
